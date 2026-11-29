"""B12: pre-wave early-vote and intent reports vs post-wave vote reports (fyi; rule 3 uses post)."""
import os

import pandas as pd

from common import OUT, load_ces, post_citizen

pd.set_option("display.width", 250, "display.max_rows", 300)

name_cols = []
for k in range(1, 4):
    name_cols += [f"SenCand{k}Name", f"SenCand{k}Name_post", f"GovCand{k}Name", f"GovCand{k}Name_post"]
for k in range(1, 6):
    name_cols += [f"HouseCand{k}Name", f"HouseCand{k}Name_post"]
items = ["CC24_364a", "CC24_364b", "CC24_365_voted", "CC24_365", "CC24_366_voted", "CC24_366",
         "CC24_367_voted", "CC24_367", "CC24_410", "CC24_411", "CC24_412", "CC24_413", "CC24_403"]
d = post_citizen(load_ces(24, ["tookpost", "inputstate", "inputstate_post", "immstat", "cdid119",
                               "cdid119_post"] + name_cols + items))


def norm(s):
    return s.astype(str).str.upper().str.replace(r"[^A-Z ]", "", regex=True).str.split().str.join(" ")


def map_slots(df, var, slots, other_codes, prefix, suffix):
    out = pd.Series(pd.NA, index=df.index, dtype="object")
    for k in slots:
        m = df[var] == k
        out[m] = norm(df.loc[m, f"{prefix}{k}Name{suffix}"])
    out[df[var].isin(other_codes)] = "OTHER"
    return out


res = []
detail = []


def compare(label, pre, post, df):
    both = pre.notna() & post.notna()
    dis = both & (pre != post)
    res.append(dict(comparison=label, n_both=int(both.sum()), n_disagree=int(dis.sum()),
                    share=round(dis.sum() / max(both.sum(), 1), 4)))
    x = pd.DataFrame({"state": df.STATE, "pre": pre, "post": post})[dis]
    x["comparison"] = label
    detail.append(x)


# President
pmap_pre = {1: "HARRIS", 2: "TRUMP", 3: "OTHER"}
pmap_post = {1: "HARRIS", 2: "TRUMP", 3: "OTHER", 4: "OTHER", 5: "OTHER", 6: "OTHER", 8: "OTHER"}
compare("President: CC24_364a (pre early vote) vs CC24_410",
        d.CC24_364a.map(pmap_pre), d.CC24_410.map(pmap_post), d)
compare("President: CC24_364b (pre intent) vs CC24_410",
        d.CC24_364b.map(pmap_pre), d.CC24_410.map(pmap_post), d)
# Senate
compare("Senate: CC24_365_voted (pre early vote) vs CC24_411",
        map_slots(d, "CC24_365_voted", [1, 2, 3], [7], "SenCand", ""),
        map_slots(d, "CC24_411", [1, 2, 3], [5], "SenCand", "_post"), d)
compare("Senate: CC24_365 (pre intent) vs CC24_411",
        map_slots(d, "CC24_365", [1, 2, 3], [7], "SenCand", ""),
        map_slots(d, "CC24_411", [1, 2, 3], [5], "SenCand", "_post"), d)
# Governor
compare("Governor: CC24_366_voted (pre early vote) vs CC24_413",
        map_slots(d, "CC24_366_voted", [1, 2], [7], "GovCand", ""),
        map_slots(d, "CC24_413", [1, 2, 3], [4], "GovCand", "_post"), d)
compare("Governor: CC24_366 (pre intent) vs CC24_413",
        map_slots(d, "CC24_366", [1, 2, 3], [7], "GovCand", ""),
        map_slots(d, "CC24_413", [1, 2, 3], [4], "GovCand", "_post"), d)
# House (pre names are pre-wave district; restrict to respondents whose pre and post CD agree)
same_cd = d.cdid119 == d.cdid119_post
hpre = map_slots(d, "CC24_367_voted", [1, 2, 3, 4, 5], [10], "HouseCand", "")
hpost = map_slots(d, "CC24_412", [1, 2, 3, 4, 5], [10], "HouseCand", "_post")
compare("House: CC24_367_voted (pre early vote) vs CC24_412 [same CD pre/post]",
        hpre.where(same_cd), hpost.where(same_cd), d)
compare("House: CC24_367 (pre intent) vs CC24_412 [same CD pre/post]",
        map_slots(d, "CC24_367", [1, 2, 3, 4, 5], [10], "HouseCand", "").where(same_cd),
        hpost.where(same_cd), d)
r = pd.DataFrame(res)
print(r.to_string())
r.to_csv(os.path.join(OUT, "b12_prepost_summary.csv"), index=False)
det = pd.concat(detail)
det.to_csv(os.path.join(OUT, "b12_prepost_disagreements.csv"), index=False)
print(det.groupby(["comparison", "pre", "post"]).size().sort_values(ascending=False).head(25))
# Early-vote by state
ev = det[det.comparison.str.contains("early")]
print(ev.groupby(["comparison", "state"]).size().sort_values(ascending=False).head(15))
print("CD changed pre->post:", int((~same_cd & d.cdid119_post.notna()).sum()))
