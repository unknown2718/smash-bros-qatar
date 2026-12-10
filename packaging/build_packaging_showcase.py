import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 2560, 1440
# Dark Charcoal chalkboard / steel slate background
canvas = Image.new('RGB', (W, H), color='#131415')
draw = ImageDraw.Draw(canvas)

# Subtle industrial corrugated lines
for x in range(0, W, 20):
    draw.rectangle([x, 0, x+2, H], fill='#17191C')

# Outer border
draw.rectangle([20, 20, W-20, H-20], outline='#252A30', width=4)
draw.rectangle([26, 26, W-26, H-26], outline='#A84A28', width=2)

def get_font(size, bold=True):
    for fn in ["C:\\Windows\\Fonts\\impact.ttf", "C:\\Windows\\Fonts\\arialbd.ttf", "C:\\Windows\\Fonts\\segoeuib.ttf"]:
        if os.path.exists(fn):
            try:
                return ImageFont.truetype(fn, size)
            except Exception:
                pass
    return ImageFont.load_default()

font_header = get_font(56, bold=True)
font_sub = get_font(26, bold=True)
font_body = get_font(20, bold=False)
font_tiny = get_font(15, bold=True)
font_label = get_font(18, bold=True)

# Master Brand Colors
RUST = "#A84A28"       # Corten Rust
CYAN = "#3B6D81"       # Slate Cyan
NEON = "#16CFF2"       # Electric Neon Accent
CHARCOAL = "#131415"   # Deep Charcoal
STEEL = "#CBCFCA"      # Raw Steel
WHITE = "#F6F5F2"      # Crisp White

# 1. TOP HEADER BANNER
draw.rectangle([40, 35, W-40, 125], fill='#181A1D', outline='#2D353F', width=2)
draw.text((65, 50), "SMASH BROS RESTAURANT", fill=WHITE, font=font_header)
draw.text((820, 68), "BRAND IDENTITY & MASTER PACKAGING GUIDELINES", fill=RUST, font=font_sub)
draw.text((W-480, 70), "QSC GATE 4 • DAFNA, DOHA", fill=NEON, font=font_sub)

# Load Master Assets
emblem_orig = Image.open('packaging/SmashBros_Official_Emblem_Master.png').convert('RGBA')
h_logo = Image.open('packaging/SmashBros_Official_Horizontal_Logo_Master.png').convert('RGBA')
wrap = Image.open('packaging/SmashBros_Greaseproof_Wrap_Pattern_HighRes.png').convert('RGB')

# ----------------------------------------------------
# LEFT SECTION: THE OFFICIAL LOGO MARK & ASSETS
# ----------------------------------------------------
col1_w = 760
draw.rectangle([40, 145, col1_w, H-45], fill='#181A1D', outline='#2D353F', width=1)
draw.text((65, 165), "OFFICIAL CIRCULAR SB LOGO MARK (MASTER CAD/3D)", fill=RUST, font=font_sub)
draw.text((65, 202), "Concentric Slate Cyan neon rings • Bolted industrial outer collar • Monogram SB", fill=STEEL, font=font_tiny)

# Large Center Emblem
emblem_size = 460
emblem_resized = emblem_orig.resize((emblem_size, emblem_size), Image.Resampling.LANCZOS)
canvas.paste(emblem_resized, (150, 240), emblem_resized)

# Below: Horizontal Distressed Steel Logo
draw.line([60, 730, col1_w-20, 730], fill='#2D353F', width=2)
draw.text((65, 750), "OFFICIAL HORIZONTAL LOGO WITH ARABIC TYPOGRAPHY", fill=RUST, font=font_sub)
draw.text((65, 785), "Distressed raw steel patina • مطعم سماش بروز • Smash Burgers - Fries - Shakes", fill=STEEL, font=font_tiny)

hl_w = 660
hl_h = int(hl_w * (545 / 2400))
hl_resized = h_logo.resize((hl_w, hl_h), Image.Resampling.LANCZOS)
canvas.paste(hl_resized, (50, 825), hl_resized)

