import cv2
import numpy as np
import math
import os
import base64
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.lib import colors

print("=== STARTING MASTER VECTOR FABRICATION SCRIPT ===")

out_dir = r'Logo/Vector'
os.makedirs(out_dir, exist_ok=True)

# ----------------------------------------------------------------------
# 1. LOAD MASTER RASTER ARTWORK
# ----------------------------------------------------------------------
horiz_img_path = r'Logo/Gemini_Generated_Image_w9lscqw9lscqw9ls.png'
vert_img_path = r'Logo/Gemini_Generated_Image_4v5m894v5m894v5m.jpg'
med_img_path = r'Logo/Untitled-2.png'

print(f"Loading {horiz_img_path}...")
img_h = cv2.imread(horiz_img_path)
H_h, W_h, _ = img_h.shape
print(f"Horizontal image size: {W_h} x {H_h}")

# Physical dimensions for Storefront Fascia
WIDTH_MM = 4400.0
HEIGHT_MM = 1000.0

SCALE_X = WIDTH_MM / W_h
SCALE_Y = HEIGHT_MM / H_h

# ----------------------------------------------------------------------
# 2. GENERATE MASTER UV PRINT PDF & SVG (For Direct Printed Acrylic)
# ----------------------------------------------------------------------
print("\n--- 1. Generating Master Print Files (PDF & SVG) ---")

# A. Generate PDF with ReportLab
pdf_print_path = os.path.join(out_dir, "SmashBros_Storefront_Print_4400x1000mm.pdf")
# Total page size with 20mm bleed: 4440 mm x 1040 mm
bleed = 20.0
page_w = (WIDTH_MM + 2 * bleed) * mm
page_h = (HEIGHT_MM + 2 * bleed) * mm

c = canvas.Canvas(pdf_print_path, pagesize=(page_w, page_h))
c.setTitle("Smash Bros Restaurant - Storefront Fascia 4.4m x 1.0m UV Print Master")
c.setAuthor("Smash Bros Restaurant (CR: 255458)")
c.setSubject("Baladiya Compliant Commercial Signage Face")

# Temporary compressed JPEG of the master image for efficient PDF embedding
temp_jpg = "temp_master_print_embed.jpg"
cv2.imwrite(temp_jpg, img_h, [cv2.IMWRITE_JPEG_QUALITY, 94])

# Draw bleed background image
c.drawImage(temp_jpg, 0, 0, width=page_w, height=page_h, preserveAspectRatio=False)

# Draw Vector CutContour (100% Magenta spot stroke)
c.setStrokeColor(colors.Color(1.0, 0.0, 1.0, 1.0)) # Magenta #FF00FF
c.setLineWidth(0.5 * mm)
c.roundRect(bleed * mm, bleed * mm, WIDTH_MM * mm, HEIGHT_MM * mm, 10.0 * mm, stroke=1, fill=0)

# Draw Mounting drill holes (8 holes, Ø 8mm, 40mm from edges)
hole_r = 4.0 * mm
setback = (bleed + 40.0) * mm
holes = [
    (setback, setback),
    (page_w / 2.0, setback),
    (page_w - setback, setback),
    (setback, page_h - setback),
    (page_w / 2.0, page_h - setback),
    (page_w - setback, page_h - setback),
    (setback, page_h / 2.0),
    (page_w - setback, page_h / 2.0)
]
c.setStrokeColor(colors.cyan)
c.setLineWidth(0.3 * mm)
for hx, hy in holes:
    c.circle(hx, hy, hole_r, stroke=1, fill=0)
    # Crosshair
    c.line(hx - 6*mm, hy, hx + 6*mm, hy)
    c.line(hx, hy - 6*mm, hx, hy + 6*mm)

c.save()
if os.path.exists(temp_jpg):
    os.remove(temp_jpg)
print(f"Generated PDF: {pdf_print_path}")

