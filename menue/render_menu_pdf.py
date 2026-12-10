import os
from reportlab.lib.pagesizes import landscape, A3
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image as RLImage
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

out_pdf = r"menue/SmashBros_Storefront_Menu_A3_Print.pdf"
doc = SimpleDocTemplate(
    out_pdf,
    pagesize=landscape(A3),
    leftMargin=15*mm,
    rightMargin=15*mm,
    topMargin=15*mm,
    bottomMargin=12*mm
)

# Official Brand Colors from Identity Guidelines
DARK_BG = colors.HexColor("#131415")        # Deep Charcoal
PANEL_BG = colors.HexColor("#181A1D")
CORTEN_RUST = colors.HexColor("#A84A28")     # Corten Rust
SLATE_CYAN = colors.HexColor("#3B6D81")      # Slate Cyan
ELECTRIC_CYAN = colors.HexColor("#16CFF2")   # Neon highlight
RAW_STEEL = colors.HexColor("#CBCFCA")       # Raw Steel
BRUSHED_STEEL = RAW_STEEL
GUNMETAL = colors.HexColor("#858B8D")
TEXT_WHITE = colors.HexColor("#F6F5F2")      # Crisp White
LINE_COLOR = colors.HexColor("#2D353F")

styles = getSampleStyleSheet()

title_style = ParagraphStyle(
    'TitleStyle',
    fontName='Helvetica-Bold',
    fontSize=22,
    leading=26,
    textColor=TEXT_WHITE
)

header_tagline = ParagraphStyle(
    'TaglineStyle',
    fontName='Helvetica-Bold',
    fontSize=10,
    leading=14,
    textColor=ELECTRIC_CYAN,
    alignment=1
)

cat_header_style = ParagraphStyle(
    'CatHeader',
    fontName='Helvetica-Bold',
    fontSize=13,
    leading=16,
    textColor=ELECTRIC_CYAN,
    spaceAfter=4
)

item_desc_style = ParagraphStyle(
    'ItemDesc',
    fontName='Helvetica',
    fontSize=7.5,
    leading=10,
    textColor=BRUSHED_STEEL
)

price_meal_style = ParagraphStyle(
    'PriceMeal',
    fontName='Helvetica-Bold',
    fontSize=11,
    leading=13,
    textColor=ELECTRIC_CYAN,
    alignment=2
)

price_sand_style = ParagraphStyle(
    'PriceSand',
    fontName='Helvetica',
    fontSize=8,
    leading=10,
    textColor=GUNMETAL,
    alignment=2
)

price_single_style = ParagraphStyle(
    'PriceSingle',
    fontName='Helvetica-Bold',
    fontSize=11,
    leading=13,
    textColor=ELECTRIC_CYAN,
    alignment=2
)

# Column 1: Burgers
burgers_data = [
    [Paragraph("<b>★ SMASH BURGERS</b>", cat_header_style), Paragraph("<font color='#16CFF2'><b>MEAL</b></font> | SANDWICH", price_sand_style)],
    [
        Paragraph("<b>CLASSIC SINGLE SMASH (75g)</b><br/><font size=7.5 color='#B9BEC0'>Beef patty, American cheese, house smash sauce, relish, grilled onion</font>", item_desc_style),
        Paragraph("<b>46 QAR</b><br/><font size=7 color='#858B8D'>Sand: 32 QAR</font>", price_meal_style)
    ],
    [
        Paragraph("<b>CLASSIC DOUBLE SMASH (HERO 150g)</b> [BESTSELLER]<br/><font size=7.5 color='#B9BEC0'>Twin patties, double cheese, smash sauce, relish, caramelized onion</font>", item_desc_style),
        Paragraph("<b>54 QAR</b><br/><font size=7 color='#858B8D'>Sand: 40 QAR</font>", price_meal_style)
    ],
    [
        Paragraph("<b>TRUFFLE MUSHROOM SMASH</b> [GOURMET HERO]<br/><font size=7.5 color='#B9BEC0'>Twin patties, chestnut Duxelles, sautéed mushrooms, Kaşar, Truffle Mayo</font>", item_desc_style),
        Paragraph("<b>62 QAR</b><br/><font size=7 color='#858B8D'>Sand: 48 QAR</font>", price_meal_style)
    ],
    [
        Paragraph("<b>SMOKY CHEDDAR & CRISPY ONION</b><br/><font size=7.5 color='#B9BEC0'>Twin patties, warm cheddar sauce, caramelized onions, crispy onions</font>", item_desc_style),
        Paragraph("<b>58 QAR</b><br/><font size=7 color='#858B8D'>Sand: 44 QAR</font>", price_meal_style)
    ],
    [
        Paragraph("<b>PRIME CRISPY CHICKEN (150g)</b><br/><font size=7.5 color='#B9BEC0'>Buttermilk chicken thigh, Gochujang glaze & mayo, purple cabbage slaw</font>", item_desc_style),
        Paragraph("<b>52 QAR</b><br/><font size=7 color='#858B8D'>Sand: 38 QAR</font>", price_meal_style)
    ]
]
t_burgers = Table(burgers_data, colWidths=[90*mm, 35*mm])
t_burgers.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,-1), PANEL_BG),
    ('BOX', (0,0), (-1,-1), 1, LINE_COLOR),
    ('INNERGRID', (0,0), (-1,-1), 0.5, LINE_COLOR),
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ('BOTTOMPADDING', (0,0), (-1,-1), 6),
    ('TOPPADDING', (0,0), (-1,-1), 6),
    ('LEFTPADDING', (0,0), (-1,-1), 8),
    ('RIGHTPADDING', (0,0), (-1,-1), 8),
]))

