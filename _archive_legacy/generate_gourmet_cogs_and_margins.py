import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

wb = openpyxl.load_workbook('SmashBros_50k_Startup_Budget.xlsx')

DARK_CHARCOAL = "1E222B"
STEEL_GREY = "2C323F"
WHITE = "FFFFFF"
BORDER_COLOR = "CBD5E1"
SUCCESS_GREEN = "16A34A"

thin_side = Side(border_style="thin", color=BORDER_COLOR)
border_cell = Border(left=thin_side, right=thin_side, top=thin_side, bottom=thin_side)
border_bottom_double = Border(left=thin_side, right=thin_side, top=thin_side, bottom=Side(border_style="double", color="000000"))

header_fill = PatternFill(start_color=DARK_CHARCOAL, end_color=DARK_CHARCOAL, fill_type="solid")
sub_header_fill = PatternFill(start_color=STEEL_GREY, end_color=STEEL_GREY, fill_type="solid")
section_fill = PatternFill(start_color="E2E8F0", end_color="E2E8F0", fill_type="solid")
section_font = Font(name="Segoe UI", size=10, bold=True, color="0F172A")
total_fill = PatternFill(start_color="FEF3C7", end_color="FEF3C7", fill_type="solid")
total_font = Font(name="Segoe UI", size=10, bold=True, color="92400E")
hero_fill = PatternFill(start_color="DCFCE7", end_color="DCFCE7", fill_type="solid")

# ==============================================================================
# TAB: Recipe Costing (COGS)
# ==============================================================================
if "Recipe Costing (COGS)" in wb.sheetnames:
    del wb["Recipe Costing (COGS)"]
ws_cogs = wb.create_sheet(title="Recipe Costing (COGS)")
ws_cogs.views.sheetView[0].showGridLines = True

# Title
ws_cogs.merge_cells("A1:G1")
ws_cogs["A1"] = "SMASH BROS RESTAURANT — GOURMET MASTER RECIPE COSTING (COGS)"
ws_cogs["A1"].font = Font(name="Segoe UI", size=14, bold=True, color=WHITE)
ws_cogs["A1"].fill = header_fill
ws_cogs["A1"].alignment = Alignment(horizontal="center", vertical="center")
ws_cogs.row_dimensions[1].height = 40

ws_cogs.merge_cells("A2:G2")
ws_cogs["A2"] = "Engineered from Chef Formulation Manual: Single & Double Burgers, 4 Sides, 3 Shakes & Craft Drinks (Doha Wholesale Pricing)"
ws_cogs["A2"].font = Font(name="Segoe UI", size=9, italic=True, color="475569")
ws_cogs["A2"].alignment = Alignment(horizontal="center", vertical="center")
ws_cogs.row_dimensions[2].height = 20

# Section A: Wholesale Ingredients
ws_cogs.merge_cells("A4:G4")
ws_cogs["A4"] = "SECTION A: WHOLESALE INGREDIENT COST MASTER (DOHA B2B SUPPLIERS)"
ws_cogs["A4"].font = section_font
ws_cogs["A4"].fill = section_fill
ws_cogs["A4"].alignment = Alignment(horizontal="left", vertical="center", indent=1)
ws_cogs.row_dimensions[4].height = 24

headers_ing = ["Item Code", "Ingredient Name", "Chef Manual Ref / Spec", "Wholesale Bulk Pack", "Pack Cost (QAR)", "Yield Unit", "Unit Cost (QAR)"]
for col_idx, h in enumerate(headers_ing, 1):
    c = ws_cogs.cell(row=5, column=col_idx, value=h)
    c.font = Font(name="Segoe UI", size=9.5, bold=True, color=WHITE)
    c.fill = sub_header_fill
    c.alignment = Alignment(horizontal="center", vertical="center")
    c.border = border_cell
ws_cogs.row_dimensions[5].height = 26

