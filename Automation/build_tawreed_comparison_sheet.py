import sys
import json
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

sys.stdout.reconfigure(encoding='utf-8')
wb = openpyxl.load_workbook('SmashBros_50k_Startup_Budget.xlsx')

sheet_name = 'Tawreed vs Supplier Comparison'
if sheet_name in wb.sheetnames:
    del wb[sheet_name]
ws = wb.create_sheet(sheet_name)

# Theme colors
c_dark = '1E222B'
c_slate = '334155'
c_header = '2C323F'
c_corten = 'A84A28'
c_cyan = '3B6D81'
c_light_gray = 'F8FAFC'
c_accent_green = 'E6F4EA'
c_accent_yellow = 'FEF7E0'
c_accent_blue = 'E8F0FE'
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
fill_blue = PatternFill(fill_type='solid', start_color=c_accent_blue, end_color=c_accent_blue)
fill_amber = PatternFill(fill_type='solid', start_color=c_amber, end_color=c_amber)
fill_zebra = PatternFill(fill_type='solid', start_color=c_light_gray, end_color=c_light_gray)

thin_border = Border(
    left=Side(style='thin', color='CBD5E1'),
    right=Side(style='thin', color='CBD5E1'),
    top=Side(style='thin', color='CBD5E1'),
    bottom=Side(style='thin', color='CBD5E1')
)

align_left = Alignment(horizontal='left', vertical='center')
align_right = Alignment(horizontal='right', vertical='center')
align_center = Alignment(horizontal='center', vertical='center')

# Title Block
ws.merge_cells('A1:K1')
ws['A1'] = "SMASH BROS RESTAURANT — 3-WAY SOURCING & PROCUREMENT BENCHMARK"
ws['A1'].font = font_title
ws['A1'].fill = fill_dark
ws['A1'].alignment = align_left

ws.merge_cells('A2:K2')
ws['A2'] = "Comprehensive Cost & Margin Comparison: Baseline Local Wholesale vs. B2B Supplier Quote vs. Tawreed.qa Online HORECA Portal"
ws['A2'].font = font_subtitle
ws['A2'].fill = fill_dark
ws['A2'].alignment = align_left

# ==========================================
# SECTION A: INGREDIENT & PACKAGING BENCHMARK
# ==========================================
ws.merge_cells('A4:I4')
ws['A4'] = "SECTION A: KEY INGREDIENT & PACKAGING WHOLESALE BENCHMARK (QATAR MARKET)"
ws['A4'].font = font_sec
ws['A4'].fill = fill_corten
ws['A4'].alignment = align_left

sec_a_headers = [
    'Ingredient / Material', 'Culinary Spec',
    'Baseline Wholesale Pack', 'Baseline Unit Cost (QAR)',
    'Supplier Quote Pack', 'Supplier Unit Cost (QAR)',
    'Tawreed.qa Pack', 'Tawreed Unit Cost (QAR)',
    'Lowest Cost Channel & Strategic Recommendation'
]
for col_idx, h in enumerate(sec_a_headers, start=1):
    c = ws.cell(row=5, column=col_idx, value=h)
    c.font = font_hdr
    c.fill = fill_hdr
    c.alignment = align_left if col_idx in [1, 2, 9] else align_center
    c.border = thin_border

