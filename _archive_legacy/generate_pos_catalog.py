import csv
import os

os.makedirs("Automation", exist_ok=True)

# Complete POS Menu Catalog with In-Store, Delivery, Modifiers, and Costings
pos_catalog = [
    # Headers for Cloud POS / Foodics Import
    [
        "Category", "SKU", "Item Name (EN)", "Item Name (AR)", "In-Store Price (QAR)", 
        "Delivery Price (QAR)", "Cost (COGS QAR)", "Tax %", "Kitchen Station", 
        "Description", "Available Modifiers"
    ],
    # Smash Burgers (Solo)
    [
        "Smash Burgers", "SB-00", "The Classic Single Smash (75g)", "كلاسيك سنجل سماش", 32.00, 
        36.00, 7.64, 0.0, "Grill Station", 
        "Fresh 75g Angus beef patty, toasted Martin's potato bun, melted American cheese, house sauce, pickles.",
        "Add Patty (+8 QAR); Add Cheese (+4 QAR); Extra Sauce (+3 QAR); Add Jalapenos (+2 QAR); Lettuce Wrap (Free)"
    ],
    [
        "Smash Burgers", "SB-01", "The Classic Double Smash (Hero 150g)", "كلاسيك دبل سماش هيرو", 40.00, 
        46.00, 12.15, 0.0, "Grill Station", 
        "Double 75g fresh Angus beef patties (150g), double American cheese, Martin's potato bun, house sauce, pickles.",
        "Add Patty (+8 QAR); Add Cheese (+4 QAR); Extra Sauce (+3 QAR); Add Jalapenos (+2 QAR); Add Beef Bacon (+5 QAR)"
    ],
    [
        "Smash Burgers", "SB-02", "Truffle Mushroom Smash (150g)", "ترافل مشروم سماش", 48.00, 
        55.00, 15.21, 0.0, "Grill Station", 
        "Double Angus patties, Swiss/Kaşar melt, slow-cooked chestnut mushroom Duxelles, black truffle mayo.",
        "Add Patty (+8 QAR); Extra Truffle Mayo (+5 QAR); Extra Mushrooms (+5 QAR)"
    ],
    [
        "Smash Burgers", "SB-03", "Smoky Cheddar & Crispy Onion (150g)", "سموكي شيدر آند كريسبي أونيون", 44.00, 
        50.00, 12.61, 0.0, "Grill Station", 
        "Double Angus patties, double American cheese, warm cheddar cheese sauce, crispy fried onion strings, smoky glaze.",
        "Add Patty (+8 QAR); Add Cheese (+4 QAR); Add Beef Bacon (+5 QAR); Extra Crispy Onions (+3 QAR)"
    ],
    [
        "Smash Burgers", "SB-04", "Prime Crispy Chicken (Gochujang Slaw)", "برايم كريسبي تشيكن ساندو", 38.00, 
        44.00, 7.58, 0.0, "Fryer Station", 
        "Fresh buttermilk brined chicken thigh fillet, gochujang chili glaze, fresh Asian slaw, potato bun.",
        "Extra Slaw (+3 QAR); Extra Gochujang Mayo (+3 QAR); Add Cheese Slice (+4 QAR)"
    ],
    # Gable Box Meals (+QAR 14 combo upgrade)
    [
        "Gable Box Meals", "SB-MEAL-00", "Classic Single Meal Box", "وجبة كلاسيك سنجل", 46.00, 
        52.00, 11.87, 0.0, "Assembly / Pass", 
        "Single Smash Burger served with Seasoned Crinkle-Cut Fries and Cold Beverage in bespoke Gable Box.",
        "Upgrade to Dirty Fries (+14 QAR); Upgrade to Shake (+14 QAR); Soft Drink Choice (Pepsi, 7Up, Diet, Water)"
    ],
    [
        "Gable Box Meals", "SB-MEAL-01", "Hero Classic Double Meal Box", "وجبة دبل سماش هيرو بوكس", 54.00, 
        62.00, 16.39, 0.0, "Assembly / Pass", 
        "Double Smash Burger (150g) served with Crinkle-Cut Fries and Cold Beverage in bespoke Gable Box.",
        "Upgrade to Dirty Fries (+14 QAR); Upgrade to Shake (+14 QAR); Soft Drink Choice (Pepsi, 7Up, Diet, Water)"
    ],
    [
        "Gable Box Meals", "SB-MEAL-02", "Truffle Gourmet Meal Box", "وجبة ترافل جورميه بوكس", 62.00, 
        70.00, 19.44, 0.0, "Assembly / Pass", 
        "Truffle Mushroom Smash served with Crinkle-Cut Fries and Cold Beverage in bespoke Gable Box.",
        "Upgrade to Dirty Fries (+14 QAR); Upgrade to Shake (+14 QAR); Soft Drink Choice (Pepsi, 7Up, Diet, Water)"
    ],
    [
        "Gable Box Meals", "SB-MEAL-03", "Smoky Cheddar Meal Box", "وجبة سموكي شيدر بوكس", 58.00, 
        66.00, 16.85, 0.0, "Assembly / Pass", 
        "Smoky Cheddar & Onion Smash served with Crinkle-Cut Fries and Cold Beverage in bespoke Gable Box.",
        "Upgrade to Dirty Fries (+14 QAR); Upgrade to Shake (+14 QAR); Soft Drink Choice (Pepsi, 7Up, Diet, Water)"
    ],
    [
        "Gable Box Meals", "SB-MEAL-04", "Prime Crispy Chicken Meal Box", "وجبة برايم كريسبي تشيكن بوكس", 52.00, 
        60.00, 11.82, 0.0, "Assembly / Pass", 
        "Crispy Chicken Sando served with Crinkle-Cut Fries and Cold Beverage in bespoke Gable Box.",
        "Upgrade to Dirty Fries (+14 QAR); Upgrade to Shake (+14 QAR); Soft Drink Choice (Pepsi, 7Up, Diet, Water)"
    ],
    [
        "Gable Box Meals", "SB-VIP-01", "Ultimate Truffle VIP Combo", "ترافل في آي بي كومبو الفاخر", 78.00, 
        88.00, 24.31, 0.0, "Assembly / Pass", 
        "Truffle Mushroom Smash + Crispy Mac & Cheese Balls (4 pcs) + 16oz Handspun Milkshake in VIP Master Box.",
        "Shake Choice (Chocolate, Strawberry, Brownie Blast); Extra Truffle Dip (+5 QAR)"
    ],
    # Sides & Bites
    [
        "Sides & Bites", "SB-05", "Seasoned Crinkle-Cut Fries (180g)", "بطاطس كرينكل مبهرة", 14.00, 
        16.00, 1.74, 0.0, "Fryer Station", 
        "Golden crispy crinkle-cut fries tossed with house sea salt & spice blend.",
        "Cajun Spice (Free); Add Cheddar Dip (+4 QAR); Add House Sauce (+3 QAR)"
    ],
    [
        "Sides & Bites", "SB-06", "Smash Bros Loaded Dirty Fries", "ديرتي فرايز لوديد سماش", 28.00, 
        34.00, 7.92, 0.0, "Fryer Station", 
        "Crinkle fries topped with freshly seared Angus beef, warm cheddar cheese sauce, pickled jalapeños, house sauce.",
        "Extra Ground Beef (+6 QAR); Extra Cheddar Sauce (+4 QAR); Extra Jalapenos (+2 QAR)"
    ],
    [
        "Sides & Bites", "SB-07", "Crispy Mac & Cheese Balls (4 pcs)", "كرات ماك آند تشيز المقرمشة", 22.00, 
        26.00, 4.73, 0.0, "Fryer Station", 
        "Four golden panko-crusted balls filled with creamy aged cheddar macaroni, served with spicy dip.",
        "Extra House Dip (+3 QAR); Extra Gochujang Dip (+3 QAR)"
    ],
    [
        "Sides & Bites", "SB-08", "Crispy Battered Onion Rings (8 pcs)", "حلقات بصل مقرمشة", 18.00, 
        22.00, 2.20, 0.0, "Fryer Station", 
        "Eight crispy battered whole onion rings served with smoky signature sauce.",
        "Extra Smoky Sauce (+3 QAR)"
    ],
    # Handspun Shakes & Craft Drinks
    [
        "Shakes & Drinks", "SB-09", "Classic Chocolate Milkshake (16oz)", "ميلك شيك شوكولاتة كلاسيك", 24.00, 
        28.00, 2.92, 0.0, "Drink Station", 
        "Handspun real dairy vanilla ice cream, Belgian chocolate syrup, whipped cream, cocoa dust.",
        "Extra Whipped Cream (+2 QAR); Extra Chocolate Drizzle (+2 QAR)"
    ],
    [
        "Shakes & Drinks", "SB-10", "Real Strawberry Milkshake (16oz)", "ميلك شيك فراولة طبيعية", 26.00, 
        30.00, 4.12, 0.0, "Drink Station", 
        "Handspun dairy ice cream blended with natural strawberry puree and whole strawberry pieces.",
        "Extra Whipped Cream (+2 QAR)"
    ],
    [
        "Shakes & Drinks", "SB-11", "Banana Brownie Blast Shake (16oz)", "ميلك شيك بنانا براوني بلاست", 26.00, 
        30.00, 3.87, 0.0, "Drink Station", 
        "Vanilla ice cream, fresh ripe banana puree, baked chocolate fudge brownie chunks, whipped cream.",
        "Extra Brownie Chunks (+4 QAR)"
    ],
    [
        "Shakes & Drinks", "SB-12", "Fresh Citrus Craft Lemonade (16oz)", "ليموناضة حمضيات يدوية", 14.00, 
        16.00, 3.10, 0.0, "Drink Station", 
        "Freshly squeezed lemons, crushed mint leaves, cane sugar, sparkling soda over crushed ice.",
        "Add Passion Fruit (+3 QAR); Extra Mint (Free)"
    ],
    [
        "Shakes & Drinks", "SB-13", "Cold Soft Drink Can (330ml)", "مشروب غازي كان", 6.00, 
        7.00, 2.00, 0.0, "Drink Station", 
        "Chilled 330ml beverage can: Pepsi, Diet Pepsi, 7Up, Mirinda, or Arwa Mineral Water.",
        "Flavor Choice: Pepsi, Diet Pepsi, 7Up, Mirinda, Water"
    ]
]

out_csv = os.path.join("Automation", "foodics_menu_catalog_import.csv")
with open(out_csv, "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    for row in pos_catalog:
        writer.writerow(row)

print(f"Generated {out_csv} successfully with {len(pos_catalog)-1} catalog items.")
