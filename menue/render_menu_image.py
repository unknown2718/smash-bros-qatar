import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1920, 1080
# Dark Charcoal Base (#131415)
img = Image.new('RGB', (W, H), color='#131415')
draw = ImageDraw.Draw(img)

def get_font(size, bold=False):
    font_names = [
        "C:\\Windows\\Fonts\\impact.ttf" if bold else "C:\\Windows\\Fonts\\segoeuib.ttf",
        "C:\\Windows\\Fonts\\arialbd.ttf" if bold else "C:\\Windows\\Fonts\\arial.ttf",
        "C:\\Windows\\Fonts\\tahoma.ttf"
    ]
    for fn in font_names:
        if os.path.exists(fn):
            try:
                return ImageFont.truetype(fn, size)
            except Exception:
                pass
    return ImageFont.load_default()

font_title = get_font(46, bold=True)
font_subtitle = get_font(20, bold=False)
font_cat = get_font(26, bold=True)
font_item_name = get_font(20, bold=True)
font_desc = get_font(13, bold=False)
font_price_meal = get_font(22, bold=True)
font_price_sand = get_font(13, bold=True)
font_price_single = get_font(22, bold=True)
font_badge = get_font(12, bold=True)
font_footer = get_font(15, bold=True)

# Master Brand Colors from Identity Guidelines
RUST = "#A84A28"       # Corten Rust
CYAN = "#3B6D81"       # Slate Cyan
NEON_CYAN = "#16CFF2"  # Cyan Accent Highlight
CHARCOAL = "#131415"   # Deep Charcoal
STEEL = "#CBCFCA"      # Raw Steel
WHITE = "#F6F5F2"      # Crisp White

# Corrugated Background Lines (Anthracite Shinko)
for x in range(0, W, 24):
    draw.rectangle([x, 0, x+4, H], fill='#17191C')

# Outer Industrial Steel Frame
draw.rectangle([15, 15, W-15, H-15], outline='#1F2329', width=6)
draw.rectangle([21, 21, W-21, H-21], outline=RUST, width=2)

# Corner Riveted Corten Plates
plate_size = 40
for px, py in [(15, 15), (W-15-plate_size, 15), (15, H-15-plate_size), (W-15-plate_size, H-15-plate_size)]:
    draw.rectangle([px, py, px+plate_size, py+plate_size], fill=RUST, outline=CHARCOAL, width=2)
    # Rivet
    draw.ellipse([px+14, py+14, px+26, py+26], fill=STEEL, outline=CHARCOAL, width=2)

# Header Section
draw.rectangle([35, 30, W-35, 140], fill='#181A1D', outline='#2D353F', width=1)

# Paste Official Master Horizontal Logo (with authentic circular SB emblem)
logo_path = 'packaging/SmashBros_Official_Horizontal_Logo_Master.png'
if os.path.exists(logo_path):
    hl = Image.open(logo_path).convert('RGBA')
    target_h = 95
    target_w = int(target_h * (2400 / 545)) # ~418px
    hl_resized = hl.resize((target_w, target_h), Image.Resampling.LANCZOS)
    img.paste(hl_resized, (50, 38), hl_resized)
else:
    draw.text((155, 46), "SMASH BROS RESTAURANT", fill=WHITE, font=font_title)
    draw.text((155, 96), "مطعم سماش بروز — SMASH BURGERS • FRIES • SHAKES", fill=RUST, font=font_subtitle)

# Header Tagline Banner
draw.rectangle([820, 50, 1360, 120], fill='#1C1F24', outline=RUST, width=1)
draw.text((850, 58), "★ 100% CERTIFIED FRESH BEEF • SMASHED TO ORDER ★", fill=RUST, font=font_badge)
draw.text((860, 85), "All burgers served on soft toasted gourmet potato buns", fill=STEEL, font=font_desc)

# Location Badge
draw.rectangle([W-430, 50, W-55, 120], fill='#1C1F24', outline=NEON_CYAN, width=1)
draw.text((W-410, 60), "QATAR SPORTS CLUB • GATE 4", fill=NEON_CYAN, font=font_badge)
draw.text((W-400, 85), "نادي قطر الرياضي — بوابة 4 | Car Service", fill=STEEL, font=font_desc)

