import sys
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

sys.stdout.reconfigure(encoding='utf-8')

wb = openpyxl.load_workbook('SmashBros_50k_Startup_Budget.xlsx')

sheet_name = '50k Startup Budget'
if sheet_name in wb.sheetnames:
    ws = wb[sheet_name]
else:
    ws = wb.active

DARK_CHARCOAL = "1E222B"
STEEL_GREY = "2C323F"
WHITE = "FFFFFF"
BORDER_COLOR = "CBD5E1"
SUCCESS_GREEN = "16A34A"
CORTEN_RUST = "A84A28"

thin_side = Side(border_style="thin", color=BORDER_COLOR)
border_cell = Border(left=thin_side, right=thin_side, top=thin_side, bottom=thin_side)
border_bottom_double = Border(left=thin_side, right=thin_side, top=thin_side, bottom=Side(border_style="double", color="000000"))

header_fill = PatternFill(start_color=DARK_CHARCOAL, end_color=DARK_CHARCOAL, fill_type="solid")
sub_header_fill = PatternFill(start_color=STEEL_GREY, end_color=STEEL_GREY, fill_type="solid")
total_fill = PatternFill(start_color="FEF3C7", end_color="FEF3C7", fill_type="solid")
total_font = Font(name="Segoe UI", size=11, bold=True, color="92400E")