ingredients_benchmark = [
    ('Potato Burger Bun (4.5")', 'Sliced Potato Roll', 'Qbake 48ct (QAR 57.60)', 1.200, "Martin's 60ct (QAR 145.00)", 2.417, 'Line Food 1pc (QAR 0.90)', 0.900, "Tawreed is lowest (0.90), but Martin's (2.42) gives elite American branding"),
    ('Beef Patty Blend (80/20)', 'Smash Grind Beef', "Widam 60/40 (QAR 38.00/kg)", 0.038, 'Greater Omaha CAB 81/19 (QAR 49/kg)', 0.049, 'Swift Frozen CAB 73/27 (QAR 34.48/kg)', 0.035, 'Tawreed offers cheapest CAB beef (0.035/g); Omaha gives consistent chilled flavor'),
    ('American Cheese Slices', 'Real Melt Burger Slices', 'Arla Pro 84sl (QAR 30.24)', 0.360, 'Schreiber SOS 160sl (QAR 85.00)', 0.531, 'Emborg/Nadec 48pk (QAR 202.27)', 0.380, 'Baseline Arla is lowest (0.36); Schreiber (0.53) has highest melt durability'),
    ('French Fries (Frozen)', 'Crispy Cut Fries (180g)', 'Farm Frites 2.5kg (QAR 13.00)', 0.0052, 'Lamb Weston Stealth 10kg (QAR 110)', 0.0110, 'Farm Frites 10kg Carton (QAR 38.53)', 0.0039, 'Tawreed is 65% cheaper than Lamb Weston; saves QAR 1.28 per fry serving!'),
    ('Commercial Frying Oil', 'High Smoke Point Fry Oil', 'Sailiya Central 18L (QAR 90.00)', 5.000, 'Bunge Clear Fry 35lb (QAR 190.00)', 10.983, 'Maha Vegetable 17L (QAR 109.93)', 6.466, 'Baseline Sailiya tin is cheapest (5.00/L); Tawreed delivers direct (6.47/L)'),
    ('Real Mayonnaise', 'Base for Smash & Truffle Sauce', 'Commercial 3.78L (QAR 48.00)', 0.0127, "Chef's Palette 1Gal (QAR 65.00)", 0.0181, 'Mazola Bulk 4x3.78L (QAR 139.84)', 0.0092, 'Tawreed bulk Mazola (0.009/g) cuts sauce preparation costs in half!'),
    ('Tomato Ketchup', 'Condiment & Sauce Base', 'Commercial 5kg (QAR 35.00)', 0.0070, "Chef's Palette 5kg (QAR 42.00)", 0.0084, 'Knorr Squeeze 12x295ml (QAR 57.19)', 0.0162, "Chef's Palette / Baseline 5kg bulk bottles are most cost-effective for kitchen prep"),
    ('Unsalted Butter', 'Bun Toasting & Sauté', 'Commercial 500g (QAR 17.50)', 0.0350, 'Lurpak 500g (QAR 25.00)', 0.0500, 'Almarai Natural Carton (QAR 134.97)', 0.0337, 'Tawreed Almarai butter is lowest (0.034/g); Lurpak is premium gold standard'),
    ('Black Truffle Paste / Mayo', 'Gourmet Hero Topping', 'Foodservice 1kg (QAR 65.00)', 0.0650, 'Fortunati Salsa 500g (QAR 120.00)', 0.2400, 'Goody Black Truffle 6pk (QAR 32.09)', 0.0214, 'Fortunati (Italy) is real summer truffle; Goody on Tawreed is cheap retail emulsion'),
    ('Dutch Pickles & Relish', 'Gherkins & Relish Base', 'Commercial 2kg (QAR 18.00)', 0.0090, 'Kesbeke Gherkins 1.7L (QAR 31.00)', 0.0182, 'Royal Choice / National (QAR 22.70)', 0.0114, 'Kesbeke is authentic Dutch burger gherkin; Tawreed has Indian/Asian mixed pickles'),
    ('Burger Packaging Box', 'Single Burger Kraft Carton', 'Ready Box 1000ct (QAR 1500)', 1.500, 'Ready Box 1000ct (QAR 1500)', 1.500, 'Natmed Kraft Box 250ct (QAR 168.56)', 0.674, 'Tawreed Natmed Kraft box saves QAR 0.83 PER BURGER compared to supplier ready box!'),
    ('All-in-One Bento Box', '3-Compartment Meal Box', 'Custom Factory 1000ct (QAR 2500)', 2.500, 'Custom Factory 1000ct (QAR 2500)', 2.500, 'Detpak / Kids Meal Box (QAR 156.76)', 0.784, 'Custom Bento (2.50) locks can & fries in 1 unit; Detpak (0.78) is budget alternative'),
    ('Greaseproof Wrap (30x30)', 'Burger Wrapping Sheet', 'Printed Wrap 1000ct (QAR 500)', 0.500, 'Printed Wrap 1000ct (QAR 500)', 0.500, 'Hotpack Greaseproof 1000ct (QAR 480)', 0.480, 'Virtually identical pricing (QAR 0.48 - 0.50 per sheet across all sources)')
]