# Column 2: Sides
sides_data = [
    [Paragraph("<b>★ SIGNATURE SIDES</b>", cat_header_style), Paragraph("PRICE", price_sand_style)],
    [
        Paragraph("<b>SEASONED CRINKLE FRIES (180g)</b><br/><font size=7.5 color='#B9BEC0'>Crispy golden crinkle fries tossed in signature seasoned salt</font>", item_desc_style),
        Paragraph("<b>24 QAR</b>", price_single_style)
    ],
    [
        Paragraph("<b>SMASH BROS DIRTY LOADED FRIES</b> [HERO]<br/><font size=7.5 color='#B9BEC0'>Fries, chopped smash beef, warm cheddar sauce, smash sauce, jalapeños</font>", item_desc_style),
        Paragraph("<b>28 QAR</b>", price_single_style)
    ],
    [
        Paragraph("<b>CRISPY MAC & CHEESE BALLS (4 PCS)</b><br/><font size=7.5 color='#B9BEC0'>Four panko macaroni bites with cheddar & mozzarella mornay + dip</font>", item_desc_style),
        Paragraph("<b>26 QAR</b>", price_single_style)
    ],
    [
        Paragraph("<b>CRISPY BATTERED ONION RINGS (8 PCS)</b><br/><font size=7.5 color='#B9BEC0'>Fresh large onion rings, soda batter, crunchy panko + house dip</font>", item_desc_style),
        Paragraph("<b>14 QAR</b>", price_single_style)
    ],
    [
        Paragraph("<b>★ ULTIMATE TRUFFLE VIP COMBO ★</b><br/><font size=7.5 color='#B9BEC0'>Truffle Smash + Mac & Cheese Balls + Signature Shake</font>", item_desc_style),
        Paragraph("<font color='#16CFF2'><b>78 QAR</b></font>", price_meal_style)
    ]
]
t_sides = Table(sides_data, colWidths=[90*mm, 35*mm])
t_sides.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,-1), PANEL_BG),
    ('BOX', (0,0), (-1,-1), 1, LINE_COLOR),
    ('INNERGRID', (0,0), (-1,-1), 0.5, LINE_COLOR),
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ('BOTTOMPADDING', (0,0), (-1,-1), 6),
    ('TOPPADDING', (0,0), (-1,-1), 6),
    ('LEFTPADDING', (0,0), (-1,-1), 8),
    ('RIGHTPADDING', (0,0), (-1,-1), 8),
]))

