"""
ESC/POS Thermal Printer & Cash Drawer Engine for Smash Bros POS.
Supports windows_raw (win32print), network_escpos (TCP 9100), and preview_mode (HTML + TXT files).
Configured for single cashier thermal printer: prints Customer Receipt (cut) + Kitchen Ticket (cut).
"""

import html
import socket
from datetime import datetime
from pathlib import Path
from typing import Any

ESC_INIT = b"\x1b\x40"
ESC_ALIGN_CENTER = b"\x1b\x61\x01"
ESC_ALIGN_LEFT = b"\x1b\x61\x00"
ESC_BOLD_ON = b"\x1b\x45\x01"
ESC_BOLD_OFF = b"\x1b\x45\x00"
ESC_DOUBLE_ON = b"\x1d\x21\x11"
ESC_NORMAL_SIZE = b"\x1d\x21\x00"
ESC_CUT = b"\x1d\x56\x41\x10"
DRAWER_KICK = b"\x1b\x70\x00\x19\xfa"

CHANNEL_LABELS = {
    "in_store": "IN-STORE",
    "curbside": "CURBSIDE",
    "talabat": "TALABAT",
    "snoonu": "SNOONU",
    "keeta": "KEETA",
}


def _lr_line(left: str, right: str, width: int = 42) -> str:
    left = str(left)
    right = str(right)
    space = max(1, width - len(left) - len(right))
    if len(left) + len(right) + 1 > width:
        left = left[: max(1, width - len(right) - 1)]
        space = 1
    return f"{left}{' ' * space}{right}"


def format_customer_receipt_text(order: dict[str, Any], settings: dict[str, Any]) -> str:
    w = int(settings.get("paper_width_chars", 42))
    sep = "-" * w
    store = settings.get("store_name_en", "SMASH BROS RESTAURANT")
    city = settings.get("city", "Doha, Qatar")
    cr = settings.get("cr_number", "255458")
    tax_card = settings.get("tax_card", "5009339524")

    lines = [
        store.center(w),
        f"{city} | CR: {cr}".center(w),
        f"Tax Card: {tax_card}".center(w),
        sep,
        _lr_line(f"Order #{order['order_number']:03d}", CHANNEL_LABELS.get(order["channel"], order["channel"].upper()), w),
        _lr_line(f"Receipt: {order['receipt_no']}", order["created_at"].replace("T", " ")[:16], w),
        _lr_line(f"Cashier: {order['cashier_name']}", f"Pay: {order['payment_method'].upper()}", w),
        sep,
    ]

    for item in order["items"]:
        qty_name = f"{item['qty']}x {item['name_en']}"
        price_str = f"{item['line_total']:.2f}"
        lines.append(_lr_line(qty_name, price_str, w))
        for mod in item.get("modifiers", []):
            mod_name = mod.get("name", "")
            mod_price = float(mod.get("price", 0.0))
            if mod_price != 0:
                lines.append(_lr_line(f"   + {mod_name}", f"{mod_price:+.2f}", w))
            else:
                lines.append(f"   - {mod_name}")

    lines.append(sep)
    lines.append(_lr_line("Subtotal", f"QAR {order['subtotal']:.2f}", w))
    if float(order.get("discount_amount", 0.0)) > 0:
        label = order.get("discount_label") or "Discount"
        lines.append(_lr_line(f"Discount ({label})", f"-{order['discount_amount']:.2f}", w))

    tax_rate = float(order.get("tax_rate", 0.0))
    tax_amt = float(order.get("tax_amount", 0.0))
    lines.append(_lr_line(f"VAT ({tax_rate:.0f}%)", f"QAR {tax_amt:.2f}", w))
    lines.append(_lr_line("TOTAL DUE", f"QAR {order['total']:.2f}", w))

    if order["payment_method"] == "cash":
        lines.append(_lr_line("Cash Received", f"QAR {order['cash_received']:.2f}", w))
        lines.append(_lr_line("Change Due", f"QAR {order['change_due']:.2f}", w))

    if order.get("customer_note"):
        lines.append(sep)
        lines.append(f"Note: {order['customer_note']}")

    lines.extend([
        sep,
        "Thank you for smashing with us!".center(w),
        "Fresh 100% Chilled Angus Beef".center(w),
    ])
    return "\n".join(lines)


