import json
import subprocess

payload = [
    {
        "op": "write",
        "range": "'50k Startup Budget'!A4:G5",
        "data": [
            ["TOTAL FIXED LOAN", "", "", "COMMITTED STARTUP CAPEX", "", "LIQUID CASH BUFFER", ""],
            ["QAR 50,000", "", "", "QAR 36,530", "", "QAR 13,470", ""]
        ]
    }
]

with open("fix_kpi_payload.json", "w", encoding="utf-8") as f:
    json.dump(payload, f, indent=2)

cmd = "gsheets mutate batch 1mPEyvq9VxJtvFEANPQJdE7T7bOBkcP3Y_2aESJ0f9Rs -f fix_kpi_payload.json"
res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
print("Return code:", res.returncode)
print("STDOUT:", res.stdout)
print("STDERR:", res.stderr)
