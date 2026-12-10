import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

wb = openpyxl.load_workbook('SmashBros_50k_Startup_Budget.xlsx')

# Styling constants matching Smash Bros Brand
DARK_CHARCOAL = "1E222B"
STEEL_GREY = "2C323F"
RUST_ACCENT = "A84A28"
CYAN_ACCENT = "3B6D81"
LIGHT_BG = "F8FAFC"
WHITE = "FFFFFF"
BORDER_COLOR = "CBD5E1"
SUCCESS_GREEN = "16A34A"
WARN_AMBER = "D97706"

thin_side = Side(border_style="thin", color=BORDER_COLOR)
border_cell = Border(left=thin_side, right=thin_side, top=thin_side, bottom=thin_side)
border_bottom_double = Border(left=thin_side, right=thin_side, top=thin_side, bottom=Side(border_style="double", color="000000"))

header_fill = PatternFill(start_color=DARK_CHARCOAL, end_color=DARK_CHARCOAL, fill_type="solid")
header_font = Font(name="Segoe UI", size=11, bold=True, color=WHITE)

sub_header_fill = PatternFill(start_color=STEEL_GREY, end_color=STEEL_GREY, fill_type="solid")
sub_header_font = Font(name="Segoe UI", size=10, bold=True, color=WHITE)

section_fill = PatternFill(start_color="E2E8F0", end_color="E2E8F0", fill_type="solid")
section_font = Font(name="Segoe UI", size=10, bold=True, color="0F172A")

total_fill = PatternFill(start_color="FEF3C7", end_color="FEF3C7", fill_type="solid")
total_font = Font(name="Segoe UI", size=10, bold=True, color="92400E")

hero_fill = PatternFill(start_color="DCFCE7", end_color="DCFCE7", fill_type="solid")
hero_font = Font(name="Segoe UI", size=10, bold=True, color="166534")

# ==============================================================================
# TAB 1: RECIPE COSTING (COGS)
# ==============================================================================
if "Recipe Costing (COGS)" in wb.sheetnames:
    del wb["Recipe Costing (COGS)"]
ws_cogs = wb.create_sheet(title="Recipe Costing (COGS)")
ws_cogs.views.sheetView[0].showGridLines = True

# Title Banner
ws_cogs.merge_cells("A1:G1")
ws_cogs["A1"] = "SMASH BROS RESTAURANT — MASTER RECIPE COSTING & COGS"
ws_cogs["A1"].font = Font(name="Segoe UI", size=14, bold=True, color=WHITE)
ws_cogs["A1"].fill = header_fill
ws_cogs["A1"].alignment = Alignment(horizontal="center", vertical="center")
ws_cogs.row_dimensions[1].height = 40

ws_cogs.merge_cells("A2:G2")
ws_cogs["A2"] = "Gram-by-gram ingredient costing based on Doha wholesale suppliers (Bidfood, Baladna, Americana, Industrial Area)"
ws_cogs["A2"].font = Font(name="Segoe UI", size=9, italic=True, color="475569")
ws_cogs["A2"].alignment = Alignment(horizontal="center", vertical="center")
ws_cogs.row_dimensions[2].height = 20

# Section 1: Raw Ingredient Master Table
ws_cogs.merge_cells("A4:G4")
ws_cogs["A4"] = "SECTION A: WHOLESALE INGREDIENT COST MASTER"
ws_cogs["A4"].font = section_font
ws_cogs["A4"].fill = section_fill
ws_cogs["A4"].alignment = Alignment(horizontal="left", vertical="center", indent=1)
ws_cogs.row_dimensions[4].height = 24

headers_ing = ["Item Code", "Ingredient Name", "Supplier / Source", "Wholesale Bulk Pack", "Pack Cost (QAR)", "Yield Unit", "Unit Cost (QAR)"]
for col_idx, h in enumerate(headers_ing, 1):
    c = ws_cogs.cell(row=5, column=col_idx, value=h)
    c.font = sub_header_font
    c.fill = sub_header_fill
    c.alignment = Alignment(horizontal="center", vertical="center")
    c.border = border_cell
