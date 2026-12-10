"""
Automated end-to-end tests for Smash Bros POS backend, pricing, tax ledger,
ESC/POS receipt/KOT formatting, and daily variance CSV export.
"""

import csv
import sys
from datetime import datetime
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

POS_DIR = Path(__file__).resolve().parent.parent
if str(POS_DIR) not in sys.path:
    sys.path.insert(0, str(POS_DIR))

import backend.server as server_mod  # noqa: E402
from backend.printer import format_customer_receipt_text, format_kitchen_ticket_text  # noqa: E402


@pytest.fixture()
def client(tmp_path, monkeypatch):
    monkeypatch.setattr(server_mod, "RECEIPTS_DIR", tmp_path / "receipts")
    monkeypatch.setattr(server_mod, "TAX_EXPORTS_DIR", tmp_path / "tax_exports")
    monkeypatch.setattr(server_mod, "AUTOMATION_DIR", tmp_path / "automation")
    monkeypatch.setattr(server_mod, "BACKUPS_DIR", tmp_path / "backups")
    db_file = tmp_path / "test_pos.db"
    app = server_mod.create_app(db_path=db_file)
    return TestClient(app)


def test_menu_seeded_with_17_skus_and_no_triples(client):
    res = client.get("/api/menu")
    assert res.status_code == 200
    items = res.json()["items"]
    assert len(items) == 17
    skus = {i["sku"] for i in items}
    assert "SB-D1" in skus
    assert "SB-DIP-D1" in skus
    assert "SB-T1" not in skus  # Triples handled via Make it Triple (+8) modifier
    assert "SB-CMB-D1" not in skus  # Dipping Meals are the single combo line


def test_frontend_routes_zero_cdn(client):
    for route in ["/", "/admin", "/owner", "/kds"]:
        r = client.get(route)
        assert r.status_code == 200
        assert "cdn.tailwindcss.com" not in r.text
        assert "fonts.googleapis.com" not in r.text


def test_order_modifiers_triple_and_can_swap_and_cash_change(client):
    # Open shift with 500 QAR float
    sh = client.post("/api/shifts/open", json={"pin": "1111", "opening_cash": 500.0})
    assert sh.status_code == 200

    # Order:
    # 1x Cheddar Double (36) + Make it Triple (+8) = 44
    # 1x Cheddar Dipping Meal (66) + Swap Shake -> Can (-6) = 60
    # Total = 104 QAR, paid with 150 QAR cash -> change 46 QAR
    res = client.post(
        "/api/orders",
        json={
            "pin": "1111",
            "channel": "in_store",
            "payment_method": "cash",
            "cash_received": 150.0,
            "items": [
                {"sku": "SB-D1", "qty": 1, "modifier_ids": ["make_triple"]},
                {"sku": "SB-DIP-D1", "qty": 1, "modifier_ids": ["swap_can", "can_pepsi_zero"]},
            ],
        },
    )
    assert res.status_code == 200
    data = res.json()
    order = data["order"]
    assert order["subtotal"] == 104.0
    assert order["tax_amount"] == 0.0
    assert order["total"] == 104.0
    assert order["change_due"] == 46.0
    assert order["receipt_no"].startswith("SB-")

    # Verify receipt header has CR 255458 and NO QSC Gate 4 / @smashbros.qa
    settings = client.get("/api/settings").json()
    receipt_txt = format_customer_receipt_text(order, settings)
    assert "255458" in receipt_txt
    assert "5009339524" in receipt_txt
    assert "Gate 4" not in receipt_txt
    assert "smashbros.qa" not in receipt_txt

    kot_txt = format_kitchen_ticket_text(order, settings)
    assert "KITCHEN TICKET" in kot_txt
    assert "MAKE IT TRIPLE" in kot_txt


