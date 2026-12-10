import os
from PIL import Image, ImageDraw, ImageFont

W, H = 2560, 1440
canvas = Image.new('RGB', (W, H), '#131415')
draw = ImageDraw.Draw(canvas)

# Fonts
font_dir = os.path.join(os.environ.get('WINDIR', 'C:\\Windows'), 'Fonts')
font_title = ImageFont.truetype(os.path.join(font_dir, 'impact.ttf'), 42)
font_sub = ImageFont.truetype(os.path.join(font_dir, 'arialbd.ttf'), 20)
font_sec = ImageFont.truetype(os.path.join(font_dir, 'impact.ttf'), 28)
font_body = ImageFont.truetype(os.path.join(font_dir, 'segoeuib.ttf'), 18)
font_small = ImageFont.truetype(os.path.join(font_dir, 'segoeuib.ttf'), 15)
font_tiny = ImageFont.truetype(os.path.join(font_dir, 'segoeuib.ttf'), 13)
font_code = ImageFont.truetype(os.path.join(font_dir, 'calibrib.ttf'), 16)

# Colors
CORTEN = "#A84A28"
CYAN = "#3B6D81"
ELECTRIC = "#16CFF2"
CHARCOAL = "#131415"
DARK_CARD = "#191C20"
INNER_CARD = "#21252B"
BORDER = "#2E353F"
STEEL = "#CBCFCA"
WHITE = "#F6F5F2"
GREEN = "#2ECC71"
GOLD = "#F1C40F"

# Top Navigation Bar & Brand Header
draw.rectangle([0, 0, W, 130], fill='#16181B')
draw.line([0, 130, W, 130], fill=CORTEN, width=4)

# Load Master Assets
if os.path.exists('packaging/SmashBros_Official_Horizontal_Logo_Master.png'):
    h_logo = Image.open('packaging/SmashBros_Official_Horizontal_Logo_Master.png').convert('RGBA')
    hl_w = 480
    hl_h = int(hl_w * (545 / 2400))
    h_resized = h_logo.resize((hl_w, hl_h), Image.Resampling.LANCZOS)
    canvas.paste(h_resized, (50, 18), h_resized)

# Header Text
draw.text((580, 28), "ALL-IN-ONE GABLE COMBO BOX — PACKAGING & DIELINE MASTER SPECIFICATION", fill=STEEL, font=font_title)
draw.text((580, 80), "Integrated Carry Handle • Internal Thermal Barrier • Roof Chimney Vents • 100% Genuine Brand Identity", fill=ELECTRIC, font=font_sub)

# Color Swatches in Header
swatches = [
    ("CORTEN RUST", CORTEN),
    ("SLATE CYAN", CYAN),
    ("ELECTRIC CYAN", ELECTRIC),
    ("RAW STEEL", STEEL),
    ("DEEP CHARCOAL", "#242828")
]
sx = W - 520
for name, color in swatches:
    draw.rectangle([sx, 40, sx+24, 64], fill=color, outline=STEEL, width=1)
    draw.text((sx + 32, 44), name, fill=WHITE, font=font_tiny)
    sx += 102

# -------------------------------------------------------------------------
# COLUMN 1 (LEFT): 3D ASSEMBLED PRODUCT MOCKUP & DESIGN FEATURES (Width: 840)
# -------------------------------------------------------------------------
col1_x = 40
col1_w = 840
draw.rectangle([col1_x, 155, col1_x + col1_w, H - 40], fill=DARK_CARD, outline=BORDER, width=1)
draw.rectangle([col1_x, 155, col1_x + col1_w, 215], fill='#1E2227')
draw.text((col1_x + 25, 170), "1. ASSEMBLED GABLE COMBO BOX (3D VISUALIZATION)", fill=CORTEN, font=font_sec)
draw.text((col1_x + col1_w - 240, 175), "MEMBER PACKAGING SUITE", fill=STEEL, font=font_small)

# Box 3D Visual Rendering Area
box_area = [col1_x + 30, 240, col1_x + col1_w - 30, 820]
draw.rectangle(box_area, fill='#0D0F11', outline=BORDER, width=1)