raw_ingredients = [
    ("ING-01", "80/20 Chilled Beef Chuck/Brisket", "Fresh minced beef blend", "10 kg Box", 320.00, "1 Gram (g)", "=E6/10000"),
    ("ING-02", "Fresh Chicken Thigh Fillet", "Aptal Solution brined (p.8)", "5 kg Pack", 110.00, "1 Gram (g)", "=E7/5000"),
    ("ING-03", "Gourmet Potato Bun / Brioche", "Americana / Martin's", "Pack of 48 buns", 86.40, "1 Bun", "=E8/48"),
    ("ING-04", "Real Melt American Cheese", "Kerrymaid / Arla Pro", "Block 84 Slices", 35.28, "1 Slice", "=E9/84"),
    ("ING-05", "Kaşar / Mozzarella Melting Cheese", "Blocks for Burgers & Mac", "2.5 kg Block", 70.00, "1 Gram (g)", "=E10/2500"),
    ("ING-06", "House Smash Burger Sauce", "Batch with relish/dijon (p.5)", "2.5 kg Batch", 42.00, "1 Gram (g)", "=E11/2500"),
    ("ING-07", "Truffle Paste / Truffle Mayo", "Trüflü Mayonez (p.1)", "1 kg Batch", 65.00, "1 Gram (g)", "=E12/1000"),
    ("ING-08", "Mushroom Duxelles & Sauté", "Duxelles & Mantar Sote (p.1,2)", "1 kg Batch", 55.00, "1 Gram (g)", "=E13/1000"),
    ("ING-09", "In-House Warm Cheddar Sauce", "Roux, cheddar & milk (p.10)", "2 Liter Batch", 36.00, "1 Gram (g)", "=E14/2000"),
    ("ING-10", "Gochujang Korean Chili Glaze/Mayo", "Gochujang Salça & Mayo (p.3,7)", "2 kg Batch", 44.00, "1 Gram (g)", "=E15/2000"),
    ("ING-11", "Caramelized / Sautéed Onions", "Karamelize Soğan (p.7)", "3 kg Batch", 18.00, "1 Gram (g)", "=E16/3000"),
    ("ING-12", "Crispy Fried Onions (Panko)", "Crispy topping / Onion rings", "1 kg Bag", 24.00, "1 Gram (g)", "=E17/1000"),
    ("ING-13", "Pickled Purple Cabbage & Onion Slaw", "Mor lahana turşu salata (p.23)", "2 kg Batch", 16.00, "1 Gram (g)", "=E18/2000"),
    ("ING-14", "Pickles & Cucumber Relish", "Salatalık Relish (p.6)", "2 kg Jar", 18.00, "1 Gram (g)", "=E19/2000"),
    ("ING-15", "Beef Tallow / Butter (Toasting)", "Pure butter / tallow glaze", "5 kg Tub", 95.00, "1 Gram (g)", "=E20/5000"),
    ("ING-16", "Crinkle-Cut Fries (Frozen)", "Lamb Weston / Lutosa 9mm", "2.5 kg Bag", 18.00, "1 Gram (g)", "=E21/2500"),
    ("ING-17", "High-Heat Frying Oil", "Commercial 18L Tin", "18 Liter Tin", 108.00, "1 Liter", "=E22/18"),
    ("ING-18", "Mac & Cheese Prepared Mix (Raw)", "Elbow mac, mornay & cheese (p.13)", "4 kg Batch", 64.00, "1 Gram (g)", "=E23/4000"),
    ("ING-19", "Panko Breadcrumbs & Egg Dip", "For Mac Balls & Onion Rings", "1 kg Batch", 15.00, "1 Gram (g)", "=E24/1000"),
    ("ING-20", "Fresh Onions (Large for Rings)", "Soğan Halkası (p.12)", "5 kg Bag", 12.00, "1 Gram (g)", "=E25/5000"),
    ("ING-21", "Vanilla / Chocolate Ice Cream", "Commercial Hard Scoop", "5 Liter Tub", 55.00, "1 Gram (g)", "=E26/5000"),
    ("ING-22", "Whole Fresh Milk", "Baladna / Almarai", "2 Liter Bottle", 12.00, "1 Liter", "=E27/2"),
    ("ING-23", "House Chocolate Brownie (Baked)", "Brownie Recipe (p.19)", "Tray 24 portions", 36.00, "1 Portion", "=E28/24"),
    ("ING-24", "Strawberries & Fruit Puree", "Frozen fruit & puree (p.21)", "1 kg Pack", 20.00, "1 Gram (g)", "=E29/1000"),
    ("ING-25", "Fresh Citrus Lemonade Base", "Limonata Recipe (p.22)", "3 Liter Batch", 18.00, "1 Liter", "=E30/3"),
    ("ING-26", "Soft Drink Can (330ml)", "Coca-Cola / Sprite Case", "Case of 24 cans", 48.00, "1 Can", "=E31/24"),
    ("ING-27", "Packaging: Burger Wrap + Box + Seal", "Greaseproof + Kraft Box", "Pack of 500", 375.00, "1 Set", "=E32/500"),
    ("ING-28", "Packaging: 16oz Shake Cup + Lid + Straw","Clear PET + Dome Lid", "Pack of 500", 350.00, "1 Set", "=E33/500")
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

# Section B: Product Recipes
start_r = 36
ws_cogs.merge_cells(f"A{start_r}:G{start_r}")
ws_cogs[f"A{start_r}"] = "SECTION B: FINISHED PRODUCT RECIPE BREAKDOWNS (COGS PER SERVING)"
ws_cogs[f"A{start_r}"].font = section_font
ws_cogs[f"A{start_r}"].fill = section_fill
ws_cogs[f"A{start_r}"].alignment = Alignment(horizontal="left", vertical="center", indent=1)
ws_cogs.row_dimensions[start_r].height = 24

recipes_spec = [
    # SINGLE SMASH
    {
        "id": "B-00",
        "name": "1. THE CLASSIC SINGLE SMASH (75g)",
        "sub": "1x 75g beef patty, potato bun, house smash sauce, 1x American cheese, cucumber relish, grilled onions",
        "retail": 22.00,
        "items": [
            ("Potato Bun", "1 Bun", "=G8*1"),
            ("80/20 Beef Patty (75g)", "75 grams", "=G6*75"),
            ("American Cheese Slice", "1 slice", "=G9*1"),
            ("House Smash Sauce (p.5)", "25 grams", "=G11*25"),
            ("Cucumber Relish (p.6)", "15 grams", "=G19*15"),
            ("Grilled / Sautéed Onions", "10 grams", "=G16*10"),
            ("Butter / Tallow Glaze", "8 grams", "=G20*8"),
            ("Packaging (Wrap + Box + Seal)", "1 Set", "=G32*1")
        ]
    },
    # DOUBLE SMASH (HERO)
    {
        "id": "B-01",
        "name": "2. THE CLASSIC DOUBLE SMASH (HERO 150g)",
        "sub": "2x 75g beef patties (150g), potato bun, house smash sauce, 2x American cheese, cucumber relish, grilled onions",
        "retail": 28.00,
        "items": [
            ("Potato Bun", "1 Bun", "=G8*1"),
            ("80/20 Beef Patties (150g)", "150 grams", "=G6*150"),
            ("American Cheese Slices", "2 slices", "=G9*2"),
            ("House Smash Sauce (p.5)", "30 grams", "=G11*30"),
            ("Cucumber Relish (p.6)", "20 grams", "=G19*20"),
            ("Grilled / Sautéed Onions", "15 grams", "=G16*15"),
            ("Butter / Tallow Glaze", "10 grams", "=G20*10"),
            ("Packaging (Wrap + Box + Seal)", "1 Set", "=G32*1")
        ]
    },
    # TRUFFLE MUSHROOM
    {
        "id": "B-02",
        "name": "3. TRUFFLE MUSHROOM SMASH (GOURMET HERO)",
        "sub": "2x 75g beef patties (150g), potato bun, rich chestnut Duxelles (p.1), sautéed mushrooms (p.2), Kaşar cheese, truffle mayo (p.1)",
        "retail": 36.00,
        "items": [
            ("Potato Bun", "1 Bun", "=G8*1"),
            ("80/20 Beef Patties (150g)", "150 grams", "=G6*150"),
            ("Kaşar / Melting Cheese", "30 grams", "=G10*30"),
            ("Mushroom Duxelles & Sauté (p.1,2)", "40 grams", "=G13*40"),
            ("Truffle Mayo (p.1)", "25 grams", "=G12*25"),
            ("Butter / Tallow Glaze", "10 grams", "=G20*10"),
            ("Packaging (Wrap + Box + Seal)", "1 Set", "=G32*1")
        ]
    },
    # SMOKY CHEDDAR
    {
        "id": "B-03",
        "name": "4. THE SMOKY CHEDDAR & CRISPY ONION",
        "sub": "2x 75g beef patties (150g), potato bun, warm cheddar mornay sauce (p.10), caramelized onions (p.7), crispy onions, 2x cheddar",
        "retail": 32.00,
        "items": [
            ("Potato Bun", "1 Bun", "=G8*1"),
            ("80/20 Beef Patties (150g)", "150 grams", "=G6*150"),
            ("American Cheese Slices", "2 slices", "=G9*2"),
            ("In-House Cheddar Sauce (p.10)", "40 grams", "=G14*40"),
            ("Caramelized Onions (p.7)", "25 grams", "=G16*25"),
            ("Crispy Fried Onions", "15 grams", "=G17*15"),
            ("Butter / Tallow Glaze", "10 grams", "=G20*10"),
            ("Packaging (Wrap + Box + Seal)", "1 Set", "=G32*1")
        ]
    },
    # CHICKEN
    {
        "id": "B-04",
        "name": "5. PRIME CRISPY CHICKEN (GOCHUJANG SLAW)",
        "sub": "150g buttermilk-brined crispy chicken thigh (p.8), Gochujang glaze & mayo (p.3,7), purple cabbage & pickled onion slaw (p.23)",
        "retail": 30.00,
        "items": [
            ("Potato Bun", "1 Bun", "=G8*1"),
            ("Chicken Thigh Fillet (150g)", "150 grams", "=G7*150"),
            ("Panko Breading & Fry Oil", "40g / 0.05L", "=G24*30+G22*0.05"),
            ("Gochujang Mayo (p.7)", "30 grams", "=G15*30"),
            ("Pickled Purple Cabbage Slaw (p.23)", "40 grams", "=G18*40"),
            ("Packaging (Wrap + Box + Seal)", "1 Set", "=G32*1")
        ]
    },
    # SIDES
    {
        "id": "S-01",
        "name": "6. SEASONED CRINKLE-CUT FRIES (180g Regular)",
        "sub": "Crispy golden crinkle cut fries tossed in signature house seasoning salt",
        "retail": 10.00,
        "items": [
            ("Crinkle-Cut Fries (Frozen)", "180 grams", "=G21*180"),
            ("Frying Oil Consumption", "0.04 Liters", "=G22*0.04"),
            ("Packaging Scoop Box", "1 Box", "0.20")
        ]
    },
    {
        "id": "S-02",
        "name": "7. SMASH BROS LOADED DIRTY FRIES",
        "sub": "220g fries topped with 75g chopped beef patty, warm cheddar sauce (p.10), house burger sauce & jalapeños",
        "retail": 24.00,
        "items": [
            ("Crinkle-Cut Fries", "220 grams", "=G21*220"),
            ("Frying Oil Consumption", "0.05 Liters", "=G22*0.05"),
            ("Chopped Beef Patty (75g)", "75 grams", "=G6*75"),
            ("Warm Cheddar Sauce (p.10)", "50 grams", "=G14*50"),
            ("House Smash Sauce (p.5)", "30 grams", "=G11*30"),
            ("Pickles & Jalapeño", "20 grams", "=G19*20"),
            ("Thermal Clamshell Packaging", "1 Box", "0.55")
        ]
    },
    {
        "id": "S-03",
        "name": "8. CRISPY MAC & CHEESE BALLS (4 PIECES)",
        "sub": "4x 36g panko-breaded mac & cheese balls (p.13-14), cheddar & mozzarella mornay, golden fried, served with dip",
        "retail": 18.00,
        "items": [
            ("Mac & Cheese Mix (144g total)", "144 grams", "=G23*144"),
            ("Panko & Egg Breading (30g)", "30 grams", "=G24*30"),
            ("Frying Oil Consumption", "0.05 Liters", "=G22*0.05"),
            ("Dip Sauce (Truffle or Sriracha Mayo)", "30 grams", "=G12*15+G11*15"),
            ("Packaging Scoop Box", "1 Box", "0.45")
        ]
    },
    {
        "id": "S-04",
        "name": "9. CRISPY BATTERED ONION RINGS (8 PIECES)",
        "sub": "Fresh yellow onion rings in sparkling soda batter & crunchy panko (p.12), served with house sauce",
        "retail": 14.00,
        "items": [
            ("Fresh Onion Rings (150g)", "150 grams", "=G25*150"),
            ("Soda Batter & Panko (50g)", "50 grams", "=G24*50"),
            ("Frying Oil Consumption", "0.04 Liters", "=G22*0.04"),
            ("Dip Sauce (House Burger Sauce)", "30 grams", "=G11*30"),
            ("Packaging Scoop Box", "1 Box", "0.35")
        ]
    },
    # SHAKES & DRINKS
    {
        "id": "D-01",
        "name": "10. CLASSIC CHOCOLATE MILKSHAKE (16oz)",
        "sub": "100g rich chocolate ice cream, 120g whole milk, 120g ice, chocolate sauce drizzle (p.21)",
        "retail": 18.00,
        "items": [
            ("Chocolate Ice Cream", "100 grams", "=G26*100"),
            ("Whole Fresh Milk", "0.12 Liters", "=G27*0.12"),
            ("Ice & Chocolate Drizzle", "120g Ice + 15g Sauce", "0.40"),
            ("16oz PET Cup + Dome Lid + Straw", "1 Set", "=G33*1")
        ]
    },
    {
        "id": "D-02",
        "name": "11. REAL STRAWBERRY MILKSHAKE (16oz)",
        "sub": "100g vanilla ice cream, 65g frozen strawberries, 14g strawberry marmalade, 120g milk, ice (p.21)",
        "retail": 20.00,
        "items": [
            ("Vanilla Ice Cream", "100 grams", "=G26*100"),
            ("Whole Fresh Milk", "0.12 Liters", "=G27*0.12"),
            ("Real Strawberries & Marmalade (p.21)", "80 grams", "=G29*80"),
            ("16oz PET Cup + Dome Lid + Straw", "1 Set", "=G33*1")
        ]
    },
    {
        "id": "D-03",
        "name": "12. BANANA BROWNIE BLAST SHAKE (16oz - SIGNATURE)",
        "sub": "100g vanilla ice cream, fresh ripe banana, 30g chunks of house-baked chocolate brownie (p.19), whole milk (p.21)",
        "retail": 22.00,
        "items": [
            ("Vanilla Ice Cream", "100 grams", "=G26*100"),
            ("Whole Fresh Milk", "0.12 Liters", "=G27*0.12"),
            ("Fresh Ripe Banana (80g)", "80 grams", "0.60"),
            ("House-Baked Brownie Chunks (p.19)", "30 grams (~0.5 portion)", "=G28*0.5"),
            ("16oz PET Cup + Dome Lid + Straw", "1 Set", "=G33*1")
        ]
    },
    {
        "id": "D-04",
        "name": "13. FRESH CITRUS CRAFT LEMONADE (16oz)",
        "sub": "House squeezed lemon & orange juice with fresh citrus zest reduction syrup (p.22), poured over ice",
        "retail": 12.00,
        "items": [
            ("Craft Limonata Base (p.22)", "0.35 Liters", "=G30*0.35"),
            ("Ice & Lemon Wheel Garnish", "150g Ice", "0.30"),
            ("16oz PET Cup + Flat Lid + Straw", "1 Set", "=G33*1")
        ]
    }
]

cur_row = start_r + 1
recipe_total_rows = {}

for rec in recipes_spec:
    # Title Row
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
    
    # Total Row
    ws_cogs.merge_cells(f"B{cur_row}:E{cur_row}")
    ws_cogs[f"B{cur_row}"] = f"TOTAL COGS — {rec['name'].split('.')[1].strip()}"
    ws_cogs[f"B{cur_row}"].font = total_font
    ws_cogs[f"B{cur_row}"].fill = total_fill
    ws_cogs[f"B{cur_row}"].alignment = Alignment(horizontal="right", vertical="center")
    
    # Margin %
    ws_cogs[f"F{cur_row}"] = f"=(F{item_start_row-2}-G{cur_row})/F{item_start_row-2}"
    ws_cogs[f"F{cur_row}"].font = Font(name="Segoe UI", size=10, bold=True, color=SUCCESS_GREEN)
    ws_cogs[f"F{cur_row}"].fill = total_fill
    ws_cogs[f"F{cur_row}"].number_format = '0.0%" Margin"'
    ws_cogs[f"F{cur_row}"].alignment = Alignment(horizontal="center", vertical="center")
    
    # Sum formula
    ws_cogs[f"G{cur_row}"] = f"=SUM(G{item_start_row}:G{item_end_row})"
    ws_cogs[f"G{cur_row}"].font = total_font
    ws_cogs[f"G{cur_row}"].fill = total_fill
    ws_cogs[f"G{cur_row}"].number_format = '"QAR "#,##0.00'
    ws_cogs[f"G{cur_row}"].alignment = Alignment(horizontal="right", vertical="center")
    
    for c_i in range(1, 8):
        ws_cogs.cell(row=cur_row, column=c_i).border = border_bottom_double
    ws_cogs.row_dimensions[cur_row].height = 22
    
    recipe_total_rows[rec["id"]] = cur_row
    cur_row += 2

col_widths_cogs = [12, 36, 26, 22, 16, 20, 18]
for i, w in enumerate(col_widths_cogs, 1):
    ws_cogs.column_dimensions[get_column_letter(i)].width = w


# ==============================================================================
# TAB: Menu & Channel Margins (In-Store vs Talabat / Snoonu)
# ==============================================================================
if "Menu & Channel Margins" in wb.sheetnames:
    del wb["Menu & Channel Margins"]
ws_marg = wb.create_sheet(title="Menu & Channel Margins")
ws_marg.views.sheetView[0].showGridLines = True

# Title
ws_marg.merge_cells("A1:K1")
ws_marg["A1"] = "SMASH BROS RESTAURANT — GOURMET MENU & CHANNEL MARGIN MATRIX"
ws_marg["A1"].font = Font(name="Segoe UI", size=14, bold=True, color=WHITE)
ws_marg["A1"].fill = header_fill
ws_marg["A1"].alignment = Alignment(horizontal="center", vertical="center")
ws_marg.row_dimensions[1].height = 40

ws_marg.merge_cells("A2:K2")
ws_marg["A2"] = "Single & Double Burgers, Full Meals, 4 Sides, 3 Shakes & Drinks: In-Store (0% Fee) vs. Talabat & Snoonu (22% Commission)"
ws_marg["A2"].font = Font(name="Segoe UI", size=9, italic=True, color="475569")
ws_marg["A2"].alignment = Alignment(horizontal="center", vertical="center")
ws_marg.row_dimensions[2].height = 20

# Header groups
ws_marg.merge_cells("A4:C4")
ws_marg["A4"] = "MENU ITEM SPECIFICATION"
ws_marg["A4"].font = Font(name="Segoe UI", size=9.5, bold=True, color=WHITE)
ws_marg["A4"].fill = PatternFill(start_color="334155", end_color="334155", fill_type="solid")
ws_marg["A4"].alignment = Alignment(horizontal="center", vertical="center")

ws_marg.merge_cells("D4:G4")
ws_marg["D4"] = "IN-STORE / CURBSIDE (0% COMMISSION)"
ws_marg["D4"].font = Font(name="Segoe UI", size=9.5, bold=True, color=WHITE)
ws_marg["D4"].fill = PatternFill(start_color="166534", end_color="166534", fill_type="solid")
ws_marg["D4"].alignment = Alignment(horizontal="center", vertical="center")

ws_marg.merge_cells("H4:K4")
ws_marg["H4"] = "TALABAT / SNOONU DELIVERY (22% CUT)"
ws_marg["H4"].font = Font(name="Segoe UI", size=9.5, bold=True, color=WHITE)
ws_marg["H4"].fill = PatternFill(start_color="991B1B", end_color="991B1B", fill_type="solid")
ws_marg["H4"].alignment = Alignment(horizontal="center", vertical="center")
ws_marg.row_dimensions[4].height = 22

headers_marg = [
    "Item ID", "Menu Item & Recipe Name", "COGS (QAR)", 
    "In-Store Price", "Gross Profit", "Food Cost %", "Margin %",
    "Delivery Price", "22% Cut", "Net Payout", "Net Margin %"
]
for c_i, h in enumerate(headers_marg, 1):
    c = ws_marg.cell(row=5, column=c_i, value=h)
    c.font = Font(name="Segoe UI", size=9.5, bold=True, color=WHITE)
    c.fill = sub_header_fill
    c.alignment = Alignment(horizontal="center", vertical="center")
    c.border = border_cell
ws_marg.row_dimensions[5].height = 26

# Menu items matching recipes exactly
# Row 6 is Single Smash, Row 7 is Double Smash, etc.
menu_catalog = [
    # Sandwiches Only
    ("SB-00", "The Classic Single Smash (75g)", f"='Recipe Costing (COGS)'!G{recipe_total_rows['B-00']}", 22.00, 26.00),
    ("SB-01", "The Classic Double Smash (Hero 150g)", f"='Recipe Costing (COGS)'!G{recipe_total_rows['B-01']}", 28.00, 32.00),
    ("SB-02", "Truffle Mushroom Smash (Gourmet Hero)", f"='Recipe Costing (COGS)'!G{recipe_total_rows['B-02']}", 36.00, 42.00),
    ("SB-03", "Smoky Cheddar & Crispy Onion", f"='Recipe Costing (COGS)'!G{recipe_total_rows['B-03']}", 32.00, 36.00),
    ("SB-04", "Prime Crispy Chicken (Gochujang Slaw)", f"='Recipe Costing (COGS)'!G{recipe_total_rows['B-04']}", 30.00, 34.00),
    # 4 Sides
    ("SB-05", "Seasoned Crinkle-Cut Fries (180g)", f"='Recipe Costing (COGS)'!G{recipe_total_rows['S-01']}", 10.00, 12.00),
    ("SB-06", "Smash Bros Loaded Dirty Fries", f"='Recipe Costing (COGS)'!G{recipe_total_rows['S-02']}", 24.00, 28.00),
    ("SB-07", "Crispy Mac & Cheese Balls (4 pcs)", f"='Recipe Costing (COGS)'!G{recipe_total_rows['S-03']}", 18.00, 22.00),
    ("SB-08", "Crispy Battered Onion Rings (8 pcs)", f"='Recipe Costing (COGS)'!G{recipe_total_rows['S-04']}", 14.00, 16.00),
    # 3 Shakes & Craft Drinks
    ("SB-09", "Classic Chocolate Milkshake (16oz)", f"='Recipe Costing (COGS)'!G{recipe_total_rows['D-01']}", 18.00, 22.00),
    ("SB-10", "Real Strawberry Milkshake (16oz)", f"='Recipe Costing (COGS)'!G{recipe_total_rows['D-02']}", 20.00, 24.00),
    ("SB-11", "Banana Brownie Blast Shake (16oz)", f"='Recipe Costing (COGS)'!G{recipe_total_rows['D-03']}", 22.00, 26.00),
    ("SB-12", "Fresh Citrus Craft Lemonade (16oz)", f"='Recipe Costing (COGS)'!G{recipe_total_rows['D-04']}", 12.00, 14.00),
    ("SB-13", "Soft Drink Can (330ml)", "='Recipe Costing (COGS)'!G31", 5.00, 6.00),
    # FULL MEALS (Burger + Fries + Drink)
    ("SB-MEAL-00", "Classic Single Meal (Single + Fries + Drink)", "=C6+C11+C19+0.5", 32.00, 38.00),
    ("SB-MEAL-01", "Hero Classic Double Meal (Double + Fries + Drink)", "=C7+C11+C19+0.5", 38.00, 45.00),
    ("SB-MEAL-02", "Truffle Gourmet Meal (Truffle + Fries + Drink)", "=C8+C11+C19+0.5", 46.00, 54.00),
    ("SB-MEAL-03", "Smoky Cheddar Meal (Cheddar + Fries + Drink)", "=C9+C11+C19+0.5", 42.00, 48.00),
    ("SB-MEAL-04", "Prime Crispy Chicken Meal (Chicken + Fries + Drink)", "=C10+C11+C19+0.5", 40.00, 46.00),
    ("SB-VIP-01", "Ultimate Truffle VIP Combo (Truffle + Mac Balls + Shake)", "=C8+C13+C17+0.5", 65.00, 75.00)
]

for r_offset, (m_id, m_name, cogs_ref, p_instore, p_deliv) in enumerate(menu_catalog):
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
    
    for c_i in range(1, 12):
        cell = ws_marg.cell(row=r_idx, column=c_i)
        if cell.font.name != "Segoe UI" or not cell.font.bold:
            cell.font = Font(name="Segoe UI", size=9)
        cell.border = border_cell
        if "Meal" in m_name or "VIP" in m_name or "Hero" in m_name:
            cell.fill = hero_fill

# Strategic Insights
card_r = 6 + len(menu_catalog) + 2
ws_marg.merge_cells(f"A{card_r}:K{card_r}")
ws_marg[f"A{card_r}"] = "CULINARY & AGGREGATOR PROFIT STRATEGY"
ws_marg[f"A{card_r}"].font = section_font
ws_marg[f"A{card_r}"].fill = section_fill
ws_marg.row_dimensions[card_r].height = 24

chef_insights = [
    ("1. Single vs. Double Meal Anchor Ladder:", "Offering the Single Meal at QAR 32 in-store provides a strong budget entry-point for gym-goers and students. Crucially, it makes the Hero Double Meal at QAR 38 look irresistible (+QAR 6 for double beef and double cheese!), effortlessly driving 75%+ of customers to upgrade."),
    ("2. High-Margin Chef Sides (Mac & Cheese & Onion Rings):", "Sides like Fried Mac & Cheese Balls and Onion Rings cost only QAR 2.20 – 4.70 to prepare but sell for QAR 14 – 18. They provide phenomenal gross margins (>73%) and give your menu gourmet authenticity over standard fries."),
    ("3. Truffle Mushroom Smash as Revenue Engine:", "With chestnut mushroom Duxelles and Truffle Mayo, this burger easily sells for QAR 36 in-store and QAR 42 on Talabat. It produces QAR 23.80 in net profit per burger—making it your highest cash-generating item.")
]

for idx, (title, desc) in enumerate(chef_insights):
    r_card = card_r + 1 + idx*2
    ws_marg.merge_cells(f"A{r_card}:C{r_card}")
    ws_marg[f"A{r_card}"] = title
    ws_marg[f"A{r_card}"].font = Font(name="Segoe UI", size=9.5, bold=True, color=DARK_CHARCOAL)
    
    ws_marg.merge_cells(f"D{r_card}:K{r_card}")
    ws_marg[f"D{r_card}"] = desc
    ws_marg[f"D{r_card}"].font = Font(name="Segoe UI", size=9, color="334155")
    ws_marg[f"D{r_card}"].alignment = Alignment(wrap_text=True, vertical="center")
    ws_marg.row_dimensions[r_card].height = 36

col_widths_marg = [14, 38, 16, 16, 16, 15, 15, 18, 14, 16, 16]
for i, w in enumerate(col_widths_marg, 1):
    ws_marg.column_dimensions[get_column_letter(i)].width = w

wb.save('SmashBros_50k_Startup_Budget.xlsx')
print("Successfully generated updated workbook with Single Smash & Double Smash Meals!")
