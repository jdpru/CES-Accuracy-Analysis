"""A9 part 1: value labels + observed codes for needed numeric vars, vs CODEBOOK sheet 22.
Usage: python -I a9_labels.py SCRATCH CODEBOOK_PATH
"""
import sys, json
import pandas as pd, openpyxl

S, CB = sys.argv[1], sys.argv[2]
OUT = f"{S}/out/p1_1_vars"
m24 = json.load(open(f"{S}/out/ces24_meta.json"))
m22 = json.load(open(f"{S}/out/ces22_meta.json"))
V24 = {v["name"]: v for v in m24["vars"]}; VL24 = m24["value_labels"]
V22 = {v["name"]: v for v in m22["vars"]}; VL22 = m22["value_labels"]

num_needed = ["tookpost", "gender4", "educ", "cit1", "milstat_1", "milstat_3", "CC24_368", "region", "votereg",
              "employ", "union", "ownhome", "faminc_new", "immstat", "hispanic", "CC24_401", "CC24_402a",
              "CC24_403", "CC24_410", "CC24_364a", "CC24_411", "CC24_365_voted", "CC24_411b", "CC24_365b_voted",
              "CC24_412", "CC24_413", "CC24_414a", "CC24_414b", "CC24_415c", "CC24_415d", "votereg_post",
              "votereg_f_post", "mena", "race", "inputstate", "inputstate_post"]
map22 = {"CC24_368": "CC22_361"}
d = pd.read_parquet(f"{S}/out/ces24.parquet", columns=num_needed)
d22 = pd.read_parquet(f"{S}/out/ces22.parquet", columns=[c for c in [map22.get(n, n.replace("CC24_", "CC22_")) for n in num_needed] if c in V22])

rows = []
for n in num_needed:
    vl = VL24.get(V24[n]["vallab"], {})
    obs = d[n].value_counts(dropna=False)
    n22 = map22.get(n, n.replace("CC24_", "CC22_"))
    vl22 = VL22.get(V22.get(n22, {}).get("vallab", ""), {}) if n22 in V22 else {}
    obs22 = d22[n22].value_counts(dropna=False) if n22 in d22 else pd.Series(dtype=float)
    codes = sorted(set(list(vl.keys()) + [str(int(k)) for k in obs.index if pd.notna(k)]) | set(vl22.keys()), key=lambda x: float(x))
    for c in codes:
        rows.append(dict(var24=n, code=c, label24=vl.get(c, ""), n24=int(obs.get(float(c), 0)),
                         var22=n22 if n22 in V22 else "", label22=vl22.get(c, ""), n22=int(obs22.get(float(c), 0)) if len(obs22) else 0,
                         unlabeled_obs24=(c not in vl and obs.get(float(c), 0) > 0),
                         label_changed=(c in vl and c in vl22 and vl[c].strip().lower() != vl22[c].strip().lower().replace("2022", "2024"))))
    rows.append(dict(var24=n, code="NaN", label24="(missing)", n24=int(d[n].isna().sum()), var22=n22, label22="",
                     n22=int(d22[n22].isna().sum()) if n22 in d22 else 0, unlabeled_obs24=False, label_changed=False))
lab = pd.DataFrame(rows)
lab.to_csv(f"{OUT}/a9_value_labels_freqs.csv", index=False)
pd.set_option("display.width", 250, "display.max_colwidth", 60, "display.max_rows", 2000)
print(lab[lab.unlabeled_obs24 | lab.label_changed | ((lab.label22 == "") & (lab.label24 != "") & (lab.code != "NaN")) | ((lab.label24 == "") & (lab.label22 != ""))].to_string())

# ---- CODEBOOK sheet 22 vs 2024 labels ----
wb = openpyxl.load_workbook(CB, read_only=True, data_only=True)
ws = wb["22"]
cb = []
cur = None
for i, r in enumerate(ws.iter_rows(values_only=True), 1):
    r = list(r) + [None] * 15
    if i <= 2:
        continue
    if r[7] is not None and str(r[7]).strip():
        cur = dict(row=i, mother=r[6], rc=r[7])
        continue
    if cur and r[9] is not None and cur["mother"]:
        cb.append(dict(cb_row=i, mother22=cur["mother"], rc=cur["rc"], code=str(r[9]).replace(".0", ""),
                       existing22=r[10], new=r[11]))
cb = pd.DataFrame(cb)
out = []
for _, x in cb.iterrows():
    m = x.mother22
    n24 = {"CC22_361": "CC24_368"}.get(m, m.replace("CC22_", "CC24_"))
    vl = VL24.get(V24.get(n24, {}).get("vallab", ""), {}) if n24 in V24 else None
    l24 = None if vl is None else vl.get(x.code)
    out.append(dict(**x, var24=n24, in_file24=n24 in V24, label24=l24,
                    mismatch=(vl is not None and (l24 is None or str(l24).strip().lower().replace("2024", "2022") != str(x.existing22).strip().lower().replace("â\x80\x93", "–")))))
cbo = pd.DataFrame(out)
cbo.to_csv(f"{OUT}/a9_codebook22_vs_24labels.csv", index=False)
print("\n=== CODEBOOK 22 rows whose code/label differs in 2024 ===")
print(cbo[cbo.mismatch | ~cbo.in_file24][["cb_row", "mother22", "rc", "code", "existing22", "new", "var24", "label24"]].to_string())
# 2024 codes not in codebook 22
print("\n=== 2024 labelled codes absent from CODEBOOK 22 block ===")
for (m, rc), g in cbo.groupby(["mother22", "rc"]):
    n24 = g.var24.iloc[0]
    if n24 not in V24:
        continue
    vl = VL24.get(V24[n24]["vallab"], {})
    extra = {k: v for k, v in vl.items() if k not in set(g.code) and v not in ("skipped", "not asked")}
    obs = set(str(int(k)) for k in pd.read_parquet(f"{S}/out/ces24.parquet", columns=[n24])[n24].dropna().unique())
    unl = obs - set(g.code)
    if extra or unl:
        print(m, rc, "->", n24, "| labelled-not-in-CB:", extra, "| observed-not-in-CB:", sorted(unl, key=float))
