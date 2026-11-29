"""Append the 5 drafted 2024 guide RMSE rows to CES_Reported_Errors.xlsx (A-02)."""
import copy
import csv

import openpyxl

REPO = "/Users/jdpruett/Repos/CES Accuracy Analysis/.claude/worktrees/2024-ces-data-validation-d84163"
TARGET = f"{REPO}/data/misc./CES_Reported_Errors.xlsx"
DRAFT = f"{REPO}/notes/2024-check-results/proposed_rows/ces_reported_errors_2024.csv"

wb = openpyxl.load_workbook(TARGET)
ws = wb["Sheet1"]
assert [ws.cell(1, j).value for j in (1, 2, 3)] == ["Year", "Race", "RMSE"]
last = ws.max_row
existing = {(ws.cell(r, 1).value, ws.cell(r, 2).value) for r in range(2, last + 1)}
races = {ws.cell(r, 2).value for r in range(2, last + 1)}
assert not any(y == 2024 for y, _ in existing)

draft = list(csv.DictReader(open(DRAFT, encoding="utf-8")))
assert len(draft) == 5
for i, d in enumerate(draft):
    race = d["Race"]
    assert race == race.strip() and race in races, race
    r = last + 1 + i
    vals = [int(d["Year"]), race, float(d["RMSE"])]
    for j, v in enumerate(vals, 1):
        c = ws.cell(r, j, v)
        src = ws.cell(last, j)
        c._style = copy.copy(src._style)
    print(r, vals)
wb.save(TARGET)
