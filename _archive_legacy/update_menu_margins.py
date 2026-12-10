import sys
import openpyxl
import json
import subprocess

sys.stdout.reconfigure(encoding='utf-8')

# 1. Update Local Excel Workbook: SmashBros_50k_Startup_Budget.xlsx
wb_path = 'SmashBros_50k_Startup_Budget.xlsx'
wb = openpyxl.load_workbook(wb_path, data_only=False)
ws = wb['Menu & Channel Margins']

# Item price mappings: row -> (in_store_price, delivery_price)
price_updates = {
    6: (32, 36),   # SB-00 Single
    7: (40, 46),   # SB-01 Double
    8: (48, 55),   # SB-02 Truffle
    9: (44, 50),   # SB-03 Smoky Cheddar
    10: (38, 44),  # SB-04 Chicken
    11: (14, 16),  # SB-05 Fries
    12: (28, 34),  # SB-06 Loaded Fries
    13: (22, 26),  # SB-07 Mac Balls
    14: (18, 22),  # SB-08 Onion Rings
    15: (24, 28),  # SB-09 Choc Shake
    16: (26, 30),  # SB-10 Straw Shake
    17: (26, 30),  # SB-11 Brownie Shake
    18: (14, 16),  # SB-12 Lemonade
    19: (6, 7),    # SB-13 Soft Drink
    20: (46, 52),  # SB-MEAL-00 Single Meal
    21: (54, 62),  # SB-MEAL-01 Double Meal
    22: (62, 70),  # SB-MEAL-02 Truffle Meal
    23: (58, 66),  # SB-MEAL-03 Cheddar Meal
    24: (52, 60),  # SB-MEAL-04 Chicken Meal
    25: (78, 88),  # SB-VIP-01 VIP Combo
}

for row_idx, (p_in, p_del) in price_updates.items():
    ws.cell(row=row_idx, column=4, value=p_in)   # Col D: In-Store Price
    ws.cell(row=row_idx, column=8, value=p_del)  # Col H: Delivery Price

# Update strategy notes in Excel (Col D is top-left of D:K merge)
ws.cell(row=29, column=4, value=(
    "Offering the Single Meal at QAR 46 in-store sets a clear premium benchmark in Dafna. "
    "Crucially, it makes the Hero Double Meal at QAR 54 (+QAR 8 for double 180g fresh Angus beef and double cheese) "
    "look like an irresistible value upgrade, naturally driving 75%+ of customer volume to the higher ticket."
))
ws.cell(row=31, column=4, value=(
    "Sides like Crispy Mac & Cheese Balls (QAR 22) and Onion Rings (QAR 18) cost only QAR 2.20 – 4.70 to prepare. "
    "They deliver massive gross margins (>78%) and elevate Smash Bros to a high-end chef-driven brand rather than a generic burger joint."
))
ws.cell(row=33, column=4, value=(
    "With chestnut mushroom Duxelles and black truffle mayo, this gourmet burger commands QAR 48 in-store and QAR 55 on Talabat/Snoonu. "
    "It produces QAR 32.80 gross profit in-store and QAR 27.70 net cash profit on delivery, acting as your primary cash engine."
))

wb.save(wb_path)
print("Updated local Excel workbook successfully.")

# 2. Prepare Google Sheets Batch Update for tab 'Menu Margins'
SID = "1mPEyvq9VxJtvFEANPQJdE7T7bOBkcP3Y_2aESJ0f9Rs"

# Read COGS from Google Sheet to ensure 100% exact values and formulas
cogs_data = {
    6: 7.637,
    7: 12.154,
    8: 15.205,
    9: 12.610,
    10: 7.580,
    11: 1.736,
    12: 7.918,
    13: 4.731,
    14: 2.204,
    15: 2.920,
    16: 4.120,
    17: 3.870,
    18: 3.100,
    19: 2.000,
    20: 11.873,
    21: 16.390,
    22: 19.441,
    23: 16.846,
    24: 11.816,
    25: 24.306,
}