# B. Generate Master SVG for UV Printing
svg_print_path = os.path.join(out_dir, "SmashBros_Storefront_Print_4400x1000mm.svg")

# Encode a high-res web-optimized JPEG for the SVG embed (or reference)
embed_jpg = os.path.join(out_dir, "SmashBros_Print_Fascia_Texture.jpg")
cv2.imwrite(embed_jpg, img_h, [cv2.IMWRITE_JPEG_QUALITY, 92])

with open(svg_print_path, 'w', encoding='utf-8') as f:
    f.write('<?xml version="1.0" encoding="UTF-8" standalone="no"?>\n')
    f.write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{WIDTH_MM:.1f}mm" height="{HEIGHT_MM:.1f}mm" '
            f'viewBox="0 0 {WIDTH_MM:.1f} {HEIGHT_MM:.1f}">\n')
    f.write('  <title>Smash Bros - Storefront Fascia 4.4m x 1.0m UV Print Master</title>\n')
    f.write('  <desc>Direct UV Flatbed Print on Acrylic / Lightbox Face. Scale 1:1.</desc>\n')
    
    # Artwork image layer
    f.write('  <g id="PRINT_ARTWORK">\n')
    f.write(f'    <image xlink:href="SmashBros_Print_Fascia_Texture.jpg" x="0" y="0" '
            f'width="{WIDTH_MM:.1f}" height="{HEIGHT_MM:.1f}" preserveAspectRatio="none" />\n')
    f.write('  </g>\n')
    
    # Vector CutContour layer (Spot Magenta #FF00FF)
    f.write('  <g id="CUT_CONTOUR" fill="none" stroke="#FF00FF" stroke-width="0.5">\n')
    f.write(f'    <rect x="0" y="0" width="{WIDTH_MM:.1f}" height="{HEIGHT_MM:.1f}" rx="10" ry="10" />\n')
    f.write('  </g>\n')
    
    # Drill Holes
    f.write('  <g id="DRILL_HOLES_8MM" fill="none" stroke="#00FFFF" stroke-width="0.3">\n')
    for hx, hy in [
        (40, 40), (WIDTH_MM/2, 40), (WIDTH_MM - 40, 40),
        (40, HEIGHT_MM - 40), (WIDTH_MM/2, HEIGHT_MM - 40), (WIDTH_MM - 40, HEIGHT_MM - 40),
        (40, HEIGHT_MM/2), (WIDTH_MM - 40, HEIGHT_MM/2)
    ]:
        f.write(f'    <circle cx="{hx:.1f}" cy="{hy:.1f}" r="4.0" />\n')
        f.write(f'    <line x1="{hx-6:.1f}" y1="{hy:.1f}" x2="{hx+6:.1f}" y2="{hy:.1f}" />\n')
        f.write(f'    <line x1="{hx:.1f}" y1="{hy-6:.1f}" x2="{hx:.1f}" y2="{hy+6:.1f}" />\n')
    f.write('  </g>\n')
    f.write('</svg>\n')

print(f"Generated SVG: {svg_print_path}")

# ----------------------------------------------------------------------
# 3. EXTRACTION OF PRECISION CNC CUTLINES (For Raised Acrylic Letters)
# ----------------------------------------------------------------------
print("\n--- 2. Extracting High-Precision CNC Letter Cutlines ---")

zone_configs = [
    # (name, x1_ratio, y1_ratio, x2_ratio, y2_ratio, thresh, min_area, max_inner_ratio, eps_poly)
    ('ARABIC', 0.24, 0.06, 0.98, 0.35, 125, 15000, 0.25, 2.5),
    ('SMASH_BROS', 0.24, 0.33, 0.98, 0.58, 100, 18000, 0.25, 2.5),
    ('RESTAURANT', 0.24, 0.57, 0.98, 0.74, 95, 8000, 0.25, 2.0),
    ('TAGLINE', 0.24, 0.74, 0.98, 0.96, 75, 4000, 0.25, 2.0)
]

