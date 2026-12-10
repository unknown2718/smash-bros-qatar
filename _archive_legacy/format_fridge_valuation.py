import subprocess

SID = "1mPEyvq9VxJtvFEANPQJdE7T7bOBkcP3Y_2aESJ0f9Rs"
SH_ID = 437633037

commands = [
    # Header 1 (Row 11: index 10..11)
    f'gsheets mutate merge {SID} --sheet-id {SH_ID} --start-row 10 --end-row 11 --start-col 7 --end-col 12',
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 10 --end-row 11 --start-col 7 --end-col 12 --bold --align CENTER --bg-color "#A84A28" --fg-color "#FFFFFF"',

    # Header 2 (Row 12: index 11..12)
    f'gsheets mutate merge {SID} --sheet-id {SH_ID} --start-row 11 --end-row 12 --start-col 7 --end-col 12',
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 11 --end-row 12 --start-col 7 --end-col 12 --align CENTER --bg-color "#1E222B" --fg-color "#CBD5E1"',

    # Column Headers (Row 13: index 12..13)
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 12 --end-row 13 --start-col 7 --end-col 12 --bold --align CENTER --bg-color "#2C323F" --fg-color "#FFFFFF"',

    # Highlight Count Input Cells (Col J: index 9..10, rows 13..23)
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 13 --end-row 23 --start-col 9 --end-col 10 --bold --align CENTER --bg-color "#EFF6FF" --fg-color "#1D4ED8"',

    # Total Row (Row 24: index 23..24)
    f'gsheets mutate merge {SID} --sheet-id {SH_ID} --start-row 23 --end-row 24 --start-col 7 --end-col 11',
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 23 --end-row 24 --start-col 7 --end-col 12 --bold --bg-color "#FEF3C7" --fg-color "#92400E"',

    # Autosize
    f'gsheets mutate autosize {SID} --sheet-id {SH_ID} --start-col 7 --end-col 12'
]

for cmd in commands:
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    print(res.returncode, cmd[:50], res.stdout.strip())

print("Fridge valuation table formatted successfully.")
