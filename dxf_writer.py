import math

class DxfWriter:
    def __init__(self, filename):
        self.filename = filename
        self.entities = []
        self.layers = set(['0', 'CUT_OUTER', 'CUT_INNER', 'MEDALLION', 'PANEL_BOUNDS'])

    def add_polyline(self, points, layer='CUT_OUTER', closed=True):
        self.layers.add(layer)
        self.entities.append(('POLYLINE', points, layer, closed))

    def add_circle(self, cx, cy, r, layer='MEDALLION'):
        self.layers.add(layer)
        self.entities.append(('CIRCLE', (cx, cy, r), layer))

    def write(self):
        with open(self.filename, 'w', encoding='utf-8') as f:
            # Header
            f.write("0\nSECTION\n2\nHEADER\n9\n$ACADVER\n1\nAC1015\n0\nENDSEC\n")
            # Tables
            f.write("0\nSECTION\n2\nTABLES\n0\nTABLE\n2\nLAYER\n")
            for layer in sorted(self.layers):
                f.write(f"0\nLAYER\n2\n{layer}\n70\n0\n62\n7\n6\nCONTINUOUS\n")
            f.write("0\nENDTAB\n0\nENDSEC\n")
            # Entities
            f.write("0\nSECTION\n2\nENTITIES\n")
            for ent in self.entities:
                if ent[0] == 'POLYLINE':
                    pts = ent[1]
                    layer = ent[2]
                    closed = ent[3]
                    flag = 1 if closed else 0
                    f.write(f"0\nLWPOLYLINE\n100\nAcDbEntity\n8\n{layer}\n100\nAcDbPolyline\n")
                    f.write(f"90\n{len(pts)}\n70\n{flag}\n")
                    for x, y in pts:
                        f.write(f"10\n{x:.3f}\n20\n{y:.3f}\n")
                elif ent[0] == 'CIRCLE':
                    cx, cy, r = ent[1]
                    layer = ent[2]
                    f.write(f"0\nCIRCLE\n100\nAcDbEntity\n8\n{layer}\n100\nAcDbCircle\n")
                    f.write(f"10\n{cx:.3f}\n20\n{cy:.3f}\n30\n0.0\n40\n{r:.3f}\n")
            f.write("0\nENDSEC\n0\nEOF\n")
        print(f"Wrote DXF to {self.filename} with {len(self.entities)} entities.")

print("DxfWriter class defined.")
