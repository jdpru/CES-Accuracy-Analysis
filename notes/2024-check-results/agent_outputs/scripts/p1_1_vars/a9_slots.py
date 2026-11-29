"""A9 part 2: per-state slot checks for vote items (post-wave respondents, tookpost==2).
Usage: python -I a9_slots.py SCRATCH
"""
import sys
import pandas as pd

S = sys.argv[1]
OUT = f"{S}/out/p1_1_vars"
FIPS = {1:'AL',2:'AK',4:'AZ',5:'AR',6:'CA',8:'CO',9:'CT',10:'DE',11:'DC',12:'FL',13:'GA',15:'HI',16:'ID',17:'IL',18:'IN',19:'IA',20:'KS',21:'KY',22:'LA',23:'ME',24:'MD',25:'MA',26:'MI',27:'MN',28:'MS',29:'MO',30:'MT',31:'NE',32:'NV',33:'NH',34:'NJ',35:'NM',36:'NY',37:'NC',38:'ND',39:'OH',40:'OK',41:'OR',42:'PA',44:'RI',45:'SC',46:'SD',47:'TN',48:'TX',49:'UT',50:'VT',51:'VA',53:'WA',54:'WV',55:'WI',56:'WY'}
items = {
    "CC24_411":  ("Sen", "_post", {1: 1, 2: 2, 3: 3}, ""),
    "CC24_411b": ("Sen", "2_post", {1: 1, 2: 2}, "2"),
    "CC24_412":  ("House", "_post", {1: 1, 2: 2, 3: 3, 4: 4, 5: 5}, ""),
    "CC24_413":  ("Gov", "_post", {1: 1, 2: 2, 3: 3}, ""),
    "CC24_414a": ("Att", "", {1: 1, 2: 2, 3: 3}, ""),
    "CC24_414b": ("Sec", "", {1: 1, 2: 2, 3: 3}, ""),
}
cols = ["tookpost", "inputstate_post", "cdid119_post", "caseid"] + list(items) + ["CC24_410", "CC24_415c", "CC24_415d"]
namecols = []
for it, (off, suf, slots, _) in items.items():
    for k in slots:
        if off == "Sen" and suf == "2_post":
            namecols += [f"SenCand{k}Name2_post", f"SenCand{k}Party2_post"]
        else:
            namecols += [f"{off}Cand{k}Name{suf}", f"{off}Cand{k}Party{suf}"]
d = pd.read_parquet(f"{S}/out/ces24.parquet", columns=list(dict.fromkeys(cols + namecols)))
p = d[d.tookpost == 2].copy()
p["st"] = p.inputstate_post.map(FIPS)

def blank(s):
    return s.isna() | s.astype("string").str.strip().isin(["", "-1", "__NA__"])

def cname(off, k, suf, f):
    return f"SenCand{k}{f}2_post" if (off == "Sen" and suf == "2_post") else f"{off}Cand{k}{f}{suf}"

empty_rows, party_rows = [], []
for it, (off, suf, slots, _) in items.items():
    for code, k in slots.items():
        nm, pt = cname(off, k, suf, "Name"), cname(off, k, suf, "Party")
        ch = p[p[it] == code]
        bad = ch[blank(ch[nm])]
        badp = ch[~blank(ch[nm]) & blank(ch[pt])]
        for st, g in bad.groupby("st"):
            empty_rows.append(dict(item=it, code=code, slot_var=nm, state=st, n=len(g), what="code chosen, slot name blank",
                                   caseids=";".join(str(int(x)) for x in g.caseid.head(10))))
        for st, g in badp.groupby("st"):
            empty_rows.append(dict(item=it, code=code, slot_var=pt, state=st, n=len(g), what="code chosen, name present, party blank",
                                   caseids=";".join(str(int(x)) for x in g.caseid.head(10))))
    # slot party order per state: distribution of party strings by slot among respondents with that slot filled
    for st, g in p.groupby("st"):
        rec = dict(item=it, state=st)
        for k in slots:
            nm, pt = cname(off, k, suf, "Name"), cname(off, k, suf, "Party")
            filled = g[~blank(g[nm])]
            vc = filled[pt].fillna("<NA>").value_counts()
            rec[f"slot{k}_party"] = "; ".join(f"{a}:{b}" for a, b in vc.items())
            rec[f"slot{k}_names"] = "; ".join(f"{a}:{b}" for a, b in filled[nm].value_counts().head(4).items()) if off != "House" else f"{filled[nm].nunique()} distinct"
            rec[f"slot{k}_nfilled"] = len(filled)
        rec["n_answered"] = int(g[it].notna().sum())
        rec["n_any_slot"] = int((~blank(g[cname(off, 1, suf, "Name")])).sum())
        party_rows.append(rec)
