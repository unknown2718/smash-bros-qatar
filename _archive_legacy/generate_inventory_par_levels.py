import sys
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
import csv

sys.stdout.reconfigure(encoding='utf-8')

wb = openpyxl.Workbook()

# Sheet 1: Par-Levels & Ordering Schedule
ws1 = wb.active
ws1.title = "Par-Levels & Order Master"
ws1.views.sheetView[0].showGridLines = True

# Sheet 2: Daily Inventory Count Sheet
ws2 = wb.create_sheet(title="Daily Inventory Count Log")
ws2.views.sheetView[0].showGridLines = True

# Sheet 3: Fryer Oil & Temp Logs
ws3 = wb.create_sheet(title="Oil & Temperature Logs")
ws3.views.sheetView[0].showGridLines = True

# Styling definitions
navy_fill = PatternFill(start_color="1E222B", end_color="1E222B", fill_type="solid")
header_fill = PatternFill(start_color="2C323F", end_color="2C323F", fill_type="solid")
accent_fill = PatternFill(start_color="3B6D81", end_color="3B6D81", fill_type="solid")
corten_fill = PatternFill(start_color="A84A28", end_color="A84A28", fill_type="solid")
alert_fill = PatternFill(start_color="FEF3C7", end_color="FEF3C7", fill_type="solid")
zebra_fill = PatternFill(start_color="F8FAFC", end_color="F8FAFC", fill_type="solid")

font_title = Font(name="Calibri", size=15, bold=True, color="FFFFFF")
font_sub = Font(name="Calibri", size=10, italic=True, color="CBD5E1")
font_header = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
font_bold = Font(name="Calibri", size=10, bold=True, color="131415")
font_regular = Font(name="Calibri", size=10, color="131415")
font_alert = Font(name="Calibri", size=10, bold=True, color="92400E")

thin_border = Border(
    left=Side(style='thin', color='E2E8F0'),
    right=Side(style='thin', color='E2E8F0'),
    top=Side(style='thin', color='E2E8F0'),
    bottom=Side(style='thin', color='E2E8F0')
)

align_center = Alignment(horizontal="center", vertical="center", wrap_text=True)
align_left = Alignment(horizontal="left", vertical="center")
align_right = Alignment(horizontal="right", vertical="center")

# --- POPULATE SHEET 1: PAR-LEVELS & ORDER MASTER ---
ws1.merge_cells("A1:K1")
ws1["A1"] = "SMASH BROS RESTAURANT — MASTER INVENTORY PAR-LEVELS & SOURCING SCHEDULE"
ws1["A1"].font = font_title
ws1["A1"].fill = navy_fill
ws1["A1"].alignment = align_center

ws1.merge_cells("A2:K2")
ws1["A2"] = "Engineered for QSC Kiosk Operations: Normal Days (45 meals/day) + Matchday Surge Buffer (+150 meals in 4h window)"
ws1["A2"].font = font_sub
ws1["A2"].fill = navy_fill
ws1["A2"].alignment = align_center

headers1 = [
    "Item Code", "Item Description", "Category", "Wholesale Pack Size", "Supplier / Source (Doha)", 
    "Normal Daily Par", "Matchday Surge Par", "Reorder Trigger Point", "Delivery Lead Time", "Order Days", "Storage & Shelf Life"
]

ws1.row_dimensions[4].height = 28
for col_idx, h in enumerate(headers1, 1):
    c = ws1.cell(row=4, column=col_idx, value=h)
    c.font = font_header
    c.fill = header_fill
    c.alignment = align_center

