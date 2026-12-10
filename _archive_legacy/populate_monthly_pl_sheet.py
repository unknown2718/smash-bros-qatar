import subprocess
import json

SID = "1mPEyvq9VxJtvFEANPQJdE7T7bOBkcP3Y_2aESJ0f9Rs"
SH_ID = 437633037

payload = [
    {
        "op": "write",
        "range": "'Monthly P&L Summary'!A1:F2",
        "data": [
            ["SMASH BROS RESTAURANT — MONTHLY PROFIT & LOSS (P&L) & COGS STATEMENT", "", "", "", "", ""],
            ["The Universal Periodic Inventory Method: Beginning Stock + Invoices - Ending Stock = Actual COGS", "", "", "", "", ""]
        ]
    },
    {
        "op": "write",
        "range": "'Monthly P&L Summary'!A4:F9",
        "data": [
            ["SECTION 1: MONTHLY SALES REVENUE", "", "", "KPI SUMMARY", "", ""],
            ["In-Store Takeaway & Curbside (0% commission)", 48000, "", "Total Gross Revenue", "=B7", ""],
            ["Talabat & Snoonu Delivery Sales (22% cut)", 34000, "", "Net Cash Received", "=B9", ""],
            ["B2B Corporate Catering / West Bay Orders", 4500, "", "Actual Food Cost %", "=B21/B7", ""],
            ["TOTAL GROSS REVENUE", "=B5+B6+B7", "", "Gross Margin %", "=(B9-B21)/B7", ""],
            ["Less: Aggregator Commissions (22% on Delivery)", "=-B6*0.22", "", "Net Cash Profit %", "=B36/B7", ""],
        ]
    },
    {
        "op": "write",
        "range": "'Monthly P&L Summary'!A10:F11",
        "data": [
            ["NET REALIZED REVENUE (Cash in Bank)", "=B8+B9", "", "", "", ""],
            ["", "", "", "", "", ""]
        ]
    },
    {
        "op": "write",
        "range": "'Monthly P&L Summary'!A12:F23",
        "data": [
            ["SECTION 2: COST OF GOODS SOLD (THE UNIVERSAL 4-NUMBER COGS FORMULA)", "", "", "AUDIT EXPLANATION FOR OWNERS", "", ""],
            ["1. Beginning Inventory (Physical stock count on 1st of month)", 5000, "", "Food already in fridge from last month", "", ""],
            ["2. Add: Chilled Beef Invoices (Chuck/Brisket blend)", 9800, "", "Fresh meat deliveries during the month", "", ""],
            ["3. Add: Poultry / Chicken Invoices", 2200, "", "Brined chicken thigh fillets", "", ""],
            ["4. Add: Bakery Invoices (Martin's/Americana Potato Buns)", 3600, "", "Burger buns purchased", "", ""],
            ["5. Add: Dairy & Cheese Invoices (Kerrymaid American + Swiss)", 2900, "", "Cheese blocks purchased", "", ""],
            ["6. Add: Frozen Crinkle Fries & Deep Frying Oil", 3100, "", "Lamb Weston fries & 18L oil tins", "", ""],
            ["7. Add: Packaging Invoices (Hotpack Gable Boxes & Wraps)", 2800, "", "Custom boxes and wraps used", "", ""],
            ["TOTAL RAW FOOD & PACKAGING AVAILABLE FOR SALE", "=SUM(B13:B19)", "", "Beg Stock + Invoices", "", ""],
            ["Less: Ending Inventory (Physical stock count on 30th of month)", -5400, "", "Food still sitting in fridge at midnight", "", ""],
            ["TOTAL ACTUAL MONTHLY COGS (FOOD & PACKAGING USED)", "=B20+B21", "", "The EXACT food cost that left your kitchen!", "", ""],
            ["ACTUAL FOOD COST PERCENTAGE", "=B22/B8", "", "Gold Standard Benchmark: 28% to 32%", "", ""]
        ]
    },
    {
        "op": "write",
        "range": "'Monthly P&L Summary'!A24:F26",
        "data": [
            ["SECTION 3: GROSS OPERATING PROFIT", "", "", "", "", ""],
            ["GROSS OPERATING PROFIT", "=B10-B22", "", "Net Realized Revenue minus Actual Food Cost", "", ""],
            ["GROSS MARGIN %", "=B25/B8", "", "", "", ""]
        ]
    },
    {
        "op": "write",
        "range": "'Monthly P&L Summary'!A27:F37",
        "data": [
            ["SECTION 4: OPERATING OVERHEAD (FIXED OPEX & FOUNDERS SALARIES)", "", "", "", "", ""],
            ["Kiosk & Patio Rent (QSC Gate 4 • 100% Utilities Included)", 10000, "", "Locked flat tenancy rent", "", ""],
            ["Commercial Startup Loan Installment", 2300, "", "Repaying QAR 50k startup facility", "", ""],
            ["Owner Management Draw / Salary (You)", 4000, "", "Full-time general management salary", "", ""],
            ["Kitchen Lead / Line Cook Salary (Brother)", 4000, "", "Full-time kitchen production salary", "", ""],
            ["Hyper-Local Digital Marketing (Meta/TikTok Ads)", 1700, "", "Geo-targeted ads in Dafna/West Bay", "", ""],
            ["POS Terminal Software, Cloud SIM & Bank Fees", 700, "", "Foodics software, receipt paper, 4G SIM", "", ""],
            ["Cleaning Chemicals, Grease Trap & Municipal Sundries", 500, "", "Daily chemicals, trash bags, oil disposal", "", ""],
            ["TOTAL MONTHLY OPERATING OVERHEAD (OPEX)", "=SUM(B28:B34)", "", "Total fixed overhead + salaries", "", ""],
            ["", "", "", "", "", ""],
            ["SECTION 5: NET CASH PROFIT (BOTTOM LINE)", "", "", "", "", ""]
        ]
    },
    {
        "op": "write",
        "range": "'Monthly P&L Summary'!A38:F40",
        "data": [
            ["NET OPERATING CASH PROFIT (PURE DIVIDEND IN BANK)", "=B25-B35", "", "100% Pure retained business cash!", "", ""],
            ["NET PROFIT MARGIN %", "=B38/B8", "", "Healthy F&B Margin Benchmark: >20%", "", ""],
            ["TOTAL MONTHLY CASH TO YOU & YOUR BROTHER", "=B38+B30+B31", "", "Founders Salaries (8k) + Business Net Profit!", "", ""]
        ]
    }
]

with open("populate_monthly_pl_payload.json", "w", encoding="utf-8") as f:
    json.dump(payload, f, indent=2)

cmd = f"gsheets mutate batch {SID} -f populate_monthly_pl_payload.json"
res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
print("Return code:", res.returncode)
print("STDOUT:", res.stdout)
print("STDERR:", res.stderr)
