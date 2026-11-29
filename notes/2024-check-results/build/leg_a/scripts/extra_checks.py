import re, sys, json, unicodedata
import pandas as pd
o = pd.read_csv(sys.argv[1])
def norm(n):
    n = unicodedata.normalize("NFKD", str(n)).encode("ascii", "ignore").decode().lower()
    n = re.sub(r"\b(jr|sr|ii|iii|iv)\b\.?", "", n)
    n = re.sub(r"\"[^\"]*\"|\([^)]*\)", "", n)
    n = re.sub(r"[^a-z ]", "", n)
    t = [w for w in n.split() if len(w) > 1]
    return (t[0] if t else "", t[-1] if t else "")
o["nk"] = o.candidate.map(norm)
# E2: within a contest, rows whose normalized first+last name match but raw strings differ
res = []
for (st, od), g in o.groupby(["state", "office_district"]):
    for k, gg in g.groupby("nk"):
        if gg.candidate.nunique() > 1 and k != ("", ""):
            res.append((st, od, list(gg.candidate.unique()), list(gg.party_original.unique())))
print("E2 near-duplicate names within a contest:", len(res))
for r in res: print("  ", r)
# same last name, different first, with a major and a minor line (possible variant like 'Bill'/'William')
res2 = []
for (st, od), g in o.groupby(["state", "office_district"]):
    g = g[~g.party_simplified.isin(["Write-In"])]
    maj = g[g.party_simplified.isin(["Democrat", "Republican"])]
    mino = g[~g.party_simplified.isin(["Democrat", "Republican"])]
    for _, m in mino.iterrows():
        hit = maj[(maj.nk.map(lambda x: x[1]) == m.nk[1]) & (maj.candidate != m.candidate)]
        if len(hit):
            res2.append((st, od, m.candidate, m.party_original, list(hit.candidate)))
print("minor-line rows sharing a last name with a D/R row (review):", len(res2))
for r in res2: print("  ", r)
# E8 duplicates
dup = o[o.duplicated(["state", "office_district", "candidate", "party_original"], keep=False)]
print("E8 duplicate rows:", len(dup))
# within a contest, D+R lines for the same candidate string
x = o.groupby(["state", "office_district", "candidate"]).party_simplified.agg(lambda s: set(s))
print("same string on both D and R lines:", [(k, v) for k, v in x.items() if {"Democrat", "Republican"} <= v])
# contests with no candidates / zero votes
z = o[o.votes.notna()].groupby(["state", "office_district"]).votes.sum()
print("contests with 0 total votes:", list(z[z == 0].index))
# special/unexpired leftovers
print("district strings mentioning special/unexpired:", o[o.office_district.str.contains("pecial|nexpired|Historical", na=False)].office_district.unique())