par_data = [
    ("ING-01", "80/20 Chilled Beef Chuck/Brisket Blend", "Proteins", "10 kg Vacuum Box", "Chilled Meat Wholesaler (Sana'iya)", "8.0 kg", "25.0 kg", "6.0 kg", "24 Hours", "Sun, Tue, Thu", "1°C - 3°C Chiller | 3 Days Max (Fresh Daily Grind)"),
    ("ING-02", "Fresh Chicken Thigh Fillet (Brined)", "Proteins", "5 kg Vacuum Pack", "Local Poultry Supplier", "3.0 kg", "10.0 kg", "2.0 kg", "24 Hours", "Mon, Wed, Sat", "1°C - 3°C Chiller | 3 Days Max"),
    ("ING-03", "Gourmet Potato Bun / Brioche (Martin's/Americana)", "Bakery", "Pack of 48 Buns", "Americana / Martin's Doha", "2 Packs (96 buns)", "5 Packs (240 buns)", "2 Packs", "48 Hours", "Sun, Wed", "Ambient Dry Shelf | 4 Days (1 Emergency Box in Freezer)"),
    ("ING-04", "Real Melt American Cheese (Kerrymaid/Arla)", "Dairy", "Block of 84 Slices", "Wholesale Dairy Importer", "1 Block (84 sl)", "3 Blocks (252 sl)", "1 Block", "48 Hours", "Mon, Thu", "2°C - 4°C Chiller | 60 Days Sealed"),
    ("ING-05", "Kaşar / Mozzarella Melting Cheese Block", "Dairy", "2.5 kg Block", "Turkish Food Dist. / Sana'iya", "1 Block (2.5 kg)", "2 Blocks (5.0 kg)", "1 Block", "72 Hours", "Weekly (Sun)", "2°C - 4°C Chiller | 45 Days Sealed"),
    ("ING-06", "House Smash Burger Sauce (Prepared)", "Sauces", "2.5 kg Prep Container", "In-House Prep Batch", "1 Container (2.5 kg)", "3 Containers (7.5 kg)", "1 Container", "Internal Prep", "Daily Morning Prep", "2°C - 4°C Prep Chiller | 5 Days"),
    ("ING-07", "Truffle Paste / Truffle Mayo (Prepared)", "Sauces", "1 kg Prep Squeeze Bottle", "In-House Prep Batch", "1 Bottle (1.0 kg)", "2 Bottles (2.0 kg)", "0.5 Bottle", "Internal Prep", "Tue, Fri", "2°C - 4°C Prep Chiller | 7 Days"),
    ("ING-08", "Mushroom Duxelles & Sauté (Prepared)", "Preps", "1 kg Food-Pan Container", "In-House Kitchen Prep", "1 Pan (1.0 kg)", "2.5 Pans (2.5 kg)", "0.5 Pan", "Internal Prep", "Daily Morning Prep", "2°C - 4°C Prep Chiller | 3 Days"),
    ("ING-09", "In-House Warm Cheddar Sauce", "Sauces", "2 Liter Bain-Marie Batch", "In-House Prep Batch", "1 Batch (2.0 L)", "2 Batches (4.0 L)", "1.0 L", "Internal Prep", "Daily Morning Prep", "Hold at 63°C in Warmer | Discard EOD"),
    ("ING-10", "Gochujang Glaze & Slaw Mayo", "Sauces", "2 kg Prep Squeeze Bottle", "In-House Kitchen Prep", "1 Bottle (2.0 kg)", "2 Bottles (4.0 kg)", "0.5 Bottle", "Internal Prep", "Mon, Thu", "2°C - 4°C Prep Chiller | 7 Days"),
    ("ING-11", "Seasoned Crinkle-Cut Frozen Fries", "Frozen", "2.5 kg Bag (4 bags/case)", "Lamb Weston / McCain Dist.", "4 Bags (10 kg)", "12 Bags (30 kg)", "4 Bags", "24 Hours", "Sun, Tue, Thu", "-18°C Deep Freezer | 12 Months"),
    ("ING-12", "High-Smoke Point Commercial Frying Oil", "Dry Store", "18 Liter Tin", "F&B Wholesale Supply", "2 Tins (36 L in use)", "3 Tins (54 L backup)", "1 Tin", "24 Hours", "Weekly (Sat)", "Dry Storage | Filter Daily, Replace every 3-4 Days"),
    ("ING-13", "Dill Pickle Chips (Crinkle Cut)", "Dry Store", "3.8 Liter Commercial Jar", "F&B Importers Doha", "1 Jar (3.8 L)", "2 Jars (7.6 L)", "1 Jar", "48 Hours", "Bi-Weekly", "Ambient Dry, Chilled after opening | 90 Days"),
    ("ING-14", "Vanilla Ice Cream Base (Milkshakes)", "Dairy/Frozen", "5 Liter Tub / Soft-Serve Mix", "Baladna / Local Dairy", "2 Tubs (10 L)", "4 Tubs (20 L)", "1 Tub", "24 Hours", "Sun, Wed", "-18°C Freezer / 2°C Chiller | 14 Days"),
    ("ING-15", "Chocolate, Strawberry & Brownie Purees", "Dry Store", "1 Liter Squeeze Bottles", "Torani / Monin Doha Dist.", "3 Bottles (1 each)", "6 Bottles (2 each)", "1 Bottle", "48 Hours", "Bi-Weekly", "Ambient Dry Store | 6 Months"),
    ("ING-16", "Soft Drink Cans (Pepsi, 7Up, Mirinda, Water)", "Beverage", "Flat of 24 Cans", "Beverage Supplier (Direct)", "3 Flats (72 cans)", "8 Flats (192 cans)", "2 Flats", "48 Hours", "Sun, Wed", "Ambient Dry & Upright Display Chiller"),
    ("PKG-01", "All-in-One Custom Kraft Gable Boxes", "Packaging", "Bundle of 250 Boxes", "Hotpack Qatar / Local Packaging", "2 Bundles (500 pcs)", "4 Bundles (1,000 pcs)", "2 Bundles", "5 Business Days", "Monthly (1st of month)", "Dry Store Shelving | Reorder at 500 pcs"),
    ("PKG-02", "Custom Greaseproof Burger Wraps (30x30cm)", "Packaging", "Pack of 1,000 Sheets", "Hotpack Qatar / Local Packaging", "1 Pack (1,000 sh)", "2 Packs (2,000 sh)", "1 Pack", "5 Business Days", "Monthly", "Dry Store Shelving | Clean & Sealed"),
    ("PKG-03", "Heavyweight Kraft Takeaway Bags", "Packaging", "Bundle of 500 Bags", "Wholesale Packaging Dist.", "1 Bundle (500 pcs)", "2 Bundles (1,000 pcs)", "1 Bundle", "48 Hours", "Bi-Weekly", "Dry Store Shelving"),
    ("PKG-04", "16oz PET Shake Cups, Dome Lids & Jumbo Straws", "Packaging", "Sleeve of 50 Sets", "Wholesale Packaging Dist.", "2 Sleeves (100 sets)", "5 Sleeves (250 sets)", "2 Sleeves", "48 Hours", "Weekly (Sat)", "Dry Store Shelving"),
    ("PKG-05", "2oz Sauce Dip Cups with Lids", "Packaging", "Sleeve of 100 Sets", "Wholesale Packaging Dist.", "2 Sleeves (200 sets)", "4 Sleeves (400 sets)", "2 Sleeves", "48 Hours", "Weekly (Sat)", "Dry Store Shelving"),
]

