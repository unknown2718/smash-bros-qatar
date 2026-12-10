import os
from PIL import Image, ImageDraw, ImageFont

W, H = 3840, 2160 # 4K UHD
img = Image.new('RGB', (W, H), color='#0C0E10')
draw = ImageDraw.Draw(img)

def get_font(size, bold=True):
    for fn in ["C:\\Windows\\Fonts\\impact.ttf", "C:\\Windows\\Fonts\\arialbd.ttf", "C:\\Windows\\Fonts\\segoeuib.ttf"]:
        if os.path.exists(fn):
            try:
                return ImageFont.truetype(fn, size)
            except Exception:
                pass
    return ImageFont.load_default()

font_header = get_font(72, bold=True)
font_panel_title = get_font(64, bold=True)
font_sec = get_font(38, bold=True)
font_item_name = get_font(32, bold=True)
font_price_big = get_font(44, bold=True)
font_price_sub = get_font(26, bold=True)
font_desc = get_font(21, bold=False)
font_pill = get_font(18, bold=True)
font_footer = get_font(26, bold=True)

# Master Brand Colors
RUST = "#A84A28"       # Corten Rust
CYAN = "#3B6D81"       # Slate Cyan
NEON = "#16CFF2"       # Electric Neon Accent
CHARCOAL = "#121417"   # Deep Charcoal
STEEL = "#CBCFCA"      # Raw Steel
WHITE = "#F6F5F2"      # Crisp White
GOLD = "#FFAA33"       # Cheddar Gold
GREEN = "#10B981"      # Crispy Green

# Background Shinko Corrugated Lines
for x in range(0, W, 24):
    draw.rectangle([x, 0, x+4, H], fill='#101316')

# ----------------------------------------------------
# 1. TOP GLOBAL HEADER (Fascia)
# ----------------------------------------------------
draw.rectangle([60, 40, W-60, 200], fill='#14171A', outline='#2D353F', width=2)

# Paste Official Master Horizontal Logo
logo_path = 'packaging/SmashBros_Official_Horizontal_Logo_Master.png'
if os.path.exists(logo_path):
    hl = Image.open(logo_path).convert('RGBA')
    lh = 130
    lw = int(lh * (2400 / 545))
    hl_res = hl.resize((lw, lh), Image.Resampling.LANCZOS)
    img.paste(hl_res, (90, 55), hl_res)
else:
    draw.text((90, 70), "SMASH BROS RESTAURANT", fill=WHITE, font=font_header)

