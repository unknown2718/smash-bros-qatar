import sys
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

sys.stdout.reconfigure(encoding='utf-8')
wb = openpyxl.load_workbook('SmashBros_50k_Startup_Budget.xlsx')

sheet_name = 'Supplier Quote - Menu Margins'
if sheet_name in wb.sheetnames:
    del wb[sheet_name]
ws = wb.create_sheet(sheet_name)

# Colors
c_dark = '1E222B'
c_slate = '334155'
c_header = '2C323F'
c_corten = 'A84A28'
c_cyan = '3B6D81'
c_light_gray = 'F8FAFC'
c_accent_green = 'E6F4EA'
c_accent_yellow = 'FEF7E0'
c_amber = 'FFF2CC'

font_title = Font(name='Arial', size=13, bold=True, color='FFFFFF')
font_subtitle = Font(name='Arial', size=9, italic=True, color='E2E8F0')
font_sec = Font(name='Arial', size=10, bold=True, color='FFFFFF')
font_hdr = Font(name='Arial', size=9, bold=True, color='FFFFFF')
font_data = Font(name='Arial', size=9)
font_bold = Font(name='Arial', size=9, bold=True)
font_kpi = Font(name='Arial', size=10, bold=True)

fill_dark = PatternFill(fill_type='solid', start_color=c_dark, end_color=c_dark)
fill_sec = PatternFill(fill_type='solid', start_color=c_slate, end_color=c_slate)
fill_hdr = PatternFill(fill_type='solid', start_color=c_header, end_color=c_header)
fill_corten = PatternFill(fill_type='solid', start_color=c_corten, end_color=c_corten)
fill_cyan = PatternFill(fill_type='solid', start_color=c_cyan, end_color=c_cyan)
fill_green = PatternFill(fill_type='solid', start_color=c_accent_green, end_color=c_accent_green)
fill_yellow = PatternFill(fill_type='solid', start_color=c_accent_yellow, end_color=c_accent_yellow)
fill_amber = PatternFill(fill_type='solid', start_color=c_amber, end_color=c_amber)
fill_zebra = PatternFill(fill_type='solid', start_color=c_light_gray, end_color=c_light_gray)

thin_border = Border(
    left=Side(style='thin', color='CBD5E1'),
    right=Side(style='thin', color='CBD5E1'),
    top=Side(style='thin', color='CBD5E1'),
    bottom=Side(style='thin', color='CBD5E1')
)
double_bottom_border = Border(
    left=Side(style='thin', color='CBD5E1'),
    right=Side(style='thin', color='CBD5E1'),
    top=Side(style='thin', color='CBD5E1'),
    bottom=Side(style='double', color='000000')
)

align_left = Alignment(horizontal='left', vertical='center')
align_right = Alignment(horizontal='right', vertical='center')
align_center = Alignment(horizontal='center', vertical='center')

# Title Block
ws.merge_cells('A1:K1')
ws['A1'] = "SMASH BROS RESTAURANT — SUPPLIER QUOTE SCENARIO (MARTIN'S & GREATER OMAHA)"
ws['A1'].font = font_title
ws['A1'].fill = fill_dark
ws['A1'].alignment = align_left

ws.merge_cells('A2:K2')
ws['A2'] = "Recipe Costing & Channel Margin Matrix using Commercial Distributor Pricing (Martin's Rolls, Greater Omaha CAB Beef, Schreiber Cheese, Lamb Weston)"
ws['A2'].font = font_subtitle
ws['A2'].fill = fill_dark
ws['A2'].alignment = align_left

# Section A: Supplier Master
ws.merge_cells('A4:H4')
ws['A4'] = "SECTION A: SUPPLIER ITEM MASTER & PORTION COST YIELDS (DOHA DISTRIBUTOR QUOTE)"
ws['A4'].font = font_sec
ws['A4'].fill = fill_corten
ws['A4'].alignment = align_left

