import os
from PIL import Image, ImageDraw, ImageFont

W, H = 2560, 1440
canvas = Image.new('RGB', (W, H), '#121417')
draw = ImageDraw.Draw(canvas)

font_dir = os.path.join(os.environ.get('WINDIR', 'C:\\Windows'), 'Fonts')
font_title = ImageFont.truetype(os.path.join(font_dir, 'impact.ttf'), 40)
font_sec = ImageFont.truetype(os.path.join(font_dir, 'impact.ttf'), 26)
font_sub = ImageFont.truetype(os.path.join(font_dir, 'arialbd.ttf'), 19)
font_body = ImageFont.truetype(os.path.join(font_dir, 'segoeuib.ttf'), 17)
font_small = ImageFont.truetype(os.path.join(font_dir, 'segoeuib.ttf'), 15)
font_tiny = ImageFont.truetype(os.path.join(font_dir, 'segoeuib.ttf'), 13)
font_tag = ImageFont.truetype(os.path.join(font_dir, 'impact.ttf'), 16)

# Colors
CORTEN = "#A84A28"
CYAN = "#3B6D81"
ELECTRIC = "#16CFF2"
CHARCOAL = "#121417"
DARK_CARD = "#171A1E"
INNER_CARD = "#1E2228"
BORDER = "#2B323C"
STEEL = "#CBCFCA"
WHITE = "#F6F5F2"
GREEN = "#2ECC71"
GOLD = "#FFAA33"

# Header Banner
draw.rectangle([0, 0, W, 125], fill='#15181C')
draw.line([0, 125, W, 125], fill=CORTEN, width=4)

# Master Horizontal Logo
logo_path = 'packaging/SmashBros_Official_Horizontal_Logo_Master.png'
if os.path.exists(logo_path):
    hl = Image.open(logo_path).convert('RGBA')
    hl_w = 460
    hl_h = int(hl_w * (545 / 2400))
    hl_res = hl.resize((hl_w, hl_h), Image.Resampling.LANCZOS)
    canvas.paste(hl_res, (45, 18), hl_res)

draw.text((540, 24), "ALL-IN-ONE GABLE MEAL BOX — MULTI-ANGLE & COMPARTMENT SYSTEM", fill=STEEL, font=font_title)
draw.text((540, 75), "Built-In Fry Hopper Pocket • Integrated Burger Cradle • Drink Lock • 71% Faster Prep Line Speed", fill=ELECTRIC, font=font_sub)

# Right Badge in Header
draw.rectangle([W - 460, 28, W - 45, 95], fill=INNER_CARD, outline=BORDER, width=1)
draw.text((W - 440, 38), "INNOVATION: ZERO FRY SLEEVE", fill=GOLD, font=font_sec)
draw.text((W - 440, 68), "Direct-Dump Hopper eliminates QAR 0.22 sleeve", fill=STEEL, font=font_tiny)

# =========================================================================
# TOP ROW: TWO VISUAL ANGLES (Width: 1215 each, Height: 610)
# =========================================================================

# --- ANGLE 1 (TOP LEFT): EXTERIOR 3/4 ASSEMBLED HERO VIEW ---
a1_x, a1_y, a1_w, a1_h = 45, 145, 1215, 620
draw.rectangle([a1_x, a1_y, a1_x + a1_w, a1_y + a1_h], fill=DARK_CARD, outline=BORDER, width=1)
draw.rectangle([a1_x, a1_y, a1_x + a1_w, a1_y + 55], fill='#1D2126')
draw.text((a1_x + 25, a1_y + 14), "ANGLE 1: EXTERIOR CLOSED VIEW (INTEGRATED TOP HANDLE & VENTS)", fill=CORTEN, font=font_sec)
draw.rectangle([a1_x + a1_w - 180, a1_y + 14, a1_x + a1_w - 20, a1_y + 42], fill=CORTEN)
draw.text((a1_x + a1_w - 170, a1_y + 18), "EXTERIOR HERO", fill=WHITE, font=font_tag)

