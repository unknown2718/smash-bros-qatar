import subprocess
import json

SID = "1mPEyvq9VxJtvFEANPQJdE7T7bOBkcP3Y_2aESJ0f9Rs"

payload = [
    {
        "op": "write",
        "range": "'Project Dossier'!A24:B31",
        "data": [
            ["Total Committed Startup Capex", "QAR 36,530 (73.1% of QAR 50k loan)"],
            ["Day 1 Liquid Cash Safety Buffer", "QAR 13,470 (Pure cash remaining in bank account on opening day)"],
            ["Average Combo Retail Price", "QAR 54.00 (Hero Double Smash Meal + Crinkle Fries + Drink)"],
            ["Direct Cost of Goods (COGS)", "QAR 16.39 (Double 150g Angus beef, Martin's bun, double cheese, fries, drink, gable box)"],
            ["Gross Profit per Combo", "QAR 37.61 (69.6% Gross Margin / 30.4% Food Cost)"],
            ["Facility Breakeven Volume", "11 to 12 combos/day covers Rent + Loan + Utilities (QAR 13,000/mo)"],
            ["True Operational Breakeven", "21 to 22 combos/day covers Full OPEX including QAR 8k Salaries + QAR 1.7k Marketing (QAR 22.7k/mo)"],
            ["Matchday Profit Surge", "120 to 200+ combos per match window generates QAR 4,500 – 7,500 net profit in 4 hours!"]
        ]
    }
]

with open("sync_dossier_payload.json", "w", encoding="utf-8") as f:
    json.dump(payload, f, indent=2)

cmd = f"gsheets mutate batch {SID} -f sync_dossier_payload.json"
res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
print("Return code:", res.returncode)
print("STDOUT:", res.stdout)
print("STDERR:", res.stderr)