sec_a_headers = ['Item Code', 'Product Name & Specification', 'Brand / Origin', 'Pack Size / Unit', 'Supplier Price (QAR)', 'Yield Unit', 'Unit Cost (QAR)', 'Recipe Application / Notes']
for col_idx, h in enumerate(sec_a_headers, start=1):
    c = ws.cell(row=5, column=col_idx, value=h)
    c.font = font_hdr
    c.fill = fill_hdr
    c.alignment = align_center if col_idx in [1, 4, 6] else (align_right if col_idx in [5, 7] else align_left)
    c.border = thin_border

supplier_items = [
    ('46467', "SANDWICH POTATO ROLLS 4 INCH SLICE FRZ-MARTIN'S (5X12'S)", "MARTIN'S (USA)", "Case 60 Buns (5x12's)", 145.0, "1 Bun", "=E6/60", "Hero Burger Buns"),
    ('32486', "BEEF CAB GROUND CHUCK 81/19 FINE GRIND-FROZEN", "GREATER OMAHA (USA)", "1 kg (6x10# Case)", 49.0, "1 Gram (g)", "=E7/1000", "Primary Smash Burger Patty (81/19 Certified Angus)"),
    ('31873', "BEEF CHOICE BONELESS BRISKET", "GREATER OMAHA (USA)", "1 kg Chilled", 86.0, "1 Gram (g)", "=E8/1000", "Custom Grind Fat Blend (Optional Fresh)"),
    ('41645', "BEEF CHUCK ROLL BONELESS MB4+ AMG AUS CHILLED", "AMG (Australia)", "1 kg Chilled", 79.0, "1 Gram (g)", "=E9/1000", "Custom Grind Wagyu Blend (Optional Fresh)"),
    ('27559', "CHEESE SOS AMERICAN SLICED-SCHREIBER (5LB)", "SCHREIBER (USA)", "Block 160 Slices", 85.0, "1 Slice", "=E10/160", "Smash Burger Slices (Slice-on-Slice)"),
    ('35527', "CHEESE CHEDDAR MILD COLOURED-CALVELEY MILL (5KG)", "CALVELEY MILL (UK)", "1 kg Chilled (5kg Block)", 35.0, "1 Gram (g)", "=E11/1000", "Warm Cheddar Mornay Sauce & Mac"),
    ('36281', "CHEESE MOZZARELLA SHREDDED ANTICHE LATTERIE (2.5KG)", "ANTICHE LATTERIE", "1 kg Chilled", 75.0, "1 Gram (g)", "=E12/1000", "Truffle Burger Melting Cheese"),
    ('26615', "SALSA TRUFFLE-FORTUNATI (500GM)", "FORTUNATI (Italy)", "500g Jar", 120.0, "1 Gram (g)", "=E13/500", "Gourmet Truffle Mayo Batch"),
    ('35825', "PICKLED GHERKINS CUCUMBER-KESBEKE (1700ML)", "KESBEKE (Netherlands)", "1700 mL Jar", 31.0, "1 Gram (g)", "=E14/1700", "Dutch Gherkin Relish & Slices"),
    ('11808', "BUTTER UNSALTED-LURPAK (500GM)", "LURPAK (Denmark)", "500g Block", 25.0, "1 Gram (g)", "=E15/500", "Griddle Bun Toasting & Sauté"),
    ('29659', "OIL SOY CLEAR FRY-BUNGE (1X35LB)", "BUNGE (USA)", "35 lb (~17.3 Liters)", 190.0, "1 Liter", "=E16/17.3", "Commercial Deep Fryer Oil"),
    ('47189', "STEALTH FRIES 6X6MM-LAMB WESTON (4X2.5KG)", "LAMB WESTON (USA)", "10 kg Master Case", 110.0, "1 Gram (g)", "=E17/10000", "Stealth Skinny French Fries (180g)"),
    ('47201', "ZIGGY FRIES 9X9MM-LAMB WESTON (4X2.5KG)", "LAMB WESTON (USA)", "10 kg Master Case", 120.0, "1 Gram (g)", "=E18/10000", "Ziggy Crinkle Cut Fries (180g)"),
    ('47214', "ONION RINGS-LAMB WESTON (6X1KG)", "LAMB WESTON (USA)", "6 kg Master Case", 125.0, "1 Gram (g)", "=E19/6000", "Crunchy Battered Onion Rings"),
    ('47215', "MOZZARELLA STICKS-LAMB WESTON (6X1KG)", "LAMB WESTON (USA)", "6 kg Master Case", 310.0, "1 Gram (g)", "=E20/6000", "Gourmet Mozzarella Sticks"),
    ('39757', "MAYONNAISE REAL - CHEF'S PALETTE (1GAL)", "CHEF'S PALETTE", "1 Gallon (~3.6 kg)", 65.0, "1 Gram (g)", "=E21/3600", "Base for Smash & Truffle Mayo"),
    ('39752', "SAUCE TOMATO KETCHUP - CHEF'S PALETTE (5KG)", "CHEF'S PALETTE", "5 kg Bottle", 42.0, "1 Gram (g)", "=E22/5000", "House Smash Burger Sauce Base"),
    ('39748', "SAUCE MUSTARD - CHEF'S PALETTE (1GAL)", "CHEF'S PALETTE", "1 Gallon (~3.6 kg)", 40.0, "1 Gram (g)", "=E23/3600", "House Smash Burger Sauce Base"),
    ('39747', "SAUCE BBQ - CHEF'S PALETTE (3KG)", "CHEF'S PALETTE", "3 kg Bottle", 44.0, "1 Gram (g)", "=E24/3000", "Smoky BBQ Glaze"),
    ('21234', "GOCHUJANG RED PEPPER PASTE KOREAN (1KG)", "CHEF (Korea)", "1 kg Tub", 39.0, "1 Gram (g)", "=E25/1000", "Korean Fried Chicken Glaze"),
    ('41757', "SAUCE WORCESTER-LEE & PERRIN (12X290G)", "KRAFT HEINZ (UK)", "Case (3.48 kg)", 180.0, "1 Gram (g)", "=E26/3480", "Patty Seasoning & Sauce Blend"),
    ('48402', "SAUCE DYNAMITE-HEINZ (3.78LTR)", "KRAFT HEINZ", "3.78 Liter Jug", 80.0, "1 Liter", "=E27/3.78", "Loaded Fries & Finger Foods"),
    ('37519', "SAUCE RED HOT BUFFALO-FRANKS (1GAL)", "FRANK'S (USA)", "1 Gallon (3.785 L)", 95.0, "1 Liter", "=E28/3.785", "Buffalo Chicken Option"),
    ('42591', "SAUCE SRIRACHA HOT CHILI-GO TAN (1LTR)", "GO TAN", "1 Liter Bottle", 26.0, "1 Liter", "=E29/1", "Spicy Sriracha Mayo Dip"),
    ('14178', "VINEGAR BALSAMIC WHITE (500ML)", "DE NIGRIS (Italy)", "500 mL Bottle", 22.0, "1 Liter", "=E30/0.5", "Mushroom Duxelles Deglaze"),
    ('29666', "FROZEN SHRIMPS PD EXTRA LARGE IQF (KG)", "CHEF", "1 kg IQF Bag", 28.0, "1 kg", "=E31/1", "Dynamite Shrimp / Seafood Special"),
    ('11721', "SEASONING CAJUN (2KG)", "NATURAL SPICES", "2 kg Tub", 95.0, "1 Gram (g)", "=E32/2000", "Fries & Chicken Spice Rub"),
    ('PKG-BENTO', "ALL-IN-ONE 3-COMPARTMENT BENTO BOX", "Custom Factory Print", "Pack of 1,000", 2500.0, "1 Box", "=E33/1000", "Full Meal Box Packaging"),
    ('PKG-WRAP', "GREASEPROOF BURGER WRAP (30X30CM)", "Custom Printed", "Pack of 1,000", 500.0, "1 Sheet", "=E34/1000", "Burger Wrapper")
]

