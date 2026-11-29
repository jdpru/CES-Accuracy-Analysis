"""Append the 2024 skip rows to skip_conditions_final.xlsx.

Tiers kept: required, cross-nominee 1% rule, precedent (0 responses),
optional (0 responses). Dropped: the conditional OK rows (D-03: JD chose keep
and disclose). Helper columns are dropped. PA's margin is recomputed with the
rule's definition (D-R margin among non-cross-nominee candidates).
"""
import csv
import re

import openpyxl
from openpyxl.formatting.formatting import ConditionalFormattingList  # noqa: F401

REPO = "/Users/jdpruett/Repos/CES Accuracy Analysis/.claude/worktrees/2024-ces-data-validation-d84163"
TARGET = f"{REPO}/data/misc./skip_conditions_final.xlsx"
DRAFT = f"{REPO}/notes/2024-check-results/proposed_rows/skip_rows_2024.csv"
OUT_ROWS = ("/private/tmp/claude-501/-Users-jdpruett-Repos-CES-Accuracy-Analysis--claude-worktrees-"
            "2024-ces-data-validation-d84163/65f05fb8-58b6-4a58-9b90-b4e337bcb08c/scratchpad/build/"
            "lookups/skip_rows_added.csv")

KEEP_TIERS = {"required", "cross-nominee 1% rule", "precedent (0 responses)", "optional (0 responses)"}

# PA House 2024, from SCR/out/p1_7_stateleg/leg_long.csv (PA/PA_legislature_district_sos.xlsx)
PA_TOTAL, PA_CROSS, PA_DEM, PA_REP = 6309792, 31207, 2940522, 3322232
pa_share = 100 * PA_CROSS / PA_TOTAL
pa_margin = 100 * abs(PA_DEM - PA_REP) / PA_TOTAL

wb = openpyxl.load_workbook(TARGET)
ws = wb["Sheet 1"]
assert [ws.cell(1, j).value for j in range(1, 6)] == ["State", "Year", "Race", "Skip?", "Reason"]
last = ws.max_row
existing = [tuple(ws.cell(r, j).value for j in range(1, 6)) for r in range(2, last + 1)]
keys = {(s, y, r) for s, y, r, _, _ in existing}
states = {s for s, *_ in existing}
races = {r for _, _, r, _, _ in existing}
reasons = {x for *_, x in existing}
assert len(keys) == len(existing) or True  # file has known pre-2024 duplicates; reported separately
assert not any(y == 2024 for _, y, *_ in existing), "2024 rows already present"

draft = list(csv.DictReader(open(DRAFT, encoding="utf-8")))
rows = []
for d in draft:
    if d["tier"] not in KEEP_TIERS:
        continue
    state, year, race = d["State"], int(d["Year"]), d["Race"]
    skip = {"TRUE": True, "FALSE": False}[d["Skip?"].upper()]
    reason = d["Reason"]
    if state == "PENNSYLVANIA":
        reason = re.sub(r"cannot flip the [\d.]+-point", f"cannot flip the {pa_margin:.2f}-point", reason)
        assert f"only {pa_share:.2f}% of" in reason, reason
    assert state in states, state
    assert race in races, race
    assert (state, year, race) not in keys, ("duplicate of existing row", state, year, race)
    rows.append((state, year, race, skip, reason))

# no duplicates among the new rows; CANDIDATE/PARTY pairs with identical Skip?/Reason
new_keys = [(s, y, r) for s, y, r, _, _ in rows]
assert len(set(new_keys)) == len(new_keys)
pairs = {}
for s, y, r, k, x in rows:
    pairs.setdefault((s, y, r.replace("_CANDIDATE_rc", "").replace("_PARTY_rc", "")), []).append((r, k, x))
for key, v in pairs.items():
    assert len(v) == 2 and {a for a, _, _ in v} == {key[2] + "_CANDIDATE_rc", key[2] + "_PARTY_rc"}, key
    assert v[0][1:] == v[1][1:], key

# reason wording: must already be in the file, up to the numbers
def shape(x):
    return re.sub(r"\d+(\.\d+)?", "#", x)

known_shapes = {shape(x) for x in reasons}
new_wording = sorted({x for *_, x in rows if shape(x) not in known_shapes})

for i, (s, y, r, k, x) in enumerate(rows):
    rr = last + 1 + i
    for j, v in enumerate((s, y, r, k, x), 1):
        ws.cell(rr, j, v)  # style 0 (default), as every existing body cell
wb.save(TARGET)

with open(OUT_ROWS, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["excel_row", "State", "Year", "Race", "Skip?", "Reason"])
    for i, row in enumerate(rows):
        w.writerow([last + 1 + i, *row])
print(f"appended {len(rows)} rows at Excel rows {last + 1}-{last + len(rows)}")
print(f"PA share {pa_share:.4f}% margin {pa_margin:.4f} pts")
print("wording not already in the file (numbers masked):")
for x in new_wording:
    print("  ", x)
