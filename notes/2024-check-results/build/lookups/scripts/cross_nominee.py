"""Append PA 2024 McAndrew to cross_nominee_party.xlsx (D-02)."""
import copy

import openpyxl

REPO = "/Users/jdpruett/Repos/CES Accuracy Analysis/.claude/worktrees/2024-ces-data-validation-d84163"
TARGET = f"{REPO}/data/misc./cross_nominee_party.xlsx"

ROW = [
    "Pennsylvania",
    2024,
    "State House",
    "Pennsylvania House of Representatives District 32",  # PA 2018-2023 convention in the 2006-2023 file
    "Joe McAndrew",  # spelling of his 2023 special-election row in the 2006-2023 file
    "Democrat",
    'Below the 1% cross-nomination threshold, so the chamber-year is kept; registered Democrat '
    'on a single combined "Democratic / Republican" line (JD decision Nov 27, 2026).',
]

wb = openpyxl.load_workbook(TARGET)
ws = wb.active
hdr = [c.value for c in ws[1]]
assert hdr == ["state", "year", "office", "office_district", "candidate", "assigned_party", "basis"], hdr
last = ws.max_row
for r in range(2, last + 1):
    key = tuple(ws.cell(r, j).value for j in (1, 2, 3, 4, 5))
    assert key != tuple(ROW[:5]), "already present"
for j, v in enumerate(ROW, 1):
    c = ws.cell(last + 1, j, v)
    c._style = copy.copy(ws.cell(last, j)._style)
wb.save(TARGET)
print("row", last + 1, ROW)
