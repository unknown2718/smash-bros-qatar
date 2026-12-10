import subprocess
import json

SID = "1mPEyvq9VxJtvFEANPQJdE7T7bOBkcP3Y_2aESJ0f9Rs"
SH_ID = 437633037

payload = [
    {
        "op": "write",
        "range": "'Monthly P&L Summary'!H11:L13",
        "data": [
            ["15-MINUTE FRIDGE & DRY STORE STOCK VALUATION (DAY 30)", "", "", "", ""],
            ["Count what you physically see on shelves — Google Sheets auto-calculates total QAR value!", "", "", "", ""],
            ["Inventory Item", "Unit Spec", "Count ✏️ (Type Here)", "Unit Cost (QAR)", "Total Value (QAR) [AUTO]"]
        ]
    },
    {
        "op": "write",
        "range": "'Monthly P&L Summary'!H14:L24",
        "data": [
            ["Chilled Beef Chuck/Brisket", "Kg", 15, 52.00, "=J14*K14"],
            ["Chicken Fillets (Brined)", "Kg", 4, 22.00, "=J15*K15"],
            ["Potato Buns (Martin's/Americana)", "Packs (48 buns)", 3, 86.40, "=J16*K16"],
            ["American Cheese (Kerrymaid)", "Blocks (84 slices)", 2.5, 35.28, "=J17*K17"],
            ["Swiss / Kaşar Melting Cheese", "Kg", 2, 28.00, "=J18*K18"],
            ["Frozen Crinkle Fries", "Bags (2.5 kg)", 6, 24.10, "=J19*K19"],
            ["Commercial Frying Oil", "18 Liter Tins", 2, 75.00, "=J20*K20"],
            ["Beverage Cans (Assorted)", "Cans", 80, 2.00, "=J21*K21"],
            ["All-in-One Gable Boxes", "Boxes", 500, 1.25, "=J22*K22"],
            ["Prepared Sauces & Seasoning", "Lump Sum Batch", 1, 150.00, "=J23*K23"],
            ["TOTAL ENDING INVENTORY VALUE (QAR)", "", "", "", "=SUM(L14:L23)"]
        ]
    },
    {
        "op": "write",
        "range": "'Monthly P&L Summary'!B21",
        "data": [
            ["=-L24"]
        ]
    }
]

with open("add_fridge_valuation_payload.json", "w", encoding="utf-8") as f:
    json.dump(payload, f, indent=2)

cmd = f"gsheets mutate batch {SID} -f add_fridge_valuation_payload.json"
res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
print("Return code:", res.returncode)
print("STDOUT:", res.stdout)
print("STDERR:", res.stderr)
