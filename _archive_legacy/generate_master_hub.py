import os

html_code = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Smash Bros Restaurant — Master Operations Hub & Executive Dashboard</title>
<script src="https://cdn.tailwindcss.com"></script>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet">
<style>
  :root {
    --corten-rust: #A84A28;
    --corten-glow: #D95D30;
    --slate-cyan: #3B6D81;
    --deep-charcoal: #131415;
    --bg-dark: #0D0F12;
    --card-dark: #181B20;
    --card-border: #282D37;
    --raw-steel: #CBCFCA;
    --crisp-white: #F6F5F2;
  }
  body {
    font-family: 'Plus Jakarta Sans', sans-serif;
    background-color: var(--bg-dark);
    color: var(--crisp-white);
  }
  .font-mono { font-family: 'JetBrains Mono', monospace; }
  .slate-card {
    background-color: var(--card-dark);
    border: 1px solid var(--card-border);
  }
  .tab-btn.active {
    background-color: var(--corten-rust);
    color: #FFFFFF;
    border-color: var(--corten-glow);
  }
  .tab-btn:hover:not(.active) {
    background-color: #242933;
    color: #FFFFFF;
  }
  .badge-locked { background-color: rgba(59, 109, 129, 0.2); color: #67B2D6; border: 1px solid rgba(59, 109, 129, 0.4); }
  .badge-updated { background-color: rgba(168, 74, 40, 0.2); color: #F87171; border: 1px solid rgba(168, 74, 40, 0.4); }
  .badge-perfect { background-color: rgba(16, 185, 129, 0.2); color: #34D399; border: 1px solid rgba(16, 185, 129, 0.4); }
</style>
</head>
<body class="min-h-screen flex flex-col">

<!-- Top Master Navigation Bar -->
<header class="border-b border-[#282D37] bg-[#13151A]/90 backdrop-blur sticky top-0 z-50 px-6 py-4">
  <div class="max-w-7xl mx-auto flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
    <div class="flex items-center space-x-4">
      <div class="w-12 h-12 rounded-xl bg-gradient-to-br from-[#A84A28] to-[#131415] border-2 border-[#3B6D81] flex items-center justify-center font-extrabold text-xl text-white shadow-lg shadow-[#A84A28]/20">
        SB
      </div>
      <div>
        <div class="flex items-center space-x-2">
          <span class="text-xs px-2 py-0.5 rounded font-bold bg-[#A84A28] text-white tracking-wider">OFFICIAL MASTER HUB</span>
          <span class="text-xs text-slate-400 font-mono">QSC GATE 4 • DAFNA</span>
        </div>
        <h1 class="text-xl font-extrabold text-white tracking-tight">SMASH BROS RESTAURANT <span class="text-[#3B6D81] font-arabic font-normal">(مطعم سماش بروز)</span></h1>
      </div>
    </div>

    <!-- Quick External Action Buttons -->
    <div class="flex items-center space-x-3">
      <a href="https://docs.google.com/spreadsheets/d/1mPEyvq9VxJtvFEANPQJdE7T7bOBkcP3Y_2aESJ0f9Rs/edit#gid=0" target="_blank" class="px-4 py-2 rounded-lg bg-[#1B365D] hover:bg-[#23487A] text-white text-xs font-bold transition flex items-center space-x-2 shadow-md">
        <span>📊</span>
        <span>Open Live Google Sheet</span>
      </a>
      <a href="menue/SmashBros_Storefront_Menu_A3_Print.pdf" target="_blank" class="px-4 py-2 rounded-lg bg-[#282D37] hover:bg-[#343B48] text-white text-xs font-bold transition flex items-center space-x-2">
        <span>📄</span>
        <span>Print Menu (A3 PDF)</span>
      </a>
    </div>
  </div>
</header>

<!-- Main Container -->
<main class="flex-1 max-w-7xl mx-auto w-full p-6 space-y-6">

  <!-- Executive Financial KPI Strip -->
  <section class="grid grid-cols-2 md:grid-cols-6 gap-3">
    <div class="slate-card p-4 rounded-xl border-l-4 border-slate-500">
      <div class="text-[11px] text-slate-400 font-bold uppercase tracking-wider">Total Fixed Loan</div>
      <div class="text-xl font-extrabold text-white font-mono mt-1">QAR 50,000</div>
      <div class="text-[11px] text-slate-400 mt-0.5">Fixed facility ceiling</div>
    </div>
    <div class="slate-card p-4 rounded-xl border-l-4 border-[#3B6D81]">
      <div class="text-[11px] text-slate-400 font-bold uppercase tracking-wider">Committed CAPEX</div>
      <div class="text-xl font-extrabold text-[#67B2D6] font-mono mt-1">QAR 36,530</div>
      <div class="text-[11px] text-slate-400 mt-0.5">73.1% (Buyout 12.5k)</div>
    </div>
    <div class="slate-card p-4 rounded-xl border-l-4 border-emerald-500">
      <div class="text-[11px] text-slate-400 font-bold uppercase tracking-wider">Day 1 Cash Safety</div>
      <div class="text-xl font-extrabold text-emerald-400 font-mono mt-1">QAR 13,470</div>
      <div class="text-[11px] text-emerald-500/80 font-bold mt-0.5">26.9% Liquid buffer</div>
    </div>
    <div class="slate-card p-4 rounded-xl border-l-4 border-[#A84A28]">
      <div class="text-[11px] text-slate-400 font-bold uppercase tracking-wider">True Monthly OPEX</div>
      <div class="text-xl font-extrabold text-[#F87171] font-mono mt-1">QAR 22,700</div>
      <div class="text-[11px] text-slate-400 mt-0.5">Rent + Loan + Salaries + Ads</div>
    </div>
    <div class="slate-card p-4 rounded-xl border-l-4 border-amber-500">
      <div class="text-[11px] text-slate-400 font-bold uppercase tracking-wider">True Breakeven</div>
      <div class="text-xl font-extrabold text-amber-400 font-mono mt-1">21.7 Meals/Day</div>
      <div class="text-[11px] text-slate-400 mt-0.5">&lt; 2 meals/hr (12h shift)</div>
    </div>
    <div class="slate-card p-4 rounded-xl border-l-4 border-purple-500">
      <div class="text-[11px] text-slate-400 font-bold uppercase tracking-wider">Matchday Surge Profit</div>
      <div class="text-xl font-extrabold text-purple-400 font-mono mt-1">+QAR 5,218</div>
      <div class="text-[11px] text-purple-300 font-bold mt-0.5">In a single 4-hr match!</div>
    </div>
  </section>

  <!-- Interactive Module Selector (Tabs) -->
  <nav class="flex flex-wrap gap-2 border-b border-[#282D37] pb-3">
    <button onclick="switchTab('tab-guide')" id="btn-tab-guide" class="tab-btn active px-4 py-2 rounded-lg text-xs font-bold transition flex items-center space-x-2 border border-transparent">
      <span>📖</span>
      <span>1. How To Run Smash Bros (Owner's Guide)</span>
    </button>
    <button onclick="switchTab('tab-budget')" id="btn-tab-budget" class="tab-btn px-4 py-2 rounded-lg text-xs font-bold transition flex items-center space-x-2 border border-transparent">
      <span>💰</span>
      <span>2. 50k Startup CAPEX (23 Items)</span>
    </button>
    <button onclick="switchTab('tab-menu')" id="btn-tab-menu" class="tab-btn px-4 py-2 rounded-lg text-xs font-bold transition flex items-center space-x-2 border border-transparent">
      <span>🍔</span>
      <span>3. High-End Menu & Margins</span>
    </button>
    <button onclick="switchTab('tab-inventory')" id="btn-tab-inventory" class="tab-btn px-4 py-2 rounded-lg text-xs font-bold transition flex items-center space-x-2 border border-transparent">
      <span>📦</span>
      <span>4. Inventory Par-Levels & Schedule</span>
    </button>
    <button onclick="switchTab('tab-calc')" id="btn-tab-calc" class="tab-btn px-4 py-2 rounded-lg text-xs font-bold transition flex items-center space-x-2 border border-transparent">
      <span>🧮</span>
      <span>5. Live Profit & Variance Calculator</span>
    </button>
    <button onclick="switchTab('tab-assets')" id="btn-tab-assets" class="tab-btn px-4 py-2 rounded-lg text-xs font-bold transition flex items-center space-x-2 border border-transparent">
      <span>🖼️</span>
      <span>6. Visual Brand & Space Gallery</span>
    </button>
  </nav>

  <!-- TAB 1: OWNER'S OPERATIONAL GUIDE -->
  <section id="tab-guide" class="space-y-6">
    <div class="slate-card p-6 rounded-2xl border-l-4 border-[#A84A28]">
      <h2 class="text-lg font-bold text-white flex items-center space-x-2">
        <span>🎯</span>
        <span>The Owner's Operational Blueprint: How You Run Smash Bros</span>
      </h2>
      <p class="text-xs text-slate-300 mt-2 leading-relaxed">
        Everything you have in this workspace is organized into <strong>4 distinct real-world phases</strong>. You and your brother do not need to juggle dozens of files—simply follow this sequence:
      </p>

      <div class="grid grid-cols-1 md:grid-cols-4 gap-4 mt-6">
        <!-- Step 1 -->
        <div class="bg-[#111317] p-4 rounded-xl border border-[#282D37] space-y-2">
          <div class="w-7 h-7 rounded-full bg-[#3B6D81] text-white flex items-center justify-center font-bold text-xs">1</div>
          <h3 class="text-sm font-bold text-white">Setup & Buyout</h3>
          <p class="text-[11px] text-slate-400 leading-relaxed">
            Execute the <strong>QAR 12,500</strong> tenant buyout for Lokma Kabab's hood, ACs, sinks, POS, and prep tables. Keep <strong>QAR 13,470</strong> in pure liquid bank cash.
          </p>
          <div class="text-[11px] font-mono text-[#67B2D6]">Use: Tab 2 (CAPEX Budget)</div>
        </div>

        <!-- Step 2 -->
        <div class="bg-[#111317] p-4 rounded-xl border border-[#282D37] space-y-2">
          <div class="w-7 h-7 rounded-full bg-[#A84A28] text-white flex items-center justify-center font-bold text-xs">2</div>
          <h3 class="text-sm font-bold text-white">Patio & Print Setup</h3>
          <p class="text-[11px] text-slate-400 leading-relaxed">
            Follow the QSC compliant design: 4 mobile drum tables + 4 Corten planters on locking wheels. Send the 3-panel ACP menu file to the print shop.
          </p>
          <div class="text-[11px] font-mono text-[#F87171]">Use: Tab 6 (Visual Gallery)</div>
        </div>

        <!-- Step 3 -->
        <div class="bg-[#111317] p-4 rounded-xl border border-[#282D37] space-y-2">
          <div class="w-7 h-7 rounded-full bg-emerald-700 text-white flex items-center justify-center font-bold text-xs">3</div>
          <h3 class="text-sm font-bold text-white">Day-to-Day Operations</h3>
          <p class="text-[11px] text-slate-400 leading-relaxed">
            <strong>Morning (11:00 AM):</strong> Check meat & bun par-levels. Order on schedule.<br>
            <strong>Night (12:00 AM):</strong> Run POS sales through the Variance Reporter to prevent food theft/waste.
          </p>
          <div class="text-[11px] font-mono text-emerald-400">Use: Tab 4 & Tab 5</div>
        </div>

        <!-- Step 4 -->
        <div class="bg-[#111317] p-4 rounded-xl border border-[#282D37] space-y-2">
          <div class="w-7 h-7 rounded-full bg-purple-700 text-white flex items-center justify-center font-bold text-xs">4</div>
          <h3 class="text-sm font-bold text-white">Matchday Cash Surge</h3>
          <p class="text-[11px] text-slate-400 leading-relaxed">
            Activate the 3-item express menu during stadium matches. Deploy curbside car ordering for fans stuck in Gate 4 exit traffic.
          </p>
          <div class="text-[11px] font-mono text-purple-400">Use: Marketing Playbook</div>
        </div>
      </div>
    </div>

    <!-- Daily Routine Cards -->
    <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
      <div class="slate-card p-5 rounded-2xl space-y-3">
        <h3 class="text-sm font-bold text-white flex items-center space-x-2">
          <span>🌅</span>
          <span>Morning Shift Checklist (Brother & Lead Cook • 11:00 AM)</span>
        </h3>
        <ul class="text-xs text-slate-300 space-y-2 list-disc list-inside">
          <li><strong>Turn On Exhaust & Fryer:</strong> Test hood suction; set commercial fryer to 175°C.</li>
          <li><strong>Check Chiller Temps:</strong> Must be 2°C to 4°C; write readings in the Food Safety Log.</li>
          <li><strong>Patty Portioning Calibration:</strong> Weigh 5 random raw beef balls on the digital gram scale (strict 75g ±2g tolerance).</li>
          <li><strong>Sauce & Duxelles Batching:</strong> Top up squeeze bottles for House Smash Sauce and Truffle Mayo.</li>
          <li><strong>Bun Stocking:</strong> Transfer 48 Martin's potato buns from dry storage to the bun warming drawer.</li>
        </ul>
      </div>

      <div class="slate-card p-5 rounded-2xl space-y-3">
        <h3 class="text-sm font-bold text-white flex items-center space-x-2">
          <span>🌙</span>
          <span>Closing Routine & Daily Audit (Owner • 12:00 AM)</span>
        </h3>
        <ul class="text-xs text-slate-300 space-y-2 list-disc list-inside">
          <li><strong>Export POS Sales:</strong> Download daily sales summary CSV from the POS terminal.</li>
          <li><strong>Count Critical Raw Inventory:</strong> Count leftover beef balls, buns, cheese slices, and fries bags.</li>
          <li><strong>Run the Automation Variance Tool:</strong> Execute <code class="text-[#3B6D81] font-mono">daily_sales_and_variance_reporter.py</code> to see actual vs theoretical food cost.</li>
          <li><strong>Filter Fryer Oil:</strong> Run hot oil through the crumb filter cone; check TPM % (< 24%).</li>
          <li><strong>Lock & Secure Patio:</strong> Roll mobile drum tables and lock caster wheels under the pergola.</li>
        </ul>
      </div>
    </div>
  </section>

  <!-- TAB 2: 50K STARTUP CAPEX BUDGET -->
  <section id="tab-budget" class="hidden space-y-6">
    <div class="slate-card p-6 rounded-2xl">
      <div class="flex flex-col md:flex-row justify-between items-start md:items-center gap-4 mb-4">
        <div>
          <h2 class="text-lg font-bold text-white">Committed Startup CAPEX (QAR 36,530 Reconciled)</h2>
          <p class="text-xs text-slate-400">All 23 active procurement items across 5 categories, leaving QAR 13,470 liquid safety buffer.</p>
        </div>
        <div class="px-3 py-1.5 rounded-lg bg-emerald-950/60 border border-emerald-500/30 text-emerald-400 text-xs font-mono font-bold">
          Buffer Remaining: QAR 13,470 (26.9%)
        </div>
      </div>

      <div class="overflow-x-auto">
        <table class="w-full text-left text-xs font-mono">
          <thead class="bg-[#20252E] text-slate-300 border-b border-[#2C323F]">
            <tr>
              <th class="p-3">CAT</th>
              <th class="p-3 font-sans">ITEM DESCRIPTION</th>
              <th class="p-3 text-right">BUDGET (QAR)</th>
              <th class="p-3 font-sans">SPECIFICATION & AUDIT NOTES</th>
              <th class="p-3">SOURCING</th>
              <th class="p-3 text-center">STATUS</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-[#282D37]" id="capex-table-body">
            <!-- Dynamically populated or static -->
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <!-- TAB 3: HIGH-END MENU & MARGINS -->
  <section id="tab-menu" class="hidden space-y-6">
    <div class="slate-card p-6 rounded-2xl">
      <div class="flex flex-col md:flex-row justify-between items-start md:items-center gap-4 mb-4">
        <div>
          <h2 class="text-lg font-bold text-white">Gourmet Menu & Channel Margin Matrix (20 SKUs)</h2>
          <p class="text-xs text-slate-400">In-Store (0% commission) vs. Talabat & Snoonu Delivery (22% cut). Food costs locked at ~30%.</p>
        </div>
        <div class="px-3 py-1.5 rounded-lg bg-[#3B6D81]/20 border border-[#3B6D81]/40 text-[#67B2D6] text-xs font-mono font-bold">
          High-End Street Gourmet Tier
        </div>
      </div>

      <div class="overflow-x-auto">
        <table class="w-full text-left text-xs font-mono">
          <thead class="bg-[#20252E] text-slate-300 border-b border-[#2C323F]">
            <tr>
              <th class="p-3">SKU</th>
              <th class="p-3 font-sans">MENU ITEM NAME</th>
              <th class="p-3 text-right">COGS</th>
              <th class="p-3 text-right">IN-STORE</th>
              <th class="p-3 text-right">GROSS PROFIT</th>
              <th class="p-3 text-right">FOOD COST %</th>
              <th class="p-3 text-right">DELIVERY</th>
              <th class="p-3 text-right">NET PAYOUT</th>
              <th class="p-3 text-right">NET PROFIT</th>
              <th class="p-3 text-center">NET MARGIN</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-[#282D37]" id="menu-table-body">
            <!-- Populated via JS -->
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <!-- TAB 4: INVENTORY PAR-LEVELS & SOURCING -->
  <section id="tab-inventory" class="hidden space-y-6">
    <div class="slate-card p-6 rounded-2xl">
      <div class="flex flex-col md:flex-row justify-between items-start md:items-center gap-4 mb-4">
        <div>
          <h2 class="text-lg font-bold text-white">Master Inventory Par-Levels & Supplier Ordering Schedule</h2>
          <p class="text-xs text-slate-400">Normal 45 meals/day baseline vs. Matchday 150+ surge capacity. Sourced from Doha B2B suppliers.</p>
        </div>
        <a href="Inventory_and_Par_Levels.xlsx" download class="px-3 py-1.5 rounded-lg bg-[#282D37] hover:bg-[#343B48] text-white text-xs font-bold transition flex items-center space-x-2">
          <span>📥</span>
          <span>Download Excel Model</span>
        </a>
      </div>

      <div class="overflow-x-auto">
        <table class="w-full text-left text-xs font-mono">
          <thead class="bg-[#20252E] text-slate-300 border-b border-[#2C323F]">
            <tr>
              <th class="p-3">CODE</th>
              <th class="p-3 font-sans">ITEM & SPEC</th>
              <th class="p-3">PACK SIZE</th>
              <th class="p-3 text-center">NORMAL PAR</th>
              <th class="p-3 text-center">MATCHDAY PAR</th>
              <th class="p-3 text-center">TRIGGER</th>
              <th class="p-3">ORDER DAYS</th>
              <th class="p-3 font-sans">STORAGE & SHELF LIFE</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-[#282D37]" id="inventory-table-body">
            <!-- Populated via JS -->
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <!-- TAB 5: LIVE PROFIT & BREAKEVEN CALCULATOR -->
  <section id="tab-calc" class="hidden space-y-6">
    <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
      <div class="slate-card p-6 rounded-2xl space-y-4 md:col-span-1">
        <h2 class="text-base font-bold text-white">Daily Volume Simulator</h2>
        <p class="text-xs text-slate-400">Enter expected daily meals sold to calculate instant revenue, net margins, and profit after all fixed overhead.</p>

        <div class="space-y-3 text-xs">
          <div>
            <label class="block text-slate-300 font-semibold mb-1">In-Store Meals Sold (0% fee):</label>
            <input type="number" id="calc-instore-meals" value="25" oninput="calculateProfit()" class="w-full bg-[#111317] border border-[#282D37] rounded-lg p-2.5 text-white font-mono text-sm focus:border-[#3B6D81] outline-none">
          </div>
          <div>
            <label class="block text-slate-300 font-semibold mb-1">Talabat/Delivery Meals (22% cut):</label>
            <input type="number" id="calc-deliv-meals" value="20" oninput="calculateProfit()" class="w-full bg-[#111317] border border-[#282D37] rounded-lg p-2.5 text-white font-mono text-sm focus:border-[#3B6D81] outline-none">
          </div>
          <div>
            <label class="block text-slate-300 font-semibold mb-1">Matchday Extra Surge Meals:</label>
            <input type="number" id="calc-surge-meals" value="0" oninput="calculateProfit()" class="w-full bg-[#111317] border border-[#282D37] rounded-lg p-2.5 text-white font-mono text-sm focus:border-[#3B6D81] outline-none">
          </div>
        </div>

        <div class="pt-3 border-t border-[#282D37] text-[11px] text-slate-400">
          Fixed Daily Overhead factor: <strong>QAR 756.67 / day</strong> (Rent QAR 10k + Loan QAR 2.3k + Salaries QAR 8k + Ads QAR 1.7k + POS QAR 700).
        </div>
      </div>

      <!-- Result Card -->
      <div class="slate-card p-6 rounded-2xl space-y-4 md:col-span-2 flex flex-col justify-between">
        <div>
          <h2 class="text-base font-bold text-white mb-4">Calculated Daily & Monthly P&L</h2>
          <div class="grid grid-cols-2 sm:grid-cols-3 gap-4">
            <div class="bg-[#111317] p-3 rounded-xl border border-[#282D37]">
              <div class="text-[11px] text-slate-400 font-semibold">Total Meals Sold</div>
              <div class="text-xl font-extrabold text-white font-mono mt-1" id="res-total-meals">45</div>
            </div>
            <div class="bg-[#111317] p-3 rounded-xl border border-[#282D37]">
              <div class="text-[11px] text-slate-400 font-semibold">Gross Daily Sales</div>
              <div class="text-xl font-extrabold text-white font-mono mt-1" id="res-gross-sales">QAR 2,590.00</div>
            </div>
            <div class="bg-[#111317] p-3 rounded-xl border border-[#282D37]">
              <div class="text-[11px] text-slate-400 font-semibold">Net Payout to Bank</div>
              <div class="text-xl font-extrabold text-[#67B2D6] font-mono mt-1" id="res-net-sales">QAR 2,317.20</div>
            </div>
            <div class="bg-[#111317] p-3 rounded-xl border border-[#282D37]">
              <div class="text-[11px] text-slate-400 font-semibold">Food Cost (COGS)</div>
              <div class="text-xl font-extrabold text-slate-300 font-mono mt-1" id="res-food-cost">QAR 737.55 (28.5%)</div>
            </div>
            <div class="bg-[#111317] p-3 rounded-xl border border-[#282D37]">
              <div class="text-[11px] text-slate-400 font-semibold">Daily Overhead (OPEX)</div>
              <div class="text-xl font-extrabold text-slate-400 font-mono mt-1">QAR 756.67</div>
            </div>
            <div class="bg-[#111317] p-3 rounded-xl border-2 border-emerald-500/40">
              <div class="text-[11px] text-emerald-400 font-bold uppercase">Net Profit (Daily)</div>
              <div class="text-xl font-extrabold text-emerald-400 font-mono mt-1" id="res-net-profit">+QAR 822.98</div>
            </div>
          </div>
        </div>

        <div class="p-4 rounded-xl bg-gradient-to-r from-emerald-950/40 to-slate-900 border border-emerald-500/30 flex justify-between items-center">
          <div>
            <div class="text-xs text-emerald-400 font-bold">PROJECTED MONTHLY CASH PROFIT (After all salaries & rent)</div>
            <div class="text-2xl font-black text-white font-mono mt-0.5" id="res-monthly-profit">+QAR 24,689 / month</div>
          </div>
          <div class="text-right text-xs text-slate-400">
            Breakeven Status:<br>
            <span class="text-emerald-400 font-bold font-mono" id="res-be-status">Covered by 207%</span>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- TAB 6: VISUAL GALLERY & ASSET LAUNCHER -->
  <section id="tab-assets" class="hidden space-y-6">
    <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
      
      <!-- Card 1: 3-Panel Menu Board -->
      <div class="slate-card p-5 rounded-2xl space-y-3">
        <div class="aspect-video bg-[#111317] rounded-xl overflow-hidden relative border border-[#282D37] flex items-center justify-center">
          <img src="menue/SmashBros_3Panel_Outdoor_Storefront_Menu.jpg" alt="Menu Board" class="w-full h-full object-cover">
        </div>
        <h3 class="text-sm font-bold text-white">3-Panel Outdoor Menu Board</h3>
        <p class="text-xs text-slate-400">Exterior ACP weatherproof board with Burger Smash, Combos (+14 QAR), and Craft Shakes.</p>
        <div class="flex space-x-2 pt-2">
          <a href="menue/SmashBros_Storefront_Menu_A3_Print.pdf" target="_blank" class="px-3 py-1.5 rounded-lg bg-[#3B6D81] text-white text-xs font-bold transition hover:bg-[#4A849C]">Print PDF</a>
          <a href="menue/SmashBros_3Panel_Menu_Board_4K.png" target="_blank" class="px-3 py-1.5 rounded-lg bg-[#282D37] text-white text-xs font-bold transition hover:bg-[#343B48]">View 4K</a>
        </div>
      </div>

      <!-- Card 2: Packaging Gable Box -->
      <div class="slate-card p-5 rounded-2xl space-y-3">
        <div class="aspect-video bg-[#111317] rounded-xl overflow-hidden relative border border-[#282D37] flex items-center justify-center">
          <img src="packaging/SmashBros_Gable_Box_MultiAngle_Render.jpg" alt="Gable Box" class="w-full h-full object-cover">
        </div>
        <h3 class="text-sm font-bold text-white">All-in-One Gable Box Suite</h3>
        <p class="text-xs text-slate-400">Bespoke kraft gable box with internal compartments for burger, fries, and drink.</p>
        <div class="flex space-x-2 pt-2">
          <a href="packaging/SmashBros_Gable_Box_Master_Showcase.png" target="_blank" class="px-3 py-1.5 rounded-lg bg-[#A84A28] text-white text-xs font-bold transition hover:bg-[#C05530]">View Render</a>
          <a href="packaging/SmashBros_Gable_Combo_Box_Specification.md" target="_blank" class="px-3 py-1.5 rounded-lg bg-[#282D37] text-white text-xs font-bold transition hover:bg-[#343B48]">Manufacturer Spec</a>
        </div>
      </div>

      <!-- Card 3: Real Site Patio Redesign -->
      <div class="slate-card p-5 rounded-2xl space-y-3">
        <div class="aspect-video bg-[#111317] rounded-xl overflow-hidden relative border border-[#282D37] flex items-center justify-center">
          <img src="patio/SmashBros_RealSite_Redesign_V2.jpg" alt="Patio Redesign" class="w-full h-full object-cover">
        </div>
        <h3 class="text-sm font-bold text-white">QSC Compliant Patio Layout</h3>
        <p class="text-xs text-slate-400">100% compliant with stadium management: mobile drum tables and planters on wheels for rapid matchday clearance.</p>
        <div class="flex space-x-2 pt-2">
          <a href="patio/SmashBros_RealSite_Redesign_V2.jpg" target="_blank" class="px-3 py-1.5 rounded-lg bg-[#3B6D81] text-white text-xs font-bold transition hover:bg-[#4A849C]">Full Photo</a>
          <a href="patio/SmashBros_Exact_Space_Comparison_Sheet.jpg" target="_blank" class="px-3 py-1.5 rounded-lg bg-[#282D37] text-white text-xs font-bold transition hover:bg-[#343B48]">Compare Sheet</a>
        </div>
      </div>

    </div>
  </section>

</main>

<!-- Footer -->
<footer class="border-t border-[#282D37] bg-[#111317] px-6 py-4 text-center text-xs text-slate-500">
  Smash Bros Restaurant (مطعم سماش بروز) • CR No. 255458 • Qatar Sports Club Gate 4, Dafna, Doha • Consolidated Master Hub V2.0
</footer>

<script>
// Tab Switching Logic
function switchTab(tabId) {
  const tabs = ['tab-guide', 'tab-budget', 'tab-menu', 'tab-inventory', 'tab-calc', 'tab-assets'];
  tabs.forEach(id => {
    const el = document.getElementById(id);
    const btn = document.getElementById('btn-' + id);
    if (id === tabId) {
      el.classList.remove('hidden');
      btn.classList.add('active');
    } else {
      el.classList.add('hidden');
      btn.classList.remove('active');
    }
  });
}

// CAPEX Data
const capexData = [
  ["1. Tenant Buyout", "Kitchen Exhaust & Blower Fan (3-cyl rooftop motor)", 2500, "Civil Defence pre-approved. Test 3-phase switch.", "Lokma Kabab", "LOCKED"],
  ["1. Tenant Buyout", "Air Conditioning Units (x3: 3-Ton + Split + Desert)", 2500, "Turn on all units for 15 min. Verify clean airflow.", "Lokma Kabab", "LOCKED"],
  ["1. Tenant Buyout", "Stainless Steel Prep Tables (x3 tables)", 2400, "Food-grade stainless steel. Check leg levelers.", "Lokma Kabab", "LOCKED"],
  ["1. Tenant Buyout", "CCTV Surveillance System (Cameras + DVR + Screen)", 1400, "Mandatory for Baladiya/Police licensing.", "Lokma Kabab", "LOCKED"],
  ["1. Tenant Buyout", "Commercial Sinks (x2: 2-comp pot sink + handwash)", 1200, "Check mixer taps & grease trap connection.", "Lokma Kabab", "LOCKED"],
  ["1. Tenant Buyout", "Touchscreen POS System + Receipt Printer + Drawer", 1000, "Includes sound alerts for Talabat/Snoonu orders.", "Lokma Kabab", "LOCKED"],
  ["1. Tenant Buyout", "Deep Freezers (x2: white chest + backup)", 750, "Check seals & verify -18°C temp for fries.", "Lokma Kabab", "LOCKED"],
  ["1. Tenant Buyout", "Woqod Gas Cylinders (x2) with Regulators", 500, "Standard commercial Woqod gas cylinders.", "Lokma Kabab", "LOCKED"],
  ["1. Tenant Buyout", "Signage Mounting Frame & Cashier Counter", 250, "Heavy iron frame structure on kiosk facade.", "Lokma Kabab", "LOCKED"],
  ["1. Tenant Buyout", "Upright Glass-Door Beverage Chillers (x2)", 0, "Free on-loan supplier asset transferred to Smash Bros.", "Beverage Co.", "FREE"],
  ["2. Façade & Perimeter", "Contractor Signage Box (4.4x1m) & Dark Paint", 1300, "Shinko wall CANCELED (-2,000 QAR). Front box & paint.", "Contractor", "UPDATED"],
  ["2. Façade & Perimeter", "Mobile Corten Planter Boxes (x4 on locking casters)", 1320, "Replaces solid wall. Approved mobile landscaping.", "St 10/15", "QSC COMPLIANT"],
  ["2. Façade & Perimeter", "Laser-Cut Logo & Suspended 'SB' Medallion", 1100, "Suspended from pergola beam. Zero floor footprint.", "St 10/15", "PROCUREMENT"],
  ["2. Façade & Perimeter", "3-Panel Exterior Weatherproof ACP Menu Board", 650, "Anti-UV matte finish aluminum composite panel.", "Doha Print", "NEW SPEC"],
  ["3. Cooking & Refrigeration", "Commercial Gas Flat-Top Griddle (900mm, 16mm plate)", 2000, "Heavy steel plate for crust caramelization.", "Souq Haraj", "SOURCING"],
  ["3. Cooking & Refrigeration", "3-Door Prep Chiller Table (with GN top wells)", 2500, "Under-counter reach-in table with saladette wells.", "Souq Haraj", "SOURCING"],
  ["3. Cooking & Refrigeration", "Double Gas Deep Fryer (2x10L or 2x12L tanks)", 1500, "Stainless commercial fryer for crinkle fries & sides.", "Souq Haraj", "SOURCING"],
  ["3. Cooking & Refrigeration", "2-Door Work Chiller Table", 1500, "Secondary backup chilling for buns and sauce batches.", "Souq Haraj", "SOURCING"],
  ["3. Cooking & Refrigeration", "Heavy-Duty Wire Storage Shelving (x2 units)", 1000, "4-tier chrome wire shelving for dry store per Baladiya.", "Najma", "SOURCING"],
  ["4. Smallwares & Seating", "Smash Tools & Kitchen Smallwares Suite", 1500, "2 cast-iron lipless smashers, spatulas, scrapers, timers.", "Wholesale", "SOURCING"],
  ["4. Smallwares & Seating", "4 Mobile Drum Tables (casters) + 12 Tolix Stools", 2060, "Rolls back in 60s during matchday audience egress.", "Najma", "RAPID CLEAR"],
  ["5. Permits & Stock", "Baladiya Signage License & Staff Health Cards", 1800, "Signage permit fee + staff Medical Commission cards.", "Baladiya", "MANDATORY"],
  ["5. Permits & Stock", "Opening Food & 2,500 All-in-One Gable Boxes", 5800, "Opening beef, buns, cheese, wraps, and Gable boxes.", "Hotpack Doha", "OPENING STOCK"]
];

// Menu Data
const menuData = [
  ["SB-00", "The Classic Single Smash (75g)", 7.64, 32, 24.36, "23.9%", 36, 28.08, 20.44, "56.8%"],
  ["SB-01", "The Classic Double Smash (Hero 150g)", 12.15, 40, 27.85, "30.4%", 46, 35.88, 23.73, "51.6%"],
  ["SB-02", "Truffle Mushroom Smash (150g)", 15.21, 48, 32.80, "31.7%", 55, 42.90, 27.70, "50.4%"],
  ["SB-03", "Smoky Cheddar & Crispy Onion (150g)", 12.61, 44, 31.39, "28.7%", 50, 39.00, 26.39, "52.8%"],
  ["SB-04", "Prime Crispy Chicken (Gochujang Slaw)", 7.58, 38, 30.42, "19.9%", 44, 34.32, 26.74, "60.8%"],
  ["SB-MEAL-00", "Classic Single Meal (+Fries +Drink)", 11.87, 46, 34.13, "25.8%", 52, 40.56, 28.69, "55.2%"],
  ["SB-MEAL-01", "Hero Classic Double Meal (+Fries +Drink)", 16.39, 54, 37.61, "30.4%", 62, 48.36, 31.97, "51.6%"],
  ["SB-MEAL-02", "Truffle Gourmet Meal (+Fries +Drink)", 19.44, 62, 42.56, "31.4%", 70, 54.60, 35.16, "50.2%"],
  ["SB-MEAL-03", "Smoky Cheddar Meal (+Fries +Drink)", 16.85, 58, 41.15, "29.0%", 66, 51.48, 34.63, "52.5%"],
  ["SB-MEAL-04", "Prime Crispy Chicken Meal (+Fries +Drink)", 11.82, 52, 40.18, "22.7%", 60, 46.80, 34.98, "58.3%"],
  ["SB-VIP-01", "Ultimate Truffle VIP Combo (+Mac +Shake)", 24.31, 78, 53.69, "31.2%", 88, 68.64, 44.33, "50.4%"],
  ["SB-05", "Seasoned Crinkle-Cut Fries (180g)", 1.74, 14, 12.26, "12.4%", 16, 12.48, 10.74, "67.2%"],
  ["SB-06", "Smash Bros Loaded Dirty Fries", 7.92, 28, 20.08, "28.3%", 34, 26.52, 18.60, "54.7%"],
  ["SB-07", "Crispy Mac & Cheese Balls (4 pcs)", 4.73, 22, 17.27, "21.5%", 26, 20.28, 15.55, "59.8%"],
  ["SB-08", "Crispy Battered Onion Rings (8 pcs)", 2.20, 18, 15.80, "12.2%", 22, 17.16, 14.96, "68.0%"],
  ["SB-09", "Classic Chocolate Milkshake (16oz)", 2.92, 24, 21.08, "12.2%", 28, 21.84, 18.92, "67.6%"],
  ["SB-10", "Real Strawberry Milkshake (16oz)", 4.12, 26, 21.88, "15.8%", 30, 23.40, 19.28, "64.3%"],
  ["SB-11", "Banana Brownie Blast Shake (16oz)", 3.87, 26, 22.13, "14.9%", 30, 23.40, 19.53, "65.1%"],
  ["SB-12", "Fresh Citrus Craft Lemonade (16oz)", 3.10, 14, 10.90, "22.1%", 16, 12.48, 9.38, "58.6%"],
  ["SB-13", "Cold Soft Drink Can (330ml)", 2.00, 6, 4.00, "33.3%", 7, 5.46, 3.46, "49.4%"]
];

// Inventory Par Data
const invData = [
  ["ING-01", "80/20 Chilled Beef Chuck/Brisket", "10 kg Box", "8.0 kg", "25.0 kg", "6.0 kg", "Sun, Tue, Thu", "1°-3°C Chiller | 3 Days Max (Fresh Grind)"],
  ["ING-02", "Fresh Chicken Thigh Fillet (Brined)", "5 kg Pack", "3.0 kg", "10.0 kg", "2.0 kg", "Mon, Wed, Sat", "1°-3°C Chiller | 3 Days Max"],
  ["ING-03", "Potato Buns (Martin's/Americana)", "Pack of 48", "2 Packs (96)", "5 Packs (240)", "2 Packs", "Sun, Wed", "Ambient Dry Shelf | 4 Days (1 backup in freezer)"],
  ["ING-04", "Real Melt American Cheese (Kerrymaid)", "Block of 84", "1 Block (84)", "3 Blocks (252)", "1 Block", "Mon, Thu", "2°-4°C Chiller | 60 Days Sealed"],
  ["ING-05", "Kaşar / Swiss Melting Cheese Block", "2.5 kg Block", "1 Block (2.5k)", "2 Blocks (5k)", "1 Block", "Weekly (Sun)", "2°-4°C Chiller | 45 Days Sealed"],
  ["ING-06", "House Smash Burger Sauce", "2.5 kg Tub", "1 Tub (2.5k)", "3 Tubs (7.5k)", "1 Tub", "Daily Morning", "2°-4°C Prep Chiller | 5 Days Max"],
  ["ING-07", "Truffle Paste / Truffle Mayo", "1 kg Bottle", "1 Bottle", "2 Bottles", "0.5 Bottle", "Tue, Fri", "2°-4°C Prep Chiller | 7 Days Max"],
  ["ING-08", "Mushroom Duxelles & Sauté", "1 kg Food-Pan", "1 Pan (1.0k)", "2.5 Pans (2.5k)", "0.5 Pan", "Daily Morning", "2°-4°C Prep Chiller | 3 Days Max"],
  ["ING-09", "In-House Warm Cheddar Sauce", "2 Liter Batch", "1 Batch (2L)", "2 Batches (4L)", "1.0 L", "Daily Morning", "Hold at 63°C in Warmer | Discard EOD"],
  ["ING-11", "Crinkle-Cut Frozen Fries", "2.5 kg Bag", "4 Bags (10k)", "12 Bags (30k)", "4 Bags", "Sun, Tue, Thu", "-18°C Deep Freezer | 12 Months"],
  ["ING-12", "Frying Oil 18L Tin", "18 Liter Tin", "2 Tins (in use)", "3 Tins (backup)", "1 Tin", "Weekly (Sat)", "Dry Store | Filter Daily, Replace 3-4 Days"],
  ["PKG-01", "All-in-One Kraft Gable Boxes", "Bundle of 250", "2 Bundles (500)", "4 Bundles (1,000)", "2 Bundles", "Monthly", "Dry Store Shelving | Hotpack Doha"]
];

// Populate Tables on Load
window.addEventListener('DOMContentLoaded', () => {
  // Populate CAPEX
  const capexBody = document.getElementById('capex-table-body');
  capexData.forEach(row => {
    const tr = document.createElement('tr');
    tr.className = "hover:bg-white/[0.02]";
    tr.innerHTML = `
      <td class="p-3 font-bold text-slate-400">${row[0]}</td>
      <td class="p-3 font-sans font-semibold text-white">${row[1]}</td>
      <td class="p-3 text-right text-emerald-400 font-bold">${row[2] > 0 ? row[2].toLocaleString() : 'FREE'}</td>
      <td class="p-3 font-sans text-slate-300">${row[3]}</td>
      <td class="p-3 text-slate-400">${row[4]}</td>
      <td class="p-3 text-center"><span class="px-2 py-0.5 rounded text-[10px] font-bold ${row[5] === 'LOCKED' ? 'badge-locked' : 'badge-updated'}">${row[5]}</span></td>
    `;
    capexBody.appendChild(tr);
  });

  // Populate Menu
  const menuBody = document.getElementById('menu-table-body');
  menuData.forEach(row => {
    const tr = document.createElement('tr');
    tr.className = "hover:bg-white/[0.02]";
    tr.innerHTML = `
      <td class="p-3 font-bold text-slate-400">${row[0]}</td>
      <td class="p-3 font-sans font-semibold text-white">${row[1]}</td>
      <td class="p-3 text-right text-slate-400">QAR ${row[2].toFixed(2)}</td>
      <td class="p-3 text-right text-white font-bold">QAR ${row[3]}</td>
      <td class="p-3 text-right text-emerald-400 font-bold">QAR ${row[4].toFixed(2)}</td>
      <td class="p-3 text-right text-slate-300 font-bold">${row[5]}</td>
      <td class="p-3 text-right text-white">QAR ${row[6]}</td>
      <td class="p-3 text-right text-slate-400">QAR ${row[7].toFixed(2)}</td>
      <td class="p-3 text-right text-emerald-400 font-bold">QAR ${row[8].toFixed(2)}</td>
      <td class="p-3 text-center"><span class="px-2 py-0.5 rounded text-[10px] font-bold badge-perfect">${row[9]}</span></td>
    `;
    menuBody.appendChild(tr);
  });

  // Populate Inventory
  const invBody = document.getElementById('inventory-table-body');
  invData.forEach(row => {
    const tr = document.createElement('tr');
    tr.className = "hover:bg-white/[0.02]";
    tr.innerHTML = `
      <td class="p-3 font-bold text-slate-400">${row[0]}</td>
      <td class="p-3 font-sans font-semibold text-white">${row[1]}</td>
      <td class="p-3 text-slate-300">${row[2]}</td>
      <td class="p-3 text-center text-emerald-400 font-bold">${row[3]}</td>
      <td class="p-3 text-center text-purple-400 font-bold">${row[4]}</td>
      <td class="p-3 text-center text-amber-400 font-bold">${row[5]}</td>
      <td class="p-3 text-slate-300">${row[6]}</td>
      <td class="p-3 font-sans text-slate-400">${row[7]}</td>
    `;
    invBody.appendChild(tr);
  });

  calculateProfit();
});

// Profit Calculator
function calculateProfit() {
  const inMeals = parseFloat(document.getElementById('calc-instore-meals').value) || 0;
  const delMeals = parseFloat(document.getElementById('calc-deliv-meals').value) || 0;
  const surgeMeals = parseFloat(document.getElementById('calc-surge-meals').value) || 0;

  const totalMeals = inMeals + delMeals + surgeMeals;
  const avgInPrice = 54.0; // Hero Double Meal
  const avgDelPrice = 62.0;
  const avgCogs = 16.39;
  const fixedDailyOpex = 756.67; // QAR 22,700 / 30

  const grossSales = (inMeals + surgeMeals) * avgInPrice + (delMeals * avgDelPrice);
  const netSales = (inMeals + surgeMeals) * avgInPrice + (delMeals * avgDelPrice * 0.78);
  const totalCogs = totalMeals * avgCogs;
  const netDailyProfit = netSales - totalCogs - fixedDailyOpex;
  const monthlyProfit = netDailyProfit * 30;

  document.getElementById('res-total-meals').innerText = totalMeals;
  document.getElementById('res-gross-sales').innerText = "QAR " + grossSales.toLocaleString('en-US', {minimumFractionDigits: 2, maximumFractionDigits: 2});
  document.getElementById('res-net-sales').innerText = "QAR " + netSales.toLocaleString('en-US', {minimumFractionDigits: 2, maximumFractionDigits: 2});
  document.getElementById('res-food-cost').innerText = "QAR " + totalCogs.toFixed(2) + " (" + (grossSales > 0 ? (totalCogs/grossSales*100).toFixed(1) : 0) + "%)";
  
  const profitEl = document.getElementById('res-net-profit');
  profitEl.innerText = (netDailyProfit >= 0 ? "+QAR " : "-QAR ") + Math.abs(netDailyProfit).toLocaleString('en-US', {minimumFractionDigits: 2, maximumFractionDigits: 2});
  profitEl.className = "text-xl font-extrabold font-mono mt-1 " + (netDailyProfit >= 0 ? "text-emerald-400" : "text-rose-400");

  const monthlyEl = document.getElementById('res-monthly-profit');
  monthlyEl.innerText = (monthlyProfit >= 0 ? "+QAR " : "-QAR ") + Math.abs(monthlyProfit).toLocaleString('en-US', {maximumFractionDigits: 0}) + " / month";
  monthlyEl.className = "text-2xl font-black font-mono mt-0.5 " + (monthlyProfit >= 0 ? "text-white" : "text-rose-400");

  const beCovered = (totalMeals / 21.7 * 100).toFixed(0);
  document.getElementById('res-be-status').innerText = beCovered >= 100 ? "Covered by " + beCovered + "%" : "Below Breakeven (" + beCovered + "%)";
}
</script>
</body>
</html>
"""

hub_path = "SmashBros_Master_Operations_Hub.html"
with open(hub_path, "w", encoding="utf-8") as f:
    f.write(html_code)

print(f"Generated {hub_path} successfully ({len(html_code)} bytes).")