# Center Banner on Header
draw.rectangle([W//2 - 450, 60, W//2 + 450, 180], fill='#191D22', outline=RUST, width=2)
draw.text((W//2 - 410, 75), "★ 100% FRESH CHILLED BEEF • SMASHED TO ORDER ★", fill=RUST, font=font_sec)
draw.text((W//2 - 380, 130), "Soft Toasted Gourmet Potato Buns • Smashed Lacy Crisp Edges", fill=STEEL, font=font_desc)

# Location on Right
draw.rectangle([W - 680, 60, W - 90, 180], fill='#191D22', outline=NEON, width=2)
draw.text((W - 650, 75), "QATAR SPORTS CLUB • GATE 4", fill=NEON, font=font_sec)
draw.text((W - 640, 130), "نادي قطر الرياضي — بوابة 4 | Curbside Car Service", fill=STEEL, font=font_desc)

# ----------------------------------------------------
# 3 MAIN VERTICAL PANELS
# ----------------------------------------------------
panel_top = 240
panel_bottom = H - 90
panel_w = 1180
panel_gap = 50

p1_x = 70
p2_x = p1_x + panel_w + panel_gap
p3_x = p2_x + panel_w + panel_gap

# ====================================================
# PANEL 1: BURGER SMASH (SANDWICHES & INGREDIENTS)
# ====================================================
draw.rectangle([p1_x, panel_top, p1_x + panel_w, panel_bottom], fill=CHARCOAL, outline='#2A313A', width=3)
# Corten Rust top accent plate
draw.rectangle([p1_x, panel_top, p1_x + panel_w, panel_top + 10], fill=RUST)
# Panel Title
draw.rectangle([p1_x + 30, panel_top + 30, p1_x + panel_w - 30, panel_top + 130], fill='#171A1E', outline='#2A313A', width=1)
draw.text((p1_x + 50, panel_top + 45), "BURGER ", fill=WHITE, font=font_panel_title)
draw.text((p1_x + 290, panel_top + 45), "SMASH", fill=NEON, font=font_panel_title)
draw.text((p1_x + panel_w - 320, panel_top + 60), "برجر سماش (ساندوتش)", fill=STEEL, font=font_sec)

# Hero Burger: CLASSIC DOUBLE SMASH (HERO)
bx = p1_x + 30
by = panel_top + 155
draw.rectangle([bx, by, bx + panel_w - 60, by + 340], fill='#1A1E22', outline=RUST, width=3)
draw.rectangle([bx, by, bx + 10, by + 340], fill=RUST)
draw.text((bx + 30, by + 20), "CLASSIC DOUBLE SMASH (HERO)", fill=WHITE, font=font_sec)
draw.rectangle([bx + 540, by + 25, bx + 640, by + 65], fill=RUST)
draw.text((bx + 550, by + 30), "SB-01", fill=WHITE, font=font_pill)
draw.text((bx + panel_w - 240, by + 20), "40 QAR", fill=RUST, font=font_price_big)
draw.text((bx + panel_w - 240, by + 75), "Sandwich Only", fill=STEEL, font=font_desc)

# Checklist
cl_items = [
    "☑ Twin 75g Fresh Smashed Beef (150g)", "☑ Double Melted American Cheese",
    "☑ Secret House Smash Sauce", "☑ Diced Sour Cucumber Dill Pickles",
    "☑ Slow Caramelized Sweet Onions", "☑ Butter-Toasted Gourmet Potato Bun"
]
cy = by + 120
for i, item in enumerate(cl_items):
    ix = bx + 30 if (i % 2 == 0) else bx + 550
    iy = cy + (i // 2) * 45
    draw.text((ix, iy), item, fill=WHITE, font=font_desc)

# Sub-burgers list
sub_burgers = [
    ("THE CLASSIC SINGLE SMASH (75g)", "SB-00", "32 QAR", "Meal: 46 QAR", "Single 75g beef patty, American cheese, smash sauce, pickles, grilled onions.", STEEL),
    ("TRUFFLE MUSHROOM SMASH", "SB-02", "48 QAR", "Meal: 62 QAR", "Twin smashed beef, rich sautéed button mushrooms, chestnut Duxelles, Kaşar, Truffle Mayo.", CYAN),
    ("SMOKY CHEDDAR & ONION", "SB-03", "44 QAR", "Meal: 58 QAR", "Twin smashed beef, velvety warm cheddar sauce, double cheddar, crispy fried onions, BBQ glaze.", GOLD),
    ("PRIME CRISPY CHICKEN", "SB-04", "38 QAR", "Meal: 52 QAR", "Buttermilk-brined crispy chicken thigh, Gochujang glaze & mayo, red cabbage slaw, brioche bun.", GREEN)
]

sy = by + 370
for name, code, sand_p, meal_p, desc, border_color in sub_burgers:
    draw.rectangle([bx, sy, bx + panel_w - 60, sy + 270], fill='#16191D', outline='#252B33', width=1)
    draw.rectangle([bx, sy, bx + 8, sy + 270], fill=border_color)
    draw.text((bx + 25, sy + 20), name, fill=WHITE, font=font_item_name)
    draw.rectangle([bx + 25, sy + 65, bx + 115, sy + 100], fill='#252B33')
    draw.text((bx + 35, sy + 70), code, fill=STEEL, font=font_pill)
    draw.text((bx + 25, sy + 120), desc, fill='#9BA3AB', font=font_desc)
    
    # Price
    draw.text((bx + panel_w - 220, sy + 25), sand_p, fill=WHITE, font=font_price_big)
    draw.text((bx + panel_w - 220, sy + 80), meal_p, fill=RUST, font=font_price_sub)
    draw.text((bx + panel_w - 220, sy + 125), "+Fries & Drink", fill=STEEL, font=font_desc)
    sy += 295

# ====================================================
# PANEL 2: THE COMBOS (ALL MEALS & VIP)
# ====================================================
draw.rectangle([p2_x, panel_top, p2_x + panel_w, panel_bottom], fill=CHARCOAL, outline='#2A313A', width=3)
draw.rectangle([p2_x, panel_top, p2_x + panel_w, panel_top + 10], fill=NEON)

# Title
draw.rectangle([p2_x + 30, panel_top + 30, p2_x + panel_w - 30, panel_top + 130], fill='#171A1E', outline='#2A313A', width=1)
draw.text((p2_x + 50, panel_top + 45), "THE ", fill=WHITE, font=font_panel_title)
draw.text((p2_x + 190, panel_top + 45), "COMBOS", fill=NEON, font=font_panel_title)
draw.text((p2_x + panel_w - 300, panel_top + 60), "وجبات الكومبو الكاملة", fill=STEEL, font=font_sec)

# Make It A Meal Banner
cx_box = p2_x + 30
cy_box = panel_top + 155
draw.rectangle([cx_box, cy_box, cx_box + panel_w - 60, cy_box + 120], fill='#1F262F', outline=NEON, width=2)
draw.text((cx_box + 30, cy_box + 25), "MAKE IT A MEAL: +14 QAR", fill=NEON, font=font_sec)
draw.text((cx_box + 30, cy_box + 70), "Every meal includes 180g Seasoned Crinkle Fries + Ice Cold Drink Can (330ml)", fill=WHITE, font=font_desc)
draw.text((cx_box + panel_w - 200, cy_box + 35), "🍟 🥤", font=font_sec)

# All Meals List
meals = [
    ("CLASSIC SINGLE SMASH MEAL", "SB-M00", "46 QAR", "75g Single Beef Patty + American Cheese + Crinkle Fries + Drink", STEEL),
    ("HERO CLASSIC DOUBLE MEAL ★", "SB-M01", "54 QAR", "150g Twin Beef Patties + Double Cheese + Crinkle Fries + Drink [BESTSELLER]", NEON),
    ("PRIME CRISPY CHICKEN MEAL", "SB-M02", "52 QAR", "Buttermilk Fried Chicken + Gochujang Slaw + Crinkle Fries + Drink", GREEN),
    ("SMOKY CHEDDAR & ONION MEAL", "SB-M03", "58 QAR", "Twin Beef + Cheddar Sauce + Fried Onion Strings + Crinkle Fries + Drink", GOLD),
    ("TRUFFLE GOURMET SMASH MEAL", "SB-M04", "62 QAR", "Twin Beef + Chestnut Duxelles + Black Truffle Mayo + Crinkle Fries + Drink", CYAN),
]

my = cy_box + 145
for m_name, m_code, m_price, m_desc, m_color in meals:
    draw.rectangle([cx_box, my, cx_box + panel_w - 60, my + 175], fill='#16191D', outline='#252B33', width=1)
    draw.rectangle([cx_box, my, cx_box + 8, my + 175], fill=m_color)
    draw.text((cx_box + 25, my + 20), m_name, fill=WHITE, font=font_item_name)
    draw.rectangle([cx_box + 25, my + 65, cx_box + 125, my + 100], fill='#252B33')
    draw.text((cx_box + 35, my + 70), m_code, fill=m_color, font=font_pill)
    draw.text((cx_box + 25, my + 115), m_desc, fill='#9BA3AB', font=font_desc)
    
    # Meal price
    draw.text((cx_box + panel_w - 220, my + 45), m_price, fill=NEON, font=font_price_big)
    draw.text((cx_box + panel_w - 220, my + 105), "Complete Meal", fill=STEEL, font=font_desc)
    my += 195

# Ultimate VIP Combo Box
draw.rectangle([cx_box, my + 15, cx_box + panel_w - 60, my + 235], fill='#1C2229', outline=GOLD, width=3)
draw.text((cx_box + 30, my + 40), "★ THE ULTIMATE TRUFFLE VIP COMBO ★", fill=GOLD, font=font_sec)
draw.rectangle([cx_box + 620, my + 42, cx_box + 740, my + 80], fill=GOLD)
draw.text((cx_box + 630, my + 48), "SB-VIP-01", fill='#14171A', font=font_pill)
draw.text((cx_box + 30, my + 95), "• Truffle Mushroom Double Smash Burger (150g fresh chilled beef)", fill=WHITE, font=font_desc)
draw.text((cx_box + 30, my + 135), "• Crispy Mac & Cheese Balls (4 pcs) served with Signature Dip", fill=WHITE, font=font_desc)
draw.text((cx_box + 30, my + 175), "• ANY Premium Handcrafted Milkshake of your choice (16oz)", fill=WHITE, font=font_desc)
draw.text((cx_box + panel_w - 220, my + 70), "78 QAR", fill=NEON, font=font_price_big)
draw.text((cx_box + panel_w - 220, my + 135), "VIP Experience", fill=GOLD, font=font_desc)

# ====================================================
# PANEL 3: SIDES & PREMIUM SHAKES
# ====================================================
draw.rectangle([p3_x, panel_top, p3_x + panel_w, panel_bottom], fill=CHARCOAL, outline='#2A313A', width=3)
draw.rectangle([p3_x, panel_top, p3_x + panel_w, panel_top + 10], fill=GOLD)

# Title
draw.rectangle([p3_x + 30, panel_top + 30, p3_x + panel_w - 30, panel_top + 130], fill='#171A1E', outline='#2A313A', width=1)
draw.text((p3_x + 50, panel_top + 45), "SIDES & ", fill=WHITE, font=font_panel_title)
draw.text((p3_x + 290, panel_top + 45), "SHAKES", fill=NEON, font=font_panel_title)
draw.text((p3_x + panel_w - 320, panel_top + 60), "المقبلات والميلك شيك", fill=STEEL, font=font_sec)

# Hero Side: DIRTY LOADED FRIES
sx_box = p3_x + 30
sy_box = panel_top + 155
draw.rectangle([sx_box, sy_box, sx_box + panel_w - 60, sy_box + 260], fill='#1B2026', outline=CYAN, width=2)
draw.rectangle([sx_box, sy_box, sx_box + 10, sy_box + 260], fill=CYAN)
draw.text((sx_box + 30, sy_box + 20), "SMASH BROS DIRTY FRIES", fill=WHITE, font=font_sec)
draw.rectangle([sx_box + 480, sy_box + 25, sx_box + 580, sy_box + 65], fill=CYAN)
draw.text((sx_box + 490, sy_box + 30), "SB-06", fill=WHITE, font=font_pill)
draw.text((sx_box + panel_w - 220, sy_box + 20), "28 QAR", fill=NEON, font=font_price_big)
draw.text((sx_box + 30, sy_box + 85), "Golden crinkle fries smothered in velvety warm cheddar sauce, chopped seared beef,", fill=WHITE, font=font_desc)
draw.text((sx_box + 30, sy_box + 125), "spicy pickled jalapeño rings, crispy fried onion crunch & signature drizzle.", fill=WHITE, font=font_desc)

# Other Sides
sides = [
    ("CRISPY MAC & CHEESE BALLS (4 PCS)", "SB-07", "22 QAR", "Panko cheddar bites + smash dip"),
    ("BATTERED ONION RINGS (8 PCS)", "SB-08", "18 QAR", "Jumbo soda-battered onion rings + smoky dip"),
    ("SEASONED CRINKLE FRIES (180G)", "SB-05", "14 QAR", "Golden ridged crinkle fries with signature house salt")
]

s_y2 = sy_box + 280
for s_name, s_code, s_p, s_d in sides:
    draw.rectangle([sx_box, s_y2, sx_box + panel_w - 60, s_y2 + 110], fill='#16191D', outline='#252B33', width=1)
    draw.text((sx_box + 25, s_y2 + 20), s_name, fill=WHITE, font=font_item_name)
    draw.text((sx_box + 25, s_y2 + 65), f"{s_d} • Code: {s_code}", fill='#9BA3AB', font=font_desc)
    draw.text((sx_box + panel_w - 180, s_y2 + 30), s_p, fill=NEON, font=font_price_big)
    s_y2 += 125

# Shakes Header
draw.rectangle([sx_box, s_y2 + 15, sx_box + panel_w - 60, s_y2 + 90], fill='#171A1E', outline=GOLD, width=1)
draw.text((sx_box + 25, s_y2 + 30), "PREMIUM HANDCRAFTED MILKSHAKES (16oz)", fill=GOLD, font=font_sec)

# 3 Shakes Cards
shakes = [
    ("BANANA BROWNIE BLAST", "SB-11", "26 QAR", "Fresh ripe banana, rich vanilla custard, baked brownie chunks, whipped cream."),
    ("REAL STRAWBERRY SHAKE", "SB-10", "26 QAR", "Whole macerated fresh strawberries, fruit swirl, creamy dairy ice cream."),
    ("CLASSIC CHOCOLATE SHAKE", "SB-09", "24 QAR", "Belgian Dutch dark cocoa, chocolate fudge drizzle, rich whipped top.")
]

sh_y = s_y2 + 105
for sh_n, sh_c, sh_p, sh_d in shakes:
    draw.rectangle([sx_box, sh_y, sx_box + panel_w - 60, sh_y + 135], fill='#16191D', outline='#252B33', width=1)
    draw.rectangle([sx_box, sh_y, sx_box + 8, sh_y + 135], fill=RUST)
    draw.text((sx_box + 25, sh_y + 18), sh_n, fill=WHITE, font=font_item_name)
    draw.text((sx_box + 25, sh_y + 58), f"{sh_d} • Code: {sh_c}", fill='#9BA3AB', font=font_desc)
    draw.text((sx_box + panel_w - 180, sh_y + 35), sh_p, fill=NEON, font=font_price_big)
    sh_y += 150

# Refreshers & Drinks Bar
draw.rectangle([sx_box, sh_y + 10, sx_box + panel_w - 60, sh_y + 110], fill='#1B2026', outline='#2D353F', width=1)
draw.text((sx_box + 25, sh_y + 25), "CITRUS CRAFT LEMONADE: 14 QAR (SB-12)  |  SOFT DRINK CAN (330ml): 6 QAR (SB-13)", fill=WHITE, font=font_desc)
draw.text((sx_box + 25, sh_y + 65), "Coca-Cola | Coke Zero | Sprite | Fanta Orange | Arwa Mineral Water", fill='#9BA3AB', font=font_desc)
draw.text((sx_box + panel_w - 170, sh_y + 35), "ICE COLD", fill=NEON, font=font_sec)

# ----------------------------------------------------
# GLOBAL BOTTOM FOOTER
# ----------------------------------------------------
draw.rectangle([60, H - 75, W - 60, H - 25], fill='#14171A', outline='#2D353F', width=1)
draw.text((90, H - 62), "🚗 CURBSIDE CAR SERVICE AVAILABLE AT QSC GATE 4", fill=WHITE, font=font_footer)
draw.text((W//2 - 380, H - 62), "★ ALL MEALS INCLUDE SEASONED CRINKLE FRIES (180G) + COLD SOFT DRINK CAN (330ML) ★", fill=RUST, font=font_footer)
draw.text((W - 600, H - 62), "ORDER ONLINE ON TALABAT & SNOONU", fill=NEON, font=font_footer)

out_path = r"menue/SmashBros_3Panel_Menu_Board_4K.png"
img.save(out_path, quality=95)
print(f"Master 3-Panel 4K Menu Board rendered successfully: {out_path}")
