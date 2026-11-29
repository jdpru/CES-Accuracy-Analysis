"""Plan CODEBOOK.xlsm sheet "24" from sheet "22" + the 2024 CES file.

Writes:
  codebook24_plan.json   cell edits to apply to the copy of sheet "22"
  codebook24.applescript Excel script: duplicate "22" -> "24", apply edits,
                         recalculate, save, close
  codebook24_checks.txt  code-list checks for every 2024 mother variable
"""
import json
import re

import openpyxl
import pandas as pd

REPO = "/Users/jdpruett/Repos/CES Accuracy Analysis/.claude/worktrees/2024-ces-data-validation-d84163"
BOOK = f"{REPO}/code/_backup_2026-11-28/CODEBOOK.xlsm"
TARGET = f"{REPO}/code/CODEBOOK.xlsm"
SCR = ("/private/tmp/claude-501/-Users-jdpruett-Repos-CES-Accuracy-Analysis--claude-worktrees-"
       "2024-ces-data-validation-d84163/65f05fb8-58b6-4a58-9b90-b4e337bcb08c/scratchpad")
OUT = f"{SCR}/build/lookups"
DRAFT = f"{REPO}/notes/2024-check-results/proposed_rows/codebook24_vote_rows.csv"

m24 = json.load(open(f"{SCR}/out/ces24_meta.json"))
m22 = json.load(open(f"{SCR}/out/ces22_meta.json"))


def meta(m):
    info = {v["name"]: v for v in m["vars"]}
    return info, m["value_labels"]


v24, vl24 = meta(m24)
v22, vl22 = meta(m22)


def labels(info, vl, var):
    return vl.get(info[var]["vallab"], {}) if var in info else {}


RENAME = {"CC22_361": "CC24_368"}  # B-03: CC24_361b is party registration


def to24(var):
    if var in RENAME:
        return RENAME[var]
    return var.replace("CC22_", "CC24_") if var.startswith("CC22_") else var


wb = openpyxl.load_workbook(BOOK, keep_vba=True)
ws = wb["22"]
G, H, I, J, K, L, N = 7, 8, 9, 10, 11, 12, 14
VOTE_FIRST, VOTE_LAST = 141, 268

edits = {}  # "G50" -> value (str/int) or formula string
log = []


def setc(col, row, val):
    edits[f"{openpyxl.utils.get_column_letter(col)}{row}"] = val


# ---------------------------------------------------------------- vote block
draft = pd.read_csv(DRAFT, dtype=str, keep_default_na=False)
blocks = []
cur = None
for rec in draft.to_dict("records"):
    if rec["Mother.variable"]:
        cur = {"mother": rec["Mother.variable"], "name": rec["Variable.name"], "label": rec["Variable.label"],
               "codes": []}
        blocks.append(cur)
    else:
        cur["codes"].append((int(rec["Codes"]), rec["Existing.labels"], rec["New.labels"]))
vote_blocks = [b for b in blocks if b["name"] not in ("VOTERES_rc", "VOTED_rc")]
other_draft = {b["name"]: b for b in blocks if b["name"] in ("VOTERES_rc", "VOTED_rc")}

order = ["PRES_CANDIDATE_rc", "PRES_PARTY_rc", "SENATOR_CANDIDATE_rc", "SENATOR_PARTY_rc", "SENATOREARLY_rc",
         "SENATOR2_rc", "SENATOR2EARLY_rc", "HOUSE_rc", "HOUSE_CANDIDATE_rc", "HOUSE_PARTY_rc",
         "GOV_CANDIDATE_rc", "GOV_PARTY_rc", "AG_CANDIDATE_rc", "AG_PARTY_rc", "SECSTATE_CANDIDATE_rc",
         "SECSTATE_PARTY_rc", "ST_SENATOR_PARTY_rc", "ST_REP_PARTY_rc"]
assert [b["name"] for b in vote_blocks] == order, [b["name"] for b in vote_blocks]

# 2022 notes in N, keyed by variable name
notes22 = {}
for r in range(VOTE_FIRST, VOTE_LAST + 1):
    if ws.cell(r, N).value and ws.cell(r, H).value:
        notes22[ws.cell(r, H).value] = ws.cell(r, N).value

dropped_codes = []
rows = []
for b in vote_blocks:
    lab = labels(v24, vl24, b["mother"])
    assert b["mother"] in v24, b["mother"]
    codes = []
    for code, exist, new in b["codes"]:
        if str(code) not in lab:
            dropped_codes.append((b["name"], b["mother"], code, exist))
            continue
        assert "," not in new, (b["name"], new)
        codes.append((code, lab[str(code)], new))
    hdr = len(rows) + VOTE_FIRST
    first, last = hdr + 1, hdr + len(codes)
    rows.append([b["mother"], b["name"], v24[b["mother"]]["label"],
                 f'=TEXTJOIN(",", TRUE, J{first}:J{last})', "", f'=TEXTJOIN(",", TRUE, L{first}:L{last})',
                 notes22.get(b["name"], "")])
    for code, exist, new in codes:
        rows.append(["", "", "", code, exist, new, ""])
