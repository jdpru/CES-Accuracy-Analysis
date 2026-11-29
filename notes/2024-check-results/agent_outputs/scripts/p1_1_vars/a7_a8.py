"""A7/A8: needed-variable list vs. file vs. guide; label-text matching 2022 -> 2024; missing rates.
Usage: python -I a7_a8.py SCRATCH
"""
import sys, json, re
import pandas as pd

S = sys.argv[1]
OUT = f"{S}/out/p1_1_vars"
m24 = json.load(open(f"{S}/out/ces24_meta.json"))
m22 = json.load(open(f"{S}/out/ces22_meta.json"))
V24 = {v["name"]: v for v in m24["vars"]}
V22 = {v["name"]: v for v in m22["vars"]}

# ---- 2022 subset (AHQ L412) ----
ces22_subset = ["caseid", "inputzip_post", "votereg_f_post", "regzip_post", "commonweight", "commonpostweight", "inputstate", "inputstate_post", "cdid118", "cdid118_post", "gender4", "educ", "birthyr", "cit1", "milstat_1", "milstat_3", "CC22_361", "region", "votereg", "employ", "union", "ownhome", "faminc_new", "immstat", "hispanic", "CC22_401", "CC22_402a", "CC22_403", "CC22_411", "CC22_365_voted", "CC22_411b", "CC22_365b_voted", "CC22_412", "CC22_413", "CC22_414a", "CC22_414b", "CC22_415c", "CC22_415d", "GovCand1Name_post", "GovCand1Party_post", "GovCand2Name_post", "GovCand2Party_post", "GovCand3Name_post", "GovCand3Party_post", "SenCand1Name_post", "SenCand1Party_post", "SenCand2Name_post", "SenCand2Party_post", "SenCand3Name_post", "SenCand3Party_post", "SenCand4Name_post", "SenCand4Party_post", "AttCand1Name", "AttCand1Party", "AttCand2Name", "AttCand2Party", "AttCand3Name", "AttCand3Party", "SecCand1Name", "SecCand1Party", "SecCand2Name", "SecCand2Party", "SecCand3Name", "SecCand3Party", "HouseCand1Name_post", "HouseCand1Party_post", "HouseCand2Name_post", "HouseCand2Party_post", "HouseCand3Name_post", "HouseCand3Party_post", "HouseCand4Name_post", "HouseCand4Party_post", "HouseCand5Name_post", "HouseCand5Party_post", "HouseCand6Name_post", "HouseCand6Party_post", "HouseCand7Name_post", "HouseCand7Party_post", "HouseCand8Name_post", "HouseCand8Party_post"]


def norm(s):
    s = (s or "").lower().strip()
    s = s.replace("2022", "YYYY").replace("2024", "YYYY")
    s = s.replace("118th", "NNN").replace("119th", "NNN")
    s = re.sub(r"\s+", " ", s)
    return s


lab24 = {}
for n, v in V24.items():
    lab24.setdefault(norm(v["label"]), []).append(n)

rows = []
for n22 in ces22_subset:
    l22 = V22.get(n22, {}).get("label", "<not in 2022 meta>")
    cands = lab24.get(norm(l22), [])
    byname = n22.replace("CC22_", "CC24_").replace("cdid118", "cdid119")
    rows.append(dict(var22=n22, label22=l22, label_matches_24="; ".join(cands),
                     n_label_matches=len(cands), name_guess_24=byname,
                     name_guess_in_file=byname in V24,
                     name_guess_label24=V24.get(byname, {}).get("label", "")))
lm = pd.DataFrame(rows)
lm.to_csv(f"{OUT}/a8_label_match.csv", index=False)
pd.set_option("display.width", 250, "display.max_colwidth", 70, "display.max_rows", 200)
print(lm[["var22", "label22", "label_matches_24", "name_guess_24", "name_guess_in_file", "name_guess_label24"]].to_string())

