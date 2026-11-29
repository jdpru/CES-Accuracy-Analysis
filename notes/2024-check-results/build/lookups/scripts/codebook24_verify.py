"""Check sheet "24" against sheet "22" and the plan; check cached TEXTJOIN values;
tabulate every 2024 mother variable against its code list."""
import csv
import json
import re

import openpyxl
import pandas as pd

REPO = "/Users/jdpruett/Repos/CES Accuracy Analysis/.claude/worktrees/2024-ces-data-validation-d84163"
SCR = ("/private/tmp/claude-501/-Users-jdpruett-Repos-CES-Accuracy-Analysis--claude-worktrees-"
       "2024-ces-data-validation-d84163/65f05fb8-58b6-4a58-9b90-b4e337bcb08c/scratchpad")
OUT = f"{SCR}/build/lookups"
plan = json.load(open(f"{OUT}/codebook24_plan.json"))
edits = plan["edits"]

wf = openpyxl.load_workbook(f"{REPO}/code/CODEBOOK.xlsm", keep_vba=True)
wv = openpyxl.load_workbook(f"{REPO}/code/CODEBOOK.xlsm", keep_vba=True, data_only=True)
print("sheets:", wf.sheetnames)
f22, f24, v24 = wf["22"], wf["24"], wv["24"]


def norm_formula(x):
    return x.replace("_xlfn.", "") if isinstance(x, str) else x


# 1. every cell of 24 equals 22 except the planned edits
bad = []
diff_cells = []
maxr = max(f22.max_row, f24.max_row)
maxc = max(f22.max_column, f24.max_column)
for r in range(1, maxr + 1):
    for c in range(1, maxc + 1):
        ref = f"{openpyxl.utils.get_column_letter(c)}{r}"
        a, b = f22.cell(r, c).value, f24.cell(r, c).value
        if ref in edits:
            want = edits[ref]
            got = norm_formula(b)
            want = None if want == "" else want
            if got != want:
                bad.append((ref, "planned", want, b))
            if a != b:
                diff_cells.append((ref, a, b))
        elif a != b:
            bad.append((ref, "unplanned", a, b))
print("cells differing from plan:", bad[:20], len(bad))
with open(f"{OUT}/diffs/CODEBOOK_sheet24_vs_sheet22.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["cell", "sheet22", "sheet24"])
    w.writerows(diff_cells)

# 2. cached values of the TEXTJOIN cells equal the join of the listed cells
miss = []
headers = []
for sheet_f, sheet_v, nm in ((wf["24"], wv["24"], "24"), (wf["22"], wv["22"], "22")):
    for r in range(1, sheet_f.max_row + 1):
        for c in (4, 6, 10, 12):
            fx = sheet_f.cell(r, c).value
            if isinstance(fx, str) and "TEXTJOIN" in fx:
                m = re.search(r"([A-Z]+)(\d+):([A-Z]+)(\d+)", fx)
                col = openpyxl.utils.column_index_from_string(m.group(1))
                parts = [sheet_v.cell(rr, col).value for rr in range(int(m.group(2)), int(m.group(4)) + 1)]
                want = ",".join(str(int(p)) if isinstance(p, float) and p.is_integer() else str(p)
                                for p in parts if p not in (None, ""))
                got = sheet_v.cell(r, c).value
                if got != want:
                    miss.append((nm, r, c, got, want))
                if nm == "24" and c in (10, 12):
                    headers.append((r, c, got))
print("TEXTJOIN cached-value mismatches:", miss)

# 3. code-list check for every 2024 mother variable
meta = json.load(open(f"{SCR}/out/ces24_meta.json"))
vinfo = {v["name"]: v for v in meta["vars"]}
vl = meta["value_labels"]
blocks = []
for r in range(3, f24.max_row + 1):
    g, h = f24.cell(r, 7).value, f24.cell(r, 8).value
    jv, lv = v24.cell(r, 10).value, v24.cell(r, 12).value
    if g and h and isinstance(h, str) and h.strip() and jv is not None:
        blocks.append((r, g, h, str(jv), str(lv)))
mothers = sorted({b[1] for b in blocks})
df = pd.read_parquet(f"{SCR}/out/ces24.parquet", columns=[m for m in mothers if m in vinfo])
lines = []
for r, g, h, codes, labs in blocks:
    cl = codes.split(",")
    ll = labs.split(",")
    present = sorted({str(int(x)) for x in df[g].dropna().unique()}, key=int) if g in df else None
    unlisted = [x for x in (present or []) if x not in cl]
    labelled = [k for k in vl.get(vinfo[g]["vallab"], {}) if k not in ("8", "9", "98", "99", "998", "999")
                or k in cl] if g in vinfo else []
    lab_unlisted = [k for k in labelled if k not in cl]
    n_unlisted = int(df[g].isin([float(x) for x in unlisted]).sum()) if unlisted else 0
    lines.append(dict(row=r, mother=g, variable=h, codes=codes, n_codes=len(cl), n_labels=len(ll),
                      codes_in_data=",".join(present or []), unlisted_codes_in_data=",".join(unlisted),
                      n_unlisted=n_unlisted, labelled_codes_not_listed=",".join(lab_unlisted),
                      in_file=g in vinfo))
pd.DataFrame(lines).to_csv(f"{OUT}/codebook24_codelist_check.csv", index=False)
with pd.option_context("display.width", 250, "display.max_rows", 200, "display.max_colwidth", 40):
    print(pd.DataFrame(lines)[["row", "mother", "variable", "codes", "n_codes", "n_labels",
                               "unlisted_codes_in_data", "n_unlisted", "labelled_codes_not_listed"]])
assert all(x["n_codes"] == x["n_labels"] for x in lines)