def test_delivery_pricing_and_qsc_discount_and_manager_guards(client):
    client.post("/api/shifts/open", json={"pin": "1111", "opening_cash": 200.0})

    # Delivery order (Talabat): SB-DIP-D2 delivery = 75 QAR
    d_res = client.post(
        "/api/orders",
        json={
            "pin": "1111",
            "channel": "talabat",
            "payment_method": "delivery_app",
            "items": [{"sku": "SB-DIP-D2", "qty": 1, "modifier_ids": ["shake_straw"]}],
        },
    )
    assert d_res.status_code == 200
    assert d_res.json()["order"]["total"] == 75.0

    # QSC 15% discount on SB-D1 (36 -> 30.60)
    q_res = client.post(
        "/api/orders",
        json={
            "pin": "1111",
            "channel": "in_store",
            "payment_method": "card",
            "discount_type": "qsc_15",
            "items": [{"sku": "SB-D1", "qty": 1, "modifier_ids": []}],
        },
    )
    assert q_res.status_code == 200
    oid = q_res.json()["order"]["id"]
    assert q_res.json()["order"]["discount_amount"] == 5.4
    assert q_res.json()["order"]["total"] == 30.6

    # Cashier PIN cannot void order or open drawer
    bad_void = client.post(f"/api/orders/{oid}/void", json={"manager_pin": "1111", "reason": "test"})
    assert bad_void.status_code == 403
    bad_drawer = client.post("/api/drawer/open", json={"manager_pin": "1111", "reason": "test"})
    assert bad_drawer.status_code == 403

    # Manager PIN succeeds
    ok_void = client.post(f"/api/orders/{oid}/void", json={"manager_pin": "9999", "reason": "Mistake"})
    assert ok_void.status_code == 200
    assert ok_void.json()["order"]["status"] == "voided"


def test_shift_close_owner_monitor_and_tax_ledger_and_daily_csv(client):
    client.post("/api/shifts/open", json={"pin": "1111", "opening_cash": 500.0})
    client.post(
        "/api/orders",
        json={
            "pin": "1111",
            "channel": "in_store",
            "payment_method": "cash",
            "cash_received": 100.0,
            "items": [{"sku": "SB-BKT-6", "qty": 1, "modifier_ids": []}],
        },
    )
    client.post(
        "/api/orders",
        json={
            "pin": "1111",
            "channel": "snoonu",
            "payment_method": "delivery_app",
            "items": [{"sku": "SB-D3", "qty": 1, "modifier_ids": []}],
        },
    )

    # Owner summary requires Manager PIN
    assert client.get("/api/owner/summary?pin=1111").status_code == 403
    own = client.get("/api/owner/summary?pin=9999")
    assert own.status_code == 200
    totals = own.json()["totals"]
    assert totals["order_count"] == 2
    assert totals["cash_sales"] == 55.0
    assert totals["delivery_sales"] == 46.0
    assert totals["total_sales"] == 101.0

    # Tax & Dhareeba ledger
    ym = datetime.now().strftime("%Y-%m")
    tax = client.get(f"/api/reports/tax-ledger?pin=9999&month={ym}").json()
    assert tax["cr_number"] == "255458"
    assert tax["tax_card"] == "5009339524"
    assert tax["net_revenue_qar"] == 101.0
    assert tax["delivery_commission_22pct_qar"] == round(46.0 * 0.22, 2)

    # Shift close: opening 500 + cash 55 = expected 555; counted 550 -> variance -5
    close = client.post("/api/shifts/close", json={"manager_pin": "9999", "counted_cash": 550.0})
    assert close.status_code == 200
    sh = close.json()["shift"]
    assert sh["expected_cash"] == 555.0
    assert sh["cash_variance"] == -5.0

    # Verify daily CSV schema
    csv_path = Path(close.json()["daily_csv"]["csv_path"])
    assert csv_path.exists()
    with open(csv_path, "r", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    assert rows[0] == ["SKU", "Item Name", "InStore_Qty", "Delivery_Qty"]
    by_sku = {r[0]: r for r in rows[1:]}
    assert by_sku["SB-BKT-6"][2] == "1"
    assert by_sku["SB-D3"][3] == "1"