# Draw Gable Box Perspective Representation
# Main Box Body (Front Face)
bf_x1, bf_y1 = col1_x + 180, 460
bf_x2, bf_y2 = col1_x + 640, 780
draw.rectangle([bf_x1, bf_y1, bf_x2, bf_y2], fill='#181A1D', outline='#2D353F', width=2)

# Gable Angled Roof (Front Pitch)
roof_pts = [
    (bf_x1, bf_y1),
    (bf_x1 + 60, bf_y1 - 100),
    (bf_x2 - 60, bf_y1 - 100),
    (bf_x2, bf_y1)
]
draw.polygon(roof_pts, fill='#8E3B1E', outline='#572210')

# Gable Handle Extension
handle_pts = [
    (bf_x1 + 80, bf_y1 - 100),
    (bf_x1 + 80, bf_y1 - 180),
    (bf_x2 - 80, bf_y1 - 180),
    (bf_x2 - 80, bf_y1 - 100)
]
draw.polygon(handle_pts, fill='#702E17', outline='#421B0D')

# Handle Die-Cut Oval Slot
draw.rounded_rectangle([bf_x1 + 150, bf_y1 - 165, bf_x2 - 150, bf_y1 - 130], radius=15, fill='#0D0F11', outline='#2D353F', width=2)

# Electric Cyan Tamper Ribbon Seal over Handle
draw.rectangle([bf_x1 + 205, bf_y1 - 185, bf_x1 + 255, bf_y1 - 95], fill=ELECTRIC)
draw.text((bf_x1 + 210, bf_y1 - 175), "SEAL", fill='#131415', font=font_tiny)
draw.text((bf_x1 + 212, bf_y1 - 155), "FRESH", fill='#131415', font=font_tiny)

# Paste Official Emblem and Logo onto Box Face
if os.path.exists('packaging/SmashBros_Official_Emblem_Master.png'):
    emblem = Image.open('packaging/SmashBros_Official_Emblem_Master.png').convert('RGBA')
    e_size = 170
    emblem_res = emblem.resize((e_size, e_size), Image.Resampling.LANCZOS)
    canvas.paste(emblem_res, (bf_x1 + 145, bf_y1 + 30), emblem_res)

# Typography on Box Face
if os.path.exists('packaging/SmashBros_Official_Horizontal_Logo_Master.png'):
    h_box = h_logo.resize((360, int(360 * (545 / 2400))), Image.Resampling.LANCZOS)
    canvas.paste(h_box, (bf_x1 + 50, bf_y1 + 220), h_box)

# Roof Steam Vents
for vx in range(bf_x1 + 100, bf_x2 - 100, 45):
    draw.rounded_rectangle([vx, bf_y1 - 70, vx + 28, bf_y1 - 62], radius=4, fill='#131415')

# Rivet graphics along corners
for rx, ry in [(bf_x1 + 15, bf_y1 + 15), (bf_x2 - 15, bf_y1 + 15), (bf_x1 + 15, bf_y2 - 15), (bf_x2 - 15, bf_y2 - 15)]:
    draw.ellipse([rx-5, ry-5, rx+5, ry+5], fill=STEEL, outline='#555')

# Caption Below 3D View
draw.text((col1_x + 50, 845), "DESIGN HIGHLIGHTS:", fill=CORTEN, font=font_body)
features = [
    "• Direct Print Matte Deep Charcoal (#131415) on 350 GSM Virgin Food Kraft Board.",
    "• Roof Pitch in Distressed Corten Rust (#A84A28) with 4 horizontal steam relief chimney slots.",
    "• Central Official Circular SB Logo Mark with Slate Cyan rings & distressed steel typography lockup.",
    "• Integrated Folded Top Handle eliminating separate takeaway paper carrier bags (~QAR 0.85 saving).",
    "• Auto-Lock Crash Bottom: Assembles in 1.2 seconds flat with zero tape required on the line."
]
fy = 880
for feat in features:
    draw.text((col1_x + 50, fy), feat, fill=STEEL, font=font_small)
    fy += 32