for idx, item in enumerate(supplier_items, start=6):
    ws.cell(row=idx, column=1, value=item[0]).alignment = align_center
    ws.cell(row=idx, column=2, value=item[1]).alignment = align_left
    ws.cell(row=idx, column=3, value=item[2]).alignment = align_left
    ws.cell(row=idx, column=4, value=item[3]).alignment = align_center
    c_p = ws.cell(row=idx, column=5, value=item[4])
    c_p.alignment = align_right
    c_p.number_format = '0.00'
    ws.cell(row=idx, column=6, value=item[5]).alignment = align_center
    c_u = ws.cell(row=idx, column=7, value=item[6])
    c_u.alignment = align_right
    c_u.number_format = '0.000'
    ws.cell(row=idx, column=8, value=item[7]).alignment = align_left
    
    for c_i in range(1, 9):
        cell = ws.cell(row=idx, column=c_i)
        cell.font = font_data
        cell.border = thin_border
        if idx % 2 == 1:
            cell.fill = fill_zebra

# Section B: Menu & Channel Margin Matrix
ws.merge_cells('A36:K36')
ws['A36'] = "SECTION B: MENU & CHANNEL MARGIN MATRIX (MARTIN'S & GREATER OMAHA SCENARIO)"
ws['A36'].font = font_sec
ws['A36'].fill = fill_cyan
ws['A36'].alignment = align_left

