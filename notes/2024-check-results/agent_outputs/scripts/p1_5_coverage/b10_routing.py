"""B10: NA rate on each vote item among post-wave self-reported voters, by state, 2024 vs 2022."""
import os
import re

import pandas as pd

from common import ITEMS, OUT, SCRATCH, load_ces, meta, post_citizen

pd.set_option("display.width", 250, "display.max_rows", 800)

d24 = post_citizen(load_ces(24, ["tookpost", "inputstate", "inputstate_post", "immstat", "CC24_401"]
                            + [v[0] for v in ITEMS.values()]))
d22 = post_citizen(load_ces(22, ["tookpost", "inputstate", "inputstate_post", "immstat", "CC22_401"]
                            + [v[1] for v in ITEMS.values() if v[1]]))
v24 = d24[d24.CC24_401 == 5]
v22 = d22[d22.CC22_401 == 5]
print("voters 2024", len(v24), "voters 2022", len(v22))

rows = []
for office, (a, b, s24, s22, stem) in ITEMS.items():
    for st in sorted(set(v24.STATE.dropna())):
        g = v24[v24.STATE == st]
        r = dict(state=st, office=office, var24=a, n_voters24=len(g),
                 asked24=int(g[a].notna().sum()), nan24=int(g[a].isna().sum()),
                 nonsub24=int((~g[a].isin(s24)).sum()))
        if b:
            h = v22[v22.STATE == st]
            r.update(var22=b, n_voters22=len(h), asked22=int(h[b].notna().sum()),
                     nan22=int(h[b].isna().sum()),
                     nonsub22=int((~h[b].isin(s22 if s22 else s24)).sum()))
        rows.append(r)
t = pd.DataFrame(rows)
for y in ("24", "22"):
    t[f"nan_rate{y}"] = t[f"nan{y}"] / t[f"n_voters{y}"]
    t[f"nonsub_rate{y}"] = t[f"nonsub{y}"] / t[f"n_voters{y}"]
# Compare only blocks where the item was asked in both years (asked > 0 both years)
both = t[(t.asked24 > 0) & (t.asked22 > 0)].copy()
both["flag_nan"] = (both.nan_rate24 > 2 * both.nan_rate22) & (both.nan_rate24 - both.nan_rate22 > 0.02)
both["flag_nonsub"] = (both.nonsub_rate24 > 2 * both.nonsub_rate22) & (both.nonsub_rate24 - both.nonsub_rate22 > 0.02)
t = t.merge(both[["state", "office", "flag_nan", "flag_nonsub"]], on=["state", "office"], how="left")
t.to_csv(os.path.join(OUT, "b10_na_rates.csv"), index=False)

cols = ["state", "office", "n_voters24", "asked24", "nan_rate24", "nonsub_rate24", "n_voters22",
        "asked22", "nan_rate22", "nonsub_rate22", "flag_nan", "flag_nonsub"]
print(t[(t.flag_nan == True) | (t.flag_nonsub == True)][cols].round(3).to_string())

# national summary by office
summ = t.groupby("office")[["n_voters24", "nan24", "nonsub24", "n_voters22", "nan22", "nonsub22"]].sum()
print(summ)

# Asked-in-state but NaN among voters: per office, states asked, nan rate within asked states
for office in ITEMS:
    x = t[(t.office == office) & (t.asked24 > 0)]
    print(office, "states asked", len(x), "nan among voters in asked states",
          round(x.nan24.sum() / x.n_voters24.sum(), 4),
          "max state", x.loc[x.nan_rate24.idxmax(), "state"] if len(x) else None,
          round(x.nan_rate24.max(), 3) if len(x) else None)

# label search
pat = re.compile(r"straight|ticket|party[- ]?line|party ticket|all (the )?(democrat|republican)", re.I)
for y in (24, 22):
    m = meta(y)
    hits = [(v["name"], v["label"]) for v in m["vars"] if v["label"] and pat.search(v["label"])]
    vl_hits = [(k, c, l) for k, labs in m["value_labels"].items() for c, l in labs.items() if pat.search(str(l))]
    print(y, "var-label hits:", hits)
    print(y, "value-label hits:", vl_hits[:20])
for f in ["questionnaire2024_pre.txt", "questionnaire2024_post.txt", "guide2024.txt"]:
    p = os.path.join(SCRATCH, "text", "guides", f)
    if os.path.exists(p):
        txt = open(p, errors="ignore").read().splitlines()
        h = [(i + 1, l.strip()[:150]) for i, l in enumerate(txt) if pat.search(l)]
        print(f, len(h), h[:15])