# ---- needed 2024 list ----
needed = ["caseid", "tookpost", "inputzip_post", "votereg_f_post", "regzip_post",
          "commonweight", "commonpostweight", "vvweight", "vvweight_post",
          "inputstate", "inputstate_post", "cdid118", "cdid118_post", "cdid119", "cdid119_post",
          "gender4", "educ", "birthyr", "cit1", "milstat_1", "milstat_3", "CC24_368", "region",
          "votereg", "employ", "union", "ownhome", "faminc_new", "immstat", "hispanic",
          "CC24_401", "CC24_402a", "CC24_403", "CC24_410", "CC24_364a", "CC24_411", "CC24_365_voted",
          "CC24_411b", "CC24_365b_voted", "CC24_412", "CC24_413", "CC24_414a", "CC24_414b",
          "CC24_415c", "CC24_415d"]
for off, k in [("Gov", 3), ("Sen", 4), ("House", 8)]:   # 2022 maxima; 2024 has fewer
    for i in range(1, k + 1):
        for f in ("Name", "Party"):
            needed += [f"{off}Cand{i}{f}", f"{off}Cand{i}{f}_post"]
for i in (1, 2):
    for f in ("Name", "Party"):
        needed += [f"SenCand{i}{f}2", f"SenCand{i}{f}2_post"]
for off in ("Att", "Sec"):
    for i in range(1, 4):
        for f in ("Name", "Party"):
            needed += [f"{off}Cand{i}{f}", f"{off}Cand{i}{f}_post"]
# PresCand check
needed += ["PresCand1Name", "PresCand1Party", "PresCand2Name", "PresCand2Party"]
needed_absent = [n for n in needed if n not in V24]
print("\nNEEDED not in file:", needed_absent)
print("file vars containing 'Cand':", [n for n in V24 if "Cand" in n])
print("file vars containing 'Pres' or 'pres':", [n for n in V24 if "pres" in n.lower()])
print("file vars with 'weight':", [n for n in V24 if "weight" in n.lower()])

# ---- guide variable listing ----
g = open(f"{S}/text/guides/guide2024.txt", encoding="utf-8", errors="replace").read().splitlines()
start = [i for i, l in enumerate(g) if l.strip() == "Part III"][-1]
tok = re.compile(r"^[A-Za-z][A-Za-z0-9_]*$")
guide_vars = []
for i in range(start, len(g)):
    s = g[i].strip()
    if tok.match(s) and (("_" in s) or any(ch.isdigit() for ch in s) or s.islower()) and s not in ("N", "All"):
        guide_vars.append(s)
guide_vars = list(dict.fromkeys(guide_vars))
# also variable names mentioned in Parts I-II
pre_text = "\n".join(g[:start])
mentioned = sorted(set(re.findall(r"\b(?:CC24_[0-9a-z_]+|TS_[A-Za-z0-9_]+|[a-z]+weight[a-z_]*|tookpost|cdid1\d\d(?:_post)?)\b", pre_text)))
print("\nvar names mentioned in guide Parts I-II:", mentioned)
print("  ...not in file:", [x for x in mentioned if x not in V24])
gset = set(guide_vars)
guide_not_file = [x for x in guide_vars if x not in V24]
file_not_guide = [n for n in V24 if n not in gset]
print("\nguide listing vars:", len(guide_vars))
print("guide\\file:", guide_not_file)
fng = [n for n in file_not_guide if not n.startswith("page_") and not n.endswith("_t")]
print("file\\guide (excluding page_*_timing and *_t open text):", fng)
print("needed\\guide:", [n for n in needed if n in V24 and n not in gset])
pd.DataFrame({"var": guide_not_file}).to_csv(f"{OUT}/a7_guide_not_file.csv", index=False)
pd.DataFrame({"var": file_not_guide, "label": [V24[n]["label"] for n in file_not_guide]}).to_csv(f"{OUT}/a7_file_not_guide.csv", index=False)

# ---- missing rates among tookpost == 2 (Yes) ----
present = [n for n in needed if n in V24]
d = pd.read_parquet(f"{S}/out/ces24.parquet", columns=present)
post = d[d.tookpost == 2]
mr = []
for n in present:
    x = post[n]
    if x.dtype == object or str(x.dtype) == "string":
        miss = x.isna() | (x.astype("string").str.strip() == "")
    else:
        miss = x.isna()
    mr.append(dict(var=n, label=V24[n]["label"], n_post=len(post), n_missing=int(miss.sum()),
                   pct_missing=round(100 * miss.mean(), 2), in_guide=n in gset))
mr = pd.DataFrame(mr)
mr.to_csv(f"{OUT}/a7_missing_rates_tookpost2.csv", index=False)
print(mr.to_string())
