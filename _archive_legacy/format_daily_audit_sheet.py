import subprocess

SID = "1mPEyvq9VxJtvFEANPQJdE7T7bOBkcP3Y_2aESJ0f9Rs"
SH_ID = 1861484289

commands = [
    # 1. Main Header Formatting
    f'gsheets mutate merge {SID} --sheet-id {SH_ID} --start-row 0 --end-row 1 --start-col 0 --end-col 8',
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 0 --end-row 1 --start-col 0 --end-col 8 --bold --align CENTER --bg-color "#1E222B" --fg-color "#FFFFFF"',
    f'gsheets mutate merge {SID} --sheet-id {SH_ID} --start-row 1 --end-row 2 --start-col 0 --end-col 8',
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 1 --end-row 2 --start-col 0 --end-col 8 --align CENTER --bg-color "#1E222B" --fg-color "#CBD5E1"',

    # 2. Section 1 Header (Row 9: index 8..9)
    f'gsheets mutate merge {SID} --sheet-id {SH_ID} --start-row 8 --end-row 9 --start-col 0 --end-col 8',
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 8 --end-row 9 --start-col 0 --end-col 8 --bold --align LEFT --bg-color "#A84A28" --fg-color "#FFFFFF"',
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 9 --end-row 10 --start-col 0 --end-col 8 --bold --align CENTER --bg-color "#2C323F" --fg-color "#FFFFFF"',

    # Section 1 Total (Row 16: index 15..16)
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 15 --end-row 16 --start-col 0 --end-col 8 --bold --bg-color "#FEF3C7" --fg-color "#92400E"',

    # 3. Section 2 Header (Row 18: index 17..18)
    f'gsheets mutate merge {SID} --sheet-id {SH_ID} --start-row 17 --end-row 18 --start-col 0 --end-col 8',
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 17 --end-row 18 --start-col 0 --end-col 8 --bold --align LEFT --bg-color "#3B6D81" --fg-color "#FFFFFF"',
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 18 --end-row 19 --start-col 0 --end-col 8 --bold --align CENTER --bg-color "#2C323F" --fg-color "#FFFFFF"',

    # Section 2 Total (Row 23: index 22..23)
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 22 --end-row 23 --start-col 0 --end-col 8 --bold --bg-color "#FEE2E2" --fg-color "#991B1B"',

    # Autosize
    f'gsheets mutate autosize {SID} --sheet-id {SH_ID} --start-col 0 --end-col 8'
]

for cmd in commands:
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    print(res.returncode, cmd[:50], res.stdout.strip())

print("Formatting applied successfully.")