# Total Tenant Buyout negotiated lump-sum: exactly 12,500 QAR
items = [
    # Category 1: Tenant Buyout (Negotiated Package Total: 12,500 QAR)
    ("1. Tenant Buyout", "Kitchen Exhaust & Blower Fan", "3-cylinder high suction rooftop motor + stainless hood", "Kiosk (Lokma Kabab)", 2500, "LOCKED", "Pre-approved by Civil Defence. Test suction & 3-phase switch."),
    ("1. Tenant Buyout", "Air Conditioning Units (x3)", "3-Ton Kitchen AC + Cashier Split AC + Outdoor Desert Cooler", "Kiosk (Lokma Kabab)", 2500, "LOCKED", "Turn on all units for 15 min. Verify clean airflow & cooling."),
    ("1. Tenant Buyout", "Stainless Prep Tables (x3)", "2 large heavy-duty prep tables + 1 smaller aluminum table", "Kiosk (Lokma Kabab)", 2400, "LOCKED", "Food-grade stainless steel. Check leg levelers and sturdiness."),
    ("1. Tenant Buyout", "CCTV Surveillance System", "Complete indoor & outdoor dome/bullet cameras + DVR & screen", "Kiosk (Lokma Kabab)", 1400, "LOCKED", "Mandatory for Qatar police/Baladiya licensing. Verify night vision."),
    ("1. Tenant Buyout", "Commercial Sinks (x2)", "1 large 2-compartment scullery pot sink + 1 staff handwash sink", "Kiosk (Lokma Kabab)", 1200, "LOCKED", "Negotiated package rate. Check mixer taps & grease trap connection."),
    ("1. Tenant Buyout", "POS Cashier System", "Touchscreen POS terminal + thermal receipt printer + cash drawer", "Kiosk (Lokma Kabab)", 1000, "LOCKED", "Includes Talabat/Snoonu sound alerts. Ready for menu input."),
    ("1. Tenant Buyout", "Deep Freezers (x2)", "1 large white chest freezer + 1 grey backup freezer", "Kiosk (Lokma Kabab)", 750, "LOCKED", "Negotiated package rate. Check seals & -18C temp for fries."),
    ("1. Tenant Buyout", "Woqod Gas Cylinders (x2)", "2 standard commercial Woqod gas cylinders with regulators", "Kiosk (Lokma Kabab)", 500, "LOCKED", "Negotiated package rate. Connected to kitchen manifold."),
    ("1. Tenant Buyout", "Signage Frame & Cashier Table", "Outdoor iron mounting frame structure + small storage counter", "Kiosk (Lokma Kabab)", 250, "LOCKED", "Negotiated package rate. Heavy iron frame on kiosk facade."),
    ("1. Tenant Buyout", "Beverage Display Fridges (x2)", "2 upright glass-door Pepsi/Cola display chillers", "Beverage Supplier", 0, "FREE", "Free on-loan from beverage company. Transferred to Smash Bros CR."),
    
    # Category 2: Façade, Signage & Perimeter (UPDATED for QSC Compliance & Menu)
    ("2. Façade & Perimeter", "Contractor Kiosk Signage Box & Paint", "4.4x1m signage box on kiosk + window framing + dark paint (Shinko wall CANCELED)", "Locked Contractor", 1300, "UPDATED", "Shinko 6x6m wall removed (-QAR 2000). Retains front fascia box & paint."),
    ("2. Façade & Perimeter", "Mobile Corten Planter Boxes (x4)", "4 custom 60cm Corten steel planters on hidden locking casters + fountain grasses", "Industrial Area (St 10/15)", 1320, "QSC COMPLIANT", "Replaces solid wall. Approved as mobile landscaping. 100% CCTV sightlines."),
    ("2. Façade & Perimeter", "Laser-Cut Logo & Suspended 'SB' Medallion", "2mm Mild Steel CNC letters + double-sided circular medallion with cyan LED halo", "Industrial Area (St 10/15)", 1100, "PROCUREMENT", "Suspended from existing top-right pergola beam. Zero floor obstruction."),
    ("2. Façade & Perimeter", "3-Panel Outdoor Weatherproof Menu Board", "3-Panel exterior commercial Aluminum Composite Panel (ACP) with anti-UV matte finish", "Doha Digital Print", 650, "NEW SPEC", "Full 3-panel menu: Burger Smash, Combos (+10 QAR), Sides & Shakes."),

    # Category 3: Cooking & Refrigeration
    ("3. Cooking & Refrigeration", "Commercial Gas Flat-Top Griddle", "900mm width, heavy 16mm-20mm thick steel plate, U-burners", "Souq Haraj / Sana'iya", 2000, "SOURCING", "Plate thickness must be 12-16mm min. Check flame evenness across plate."),
    ("3. Cooking & Refrigeration", "3-Door Prep Chiller (with GN Top)", "Under-counter 3-door refrigerated table with saladette wells", "Souq Haraj / Sana'iya", 2500, "SOURCING", "Test 30 mins: temp must reach 2-4C. Check magnetic rubber door seals."),
    ("3. Cooking & Refrigeration", "Double Gas Deep Fryer", "2-tank (2x10L or 2x12L) stainless steel commercial gas fryer", "Souq Haraj / Sana'iya", 1500, "SOURCING", "Fill with water to check tank weld seams for pinhole leaks. Test thermostat."),
    ("3. Cooking & Refrigeration", "2-Door Work Chiller / Table", "Stainless steel under-counter reach-in chiller for buns & prep", "Souq Haraj / Sana'iya", 1500, "SOURCING", "Secondary backup chilling. Verify compressor sound & clean condenser fins."),
    ("3. Cooking & Refrigeration", "Heavy-Duty Storage Shelving (x2)", "Chrome/epoxy wire shelving units (4 tiers each) for dry store", "Industrial Area / Najma", 1000, "SOURCING", "Food-grade wire shelving off-floor per Baladiya hygiene regulations."),

    # Category 4: Smallwares & Seating (UPDATED for Rapid 3-Min Clear-out)
    ("4. Smallwares & Seating", "Smash Tools & Kitchen Smallwares", "2 cast smashers, spatulas, scraper, squeeze bottles, GN pans, timers", "Wholesale F&B Supply", 1500, "SOURCING", "Heavyweight stainless smashers with flat base (no lip) for crisp edge."),
    ("4. Smallwares & Seating", "Mobile Drum Tables & Tolix Stools", "4 mobile drum tables (butcher block tops + locking casters) + 12 stackable Tolix stools", "Industrial Area / Najma", 2060, "RAPID CLEAR", "4 drums on wheels roll back in 60s. Stools stack 8-high for matchday rush."),

    # Category 5: Permits & Opening Stock (UPDATED for All-in-One Gable Packaging)
    ("5. Permits & Opening Stock", "Baladiya Signage License & Health Cards", "Commercial signage municipal permit fee + staff medical certificates", "Baladiya / Medical Comm.", 1800, "MANDATORY", "Submit sign vector drawings to Baladiya. Staff health food handling cards."),
    ("5. Permits & Opening Stock", "Opening Food & Gable Box Inventory", "2,500 All-in-One Gable Boxes, greaseproof wraps, beef, buns, cheese, fries", "Hotpack / Wholesale Food", 5800, "OPENING STOCK", "Gable boxes save QAR 0.56/meal. QAR 0 tooling fee at Hotpack Doha.")
]

# Unmerge any merged ranges below row 7
for rng in list(ws.merged_cells.ranges):
    if rng.min_row >= 8:
        ws.unmerge_cells(str(rng))

from openpyxl.cell.cell import MergedCell