def format_kitchen_ticket_text(order: dict[str, Any], settings: dict[str, Any]) -> str:
    w = int(settings.get("paper_width_chars", 42))
    sep = "=" * w
    chan = CHANNEL_LABELS.get(order["channel"], order["channel"].upper())
    lines = [
        sep,
        f"KITCHEN TICKET  #{order['order_number']:03d}  [{chan}]".center(w),
        f"Receipt: {order['receipt_no']} | {order['created_at'][11:16]}".center(w),
        sep,
    ]

    by_station: dict[str, list[dict]] = {}
    for item in order["items"]:
        st = item.get("station", "Grill")
        by_station.setdefault(st, []).append(item)

    for station, items in by_station.items():
        lines.append(f"[{station.upper()}]")
        for item in items:
            lines.append(f"  {item['qty']}x  {item['name_en']}")
            for mod in item.get("modifiers", []):
                lines.append(f"      *** {mod.get('name', '').upper()} ***")
        lines.append("-" * w)

    if order.get("customer_note"):
        lines.append(f"NOTE: {order['customer_note'].upper()}")
        lines.append(sep)
    return "\n".join(lines)


def format_z_report_text(shift: dict[str, Any], settings: dict[str, Any]) -> str:
    w = int(settings.get("paper_width_chars", 42))
    sep = "=" * w
    lines = [
        settings.get("store_name_en", "SMASH BROS RESTAURANT").center(w),
        f"CR: {settings.get('cr_number', '255458')} | Z-REPORT".center(w),
        sep,
        _lr_line("Shift ID", f"#{shift['id']}", w),
        _lr_line("Opened By", shift["opened_by"], w),
        _lr_line("Opened At", shift["opened_at"].replace("T", " ")[:16], w),
        _lr_line("Closed At", (shift.get("closed_at") or "").replace("T", " ")[:16], w),
        "-" * w,
        _lr_line("Total Orders", str(shift["order_count"]), w),
        _lr_line("Cash Sales", f"QAR {shift['cash_sales']:.2f}", w),
        _lr_line("Card Sales", f"QAR {shift['card_sales']:.2f}", w),
        _lr_line("Delivery Sales", f"QAR {shift['delivery_sales']:.2f}", w),
        _lr_line("Discounts", f"QAR {shift['total_discounts']:.2f}", w),
        _lr_line("Refunds", f"QAR {shift['total_refunds']:.2f}", w),
        _lr_line("TOTAL SALES", f"QAR {shift['total_sales']:.2f}", w),
        "-" * w,
        _lr_line("Opening Cash", f"QAR {shift['opening_cash']:.2f}", w),
        _lr_line("Expected Cash", f"QAR {shift['expected_cash']:.2f}", w),
        _lr_line("Counted Cash", f"QAR {(shift.get('counted_cash') or 0.0):.2f}", w),
        _lr_line("Cash Variance", f"QAR {(shift.get('cash_variance') or 0.0):+.2f}", w),
        sep,
    ]
    return "\n".join(lines)


def build_escpos_bytes(text: str, kick_drawer: bool = False) -> bytes:
    payload = [ESC_INIT, ESC_ALIGN_LEFT, text.encode("ascii", errors="replace"), b"\n\n\n", ESC_CUT]
    if kick_drawer:
        payload.append(DRAWER_KICK)
    return b"".join(payload)


def _send_windows_raw(printer_name: str, payload: bytes) -> tuple[bool, str]:
    try:
        import win32print  # type: ignore

        target = printer_name or win32print.GetDefaultPrinter()
        handle = win32print.OpenPrinter(target)
        try:
            win32print.StartDocPrinter(handle, 1, ("SmashBros POS", None, "RAW"))
            try:
                win32print.StartPagePrinter(handle)
                win32print.WritePrinter(handle, payload)
                win32print.EndPagePrinter(handle)
            finally:
                win32print.EndDocPrinter(handle)
        finally:
            win32print.ClosePrinter(handle)
        return True, f"Printed to Windows printer '{target}'"
    except Exception as e:
        return False, str(e)


def _send_network_raw(ip: str, port: int, payload: bytes) -> tuple[bool, str]:
    try:
        with socket.create_connection((ip, int(port)), timeout=4) as sock:
            sock.sendall(payload)
        return True, f"Printed to network printer {ip}:{port}"
    except Exception as e:
        return False, str(e)