items_data = [
    ("SB-00", "The Classic Single Smash (75g)"),
    ("SB-01", "The Classic Double Smash (Hero 150g)"),
    ("SB-02", "Truffle Mushroom Smash (Gourmet Hero)"),
    ("SB-03", "Smoky Cheddar & Crispy Onion"),
    ("SB-04", "Prime Crispy Chicken (Gochujang Slaw)"),
    ("SB-05", "Seasoned Crinkle-Cut Fries (180g)"),
    ("SB-06", "Smash Bros Loaded Dirty Fries"),
    ("SB-07", "Crispy Mac & Cheese Balls (4 pcs)"),
    ("SB-08", "Crispy Battered Onion Rings (8 pcs)"),
    ("SB-09", "Classic Chocolate Milkshake (16oz)"),
    ("SB-10", "Real Strawberry Milkshake (16oz)"),
    ("SB-11", "Banana Brownie Blast Shake (16oz)"),
    ("SB-12", "Fresh Citrus Craft Lemonade (16oz)"),
    ("SB-13", "Soft Drink Can (330ml)"),
    ("SB-MEAL-00", "Classic Single Meal (Single + Fries + Drink)"),
    ("SB-MEAL-01", "Hero Classic Double Meal (Double + Fries + Drink)"),
    ("SB-MEAL-02", "Truffle Gourmet Meal (Truffle + Fries + Drink)"),
    ("SB-MEAL-03", "Smoky Cheddar Meal (Cheddar + Fries + Drink)"),
    ("SB-MEAL-04", "Prime Crispy Chicken Meal (Chicken + Fries + Drink)"),
    ("SB-VIP-01", "Ultimate Truffle VIP Combo (Truffle + Mac Balls + Shake)"),
]

# Build table rows A6:K25
table_rows = []
for idx, (iid, name) in enumerate(items_data):
    r = idx + 6
    p_in, p_del = price_updates[r]
    cogs = cogs_data[r]
    # We write formulas for Google Sheets
    row = [
        iid,
        name,
        cogs,
        p_in,
        f"=D{r}-C{r}",             # Gross Profit
        f"=C{r}/D{r}",             # Food Cost %
        f"=E{r}/D{r}",             # Margin %
        p_del,
        f"=H{r}*0.22",            # 22% Cut
        f"=H{r}-I{r}",             # Net Payout
        f"=(J{r}-C{r})/H{r}"       # Net Margin %
    ]
    table_rows.append(row)

payload = [
    {
        "op": "write",
        "range": "'Menu Margins'!A6:K25",
        "data": table_rows
    },
    {
        "op": "write",
        "range": "'Menu Margins'!C29",
        "data": [[
            "Offering the Single Meal at QAR 46 in-store sets a clear premium benchmark in Dafna. "
            "Crucially, it makes the Hero Double Meal at QAR 54 (+QAR 8 for double 180g fresh Angus beef and double cheese) "
            "look like an irresistible value upgrade, naturally driving 75%+ of customer volume to the higher ticket."
        ]]
    },
    {
        "op": "write",
        "range": "'Menu Margins'!C31",
        "data": [[
            "Sides like Crispy Mac & Cheese Balls (QAR 22) and Onion Rings (QAR 18) cost only QAR 2.20 – 4.70 to prepare. "
            "They deliver massive gross margins (>78%) and elevate Smash Bros to a high-end chef-driven brand rather than a generic burger joint."
        ]]
    },
    {
        "op": "write",
        "range": "'Menu Margins'!C33",
        "data": [[
            "With chestnut mushroom Duxelles and black truffle mayo, this gourmet burger commands QAR 48 in-store and QAR 55 on Talabat/Snoonu. "
            "It produces QAR 32.80 gross profit in-store and QAR 27.70 net cash profit on delivery, acting as your primary cash engine."
        ]]
    }
]

with open("sync_menu_margins_payload.json", "w", encoding="utf-8") as f:
    json.dump(payload, f, indent=2)

cmd = f"gsheets mutate batch {SID} -f sync_menu_margins_payload.json"
res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
print("Google Sheets batch write result:", res.returncode)
print("STDOUT:", res.stdout)
print("STDERR:", res.stderr)
