import subprocess

SID = "1mPEyvq9VxJtvFEANPQJdE7T7bOBkcP3Y_2aESJ0f9Rs"
SH_ID = 437633037

commands = [
    # Highlight Sales Input Cells (B5:B7)
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 4 --end-row 7 --start-col 1 --end-col 2 --bold --align RIGHT --bg-color "#EFF6FF" --fg-color "#1D4ED8"',

    # Highlight Supplier Invoices & Inventory Input Cells (B13:B19 and B21)
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 12 --end-row 19 --start-col 1 --end-col 2 --bold --align RIGHT --bg-color "#EFF6FF" --fg-color "#1D4ED8"',
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 20 --end-row 21 --start-col 1 --end-col 2 --bold --align RIGHT --bg-color "#EFF6FF" --fg-color "#1D4ED8"',

    # Highlight Notes in Col C
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 4 --end-row 7 --start-col 2 --end-col 3 --align CENTER --fg-color "#64748B"',
    f'gsheets mutate format {SID} --sheet-id {SH_ID} --start-row 12 --end-row 21 --start-col 2 --end-col 3 --align CENTER --fg-color "#64748B"',

    # Autosize
    f'gsheets mutate autosize {SID} --sheet-id {SH_ID} --start-col 0 --end-col 6'
]

for cmd in commands:
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    print(res.returncode, cmd[:50], res.stdout.strip())

print("Input cells styled successfully.")