for r in range(8, ws.max_row + 10):
    for c in range(1, 8):
        cell = ws.cell(r, c)
        if not isinstance(cell, MergedCell):
            cell.value = None
            cell.fill = PatternFill(fill_type=None)
            cell.border = Border()

start_row = 8
for i, item in enumerate(items):
    cur_r = start_row + i
    cat, name, specs, loc, cost, status, notes = item
    ws.cell(cur_r, 1, cat).alignment = Alignment(horizontal="left", vertical="center")
    ws.cell(cur_r, 2, name).alignment = Alignment(horizontal="left", vertical="center")
    ws.cell(cur_r, 3, specs).alignment = Alignment(horizontal="left", vertical="center")
    ws.cell(cur_r, 4, loc).alignment = Alignment(horizontal="left", vertical="center")
    ws.cell(cur_r, 5, cost).alignment = Alignment(horizontal="right", vertical="center")
    ws.cell(cur_r, 5).number_format = '#,##0'
    ws.cell(cur_r, 6, status).alignment = Alignment(horizontal="center", vertical="center")
    ws.cell(cur_r, 7, notes).alignment = Alignment(horizontal="left", vertical="center")
    
    if status == "LOCKED":
        ws.cell(cur_r, 6).fill = PatternFill(start_color="DCFCE7", end_color="DCFCE7", fill_type="solid")
        ws.cell(cur_r, 6).font = Font(name="Segoe UI", size=9, bold=True, color="166534")
    elif "COMPLIANT" in status or "UPDATED" in status or "RAPID" in status or "NEW" in status:
        ws.cell(cur_r, 6).fill = PatternFill(start_color="DBEAFE", end_color="DBEAFE", fill_type="solid")
        ws.cell(cur_r, 6).font = Font(name="Segoe UI", size=9, bold=True, color="1E40AF")
    
    for c in range(1, 8):
        ws.cell(cur_r, c).border = border_cell
        if c != 6 and not ws.cell(cur_r, c).font.bold:
            ws.cell(cur_r, c).font = Font(name="Segoe UI", size=9)

end_item_row = start_row + len(items) - 1
tot_row = end_item_row + 1

# Total Row
ws.cell(tot_row, 1, "TOTAL COMMITTED STARTUP CAPEX").font = total_font
ws.cell(tot_row, 1).alignment = Alignment(horizontal="left", vertical="center")
ws.cell(tot_row, 5, f"=SUM(E8:E{end_item_row})").font = total_font
ws.cell(tot_row, 5).alignment = Alignment(horizontal="right", vertical="center")
ws.cell(tot_row, 5).number_format = '#,##0'

ws.cell(tot_row, 6, "UPDATED CAPEX").font = Font(name="Segoe UI", size=9, bold=True, color="166534")
ws.cell(tot_row, 6).alignment = Alignment(horizontal="center", vertical="center")

ws.cell(tot_row, 7, f"=CONCATENATE('Leaves QAR ', TEXT(A5-E{tot_row}, '#,##0'), ' Liquid Cash Buffer')").font = total_font
ws.cell(tot_row, 7).alignment = Alignment(horizontal="left", vertical="center")

for c in range(1, 8):
    ws.cell(tot_row, c).fill = total_fill
    ws.cell(tot_row, c).border = border_bottom_double

# Update KPI Header Cells at top
ws['C5'] = f"=E{tot_row}"
ws['C5'].number_format = '#,##0'
ws['C5'].font = Font(name="Segoe UI", size=14, bold=True, color="92400E")

ws['E5'] = f"=A5-C5"
ws['E5'].number_format = '#,##0'
ws['E5'].font = Font(name="Segoe UI", size=14, bold=True, color="166534")

wb.save('SmashBros_50k_Startup_Budget.xlsx')
print("Successfully updated Excel: SmashBros_50k_Startup_Budget.xlsx")

# Update CSV
with open('SmashBros_50k_Startup_Budget.csv', 'w', encoding='utf-8') as f:
    f.write("Category,Item Description,Target Specifications,Sourcing Location,Budget (QAR),Status,Inspection & Quality Notes\n")
    for cat, name, specs, loc, cost, status, notes in items:
        clean_specs = f'"{specs}"' if ',' in specs else specs
        clean_notes = f'"{notes}"' if ',' in notes else notes
        f.write(f"{cat},{name},{clean_specs},{loc},{cost},{status},{clean_notes}\n")

print("Successfully updated CSV: SmashBros_50k_Startup_Budget.csv")
