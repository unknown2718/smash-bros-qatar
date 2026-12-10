"""
Smash Bros Restaurant — Windows 10 POS Hardware Discovery & Printer/Drawer Tester
Run this on the inherited kiosk PC to inspect printers, screens, ports, and test receipt/cash drawer.
"""

import os
import platform
import subprocess
import sys
from datetime import datetime
from pathlib import Path

POS_DIR = Path(__file__).resolve().parent
REPORT_PATH = POS_DIR / "hardware_report.txt"
DRAWER_KICK = b"\x1b\x70\x00\x19\xfa"
ESC_INIT = b"\x1b\x40"
ESC_ALIGN_CENTER = b"\x1b\x61\x01"
ESC_ALIGN_LEFT = b"\x1b\x61\x00"
ESC_BOLD_ON = b"\x1b\x45\x01"
ESC_BOLD_OFF = b"\x1b\x45\x00"
ESC_CUT = b"\x1d\x56\x41\x10"


def get_windows_printers():
    printers = []
    try:
        import win32print  # type: ignore

        flags = win32print.PRINTER_ENUM_LOCAL | win32print.PRINTER_ENUM_CONNECTIONS
        default_name = ""
        try:
            default_name = win32print.GetDefaultPrinter()
        except Exception:
            pass
        for _, _, name, _ in win32print.EnumPrinters(flags):
            printers.append({"name": name, "is_default": name == default_name, "source": "win32print"})
        return printers
    except Exception:
        pass

    try:
        out = subprocess.check_output(
            ["powershell", "-NoProfile", "-Command", "Get-Printer | Select-Object Name,DriverName,PortName | ConvertTo-Json"],
            text=True,
            timeout=8,
        )
        import json

        data = json.loads(out) if out.strip() else []
        if isinstance(data, dict):
            data = [data]
        for p in data:
            printers.append({
                "name": p.get("Name", ""),
                "driver": p.get("DriverName", ""),
                "port": p.get("PortName", ""),
                "is_default": False,
                "source": "powershell",
            })
    except Exception as e:
        printers.append({"error": str(e)})
    return printers


def get_displays():
    try:
        out = subprocess.check_output(
            [
                "powershell",
                "-NoProfile",
                "-Command",
                "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.Screen]::AllScreens | Select-Object DeviceName,Primary,Bounds | ConvertTo-Json",
            ],
            text=True,
            timeout=8,
        )
        return out.strip()
    except Exception as e:
        return f"Unavailable ({e})"


def get_serial_and_usb():
    try:
        out = subprocess.check_output(
            [
                "powershell",
                "-NoProfile",
                "-Command",
                "Get-PnpDevice -PresentOnly | Where-Object { $_.Class -in @('Ports','Printer','USBPrint','POS','HIDClass') } | Select-Object Class,FriendlyName,Status | Format-Table -AutoSize | Out-String",
            ],
            text=True,
            timeout=8,
        )
        return out.strip()
    except Exception as e:
        return f"Unavailable ({e})"


def send_raw_bytes(printer_name: str, payload: bytes):
    try:
        import win32print  # type: ignore

        handle = win32print.OpenPrinter(printer_name)
        try:
            win32print.StartDocPrinter(handle, 1, ("SmashBros Hardware Test", None, "RAW"))
            try:
                win32print.StartPagePrinter(handle)
                win32print.WritePrinter(handle, payload)
                win32print.EndPagePrinter(handle)
            finally:
                win32print.EndDocPrinter(handle)
        finally:
            win32print.ClosePrinter(handle)
        return True, "Sent successfully"
    except ImportError:
        return False, "pywin32 is not installed yet. Run Install_SmashBros_POS.bat first."
    except Exception as e:
        return False, str(e)


def build_test_receipt() -> bytes:
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    lines = [
        ESC_INIT,
        ESC_ALIGN_CENTER,
        ESC_BOLD_ON,
        b"SMASH BROS RESTAURANT\n",
        ESC_BOLD_OFF,
        b"Doha, Qatar | CR: 255458\n",
        b"Tax Card: 5009339524\n",
        b"--------------------------------\n",
        ESC_BOLD_ON,
        b"HARDWARE TEST RECEIPT\n",
        ESC_BOLD_OFF,
        f"Time: {now}\n".encode("ascii", errors="replace"),
        ESC_ALIGN_LEFT,
        b"1x Cheddar Double Meal   66.00\n",
        b"   + Chocolate Shake      0.00\n",
        b"--------------------------------\n",
        ESC_BOLD_ON,
        b"TOTAL (0% VAT)           66.00\n",
        ESC_BOLD_OFF,
        b"\n\n\n",
        ESC_CUT,
    ]
    return b"".join(lines)


def main():
    print("=" * 64)
    print("  SMASH BROS POS — WINDOWS 10 HARDWARE DISCOVERY")
    print("=" * 64)

    printers = get_windows_printers()
    displays = get_displays()
    pnp = get_serial_and_usb()

    report_lines = [
        f"Smash Bros Hardware Report — {datetime.now().isoformat()}",
        f"OS: {platform.platform()} | Python: {sys.version.split()[0]}",
        "",
        "--- INSTALLED PRINTERS ---",
    ]
    for i, p in enumerate(printers, 1):
        report_lines.append(f"[{i}] {p}")
    report_lines.extend(["", "--- DISPLAYS ---", str(displays), "", "--- PORTS / PRINTER DEVICES ---", str(pnp)])

    report_text = "\n".join(report_lines)
    REPORT_PATH.write_text(report_text, encoding="utf-8")

    print(f"OS: {platform.platform()}")
    print("\nInstalled Printers:")
    valid_printers = [p for p in printers if p.get("name")]
    if not valid_printers:
        print("  (No printers found)")
    for idx, p in enumerate(valid_printers, 1):
        mark = " [DEFAULT]" if p.get("is_default") else ""
        print(f"  {idx}. {p['name']}{mark}")

    print(f"\nSaved full diagnostic report to:\n  {REPORT_PATH}")

    if not sys.stdin.isatty():
        return

    while True:
        print("\nActions:")
        print("  [1] Print Test 80mm Receipt")
        print("  [2] Kick / Pop Cash Drawer")
        print("  [0] Exit")
        choice = input("Choose action: ").strip()
        if choice == "0" or choice == "":
            break
        if choice in ("1", "2"):
            if not valid_printers:
                print("No Windows printers available to test.")
                continue
            sel = input(f"Enter printer number (1-{len(valid_printers)}): ").strip()
            try:
                pname = valid_printers[int(sel) - 1]["name"]
            except Exception:
                print("Invalid printer selection.")
                continue
            payload = build_test_receipt() if choice == "1" else DRAWER_KICK
            ok, msg = send_raw_bytes(pname, payload)
            print(f"Result ({pname}): {msg}")


if __name__ == "__main__":
    main()