# Side Panel Graphics Breakdown
draw.rectangle([col1_x + 30, 1070, col1_x + col1_w - 30, 1370], fill=INNER_CARD, outline=BORDER, width=1)
draw.text((col1_x + 50, 1085), "SIDE PANEL INFOGRAPHICS (PANELS A & B):", fill=ELECTRIC, font=font_body)
draw.text((col1_x + 50, 1120), "LEFT SIDE (Freshness Manifest):", fill=WHITE, font=font_small)
draw.text((col1_x + 50, 1145), "☑ 100% Chilled Fresh Beef (80/20 Chuck/Brisket)  ☑ Lacy Crisp Smashed Edges", fill=STEEL, font=font_tiny)
draw.text((col1_x + 50, 1170), "☑ Butter-Toasted Gourmet Potato Buns           ☑ Golden Crinkle-Cut Crispy Ridged Fries", fill=STEEL, font=font_tiny)

draw.text((col1_x + 50, 1215), "RIGHT SIDE (Location & Social):", fill=WHITE, font=font_small)
draw.text((col1_x + 50, 1240), "• QSC Stadium Gate 4 • Dafna, Doha, Qatar", fill=STEEL, font=font_tiny)
draw.text((col1_x + 50, 1265), "• Re-Order via Talabat & Snoonu | Instagram: @smashbros.qa", fill=STEEL, font=font_tiny)
draw.text((col1_x + 50, 1300), "TAMPER-EVIDENT TOP RIBBON SEAL: Electric Cyan (#16CFF2) 50x20mm security label.", fill=GOLD, font=font_small)


# -------------------------------------------------------------------------
# COLUMN 2 (CENTER): TECHNICAL DIE-CUT FLAT & INTERNAL PARTITIONS (Width: 840)
# -------------------------------------------------------------------------
col2_x = col1_x + col1_w + 25
col2_w = 800
draw.rectangle([col2_x, 155, col2_x + col2_w, H - 40], fill=DARK_CARD, outline=BORDER, width=1)
draw.rectangle([col2_x, 155, col2_x + col2_w, 215], fill='#1E2227')
draw.text((col2_x + 25, 170), "2. DIE-CUT FLAT LAYOUT & INTERNAL ZONES", fill=CORTEN, font=font_sec)
draw.text((col2_x + col2_w - 220, 175), "CAD MANUFACTURING SPEC", fill=STEEL, font=font_small)

# Flat Dieline Diagram Area
dieline_area = [col2_x + 30, 240, col2_x + col2_w - 30, 820]
draw.rectangle(dieline_area, fill='#0D0F11', outline=BORDER, width=1)

# Draw Flat Die-Cut Schematic
dc_cx = col2_x + 400
# Main Panels (Base 220x140, Walls 125, Gable 70)
# Base (Center bottom)
draw.rectangle([dc_cx - 160, 520, dc_cx + 160, 680], fill='#181A1D', outline=CORTEN, width=2)
draw.text((dc_cx - 120, 590), "BASE FOOTPRINT: 220 x 140 mm", fill=WHITE, font=font_small)
draw.text((dc_cx - 100, 620), "(Crash-Lock Auto Bottom)", fill=STEEL, font=font_tiny)

# Front Wall
draw.rectangle([dc_cx - 160, 360, dc_cx + 160, 520], fill='#20242A', outline=STEEL, width=2)
draw.text((dc_cx - 130, 430), "FRONT PANEL: 220 x 125 mm", fill=WHITE, font=font_small)

# Front Gable & Handle
draw.polygon([(dc_cx - 160, 360), (dc_cx - 120, 290), (dc_cx + 120, 290), (dc_cx + 160, 360)], fill='#572210', outline=CORTEN)
draw.rectangle([dc_cx - 100, 260, dc_cx + 100, 290], fill='#3B180B', outline=CORTEN)
draw.rounded_rectangle([dc_cx - 60, 270, dc_cx + 60, 282], radius=4, fill='#0D0F11', outline=BORDER)
draw.text((dc_cx - 70, 320), "GABLE ROOF & HANDLE", fill=WHITE, font=font_tiny)

# Left Side Wall
draw.rectangle([dc_cx - 320, 520, dc_cx - 160, 680], fill='#1C2026', outline=STEEL, width=2)
draw.text((dc_cx - 305, 590), "LEFT WALL", fill=WHITE, font=font_small)
draw.text((dc_cx - 305, 620), "140 x 125 mm", fill=STEEL, font=font_tiny)