# 3 Columns
col_w = 580
col_gap = 40
col1_x = 45
col2_x = col1_x + col_w + col_gap
col3_x = col2_x + col_w + col_gap
top_y = 160

# Column 1: BURGERS
draw.rectangle([col1_x, top_y, col1_x+col_w, top_y+42], fill='#1F2329', outline=RUST, width=1)
draw.text((col1_x+15, top_y+8), "SMASH BURGERS / برجر سماش", fill=WHITE, font=font_cat)

burgers = [
    ("CLASSIC SINGLE SMASH (75g)", "46 QAR", "Sandwich: 32", "Fresh 75g beef, American cheese, smash sauce, relish, grilled onion.", '#181A1D', '#2D353F'),
    ("CLASSIC DOUBLE SMASH (HERO 150g)", "54 QAR", "Sandwich: 40", "Twin lacy-crust patties, double cheese, smash sauce, relish, caramelized onion.", '#211B17', RUST),
    ("TRUFFLE MUSHROOM SMASH", "62 QAR", "Sandwich: 48", "Twin patties, rich chestnut Duxelles, sautéed mushrooms, Kaşar, Truffle Mayo.", '#172024', CYAN),
    ("SMOKY CHEDDAR & ONION", "58 QAR", "Sandwich: 44", "Twin patties, warm cheddar sauce, caramelized onions, crispy fried onions.", '#181A1D', '#2D353F'),
    ("PRIME CRISPY CHICKEN", "52 QAR", "Sandwich: 38", "Buttermilk chicken thigh, panko crunch, Gochujang glaze & mayo, red slaw.", '#181A1D', '#2D353F'),
]

by = top_y + 55
for name, p_meal, p_sand, desc, bg, border in burgers:
    draw.rectangle([col1_x, by, col1_x+col_w, by+105], fill=bg, outline=border, width=2)
    # Highlight accent bar
    if border == RUST:
        draw.rectangle([col1_x, by, col1_x+6, by+105], fill=RUST)
    elif border == CYAN:
        draw.rectangle([col1_x, by, col1_x+6, by+105], fill=NEON_CYAN)
        
    draw.text((col1_x+18, by+12), name, fill=WHITE, font=font_item_name)
    draw.text((col1_x+18, by+44), desc, fill=STEEL, font=font_desc)
    
    # Meal price
    draw.text((col1_x+col_w-115, by+12), p_meal, fill=NEON_CYAN if border != RUST else RUST, font=font_price_meal)
    draw.text((col1_x+col_w-115, by+48), p_sand, fill=STEEL, font=font_price_sand)
    draw.text((col1_x+col_w-115, by+72), "+ Fries & Drink", fill='#7E8488', font=font_desc)
    by += 118

# Column 2: SIDES
draw.rectangle([col2_x, top_y, col2_x+col_w, top_y+42], fill='#1F2329', outline=CYAN, width=1)
draw.text((col2_x+15, top_y+8), "SIGNATURE SIDES / المقبلات", fill=WHITE, font=font_cat)

sides = [
    ("CRINKLE FRIES (180g)", "14 QAR", "Golden ridged crinkle-cut fries with signature house seasoned salt.", '#181A1D', '#2D353F'),
    ("DIRTY LOADED FRIES", "28 QAR", "Crinkle fries, warm cheddar sauce, chopped seared beef, pickled jalapenos.", '#211B17', RUST),
    ("MAC & CHEESE BALLS (4 pcs)", "22 QAR", "Panko-crusted three-cheese macaroni bites served with house smash dip.", '#172024', CYAN),
    ("CRISPY ONION RINGS (8 pcs)", "18 QAR", "Hand-breaded jumbo sweet onion rings with smoky dipping sauce.", '#181A1D', '#2D353F'),
]