extracted_outer_polys = [] # in mm coordinates
extracted_inner_polys = [] # in mm coordinates

for zname, x1r, y1r, x2r, y2r, th_val, min_area, max_inner_ratio, eps in zone_configs:
    x1 = int(x1r * W_h)
    y1 = int(y1r * H_h)
    x2 = int(x2r * W_h)
    y2 = int(y2r * H_h)
    
    crop = img_h[y1:y2, x1:x2]
    gray = cv2.cvtColor(crop, cv2.COLOR_BGR2GRAY)
    filtered = cv2.bilateralFilter(gray, 7, 50, 50)
    _, th = cv2.threshold(filtered, th_val, 255, cv2.THRESH_BINARY)
    
    k_size = 9 if zname in ('ARABIC', 'SMASH_BROS') else 5
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k_size, k_size))
    closed = cv2.morphologyEx(th, cv2.MORPH_CLOSE, k)
    
    cnts, hier = cv2.findContours(closed, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    
    n_out = 0
    n_in = 0
    if hier is not None:
        for i, c in enumerate(cnts):
            area = cv2.contourArea(c)
            parent = hier[0][i][3]
            
            if parent == -1 and area > min_area:
                sm = cv2.approxPolyDP(c, eps, True)
                # Convert to mm
                pts_mm = []
                for p in sm:
                    px_abs = p[0][0] + x1
                    py_abs = p[0][1] + y1
                    pts_mm.append((px_abs * SCALE_X, py_abs * SCALE_Y))
                extracted_outer_polys.append(pts_mm)
                n_out += 1
            elif parent != -1 and area > 800:
                p_area = cv2.contourArea(cnts[parent])
                if area < max_inner_ratio * p_area:
                    sm = cv2.approxPolyDP(c, eps * 0.8, True)
                    pts_mm = []
                    for p in sm:
                        px_abs = p[0][0] + x1
                        py_abs = p[0][1] + y1
                        pts_mm.append((px_abs * SCALE_X, py_abs * SCALE_Y))
                    extracted_inner_polys.append(pts_mm)
                    n_in += 1
                    
    print(f"  Extracted {zname:12s}: {n_out:2d} outer letter shapes, {n_in:2d} inner counters")

print(f"Total extracted typography: {len(extracted_outer_polys)} outer letter shapes, {len(extracted_inner_polys)} inner counters.")

# ----------------------------------------------------------------------
# 4. CAD RECONSTRUCTION OF THE CIRCULAR MEDALLION
# ----------------------------------------------------------------------
print("\n--- 3. CAD Reconstruction of Medallion (Concentric Circles & Core) ---")

# Center and radius in mm for the horizontal fascia:
med_cx_mm = 1496.6 * SCALE_X  # ~ 528.0 mm
med_cy_mm = 1382.3 * SCALE_Y  # ~ 487.6 mm
R_max_mm = 1153.7 * SCALE_X   # ~ 407.0 mm (Diameter 814 mm)

cad_circles = [
    # (name, radius_mm)
    ('OUTER_RIM', R_max_mm),
    ('RIM_BEVEL', 0.897 * R_max_mm),      # ~365 mm
    ('MID_RING_OUT', 0.825 * R_max_mm),   # ~336 mm
    ('MID_RING_IN', 0.730 * R_max_mm),    # ~297 mm
    ('INNER_BEZEL', 0.520 * R_max_mm),    # ~212 mm
    ('CORE_BORDER', 0.440 * R_max_mm)     # ~179 mm
]

# 8 Rivet Bolts on bolt track (R = 0.610 * R_max_mm)
R_bolt_track = 0.610 * R_max_mm # ~248 mm
bolt_circles = []
for ang in [0, 45, 90, 135, 180, 225, 270, 315]:
    rad = math.radians(ang)
    bx = med_cx_mm + R_bolt_track * math.cos(rad)
    by = med_cy_mm + R_bolt_track * math.sin(rad)
    bolt_circles.append((bx, by, 6.0)) # 12mm diameter bolt heads

# 4 Cardinal Brackets at 0, 90, 180, 270 degrees
bracket_polys = []
bracket_w = 24.0 # mm width
r_in = 0.520 * R_max_mm
r_out = 0.825 * R_max_mm
for ang in [0, 90, 180, 270]:
    rad = math.radians(ang)
    cos_a, sin_a = math.cos(rad), math.sin(rad)
    # perp vector
    px, py = -sin_a * (bracket_w / 2.0), cos_a * (bracket_w / 2.0)
    p1 = (med_cx_mm + r_in * cos_a + px, med_cy_mm + r_in * sin_a + py)
    p2 = (med_cx_mm + r_out * cos_a + px, med_cy_mm + r_out * sin_a + py)
    p3 = (med_cx_mm + r_out * cos_a - px, med_cy_mm + r_out * sin_a - py)
    p4 = (med_cx_mm + r_in * cos_a - px, med_cy_mm + r_in * sin_a - py)
    bracket_polys.append([p1, p2, p3, p4])

# Central "SB" Monogram (extracted from Untitled-2.png and scaled to fit the core)
print("  Extracting clean SB monogram from Untitled-2.png...")
img_u2 = cv2.imread(med_img_path)
H_u2, W_u2, _ = img_u2.shape
cx_u2, cy_u2 = W_u2 / 2.0, H_u2 / 2.0
r_u2_max = 1393.0
r_u2_core = int(0.44 * r_u2_max)

Y_grid, X_grid = np.ogrid[:H_u2, :W_u2]
mask_core = ((X_grid - cx_u2)**2 + (Y_grid - cy_u2)**2) <= r_u2_core**2

gray_u2 = cv2.cvtColor(img_u2, cv2.COLOR_BGR2GRAY)
gray_u2[~mask_core] = 0
_, th_u2 = cv2.threshold(gray_u2, 75, 255, cv2.THRESH_BINARY)
k_u2 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))
closed_u2 = cv2.morphologyEx(th_u2, cv2.MORPH_CLOSE, k_u2)
cnts_u2, hier_u2 = cv2.findContours(closed_u2, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

sb_outer_mm = []
sb_inner_mm = []
scale_sb = (0.440 * R_max_mm) / r_u2_core

if hier_u2 is not None:
    for i, c in enumerate(cnts_u2):
        area = cv2.contourArea(c)
        parent = hier_u2[0][i][3]
        if parent == -1 and area > 15000:
            sm = cv2.approxPolyDP(c, 3.5, True)
            pts_mm = []
            for p in sm:
                dx = (p[0][0] - cx_u2) * scale_sb
                dy = (p[0][1] - cy_u2) * scale_sb
                pts_mm.append((med_cx_mm + dx, med_cy_mm + dy))
            sb_outer_mm.append(pts_mm)
        elif parent != -1 and area > 1000 and area < 50000:
            sm = cv2.approxPolyDP(c, 2.5, True)
            pts_mm = []
            for p in sm:
                dx = (p[0][0] - cx_u2) * scale_sb
                dy = (p[0][1] - cy_u2) * scale_sb
                pts_mm.append((med_cx_mm + dx, med_cy_mm + dy))
            sb_inner_mm.append(pts_mm)

print(f"  Reconstructed Medallion: {len(cad_circles)} concentric rings, {len(bolt_circles)} bolts, "
      f"{len(bracket_polys)} brackets, {len(sb_outer_mm)} SB outer, {len(sb_inner_mm)} SB inner.")

# ----------------------------------------------------------------------
# 5. ASSEMBLE STOREFRONT RAISED ACRYLIC CUTLINES (DXF & SVG)
# ----------------------------------------------------------------------
print("\n--- 4. Assembling Master Storefront Cutline Files ---")

# A. Build DXF
dxf_cutlines_path = os.path.join(out_dir, "SmashBros_Storefront_Raised_Acrylic_Cutlines.dxf")

from vector_engine import CadVectorDoc
doc = CadVectorDoc(WIDTH_MM, HEIGHT_MM, "SmashBros_Storefront_Cutlines")

# 1. Panel Boundary & Mounting Holes
doc.add_rect(0, 0, WIDTH_MM, HEIGHT_MM, layer='PANEL_FRAME', rx=10)
for hx, hy in [
    (40, 40), (WIDTH_MM/2, 40), (WIDTH_MM - 40, 40),
    (40, HEIGHT_MM - 40), (WIDTH_MM/2, HEIGHT_MM - 40), (WIDTH_MM - 40, HEIGHT_MM - 40),
    (40, HEIGHT_MM/2), (WIDTH_MM - 40, HEIGHT_MM/2)
]:
    doc.add_circle(hx, hy, 4.0, layer='PANEL_FRAME')

# 2. Medallion Concentric Circles
for _, r in cad_circles:
    doc.add_circle(med_cx_mm, med_cy_mm, r, layer='MEDALLION_CAD')

for bx, by, br in bolt_circles:
    doc.add_circle(bx, by, br, layer='MEDALLION_CAD')

for bp in bracket_polys:
    doc.add_polyline(bp, layer='MEDALLION_CAD', closed=True)

for sb_o in sb_outer_mm:
    doc.add_polyline(sb_o, layer='CUT_OUTER', closed=True)

for sb_i in sb_inner_mm:
    doc.add_polyline(sb_i, layer='CUT_INNER', closed=True)

# 3. Typography Cutlines
for poly in extracted_inner_polys:
    doc.add_polyline(poly, layer='CUT_INNER', closed=True)

for poly in extracted_outer_polys:
    doc.add_polyline(poly, layer='CUT_OUTER', closed=True)

doc.export_dxf(dxf_cutlines_path)

# B. Build SVG Cutlines
svg_cutlines_path = os.path.join(out_dir, "SmashBros_Storefront_Raised_Acrylic_Cutlines.svg")
doc.export_svg(svg_cutlines_path)

# ----------------------------------------------------------------------
# 6. STANDALONE CIRCULAR MEDALLION (CAD Cutlines)
# ----------------------------------------------------------------------
print("\n--- 5. Generating Standalone Circular Medallion Cutlines ---")

MEDALLION_SIZE_MM = 800.0 # Standard 80cm circular lightbox / stencil
med_doc = CadVectorDoc(MEDALLION_SIZE_MM, MEDALLION_SIZE_MM, "SmashBros_Circular_Medallion")
center_std = MEDALLION_SIZE_MM / 2.0
r_std_max = (MEDALLION_SIZE_MM / 2.0) - 20.0 # 380mm radius

# Rings
for _, r_prop in [
    ('OUTER', 1.0),
    ('RIM_BEVEL', 0.897),
    ('MID_OUT', 0.825),
    ('MID_IN', 0.730),
    ('INNER_BEZEL', 0.520),
    ('CORE_BORDER', 0.440)
]:
    med_doc.add_circle(center_std, center_std, r_prop * r_std_max, layer='MEDALLION_CAD')

# Bolts
for ang in [0, 45, 90, 135, 180, 225, 270, 315]:
    rad = math.radians(ang)
    bx = center_std + (0.610 * r_std_max) * math.cos(rad)
    by = center_std + (0.610 * r_std_max) * math.sin(rad)
    med_doc.add_circle(bx, by, 5.0, layer='MEDALLION_CAD')

# Brackets
bw = 20.0
for ang in [0, 90, 180, 270]:
    rad = math.radians(ang)
    cos_a, sin_a = math.cos(rad), math.sin(rad)
    px, py = -sin_a * (bw / 2.0), cos_a * (bw / 2.0)
    p1 = (center_std + 0.520 * r_std_max * cos_a + px, center_std + 0.520 * r_std_max * sin_a + py)
    p2 = (center_std + 0.825 * r_std_max * cos_a + px, center_std + 0.825 * r_std_max * sin_a + py)
    p3 = (center_std + 0.825 * r_std_max * cos_a - px, center_std + 0.825 * r_std_max * sin_a - py)
    p4 = (center_std + 0.520 * r_std_max * cos_a - px, center_std + 0.520 * r_std_max * sin_a - py)
    med_doc.add_polyline([p1, p2, p3, p4], layer='MEDALLION_CAD', closed=True)

# SB Monogram scaled to standalone
scale_std_sb = (0.440 * r_std_max) / r_u2_core
for sm in [sm for i, sm in enumerate(cnts_u2) if hier_u2[0][i][3] == -1 and cv2.contourArea(sm) > 15000]:
    sm_p = cv2.approxPolyDP(sm, 3.5, True)
    pts = []
    for p in sm_p:
        dx = (p[0][0] - cx_u2) * scale_std_sb
        dy = (p[0][1] - cy_u2) * scale_std_sb
        pts.append((center_std + dx, center_std + dy))
    med_doc.add_polyline(pts, layer='CUT_OUTER', closed=True)

for sm in [sm for i, sm in enumerate(cnts_u2) if hier_u2[0][i][3] != -1 and 1000 < cv2.contourArea(sm) < 50000]:
    sm_p = cv2.approxPolyDP(sm, 2.5, True)
    pts = []
    for p in sm_p:
        dx = (p[0][0] - cx_u2) * scale_std_sb
        dy = (p[0][1] - cy_u2) * scale_std_sb
        pts.append((center_std + dx, center_std + dy))
    med_doc.add_polyline(pts, layer='CUT_INNER', closed=True)

med_dxf_path = os.path.join(out_dir, "SmashBros_Medallion_CAD_Cutlines.dxf")
med_svg_path = os.path.join(out_dir, "SmashBros_Medallion_CAD_Cutlines.svg")
med_doc.export_dxf(med_dxf_path)
med_doc.export_svg(med_svg_path)

# ----------------------------------------------------------------------
# 7. VERTICAL STACKED VARIATION (Cutlines & Master Print)
# ----------------------------------------------------------------------
print("\n--- 6. Generating Vertical Stacked Variation ---")

img_v = cv2.imread(vert_img_path)
H_v, W_v, _ = img_v.shape
VERT_WIDTH_MM = 1200.0
VERT_HEIGHT_MM = 1600.0
V_SCALE_X = VERT_WIDTH_MM / W_v
V_SCALE_Y = VERT_HEIGHT_MM / H_v

# Vertical Master Print SVG
v_embed_jpg = os.path.join(out_dir, "SmashBros_Vertical_Texture.jpg")
cv2.imwrite(v_embed_jpg, img_v, [cv2.IMWRITE_JPEG_QUALITY, 92])
v_svg_print_path = os.path.join(out_dir, "SmashBros_Vertical_Master_Print.svg")

with open(v_svg_print_path, 'w', encoding='utf-8') as f:
    f.write('<?xml version="1.0" encoding="UTF-8" standalone="no"?>\n')
    f.write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{VERT_WIDTH_MM:.1f}mm" height="{VERT_HEIGHT_MM:.1f}mm" '
            f'viewBox="0 0 {VERT_WIDTH_MM:.1f} {VERT_HEIGHT_MM:.1f}">\n')
    f.write('  <title>Smash Bros - Vertical Stacked UV Print Master</title>\n')
    f.write('  <g id="PRINT_ARTWORK">\n')
    f.write(f'    <image xlink:href="SmashBros_Vertical_Texture.jpg" x="0" y="0" '
            f'width="{VERT_WIDTH_MM:.1f}" height="{VERT_HEIGHT_MM:.1f}" preserveAspectRatio="none" />\n')
    f.write('  </g>\n')
    f.write('  <g id="CUT_CONTOUR" fill="none" stroke="#FF00FF" stroke-width="0.5">\n')
    f.write(f'    <rect x="0" y="0" width="{VERT_WIDTH_MM:.1f}" height="{VERT_HEIGHT_MM:.1f}" rx="8" ry="8" />\n')
    f.write('  </g>\n')
    f.write('</svg>\n')