# Technical Cutline Reference
draw.rectangle([65, 1020, col1_w-25, H-65], fill='#131415', outline='#2D353F', width=1)
draw.text((85, 1040), "VECTOR & ASSET PROVENANCE:", fill=NEON, font=font_label)
draw.text((85, 1075), "• 3D Emblem Master: Logo/Untitled-2 (1).png (2000 x 1999 RGBA)", fill=WHITE, font=font_tiny)
draw.text((85, 1105), "• Storefront Fascia: Logo/Vector/SmashBros_Storefront_Print_4400x1000mm.pdf", fill=WHITE, font=font_tiny)
draw.text((85, 1135), "• CAD CNC Cutlines: Logo/Vector/SmashBros_Medallion_CAD_Cutlines.dxf", fill=WHITE, font=font_tiny)
draw.text((85, 1165), "• Raised Acrylic Sign: Logo/Vector/SmashBros_Storefront_Raised_Acrylic_Cutlines.svg", fill=WHITE, font=font_tiny)
draw.text((85, 1200), "100% Genuine brand asset with zero AI generation distortion.", fill=RUST, font=font_label)

# ----------------------------------------------------
# CENTER SECTION: COLOR PALETTE & MATERIALITY
# ----------------------------------------------------
col2_x = col1_w + 20
col2_w = 460
draw.rectangle([col2_x, 145, col2_x + col2_w, H-45], fill='#181A1D', outline='#2D353F', width=1)
draw.text((col2_x + 25, 165), "THE BRAND PALETTE", fill=RUST, font=font_sub)
draw.text((col2_x + 25, 202), "5 Core Colors & Physical Materiality", fill=STEEL, font=font_tiny)

swatches = [
    ("CORTEN RUST", "#A84A28", "Riveted steel corner plates, wrap accents, badges"),
    ("SLATE CYAN", "#3B6D81", "Circular SB neon rings, drink bands, alternating stamps"),
    ("DEEP CHARCOAL", "#131415", "Matte boxes, dark corrugated siding, bag print"),
    ("RAW STEEL", "#CBCFCA", "Metallic lettering, rivets, medallions, hardware"),
    ("CRISP WHITE", "#F6F5F2", "Bleached greaseproof wrap, cup rim, contrast text")
]

sy = 240
for name, hex_code, desc in swatches:
    # Swatch rectangle
    draw.rectangle([col2_x + 25, sy, col2_x + 95, sy + 65], fill=hex_code, outline=STEEL, width=2)
    # Text
    draw.text((col2_x + 115, sy + 5), name, fill=WHITE, font=font_label)
    draw.text((col2_x + 115, sy + 32), hex_code, fill=NEON if hex_code == CYAN else RUST, font=font_tiny)
    draw.text((col2_x + 25, sy + 75), desc, fill='#98A0A6', font=font_tiny)
    sy += 120

draw.rectangle([col2_x + 25, sy+30, col2_x + col2_w - 25, H-65], fill='#131415', outline=RUST, width=1)
draw.text((col2_x + 40, sy + 50), "OFFICIAL MATERIALS:", fill=RUST, font=font_label)
draw.text((col2_x + 40, sy + 85), "• Anthracite Shinko (Corrugated Metal)", fill=WHITE, font=font_tiny)
draw.text((col2_x + 40, sy + 115), "• Rusted Mild Steel Plates & Rivets", fill=WHITE, font=font_tiny)
draw.text((col2_x + 40, sy + 145), "• Ribbed Natural Brown Kraft Paper", fill=WHITE, font=font_tiny)
draw.text((col2_x + 40, sy + 175), "• Certified 38 GSM Food Greaseproof", fill=WHITE, font=font_tiny)