# Right Side Wall
draw.rectangle([dc_cx + 160, 520, dc_cx + 320, 680], fill='#1C2026', outline=STEEL, width=2)
draw.text((dc_cx + 175, 590), "RIGHT WALL", fill=WHITE, font=font_small)
draw.text((dc_cx + 175, 620), "140 x 125 mm", fill=STEEL, font=font_tiny)

# Back Wall & Roof
draw.rectangle([dc_cx - 160, 680, dc_cx + 160, 770], fill='#20242A', outline=STEEL, width=2)
draw.text((dc_cx - 130, 715), "BACK PANEL (Mirror of Front)", fill=WHITE, font=font_small)

# Dimension Indicators
draw.text((dc_cx - 350, 500), "← 140 mm →", fill=ELECTRIC, font=font_tiny)
draw.text((dc_cx - 60, 785), "← 220 mm Base Length →", fill=ELECTRIC, font=font_tiny)

# Technical Cutline Explanations
draw.text((col2_x + 50, 845), "ENGINEERING RULES & SOLUTIONS:", fill=CORTEN, font=font_body)

rules = [
    ("RULE 1: THERMAL DIVIDER FLAP (Hot vs. Cold Separation)",
     "Built-in fold-down card flap divides interior into 65% Hot Zone (Burger & Fries) and 35% Cold Zone (Drink Can). Prevents condensation moisture from softening the bun and fries."),
    ("RULE 2: GABLE CHIMNEY STEAM VENTS (Crispness Retention)",
     "4 horizontal slit vents on the gable pitch let hot rising steam escape continuously. Prevents sogginess without exposing food to road dust during motorcycle delivery."),
    ("RULE 3: 350 GSM FOOD-GRADE GREASE BARRIER (Leak Proofing)",
     "Heavy folding box board (FBB) coated with water-based barrier or 12 GSM PE lining. 100% immune to burger juices and fry seasoning oil seepage.")
]
ry = 880
for title, desc in rules:
    draw.text((col2_x + 50, ry), title, fill=ELECTRIC, font=font_small)
    ry += 24
    # Multiline text wrap
    words = desc.split()
    line = ""
    for w in words:
        if len(line + " " + w) < 78:
            line += " " + w
        else:
            draw.text((col2_x + 50, ry), line, fill=STEEL, font=font_tiny)
            ry += 20
            line = w
    if line:
        draw.text((col2_x + 50, ry), line, fill=STEEL, font=font_tiny)
        ry += 30


# -------------------------------------------------------------------------
# COLUMN 3 (RIGHT): FINANCIAL COST COMPARISON & LOCAL SOURCING (Width: 770)
# -------------------------------------------------------------------------
col3_x = col2_x + col2_w + 25
col3_w = W - col3_x - 40
draw.rectangle([col3_x, 155, col3_x + col3_w, H - 40], fill=DARK_CARD, outline=BORDER, width=1)
draw.rectangle([col3_x, 155, col3_x + col3_w, 215], fill='#1E2227')
draw.text((col3_x + 25, 170), "3. FINANCIAL ROI & DOHA SOURCING", fill=CORTEN, font=font_sec)
draw.text((col3_x + col3_w - 200, 175), "COST COMPARISON", fill=GREEN, font=font_small)

# Table Header
ty = 245
draw.rectangle([col3_x + 25, ty, col3_x + col3_w - 25, ty + 38], fill='#252A30')
draw.text((col3_x + 35, ty + 10), "PACKAGING COMPONENT", fill=STEEL, font=font_small)
draw.text((col3_x + 320, ty + 10), "MULTI-PIECE", fill=STEEL, font=font_small)
draw.text((col3_x + 480, ty + 10), "GABLE BOX", fill=ELECTRIC, font=font_small)
draw.text((col3_x + 630, ty + 10), "NET DIFF", fill=GREEN, font=font_small)
ty += 45