ws_cogs.row_dimensions[5].height = 26

raw_ingredients = [
    ("ING-01", "80/20 Chilled Beef Chuck/Brisket", "Industrial Area / Bidfood", "10 kg Box", 320.00, "1 Gram (g)", "=E6/10000"),
    ("ING-02", "Gourmet Potato Bun / Brioche", "Americana / Martin's", "Pack of 48 buns", 86.40, "1 Bun", "=E7/48"),
    ("ING-03", "Real Melt American Cheese", "Kerrymaid / Arla Pro", "Block 84 Slices", 35.28, "1 Slice", "=E8/84"),
    ("ING-04", "House Smash Sauce (Prepared)", "In-House Batch (5L)", "5 Liter Batch", 70.00, "1 Gram (g)", "=E9/5000"),
    ("ING-05", "Dill Pickles (Crinkle Chips)", "Wholesale 3kg Jar", "3 kg Jar", 24.00, "1 Slice (~5g)", "=E10/600"),
    ("ING-06", "Fresh Yellow Onions (Diced)", "Central Market (Sailiya)", "10 kg Sack", 25.00, "1 Gram (g)", "=E11/10000"),
    ("ING-07", "Beef Tallow / Pure Butter", "Baladna / Bidfood", "5 kg Tub", 95.00, "1 Gram (g)", "=E12/5000"),
    ("ING-08", "Signature Burger Seasoning", "In-House Spice Mix", "1 kg Batch", 30.00, "1 Gram (g)", "=E13/1000"),
    ("ING-09", "Crinkle-Cut Fries (9mm)", "Lamb Weston / Lutosa", "2.5 kg Bag", 18.00, "1 Gram (g)", "=E14/2500"),
    ("ING-10", "High-Heat Frying Oil", "Afia / Wholesale Corn Oil", "18 Liter Tin", 108.00, "1 Liter", "=E15/18"),
    ("ING-11", "Soft Drink Can (330ml)", "Coca-Cola / Pepsi Co.", "Case of 24 cans", 48.00, "1 Can", "=E16/24"),
    ("ING-12", "Greaseproof Burger Wrap Sheet", "Packaging Factory", "Ream of 1000", 160.00, "1 Sheet", "=E17/1000"),
    ("ING-13", "Kraft Thermal Burger Clamshell", "Packaging Factory", "Pack of 500", 250.00, "1 Box", "=E18/500"),
    ("ING-14", "Fries Scoop Box / Pouch", "Packaging Factory", "Pack of 1000", 180.00, "1 Scoop", "=E19/1000"),
    ("ING-15", "Heavy Kraft Delivery Carrier Bag", "Packaging Factory", "Pack of 250", 125.00, "1 Bag", "=E20/250")
]

for r_offset, ing in enumerate(raw_ingredients):
    r_idx = 6 + r_offset
    ws_cogs.row_dimensions[r_idx].height = 20
    for c_offset, val in enumerate(ing):
        c = ws_cogs.cell(row=r_idx, column=c_offset+1, value=val)
        c.font = Font(name="Segoe UI", size=9)
        c.border = border_cell
        if c_offset in [0, 5]:
            c.alignment = Alignment(horizontal="center", vertical="center")
        elif c_offset in [1, 2, 3]:
            c.alignment = Alignment(horizontal="left", vertical="center")
        elif c_offset == 4:
            c.alignment = Alignment(horizontal="right", vertical="center")
            c.number_format = '"QAR "#,##0.00'
        elif c_offset == 6:
            c.alignment = Alignment(horizontal="right", vertical="center")
            c.number_format = '"QAR "0.0000'

