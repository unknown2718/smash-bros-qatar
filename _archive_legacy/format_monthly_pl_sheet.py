import subprocess

SID = "1mPEyvq9VxJtvFEANPQJdE7T7bOBkcP3Y_2aESJ0f9Rs"
SH_ID = 437633037

commands = [
    # 1. Main Header Formatting
    f'gsheets mutate merge {SID} --sheet-id {SH_ID} --start-row 0 --end-row 1 --start-col 0 --end-col 6',
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 0 --end-row 1 --start-col 0 --end-col 6 --bold --align CENTER --bg-color "#1E222B" --fg-color "#FFFFFF"',
    f'gsheets mutate merge {SID} --sheet-id {SH_ID} --start-row 1 --end-row 2 --start-col 0 --end-col 6',
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 1 --end-row 2 --start-col 0 --end-col 6 --align CENTER --bg-color "#1E222B" --fg-color "#CBD5E1"',

    # 2. Section 1 Header (Row 4: index 3..4)
    f'gsheets mutate merge {SID} --sheet-id {SH_ID} --start-row 3 --end-row 4 --start-col 0 --end-col 3',
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 3 --end-row 4 --start-col 0 --end-col 3 --bold --align LEFT --bg-color "#3B6D81" --fg-color "#FFFFFF"',
    f'gsheets mutate merge {SID} --sheet-id {SH_ID} --start-row 3 --end-row 4 --start-col 3 --end-col 6',
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 3 --end-row 4 --start-col 3 --end-col 6 --bold --align CENTER --bg-color "#1E222B" --fg-color "#FFFFFF"',

    # Total Gross Rev (Row 8: index 7..8) & Net Rev (Row 10: index 9..10)
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 7 --end-row 8 --start-col 0 --end-col 3 --bold --bg-color "#F1F5F9" --fg-color "#1E293B"',
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 9 --end-row 10 --start-col 0 --end-col 3 --bold --bg-color "#EFF6FF" --fg-color "#1E40AF"',

    # 3. Section 2 Header (Row 12: index 11..12)
    f'gsheets mutate merge {SID} --sheet-id {SH_ID} --start-row 11 --end-row 12 --start-col 0 --end-col 3',
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 11 --end-row 12 --start-col 0 --end-col 3 --bold --align LEFT --bg-color "#A84A28" --fg-color "#FFFFFF"',
    f'gsheets mutate merge {SID} --sheet-id {SH_ID} --start-row 11 --end-row 12 --start-col 3 --end-col 6',
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 11 --end-row 12 --start-col 3 --end-col 6 --bold --align CENTER --bg-color "#1E222B" --fg-color "#FFFFFF"',

    # Total Actual COGS (Row 22: index 21..22)
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 21 --end-row 22 --start-col 0 --end-col 3 --bold --bg-color "#FEF3C7" --fg-color "#92400E"',

    # 4. Section 3 Header (Row 24: index 23..24) & Gross Profit (Row 25: index 24..25)
    f'gsheets mutate merge {SID} --sheet-id {SH_ID} --start-row 23 --end-row 24 --start-col 0 --end-col 6',
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 23 --end-row 24 --start-col 0 --end-col 6 --bold --align LEFT --bg-color "#1E222B" --fg-color "#FFFFFF"',
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 24 --end-row 25 --start-col 0 --end-col 3 --bold --bg-color "#ECFDF5" --fg-color "#065F46"',

    # 5. Section 4 Header (Row 27: index 26..27) & Total OPEX (Row 35: index 34..35)
    f'gsheets mutate merge {SID} --sheet-id {SH_ID} --start-row 26 --end-row 27 --start-col 0 --end-col 6',
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 26 --end-row 27 --start-col 0 --end-col 6 --bold --align LEFT --bg-color "#3B6D81" --fg-color "#FFFFFF"',
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 34 --end-row 35 --start-col 0 --end-col 3 --bold --bg-color "#FEE2E2" --fg-color "#991B1B"',

    # 6. Section 5 Header (Row 37: index 36..37) & Net Cash Profit (Row 38: index 37..38)
    f'gsheets mutate merge {SID} --sheet-id {SH_ID} --start-row 36 --end-row 37 --start-col 0 --end-col 6',
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 36 --end-row 37 --start-col 0 --end-col 6 --bold --align LEFT --bg-color "#166534" --fg-color "#FFFFFF"',
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 37 --end-row 38 --start-col 0 --end-col 6 --bold --bg-color "#DCFCE7" --fg-color "#14532D"',
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 39 --end-row 40 --start-col 0 --end-col 6 --bold --bg-color "#FEF08A" --fg-color "#713F12"',

    # Autosize
    f'gsheets mutate autosize {SID} --sheet-id {SH_ID} --start-col 0 --end-col 6'
]

for cmd in commands:
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    print(res.returncode, cmd[:50], res.stdout.strip())

print("Formatting applied successfully.")
