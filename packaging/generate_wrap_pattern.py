import os
from PIL import Image, ImageDraw, ImageFont

S = 2400
# Crisp white greaseproof paper base from guidelines (#F6F5F2)
img = Image.new('RGB', (S, S), color='#F6F5F2')
draw = ImageDraw.Draw(img)

def get_font(size, bold=True):
    for fn in [
        "C:\\Windows\\Fonts\\impact.ttf",
        "C:\\Windows\\Fonts\\arialbd.ttf",
        "C:\\Windows\\Fonts\\segoeuib.ttf",
        "C:\\Windows\\Fonts\\tahoma.ttf"
    ]:
        if os.path.exists(fn):
            try:
                return ImageFont.truetype(fn, size)
            except Exception:
                pass
    return ImageFont.load_default()

font_stamp = get_font(52, bold=True)
font_sub = get_font(26, bold=True)
font_tiny = get_font(18, bold=True)
font_big_logo = get_font(60, bold=True)
font_star = get_font(30, bold=True)

# Master Brand Colors from Identity Guidelines
RUST = "#A84A28"       # Corten Rust
CYAN = "#3B6D81"       # Slate Cyan
CHARCOAL = "#131415"   # Deep Charcoal
STEEL = "#CBCFCA"      # Raw Steel
WHITE = "#F6F5F2"      # Crisp White

step_x = 360
step_y = 360

# Draw repeating staggered grid of alternating Corten Rust and Slate Cyan circular SB stamps
row_idx = 0
for y in range(60, S + 200, step_y):
    offset_x = (step_x // 2) if (row_idx % 2 == 1) else 0
    col_idx = 0
    for x in range(-120 + offset_x, S + 200, step_x):
        # Alternate color between Corten Rust and Slate Cyan
        stamp_color = RUST if ((row_idx + col_idx) % 2 == 0) else CYAN
        
        # Outer Industrial Collar Ring
        draw.ellipse([x, y, x+150, y+150], outline=stamp_color, width=5)
        # Inner Neon Ring
        draw.ellipse([x+14, y+14, x+136, y+136], outline=stamp_color, width=2)
        # Inner Core
        draw.ellipse([x+30, y+30, x+120, y+120], outline=stamp_color, width=4)
        
        # 8 Industrial Notches / Bolts around the ring
        for dx, dy in [(75, 5), (75, 145), (5, 75), (145, 75), (25, 25), (125, 25), (25, 125), (125, 125)]:
            draw.rectangle([x+dx-4, y+dy-4, x+dx+4, y+dy+4], fill=stamp_color)
            
        # Monogram SB in center
        draw.text((x+43, y+45), "SB", fill=stamp_color, font=font_big_logo)
        
        # Subtitle curved/arched look or bottom text
        draw.text((x-10, y+160), "SMASH BROS", fill=CHARCOAL, font=font_tiny)
        
        # Small accent star or bolt between icons
        draw.text((x+195, y+70), "★", fill=STEEL, font=font_star)
        draw.text((x+70, y+195), "✦", fill=STEEL, font=font_star)
        
        col_idx += 1
    row_idx += 1

# Center Master Brand Plaque Stamp
cx, cy = S // 2, S // 2
draw.rectangle([cx-480, cy-190, cx+480, cy+190], fill='#F6F5F2', outline=CHARCOAL, width=12)
draw.rectangle([cx-465, cy-175, cx+465, cy+175], outline=RUST, width=6)
draw.rectangle([cx-450, cy-160, cx+450, cy+160], outline=CYAN, width=3)

# Corner industrial bolts on the plaque
for bx, by in [
    (cx-440, cy-150), (cx+440, cy-150),
    (cx-440, cy+150), (cx+440, cy+150)
]:
    draw.ellipse([bx-12, by-12, bx+12, by+12], fill=STEEL, outline=CHARCOAL, width=3)
    draw.line([bx-8, by, bx+8, by], fill=CHARCOAL, width=2)

draw.text((cx-360, cy-135), "SMASH BROS RESTAURANT", fill=CHARCOAL, font=font_stamp)
draw.text((cx-310, cy-55), "مطعم سماش بروز • QSC GATE 4", fill=RUST, font=font_stamp)
draw.text((cx-390, cy+30), "★ 100% FRESH CHILLED BEEF • SMASHED FRESH TO ORDER ★", fill=CHARCOAL, font=font_sub)
draw.text((cx-310, cy+95), "CORTEN RUST • SLATE CYAN • CHARCOAL • RAW STEEL", fill=CYAN, font=font_sub)

out_path = r"packaging/SmashBros_Greaseproof_Wrap_Pattern_HighRes.png"
img.save(out_path, quality=95)
print(f"Generated official wrap pattern: {out_path}")