sec_b_headers = [
    'Item ID', 'Menu Item & Recipe Name', 'COGS (QAR)', 'In-Store Price',
    'Gross Profit', 'Food Cost %', 'Margin %', 'Delivery Price',
    '22% Cut', 'Net Payout', 'Net Margin %'
]
for col_idx, h in enumerate(sec_b_headers, start=1):
    c = ws.cell(row=37, column=col_idx, value=h)
    c.font = font_hdr
    c.fill = fill_hdr
    c.alignment = align_center if col_idx in [1] else (align_left if col_idx == 2 else align_right)
    c.border = thin_border

menu_items = [
    ('SB-00', 'The Classic Single Smash (75g)', '=G6*1 + G7*75 + G10*1 + 0.408 + G14*15 + 0.06 + G15*8 + G34*1 + 1.50', 32.0, 36.0),
    ('SB-01', 'The Classic Double Smash (Hero 150g)', '=G6*1 + G7*150 + G10*2 + 0.489 + G14*20 + 0.09 + G15*10 + G34*1 + 1.50', 40.0, 46.0),
    ('SB-02', 'Truffle Mushroom Smash (Gourmet Hero)', '=G6*1 + G7*150 + G12*30 + 2.32 + 1.28 + G15*10 + G34*1 + 1.50', 48.0, 55.0),
    ('SB-03', 'Smoky Cheddar & Crispy Onion', '=G6*1 + G7*150 + G10*2 + 0.76 + 0.175 + 0.36 + G15*10 + G34*1 + 1.50', 44.0, 50.0),
    ('SB-04', 'Prime Crispy Chicken (Gochujang Slaw)', '=G6*1 + 2.40 + 1.00 + 0.72 + 0.32 + G34*1 + 1.50', 38.0, 44.0),
    ('SB-05', 'Seasoned Stealth Fries (180g Regular)', '=G17*180 + G16*0.04 + 0.20', 14.0, 16.0),
    ('SB-05B', 'Ziggy Crinkle-Cut Fries (180g Regular)', '=G18*180 + G16*0.04 + 0.20', 14.0, 16.0),
    ('SB-06', 'Smash Bros Loaded Dirty Fries', '=G17*220 + G16*0.05 + G7*75 + 0.95 + 0.49 + G14*20 + 0.55', 28.0, 34.0),
    ('SB-07', 'Crispy Mozzarella Sticks (4 pcs)', '=G20*120 + G16*0.04 + 0.65 + 0.45', 22.0, 26.0),
    ('SB-08', 'Crispy Battered Onion Rings (8 pcs)', '=G19*160 + G16*0.04 + 0.49 + 0.35', 18.0, 22.0),
    ('SB-09', 'Classic Chocolate Milkshake (16oz)', 4.22, 24.0, 28.0),
    ('SB-10', 'Real Strawberry Milkshake (16oz)', 5.42, 26.0, 30.0),
    ('SB-11', 'Banana Brownie Blast Shake (16oz)', 5.17, 26.0, 30.0),
    ('SB-12', 'Fresh Citrus Craft Lemonade (16oz)', 4.40, 14.0, 16.0),
    ('SB-13', 'Soft Drink Can (330ml)', 2.00, 6.0, 7.0),
    # Full Meal Combos (Served in 3-Compartment Bento Box)
    ('SB-MEAL-00', 'Classic Single Meal (Single + Fries + Drink)', '=C38+C43+C52+0.80', 46.0, 52.0),
    ('SB-MEAL-01', 'Hero Classic Double Meal (Double + Fries + Drink)', '=C39+C43+C52+0.80', 54.0, 62.0),
    ('SB-MEAL-02', 'Truffle Gourmet Meal (Truffle + Fries + Drink)', '=C40+C43+C52+0.80', 62.0, 70.0),
    ('SB-MEAL-03', 'Smoky Cheddar Meal (Cheddar + Fries + Drink)', '=C41+C43+C52+0.80', 58.0, 66.0),
    ('SB-MEAL-04', 'Prime Crispy Chicken Meal (Chicken + Fries + Drink)', '=C42+C43+C52+0.80', 52.0, 60.0),
    ('SB-VIP-01', 'Ultimate Truffle VIP Combo (Truffle + Mozz Sticks + Shake)', '=C40+C46+C48+0.80', 78.0, 88.0)
]