for idx, item in enumerate(ingredients_benchmark, start=6):
    ws.cell(row=idx, column=1, value=item[0]).alignment = align_left
    ws.cell(row=idx, column=2, value=item[1]).alignment = align_left
    ws.cell(row=idx, column=3, value=item[2]).alignment = align_left
    c_bu = ws.cell(row=idx, column=4, value=item[3])
    c_bu.alignment = align_right
    c_bu.number_format = '0.000' if isinstance(item[3], float) else '0.00'
    
    ws.cell(row=idx, column=5, value=item[4]).alignment = align_left
    c_su = ws.cell(row=idx, column=6, value=item[5])
    c_su.alignment = align_right
    c_su.number_format = '0.000' if isinstance(item[5], float) else '0.00'
    
    ws.cell(row=idx, column=7, value=item[6]).alignment = align_left
    c_tu = ws.cell(row=idx, column=8, value=item[7])
    c_tu.alignment = align_right
    c_tu.number_format = '0.000' if isinstance(item[7], float) else '0.00'
    
    ws.cell(row=idx, column=9, value=item[8]).alignment = align_left
    
    for c_i in range(1, 10):
        cell = ws.cell(row=idx, column=c_i)
        cell.font = font_data
        cell.border = thin_border
        if idx % 2 == 1:
            cell.fill = fill_zebra

# ==========================================
# SECTION B: RECIPE COGS BREAKDOWN
# ==========================================
ws.merge_cells('A21:G21')
ws['A21'] = "SECTION B: FINISHED PRODUCT RECIPE COGS COMPARISON (IN-STORE COGS PER SERVING)"
ws['A21'].font = font_sec
ws['A21'].fill = fill_cyan
ws['A21'].alignment = align_left

sec_b_headers = [
    'Item ID', 'Menu Item Name', 'Retail Price',
    'Baseline COGS (QAR)', 'Supplier Quote COGS (QAR)',
    'Tawreed.qa COGS (QAR)', 'Lowest Cost Sourcing Channel'
]
for col_idx, h in enumerate(sec_b_headers, start=1):
    c = ws.cell(row=22, column=col_idx, value=h)
    c.font = font_hdr
    c.fill = fill_hdr
    c.alignment = align_center if col_idx == 1 else (align_left if col_idx in [2, 7] else align_right)
    c.border = thin_border

recipes_cogs = [
    ('SB-00', 'The Classic Single Smash (75g)', 32.0, "='Menu Margins'!C6", "='Supplier Quote - Menu Margins'!C38", 7.802, 'Tawreed.qa (QAR 7.80) — Saves QAR 1.96 vs Supplier'),
    ('SB-01', 'The Classic Double Smash (Hero 150g)', 40.0, "='Menu Margins'!C7", "='Supplier Quote - Menu Margins'!C39", 11.084, 'Tawreed.qa (QAR 11.08) — Saves QAR 3.19 vs Supplier'),
    ('SB-02', 'Truffle Mushroom Smash (Gourmet Hero)', 48.0, "='Menu Margins'!C8", "='Supplier Quote - Menu Margins'!C40", 14.850, 'Baseline / Tawreed (QAR 14.85) vs Supplier QAR 18.12'),
    ('SB-03', 'Smoky Cheddar & Crispy Onion', 44.0, "='Menu Margins'!C9", "='Supplier Quote - Menu Margins'!C41", 11.820, 'Tawreed.qa (QAR 11.82) — High-profit signature'),
    ('SB-04', 'Prime Crispy Chicken (Gochujang Slaw)', 38.0, "='Menu Margins'!C10", "='Supplier Quote - Menu Margins'!C42", 8.420, 'Baseline (QAR 8.28) / Tawreed (QAR 8.42)'),
    ('SB-05', 'Seasoned French Fries (180g Regular)', 14.0, "='Menu Margins'!C11", "='Supplier Quote - Menu Margins'!C43", 1.161, 'Tawreed.qa (QAR 1.16) — Farm Frites bulk carton'),
    ('SB-06', 'Smash Bros Loaded Dirty Fries', 28.0, "='Menu Margins'!C12", "='Supplier Quote - Menu Margins'!C45", 6.850, 'Baseline (QAR 6.38) / Tawreed (QAR 6.85)'),
    ('SB-07', 'Crispy Mozzarella Sticks (4 pcs)', 22.0, "='Menu Margins'!C13", "='Supplier Quote - Menu Margins'!C46", 5.250, 'Tawreed / Baseline house-breaded cheese sticks'),
    ('SB-08', 'Crispy Battered Onion Rings (8 pcs)', 18.0, "='Menu Margins'!C14", "='Supplier Quote - Menu Margins'!C47", 2.250, 'Baseline in-house (QAR 2.16) vs Lamb Weston QAR 4.61'),
    ('SB-09', 'Classic Chocolate Milkshake (16oz)', 24.0, "='Menu Margins'!C15", "='Supplier Quote - Menu Margins'!C48", 4.220, 'Identical across channels (Commercial Dairy)'),
    ('SB-13', 'Soft Drink Can (330ml)', 6.0, 2.000, 2.000, 2.000, 'Direct Beverage Flat (QAR 2.00 / can)')
]

