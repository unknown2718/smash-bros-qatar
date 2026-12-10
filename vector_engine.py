import cv2
import numpy as np
import math
import os

print("=== SMASH BROS MASTER VECTOR GENERATION ENGINE ===")

# Output directory
out_dir = r'Logo/Vector'
os.makedirs(out_dir, exist_ok=True)

# ----------------------------------------------------------------------
# 1. DXF & SVG BUILDER UTILITIES
# ----------------------------------------------------------------------

class CadVectorDoc:
    def __init__(self, width_mm, height_mm, name="SmashBros_Vector"):
        self.width = width_mm
        self.height = height_mm
        self.name = name
        self.layers = {
            'PANEL_FRAME': {'color': '#333333', 'stroke_width': 0.8, 'dxf_color': 7},
            'CUT_OUTER': {'color': '#FF0055', 'stroke_width': 0.5, 'dxf_color': 1},     # Red: cut outer
            'CUT_INNER': {'color': '#0066FF', 'stroke_width': 0.5, 'dxf_color': 5},     # Blue: cut inner first
            'MEDALLION_CAD': {'color': '#00CC66', 'stroke_width': 0.5, 'dxf_color': 3}, # Green: CAD circles
            'MOUNTING_GUIDE': {'color': '#999999', 'stroke_width': 0.25, 'dxf_color': 8, 'dash': '4,4'}
        }
        self.entities = [] # list of (type, data, layer)

    def add_polyline(self, points, layer='CUT_OUTER', closed=True):
        if len(points) < 2:
            return
        self.entities.append(('POLYLINE', points, layer, closed))

    def add_circle(self, cx, cy, r, layer='MEDALLION_CAD'):
        self.entities.append(('CIRCLE', (cx, cy, r), layer))

    def add_rect(self, x, y, w, h, layer='PANEL_FRAME', rx=0):
        self.entities.append(('RECT', (x, y, w, h, rx), layer))

    def export_dxf(self, filepath):
        with open(filepath, 'w', encoding='utf-8') as f:
            # AutoCAD 2000/2004 DXF header
            f.write("0\nSECTION\n2\nHEADER\n9\n$ACADVER\n1\nAC1015\n")
            f.write("9\n$INSUNITS\n70\n4\n") # 4 = Millimeters
            f.write("0\nENDSEC\n")
            
            # Tables & Layers
            f.write("0\nSECTION\n2\nTABLES\n0\nTABLE\n2\nLAYER\n")
            for lay_name, props in self.layers.items():
                f.write(f"0\nLAYER\n2\n{lay_name}\n70\n0\n62\n{props['dxf_color']}\n6\nCONTINUOUS\n")
            f.write("0\nENDTAB\n0\nENDSEC\n")
            
            # Entities
            f.write("0\nSECTION\n2\nENTITIES\n")
            for ent in self.entities:
                etype = ent[0]
                if etype == 'POLYLINE':
                    pts, layer, closed = ent[1], ent[2], ent[3]
                    flag = 1 if closed else 0
                    f.write(f"0\nLWPOLYLINE\n100\nAcDbEntity\n8\n{layer}\n100\nAcDbPolyline\n")
                    f.write(f"90\n{len(pts)}\n70\n{flag}\n")
                    for x, y in pts:
                        # DXF Y is traditionally up, but standard flatbed CNCs accept direct Cartesian
                        # Inverting Y: y_dxf = height - y gives standard bottom-left CAD origin
                        y_dxf = self.height - y
                        f.write(f"10\n{x:.3f}\n20\n{y_dxf:.3f}\n")
                elif etype == 'CIRCLE':
                    (cx, cy, r), layer = ent[1], ent[2]
                    cy_dxf = self.height - cy
                    f.write(f"0\nCIRCLE\n100\nAcDbEntity\n8\n{layer}\n100\nAcDbCircle\n")
                    f.write(f"10\n{cx:.3f}\n20\n{cy_dxf:.3f}\n30\n0.0\n40\n{r:.3f}\n")
                elif etype == 'RECT':
                    (rx, ry, rw, rh, rad), layer = ent[1], ent[2]
                    pts = [
                        (rx, ry), (rx + rw, ry),
                        (rx + rw, ry + rh), (rx, ry + rh)
                    ]
                    f.write(f"0\nLWPOLYLINE\n100\nAcDbEntity\n8\n{layer}\n100\nAcDbPolyline\n")
                    f.write(f"90\n4\n70\n1\n")
                    for x, y in pts:
                        y_dxf = self.height - y
                        f.write(f"10\n{x:.3f}\n20\n{y_dxf:.3f}\n")
            f.write("0\nENDSEC\n0\nEOF\n")
        print(f"Exported DXF: {filepath} ({len(self.entities)} entities)")

    def export_svg(self, filepath):
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(f'<?xml version="1.0" encoding="UTF-8" standalone="no"?>\n')
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" '
                    f'width="{self.width:.1f}mm" height="{self.height:.1f}mm" '
                    f'viewBox="0 0 {self.width:.1f} {self.height:.1f}">\n')
            f.write(f'  <title>{self.name} - CNC & Laser Vector Paths</title>\n')
            f.write(f'  <desc>Units: Millimeters. Scale 1:1. Production cutlines for raised acrylic signage.</desc>\n')
            
            # Group by layer for clean Illustrator / CorelDraw / RDWorks import
            for lay_name, props in self.layers.items():
                dash_attr = f' stroke-dasharray="{props["dash"]}"' if 'dash' in props else ''
                f.write(f'  <g id="{lay_name}" fill="none" stroke="{props["color"]}" '
                        f'stroke-width="{props["stroke_width"]}" stroke-linecap="round" stroke-linejoin="round"{dash_attr}>\n')
                for ent in self.entities:
                    if ent[2] != lay_name:
                        continue
                    etype = ent[0]
                    if etype == 'POLYLINE':
                        pts, _, closed = ent[1], ent[2], ent[3]
                        d = f"M {pts[0][0]:.2f} {pts[0][1]:.2f} " + " ".join([f"L {p[0]:.2f} {p[1]:.2f}" for p in pts[1:]])
                        if closed:
                            d += " Z"
                        f.write(f'    <path d="{d}" />\n')
                    elif etype == 'CIRCLE':
                        cx, cy, r = ent[1]
                        f.write(f'    <circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" />\n')
                    elif etype == 'RECT':
                        rx, ry, rw, rh, rad = ent[1]
                        rx_attr = f' rx="{rad}" ry="{rad}"' if rad > 0 else ''
                        f.write(f'    <rect x="{rx:.2f}" y="{ry:.2f}" width="{rw:.2f}" height="{rh:.2f}"{rx_attr} />\n')
                f.write('  </g>\n')
            f.write('</svg>\n')
        print(f"Exported SVG: {filepath}")

print("CadVectorDoc initialized.")