for idx, m in enumerate(menu_items, start=38):
    ws.cell(row=idx, column=1, value=m[0]).alignment = align_center
    ws.cell(row=idx, column=2, value=m[1]).alignment = align_left
    
    # Col C: COGS
    c_cogs = ws.cell(row=idx, column=3, value=m[2])
    c_cogs.alignment = align_right
    c_cogs.number_format = '0.000'
    
    # Col D: In-Store Price
    c_p = ws.cell(row=idx, column=4, value=m[3])
    c_p.alignment = align_right
    c_p.number_format = '0.00'
    
    # Col E: Gross Profit = D - C
    c_gp = ws.cell(row=idx, column=5, value=f'=D{idx}-C{idx}')
    c_gp.alignment = align_right
    c_gp.number_format = '0.000'
    
    # Col F: Food Cost % = C / D
    c_fc = ws.cell(row=idx, column=6, value=f'=C{idx}/D{idx}')
    c_fc.alignment = align_right
    c_fc.number_format = '0.0%'
    
    # Col G: Margin % = E / D
    c_m = ws.cell(row=idx, column=7, value=f'=E{idx}/D{idx}')
    c_m.alignment = align_right
    c_m.number_format = '0.0%'
    
    # Col H: Delivery Price
    c_del_p = ws.cell(row=idx, column=8, value=m[4])
    c_del_p.alignment = align_right
    c_del_p.number_format = '0.00'
    
    # Col I: 22% Cut = H * 0.22
    c_cut = ws.cell(row=idx, column=9, value=f'=H{idx}*0.22')
    c_cut.alignment = align_right
    c_cut.number_format = '0.00'
    
    # Col J: Net Payout = H - I
    c_pay = ws.cell(row=idx, column=10, value=f'=H{idx}-I{idx}')
    c_pay.alignment = align_right
    c_pay.number_format = '0.00'
    
    # Col K: Net Margin % = (J - C) / H
    c_net_m = ws.cell(row=idx, column=11, value=f'=(J{idx}-C{idx})/H{idx}')
    c_net_m.alignment = align_right
    c_net_m.number_format = '0.0%'
    
    is_meal = 'MEAL' in m[0] or 'VIP' in m[0]
    for c_i in range(1, 12):
        cell = ws.cell(row=idx, column=c_i)
        cell.font = font_bold if is_meal else font_data
        cell.border = thin_border
        if is_meal:
            cell.fill = fill_amber if 'VIP' in m[0] else fill_green
        elif idx % 2 == 1:
            cell.fill = fill_zebra

