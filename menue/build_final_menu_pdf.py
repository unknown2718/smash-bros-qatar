import os
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.utils import ImageReader

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(OUT_DIR)
LOGO_PATH = os.path.join(ROOT_DIR, "Logo", "SmashBros_Final_Logo_Transparent.png")
OUT_PDF = os.path.join(OUT_DIR, "SmashBros_Final_Menu_Dark.pdf")
OUT_PNG = os.path.join(OUT_DIR, "SmashBros_Final_Menu_Dark.png")

BG_DARK = colors.HexColor("#111316")
CYAN = colors.HexColor("#16CFF2")
WHITE = colors.HexColor("#F4F5F7")
GRAY = colors.HexColor("#A0A7B0")
LINE = colors.HexColor("#272C33")
SUBTLE_BG = colors.HexColor("#181B20")


def draw_vertical_label(c, text, x, y_center, font_size=9.5):
    c.saveState()
    c.translate(x, y_center)
    c.rotate(90)
    c.setFont("Helvetica-Bold", font_size)
    c.setFillColor(CYAN)
    spaced = "  ".join(list(text))
    c.drawCentredString(0, -font_size * 0.35, spaced)
    c.restoreState()


def build_menu():
    w, h = A4  # 595.27 x 841.89 pt
    c = canvas.Canvas(OUT_PDF, pagesize=A4)

    # Background
    c.setFillColor(BG_DARK)
    c.rect(0, 0, w, h, fill=1, stroke=0)

    # Top Logo
    logo_size = 58
    if os.path.exists(LOGO_PATH):
        c.drawImage(
            ImageReader(LOGO_PATH),
            (w - logo_size) / 2,
            h - 76,
            width=logo_size,
            height=logo_size,
            mask="auto",
        )

    # Subtitle
    c.setFont("Helvetica-Oblique", 8.2)
    c.setFillColor(GRAY)
    c.drawCentredString(
        w / 2,
        h - 92,
        "* Beef burgers served 2x Smash (150g) or 3x Smash (225g) with fries  ·  Available Classic, Dipped (+6) or Dirty (+9) *",
    )

    left_label_x = 52
    content_x = 76
    col_2x = 468
    col_3x = 532
    right_edge = 548

    def hline(y_pos):
        c.setStrokeColor(LINE)
        c.setLineWidth(0.75)
        c.line(left_label_x - 8, y_pos, right_edge, y_pos)

    def draw_item(y, title, desc=None, p1=None, p2=None):
        c.setFont("Helvetica-Bold", 10)
        c.setFillColor(WHITE)
        c.drawString(content_x, y, title)

        if p1 is not None and p2 is not None:
            c.setFont("Helvetica-Bold", 10.2)
            c.setFillColor(CYAN)
            c.drawRightString(col_2x, y, str(p1))
            c.drawRightString(col_3x, y, str(p2))
        elif p1 is not None:
            c.setFont("Helvetica-Bold", 10.2)
            c.setFillColor(CYAN)
            c.drawRightString(col_3x, y, str(p1))

        if desc:
            c.setFont("Helvetica", 8.0)
            c.setFillColor(GRAY)
            c.drawString(content_x, y - 12, desc)
            return y - 28
        return y - 19

    # ---------------- BURGERS ----------------
    y = h - 116
    c.setFont("Helvetica-Bold", 8.5)
    c.setFillColor(CYAN)
    c.drawRightString(col_2x, y, "2x SMASH")
    c.drawRightString(col_3x, y, "3x SMASH")
    y -= 16

    burgers_top = y + 8
    y = draw_item(
        y,
        "BROS SMASH",
        "house burger sauce, relish, cheddar, mozzarella & fries",
        "40",
        "50",
    )
    y = draw_item(
        y,
        "CHEDDAR SMASH",
        "cheddar sauce, caramelized onions, cheddar slices, crispy onions & fries",
        "42",
        "52",
    )
    y = draw_item(
        y,
        "BACON SMASH",
        "halal crispy beef bacon, melted cheddar, smoky bbq sauce & fries",
        "45",
        "55",
    )
    y = draw_item(
        y,
        "MAC & CHEESE CHICKEN BURGER",
        "120g crispy fried chicken topped with creamy mac & cheese & fries",
        "38",
        "—",
    )

    # Style & Combo Pill Strip inside Burgers footer
    c.setFillColor(SUBTLE_BG)
    c.roundRect(content_x, y - 4, right_edge - content_x, 18, 4, fill=1, stroke=0)
    c.setFont("Helvetica-Bold", 7.8)
    c.setFillColor(CYAN)
    c.drawString(content_x + 8, y + 2, "BEEF STYLES:")
    c.setFont("Helvetica", 7.8)
    c.setFillColor(WHITE)
    c.drawString(
        content_x + 70,
        y + 2,
        "Classic (+0)   ·   Dipped (+6 QAR)   ·   Dirty (+9 QAR)",
    )
    c.setFont("Helvetica-Bold", 7.8)
    c.setFillColor(CYAN)
    c.drawRightString(
        right_edge - 8,
        y + 2,
        "COMBO: +Can (+5)  |  +Shake (+19)",
    )
    burgers_bottom = y - 8
    draw_vertical_label(c, "BURGERS", left_label_x, (burgers_top + burgers_bottom) / 2)

    y -= 16
    hline(y)
    y -= 18

    # ---------------- BUCKETS ----------------
    buckets_top = y + 6
    y = draw_item(
        y,
        "DIRTY BUCKET — 4 PCS",
        "4 mini beef burgers (cheddar smash & bros smash) & seasoned fries",
        "42",
    )
    y = draw_item(
        y,
        "DIRTY BUCKET — 8 PCS",
        "8 mini beef burgers (cheddar smash & bros smash) & seasoned fries",
        "75",
    )
    y = draw_item(
        y,
        "CHICKEN MAC & CHEESE BUCKET",
        "120g crispy fried chicken, creamy mac & cheese & seasoned fries",
        "40",
    )
    buckets_bottom = y + 10
    draw_vertical_label(c, "BUCKETS", left_label_x, (buckets_top + buckets_bottom) / 2)

    y -= 4
    hline(y)
    y -= 18

    # ---------------- SIDES ----------------
    sides_top = y + 6
    y = draw_item(y, "FRIES", "200g crispy golden seasoned fries", "14")
    y = draw_item(y, "MEXICAN FRIES", "seasoned fries, warm cheddar sauce & jalapeños", "22")
    y = draw_item(y, "MOZZARELLA STICKS", "150g crispy breaded mozzarella sticks", "22")
    y = draw_item(y, "ONION RINGS", "150g crispy battered onion rings", "18")
    y = draw_item(
        y,
        "ADD-ONS",
        "• crispy beef bacon (+5)     • sautéed mushroom (+4)     • cheddar slice (+3)",
        None,
    )
    sides_bottom = y + 10
    draw_vertical_label(c, "SIDES", left_label_x, (sides_top + sides_bottom) / 2)

    y -= 4
    hline(y)
    y -= 18

    # ---------------- DRINKS ----------------
    drinks_top = y + 6
    y = draw_item(y, "COLA", None, "6")
    y = draw_item(y, "7UP", None, "6")
    y = draw_item(y, "MIRINDA", None, "6")
    drinks_bottom = y + 10
    draw_vertical_label(c, "DRINKS", left_label_x, (drinks_top + drinks_bottom) / 2)

    y -= 4
    hline(y)
    y -= 18

    # ---------------- SHAKES ----------------
    shakes_top = y + 6
    y = draw_item(y, "CHOCOLATE MILKSHAKE", None, "24")
    y = draw_item(y, "STRAWBERRY MILKSHAKE", None, "26")
    y = draw_item(y, "VANILLA MILKSHAKE", None, "24")
    shakes_bottom = y + 10
    draw_vertical_label(c, "SHAKES", left_label_x, (shakes_top + shakes_bottom) / 2)

    # Footer
    c.setFont("Helvetica", 7.3)
    c.setFillColor(GRAY)
    c.drawCentredString(
        w / 2,
        24,
        "ALL PRICES IN QAR  ·  100% FRESH LOCAL QATARI BEEF (AL QUSAIMI)  ·  SMASH BROS QATAR",
    )

    c.showPage()
    c.save()
    print(f"Saved PDF: {OUT_PDF}")

    # Render PNG preview if PyMuPDF or pypdfium2 is installed
    try:
        import fitz  # PyMuPDF
        doc = fitz.open(OUT_PDF)
        pix = doc[0].get_pixmap(dpi=220)
        pix.save(OUT_PNG)
        print(f"Saved PNG (PyMuPDF): {OUT_PNG}")
    except Exception:
        try:
            import pypdfium2 as pdfium
            pdf = pdfium.PdfDocument(OUT_PDF)
            page = pdf[0]
            pil_image = page.render(scale=3).to_pil()
            pil_image.save(OUT_PNG)
            print(f"Saved PNG (pypdfium2): {OUT_PNG}")
        except Exception as e:
            print(f"PNG render skipped: {e}")


if __name__ == "__main__":
    build_menu()
