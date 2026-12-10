import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

wb_path = "SmashBros_50k_Startup_Budget.xlsx"
wb = openpyxl.load_workbook(wb_path)

if "Daily Audit & Wastage" in wb.sheetnames:
    del wb["Daily Audit & Wastage"]

ws = wb.create_sheet(title="Daily Audit & Wastage")
ws.views.sheetView[0].showGridLines = True

navy_fill = PatternFill(start_color="1E222B", end_color="1E222B", fill_type="solid")
corten_fill = PatternFill(start_color="A84A28", end_color="A84A28", fill_type="solid")
slate_fill = PatternFill(start_color="3B6D81", end_color="3B6D81", fill_type="solid")
header_fill = PatternFill(start_color="2C323F", end_color="2C323F", fill_type="solid")
yellow_fill = PatternFill(start_color="FEF3C7", end_color="FEF3C7", fill_type="solid")
red_fill = PatternFill(start_color="FEE2E2", end_color="FEE2E2", fill_type="solid")

font_title = Font(name="Calibri", size=14, bold=True, color="FFFFFF")
font_sub = Font(name="Calibri", size=10, italic=True, color="CBD5E1")
font_header = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
font_bold = Font(name="Calibri", size=10, bold=True, color="131415")
font_regular = Font(name="Calibri", size=10, color="131415")

thin_border = Border(
    left=Side(style='thin', color='E2E8F0'),
    right=Side(style='thin', color='E2E8F0'),
    top=Side(style='thin', color='E2E8F0'),
    bottom=Side(style='thin', color='E2E8F0')
)

ws.merge_cells("A1:H1")
ws["A1"] = "SMASH BROS RESTAURANT — DAILY AUDIT, PROMOS & WASTAGE LOG"
ws["A1"].font = font_title
ws["A1"].fill = navy_fill
ws["A1"].alignment = Alignment(horizontal="center", vertical="center")

ws.merge_cells("A2:H2")
ws["A2"] = "Track In-Store/Delivery Sales, Free Influencer Meals, QSC Courtesy, Staff Meals & Waste (No Coding Required)"
ws["A2"].font = font_sub
ws["A2"].fill = navy_fill
ws["A2"].alignment = Alignment(horizontal="center", vertical="center")

# Daily Financial Strip (Rows 4-7)
data_strip = [
    ["Shift Date", "2026-12-01", "Shift Manager", "Owner / Brother", "Day Type", "Normal (45 meals)", "", ""],
    ["In-Store Gross Sales", 4200, "Delivery Gross (Talabat)", 2800, "Total Gross Sales", "=B5+D5", "", ""],
    ["Talabat 22% Cut", "=D5*0.22", "Net Cash Payout", "=B5+(D5*0.78)", "Food Cost Target (30%)", "=F5*0.30", "", ""],
    ["Actual Food Cost Incurred", 2140, "Net Operating Margin", "=(D6-B7)/F5", "Food Cost % Status", "=B7/F5", "", ""]
]

for r_idx, r_data in enumerate(data_strip, 4):
    for c_idx, val in enumerate(r_data, 1):
        cell = ws.cell(row=r_idx, column=c_idx, value=val)
        cell.font = font_regular
        cell.border = thin_border
        if c_idx in [1, 3, 5]:
            cell.font = font_bold
            cell.fill = PatternFill(start_color="F1F5F9", end_color="F1F5F9", fill_type="solid")

# Section 1: Promos & Free Meals (Rows 9-16)
ws.merge_cells("A9:H9")
ws["A9"] = "SECTION 1: PROMOTIONAL, COURTESY & FREE MEALS LOG (NON-REVENUE DISPATCH)"
ws["A9"].font = font_header
ws["A9"].fill = corten_fill

h1 = ["Ticket # / Time", "Item Given / Description", "Qty", "Reason Code", "Recipient & Campaign Notes", "Unit COGS (QAR)", "Total Cost (QAR)", "Accounting Destination"]
for c_idx, h in enumerate(h1, 1):
    cell = ws.cell(row=10, column=c_idx, value=h)
    cell.font = font_header
    cell.fill = header_fill
    cell.alignment = Alignment(horizontal="center", vertical="center")