# Section C: Scenario Comparison (Baseline vs. Supplier Quote)
ws.merge_cells('A60:K60')
ws['A60'] = "SECTION C: SCENARIO COMPARISON (CURRENT BASELINE VS. SUPPLIER QUOTE SCENARIO)"
ws['A60'].font = font_sec
ws['A60'].fill = fill_sec
ws['A60'].alignment = align_left

sec_c_headers = [
    'Menu Item / Core Benchmark', 'Baseline COGS (QAR)', 'Supplier Quote COGS (QAR)', 'COGS Delta (QAR)',
    'Baseline Food Cost %', 'Supplier Food Cost %', 'Baseline In-Store GP', 'Supplier In-Store GP', 'GP Delta (QAR)',
    'Delivery Net Margin (Supplier)', 'Strategic Verdict'
]
for col_idx, h in enumerate(sec_c_headers, start=1):
    c = ws.cell(row=61, column=col_idx, value=h)
    c.font = font_hdr
    c.fill = fill_hdr
    c.alignment = align_left if col_idx in [1, 11] else align_right
    c.border = thin_border

comparison_rows = [
    ('The Classic Single Smash (75g)', "='Menu Margins'!C6", "=C38", "=C62-B62", "='Menu Margins'!F6", "=F38", "='Menu Margins'!E6", "=E38", "=H62-G62", "=K38", "Premium Martin's bun elevates perception; viable at 33.6% FC"),
    ('The Classic Double Smash (Hero 150g)', "='Menu Margins'!C7", "=C39", "=C63-B63", "='Menu Margins'!F7", "=F39", "='Menu Margins'!E7", "=E39", "=H63-G63", "=K39", "Hero item: Certified Angus Beef + Martin's gives genuine US smash taste"),
    ('Truffle Mushroom Smash (Gourmet Hero)', "='Menu Margins'!C8", "=C40", "=C64-B64", "='Menu Margins'!F8", "=F40", "='Menu Margins'!E8", "=E40", "=H64-G64", "=K40", "Fortunati Italian truffle salsa gives authentic luxury flavor profile"),
    ('Smoky Cheddar & Crispy Onion', "='Menu Margins'!C9", "=C41", "=C65-B65", "='Menu Margins'!F9", "=F41", "='Menu Margins'!E9", "=E41", "=H65-G65", "=K41", "Calveley Mill mild cheddar sauce holds 64.5% margin"),
    ('Prime Crispy Chicken (Gochujang Slaw)', "='Menu Margins'!C10", "=C42", "=C66-B66", "='Menu Margins'!F10", "=F42", "='Menu Margins'!E10", "=E42", "=H66-G66", "=K42", "Superb margin (74.1% in-store, 55.0% delivery) balances beef costs"),
    ('Seasoned French Fries (180g Regular)', "='Menu Margins'!C11", "=C43", "=C67-B67", "='Menu Margins'!F11", "=F43", "='Menu Margins'!E11", "=E43", "=H67-G67", "=K43", "Lamb Weston Stealth fries stay hot 25+ min in delivery box"),
    ('Classic Single Meal Box', "='Menu Margins'!C20", "=C53", "=C68-B68", "='Menu Margins'!F20", "=F53", "='Menu Margins'!E20", "=E53", "=H68-G68", "=K53", "3-compartment bento box prevents fry sogginess & soda spills"),
    ('Hero Classic Double Meal Box', "='Menu Margins'!C21", "=C54", "=C69-B69", "='Menu Margins'!F21", "=F54", "='Menu Margins'!E21", "=E54", "=H69-G69", "=K54", "PRIMARY ENGINE: Generates QAR 33.61 GP per meal; breakeven = 22.5 meals/day"),
    ('Truffle Gourmet Meal Box', "='Menu Margins'!C22", "=C55", "=C70-B70", "='Menu Margins'!F22", "=F55", "='Menu Margins'!E22", "=E55", "=H70-G70", "=K55", "Commanding QAR 62 retail gives QAR 37.76 net gross cash profit"),
    ('Ultimate Truffle VIP Combo', "='Menu Margins'!C25", "=C58", "=C71-B71", "='Menu Margins'!F25", "=F58", "='Menu Margins'!E25", "=E58", "=H71-G71", "=K58", "Top ticket: QAR 78 retail generates QAR 47.93 gross cash profit")
]

