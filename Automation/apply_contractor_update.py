import sys
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

sys.stdout.reconfigure(encoding='utf-8')
wb = openpyxl.load_workbook('SmashBros_50k_Startup_Budget.xlsx', data_only=False)

# -------------------------------------------------------------------------
# 1. UPDATE '50k Startup Budget'
# -------------------------------------------------------------------------
ws = wb['50k Startup Budget']

# Styling references
font_data = Font(name='Arial', size=9)
font_bold = Font(name='Arial', size=9, bold=True)
thin_border = Border(
    left=Side(style='thin', color='CBD5E1'),
    right=Side(style='thin', color='CBD5E1'),
    top=Side(style='thin', color='CBD5E1'),
    bottom=Side(style='thin', color='CBD5E1')
)
fill_zebra = PatternFill(fill_type='solid', start_color='F8FAFC', end_color='F8FAFC')
fill_amber = PatternFill(fill_type='solid', start_color='FFF2CC', end_color='FFF2CC')
fill_green = PatternFill(fill_type='solid', start_color='E6F4EA', end_color='E6F4EA')

align_left = Alignment(horizontal='left', vertical='center')
align_right = Alignment(horizontal='right', vertical='center')
align_center = Alignment(horizontal='center', vertical='center')

# Insert a new row at row 19 for Epoxy Flooring Material
ws.insert_rows(19)

# Row 18: Contractor Turnkey Labor
ws.cell(row=18, column=1, value="2. Façade & Perimeter").alignment = align_left
ws.cell(row=18, column=2, value="Contractor Turnkey Labor (Signage, Shinko, Furniture & Epoxy)").alignment = align_left
c18 = ws.cell(row=18, column=3, value=2500)
c18.alignment = align_right
c18.number_format = '#,##0'
ws.cell(row=18, column=4, value="All-inclusive turnkey labor: Signage box mounting, under-window Shinko cladding & paint, 7 drum tables + 1 long bar build & paint, and epoxy floor application").alignment = align_left
ws.cell(row=18, column=5, value="Locked Contractor").alignment = align_center
ws.cell(row=18, column=6, value="LOCKED QAR 2,500").alignment = align_center
ws.cell(row=18, column=7, value="Agreed flat labor rate QAR 2,500 covering entire scope. Owner supplies scrap materials & epoxy.").alignment = align_left

for c in range(1, 8):
    cell = ws.cell(row=18, column=c)
    cell.font = font_bold if c in [2, 3, 6] else font_data
    cell.border = thin_border
    cell.fill = fill_green

# Row 19: Epoxy Flooring Material
ws.cell(row=19, column=1, value="2. Façade & Perimeter").alignment = align_left
ws.cell(row=19, column=2, value="Epoxy Flooring Material (Kitchen & Counter Floor)").alignment = align_left
c19 = ws.cell(row=19, column=3, value=700)
c19.alignment = align_right
c19.number_format = '#,##0'
ws.cell(row=19, column=4, value="20 m² high-durability commercial food-grade epoxy resin coating @ QAR 35/m² (All labor included in Row 18 contractor package)").alignment = align_left
ws.cell(row=19, column=5, value="Building Supply / Sana'iya").alignment = align_center
ws.cell(row=19, column=6, value="MATERIAL SPEC").alignment = align_center
ws.cell(row=19, column=7, value="Washable seamless floor mandatory for Baladiya commercial licensing. 20 m² @ QAR 35/m² = QAR 700.").alignment = align_left

for c in range(1, 8):
    cell = ws.cell(row=19, column=c)
    cell.font = font_bold if c in [2, 3, 6] else font_data
    cell.border = thin_border
    cell.fill = fill_zebra

# Note: After inserting row 19, previous Row 28 (Patio Furniture) is now Row 29!
# Let's update Row 29 (Patio Materials & Tolix Stools):
ws.cell(row=29, column=1, value="4. Smallwares & Seating").alignment = align_left
ws.cell(row=29, column=2, value="Patio Drums, Shinko, Wood Tops & Stools (Materials Only)").alignment = align_left
c29 = ws.cell(row=29, column=3, value=2310)
c29.alignment = align_right
c29.number_format = '#,##0'
ws.cell(row=29, column=4, value="Owner-provided materials: 12 scrap barrels (QAR 420) + 4 Shinko plates (QAR 120) + 4 plywood sheets (QAR 520) + paint/primer (QAR 250) + 16-20 Tolix bar stools (QAR 1,000)").alignment = align_left
ws.cell(row=29, column=5, value="Scrap Shops (Najma / Sana'iya)").alignment = align_center
ws.cell(row=29, column=6, value="MATERIALS LOCKED").alignment = align_center
ws.cell(row=29, column=7, value="Barrels H85/D60 @ QAR 35, Plywood 240x120 @ QAR 130, Shinko 4x1m @ QAR 30, Stools @ QAR 50-60. Contractor executes all cutting, assembly & painting.").alignment = align_left

for c in range(1, 8):
    cell = ws.cell(row=29, column=c)
    cell.font = font_bold if c in [2, 3, 6] else font_data
    cell.border = thin_border

# Update Total Row 32 (previously 31):
ws.cell(row=32, column=1, value="TOTAL COMMITTED STARTUP CAPEX").alignment = align_left
ws.cell(row=32, column=3, value="=SUM(C8:C31)")
ws.cell(row=32, column=4, value='= TEXT(C32/50000, "0.0%") & " of Loan"')

# Update Header Summary Cells D5 and F5
ws.cell(row=5, column=4, value='= "QAR " & TEXT(C32, "#,##0")')
ws.cell(row=5, column=6, value='= "QAR " & TEXT(50000 - C32, "#,##0")')

print("50k Startup Budget sheet updated!")

# -------------------------------------------------------------------------
# 2. UPDATE 'Project Dossier'
# -------------------------------------------------------------------------
ws_d = wb['Project Dossier']
ws_d.cell(row=24, column=2, value="QAR 38,680 (77.4% of QAR 50k loan)")
ws_d.cell(row=25, column=2, value="QAR 11,320 (Pure cash remaining in bank account on opening day)")
ws_d.cell(row=33, column=2, value="Turnkey Contractor Package locked at QAR 2,500 (covers all labor for signage, under-window Shinko, 7 drum tables + 1 long bar fabrication & painting, and epoxy floor application). Owner provides materials (scrap barrels, Shinko, plywood, paint, epoxy @ QAR 35/m²).")

print("Project Dossier updated!")

wb.save('SmashBros_50k_Startup_Budget.xlsx')
print("Saved SmashBros_50k_Startup_Budget.xlsx successfully!")