for row_idx, data in enumerate(par_data, 5):
    ws1.row_dimensions[row_idx].height = 20
    is_zebra = (row_idx % 2 == 0)
    for col_idx, val in enumerate(data, 1):
        c = ws1.cell(row=row_idx, column=col_idx, value=val)
        c.font = font_regular
        c.border = thin_border
        if is_zebra:
            c.fill = zebra_fill
        if col_idx in [1, 4, 6, 7, 8, 9, 10]:
            c.alignment = align_center
        else:
            c.alignment = align_left

# --- POPULATE SHEET 2: DAILY INVENTORY COUNT LOG ---
ws2.merge_cells("A1:I1")
ws2["A1"] = "SMASH BROS RESTAURANT — DAILY CLOSING INVENTORY COUNT LOG"
ws2["A1"].font = font_title
ws2["A1"].fill = navy_fill
ws2["A1"].alignment = align_center

ws2.merge_cells("A2:I2")
ws2["A2"] = "To be completed at 12:00 AM Closing by Kitchen Lead (Brother). Reconciles against POS sales."
ws2["A2"].font = font_sub
ws2["A2"].fill = navy_fill
ws2["A2"].alignment = align_center

headers2 = [
    "Item Code", "Item Description", "Unit of Measure", "Opening Stock (AM)", 
    "Deliveries Received (+)", "Closing Count (PM)", "Actual Used", "Theoretical Used (POS)", "Variance (±)"
]

ws2.row_dimensions[4].height = 28
for col_idx, h in enumerate(headers2, 1):
    c = ws2.cell(row=4, column=col_idx, value=h)
    c.font = font_header
    c.fill = corten_fill
    c.alignment = align_center

sample_count_items = [
    ("ING-01", "80/20 Chilled Beef Chuck/Brisket", "Kg (weight)", 10.0, 10.0, 8.5, "=D5+E5-F5", 11.25, "=G5-H5"),
    ("ING-02", "Fresh Chicken Thigh Fillet", "Kg (weight)", 4.0, 0.0, 2.2, "=D6+E6-F6", 1.80, "=G6-H6"),
    ("ING-03", "Potato Buns (Martin's/Americana)", "Units (buns)", 96, 48, 62, "=D7+E7-F7", 82, "=G7-H7"),
    ("ING-04", "American Cheese Slices", "Slices", 168, 0, 72, "=D8+E8-F8", 96, "=G8-H8"),
    ("ING-05", "Kaşar / Mozzarella Cheese", "Kg (weight)", 2.5, 0.0, 1.8, "=D9+E9-F9", 0.70, "=G9-H9"),
    ("ING-11", "Crinkle-Cut Frozen Fries", "Bags (2.5 kg)", 6.0, 4.0, 4.0, "=D10+E10-F10", 6.0, "=G10-H10"),
    ("ING-12", "Frying Oil 18L Tin", "Tins", 3.0, 0.0, 2.0, "=D11+E11-F11", 1.0, "=G11-H11"),
    ("ING-16", "Beverage Cans (Assorted)", "Cans", 72, 48, 64, "=D12+E12-F12", 56, "=G12-H12"),
    ("PKG-01", "All-in-One Gable Boxes", "Units (boxes)", 650, 0, 568, "=D13+E13-F13", 82, "=G13-H13"),
    ("PKG-04", "16oz Shake Cups & Lids", "Sets", 120, 0, 98, "=D14+E14-F14", 22, "=G14-H14"),
]