print(f"Generated Vertical Print SVG: {v_svg_print_path}")

# Vertical Cutlines
v_doc = CadVectorDoc(VERT_WIDTH_MM, VERT_HEIGHT_MM, "SmashBros_Vertical_Cutlines")
v_doc.add_rect(0, 0, VERT_WIDTH_MM, VERT_HEIGHT_MM, layer='PANEL_FRAME', rx=8)

# Vertical Medallion center: x = 896 px -> 600 mm, y = 500 px -> 333 mm, r = 420 px -> 280 mm
v_med_cx = VERT_WIDTH_MM / 2.0
v_med_cy = 330.0
v_med_r = 240.0

for _, r_prop in [('OUT', 1.0), ('BEZ', 0.897), ('MID_O', 0.825), ('MID_I', 0.730), ('IN', 0.520), ('CORE', 0.440)]:
    v_doc.add_circle(v_med_cx, v_med_cy, r_prop * v_med_r, layer='MEDALLION_CAD')

# Vertical text extraction:
v_zones = [
    ('SMASH_BROS', 0.40, 0.54, 90, 8000, 2.5),
    ('ARABIC', 0.53, 0.68, 110, 8000, 2.5),
    ('REST_ARABIC', 0.67, 0.82, 85, 4000, 2.0),
    ('TAGLINE', 0.88, 0.96, 75, 2000, 2.0)
]

