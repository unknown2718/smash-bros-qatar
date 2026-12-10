"""
Smash Bros POS — Local FastAPI Server
Serves the touch Cashier UI (/), Manager Admin (/admin), Owner Mobile PWA (/owner),
Optional Kitchen Display (/kds), and all REST endpoints on port 8765.
"""

import json
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from .db import get_settings, hash_pin, init_db, log_audit, seed_menu, update_settings, verify_pin
from .printer import dispatch_drawer_kick, dispatch_order_print, dispatch_z_report_print
from .tax_export import build_tax_dhareeba_ledger, export_daily_pos_sales_csv

POS_DIR = Path(__file__).resolve().parent.parent
WORKSPACE_DIR = POS_DIR.parent
CONFIG_PATH = POS_DIR / "config.json"
DEFAULT_DB_PATH = POS_DIR / "data" / "smashbros_pos.db"
RECEIPTS_DIR = POS_DIR / "data" / "receipts"
TAX_EXPORTS_DIR = POS_DIR / "data" / "tax_exports"
BACKUPS_DIR = POS_DIR / "backups"
FRONTEND_DIR = POS_DIR / "frontend"
AUTOMATION_DIR = WORKSPACE_DIR / "Automation"


def load_config() -> dict:
    if CONFIG_PATH.exists():
        return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    return {
        "store_name_en": "SMASH BROS RESTAURANT",
        "store_name_ar": "مطعم سماش بروز",
        "city": "Doha, Qatar",
        "cr_number": "255458",
        "tax_card": "5009339524",
        "currency": "QAR",
        "tax_rate": 0.0,
        "delivery_commission_rate": 0.22,
        "dhareeba_tax_rate": 0.10,
        "printer_mode": "preview_mode",
        "receipt_printer_name": "",
        "print_kot_on_cashier_printer": True,
        "open_drawer_on_cash": True,
        "paper_width_chars": 42,
    }


# --- Request Schemas ---
class PinLoginRequest(BaseModel):
    pin: str


class PinChangeRequest(BaseModel):
    manager_pin: str
    target_role: str = Field(..., pattern="^(cashier|manager)$")
    new_pin: str = Field(..., min_length=4, max_length=8)


class ShiftOpenRequest(BaseModel):
    pin: str
    opening_cash: float = 0.0


class ShiftCloseRequest(BaseModel):
    manager_pin: str
    counted_cash: float


class OrderItemInput(BaseModel):
    sku: str
    qty: int = Field(ge=1)
    modifier_ids: list[str] = Field(default_factory=list)


class CreateOrderRequest(BaseModel):
    pin: str
    channel: str = Field(default="in_store", pattern="^(in_store|curbside|talabat|snoonu|keeta)$")
    payment_method: str = Field(default="cash", pattern="^(cash|card|delivery_app|pending)$")
    items: list[OrderItemInput]
    discount_type: str = Field(default="none", pattern="^(none|qsc_15|bounce_50|custom_pct)$")
    custom_discount_pct: float = 0.0
    manager_pin: Optional[str] = None
    cash_received: float = 0.0
    customer_note: str = ""
    hold: bool = False
    held_order_id: Optional[int] = None


class ManagerActionRequest(BaseModel):
    manager_pin: str
    reason: str = ""


class MenuPatchRequest(BaseModel):
    manager_pin: str
    price_instore: Optional[float] = None
    price_delivery: Optional[float] = None
    active: Optional[int] = None


class KdsStatusRequest(BaseModel):
    kds_status: str = Field(..., pattern="^(new|prepping|ready|bumped)$")


class SettingsUpdateRequest(BaseModel):
    manager_pin: str
    updates: dict