# ----------------------------------------------------
# RIGHT SECTION: THE 5 PACKAGING ELEMENTS
# ----------------------------------------------------
col3_x = col2_x + col2_w + 20
col3_w = W - col3_x - 40
draw.rectangle([col3_x, 145, W-40, H-45], fill='#181A1D', outline='#2D353F', width=1)
draw.text((col3_x + 25, 165), "PACKAGING SUITE — MASTER MOCKUPS (WITH AUTHENTIC EMBLEM)", fill=RUST, font=font_sub)
draw.text((col3_x + 25, 202), "Crafted directly from the vector CAD cutlines & high-resolution master emblem", fill=STEEL, font=font_tiny)

# Grid layout for the packaging items
# ITEM 1: NATURAL KRAFT BAG (Top Left)
bag_x = col3_x + 30
bag_y = 240
draw.rectangle([bag_x, bag_y, bag_x + 360, bag_y + 450], fill='#C69E70', outline='#8C683E', width=3)
# Ribbed kraft lines
for ky in range(bag_y, bag_y + 450, 10):
    draw.line([bag_x, ky, bag_x + 360, ky], fill='#BE9566', width=1)
# Handle
draw.rectangle([bag_x + 120, bag_y - 45, bag_x + 240, bag_y], outline='#7A572F', width=10)
# Bag Print with Master Emblem & Horizontal Logo
draw.text((bag_x + 20, bag_y + 20), "1. KRAFT CARRIER BAG", fill='#131415', font=font_tiny)
bag_emblem = emblem_orig.resize((150, 150), Image.Resampling.LANCZOS)
canvas.paste(bag_emblem, (bag_x + 105, bag_y + 70), bag_emblem)
bag_hl = h_logo.resize((300, int(300 * (545/2400))), Image.Resampling.LANCZOS)
canvas.paste(bag_hl, (bag_x + 30, bag_y + 245), bag_hl)
draw.text((bag_x + 30, bag_y + 350), "SMASH BURGERS • FRIES • SHAKES", fill='#131415', font=font_tiny)
draw.text((bag_x + 70, bag_y + 390), "130 GSM Ribbed Kraft • QAR 0.85", fill='#5C3F1E', font=font_tiny)

# ITEM 2: CHARCOAL & CORTEN BURGER CLAMSHELL BOX (Top Right)
box_x = bag_x + 400
box_y = 240
draw.rectangle([box_x, box_y, box_x + 420, box_y + 450], fill='#151719', outline='#2D353F', width=2)
# Corten Rust Frame around lid
draw.rectangle([box_x + 30, box_y + 40, box_x + 390, box_y + 410], outline=RUST, width=12)
# 8 Rivets on the Corten Frame
for rx, ry in [
    (box_x + 36, box_y + 46), (box_x + 210, box_y + 46), (box_x + 384, box_y + 46),
    (box_x + 36, box_y + 404), (box_x + 210, box_y + 404), (box_x + 384, box_y + 404),
    (box_x + 36, box_y + 225), (box_x + 384, box_y + 225)
]:
    draw.ellipse([rx-8, ry-8, rx+8, ry+8], fill=STEEL, outline=CHARCOAL, width=2)
# Authentic Master Emblem in Center of Lid!
box_emblem = emblem_orig.resize((210, 210), Image.Resampling.LANCZOS)
canvas.paste(box_emblem, (box_x + 105, box_y + 120), box_emblem)
draw.text((box_x + 40, box_y + 15), "2. CORTEN & CHARCOAL CLAMSHELL BOX", fill=RUST, font=font_tiny)
draw.text((box_x + 95, box_y + 355), "SMASH BROS RESTAURANT", fill=WHITE, font=font_label)
draw.text((box_x + 75, box_y + 425), "320 GSM Rigid Board • 4 Steam Vents • QAR 0.58", fill=STEEL, font=font_tiny)

