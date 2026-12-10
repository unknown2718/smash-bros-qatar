import openpyxl
import json

wb = openpyxl.load_workbook('SmashBros_50k_Startup_Budget.xlsx', data_only=False)

def sheet_to_2d(ws, max_r, max_c):
    grid = []
    for r in range(1, max_r + 1):
        row = []
        for c in range(1, max_c + 1):
            val = ws.cell(r, c).value
            if val is None:
                row.append('')
            elif isinstance(val, str) and val.startswith('='):
                val_adj = val.replace("'Recipe Costing (COGS)'!", "'Recipe Costing'!")
                row.append(val_adj)
            else:
                row.append(val)
        grid.append(row)
    while grid and all(c == '' for c in grid[-1]):
        grid.pop()
    return grid

cogs_grid = sheet_to_2d(wb['Recipe Costing (COGS)'], 165, 7)
margins_grid = sheet_to_2d(wb['Menu & Channel Margins'], 36, 11)

print(f"COGS rows: {len(cogs_grid)}, cols: {len(cogs_grid[0]) if cogs_grid else 0}")
print(f"Margins rows: {len(margins_grid)}, cols: {len(margins_grid[0]) if margins_grid else 0}")

batch = [
    {
        "op": "clear",
        "range": "'Recipe Costing'!A1:G200"
    },
    {
        "op": "write",
        "range": "'Recipe Costing'!A1",
        "data": cogs_grid
    },
    {
        "op": "clear",
        "range": "'Menu Margins'!A1:K100"
    },
    {
        "op": "write",
        "range": "'Menu Margins'!A1",
        "data": margins_grid
    }
]

with open('gsheets_sync_payload.json', 'w', encoding='utf-8') as f:
    json.dump(batch, f, ensure_ascii=False, indent=2)

print("Saved gsheets_sync_payload.json successfully!")