sy = top_y + 55
for name, price, desc, bg, border in sides:
    draw.rectangle([col2_x, sy, col2_x+col_w, sy+85], fill=bg, outline=border, width=1)
    if border == RUST:
        draw.rectangle([col2_x, sy, col2_x+6, sy+85], fill=RUST)
    elif border == CYAN:
        draw.rectangle([col2_x, sy, col2_x+6, sy+85], fill=NEON_CYAN)
        
    draw.text((col2_x+18, sy+12), name, fill=WHITE, font=font_item_name)
    draw.text((col2_x+18, sy+42), desc, fill=STEEL, font=font_desc)
    draw.text((col2_x+col_w-95, sy+15), price, fill=WHITE, font=font_price_single)
    sy += 98

# Extra Sides Box
draw.rectangle([col2_x, sy+10, col2_x+col_w, sy+90], fill='#181A1D', outline=RUST, width=1)
draw.text((col2_x+18, sy+22), "DIPS & EXTRAS (2.5 QAR each)", fill=RUST, font=font_item_name)
draw.text((col2_x+18, sy+52), "Smash Sauce | Truffle Mayo | Cheddar Melt | Sliced Pickles | Jalapenos", fill=STEEL, font=font_desc)

# Column 3: SHAKES & DRINKS
draw.rectangle([col3_x, top_y, col3_x+col_w, top_y+42], fill='#1F2329', outline=NEON_CYAN, width=1)
draw.text((col3_x+15, top_y+8), "SHAKES & CRAFT DRINKS / الميلك شيك", fill=WHITE, font=font_cat)

drinks = [
    ("BANANA BROWNIE SHAKE", "26 QAR", "Fresh ripe banana, vanilla custard, rich chocolate brownie chunks, cream.", '#211B17', RUST),
    ("REAL STRAWBERRY SHAKE", "26 QAR", "Whole macerated fresh strawberries, fruit swirl, creamy dairy custard.", '#181A1D', '#2D353F'),
    ("CHOCOLATE MILKSHAKE", "24 QAR", "Dutch dark cocoa, rich chocolate drizzle, whipped cream garnish.", '#181A1D', '#2D353F'),
    ("CITRUS CRAFT LEMONADE", "14 QAR", "Freshly squeezed lemons, crushed mint sprigs, sparkling ice.", '#172024', CYAN),
]

dy = top_y + 55
for name, price, desc, bg, border in drinks:
    draw.rectangle([col3_x, dy, col3_x+col_w, dy+85], fill=bg, outline=border, width=1)
    if border == RUST:
        draw.rectangle([col3_x, dy, col3_x+6, dy+85], fill=RUST)
    elif border == CYAN:
        draw.rectangle([col3_x, dy, col3_x+6, dy+85], fill=NEON_CYAN)
        
    draw.text((col3_x+18, dy+12), name, fill=WHITE, font=font_item_name)
    draw.text((col3_x+18, dy+42), desc, fill=STEEL, font=font_desc)
    draw.text((col3_x+col_w-95, dy+15), price, fill=WHITE, font=font_price_single)
    dy += 98

# Soft Drinks row
draw.rectangle([col3_x, dy+10, col3_x+col_w, dy+90], fill='#181A1D', outline='#2D353F', width=1)
draw.text((col3_x+18, dy+22), "SOFT DRINKS & WATER (6 QAR)", fill=WHITE, font=font_item_name)
draw.text((col3_x+18, dy+52), "Coca-Cola | Coke Zero | Sprite | Fanta Orange | Arwa Mineral Water", fill=STEEL, font=font_desc)

# Footer Bar
draw.rectangle([35, H-75, W-35, H-30], fill='#181A1D', outline='#2D353F', width=1)
draw.text((55, H-60), "🚗 CURBSIDE CAR SERVICE AVAILABLE AT QSC GATE 4", fill=WHITE, font=font_footer)
draw.text((700, H-60), "⚡ ALL BURGERS SMASHED FRESH TO ORDER — 100% CHILLED BEEF", fill=RUST, font=font_footer)
draw.text((W-450, H-60), "ORDER ONLINE ON TALABAT & SNOONU", fill=NEON_CYAN, font=font_footer)

out_path = r"menue/SmashBros_Storefront_Menu_Board_4K.png"
img.save(out_path, quality=95)
print(f"Updated official menu board image: {out_path}")
