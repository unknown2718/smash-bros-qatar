import json
import subprocess

SPREADSHEET_ID = "1mPEyvq9VxJtvFEANPQJdE7T7bOBkcP3Y_2aESJ0f9Rs"
SHEET_NAME = "50k Startup Budget"

# Rows data for '50k Startup Budget'
sheet_data = [
    ["SMASH BROS RESTAURANT (مطعم سماش بروز) - QSC KIOSK", "", "", "", "", "", ""],
    ["Master QAR 50,000 Startup Capital Allocation & Procurement Ledger", "", "", "", "", "", ""],
    ["", "", "", "", "", "", ""],
    ["TOTAL FIXED LOAN", "", "COMMITTED STARTUP CAPEX", "", "LIQUID CASH RESERVE", "", ""],
    ["QAR 50,000", "", "QAR 36,530", "", "QAR 13,470", "", ""],
    ["", "", "", "", "", "", ""],
    ["Category", "Item Description", "Budget (QAR)", "Target Specifications", "Sourcing Location", "Status", "Inspection & Quality Notes"],
    
    # 1. Tenant Buyout (Total: QAR 12,500)
    ["1. Tenant Buyout", "Kitchen Exhaust & Blower Fan", 2500, "3-cylinder high suction rooftop motor + stainless hood", "Kiosk (Lokma Kabab)", "LOCKED", "Pre-approved by Civil Defence. Test suction & 3-phase switch."],
    ["1. Tenant Buyout", "Air Conditioning Units (x3)", 2500, "3-Ton Kitchen AC + Cashier Split AC + Outdoor Desert Cooler", "Kiosk (Lokma Kabab)", "LOCKED", "Turn on all units for 15 min. Verify clean airflow & cooling."],
    ["1. Tenant Buyout", "Stainless Prep Tables (x3)", 2400, "2 large heavy-duty prep tables + 1 smaller aluminum table", "Kiosk (Lokma Kabab)", "LOCKED", "Food-grade stainless steel. Check leg levelers and sturdiness."],
    ["1. Tenant Buyout", "CCTV Surveillance System", 1400, "Complete indoor & outdoor dome/bullet cameras + DVR & screen", "Kiosk (Lokma Kabab)", "LOCKED", "Mandatory for Qatar police/Baladiya licensing. Verify night vision."],
    ["1. Tenant Buyout", "Commercial Sinks (x2)", 1200, "1 large 2-compartment scullery pot sink + 1 staff handwash sink", "Kiosk (Lokma Kabab)", "LOCKED", "Negotiated package rate. Check mixer taps & grease trap connection."],
    ["1. Tenant Buyout", "POS Cashier System", 1000, "Touchscreen POS terminal + thermal receipt printer + cash drawer", "Kiosk (Lokma Kabab)", "LOCKED", "Includes Talabat/Snoonu sound alerts. Ready for menu input."],
    ["1. Tenant Buyout", "Deep Freezers (x2)", 750, "1 large white chest freezer + 1 grey backup freezer", "Kiosk (Lokma Kabab)", "LOCKED", "Negotiated package rate. Check seals & -18C temp for fries."],
    ["1. Tenant Buyout", "Woqod Gas Cylinders (x2)", 500, "2 standard commercial Woqod gas cylinders with regulators", "Kiosk (Lokma Kabab)", "LOCKED", "Negotiated package rate. Connected to kitchen manifold."],
    ["1. Tenant Buyout", "Signage Frame & Cashier Table", 250, "Outdoor iron mounting frame structure + small storage counter", "Kiosk (Lokma Kabab)", "LOCKED", "Negotiated package rate. Heavy iron frame on kiosk facade."],
    ["1. Tenant Buyout", "Beverage Display Fridges (x2)", 0, "2 upright glass-door Pepsi/Cola display chillers", "Beverage Supplier", "FREE", "Free on-loan from beverage company. Transferred to Smash Bros CR."],

    # 2. Façade, Signage & Perimeter (Total: QAR 4,370)
    ["2. Façade & Perimeter", "Contractor Kiosk Signage Box & Paint", 1300, "4.4x1m signage box on kiosk + window framing + dark paint (Shinko wall CANCELED)", "Locked Contractor", "UPDATED", "Shinko 6x6m wall removed (-QAR 2000). Retains front fascia box & paint."],
    ["2. Façade & Perimeter", "Mobile Corten Planter Boxes (x4)", 1320, "4 custom 60cm Corten steel planters on hidden locking casters + fountain grasses", "Industrial Area (St 10/15)", "QSC COMPLIANT", "Replaces solid wall. Approved as mobile landscaping. 100% CCTV sightlines."],
    ["2. Façade & Perimeter", "Laser-Cut Logo & Suspended 'SB' Medallion", 1100, "2mm Mild Steel CNC letters + double-sided circular medallion with cyan LED halo", "Industrial Area (St 10/15)", "PROCUREMENT", "Suspended from existing top-right pergola beam. Zero floor obstruction."],
    ["2. Façade & Perimeter", "3-Panel Outdoor Weatherproof Menu Board", 650, "3-Panel exterior commercial Aluminum Composite Panel (ACP) with anti-UV matte finish", "Doha Digital Print", "NEW SPEC", "Full 3-panel menu: Burger Smash, Combos (+10 QAR), Sides & Shakes."],

    # 3. Cooking & Refrigeration (Total: QAR 8,500)
    ["3. Cooking & Refrigeration", "Commercial Gas Flat-Top Griddle", 2000, "900mm width, heavy 16mm-20mm thick steel plate, U-burners", "Souq Haraj / Sana'iya", "SOURCING", "Plate thickness must be 12-16mm min. Check flame evenness across plate."],
    ["3. Cooking & Refrigeration", "3-Door Prep Chiller (with GN Top)", 2500, "Under-counter 3-door refrigerated table with saladette wells", "Souq Haraj / Sana'iya", "SOURCING", "Test 30 mins: temp must reach 2-4C. Check magnetic rubber door seals."],
    ["3. Cooking & Refrigeration", "Double Gas Deep Fryer", 1500, "2-tank (2x10L or 2x12L) stainless steel commercial gas fryer", "Souq Haraj / Sana'iya", "SOURCING", "Fill with water to check tank weld seams for pinhole leaks. Test thermostat."],
    ["3. Cooking & Refrigeration", "2-Door Work Chiller / Table", 1500, "Stainless steel under-counter reach-in chiller for buns & prep", "Souq Haraj / Sana'iya", "SOURCING", "Secondary backup chilling. Verify compressor sound & clean condenser fins."],
    ["3. Cooking & Refrigeration", "Heavy-Duty Storage Shelving (x2)", 1000, "Chrome/epoxy wire shelving units (4 tiers each) for dry store", "Industrial Area / Najma", "SOURCING", "Food-grade wire shelving off-floor per Baladiya hygiene regulations."],

    # 4. Smallwares & Seating (Total: QAR 3,560)
    ["4. Smallwares & Seating", "Smash Tools & Kitchen Smallwares", 1500, "2 cast smashers, spatulas, scraper, squeeze bottles, GN pans, timers", "Wholesale F&B Supply", "SOURCING", "Heavyweight stainless smashers with flat base (no lip) for crisp edge."],
    ["4. Smallwares & Seating", "Mobile Drum Tables & Tolix Stools", 2060, "4 mobile drum tables (butcher block tops + locking casters) + 12 stackable Tolix stools", "Industrial Area / Najma", "RAPID CLEAR", "4 drums on wheels roll back in 60s. Stools stack 8-high for matchday rush."],

    # 5. Permits & Opening Stock (Total: QAR 7,600)
    ["5. Permits & Opening Stock", "Baladiya Signage License & Health Cards", 1800, "Commercial signage municipal permit fee + staff medical certificates", "Baladiya / Medical Comm.", "MANDATORY", "Submit sign vector drawings to Baladiya. Staff health food handling cards."],
    ["5. Permits & Opening Stock", "Opening Food & Gable Box Inventory", 5800, "2,500 All-in-One Gable Boxes, greaseproof wraps, beef, buns, cheese, fries", "Hotpack / Wholesale Food", "OPENING STOCK", "Gable boxes save QAR 0.56/meal. QAR 0 tooling fee at Hotpack Doha."],

    # Row 31: Total Row
    ["TOTAL COMMITTED STARTUP CAPEX", "", "=SUM(C8:C30)", "73.1% of Loan", "", "UPDATED CAPEX", "Leaves QAR 13,470 Liquid Cash Safety Buffer (26.9%)"]
]

batch_payload = [
    {
        "op": "clear",
        "range": f"'{SHEET_NAME}'!A1:G40"
    },
    {
        "op": "write",
        "range": f"'{SHEET_NAME}'!A1",
        "data": sheet_data
    }
]

with open('sync_budget_payload.json', 'w', encoding='utf-8') as f:
    json.dump(batch_payload, f, ensure_ascii=False, indent=2)

print(f"Generated sync_budget_payload.json with {len(sheet_data)} rows.")