# Perspective Box Graphic
box_bg = [a1_x + 25, a1_y + 70, a1_x + a1_w - 25, a1_y + a1_h - 25]
draw.rectangle(box_bg, fill='#0D0F12', outline=BORDER, width=1)

# Assembled Gable Box Perspective
bx1, by1 = a1_x + 280, a1_y + 260
bx2, by2 = a1_x + 780, a1_y + 540
# Box Front
draw.rectangle([bx1, by1, bx2, by2], fill='#171A1D', outline='#2D353F', width=2)
# Gable Roof
draw.polygon([(bx1, by1), (bx1 + 80, by1 - 95), (bx2 - 80, by1 - 95), (bx2, by1)], fill='#8E3B1E', outline='#572210')
# Handle
draw.polygon([(bx1 + 110, by1 - 95), (bx1 + 110, by1 - 165), (bx2 - 110, by1 - 165), (bx2 - 110, by1 - 95)], fill='#702E17', outline='#421B0D')
draw.rounded_rectangle([bx1 + 180, by1 - 150, bx2 - 180, by1 - 120], radius=15, fill='#0D0F12', outline='#2D353F', width=2)
# Electric Cyan Seal
draw.rectangle([bx1 + 225, by1 - 170, bx1 + 275, by1 - 90], fill=ELECTRIC)
draw.text((bx1 + 230, by1 - 160), "SEALED", fill='#121417', font=font_tiny)
draw.text((bx1 + 232, by1 - 140), "FRESH", fill='#121417', font=font_tiny)

# Master Emblem on Box
emblem_path = 'packaging/SmashBros_Official_Emblem_Master.png'
if os.path.exists(emblem_path):
    emblem = Image.open(emblem_path).convert('RGBA')
    em_res = emblem.resize((150, 150), Image.Resampling.LANCZOS)
    canvas.paste(em_res, (bx1 + 175, by1 + 25), em_res)

# Typography on Box Face
if os.path.exists(logo_path):
    h_box = hl.resize((380, int(380 * (545 / 2400))), Image.Resampling.LANCZOS)
    canvas.paste(h_box, (bx1 + 60, by1 + 195), h_box)

# Steam chimney vents along roof
for vx in range(bx1 + 110, bx2 - 110, 50):
    draw.rounded_rectangle([vx, by1 - 65, vx + 30, by1 - 57], radius=4, fill='#0D0F12')

# Annotations Left Side
draw.rectangle([a1_x + 45, a1_y + 110, a1_x + 250, a1_y + 230], fill=INNER_CARD, outline=BORDER)
draw.text((a1_x + 60, a1_y + 125), "BUILT-IN HANDLE", fill=GOLD, font=font_sub)
draw.text((a1_x + 60, a1_y + 155), "• Replaces paper bag", fill=WHITE, font=font_tiny)
draw.text((a1_x + 60, a1_y + 180), "• Saves QAR 0.85/meal", fill=GREEN, font=font_tiny)
draw.text((a1_x + 60, a1_y + 205), "• Reinforced 350 GSM", fill=STEEL, font=font_tiny)

# Annotations Right Side
draw.rectangle([a1_x + a1_w - 270, a1_y + 110, a1_x + a1_w - 45, a1_y + 230], fill=INNER_CARD, outline=BORDER)
draw.text((a1_x + a1_w - 255, a1_y + 125), "CHIMNEY ROOF VENTS", fill=ELECTRIC, font=font_sub)
draw.text((a1_x + a1_w - 255, a1_y + 155), "• 4 Horizontal slits", fill=WHITE, font=font_tiny)
draw.text((a1_x + a1_w - 255, a1_y + 180), "• Lets steam escape up", fill=STEEL, font=font_tiny)
draw.text((a1_x + a1_w - 255, a1_y + 205), "• Bun stays crispy", fill=GOLD, font=font_tiny)