er = pd.DataFrame(empty_rows)
pr = pd.DataFrame(party_rows)
er.to_csv(f"{OUT}/a9_chosen_code_empty_slot.csv", index=False)
pr.to_csv(f"{OUT}/a9_slot_party_by_state.csv", index=False)
pd.set_option("display.width", 300, "display.max_colwidth", 200, "display.max_rows", 500)
print("=== chosen code with blank slot ===")
print(er.to_string() if len(er) else "none")

# slot-1 Dem / slot-2 Rep assumption
def first_party(s):
    return s.split(":")[0] if isinstance(s, str) and s else ""
print("\n=== states where slot1 is not Democratic or slot2 not Republican (statewide items) ===")
for it in ["CC24_411", "CC24_411b", "CC24_413", "CC24_414a", "CC24_414b"]:
    sub = pr[(pr["item"] == it) & (pr.slot1_nfilled > 0)]
    for _, r in sub.iterrows():
        s1, s2 = r.slot1_party, r.slot2_party
        multi = any((isinstance(x, str) and ";" in x) for x in [s1, s2])
        if not (first_party(s1).startswith("Democrat") and first_party(s2) == "Republican") or multi:
            print(it, r.state, "| s1:", s1, "|", r.slot1_names, "|| s2:", s2, "|", r.slot2_names,
                  "|| s3:", r.get("slot3_party", ""), r.get("slot3_names", ""), "| n_ans", r.n_answered)
print("\n=== statewide items: states with responses but slot1 never filled, or filled but no responses ===")
for it in ["CC24_411", "CC24_411b", "CC24_413", "CC24_414a", "CC24_414b"]:
    sub = pr[pr["item"] == it]
    print(it, "states with slot1 filled:", sorted(sub[sub.slot1_nfilled > 0].state.tolist()))
    x = sub[(sub.n_answered > 0) & (sub.slot1_nfilled == 0)]
    if len(x): print("   answered w/o slot:", x[["state", "n_answered"]].to_dict("records"))
# House: per state, party string in slot1/slot2 across districts
print("\n=== House slot party distribution, all states pooled ===")
for k in range(1, 6):
    nm, pt = f"HouseCand{k}Name_post", f"HouseCand{k}Party_post"
    f = p[~blank(p[nm])]
    print(k, f[pt].fillna("<NA>").value_counts().to_dict())
# House districts where slot1 is not Democratic or slot2 not Republican
h = p[~blank(p.HouseCand1Name_post)].groupby(["st", "cdid119_post"]).agg(
    s1=("HouseCand1Party_post", lambda x: "; ".join(sorted(set(x.dropna())))),
    s2=("HouseCand2Party_post", lambda x: "; ".join(sorted(set(x.dropna())))),
    n1=("HouseCand1Name_post", lambda x: "; ".join(sorted(set(x.dropna())))),
    n2=("HouseCand2Name_post", lambda x: "; ".join(sorted(set(x.dropna())))),
    nresp=("caseid", "size")).reset_index()
odd = h[~(h.s1.str.startswith("Democrat") & (h.s2 == "Republican"))]
odd.to_csv(f"{OUT}/a9_house_districts_nonstandard_slot_order.csv", index=False)
print("\nHouse districts (post state x cdid119_post):", len(h), "nonstandard slot1/slot2:", len(odd))
print(odd.to_string())
multi = h[h.n1.str.contains(";") | h.n2.str.contains(";")]
print("\nHouse districts with >1 distinct slot-1 or slot-2 name:", len(multi))
print(multi.head(40).to_string())