def _save_preview(receipts_dir: Path, filename_stem: str, receipt_txt: str, kot_txt: str = "") -> Path:
    receipts_dir.mkdir(parents=True, exist_ok=True)
    txt_path = receipts_dir / f"{filename_stem}.txt"
    combined_txt = receipt_txt + ("\n\n" + kot_txt if kot_txt else "")
    txt_path.write_text(combined_txt, encoding="utf-8")

    html_path = receipts_dir / f"{filename_stem}.html"
    kot_block = f"<hr style='border:1px dashed #666'><h3>KITCHEN TICKET</h3><pre>{html.escape(kot_txt)}</pre>" if kot_txt else ""
    html_doc = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>{html.escape(filename_stem)}</title>
<style>
  body {{ background:#131415; color:#f6f5f2; font-family: monospace; display:flex; justify-content:center; padding:24px; }}
  .paper {{ background:#fff; color:#111; width:340px; padding:18px; border-radius:6px; box-shadow:0 8px 30px rgba(0,0,0,.45); }}
  pre {{ white-space:pre-wrap; font-size:13px; line-height:1.35; margin:0; }}
  h3 {{ font-size:13px; margin:8px 0 4px; text-align:center; }}
</style></head>
<body><div class="paper"><pre>{html.escape(receipt_txt)}</pre>{kot_block}</div></body></html>"""
    html_path.write_text(html_doc, encoding="utf-8")
    return html_path


def dispatch_order_print(
    order: dict[str, Any],
    settings: dict[str, Any],
    receipts_dir: Path,
    kick_drawer: bool = False,
) -> dict[str, Any]:
    receipt_txt = format_customer_receipt_text(order, settings)
    kot_txt = format_kitchen_ticket_text(order, settings) if settings.get("print_kot_on_cashier_printer", True) else ""

    preview_path = _save_preview(receipts_dir, f"order_{order['receipt_no']}", receipt_txt, kot_txt)

    mode = settings.get("printer_mode", "preview_mode")
    if mode == "preview_mode":
        return {"ok": True, "mode": mode, "message": "Saved receipt & KOT preview", "preview_file": str(preview_path)}

    payload = build_escpos_bytes(receipt_txt, kick_drawer=kick_drawer)
    if kot_txt:
        payload += build_escpos_bytes(kot_txt, kick_drawer=False)

    if mode == "windows_raw":
        ok, msg = _send_windows_raw(settings.get("receipt_printer_name", ""), payload)
    elif mode == "network_escpos":
        ok, msg = _send_network_raw(settings.get("network_printer_ip", ""), int(settings.get("network_printer_port", 9100)), payload)
    else:
        ok, msg = False, f"Unknown printer_mode: {mode}"

    return {"ok": ok, "mode": mode, "message": msg, "preview_file": str(preview_path)}


def dispatch_drawer_kick(settings: dict[str, Any]) -> dict[str, Any]:
    mode = settings.get("printer_mode", "preview_mode")
    if mode == "preview_mode":
        return {"ok": True, "mode": mode, "message": "Simulated cash drawer kick (preview_mode)"}
    if mode == "windows_raw":
        ok, msg = _send_windows_raw(settings.get("receipt_printer_name", ""), DRAWER_KICK)
        return {"ok": ok, "mode": mode, "message": msg}
    if mode == "network_escpos":
        ok, msg = _send_network_raw(settings.get("network_printer_ip", ""), int(settings.get("network_printer_port", 9100)), DRAWER_KICK)
        return {"ok": ok, "mode": mode, "message": msg}
    return {"ok": False, "mode": mode, "message": f"Unknown printer_mode: {mode}"}


def dispatch_z_report_print(shift: dict[str, Any], settings: dict[str, Any], receipts_dir: Path) -> dict[str, Any]:
    z_txt = format_z_report_text(shift, settings)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    preview_path = _save_preview(receipts_dir, f"z_report_shift_{shift['id']}_{stamp}", z_txt)

    mode = settings.get("printer_mode", "preview_mode")
    if mode == "preview_mode":
        return {"ok": True, "mode": mode, "message": "Saved Z-Report preview", "preview_file": str(preview_path)}

    payload = build_escpos_bytes(z_txt, kick_drawer=False)
    if mode == "windows_raw":
        ok, msg = _send_windows_raw(settings.get("receipt_printer_name", ""), payload)
    elif mode == "network_escpos":
        ok, msg = _send_network_raw(settings.get("network_printer_ip", ""), int(settings.get("network_printer_port", 9100)), payload)
    else:
        ok, msg = False, f"Unknown printer_mode: {mode}"
    return {"ok": ok, "mode": mode, "message": msg, "preview_file": str(preview_path)}