# --- ANGLE 2 (TOP RIGHT): OPEN CUTAWAY INTERIOR COMPARTMENTS ---
a2_x, a2_y, a2_w, a2_h = a1_x + a1_w + 40, 145, 1215, 620
draw.rectangle([a2_x, a2_y, a2_x + a2_w, a2_y + a2_h], fill=DARK_CARD, outline=BORDER, width=1)
draw.rectangle([a2_x, a2_y, a2_x + a2_w, a2_y + 55], fill='#1D2126')
draw.text((a2_x + 25, a2_y + 14), "ANGLE 2: INTERIOR CUTAWAY (BUILT-IN MULTI-COMPARTMENTS)", fill=ELECTRIC, font=font_sec)
draw.rectangle([a2_x + a2_w - 220, a2_y + 14, a2_x + a2_w - 20, a2_y + 42], fill=ELECTRIC)
draw.text((a2_x + a2_w - 210, a2_y + 18), "INTERNAL COMPARTMENTS", fill='#121417', font=font_tag)

# Interior Visual Graphic Area
cut_bg = [a2_x + 25, a2_y + 70, a2_x + a2_w - 25, a2_y + a2_h - 25]
draw.rectangle(cut_bg, fill='#0D0F12', outline=BORDER, width=1)

# Diagram of Box Viewed from Above/High-Angle (3 Compartments)
# Outer box boundary
ob_x1, ob_y1 = a2_x + 100, a2_y + 120
ob_x2, ob_y2 = a2_x + a2_w - 100, a2_y + 520
draw.rectangle([ob_x1, ob_y1, ob_x2, ob_y2], fill='#171A1E', outline=CORTEN, width=3)
draw.text((ob_x1 + 20, ob_y1 + 15), "BOX FOOTPRINT: 240mm (W) x 160mm (D) x 135mm (H)", fill=STEEL, font=font_tiny)

# Compartment 1: BURGER CRADLE (Left 45% = ~450px)
c1_x1, c1_y1 = ob_x1 + 25, ob_y1 + 45
c1_x2, c1_y2 = ob_x1 + 460, ob_y2 - 25
draw.rectangle([c1_x1, c1_y1, c1_x2, c1_y2], fill='#20252D', outline=BORDER, width=2)
# Greaseproof wrap lining inside
draw.rectangle([c1_x1 + 10, c1_y1 + 10, c1_x2 - 10, c1_y2 - 10], fill='#F6F5F2')
draw.text((c1_x1 + 25, c1_y1 + 25), "COMPARTMENT 1: BURGER CRADLE", fill='#121417', font=font_sub)
draw.text((c1_x1 + 25, c1_y1 + 55), "Size: 130 x 130 mm (45% Volume)", fill='#555', font=font_tiny)
# Burger representation
draw.ellipse([c1_x1 + 75, c1_y1 + 90, c1_x2 - 75, c1_y2 - 40], fill='#C68239', outline='#8D5114', width=3)
draw.rectangle([c1_x1 + 95, c1_y1 + 160, c1_x2 - 95, c1_y1 + 210], fill='#4A2511')
draw.polygon([(c1_x1 + 120, c1_y1 + 175), (c1_x1 + 150, c1_y1 + 230), (c1_x1 + 180, c1_y1 + 175)], fill='#F1C40F')
draw.text((c1_x1 + 80, c1_y2 - 75), "Wrapped Double Smash Burger", fill=WHITE, font=font_small)

# Compartment 2: BUILT-IN FRY HOPPER (Center 28% = ~280px)
c2_x1, c2_y1 = c1_x2 + 25, ob_y1 + 45
c2_x2, c2_y2 = c1_x2 + 285, ob_y2 - 25
draw.rectangle([c2_x1, c2_y1, c2_x2, c2_y2], fill='#232A33', outline=GOLD, width=3)
draw.text((c2_x1 + 15, c2_y1 + 20), "COMPARTMENT 2:", fill=GOLD, font=font_sub)
draw.text((c2_x1 + 15, c2_y1 + 48), "BUILT-IN FRY WELL", fill=WHITE, font=font_sub)
draw.text((c2_x1 + 15, c2_y1 + 75), "NO SLEEVE NEEDED", fill=GREEN, font=font_tag)