for row_idx, item in enumerate(sample_count_items, 5):
    ws2.row_dimensions[row_idx].height = 20
    is_zebra = (row_idx % 2 == 0)
    for col_idx, val in enumerate(item, 1):
        c = ws2.cell(row=row_idx, column=col_idx, value=val)
        c.font = font_regular
        c.border = thin_border
        if is_zebra:
            c.fill = zebra_fill
        if col_idx in [1, 3]:
            c.alignment = align_center
        elif col_idx in [4, 5, 6, 7, 8, 9]:
            c.alignment = align_right
        else:
            c.alignment = align_left

# --- POPULATE SHEET 3: FRYER OIL & TEMP LOGS ---
ws3.merge_cells("A1:H1")
ws3["A1"] = "SMASH BROS RESTAURANT — FOOD SAFETY TEMPERATURE & OIL ROTATION LOG"
ws3["A1"].font = font_title
ws3["A1"].fill = navy_fill
ws3["A1"].alignment = align_center

ws3.merge_cells("A2:H2")
ws3["A2"] = "Mandatory for Baladiya (Ministry of Municipality) Audits. Logged at 11:30 AM Opening & 11:30 PM Closing."
ws3["A2"].font = font_sub
ws3["A2"].fill = navy_fill
ws3["A2"].alignment = align_center

headers3 = [
    "Date / Time", "Checked By", "Prep Chiller (Target 2°-4°C)", "Work Chiller (Target 2°-4°C)", 
    "Deep Freezer (Target -18°C)", "Fryer Oil TPM % (Max 24%)", "Action Taken / Filtered", "Manager Sign-off"
]

ws3.row_dimensions[4].height = 28
for col_idx, h in enumerate(headers3, 1):
    c = ws3.cell(row=4, column=col_idx, value=h)
    c.font = font_header
    c.fill = accent_fill
    c.alignment = align_center

sample_temp_rows = [
    ("2026-12-01 11:30 AM", "Lead Cook", "2.8°C", "3.1°C", "-19.2°C", "11.5%", "Filtered through crumb cone", "VERIFIED"),
    ("2026-12-01 11:30 PM", "Owner", "3.2°C", "3.4°C", "-18.5°C", "13.0%", "Skimmed & covered overnight", "VERIFIED"),
    ("2026-12-02 11:30 AM", "Lead Cook", "2.5°C", "2.9°C", "-19.0°C", "14.2%", "Filtered through crumb cone", "VERIFIED"),
    ("2026-12-02 11:30 PM", "Owner", "3.0°C", "3.3°C", "-18.8°C", "16.5%", "Topped up 2L fresh oil", "VERIFIED"),
    ("2026-12-03 11:30 AM", "Lead Cook", "2.7°C", "3.0°C", "-19.1°C", "18.0%", "Filtered through crumb cone", "VERIFIED"),
    ("2026-12-03 11:30 PM", "Owner", "3.1°C", "3.5°C", "-18.4°C", "22.5%", "SCHEDULE DUMP: Oil lifecycle end", "VERIFIED"),
    ("2026-12-04 11:30 AM", "Lead Cook", "2.6°C", "2.8°C", "-19.5°C", "0.0%", "Tank scrubbed & fresh 18L filled", "VERIFIED"),
]

for row_idx, rdata in enumerate(sample_temp_rows, 5):
    ws3.row_dimensions[row_idx].height = 20
    is_zebra = (row_idx % 2 == 0)
    for col_idx, val in enumerate(rdata, 1):
        c = ws3.cell(row=row_idx, column=col_idx, value=val)
        c.font = font_regular
        c.border = thin_border
        if is_zebra:
            c.fill = zebra_fill
        c.alignment = align_center

# Auto-size all sheets
for sheet in [ws1, ws2, ws3]:
    for col in sheet.columns:
        max_len = 0
        col_letter = get_column_letter(col[0].column)
        for cell in col:
            val_str = str(cell.value or '')
            if cell.row in [1, 2]:
                continue
            if len(val_str) > max_len:
                max_len = len(val_str)
        sheet.column_dimensions[col_letter].width = max(max_len + 3, 12)

wb.save("Inventory_and_Par_Levels.xlsx")
print("Generated Inventory_and_Par_Levels.xlsx successfully.")

# Also export Par-Levels Master as clean CSV
with open("Inventory_and_Par_Levels.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(headers1)
    for row in par_data:
        writer.writerow(row)

print("Generated Inventory_and_Par_Levels.csv successfully.")
