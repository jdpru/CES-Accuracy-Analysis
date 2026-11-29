"""Insert the 19 drafted 2024 rows after each variable's 2022 row (B-01)."""
import csv
import io
import sys

REPO = "/Users/jdpruett/Repos/CES Accuracy Analysis/.claude/worktrees/2024-ces-data-validation-d84163"
TARGET = f"{REPO}/data/misc./ces_weighting_stage_variables.csv"
BACKUP = f"{REPO}/data/misc./_backup_2026-11-28/ces_weighting_stage_variables.csv"
DRAFT = f"{REPO}/notes/2024-check-results/proposed_rows/ces_weighting_stage_variables_2024.csv"


def write(rows):
    buf = io.StringIO()
    w = csv.writer(buf, quoting=csv.QUOTE_MINIMAL, lineterminator="\n")
    w.writerows(rows)
    return buf.getvalue()


raw = open(BACKUP, encoding="utf-8", newline="").read()
rows = list(csv.reader(io.StringIO(raw)))
# format check: our writer must reproduce the file byte for byte
assert write(rows) == raw, "writer does not reproduce the existing file format"
header = rows[0]
assert not any(r[0] == "2024" for r in rows[1:]), "2024 rows already present"

draft = list(csv.reader(open(DRAFT, encoding="utf-8", newline="")))
assert draft[0] == header, (draft[0], header)
draft = draft[1:]
assert len(draft) == 19 and all(r[0] == "2024" for r in draft)
# booleans in the file's form
for r in draft:
    for j in (3, 4, 5, 7):
        assert r[j] in ("TRUE", "FALSE", ""), r

by_var = {r[1]: r for r in draft}
assert len(by_var) == 19
out = [header]
inserted = []
for r in rows[1:]:
    out.append(r)
    if r[0] == "2022":
        new = by_var.pop(r[1])
        out.append(new)
        inserted.append((len(out), new))  # 1-based file line number
assert not by_var, f"variables with no 2022 row: {list(by_var)}"
text = write(out)
open(TARGET, "w", encoding="utf-8", newline="").write(text)
for line, r in inserted:
    print(line, r[1])
print("rows before", len(rows) - 1, "after", len(out) - 1)