promos_data = [
    ["#0042 • 13:30", "Hero Classic Double Meal Box", 2, "Influencer / PR Tasting", "@qatarfoodies (Filmed kitchen smash reel)", 16.39, "=C11*F11", "Marketing Budget"],
    ["#0078 • 15:15", "Classic Single Smash Burger", 4, "QSC Management Courtesy", "Stadium Security Leads (Matchday prep)", 7.64, "=C12*F12", "PR & Tenancy Goodwill"],
    ["#0120 • 18:45", "Hero Classic Double Meal Box", 2, "Staff Meal / Founders", "Owner & Brother Shift Dinner", 16.39, "=C13*F13", "Staff Welfare"],
    ["#0165 • 20:10", "50% Off Bounce-Back Voucher", 6, "Opening Promotion", "Customers redeeming opening voucher", 8.00, "=C14*F14", "Marketing Promotion"],
    ["#0192 • 21:30", "Custom Catering / Off-Menu Box", 1, "Off-Menu Catering Box", "West Bay Office Lunch (10 sandos billed QAR 450)", 120.00, "=C15*F15", "B2B Catering Revenue"],
    ["TOTAL PROMOTIONAL & COMPED FOOD", "", "=SUM(C11:C15)", "", "", "", "=SUM(G11:G15)", "Allocated to Marketing & Goodwill"]
]

for r_idx, r_data in enumerate(promos_data, 11):
    for c_idx, val in enumerate(r_data, 1):
        cell = ws.cell(row=r_idx, column=c_idx, value=val)
        cell.font = font_regular
        cell.border = thin_border
        if r_idx == 16:
            cell.font = font_bold
            cell.fill = yellow_fill

# Section 2: Waste & Spoilage (Rows 18-23)
ws.merge_cells("A18:H18")
ws["A18"] = "SECTION 2: KITCHEN WASTE, BURNT PATTIES & SPOILAGE LOG"
ws["A18"].font = font_header
ws["A18"].fill = slate_fill

h2 = ["Time", "Ingredient / Item Wasted", "Qty / Unit", "Cause of Waste", "Station / Staff Initials", "Unit Cost (QAR)", "Total Loss (QAR)", "Corrective Action Taken"]
for c_idx, h in enumerate(h2, 1):
    cell = ws.cell(row=19, column=c_idx, value=h)
    cell.font = font_header
    cell.fill = header_fill
    cell.alignment = Alignment(horizontal="center", vertical="center")

waste_data = [
    ["14:20", "Angus Beef Patty (75g)", "2 patties", "Burnt on griddle during rush", "Line Cook A", 3.90, "=3.90*2", "Recalibrated griddle zone temp to 200°C"],
    ["17:40", "Martin's Potato Bun", "3 buns", "Torn bun / dropped during toast", "Assembly Cook", 1.80, "=1.80*3", "Adjusted carousel toaster tension"],
    ["23:15", "Warm Cheddar Cheese Sauce", "0.5 Liter", "End-of-day bain-marie discard", "Kitchen Lead", 9.00, "=9.00*1", "Batch size reduced to 1.5L on weekdays"],
    ["TOTAL KITCHEN SHRINKAGE & WASTE", "", "", "", "", "", "=SUM(G20:G22)", "Deducted from Shift Performance"]
]

for r_idx, r_data in enumerate(waste_data, 20):
    for c_idx, val in enumerate(r_data, 1):
        cell = ws.cell(row=r_idx, column=c_idx, value=val)
        cell.font = font_regular
        cell.border = thin_border
        if r_idx == 23:
            cell.font = font_bold
            cell.fill = red_fill

for col in ws.columns:
    max_len = max(len(str(cell.value or '')) for cell in col if cell.row > 2)
    col_letter = get_column_letter(col[0].column)
    ws.column_dimensions[col_letter].width = max(max_len + 3, 14)

wb.save(wb_path)
print("Updated local SmashBros_50k_Startup_Budget.xlsx with Daily Audit & Wastage tab successfully.")