# Golden crinkle fries graphic inside pocket
for fry_i in range(14):
    fx = c2_x1 + 30 + (fry_i % 4) * 50
    fy = c2_y1 + 110 + (fry_i // 4) * 55
    draw.rounded_rectangle([fx, fy, fx + 36, fy + 70], radius=6, fill='#F4C430', outline='#B8860B', width=2)
    # Crinkle lines
    for line_y in range(fy + 10, fy + 65, 12):
        draw.line([fx + 4, line_y, fx + 32, line_y], fill='#D49B10', width=2)
draw.text((c2_x1 + 15, c2_y2 - 40), "180g Direct-Dumped Fries", fill=GOLD, font=font_tiny)

# Compartment 3: BEVERAGE & SAUCE LOCK (Right 27% = ~250px)
c3_x1, c3_y1 = c2_x2 + 25, ob_y1 + 45
c3_x2, c3_y2 = ob_x2 - 25, ob_y2 - 25
draw.rectangle([c3_x1, c3_y1, c3_x2, c3_y2], fill='#1F252E', outline=CYAN, width=2)
draw.text((c3_x1 + 15, c3_y1 + 20), "COMPARTMENT 3:", fill=CYAN, font=font_sub)
draw.text((c3_x1 + 15, c3_y1 + 48), "DRINK & DIP LOCK", fill=WHITE, font=font_sub)

# Soda Can Die-Cut Circular Collar
can_cx, can_cy, can_r = c3_x1 + 105, c3_y1 + 140, 55
draw.ellipse([can_cx - can_r, can_cy - can_r, can_cx + can_r, can_cy + can_r], fill='#0D0F12', outline=ELECTRIC, width=3)
draw.text((can_cx - 42, can_cy - 10), "330ml CAN", fill=WHITE, font=font_small)
draw.text((can_cx - 48, can_cy + 12), "(Locked Upright)", fill=STEEL, font=font_tiny)

# 2oz Dipping Sauce Slot Below
sauce_cx, sauce_cy, sauce_r = c3_x1 + 105, c3_y1 + 260, 42
draw.ellipse([sauce_cx - sauce_r, sauce_cy - sauce_r, sauce_cx + sauce_r, sauce_cy + sauce_r], fill='#A84A28', outline=STEEL, width=2)
draw.text((sauce_cx - 28, sauce_cy - 8), "SB DIP", fill=WHITE, font=font_tag)
draw.text((sauce_cx - 32, sauce_cy + 10), "2oz Portion", fill='#F6F5F2', font=font_tiny)


# =========================================================================
# BOTTOM ROW: ASSEMBLY TIME STUDY & FINANCIAL ROI
# =========================================================================

# --- BOTTOM LEFT: LINE ASSEMBLY SPEED & TIME STUDY (Width: 1215) ---
b1_x, b1_y, b1_w, b1_h = 45, 790, 1215, 605
draw.rectangle([b1_x, b1_y, b1_x + b1_w, b1_y + b1_h], fill=DARK_CARD, outline=BORDER, width=1)
draw.rectangle([b1_x, b1_y, b1_x + b1_w, b1_y + 55], fill='#1D2126')
draw.text((b1_x + 25, b1_y + 14), "3. PREP LINE ASSEMBLY SPEED (TIME-MOTION STUDY COMPARISON)", fill=CORTEN, font=font_sec)
draw.rectangle([b1_x + b1_w - 220, b1_y + 14, b1_x + b1_w - 20, b1_y + 42], fill=GREEN)
draw.text((b1_x + b1_w - 210, b1_y + 18), "71% FASTER PACKING", fill='#121417', font=font_tag)

# Assembly Steps Comparison Table
table_y = b1_y + 75
draw.rectangle([b1_x + 25, table_y, b1_x + b1_w - 25, table_y + 40], fill='#222730')
draw.text((b1_x + 40, table_y + 10), "PREP LINE OPERATION", fill=STEEL, font=font_sub)
draw.text((b1_x + 520, table_y + 10), "OLD MULTI-PIECE (BAG + SLEEVE)", fill='#AAA', font=font_sub)
draw.text((b1_x + 880, table_y + 10), "NEW COMPARTMENT BOX", fill=GREEN, font=font_sub)
table_y += 45

steps = [
    ("1. Packaging Setup", "Open paper bag, open clamshell box (8.0s)", "Pop open box (auto-erects all pockets) (1.2s)", "6.8s saved"),
    ("2. Fry Packing", "Hold scoop, fill paper sleeve, fold (7.5s)", "Dump fries straight into built-in well (2.5s)", "5.0s saved"),
    ("3. Burger Placement", "Put wrapped burger inside clamshell, latch (5.0s)", "Drop wrapped burger in cradle (1.5s)", "3.5s saved"),
    ("4. Drink & Dip Packing", "Set drink in bag, wedge dip, napkins (7.5s)", "Drop can into collar + dip into slot (2.0s)", "5.5s saved"),
    ("5. Final Bag Closure", "Fold bag top twice, staple or sticker (7.0s)", "Click gable top handle + tamper tape (3.0s)", "4.0s saved"),
]

for op, old_t, new_t, saved in steps:
    draw.rectangle([b1_x + 25, table_y, b1_x + b1_w - 25, table_y + 45], fill='#171A1E' if (table_y % 90 == 0) else '#1B1F25')
    draw.text((b1_x + 40, table_y + 12), op, fill=WHITE, font=font_small)
    draw.text((b1_x + 520, table_y + 12), old_t, fill='#999', font=font_small)
    draw.text((b1_x + 880, table_y + 12), new_t, fill=ELECTRIC, font=font_small)
    table_y += 48

# Summary Total Row
draw.rectangle([b1_x + 25, table_y + 5, b1_x + b1_w - 25, table_y + 60], fill='#2D1B13', outline=CORTEN, width=2)
draw.text((b1_x + 40, table_y + 18), "TOTAL PACK & EXPEDITE TIME:", fill=WHITE, font=font_sec)
draw.text((b1_x + 520, table_y + 18), "35.0 SECONDS / ORDER", fill='#E74C3C', font=font_sec)
draw.text((b1_x + 880, table_y + 18), "10.2 SECONDS (3.4x Faster!)", fill=GREEN, font=font_sec)

# Operational Impact Card
draw.rectangle([b1_x + 25, table_y + 80, b1_x + b1_w - 25, b1_y + b1_h - 25], fill=INNER_CARD, outline=BORDER)
draw.text((b1_x + 45, table_y + 95), "STADIUM RUSH IMPACT (QSC GATE 4 DURING MATCH DAYS):", fill=GOLD, font=font_sub)
draw.text((b1_x + 45, table_y + 125), "• Peak Throughput: In a 60-minute rush, 1 packing station can dispatch 350+ meals vs only 102 meals previously.", fill=WHITE, font=font_tiny)
draw.text((b1_x + 45, table_y + 150), "• Eliminates Line Bottlenecks: Cooks spend 0 seconds searching for fry sleeves, paper bags, or drink carriers.", fill=STEEL, font=font_tiny)
draw.text((b1_x + 45, table_y + 175), "• Zero Spill Guarantee: Drink can is mechanically locked upright; delivery couriers cannot crush or spill it.", fill=ELECTRIC, font=font_tiny)


# --- BOTTOM RIGHT: FINANCIAL BREAKDOWN & DIE-CUT SOURCING (Width: 1215) ---
b2_x, b2_y, b2_w, b2_h = a2_x, 790, 1215, 605
draw.rectangle([b2_x, b2_y, b2_x + b2_w, b2_y + b2_h], fill=DARK_CARD, outline=BORDER, width=1)
draw.rectangle([b2_x, b2_y, b2_x + b2_w, b2_y + 55], fill='#1D2126')
draw.text((b2_x + 25, b2_y + 14), "4. PACKAGING COST SAVINGS & DOHA MANUFACTURING", fill=GOLD, font=font_sec)
draw.rectangle([b2_x + b2_w - 220, b2_y + 14, b2_x + b2_w - 20, b2_y + 42], fill=GOLD)
draw.text((b2_x + b2_w - 210, b2_y + 18), "SAVES QAR 0.56 / COMBO", fill='#121417', font=font_tag)

# Cost Table
ct_y = b2_y + 75
draw.rectangle([b2_x + 25, ct_y, b2_x + b2_w - 25, ct_y + 40], fill='#222730')
draw.text((b2_x + 40, ct_y + 10), "ITEM", fill=STEEL, font=font_sub)
draw.text((b2_x + 380, ct_y + 10), "STANDARD MULTI-PIECE", fill='#AAA', font=font_sub)
draw.text((b2_x + 690, ct_y + 10), "BUILT-IN COMPARTMENT BOX", fill=ELECTRIC, font=font_sub)
draw.text((b2_x + 1020, ct_y + 10), "SAVINGS", fill=GREEN, font=font_sub)
ct_y += 45

costs = [
    ("Takeaway Kraft Bag", "QAR 0.85", "QAR 0.00 (Built-in Handle)", "-QAR 0.85"),
    ("Clamshell Burger Box", "QAR 0.58", "QAR 0.00 (Direct in Cradle)", "-QAR 0.58"),
    ("Crinkle Fry Scoop / Sleeve", "QAR 0.22", "QAR 0.00 (Built-in Well!)", "-QAR 0.22"),
    ("Greaseproof Wrap Paper", "QAR 0.16", "QAR 0.16 (Wrap Paper)", "QAR 0.00"),
    ("Single-Piece 350 GSM Box Board", "QAR 0.00", "QAR 1.12 (Box + auto-pockets)", "+QAR 1.12"),
    ("Electric Cyan Tamper Ribbon Seal", "QAR 0.10", "QAR 0.07 (Top Slit Seal)", "-QAR 0.03")
]

for c_item, c_old, c_new, c_sav in costs:
    draw.rectangle([b2_x + 25, ct_y, b2_x + b2_w - 25, ct_y + 36], fill='#171A1E' if (ct_y % 72 == 0) else '#1B1F25')
    draw.text((b2_x + 40, ct_y + 8), c_item, fill=WHITE, font=font_small)
    draw.text((b2_x + 390, ct_y + 8), c_old, fill='#999', font=font_small)
    draw.text((b2_x + 700, ct_y + 8), c_new, fill=ELECTRIC, font=font_small)
    draw.text((b2_x + 1030, ct_y + 8), c_sav, fill=GREEN if '-' in c_sav else STEEL, font=font_small)
    ct_y += 40

# Total Cost Row
draw.rectangle([b2_x + 25, ct_y + 5, b2_x + b2_w - 25, ct_y + 55], fill='#1E2E1E', outline=GREEN, width=2)
draw.text((b2_x + 40, ct_y + 18), "TOTAL PACKAGING PER COMBO:", fill=WHITE, font=font_sec)
draw.text((b2_x + 390, ct_y + 18), "QAR 1.91", fill='#E74C3C', font=font_sec)
draw.text((b2_x + 700, ct_y + 18), "QAR 1.35", fill=GOLD, font=font_sec)
draw.text((b2_x + 990, ct_y + 18), "-QAR 0.56 (-29%)", fill=GREEN, font=font_sec)

# Cash Flow Profit Box
draw.rectangle([b2_x + 25, ct_y + 75, b2_x + b2_w - 25, b2_y + b2_h - 25], fill=INNER_CARD, outline=BORDER)
draw.text((b2_x + 45, ct_y + 90), "ANNUAL CASH SAVINGS (QSC STADIUM 100 MEALS / DAY):", fill=GREEN, font=font_sub)
draw.text((b2_x + 45, ct_y + 120), "• Monthly Volume: 3,000 Combo Meals x QAR 0.56 Savings = QAR 1,680 / Month", fill=WHITE, font=font_small)
draw.text((b2_x + 45, ct_y + 150), "• Annual Volume: 36,000 Combo Meals = QAR 20,160 / Year Pure Profit Addition!", fill=GOLD, font=font_body)
draw.text((b2_x + 45, ct_y + 180), "• Doha Die Molds: Hotpack & Falcon Pack can produce crash-lock auto-erecting boxes with standard tooling.", fill=STEEL, font=font_tiny)

out_file = 'packaging/SmashBros_MultiAngle_Packaging_Showcase.png'
canvas.save(out_file, quality=95)
print(f"Master Multi-Angle Showcase generated successfully: {out_file}")
