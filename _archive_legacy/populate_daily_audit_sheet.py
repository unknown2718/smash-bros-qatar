import subprocess
import json

SID = "1mPEyvq9VxJtvFEANPQJdE7T7bOBkcP3Y_2aESJ0f9Rs"
SH_ID = 1861484289

# Data payload for 'Daily Audit & Wastage'
payload = [
    {
        "op": "write",
        "range": "'Daily Audit & Wastage'!A1:H2",
        "data": [
            ["SMASH BROS RESTAURANT — DAILY AUDIT, PROMOS & WASTAGE LOG", "", "", "", "", "", "", ""],
            ["Track In-Store/Delivery Sales, Free Influencer Meals, QSC Courtesy, Staff Meals & Waste (No Coding Required)", "", "", "", "", "", "", ""]
        ]
    },
    {
        "op": "write",
        "range": "'Daily Audit & Wastage'!A4:H7",
        "data": [
            ["Shift Date", "2026-12-01", "Shift Manager", "Owner / Brother", "Day Type", "Normal (45 meals)", "", ""],
            ["In-Store Gross Sales", "4200", "Delivery Gross (Talabat)", "2800", "Total Gross Sales", "=B5+D5", "", ""],
            ["Talabat 22% Cut", "=D5*0.22", "Net Cash Payout", "=B5+(D5*0.78)", "Food Cost Target (30%)", "=F5*0.30", "", ""],
            ["Actual Food Cost Incurred", "2140", "Net Operating Margin", "=(D6-B7)/F5", "Food Cost % Status", "=B7/F5", "", ""]
        ]
    },
    {
        "op": "write",
        "range": "'Daily Audit & Wastage'!A9:H16",
        "data": [
            ["SECTION 1: PROMOTIONAL, COURTESY & FREE MEALS LOG (NON-REVENUE DISPATCH)", "", "", "", "", "", "", ""],
            ["Ticket # / Time", "Item Given / Description", "Qty", "Reason Code", "Recipient & Campaign Notes", "Unit COGS (QAR)", "Total Cost (QAR)", "Accounting Destination"],
            ["#0042 • 13:30", "Hero Classic Double Meal Box", 2, "Influencer / PR Tasting", "@qatarfoodies (Filmed kitchen smash reel)", 16.39, "=C11*F11", "Marketing Budget"],
            ["#0078 • 15:15", "Classic Single Smash Burger", 4, "QSC Management Courtesy", "Stadium Security Leads (Matchday prep)", 7.64, "=C12*F12", "PR & Tenancy Goodwill"],
            ["#0120 • 18:45", "Hero Classic Double Meal Box", 2, "Staff Meal / Founders", "Owner & Brother Shift Dinner", 16.39, "=C13*F13", "Staff Welfare"],
            ["#0165 • 20:10", "50% Off Bounce-Back Voucher", 6, "Opening Promotion", "Customers redeeming opening voucher", 8.00, "=C14*F14", "Marketing Promotion"],
            ["#0192 • 21:30", "Custom Catering / Off-Menu Box", 1, "Off-Menu Catering Box", "West Bay Office Lunch (10 sandos billed QAR 450)", 120.00, "=C15*F15", "B2B Catering Revenue"],
            ["TOTAL PROMOTIONAL & COMPED FOOD", "", "=SUM(C11:C15)", "", "", "", "=SUM(G11:G15)", "Allocated to Marketing & Goodwill"]
        ]
    },
    {
        "op": "write",
        "range": "'Daily Audit & Wastage'!A18:H25",
        "data": [
            ["SECTION 2: KITCHEN WASTE, BURNT PATTIES & SPOILAGE LOG", "", "", "", "", "", "", ""],
            ["Time", "Ingredient / Item Wasted", "Qty / Unit", "Cause of Waste", "Station / Staff Initials", "Unit Cost (QAR)", "Total Loss (QAR)", "Corrective Action Taken"],
            ["14:20", "Angus Beef Patty (75g)", "2 patties", "Burnt on griddle during rush", "Line Cook A", 3.90, "=3.90*2", "Recalibrated griddle zone temp to 200°C"],
            ["17:40", "Martin's Potato Bun", "3 buns", "Torn bun / dropped during toast", "Assembly Cook", 1.80, "=1.80*3", "Adjusted carousel toaster tension"],
            ["23:15", "Warm Cheddar Cheese Sauce", "0.5 Liter", "End-of-day bain-marie discard", "Kitchen Lead", 9.00, "=9.00*1", "Batch size reduced to 1.5L on weekdays"],
            ["TOTAL KITCHEN SHRINKAGE & WASTE", "", "", "", "", "", "=SUM(G20:G22)", "Deducted from Shift Performance"]
        ]
    }
]

with open("populate_daily_audit_payload.json", "w", encoding="utf-8") as f:
    json.dump(payload, f, indent=2)

cmd = f"gsheets mutate batch {SID} -f populate_daily_audit_payload.json"
res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
print("Return code:", res.returncode)
print("STDOUT:", res.stdout)
print("STDERR:", res.stderr)