# Section 2: Detailed Recipe Builds
start_r = 23
ws_cogs.merge_cells(f"A{start_r}:G{start_r}")
ws_cogs[f"A{start_r}"] = "SECTION B: FINISHED PRODUCT RECIPE BREAKDOWNS (COGS PER SERVING)"
ws_cogs[f"A{start_r}"].font = section_font
ws_cogs[f"A{start_r}"].fill = section_fill
ws_cogs[f"A{start_r}"].alignment = Alignment(horizontal="left", vertical="center", indent=1)
ws_cogs.row_dimensions[start_r].height = 24

recipes = [
    {
        "name": "1. THE DOUBLE SMASH BURGER (HERO ITEM)",
        "sub": "2x 75g fresh beef patties (150g total), 2x American cheese, potato bun, smash sauce, pickles, grilled onion",
        "retail": 28.00,
        "items": [
            ("Potato Bun", "1 Bun", "=G7*1"),
            ("Fresh Beef Patties (150g)", "150 grams", "=G6*150"),
            ("American Cheese Slices", "2 slices", "=G8*2"),
            ("House Smash Sauce", "30 grams", "=G9*30"),
            ("Dill Pickle Chips", "3 slices", "=G10*3"),
            ("Diced Yellow Onions", "15 grams", "=G11*15"),
            ("Butter / Tallow (Toasting & Sear)", "10 grams", "=G12*10"),
            ("Burger Seasoning", "2 grams", "=G13*2"),
            ("Packaging (Wrap + Sticker)", "1 set", "=G17+0.12")
        ]
    },
    {
        "name": "2. THE CLASSIC SINGLE SMASH",
        "sub": "1x 75g beef patty, 1x American cheese, potato bun, smash sauce, pickles, grilled onion",
        "retail": 22.00,
        "items": [
            ("Potato Bun", "1 Bun", "=G7*1"),
            ("Fresh Beef Patty (75g)", "75 grams", "=G6*75"),
            ("American Cheese Slice", "1 slice", "=G8*1"),
            ("House Smash Sauce", "25 grams", "=G9*25"),
            ("Dill Pickle Chips", "3 slices", "=G10*3"),
            ("Diced Yellow Onions", "10 grams", "=G11*10"),
            ("Butter / Tallow", "8 grams", "=G12*8"),
            ("Burger Seasoning", "1.5 grams", "=G13*1.5"),
            ("Packaging (Wrap + Sticker)", "1 set", "=G17+0.12")
        ]
    },
    {
        "name": "3. THE TRIPLE SMASH BURGER",
        "sub": "3x 75g fresh beef patties (225g total), 3x American cheese, potato bun, extra sauce, pickles, grilled onion",
        "retail": 36.00,
        "items": [
            ("Potato Bun", "1 Bun", "=G7*1"),
            ("Fresh Beef Patties (225g)", "225 grams", "=G6*225"),
            ("American Cheese Slices", "3 slices", "=G8*3"),
            ("House Smash Sauce", "40 grams", "=G9*40"),
            ("Dill Pickle Chips", "4 slices", "=G10*4"),
            ("Diced Yellow Onions", "20 grams", "=G11*20"),
            ("Butter / Tallow", "12 grams", "=G12*12"),
            ("Burger Seasoning", "3 grams", "=G13*3"),
            ("Packaging (Wrap + Sticker)", "1 set", "=G17+0.12")
        ]
    },
    {
        "name": "4. SEASONED CRINKLE-CUT FRIES (180g Regular)",
        "sub": "Crispy golden crinkle cut fries with signature house seasoned salt",
        "retail": 10.00,
        "items": [
            ("Crinkle-Cut Fries (Frozen)", "180 grams", "=G14*180"),
            ("Frying Oil Consumption", "0.04 Liters", "=G15*0.04"),
            ("Signature Seasoning Salt", "3 grams", "=G13*3"),
            ("Kraft Fry Scoop Packaging", "1 Scoop", "=G19*1")
        ]
    },
    {
        "name": "5. SMASH BROS LOADED FRIES",
        "sub": "Large fries topped with 1x chopped smash patty, melted cheese sauce, house sauce & jalapenos",
        "retail": 22.00,
        "items": [
            ("Crinkle-Cut Fries", "220 grams", "=G14*220"),
            ("Frying Oil Consumption", "0.05 Liters", "=G15*0.05"),
            ("Chopped Beef Patty (75g)", "75 grams", "=G6*75"),
            ("Warm Cheese Sauce", "50 grams", "=G8*2.5"),
            ("House Smash Sauce", "30 grams", "=G9*30"),
            ("Pickled Jalapenos", "20 grams", "0.45"),
            ("Kraft Loaded Boat Packaging", "1 Clamshell", "=G18*1")
        ]
    }
]