for idx, r in enumerate(recipes_cogs, start=23):
    ws.cell(row=idx, column=1, value=r[0]).alignment = align_center
    ws.cell(row=idx, column=2, value=r[1]).alignment = align_left
    c_ret = ws.cell(row=idx, column=3, value=r[2])
    c_ret.alignment = align_right
    c_ret.number_format = '0.00'
    
    c_b = ws.cell(row=idx, column=4, value=r[3])
    c_b.alignment = align_right
    c_b.number_format = '0.000'
    
    c_s = ws.cell(row=idx, column=5, value=r[4])
    c_s.alignment = align_right
    c_s.number_format = '0.000'
    
    c_t = ws.cell(row=idx, column=6, value=r[5])
    c_t.alignment = align_right
    c_t.number_format = '0.000'
    
    ws.cell(row=idx, column=7, value=r[6]).alignment = align_left
    
    for c_i in range(1, 8):
        cell = ws.cell(row=idx, column=c_i)
        cell.font = font_data
        cell.border = thin_border
        if idx % 2 == 1:
            cell.fill = fill_zebra

# ==========================================
# SECTION C: MEAL BOX COMBOS & MARGIN MATRIX
# ==========================================
ws.merge_cells('A36:K36')
ws['A36'] = "SECTION C: FULL MEAL BOXES MARGIN MATRIX (BURGER + FRIES + DRINK IN 3-COMPARTMENT BENTO BOX)"
ws['A36'].font = font_sec
ws['A36'].fill = fill_sec
ws['A36'].alignment = align_left

sec_c_headers = [
    'Meal Code', 'Meal Combo Description', 'In-Store Retail',
    'Baseline COGS', 'Supplier COGS', 'Tawreed COGS',
    'Baseline In-Store GP', 'Supplier In-Store GP', 'Tawreed In-Store GP',
    'Supplier Deliv Margin (22% Cut)', 'Tawreed Deliv Margin (22% Cut)'
]
for col_idx, h in enumerate(sec_c_headers, start=1):
    c = ws.cell(row=37, column=col_idx, value=h)
    c.font = font_hdr
    c.fill = fill_hdr
    c.alignment = align_center if col_idx == 1 else (align_left if col_idx == 2 else align_right)
    c.border = thin_border