assert len(rows) == VOTE_LAST - VOTE_FIRST + 1, len(rows)
for i, row in enumerate(rows):
    r = VOTE_FIRST + i
    for col, val in zip((G, H, I, J, K, L, N), row):
        setc(col, r, val)

# ------------------------------------------------------- the rest of the sheet
header_rows = []
for r in range(3, ws.max_row + 1):
    if VOTE_FIRST <= r <= VOTE_LAST:
        continue
    g, h, j = ws.cell(r, G).value, ws.cell(r, H).value, ws.cell(r, J).value
    if g and isinstance(g, str):
        new = to24(g)
        if new != g:
            setc(G, r, new)
            log.append(f"G{r}: {g} -> {new}")
        if h and isinstance(j, str) and j.startswith("="):
            header_rows.append((r, g, new, h, j))

checks = []
for r, g22, g24, h, jf in header_rows:
    mm = re.search(r"J(\d+):J(\d+)", jf)
    a, z = int(mm.group(1)), int(mm.group(2))
    assert g24 in v24, (r, g24)
    lab22, lab24 = labels(v22, vl22, g22), labels(v24, vl24, g24)
    # variable label
    ilab = ws.cell(r, I).value
    if g22 in v22 and ilab == v22[g22]["label"] and v24[g24]["label"] != ilab:
        setc(I, r, v24[g24]["label"])
        log.append(f"I{r}: {ilab!r} -> {v24[g24]['label']!r}")
    for rr in range(a, z + 1):
        code = ws.cell(rr, J).value
        k = ws.cell(rr, K).value
        new_lab = lab24.get(str(code))
        old_lab = lab22.get(str(code))
        if k is None or new_lab is None:
            continue
        k_fixed = k.encode("latin-1", "ignore").decode("utf-8", "ignore") if "â" in k else k
        if new_lab != k and (k == old_lab or k_fixed == old_lab or k_fixed == new_lab):
            setc(K, rr, new_lab)
            log.append(f"K{rr}: {k!r} -> {new_lab!r}")
        elif new_lab != k:
            log.append(f"K{rr}: kept {k!r} (2024 label {new_lab!r}, 2022 label {old_lab!r})")
    checks.append((r, h, g24, a, z))

# draft VOTERES/VOTED rows must agree with what the sheet now says
for name, b in other_draft.items():
    r = next(r for r, _, _, h, _ in header_rows if h == name)
    assert edits.get(f"G{r}", ws.cell(r, G).value) == b["mother"], (name, b["mother"])

json.dump({"edits": edits, "log": log, "dropped_codes": dropped_codes,
           "vote_rows": rows, "header_rows": checks + [(VOTE_FIRST + i, row[1], row[0], 0, 0)
                                                        for i, row in enumerate(rows) if row[1]]},
          open(f"{OUT}/codebook24_plan.json", "w"), indent=1, ensure_ascii=False)


# ------------------------------------------------------------ AppleScript
def as_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def as_val(v):
    if isinstance(v, int):
        return str(v)
    return as_str(v)


lines = []
lines.append("with timeout of 600 seconds")
lines.append('tell application "Microsoft Excel"')
lines.append(f'  set wb to open workbook workbook file name (POSIX file {as_str(TARGET)} as text)')
lines.append('  set wb to workbook "CODEBOOK.xlsm"')
lines.append('  if (exists worksheet "24" of wb) then error "sheet 24 already exists"')
lines.append('  copy worksheet (worksheet "22" of wb) after (worksheet "22" of wb)')
lines.append('  set ws to worksheet (1 + (entry index of worksheet "22" of wb)) of wb')
lines.append('  set name of ws to "24"')
lines.append('  set ws to worksheet "24" of wb')
# vote region in one block write (G:L) and N separately
gl = "{" + ", ".join("{" + ", ".join(as_val(v) for v in row[:6]) + "}" for row in rows) + "}"
lines.append(f'  clear contents range "G{VOTE_FIRST}:L{VOTE_LAST}" of ws')
lines.append(f'  clear contents range "N{VOTE_FIRST}:N{VOTE_LAST}" of ws')
lines.append(f'  set formula of range "G{VOTE_FIRST}:L{VOTE_LAST}" of ws to {gl}')
for i, row in enumerate(rows):
    if row[6]:
        lines.append(f'  set value of range "N{VOTE_FIRST + i}" of ws to {as_str(row[6])}')
for ref, val in edits.items():
    rnum = int(re.sub(r"\D", "", ref))
    if VOTE_FIRST <= rnum <= VOTE_LAST:
        continue
    lines.append(f'  set value of range "{ref}" of ws to {as_val(val)}')
lines.append("  calculate full")
lines.append("  save wb")
lines.append("  close wb saving no")
lines.append("end tell")
lines.append("end timeout")
lines.append('return "ok"')
open(f"{OUT}/scripts/codebook24.applescript", "w", encoding="utf-8").write("\n".join(lines) + "\n")

print("edits outside vote block:")
for x in log:
    print("  ", x)
print("codes dropped from the draft (no 2024 value label, 0 cases):")
for x in dropped_codes:
    print("  ", x)
print(f"vote block rows {VOTE_FIRST}-{VOTE_LAST}: {len(rows)}")