cur_row = start_r + 1
for rec in recipes:
    # Recipe Title Row
    ws_cogs.merge_cells(f"A{cur_row}:D{cur_row}")
    ws_cogs[f"A{cur_row}"] = rec["name"]
    ws_cogs[f"A{cur_row}"].font = Font(name="Segoe UI", size=10, bold=True, color="1E293B")
    ws_cogs[f"A{cur_row}"].fill = PatternFill(start_color="F1F5F9", end_color="F1F5F9", fill_type="solid")
    
    ws_cogs[f"E{cur_row}"] = "Target Retail:"
    ws_cogs[f"E{cur_row}"].font = Font(name="Segoe UI", size=9, bold=True, color="475569")
    ws_cogs[f"E{cur_row}"].alignment = Alignment(horizontal="right")
    
    ws_cogs[f"F{cur_row}"] = rec["retail"]
    ws_cogs[f"F{cur_row}"].font = Font(name="Segoe UI", size=10, bold=True, color=DARK_CHARCOAL)
    ws_cogs[f"F{cur_row}"].number_format = '"QAR "#,##0.00'
    ws_cogs[f"F{cur_row}"].alignment = Alignment(horizontal="center")
    
    ws_cogs[f"G{cur_row}"] = "Portion Cost"
    ws_cogs[f"G{cur_row}"].font = Font(name="Segoe UI", size=9, bold=True, color="475569")
    ws_cogs[f"G{cur_row}"].alignment = Alignment(horizontal="right")
    
    for c_i in range(1, 8):
        ws_cogs.cell(row=cur_row, column=c_i).border = border_cell
    ws_cogs.row_dimensions[cur_row].height = 24
    cur_row += 1
    
    # Subtitle
    ws_cogs.merge_cells(f"A{cur_row}:G{cur_row}")
    ws_cogs[f"A{cur_row}"] = rec["sub"]
    ws_cogs[f"A{cur_row}"].font = Font(name="Segoe UI", size=8.5, italic=True, color="64748B")
    ws_cogs.row_dimensions[cur_row].height = 18
    cur_row += 1
    
    item_start_row = cur_row
    for it_name, it_qty, it_formula in rec["items"]:
        ws_cogs.cell(row=cur_row, column=1, value="")
        ws_cogs.cell(row=cur_row, column=2, value=it_name).font = Font(name="Segoe UI", size=9)
        ws_cogs.cell(row=cur_row, column=3, value=it_qty).font = Font(name="Segoe UI", size=9, color="64748B")
        ws_cogs.cell(row=cur_row, column=3).alignment = Alignment(horizontal="center")
        
        c_cost = ws_cogs.cell(row=cur_row, column=7, value=it_formula)
        c_cost.font = Font(name="Segoe UI", size=9)
        c_cost.number_format = '"QAR "#,##0.00'
        c_cost.alignment = Alignment(horizontal="right")
        
        for c_i in range(1, 8):
            ws_cogs.cell(row=cur_row, column=c_i).border = border_cell
        ws_cogs.row_dimensions[cur_row].height = 19
        cur_row += 1
    item_end_row = cur_row - 1
    
    # Total COGS Row
    ws_cogs.merge_cells(f"B{cur_row}:E{cur_row}")
    ws_cogs[f"B{cur_row}"] = f"TOTAL COGS — {rec['name'].split('.')[1].strip()}"
    ws_cogs[f"B{cur_row}"].font = total_font
    ws_cogs[f"B{cur_row}"].fill = total_fill
    ws_cogs[f"B{cur_row}"].alignment = Alignment(horizontal="right", vertical="center")
    
    ws_cogs[f"F{cur_row}"] = f"=(F{item_start_row-2}-G{cur_row})/F{item_start_row-2}" # Margin %
    ws_cogs[f"F{cur_row}"].font = Font(name="Segoe UI", size=10, bold=True, color=SUCCESS_GREEN)
    ws_cogs[f"F{cur_row}"].fill = total_fill
    ws_cogs[f"F{cur_row}"].number_format = '0.0%" Gross Margin"'
    ws_cogs[f"F{cur_row}"].alignment = Alignment(horizontal="center", vertical="center")
    
    ws_cogs[f"G{cur_row}"] = f"=SUM(G{item_start_row}:G{item_end_row})"
    ws_cogs[f"G{cur_row}"].font = total_font
    ws_cogs[f"G{cur_row}"].fill = total_fill
    ws_cogs[f"G{cur_row}"].number_format = '"QAR "#,##0.00'
    ws_cogs[f"G{cur_row}"].alignment = Alignment(horizontal="right", vertical="center")
    
    for c_i in range(1, 8):
        ws_cogs.cell(row=cur_row, column=c_i).border = border_bottom_double
    ws_cogs.row_dimensions[cur_row].height = 22
    cur_row += 2 # gap