# Column 3: Shakes
drinks_data = [
    [Paragraph("<b>★ SHAKES & DRINKS</b>", cat_header_style), Paragraph("PRICE", price_sand_style)],
    [
        Paragraph("<b>BANANA BROWNIE SHAKE (16oz)</b> [SIGNATURE]<br/><font size=7.5 color='#B9BEC0'>Vanilla cream, fresh banana, house-baked dark chocolate brownie chunks</font>", item_desc_style),
        Paragraph("<b>22 QAR</b>", price_single_style)
    ],
    [
        Paragraph("<b>REAL STRAWBERRY SHAKE (16oz)</b><br/><font size=7.5 color='#B9BEC0'>Whole strawberries, reduction marmalade, vanilla ice cream, milk</font>", item_desc_style),
        Paragraph("<b>26 QAR</b>", price_single_style)
    ],
    [
        Paragraph("<b>CLASSIC CHOCOLATE SHAKE (16oz)</b><br/><font size=7.5 color='#B9BEC0'>Belgian chocolate drizzle, chocolate ice cream, fresh whole milk</font>", item_desc_style),
        Paragraph("<b>24 QAR</b>", price_single_style)
    ],
    [
        Paragraph("<b>CITRUS CRAFT LEMONADE (16oz)</b><br/><font size=7.5 color='#B9BEC0'>Fresh squeezed lemon & orange juice with citrus zest reduction, iced</font>", item_desc_style),
        Paragraph("<b>14 QAR</b>", price_single_style)
    ],
    [
        Paragraph("<b>SOFT DRINK CAN (330ml)</b><br/><font size=7.5 color='#B9BEC0'>Coca-Cola, Coke Zero, Sprite, Fanta, Mineral Water</font>", item_desc_style),
        Paragraph("<b>6 QAR</b>", price_single_style)
    ]
]
t_drinks = Table(drinks_data, colWidths=[90*mm, 35*mm])
t_drinks.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,-1), PANEL_BG),
    ('BOX', (0,0), (-1,-1), 1, LINE_COLOR),
    ('INNERGRID', (0,0), (-1,-1), 0.5, LINE_COLOR),
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ('BOTTOMPADDING', (0,0), (-1,-1), 6),
    ('TOPPADDING', (0,0), (-1,-1), 6),
    ('LEFTPADDING', (0,0), (-1,-1), 8),
    ('RIGHTPADDING', (0,0), (-1,-1), 8),
]))

master_menu_table = Table([[t_burgers, t_sides, t_drinks]], colWidths=[130*mm, 130*mm, 130*mm])
master_menu_table.setStyle(TableStyle([
    ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ('LEFTPADDING', (0,0), (-1,-1), 2),
    ('RIGHTPADDING', (0,0), (-1,-1), 2),
]))

logo_img = RLImage("packaging/SmashBros_Official_Horizontal_Logo_Master.png", width=120*mm, height=27.25*mm)

header_data = [
    [
        logo_img,
        Paragraph("★ 100% FRESH CHILLED BEEF • SMASHED TO ORDER ★<br/><font size=8 color='#CBCFCA'>All burgers served on soft toasted potato buns</font>", header_tagline),
        Paragraph("<font color='#16CFF2'><b>QATAR SPORTS CLUB • GATE 4</b></font><br/><font size=8 color='#CBCFCA'>نادي قطر الرياضي — بوابة 4 | Curbside Car Hop</font>", price_meal_style)
    ]
]
t_header = Table(header_data, colWidths=[130*mm, 150*mm, 110*mm])
t_header.setStyle(TableStyle([
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ('LINEBELOW', (0,0), (-1,-1), 2, CORTEN_RUST),
    ('BOTTOMPADDING', (0,0), (-1,-1), 10),
]))

footer_data = [
    [
        Paragraph("<font color='#16CFF2'>⚡</font> Curbside Car Service: Honk or WhatsApp to Order", item_desc_style),
        Paragraph("<font color='#16CFF2'>★ ALL BURGERS AVAILABLE AS A MEAL (+FRIES & DRINK) OR SANDWICH ONLY ★</font>", header_tagline),
        Paragraph("Order on <b>Talabat</b> & <b>Snoonu</b>", price_meal_style)
    ]
]
t_footer = Table(footer_data, colWidths=[130*mm, 160*mm, 100*mm])
t_footer.setStyle(TableStyle([
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ('LINEABOVE', (0,0), (-1,-1), 1, LINE_COLOR),
    ('TOPPADDING', (0,0), (-1,-1), 10),
]))

story = [
    t_header,
    Spacer(1, 12*mm),
    master_menu_table,
    Spacer(1, 10*mm),
    t_footer
]

def draw_bg(canvas_obj, document):
    canvas_obj.saveState()
    canvas_obj.setFillColor(DARK_BG)
    canvas_obj.rect(0, 0, 420*mm, 297*mm, fill=1, stroke=0)
    canvas_obj.setStrokeColor(ELECTRIC_CYAN)
    canvas_obj.setLineWidth(1*mm)
    canvas_obj.rect(5*mm, 5*mm, 410*mm, 287*mm, fill=0, stroke=1)
    canvas_obj.restoreState()

doc.build(story, onFirstPage=draw_bg)
print(f"Updated official PDF: {out_pdf}")
