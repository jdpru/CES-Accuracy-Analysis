"""Check that analysisHQ dropped every contest in ces_ballot_list_errors.csv
and nothing else (Dec 2, 2026).

Usage: python3 -I 13_check_exclusions_applied.py <repo root> <before most_specific.xlsx>
Compares the new tables_and_figures/input_tables/most_specific.xlsx with a copy
saved before the run. Differences other than the excluded contests come from the
other changes since the committed tables were built (Nov 29 recodes, returns fixes).
"""
import sys
from pathlib import Path
import pandas as pd

repo = Path(sys.argv[1])
before = pd.read_excel(sys.argv[2])
after = pd.read_excel(repo / "tables_and_figures" / "input_tables" / "most_specific.xlsx")
allrows = pd.read_csv(repo / "data" / "misc." / "ces_ballot_list_errors.csv", dtype=str, keep_default_na=False)
ex = allrows[allrows.excluded == "TRUE"]
kept = allrows[allrows.excluded == "FALSE"]

VAR = {"US House": "U.S. House", "US Senate": "U.S. Senate", "Attorney General": "Attorney General", "Governor": "Governor", "Secretary of State": "Secretary of State"}

def contests(df):
    d = df[(df.Class == "Candidate Choice") & (df.Weighting_Method == "CES-Provided Weights")
           & (df.Validity_Scheme == "All")].copy()
    d["dist"] = d.District.fillna("statewide").astype(str).str.replace("District ", "", regex=False)
    return d

b, a = contests(before), contests(after)
print("Variables:", sorted(a.Variable.unique()))

def rows_for(d, r):
    m = (d.Year.astype(str) == r.year) & (d.State == r.state) & (d.Variable == VAR[r.office])
    if r.office == "US House":
        m &= d.dist == r.district
    return d[m]

problems = 0
for r in ex.itertuples():
    nb, na_ = len(rows_for(b, r)), len(rows_for(a, r))
    flag = "" if na_ == 0 else "  <-- STILL PRESENT"
    problems += na_ > 0
    print(f"{r.year} {r.state:<15} {r.office:<19} {r.district:>3}  before {nb:>2} rows  after {na_:>2}{flag}")
print("contests still present:", problems)
missing_kept = 0
for r in kept.itertuples():
    if len(rows_for(a, r)) == 0:
        missing_kept += 1
        print("  KEPT BUT ABSENT:", r.year, r.state, r.office, r.district)
print("kept list-error contests absent from output:", missing_kept, "of", len(kept))

key = ["Year", "State", "Variable", "dist", "Specificity"]
kb = set(map(tuple, b[key].astype(str).drop_duplicates().values))
ka = set(map(tuple, a[key].astype(str).drop_duplicates().values))
print("\nunits gone (not in exclusion file):")
exk = {(r.year, r.state, VAR[r.office], r.district or "statewide") for r in ex.itertuples()}
for k in sorted(kb - ka):
    if (k[0], k[1], k[2], k[3]) not in exk:
        print("  ", k)
print("units new:")
for k in sorted(ka - kb):
    print("  ", k)

for name, d in [("before", b), ("after", a)]:
    h = d[(d.Variable == "U.S. House") & (d.Specificity == "Candidate")]
    print(f"{name}: House candidate contests {len(h)}, mean |error| CES weights {h.Error.abs().mean():.3f}")