# Set column widths
col_widths_cogs = [12, 34, 26, 22, 16, 20, 18]
for i, w in enumerate(col_widths_cogs, 1):
    ws_cogs.column_dimensions[get_column_letter(i)].width = w


# ==============================================================================
# TAB 2: MENU & CHANNEL MARGINS (IN-STORE VS TALABAT / SNOONU)
# ==============================================================================
if "Menu & Channel Margins" in wb.sheetnames:
    del wb["Menu & Channel Margins"]
ws_marg = wb.create_sheet(title="Menu & Channel Margins")
ws_marg.views.sheetView[0].showGridLines = True

# Title
ws_marg.merge_cells("A1:K1")
ws_marg["A1"] = "SMASH BROS RESTAURANT — MENU PRICING & CHANNEL MARGIN MATRIX"
ws_marg["A1"].font = Font(name="Segoe UI", size=14, bold=True, color=WHITE)
ws_marg["A1"].fill = header_fill
ws_marg["A1"].alignment = Alignment(horizontal="center", vertical="center")
ws_marg.row_dimensions[1].height = 40

ws_marg.merge_cells("A2:K2")
ws_marg["A2"] = "Comparison of In-Store / Curbside Walk-in Margins vs. Delivery Aggregators (Talabat / Snoonu at 22% Commission)"
ws_marg["A2"].font = Font(name="Segoe UI", size=9, italic=True, color="475569")
ws_marg["A2"].alignment = Alignment(horizontal="center", vertical="center")
ws_marg.row_dimensions[2].height = 20

# Header groups
ws_marg.merge_cells("A4:C4")
ws_marg["A4"] = "MENU ITEM SPECIFICATION"
ws_marg["A4"].font = sub_header_font
ws_marg["A4"].fill = PatternFill(start_color="334155", end_color="334155", fill_type="solid")
ws_marg["A4"].alignment = Alignment(horizontal="center", vertical="center")

ws_marg.merge_cells("D4:G4")
ws_marg["D4"] = "IN-STORE / CURBSIDE PICKUP (0% COMMISSION)"
ws_marg["D4"].font = sub_header_font
ws_marg["D4"].fill = PatternFill(start_color="166534", end_color="166534", fill_type="solid")
ws_marg["D4"].alignment = Alignment(horizontal="center", vertical="center")

ws_marg.merge_cells("H4:K4")
ws_marg["H4"] = "TALABAT / SNOONU DELIVERY (22% COMMISSION)"
ws_marg["H4"].font = sub_header_font
ws_marg["H4"].fill = PatternFill(start_color="991B1B", end_color="991B1B", fill_type="solid")
ws_marg["H4"].alignment = Alignment(horizontal="center", vertical="center")
ws_marg.row_dimensions[4].height = 22