cost_data = [
    ("Takeaway Kraft Bag", "QAR 0.85", "QAR 0.00 (Handle)", "-0.85 QAR"),
    ("Clamshell Burger Box", "QAR 0.58", "QAR 0.00 (Direct)", "-0.58 QAR"),
    ("Crinkle Fry Scoop", "QAR 0.22", "QAR 0.12 (Pouch)", "-0.10 QAR"),
    ("Greaseproof Wrap", "QAR 0.16", "QAR 0.16 (Wrap)", " 0.00 QAR"),
    ("Rigid Gable Box Board", "QAR 0.00", "QAR 1.15 (All-in)", "+1.15 QAR"),
    ("Tamper Security Seal", "QAR 0.10", "QAR 0.08 (Handle)", "-0.02 QAR")
]

for item, c_multi, c_gable, c_diff in cost_data:
    draw.rectangle([col3_x + 25, ty, col3_x + col3_w - 25, ty + 34], fill='#181A1D' if (ty % 68 == 0) else '#1C2025')
    draw.text((col3_x + 35, ty + 7), item, fill=WHITE, font=font_small)
    draw.text((col3_x + 335, ty + 7), c_multi, fill='#AAA', font=font_small)
    draw.text((col3_x + 495, ty + 7), c_gable, fill=ELECTRIC, font=font_small)
    draw.text((col3_x + 635, ty + 7), c_diff, fill=GREEN if '-' in c_diff else STEEL, font=font_small)
    ty += 38

# Total Summary Row
draw.rectangle([col3_x + 25, ty + 5, col3_x + col3_w - 25, ty + 55], fill='#2D1B13', outline=CORTEN, width=2)
draw.text((col3_x + 35, ty + 18), "TOTAL PACKAGING / COMBO", fill=WHITE, font=font_body)
draw.text((col3_x + 335, ty + 18), "QAR 1.91", fill='#AAA', font=font_body)
draw.text((col3_x + 495, ty + 18), "QAR 1.51", fill=GOLD, font=font_body)
draw.text((col3_x + 625, ty + 18), "-QAR 0.40 (-21%)", fill=GREEN, font=font_body)

# ROI Calculation Card
draw.rectangle([col3_x + 25, ty + 80, col3_x + col3_w - 25, ty + 240], fill=INNER_CARD, outline=BORDER, width=1)
draw.text((col3_x + 45, ty + 95), "CASH FLOW IMPACT (AT 100 COMBO MEALS / DAY):", fill=GOLD, font=font_body)
draw.text((col3_x + 45, ty + 130), "• Monthly Volume: 3,000 Combo Meals", fill=STEEL, font=font_small)
draw.text((col3_x + 45, ty + 160), "• Monthly Packaging Savings: 3,000 x QAR 0.40 = QAR 1,200 / Month", fill=GREEN, font=font_body)
draw.text((col3_x + 45, ty + 195), "• Annual Packaging Savings: QAR 14,400 / Year Added Directly to Net Profit!", fill=GREEN, font=font_body)

# Doha Sourcing Contacts Card
sy_doha = ty + 265
draw.rectangle([col3_x + 25, sy_doha, col3_x + col3_w - 25, H - 65], fill='#181A1D', outline=BORDER, width=1)
draw.text((col3_x + 45, sy_doha + 20), "LOCAL DOHA SUPPLIERS (READY DIE MOLDS):", fill=CORTEN, font=font_body)

suppliers = [
    ("1. HOTPACK PACKAGING QATAR", "Barwa Commercial Avenue / Industrial Area", "Carries ready 'Gable Boxes with Handle' dies (Sizes M & L). Zero custom tooling fee!"),
    ("2. FALCON PACK QATAR", "Salwa Road, Doha", "High-speed 4-color offset printing on 350 GSM virgin food board."),
    ("3. AL RAYYAN PLASTIC & PAPER", "Street 24, Industrial Area, Doha", "Local custom die-cutting and fast turnarounds.")
]
py = sy_doha + 55
for s_name, s_loc, s_note in suppliers:
    draw.text((col3_x + 45, py), s_name, fill=WHITE, font=font_small)
    draw.text((col3_x + 45, py + 22), s_loc, fill=STEEL, font=font_tiny)
    draw.text((col3_x + 45, py + 42), s_note, fill=ELECTRIC, font=font_tiny)
    py += 75

# Save Output
out_path = 'packaging/SmashBros_Gable_Box_Master_Showcase.png'
canvas.save(out_path, quality=95)
print(f"Master Gable Box Showcase generated successfully: {out_path}")
