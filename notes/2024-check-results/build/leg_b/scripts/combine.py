import sys, os, re, glob, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import pandas as pd
parts = sorted(glob.glob(f"{PARTS}/*.csv"))
df = pd.concat([pd.read_csv(p, dtype={"office_district": str}) for p in parts], ignore_index=True)
assert list(df.columns) == COLS
# normalize typographic quotes / spaces
for c in ["candidate", "party_original", "notes"]:
    df[c] = df[c].astype("string").str.replace("“", '"').str.replace("”", '"').str.replace("‘", "'").str.replace("’", "'").str.replace(" ", " ")
df["special_election"] = False; df["concurrent_special"] = False
# --- checks
out = []
def log(*a):
    s = " ".join(str(x) for x in a); print(s); out.append(s)
moj = re.compile(r"Ã|â€|Â|�|\?|\t|#|\*|\s{2,}|^\s|\s$")
bad = df[df.candidate.astype(str).str.contains(moj) | df.party_original.astype(str).str.contains(moj)]
log("mojibake/odd-char rows:", len(bad)); 
if len(bad): log(bad[["state", "office_district", "candidate", "party_original"]].to_string())
nonascii = df[df.candidate.astype(str).map(lambda s: any(ord(ch) > 127 for ch in s))]
log("non-ASCII candidate names (legit diacritics?):", nonascii.candidate.tolist())
assert df.office.isin(["State House", "State Senate"]).all()
assert set(df.election_date) == {"2024-11-05"}
# total_votes == sum votes per contest
g = df.groupby(["state", "office_district"])
chk = g.apply(lambda x: (x.votes.sum(min_count=1) == x.total_votes.iloc[0]) or (x.votes.isna().all() and x.total_votes.isna().all()))
log("contests where total_votes == sum(votes):", int(chk.sum()), "of", len(chk))
assert g.total_votes.nunique(dropna=False).max() == 1
dups = df[df.duplicated(["state", "office_district", "candidate", "party_original"], keep=False)]
log("duplicate candidate rows:", len(dups))
if len(dups): log(dups[["state", "office_district", "candidate", "votes"]].to_string())
log("NA-vote rows:", int(df.votes.isna().sum()), df[df.votes.isna()].state.value_counts().to_dict())
log("party_simplified values:", df.party_simplified.value_counts().to_dict())
# D+R cross nominees
lab = df.party_original.astype(str).str.lower()
dr_label = df[lab.str.contains("dem") & lab.str.contains("rep")]
both = df.groupby(["state", "office_district", "candidate"]).party_simplified.agg(lambda s: {"Democrat", "Republican"} <= set(s))
log("D+R by label:", len(dr_label), "; D+R by separate D and R rows:", int(both.sum()))
log(dr_label[["state", "office_district", "candidate", "party_original", "party_simplified", "votes"]].to_string())
# shares per chamber
sh = df.assign(p=df.party_simplified.where(df.party_simplified.isin(["Democrat", "Republican"]), "Other")).groupby(["state", "office", "p"]).votes.sum().unstack(fill_value=0)
sh["total"] = sh.sum(axis=1)
for c in ["Democrat", "Republican", "Other"]: sh[c + "_pct"] = (100 * sh[c] / sh["total"]).round(2)
n = df.groupby(["state", "office"]).office_district.nunique().rename("contests")
nna = df[df.votes.isna()].groupby(["state", "office"]).office_district.nunique().rename("contests_all_NA")
sh = sh.join(n).join(nna).fillna({"contests_all_NA": 0})
# 2022 comparison
old = pd.read_pickle(f"{OUT}/old.pkl"); old = old[(old.election_date.dt.year == 2022) & old.office.isin(["State House", "State Senate"])]
o22 = old.groupby(["state", "office"]).agg(total_2022=("votes", "sum"), contests_2022=("office_district", "nunique"))
o22["D_pct_2022"] = (100 * old[old.party_simplified == "Democrat"].groupby(["state", "office"]).votes.sum() / o22.total_2022).round(2)
sh = sh.join(o22)
sh.to_csv(f"{OUT}/chamber_summary.csv")
log(sh[["contests", "contests_all_NA", "total", "Democrat_pct", "Republican_pct", "Other_pct", "contests_2022", "total_2022", "D_pct_2022"]].to_string())
df.to_csv(f"{OUT}/state_leg_2024_part_b.csv", index=False)
log("WROTE", len(df), "rows")
open(f"{OUT}/checks_combined.txt", "w").write("\n".join(out))