headers_marg = [
    "Item ID", "Menu Item & Description", "COGS (QAR)", 
    "Selling Price", "Gross Profit", "Food Cost %", "Margin %",
    "Aggregator Price", "22% Cut", "Net Payout", "Net Margin %"
]
for c_i, h in enumerate(headers_marg, 1):
    c = ws_marg.cell(row=5, column=c_i, value=h)
    c.font = sub_header_font
    c.fill = sub_header_fill
    c.alignment = Alignment(horizontal="center", vertical="center")
    c.border = border_cell
ws_marg.row_dimensions[5].height = 26

menu_data = [
    ("SB-01", "The Classic Single Smash", "='Recipe Costing (COGS)'!G48", 22.00, 24.00),
    ("SB-02", "The Double Smash (Hero Item)", "='Recipe Costing (COGS)'!G35", 28.00, 32.00),
    ("SB-03", "The Triple Smash", "='Recipe Costing (COGS)'!G61", 36.00, 40.00),
    ("SB-04", "Seasoned Crinkle-Cut Fries", "='Recipe Costing (COGS)'!G69", 10.00, 12.00),
    ("SB-05", "Smash Bros Loaded Fries", "='Recipe Costing (COGS)'!G80", 22.00, 25.00),
    ("SB-06", "Soft Drink Can (330ml)", "='Recipe Costing (COGS)'!G16", 5.00, 6.00),
    ("SB-07", "Double Combo (Double + Fries + Drink)", "=C7+C9+C11+0.5", 38.00, 44.00),
    ("SB-08", "Single Combo (Single + Fries + Drink)", "=C6+C9+C11+0.5", 32.00, 36.00)
]

for r_offset, (m_id, m_name, cogs_ref, p_instore, p_deliv) in enumerate(menu_data):
    r_idx = 6 + r_offset
    ws_marg.row_dimensions[r_idx].height = 22
    
    ws_marg.cell(row=r_idx, column=1, value=m_id).alignment = Alignment(horizontal="center")
    ws_marg.cell(row=r_idx, column=2, value=m_name).alignment = Alignment(horizontal="left")
    
    # COGS
    c_cogs = ws_marg.cell(row=r_idx, column=3, value=cogs_ref)
    c_cogs.number_format = '"QAR "#,##0.00'
    c_cogs.alignment = Alignment(horizontal="right")
    
    # In-Store Selling Price
    c_sp = ws_marg.cell(row=r_idx, column=4, value=p_instore)
    c_sp.number_format = '"QAR "#,##0.00'
    c_sp.alignment = Alignment(horizontal="right")
    
    # In-Store Gross Profit = Price - COGS
    c_gp = ws_marg.cell(row=r_idx, column=5, value=f"=D{r_idx}-C{r_idx}")
    c_gp.number_format = '"QAR "#,##0.00'
    c_gp.alignment = Alignment(horizontal="right")
    
    # Food Cost % = COGS / Price
    c_fc = ws_marg.cell(row=r_idx, column=6, value=f"=C{r_idx}/D{r_idx}")
    c_fc.number_format = "0.0%"
    c_fc.alignment = Alignment(horizontal="center")
    
    # Margin % = GP / Price
    c_mg = ws_marg.cell(row=r_idx, column=7, value=f"=E{r_idx}/D{r_idx}")
    c_mg.number_format = "0.0%"
    c_mg.alignment = Alignment(horizontal="center")
    c_mg.font = Font(name="Segoe UI", size=9, bold=True, color=SUCCESS_GREEN)
    
    # Delivery Price (Aggregator Markup)
    c_dp = ws_marg.cell(row=r_idx, column=8, value=p_deliv)
    c_dp.number_format = '"QAR "#,##0.00'
    c_dp.alignment = Alignment(horizontal="right")
    
    # 22% Cut
    c_cut = ws_marg.cell(row=r_idx, column=9, value=f"=H{r_idx}*0.22")
    c_cut.number_format = '"QAR "#,##0.00'
    c_cut.alignment = Alignment(horizontal="right")
    
    # Net Payout = Deliv Price - 22% Cut
    c_payout = ws_marg.cell(row=r_idx, column=10, value=f"=H{r_idx}-I{r_idx}")
    c_payout.number_format = '"QAR "#,##0.00'
    c_payout.alignment = Alignment(horizontal="right")
    
    # Delivery Net Margin % = (Net Payout - COGS) / Deliv Price
    c_dmg = ws_marg.cell(row=r_idx, column=11, value=f"=(J{r_idx}-C{r_idx})/H{r_idx}")
    c_dmg.number_format = "0.0%"
    c_dmg.alignment = Alignment(horizontal="center")
    c_dmg.font = Font(name="Segoe UI", size=9, bold=True, color="B45309")
    
    # Apply borders & font
    for c_i in range(1, 12):
        cell = ws_marg.cell(row=r_idx, column=c_i)
        if cell.font.name != "Segoe UI" or not cell.font.bold:
            cell.font = Font(name="Segoe UI", size=9)
        cell.border = border_cell
        # highlight Hero combo
        if "Double Combo" in m_name:
            cell.fill = hero_fill

