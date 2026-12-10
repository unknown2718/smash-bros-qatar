cogs_dict = {
    "SB-00": ("The Classic Single Smash (75g)", 7.637, 32, 36),
    "SB-01": ("The Classic Double Smash (Hero 150g)", 12.154, 40, 46),
    "SB-02": ("Truffle Mushroom Smash (Gourmet Hero)", 15.205, 48, 55),
    "SB-03": ("Smoky Cheddar & Crispy Onion", 12.610, 44, 50),
    "SB-04": ("Prime Crispy Chicken (Gochujang Slaw)", 7.580, 38, 44),
    "SB-05": ("Seasoned Crinkle-Cut Fries (180g)", 1.736, 14, 16),
    "SB-06": ("Smash Bros Loaded Dirty Fries", 7.918, 28, 34),
    "SB-07": ("Crispy Mac & Cheese Balls (4 pcs)", 4.731, 22, 26),
    "SB-08": ("Crispy Battered Onion Rings (8 pcs)", 2.204, 18, 22),
    "SB-09": ("Classic Chocolate Milkshake (16oz)", 2.920, 24, 28),
    "SB-10": ("Real Strawberry Milkshake (16oz)", 4.120, 26, 30),
    "SB-11": ("Banana Brownie Blast Shake (16oz)", 3.870, 26, 30),
    "SB-12": ("Fresh Citrus Craft Lemonade (16oz)", 3.100, 14, 16),
    "SB-13": ("Soft Drink Can (330ml)", 2.000, 6, 7),
    "SB-MEAL-00": ("Classic Single Meal (Single + Fries + Drink)", 11.873, 46, 52),
    "SB-MEAL-01": ("Hero Classic Double Meal (Double + Fries + Drink)", 16.390, 54, 62),
    "SB-MEAL-02": ("Truffle Gourmet Meal (Truffle + Fries + Drink)", 19.441, 62, 70),
    "SB-MEAL-03": ("Smoky Cheddar Meal (Cheddar + Fries + Drink)", 16.846, 58, 66),
    "SB-MEAL-04": ("Prime Crispy Chicken Meal (Chicken + Fries + Drink)", 11.816, 52, 60),
    "SB-VIP-01": ("Ultimate Truffle VIP Combo (Truffle + Mac + Shake)", 24.306, 78, 88),
}

header = f"{'Item ID':<12} | {'Item Name':<42} | {'COGS':<7} | {'In-Store':<8} | {'Profit':<8} | {'FC%':<6} | {'Deliv':<6} | {'Net Pay':<7} | {'Net Profit':<10} | {'Net%':<6}"
print(header)
print('-'*len(header))

for iid, (name, cogs, p_in, p_del) in cogs_dict.items():
    gp = p_in - cogs
    fc = cogs / p_in * 100
    cut = p_del * 0.22
    payout = p_del - cut
    net_prof = payout - cogs
    net_m = net_prof / p_del * 100
    print(f"{iid:<12} | {name:<42} | {cogs:7.2f} | {p_in:8.2f} | {gp:8.2f} | {fc:5.1f}% | {p_del:6.2f} | {payout:7.2f} | {net_prof:10.2f} | {net_m:5.1f}%")
