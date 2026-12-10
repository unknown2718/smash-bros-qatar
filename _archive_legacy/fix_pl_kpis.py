import subprocess
import json

SID = "1mPEyvq9VxJtvFEANPQJdE7T7bOBkcP3Y_2aESJ0f9Rs"
SH_ID = 437633037

# 1. Correct the KPI Summary formulas in Column E
# B5 = In-Store, B6 = Talabat, B7 = Catering, B8 = Gross Rev, B9 = Talabat cut, B10 = Net Rev
# B22 = Total Actual COGS, B23 = Food Cost %
# B25 = Gross Profit, B26 = Gross Margin %
# B35 = Total OPEX, B38 = Net Profit, B39 = Net Margin %
payload = [
    {
        "op": "write",
        "range": "'Monthly P&L Summary'!D4:F9",
        "data": [
            ["KPI SUMMARY", "", "STATUS"],
            ["Total Gross Revenue", "=B8", "100% Sales"],
            ["Net Cash Received", "=B10", "After 22% Cut"],
            ["Actual Food Cost %", "=B23", "Target: <30%"],
            ["Gross Profit Margin %", "=B26", "Target: >65%"],
            ["Net Cash Profit %", "=B39", "Target: >30%"]
        ]
    },
    {
        "op": "write",
        "range": "'Monthly P&L Summary'!C4:C7",
        "data": [
            ["(Type from POS)"],
            ["(Type from POS)"],
            ["(Type from POS)"],
            ["[AUTOMATIC]"]
        ]
    },
    {
        "op": "write",
        "range": "'Monthly P&L Summary'!C13:C21",
        "data": [
            ["(Count on Day 1)"],
            ["(Supplier Invoice)"],
            ["(Supplier Invoice)"],
            ["(Supplier Invoice)"],
            ["(Supplier Invoice)"],
            ["(Supplier Invoice)"],
            ["(Supplier Invoice)"],
            ["[AUTOMATIC]"],
            ["(Count on Day 30)"]
        ]
    }
]

with open("fix_pl_kpis_payload.json", "w", encoding="utf-8") as f:
    json.dump(payload, f, indent=2)

cmd = f"gsheets mutate batch {SID} -f fix_pl_kpis_payload.json"
res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
print("Return code:", res.returncode)
print("STDOUT:", res.stdout)
print("STDERR:", res.stderr)