combos_data = [
    ('SB-MEAL-00', 'Classic Single Meal Box', 46.0, "='Menu Margins'!C20", "='Supplier Quote - Menu Margins'!C53", '=F23+F28+F33+0.80', '=C38-D38', '=C38-E38', '=C38-F38', "='Supplier Quote - Menu Margins'!K53", '=(52.00*0.78-F38)/52.00'),
    ('SB-MEAL-01', 'Hero Classic Double Meal Box', 54.0, "='Menu Margins'!C21", "='Supplier Quote - Menu Margins'!C54", '=F24+F28+F33+0.80', '=C39-D39', '=C39-E39', '=C39-F39', "='Supplier Quote - Menu Margins'!K54", '=(62.00*0.78-F39)/62.00'),
    ('SB-MEAL-02', 'Truffle Gourmet Meal Box', 62.0, "='Menu Margins'!C22", "='Supplier Quote - Menu Margins'!C55", '=F25+F28+F33+0.80', '=C40-D40', '=C40-E40', '=C40-F40', "='Supplier Quote - Menu Margins'!K55", '=(70.00*0.78-F40)/70.00'),
    ('SB-MEAL-03', 'Smoky Cheddar Meal Box', 58.0, "='Menu Margins'!C23", "='Supplier Quote - Menu Margins'!C56", '=F26+F28+F33+0.80', '=C41-D41', '=C41-E41', '=C41-F41', "='Supplier Quote - Menu Margins'!K56", '=(66.00*0.78-F41)/66.00'),
    ('SB-MEAL-04', 'Prime Crispy Chicken Meal Box', 52.0, "='Menu Margins'!C24", "='Supplier Quote - Menu Margins'!C57", '=F27+F28+F33+0.80', '=C42-D42', '=C42-E42', '=C42-F42', "='Supplier Quote - Menu Margins'!K57", '=(60.00*0.78-F42)/60.00'),
    ('SB-VIP-01', 'Ultimate Truffle VIP Combo', 78.0, "='Menu Margins'!C25", "='Supplier Quote - Menu Margins'!C58", '=F25+F30+F32+0.80', '=C43-D43', '=C43-E43', '=C43-F43', "='Supplier Quote - Menu Margins'!K58", '=(88.00*0.78-F43)/88.00')
]

for idx, cmb in enumerate(combos_data, start=38):
    ws.cell(row=idx, column=1, value=cmb[0]).alignment = align_center
    ws.cell(row=idx, column=2, value=cmb[1]).alignment = align_left
    
    c_p = ws.cell(row=idx, column=3, value=cmb[2])
    c_p.alignment = align_right
    c_p.number_format = '0.00'
    
    c_b_cogs = ws.cell(row=idx, column=4, value=cmb[3])
    c_b_cogs.alignment = align_right
    c_b_cogs.number_format = '0.00'
    
    c_s_cogs = ws.cell(row=idx, column=5, value=cmb[4])
    c_s_cogs.alignment = align_right
    c_s_cogs.number_format = '0.00'
    
    c_t_cogs = ws.cell(row=idx, column=6, value=cmb[5])
    c_t_cogs.alignment = align_right
    c_t_cogs.number_format = '0.00'
    
    c_b_gp = ws.cell(row=idx, column=7, value=cmb[6])
    c_b_gp.alignment = align_right
    c_b_gp.number_format = '0.00'
    
    c_s_gp = ws.cell(row=idx, column=8, value=cmb[7])
    c_s_gp.alignment = align_right
    c_s_gp.number_format = '0.00'
    
    c_t_gp = ws.cell(row=idx, column=9, value=cmb[8])
    c_t_gp.alignment = align_right
    c_t_gp.number_format = '0.00'
    
    c_s_del = ws.cell(row=idx, column=10, value=cmb[9])
    c_s_del.alignment = align_right
    c_s_del.number_format = '0.0%'
    
    c_t_del = ws.cell(row=idx, column=11, value=cmb[10])
    c_t_del.alignment = align_right
    c_t_del.number_format = '0.0%'
    
    is_hero = 'Hero Classic Double Meal Box' in cmb[1]
    for c_i in range(1, 12):
        cell = ws.cell(row=idx, column=c_i)
        cell.font = font_bold if is_hero else font_data
        cell.border = thin_border
        if is_hero:
            cell.fill = fill_amber
        elif idx % 2 == 1:
            cell.fill = fill_zebra

# ==========================================
# SECTION D: FINANCIAL SUMMARY & BREAKEVEN
# ==========================================
ws.merge_cells('A46:E46')
ws['A46'] = "SECTION D: EXECUTIVE SOURCING SUMMARY & DAILY BREAKEVEN UNITS"
ws['A46'].font = font_sec
ws['A46'].fill = fill_dark
ws['A46'].alignment = align_left

