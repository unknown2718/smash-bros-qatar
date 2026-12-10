import sys
import json
import openpyxl

sys.stdout.reconfigure(encoding='utf-8')
wb = openpyxl.load_workbook('SmashBros_50k_Startup_Budget.xlsx', data_only=False)
ws = wb['Supplier Quote - Menu Margins']

sheet_id = 1311571610  # 'Supplier Quote - Menu Margins'

def hex_to_rgb_color(hex_str):
    if not hex_str or hex_str == '00000000':
        return None
    if len(hex_str) == 8:
        hex_str = hex_str[2:]
    r = int(hex_str[0:2], 16) / 255.0
    g = int(hex_str[2:4], 16) / 255.0
    b = int(hex_str[4:6], 16) / 255.0
    return {"red": r, "green": g, "blue": b}

requests = []

# 1. Update cells
rows_data = []
max_row = 72
max_col = 11

for r in range(1, max_row + 1):
    row_values = []
    for c in range(1, max_col + 1):
        cell = ws.cell(row=r, column=c)
        val = cell.value
        
        cell_data = {}
        user_entered_value = {}
        if val is not None:
            if isinstance(val, str) and val.startswith('='):
                user_entered_value["formulaValue"] = val
            elif isinstance(val, (int, float)):
                user_entered_value["numberValue"] = float(val)
            elif isinstance(val, bool):
                user_entered_value["boolValue"] = val
            else:
                user_entered_value["stringValue"] = str(val)
            cell_data["userEnteredValue"] = user_entered_value
        
        # User entered format
        user_entered_format = {}
        
        # Background color
        if cell.fill and cell.fill.start_color and cell.fill.start_color.rgb:
            bg = hex_to_rgb_color(str(cell.fill.start_color.rgb))
            if bg:
                user_entered_format["backgroundColor"] = bg
        
        # Text format
        text_format = {}
        if cell.font:
            if cell.font.bold:
                text_format["bold"] = True
            if cell.font.italic:
                text_format["italic"] = True
            if cell.font.size:
                text_format["fontSize"] = int(cell.font.size)
            if cell.font.color and cell.font.color.rgb:
                fg = hex_to_rgb_color(str(cell.font.color.rgb))
                if fg:
                    text_format["foregroundColor"] = fg
        if text_format:
            user_entered_format["textFormat"] = text_format
        
        # Alignment
        if cell.alignment:
            if cell.alignment.horizontal:
                h_align = cell.alignment.horizontal.upper()
                if h_align in ['LEFT', 'CENTER', 'RIGHT']:
                    user_entered_format["horizontalAlignment"] = h_align
            if cell.alignment.vertical:
                v_align = cell.alignment.vertical.upper()
                if v_align == 'CENTER':
                    user_entered_format["verticalAlignment"] = "MIDDLE"
                elif v_align in ['TOP', 'BOTTOM']:
                    user_entered_format["verticalAlignment"] = v_align
        
        # Number format
        if cell.number_format and cell.number_format != 'General':
            fmt = cell.number_format
            if '0.0%' in fmt or '%' in fmt:
                user_entered_format["numberFormat"] = {"type": "PERCENT", "pattern": "0.0%"}
            elif '0.000' in fmt:
                user_entered_format["numberFormat"] = {"type": "NUMBER", "pattern": "0.000"}
            elif '0.00' in fmt:
                user_entered_format["numberFormat"] = {"type": "NUMBER", "pattern": "#,##0.00"}
            elif '0' in fmt:
                user_entered_format["numberFormat"] = {"type": "NUMBER", "pattern": "#,##0"}
        
        if user_entered_format:
            cell_data["userEnteredFormat"] = user_entered_format
            
        row_values.append(cell_data)
    rows_data.append({"values": row_values})

requests.append({
    "updateCells": {
        "range": {
            "sheetId": sheet_id,
            "startRowIndex": 0,
            "endRowIndex": max_row,
            "startColumnIndex": 0,
            "endColumnIndex": max_col
        },
        "rows": rows_data,
        "fields": "userEnteredValue,userEnteredFormat(backgroundColor,textFormat,horizontalAlignment,verticalAlignment,numberFormat)"
    }
})

# 2. Merge cells
merges = [
    (0, 1, 0, 11),  # A1:K1
    (1, 2, 0, 11),  # A2:K2
    (3, 4, 0, 8),   # A4:H4
    (35, 36, 0, 11),# A36:K36
    (59, 60, 0, 11) # A60:K60
]
for start_r, end_r, start_c, end_c in merges:
    requests.append({
        "mergeCells": {
            "range": {
                "sheetId": sheet_id,
                "startRowIndex": start_r,
                "endRowIndex": end_r,
                "startColumnIndex": start_c,
                "endColumnIndex": end_c
            },
            "mergeType": "MERGE_ALL"
        }
    })

# 3. Column widths (approx: 1 char width ~ 8.5 pixels)
col_widths_px = [
    110,  # A: Item ID
    350,  # B: Description
    140,  # C: Brand / COGS
    130,  # D: Pack Size / In-Store Price
    130,  # E: Pack Cost / Gross Profit
    110,  # F: Yield Unit / Food Cost %
    110,  # G: Unit Cost / Margin %
    130,  # H: App / Delivery Price
    110,  # I: 22% Cut
    120,  # J: Net Payout
    380   # K: Notes / Strategic Verdict
]

for col_idx, width in enumerate(col_widths_px):
    requests.append({
        "updateDimensionProperties": {
            "range": {
                "sheetId": sheet_id,
                "dimension": "COLUMNS",
                "startIndex": col_idx,
                "endIndex": col_idx + 1
            },
            "properties": {
                "pixelSize": width
            },
            "fields": "pixelSize"
        }
    })

batch_payload = {"requests": requests}
with open("Automation/supplier_sheet_batch.json", "w", encoding="utf-8") as f:
    json.dump(batch_payload, f, ensure_ascii=False, indent=2)

print(f"Generated {len(requests)} batch requests in Automation/supplier_sheet_batch.json")