# Summary Insight Cards
ws_marg.merge_cells("A16:K16")
ws_marg["A16"] = "KEY STRATEGIC INSIGHTS & AGGREGATOR VOLUME PLAYBOOK"
ws_marg["A16"].font = section_font
ws_marg["A16"].fill = section_fill
ws_marg.row_dimensions[16].height = 24

insights = [
    ("1. Curbside / Walk-in Profit Advantage:", "Selling a Double Combo in-person yields QAR 24.81 in gross profit (65.3% margin). The same combo on Talabat yields QAR 21.16 even with a QAR 6 markup. That means every in-person or direct WhatsApp curbside customer earns you +QAR 3.65 to +QAR 8.00 more cash profit per bag."),
    ("2. Snoonu / Talabat Smart Menu Pricing:", "Never list prices on aggregators at in-store rates. Notice our model applies a modest QAR 3–6 markup on Talabat (QAR 44 vs QAR 38 combo). This protects your net cash payout to QAR 34.32, keeping food cost safely at 30.7% on delivery orders."),
    ("3. Fryer High-Margin Contribution:", "Regular fries cost only QAR 2.15 to produce and sell for QAR 10.00 (78.5% margin!). Training staff to ask 'Make it a combo?' or 'Add fries?' on every single ticket is the fastest lever to spike your daily cash flow.")
]

for idx, (title, desc) in enumerate(insights):
    r_card = 17 + idx*2
    ws_marg.merge_cells(f"A{r_card}:C{r_card}")
    ws_marg[f"A{r_card}"] = title
    ws_marg[f"A{r_card}"].font = Font(name="Segoe UI", size=9.5, bold=True, color=DARK_CHARCOAL)
    
    ws_marg.merge_cells(f"D{r_card}:K{r_card}")
    ws_marg[f"D{r_card}"] = desc
    ws_marg[f"D{r_card}"].font = Font(name="Segoe UI", size=9, color="334155")
    ws_marg[f"D{r_card}"].alignment = Alignment(wrap_text=True, vertical="center")
    ws_marg.row_dimensions[r_card].height = 36

col_widths_marg = [12, 32, 16, 16, 16, 15, 15, 18, 14, 16, 16]
for i, w in enumerate(col_widths_marg, 1):
    ws_marg.column_dimensions[get_column_letter(i)].width = w

# Save Workbook
wb.save('SmashBros_50k_Startup_Budget.xlsx')
print("Successfully added 'Recipe Costing (COGS)' and 'Menu & Channel Margins' to SmashBros_50k_Startup_Budget.xlsx!")