def create_app(db_path: Path = DEFAULT_DB_PATH) -> FastAPI:
    config = load_config()
    conn = init_db(db_path, config)

    app = FastAPI(title="Smash Bros POS", version="1.0.0")
    app.state.conn = conn
    app.state.db_path = db_path

    # --- Static Frontend Routes ---
    if FRONTEND_DIR.exists():
        app.mount("/static", StaticFiles(directory=str(FRONTEND_DIR)), name="static")

    @app.get("/")
    def serve_pos():
        return FileResponse(FRONTEND_DIR / "index.html")

    @app.get("/admin")
    def serve_admin():
        return FileResponse(FRONTEND_DIR / "admin.html")

    @app.get("/owner")
    def serve_owner():
        return FileResponse(FRONTEND_DIR / "owner.html")

    @app.get("/kds")
    def serve_kds():
        return FileResponse(FRONTEND_DIR / "kds.html")

    # --- Auth & Users ---
    @app.post("/api/auth/login")
    def login(req: PinLoginRequest):
        user = verify_pin(conn, req.pin)
        if not user:
            raise HTTPException(status_code=401, detail="Invalid PIN")
        return {"user": user, "settings": get_settings(conn)}

    @app.post("/api/users/pin")
    def change_pin(req: PinChangeRequest):
        mgr = verify_pin(conn, req.manager_pin, require_manager=True)
        if not mgr:
            raise HTTPException(status_code=403, detail="Manager PIN required")
        conn.execute("UPDATE users SET pin_hash = ? WHERE role = ?", (hash_pin(req.new_pin), req.target_role))
        conn.commit()
        log_audit(conn, "pin_change", mgr["name"], f"Updated {req.target_role} PIN")
        return {"ok": True, "message": f"{req.target_role.title()} PIN updated"}

    # --- Settings ---
    @app.get("/api/settings")
    def api_get_settings():
        return get_settings(conn)

    @app.patch("/api/settings")
    def api_update_settings(req: SettingsUpdateRequest):
        mgr = verify_pin(conn, req.manager_pin, require_manager=True)
        if not mgr:
            raise HTTPException(status_code=403, detail="Manager PIN required")
        updated = update_settings(conn, req.updates)
        log_audit(conn, "settings_update", mgr["name"], f"Updated settings: {list(req.updates.keys())}")
        return updated

    # --- Menu ---
    @app.get("/api/menu")
    def get_menu(include_inactive: bool = False):
        sql = "SELECT * FROM menu_items"
        if not include_inactive:
            sql += " WHERE active = 1"
        sql += " ORDER BY sort_order ASC"
        rows = conn.execute(sql).fetchall()
        items = []
        for r in rows:
            d = dict(r)
            d["modifiers"] = json.loads(d.pop("modifiers_json", "[]"))
            items.append(d)
        return {"items": items}

    @app.patch("/api/menu/{sku}")
    def patch_menu_item(sku: str, req: MenuPatchRequest):
        mgr = verify_pin(conn, req.manager_pin, require_manager=True)
        if not mgr:
            raise HTTPException(status_code=403, detail="Manager PIN required")
        row = conn.execute("SELECT * FROM menu_items WHERE sku = ?", (sku,)).fetchone()
        if not row:
            raise HTTPException(status_code=404, detail="SKU not found")
        p_in = req.price_instore if req.price_instore is not None else row["price_instore"]
        p_del = req.price_delivery if req.price_delivery is not None else row["price_delivery"]
        active = req.active if req.active is not None else row["active"]
        conn.execute(
            "UPDATE menu_items SET price_instore = ?, price_delivery = ?, active = ? WHERE sku = ?",
            (p_in, p_del, active, sku),
        )
        conn.commit()
        log_audit(conn, "menu_edit", mgr["name"], f"Updated {sku}: in={p_in}, del={p_del}, active={active}")
        return {"ok": True}

    # --- Shifts ---
    def _current_open_shift():
        row = conn.execute("SELECT * FROM shifts WHERE status = 'open' ORDER BY id DESC LIMIT 1").fetchone()
        return dict(row) if row else None

    @app.get("/api/shifts/current")
    def api_current_shift():
        return {"shift": _current_open_shift()}

    @app.post("/api/shifts/open")
    def api_open_shift(req: ShiftOpenRequest):
        user = verify_pin(conn, req.pin)
        if not user:
            raise HTTPException(status_code=401, detail="Invalid PIN")
        existing = _current_open_shift()
        if existing:
            return {"shift": existing, "already_open": True}
        now = datetime.now().isoformat(timespec="seconds")
        cur = conn.execute(
            """
            INSERT INTO shifts (opened_at, opened_by, opening_cash, expected_cash, status)
            VALUES (?, ?, ?, ?, 'open')
            """,
            (now, user["name"], round(req.opening_cash, 2), round(req.opening_cash, 2)),
        )
        conn.commit()
        log_audit(conn, "shift_open", user["name"], f"Opened shift with QAR {req.opening_cash:.2f}", req.opening_cash)
        row = conn.execute("SELECT * FROM shifts WHERE id = ?", (cur.lastrowid,)).fetchone()
        return {"shift": dict(row), "already_open": False}

    @app.post("/api/shifts/close")
    def api_close_shift(req: ShiftCloseRequest):
        mgr = verify_pin(conn, req.manager_pin, require_manager=True)
        if not mgr:
            raise HTTPException(status_code=403, detail="Manager PIN required to close shift")
        shift = _current_open_shift()
        if not shift:
            raise HTTPException(status_code=400, detail="No open shift found")

        agg = conn.execute(
            """
            SELECT
                COUNT(*) AS order_count,
                COALESCE(SUM(total), 0) AS total_sales,
                COALESCE(SUM(CASE WHEN payment_method = 'cash' THEN total ELSE 0 END), 0) AS cash_sales,
                COALESCE(SUM(CASE WHEN payment_method = 'card' THEN total ELSE 0 END), 0) AS card_sales,
                COALESCE(SUM(CASE WHEN channel IN ('talabat', 'snoonu', 'keeta') THEN total ELSE 0 END), 0) AS delivery_sales,
                COALESCE(SUM(discount_amount), 0) AS total_discounts
            FROM orders
            WHERE shift_id = ? AND status = 'paid'
            """,
            (shift["id"],),
        ).fetchone()

        refund_agg = conn.execute(
            "SELECT COALESCE(SUM(total), 0) AS total_refunds FROM orders WHERE shift_id = ? AND status = 'refunded'",
            (shift["id"],),
        ).fetchone()

        expected_cash = round(float(shift["opening_cash"]) + float(agg["cash_sales"]), 2)
        counted_cash = round(float(req.counted_cash), 2)
        variance = round(counted_cash - expected_cash, 2)
        closed_at = datetime.now().isoformat(timespec="seconds")

        conn.execute(
            """
            UPDATE shifts SET
                closed_at = ?, closed_by = ?, expected_cash = ?, counted_cash = ?,
                cash_variance = ?, total_sales = ?, cash_sales = ?, card_sales = ?,
                delivery_sales = ?, total_discounts = ?, total_refunds = ?,
                order_count = ?, status = 'closed'
            WHERE id = ?
            """,
            (
                closed_at,
                mgr["name"],
                expected_cash,
                counted_cash,
                variance,
                round(float(agg["total_sales"]), 2),
                round(float(agg["cash_sales"]), 2),
                round(float(agg["card_sales"]), 2),
                round(float(agg["delivery_sales"]), 2),
                round(float(agg["total_discounts"]), 2),
                round(float(refund_agg["total_refunds"]), 2),
                int(agg["order_count"]),
                shift["id"],
            ),
        )
        conn.commit()

        closed_shift = dict(conn.execute("SELECT * FROM shifts WHERE id = ?", (shift["id"],)).fetchone())
        settings = get_settings(conn)
        print_res = dispatch_z_report_print(closed_shift, settings, RECEIPTS_DIR)
        log_audit(conn, "shift_close", mgr["name"], f"Closed shift #{shift['id']} | Variance QAR {variance:+.2f}", variance)

        # Auto-export today's daily POS sales CSV for variance reporter
        today_str = datetime.now().strftime("%Y-%m-%d")
        csv_info = export_daily_pos_sales_csv(conn, today_str, AUTOMATION_DIR)

        return {"shift": closed_shift, "print": print_res, "daily_csv": csv_info}

    # --- Orders ---
    def _fetch_order_full(order_id: int) -> dict:
        row = conn.execute("SELECT * FROM orders WHERE id = ?", (order_id,)).fetchone()
        if not row:
            raise HTTPException(status_code=404, detail="Order not found")
        o = dict(row)
        item_rows = conn.execute("SELECT * FROM order_items WHERE order_id = ?", (order_id,)).fetchall()
        items = []
        for ir in item_rows:
            d = dict(ir)
            d["modifiers"] = json.loads(d.pop("modifiers_json", "[]"))
            items.append(d)
        o["items"] = items
        return o

    @app.post("/api/orders")
    def create_order(req: CreateOrderRequest):
        user = verify_pin(conn, req.pin)
        if not user:
            raise HTTPException(status_code=401, detail="Invalid PIN")
        if not req.items:
            raise HTTPException(status_code=400, detail="Order must contain at least one item")

        shift = _current_open_shift()
        if not shift:
            raise HTTPException(status_code=400, detail="Open a shift before placing orders")

        is_delivery = req.channel in ("talabat", "snoonu", "keeta")
        settings = get_settings(conn)
        tax_rate = float(settings.get("tax_rate", 0.0))

        # Remove previous held order if recalling & paying it
        if req.held_order_id:
            conn.execute("DELETE FROM orders WHERE id = ? AND status = 'held'", (req.held_order_id,))

        computed_items = []
        subtotal = 0.0
        total_cogs = 0.0

        for item_in in req.items:
            menu_row = conn.execute("SELECT * FROM menu_items WHERE sku = ?", (item_in.sku,)).fetchone()
            if not menu_row:
                raise HTTPException(status_code=404, detail=f"Unknown SKU: {item_in.sku}")
            available_mods = {m["id"]: m for m in json.loads(menu_row["modifiers_json"])}

            base_price = float(menu_row["price_delivery"] if is_delivery else menu_row["price_instore"])
            unit_cogs = float(menu_row["cogs"])
            chosen_mods = []
            for mid in item_in.modifier_ids:
                m = available_mods.get(mid)
                if not m:
                    raise HTTPException(status_code=400, detail=f"Invalid modifier '{mid}' for {item_in.sku}")
                m_price = float(m["price_delivery"] if is_delivery else m["price_instore"])
                base_price += m_price
                unit_cogs += float(m.get("cogs", 0.0))
                chosen_mods.append({"id": m["id"], "name": m["name"], "price": m_price})

            unit_price = max(0.0, round(base_price, 2))
            line_total = round(unit_price * item_in.qty, 2)
            subtotal += line_total
            total_cogs += max(0.0, unit_cogs) * item_in.qty

            computed_items.append({
                "sku": menu_row["sku"],
                "name_en": menu_row["name_en"],
                "name_ar": menu_row["name_ar"],
                "qty": item_in.qty,
                "unit_price": unit_price,
                "unit_cogs": round(max(0.0, unit_cogs), 3),
                "modifiers": chosen_mods,
                "station": menu_row["station"],
                "line_total": line_total,
            })

        subtotal = round(subtotal, 2)
        discount_amount = 0.0
        discount_label = ""
        if req.discount_type == "qsc_15":
            discount_amount = round(subtotal * 0.15, 2)
            discount_label = "QSC Gym 15%"
        elif req.discount_type == "bounce_50":
            discount_amount = round(subtotal * 0.50, 2)
            discount_label = "Bounce-Back 50%"
        elif req.discount_type == "custom_pct":
            if not req.manager_pin or not verify_pin(conn, req.manager_pin, require_manager=True):
                raise HTTPException(status_code=403, detail="Manager PIN required for custom discount")
            pct = max(0.0, min(100.0, req.custom_discount_pct))
            discount_amount = round(subtotal * (pct / 100.0), 2)
            discount_label = f"Custom {pct:.0f}%"

        net_after_discount = max(0.0, round(subtotal - discount_amount, 2))
        tax_amount = round(net_after_discount * tax_rate, 2)
        total = round(net_after_discount + tax_amount, 2)

        payment_method = "pending" if req.hold else ("delivery_app" if is_delivery else req.payment_method)
        cash_received = 0.0
        change_due = 0.0
        if not req.hold and payment_method == "cash":
            cash_received = round(req.cash_received if req.cash_received > 0 else total, 2)
            if cash_received < total:
                raise HTTPException(status_code=400, detail=f"Cash received ({cash_received:.2f}) is less than total ({total:.2f})")
            change_due = round(cash_received - total, 2)

        now = datetime.now().isoformat(timespec="seconds")
        year = datetime.now().strftime("%Y")
        next_num_row = conn.execute("SELECT COALESCE(MAX(id), 0) + 1 AS nxt FROM orders").fetchone()
        seq_id = int(next_num_row["nxt"])
        shift_order_row = conn.execute("SELECT COALESCE(MAX(order_number), 0) + 1 AS ord FROM orders WHERE shift_id = ?", (shift["id"],)).fetchone()
        order_number = int(shift_order_row["ord"])
        receipt_no = f"SB-{year}-{seq_id:05d}"

        status = "held" if req.hold else "paid"
        cur = conn.execute(
            """
            INSERT INTO orders (
                order_number, receipt_no, shift_id, cashier_name, channel, payment_method,
                subtotal, discount_label, discount_amount, tax_rate, tax_amount, total,
                total_cogs, cash_received, change_due, customer_note, status, kds_status,
                created_at, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'new', ?, ?)
            """,
            (
                order_number, receipt_no, shift["id"], user["name"], req.channel, payment_method,
                subtotal, discount_label, discount_amount, tax_rate, tax_amount, total,
                round(total_cogs, 2), cash_received, change_due, req.customer_note, status,
                now, now,
            ),
        )
        order_id = cur.lastrowid

        for ci in computed_items:
            conn.execute(
                """
                INSERT INTO order_items (order_id, sku, name_en, name_ar, qty, unit_price, unit_cogs, modifiers_json, station, line_total)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    order_id, ci["sku"], ci["name_en"], ci["name_ar"], ci["qty"],
                    ci["unit_price"], ci["unit_cogs"], json.dumps(ci["modifiers"]),
                    ci["station"], ci["line_total"],
                ),
            )

        if discount_amount > 0 and not req.hold:
            log_audit(conn, "discount", user["name"], f"{receipt_no}: {discount_label} (-QAR {discount_amount:.2f})", discount_amount)

        conn.commit()
        full_order = _fetch_order_full(order_id)

        print_res = None
        if not req.hold:
            kick = (payment_method == "cash") and bool(settings.get("open_drawer_on_cash", True))
            print_res = dispatch_order_print(full_order, settings, RECEIPTS_DIR, kick_drawer=kick)

        return {"order": full_order, "print": print_res}

    @app.get("/api/orders/held")
    def get_held_orders():
        rows = conn.execute("SELECT id FROM orders WHERE status = 'held' ORDER BY id DESC").fetchall()
        return {"orders": [_fetch_order_full(r["id"]) for r in rows]}

    @app.get("/api/orders/recent")
    def get_recent_orders(limit: int = 30):
        rows = conn.execute("SELECT id FROM orders WHERE status != 'held' ORDER BY id DESC LIMIT ?", (limit,)).fetchall()
        return {"orders": [_fetch_order_full(r["id"]) for r in rows]}

    @app.post("/api/orders/{order_id}/void")
    def void_order(order_id: int, req: ManagerActionRequest):
        mgr = verify_pin(conn, req.manager_pin, require_manager=True)
        if not mgr:
            raise HTTPException(status_code=403, detail="Manager PIN required to void order")
        order = _fetch_order_full(order_id)
        if order["status"] == "voided":
            raise HTTPException(status_code=400, detail="Order already voided")
        now = datetime.now().isoformat(timespec="seconds")
        conn.execute("UPDATE orders SET status = 'voided', kds_status = 'bumped', updated_at = ? WHERE id = ?", (now, order_id))
        conn.commit()
        log_audit(conn, "void", mgr["name"], f"Voided {order['receipt_no']} ({req.reason or 'No reason'})", order["total"])
        return {"ok": True, "order": _fetch_order_full(order_id)}

    @app.post("/api/orders/{order_id}/refund")
    def refund_order(order_id: int, req: ManagerActionRequest):
        mgr = verify_pin(conn, req.manager_pin, require_manager=True)
        if not mgr:
            raise HTTPException(status_code=403, detail="Manager PIN required to refund order")
        order = _fetch_order_full(order_id)
        if order["status"] != "paid":
            raise HTTPException(status_code=400, detail="Only paid orders can be refunded")
        now = datetime.now().isoformat(timespec="seconds")
        conn.execute("UPDATE orders SET status = 'refunded', updated_at = ? WHERE id = ?", (now, order_id))
        conn.commit()
        log_audit(conn, "refund", mgr["name"], f"Refunded {order['receipt_no']} ({req.reason or 'No reason'})", order["total"])
        return {"ok": True, "order": _fetch_order_full(order_id)}

    @app.post("/api/orders/{order_id}/reprint")
    def reprint_order(order_id: int):
        order = _fetch_order_full(order_id)
        settings = get_settings(conn)
        print_res = dispatch_order_print(order, settings, RECEIPTS_DIR, kick_drawer=False)
        return {"ok": True, "print": print_res}

    @app.post("/api/drawer/open")
    def manual_drawer_open(req: ManagerActionRequest):
        mgr = verify_pin(conn, req.manager_pin, require_manager=True)
        if not mgr:
            raise HTTPException(status_code=403, detail="Manager PIN required to open cash drawer")
        settings = get_settings(conn)
        res = dispatch_drawer_kick(settings)
        log_audit(conn, "manual_drawer_open", mgr["name"], req.reason or "Manual cash drawer kick")
        return res

    # --- KDS ---
    @app.get("/api/kds/orders")
    def get_kds_orders():
        rows = conn.execute(
            "SELECT id FROM orders WHERE status = 'paid' AND kds_status != 'bumped' ORDER BY id ASC"
        ).fetchall()
        return {"orders": [_fetch_order_full(r["id"]) for r in rows]}

    @app.post("/api/kds/orders/{order_id}/status")
    def update_kds_status(order_id: int, req: KdsStatusRequest):
        now = datetime.now().isoformat(timespec="seconds")
        conn.execute("UPDATE orders SET kds_status = ?, updated_at = ? WHERE id = ?", (req.kds_status, now, order_id))
        conn.commit()
        return {"ok": True, "order": _fetch_order_full(order_id)}

    # --- Owner Remote Monitor ---
    @app.get("/api/owner/summary")
    def owner_summary(pin: str = Query(...)):
        mgr = verify_pin(conn, pin, require_manager=True)
        if not mgr:
            raise HTTPException(status_code=403, detail="Manager PIN required")

        today = datetime.now().strftime("%Y-%m-%d")
        totals = conn.execute(
            """
            SELECT
                COUNT(*) AS order_count,
                COALESCE(SUM(total), 0) AS total_sales,
                COALESCE(SUM(CASE WHEN payment_method = 'cash' THEN total ELSE 0 END), 0) AS cash_sales,
                COALESCE(SUM(CASE WHEN payment_method = 'card' THEN total ELSE 0 END), 0) AS card_sales,
                COALESCE(SUM(CASE WHEN channel IN ('talabat', 'snoonu', 'keeta') THEN total ELSE 0 END), 0) AS delivery_sales,
                COALESCE(SUM(total_cogs), 0) AS total_cogs,
                COALESCE(SUM(discount_amount), 0) AS total_discounts
            FROM orders
            WHERE status = 'paid' AND substr(created_at, 1, 10) = ?
            """,
            (today,),
        ).fetchone()

        top_items = conn.execute(
            """
            SELECT oi.sku, oi.name_en, SUM(oi.qty) AS qty, ROUND(SUM(oi.line_total), 2) AS revenue
            FROM order_items oi
            JOIN orders o ON o.id = oi.order_id
            WHERE o.status = 'paid' AND substr(o.created_at, 1, 10) = ?
            GROUP BY oi.sku, oi.name_en
            ORDER BY qty DESC
            LIMIT 8
            """,
            (today,),
        ).fetchall()

        alerts = conn.execute(
            """
            SELECT event_type, actor_name, details, amount_qar, created_at
            FROM audit_log
            WHERE event_type IN ('void', 'refund', 'discount', 'manual_drawer_open')
            ORDER BY id DESC LIMIT 20
            """
        ).fetchall()

        recent = conn.execute(
            "SELECT id, order_number, receipt_no, channel, payment_method, total, status, created_at FROM orders WHERE status != 'held' ORDER BY id DESC LIMIT 12"
        ).fetchall()

        return {
            "date": today,
            "shift": _current_open_shift(),
            "totals": dict(totals),
            "top_items": [dict(r) for r in top_items],
            "alerts": [dict(r) for r in alerts],
            "recent_orders": [dict(r) for r in recent],
        }

    # --- Daily Audit, Tax Ledger & Backup ---
    @app.post("/api/reports/daily-audit")
    def run_daily_audit(target_date: Optional[str] = None, run_variance_script: bool = True):
        date_str = target_date or datetime.now().strftime("%Y-%m-%d")
        csv_info = export_daily_pos_sales_csv(conn, date_str, AUTOMATION_DIR)
        script_result = {"ran": False}
        reporter = AUTOMATION_DIR / "daily_sales_and_variance_reporter.py"
        if run_variance_script and reporter.exists():
            try:
                proc = subprocess.run(
                    [sys.executable, str(reporter)],
                    cwd=str(WORKSPACE_DIR),
                    capture_output=True,
                    text=True,
                    timeout=15,
                )
                script_result = {"ran": True, "returncode": proc.returncode, "stdout": proc.stdout[-1000:], "stderr": proc.stderr[-500:]}
            except Exception as e:
                script_result = {"ran": False, "error": str(e)}
        return {"csv": csv_info, "variance_script": script_result}

    @app.get("/api/reports/tax-ledger")
    def get_tax_ledger(pin: str = Query(...), month: Optional[str] = None, export_csv: bool = True):
        mgr = verify_pin(conn, pin, require_manager=True)
        if not mgr:
            raise HTTPException(status_code=403, detail="Manager PIN required")
        ym = month or datetime.now().strftime("%Y-%m")
        settings = get_settings(conn)
        return build_tax_dhareeba_ledger(conn, ym, settings, TAX_EXPORTS_DIR if export_csv else None)

    @app.post("/api/backup")
    def create_backup(req: ManagerActionRequest):
        mgr = verify_pin(conn, req.manager_pin, require_manager=True)
        if not mgr:
            raise HTTPException(status_code=403, detail="Manager PIN required")
        BACKUPS_DIR.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        dest = BACKUPS_DIR / f"smashbros_pos_{stamp}.db"
        conn.commit()
        shutil.copy2(db_path, dest)
        log_audit(conn, "backup", mgr["name"], f"Database backed up to {dest.name}")
        return {"ok": True, "backup_file": str(dest)}

    return app


app = create_app()