# ITEM 3: GREASEPROOF WRAP PAPER SAMPLE (Bottom Left)
wrap_x = col3_x + 30
wrap_y = 730
draw.text((wrap_x, wrap_y - 25), "3. GREASEPROOF WRAP PAPER (AUTHENTIC ALTERNATING EMBLEMS)", fill=RUST, font=font_tiny)
wrap_sample = wrap.crop((600, 600, 1800, 1800)).resize((360, 280), Image.Resampling.LANCZOS)
canvas.paste(wrap_sample, (wrap_x, wrap_y))
draw.rectangle([wrap_x, wrap_y, wrap_x + 360, wrap_y + 280], outline=STEEL, width=2)
draw.text((wrap_x + 10, wrap_y + 295), "38 GSM Crisp White • Corten Rust + Slate Cyan Emblems • QAR 0.16", fill=STEEL, font=font_tiny)

# ITEM 4 & 5: BEVERAGE CUP & FRY SCOOP (Bottom Right)
cs_x = wrap_x + 400
cs_y = 730
draw.text((cs_x, cs_y - 25), "4 & 5. DRINK CUP, NATURAL KRAFT SCOOP & SAUCE LIDS", fill=RUST, font=font_tiny)
draw.rectangle([cs_x, cs_y, cs_x + 420, cs_y + 280], fill='#151719', outline='#2D353F', width=2)

# Cup Graphic
cup_x = cs_x + 30
cup_y = cs_y + 30
draw.rectangle([cup_x, cup_y + 20, cup_x + 110, cup_y + 200], fill='#131415', outline='#2D353F', width=2)
draw.rectangle([cup_x, cup_y + 15, cup_x + 110, cup_y + 25], fill=WHITE) # White Rim
draw.rectangle([cup_x - 5, cup_y, cup_x + 115, cup_y + 15], fill='#252A30', outline=CHARCOAL, width=2) # Lid
cup_emblem = emblem_orig.resize((75, 75), Image.Resampling.LANCZOS)
canvas.paste(cup_emblem, (cup_x + 18, cup_y + 70), cup_emblem)
draw.text((cup_x + 5, cup_y + 215), "16oz Drink Cup", fill=WHITE, font=font_tiny)

# Scoop Graphic
scoop_x = cs_x + 165
scoop_y = cs_y + 50
draw.rectangle([scoop_x, scoop_y + 40, scoop_x + 100, scoop_y + 170], fill='#C69E70', outline='#8C683E', width=2)
scoop_emblem = emblem_orig.resize((55, 55), Image.Resampling.LANCZOS)
canvas.paste(scoop_emblem, (scoop_x + 22, scoop_y + 80), scoop_emblem)
draw.text((scoop_x + 5, cs_y + 215), "Kraft Fry Scoop", fill=WHITE, font=font_tiny)

# Sauce Lids
lid_x = cs_x + 295
lid_y = cs_y + 40
# Corten Rust lid
arr = np.array(emblem_orig, dtype=np.float32)
r, g, b, a = arr[:,:,0], arr[:,:,1], arr[:,:,2], arr[:,:,3]
gray = 0.299*r + 0.587*g + 0.114*b
rust_emblem = Image.fromarray(np.stack([np.clip(gray*(168/180),0,255), np.clip(gray*(74/180),0,255), np.clip(gray*(40/180),0,255), a], axis=-1).astype(np.uint8), 'RGBA')
rust_lid = rust_emblem.resize((50, 50), Image.Resampling.LANCZOS)
cyan_lid = emblem_orig.resize((50, 50), Image.Resampling.LANCZOS)
canvas.paste(rust_lid, (lid_x, lid_y + 10), rust_lid)
canvas.paste(cyan_lid, (lid_x + 60, lid_y + 10), cyan_lid)
canvas.paste(cyan_lid, (lid_x + 30, lid_y + 75), cyan_lid)
draw.text((lid_x - 10, cs_y + 215), "50mm Dip Lids", fill=WHITE, font=font_tiny)

draw.text((cs_x + 40, cs_y + 250), "Complete Combo Packaging Kit: QAR 2.64 / meal", fill=RUST, font=font_label)

# Save Master Showcase
out_path = 'packaging/SmashBros_Packaging_Master_Showcase_Official.png'
canvas.save(out_path, quality=95)
print(f"Master packaging showcase generated successfully: {out_path}")