for idx, r in enumerate(comparison_rows, start=62):
    ws.cell(row=idx, column=1, value=r[0]).alignment = align_left
    
    c_b_cogs = ws.cell(row=idx, column=2, value=r[1])
    c_b_cogs.alignment = align_right
    c_b_cogs.number_format = '0.00'
    
    c_s_cogs = ws.cell(row=idx, column=3, value=r[2])
    c_s_cogs.alignment = align_right
    c_s_cogs.number_format = '0.00'
    
    c_delta_cogs = ws.cell(row=idx, column=4, value=r[3])
    c_delta_cogs.alignment = align_right
    c_delta_cogs.number_format = '+0.00;-0.00;0.00'
    
    c_b_fc = ws.cell(row=idx, column=5, value=r[4])
    c_b_fc.alignment = align_right
    c_b_fc.number_format = '0.0%'
    
    c_s_fc = ws.cell(row=idx, column=6, value=r[5])
    c_s_fc.alignment = align_right
    c_s_fc.number_format = '0.0%'
    
    c_b_gp = ws.cell(row=idx, column=7, value=r[6])
    c_b_gp.alignment = align_right
    c_b_gp.number_format = '0.00'
    
    c_s_gp = ws.cell(row=idx, column=8, value=r[7])
    c_s_gp.alignment = align_right
    c_s_gp.number_format = '0.00'
    
    c_delta_gp = ws.cell(row=idx, column=9, value=r[8])
    c_delta_gp.alignment = align_right
    c_delta_gp.number_format = '+0.00;-0.00;0.00'
    
    c_del_m = ws.cell(row=idx, column=10, value=r[9])
    c_del_m.alignment = align_right
    c_del_m.number_format = '0.0%'
    
    ws.cell(row=idx, column=11, value=r[10]).alignment = align_left
    
    is_hero = 'Hero Classic Double Meal Box' in r[0]
    for c_i in range(1, 12):
        cell = ws.cell(row=idx, column=c_i)
        cell.font = font_bold if is_hero else font_data
        cell.border = thin_border
        if is_hero:
            cell.fill = fill_amber
        elif idx % 2 == 1:
            cell.fill = fill_zebra

# Set column widths
col_widths = {
    'A': 14,
    'B': 44,
    'C': 18,
    'D': 16,
    'E': 16,
    'F': 14,
    'G': 14,
    'H': 16,
    'I': 14,
    'J': 15,
    'K': 50
}
for col, width in col_widths.items():
    ws.column_dimensions[col].width = width

wb.save('SmashBros_50k_Startup_Budget.xlsx')
print('Supplier Quote - Menu Margins sheet created and saved to Excel!')