for name, y1r, y2r, th_v, m_area, eps_v in v_zones:
    y1 = int(y1r * H_v)
    y2 = int(y2r * H_v)
    crop = img_v[y1:y2, :]
    gray = cv2.cvtColor(crop, cv2.COLOR_BGR2GRAY)
    filtered = cv2.bilateralFilter(gray, 7, 50, 50)
    _, th = cv2.threshold(filtered, th_v, 255, cv2.THRESH_BINARY)
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
    closed = cv2.morphologyEx(th, cv2.MORPH_CLOSE, k)
    cnts, hier = cv2.findContours(closed, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    
    if hier is not None:
        for i, c in enumerate(cnts):
            area = cv2.contourArea(c)
            parent = hier[0][i][3]
            if parent == -1 and area > m_area:
                sm = cv2.approxPolyDP(c, eps_v, True)
                pts_mm = [(p[0][0] * V_SCALE_X, (p[0][1] + y1) * V_SCALE_Y) for p in sm]
                v_doc.add_polyline(pts_mm, layer='CUT_OUTER', closed=True)
            elif parent != -1 and area > 600:
                p_area = cv2.contourArea(cnts[parent])
                if area < 0.3 * p_area:
                    sm = cv2.approxPolyDP(c, eps_v * 0.8, True)
                    pts_mm = [(p[0][0] * V_SCALE_X, (p[0][1] + y1) * V_SCALE_Y) for p in sm]
                    v_doc.add_polyline(pts_mm, layer='CUT_INNER', closed=True)

v_dxf_path = os.path.join(out_dir, "SmashBros_Vertical_Raised_Acrylic_Cutlines.dxf")
v_svg_path = os.path.join(out_dir, "SmashBros_Vertical_Raised_Acrylic_Cutlines.svg")
v_doc.export_dxf(v_dxf_path)
v_doc.export_svg(v_svg_path)

print("\n=== MASTER VECTOR PRODUCTION COMPLETE! ===")
