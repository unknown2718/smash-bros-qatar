import subprocess

SID = "1mPEyvq9VxJtvFEANPQJdE7T7bOBkcP3Y_2aESJ0f9Rs"
SH_ID = 0

commands = [
    # 1. Title formatting (Row 1: index 0..1, Row 2: index 1..2)
    f'gsheets mutate merge {SID} --sheet-id {SH_ID} --start-row 0 --end-row 1 --start-col 0 --end-col 7',
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 0 --end-row 1 --start-col 0 --end-col 7 --bold --align CENTER --bg-color "#1E222B" --fg-color "#FFFFFF"',
    f'gsheets mutate merge {SID} --sheet-id {SH_ID} --start-row 1 --end-row 2 --start-col 0 --end-col 7',
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 1 --end-row 2 --start-col 0 --end-col 7 --align CENTER --bg-color "#1E222B" --fg-color "#CBD5E1"',

    # 2. KPI Headers (Row 4: index 3..4)
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 3 --end-row 4 --start-col 0 --end-col 3 --bold --align CENTER --bg-color "#34495E" --fg-color "#FFFFFF"',
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 3 --end-row 4 --start-col 3 --end-col 5 --bold --align CENTER --bg-color "#1B365D" --fg-color "#FFFFFF"',
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 3 --end-row 4 --start-col 5 --end-col 7 --bold --align CENTER --bg-color "#166534" --fg-color "#FFFFFF"',

    # 3. KPI Values (Row 5: index 4..6)
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 4 --end-row 6 --start-col 0 --end-col 3 --bold --align CENTER --bg-color "#F8FAFC" --fg-color "#34495E"',
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 4 --end-row 6 --start-col 3 --end-col 5 --bold --align CENTER --bg-color "#EFF6FF" --fg-color "#1E40AF"',
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 4 --end-row 6 --start-col 5 --end-col 7 --bold --align CENTER --bg-color "#F0FDF4" --fg-color "#166534"',

    # 4. Table Header (Row 7: index 6..7)
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 6 --end-row 7 --start-col 0 --end-col 7 --bold --align CENTER --bg-color "#2C323F" --fg-color "#FFFFFF"',

    # 5. Data rows alignment: Column C (Budget) right aligned, Column F (Status) center aligned
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 7 --end-row 30 --start-col 2 --end-col 3 --align RIGHT --bold',
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 7 --end-row 30 --start-col 5 --end-col 6 --align CENTER --bold',

    # 6. Total Row (Row 31: index 30..31)
    f'gsheets mutate merge {SID} --sheet-id {SH_ID} --start-row 30 --end-row 31 --start-col 0 --end-col 2',
    f'gsheets mutate merge {SID} --sheet-id {SH_ID} --start-row 30 --end-row 31 --start-col 3 --end-col 7',
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 30 --end-row 31 --start-col 0 --end-col 7 --bold --bg-color "#FEF3C7" --fg-color "#92400E"',
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 30 --end-row 31 --start-col 2 --end-col 3 --align RIGHT --bold',

    # 7. Auto-size columns to fit text
    f'gsheets mutate autosize {SID} --sheet-id {SH_ID} --start-col 0 --end-col 7'
]

print(f"Executing {len(commands)} formatting commands...")
for cmd in commands:
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if res.returncode != 0:
        print(f"Error on: {cmd}\n{res.stderr.strip()}")
    else:
        print(f"OK: {cmd[:60]}...")

print("Formatting completed successfully!")