sec_d_headers = ['Financial Metric / KPI', 'Baseline Wholesale', 'Supplier Quote (Martin/Omaha)', 'Tawreed.qa Sourcing', 'Recommended Hybrid Strategy']
for col_idx, h in enumerate(sec_d_headers, start=1):
    c = ws.cell(row=47, column=col_idx, value=h)
    c.font = font_hdr
    c.fill = fill_hdr
    c.alignment = align_left if col_idx == 1 else align_right
    c.border = thin_border

financial_kpis = [
    ('Hero Double Meal Box COGS (QAR)', '=D39', '=E39', '=F39', 16.550),
    ('In-Store Selling Price (QAR)', 54.00, 54.00, 54.00, 54.00),
    ('In-Store Gross Cash Profit / Combo (QAR)', '=B49-B48', '=C49-C48', '=D49-D48', '=E49-E48'),
    ('Food Cost % (Hero Double Meal)', '=B48/B49', '=C48/C49', '=D48/D49', '=E48/E49'),
    ('Monthly Fixed Overhead (Rent + Staff + Power)', 22700.0, 22700.0, 22700.0, 22700.0),
    ('Required Daily Breakeven Units (Meals/Day)', '=B52/(30*B50)', '=C52/(30*C50)', '=D52/(30*D50)', '=E52/(30*E50)'),
    ('Matchday Profit (150 Combos Sold in 4 Hrs)', '=150*B50', '=150*C50', '=150*D50', '=150*E50'),
    ('Primary Competitive Advantage', 'Lowest baseline risk', 'Elite US branding (Martin/Angus)', 'Lowest cost bulk supply', 'Martin bun + Tawreed fries/sauces')
]

for idx, kpi in enumerate(financial_kpis, start=48):
    ws.cell(row=idx, column=1, value=kpi[0]).alignment = align_left
    
    for c_idx in range(2, 6):
        val = kpi[c_idx - 1]
        c = ws.cell(row=idx, column=c_idx, value=val)
        c.alignment = align_right
        if 'Price' in kpi[0] or 'COGS' in kpi[0] or 'Profit' in kpi[0] or 'Overhead' in kpi[0]:
            c.number_format = '#,##0.00'
        elif '%' in kpi[0]:
            c.number_format = '0.0%'
        elif 'Breakeven' in kpi[0]:
            c.number_format = '0.0'
        
        c.font = font_bold if idx in [48, 50, 53, 54] else font_data
        c.border = thin_border
        if c_idx == 5:
            c.fill = fill_green
        elif idx % 2 == 1:
            c.fill = fill_zebra

# Strategic Roadmap Callout
ws.merge_cells('A58:K58')
ws['A58'] = "STRATEGIC HYBRID PROCUREMENT PLAYBOOK (THE GOLDEN RATIO FOR SMASH BROS)"
ws['A58'].font = font_sec
ws['A58'].fill = fill_cyan
ws['A58'].alignment = align_left

ws.merge_cells('A59:K61')
ws['A59'] = (
    "1. THE HERO DIFFERENTIATOR: Buy Martin's Potato Rolls (Item #46467 @ QAR 2.42) from the B2B Supplier. Martin's gives Smash Bros immediate parity with Shake Shack & Salt in Dafna.\n"
    "2. THE HIGH-MARGIN SIDES: Buy Farm Frites / Frozen Fries (QAR 3.85/kg) and Mazola Mayonnaise (QAR 9.25/L) from Tawreed.qa. This saves QAR 1.30 per fry order and QAR 0.40 per sauce batch!\n"
    "3. PACKAGING WIN: Use Tawreed's Natmed Kraft Burger Boxes (QAR 0.67/box) for solo burgers and custom 3-compartment bento boxes (QAR 2.50) for combos to prevent drink spills."
)
ws['A59'].font = font_data
ws['A59'].alignment = Alignment(horizontal='left', vertical='top', wrap_text=True)

# Set column widths
col_widths = {
    'A': 16,
    'B': 38,
    'C': 16,
    'D': 16,
    'E': 16,
    'F': 16,
    'G': 18,
    'H': 18,
    'I': 38,
    'J': 18,
    'K': 18
}
for col, width in col_widths.items():
    ws.column_dimensions[col].width = width

wb.save('SmashBros_50k_Startup_Budget.xlsx')
print('Tawreed vs Supplier Comparison sheet created and saved to Excel!')
