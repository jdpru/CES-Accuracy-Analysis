"""Checks on the four 2024 federal/governor returns files. Writes CSVs to SCR/build/fed/out/."""
import re
import numpy as np
import pandas as pd
from pathlib import Path

REPO = Path("/Users/jdpruett/Repos/CES Accuracy Analysis/.claude/worktrees/2024-ces-data-validation-d84163")
SCR = Path("/private/tmp/claude-501/-Users-jdpruett-Repos-CES-Accuracy-Analysis--claude-worktrees-2024-ces-data-validation-d84163/65f05fb8-58b6-4a58-9b90-b4e337bcb08c/scratchpad")
RET = REPO / "data/Benchmarks/Election Returns"
FED = SCR / "raw/2024_returns/federal"
DL = SCR / "raw/fed_build_dl"
OUT = SCR / "build/fed/out"
pairs = {
    "pres": ("President_Returns_2008_2020.xlsx", "President_Returns_2024.xlsx"),
    "sen": ("US_Senate_Returns_2006_2022.xlsx", "US_Senate_Returns_2024.xlsx"),
    "house": ("US_House_Returns_2006_2022.xlsx", "US_House_Returns_2024.xlsx"),
    "gov": ("Governor_Returns_2006_2022.xlsx", "Governor_Returns_2024.xlsx"),
}
N = {}
print("== 1. schema (pandas)")
for k, (o, n) in pairs.items():
    a = pd.read_excel(RET / o)
    b = pd.read_excel(RET / n)
    N[k] = b
    so, sn = pd.ExcelFile(RET / o).sheet_names, pd.ExcelFile(RET / n).sheet_names
    print(k, "names/order identical:", list(a.columns) == list(b.columns), "| sheets", so, sn)
    for c in a.columns:
        if a[c].dtype != b[c].dtype:
            print("   dtype differs:", c, a[c].dtype, "->", b[c].dtype, "| old NaN:", a[c].isna().sum(), "new NaN:", b[c].isna().sum())

print("\n== 2. party_simplified values")
for k, b in N.items():
    print(k, b.party_simplified.value_counts(dropna=False).to_dict())
    assert set(b.party_simplified) <= {"DEM", "REP", "OTHER"} and b.party_simplified.notna().all()

print("\n== 3. flags: no NA, values")
for k, b in N.items():
    for c in ["special", "concurrent_special", "writein", "Incumbent"]:
        if c in b:
            print(k, c, b[c].dtype, b[c].value_counts(dropna=False).to_dict())
            if c != "Incumbent": assert b[c].notna().all()

print("\n== 4. President: one DEM and one REP per state; district; non-vote rows")
p = N["pres"]
g = p.groupby("state").party_simplified.agg(lambda s: ((s == "DEM").sum(), (s == "REP").sum()))
print("states:", p.state.nunique(), "| all (1,1):", (g == (1, 1)).all())
print("district values:", p.district.unique())
nonvote = ["OVER VOTE", "OVERVOTE", "OVERVOTES", "OVER VOTES", "BLANK VOTE", "BLANK VOTES", "UNDERVOTES", "VOID", "VOID VOTE"]
nv = p[p.candidate.isin(nonvote)]
print("rows left for drop_president_nonvotes():", nv[["state_abs", "candidate", "candidatevotes"]].values.tolist())
left = p[~p.candidate.isin(nonvote) & p.candidate.str.contains("BLANK VOTE|UNDER ?VOTE|OVER ?VOTE|VOID|SPOIL|SCATTER")]
print("other non-vote-like strings:", left[["state_abs", "candidate", "candidatevotes"]].values.tolist())
print("candidates with CR/LF or double spaces:", p.candidate[p.candidate.str.contains(r"[\r\n]|  ")].tolist())
# duplicate candidate strings within a state (collapse_fusion_lines sums by string)
dup = p[p.duplicated(["state", "candidate"], keep=False)]
print("duplicate (state, candidate) strings:", dup[["state_abs", "candidate"]].values.tolist())

print("\n== 5. President vs FEC")
fec = pd.read_excel(FED / "US_president_state_fec.xlsx", header=0)
fec = fec[fec.STATE.astype(str).str.fullmatch(r"[A-Z]{2}")].copy()
fec_tot = fec.set_index("STATE")["TOTAL VOTES"].astype(int)
fec_h = fec.set_index("STATE")["HARRIS"].astype(int)
fec_t = fec.set_index("STATE")["TRUMP"].astype(int)
pv = p[~p.candidate.isin(nonvote)]
ours = pv.groupby("state_abs").candidatevotes.sum()
dem = p[p.party_simplified == "DEM"].set_index("state_abs").candidatevotes
rep = p[p.party_simplified == "REP"].set_index("state_abs").candidatevotes
cmp_ = pd.DataFrame({"ours_candidate_votes": ours, "fec_total": fec_tot, "ours_harris": dem, "fec_harris": fec_h, "ours_trump": rep, "fec_trump": fec_t})
cmp_["diff"] = cmp_.ours_candidate_votes - cmp_.fec_total
cmp_["pct"] = 100 * cmp_["diff"] / cmp_.fec_total
cmp_["harris_diff"] = cmp_.ours_harris - cmp_.fec_harris
cmp_["trump_diff"] = cmp_.ours_trump - cmp_.fec_trump
fec_cands = [c for c in fec.columns if c not in ("STATE", "ELECTORAL VOTES", "ELECTORAL VOTE: TRUMP (R)", "ELECTORAL VOTE: HARRIS (D)", "TOTAL VOTES")]
cmp_["fec_sum_of_cells"] = fec.set_index("STATE")[fec_cands].apply(pd.to_numeric, errors="coerce").sum(axis=1).astype(int)
cmp_.to_csv(OUT / "pres_vs_fec.csv")
print("exact total:", (cmp_["diff"] == 0).sum(), "of", len(cmp_), "| Harris exact:", (cmp_.harris_diff == 0).sum(), "| Trump exact:", (cmp_.trump_diff == 0).sum())
print(cmp_[cmp_["diff"] != 0].to_string())

print("\n== 6. Senate vs raw MEDSL V8 and certified AZ/WA")
s = N["sen"]
ms = pd.read_csv(FED / "US_senate_us_state_medsl.csv", keep_default_na=False, na_values=[""], low_memory=False)
ms = ms[ms.year == 2024]
print("MEDSL senate 2024 rows:", len(ms), "| columns:", list(ms.columns))
key = ["state_po", "special"]
m_sum = ms[~ms.candidate.str.upper().str.contains("UNDERVOTE|OVERVOTE|BLANK|VOID|SPOIL")].groupby(key).candidatevotes.sum()
o_sum = s.groupby(["state_abs", "special"]).candidatevotes.sum()
o_sum.index.names = key
sc = pd.DataFrame({"ours": o_sum, "medsl_excl_nonvote": m_sum})
sc["diff"] = sc.ours - sc.medsl_excl_nonvote
sc.to_csv(OUT / "senate_vs_medsl.csv")
print(sc[sc["diff"] != 0].to_string())
# major-candidate votes vs MEDSL
mm = ms[ms.party_simplified.isin(["DEMOCRAT", "REPUBLICAN"])].groupby(["state_po", "special", "party_simplified"]).candidatevotes.sum()
om = s[s.party_simplified.isin(["DEM", "REP"])].groupby(["state_abs", "special", "party_simplified"]).candidatevotes.sum()
om.index = om.index.set_levels(om.index.levels[2].map({"DEM": "DEMOCRAT", "REP": "REPUBLICAN"}), level=2)
om.index.names = mm.index.names
mj = pd.DataFrame({"ours_majorline": om, "medsl": mm})
mj["diff"] = mj.ours_majorline - mj.medsl
print("major-party rows differing from MEDSL party_simplified sums (expected where MEDSL folds fusion lines):")
print(mj[mj["diff"] != 0].to_string())
print("Senate totalvotes == sum:", (s.groupby(["state", "special"]).apply(lambda g: (g.totalvotes == g.candidatevotes.sum()).all())).all())
az = pd.read_csv(REPO / "notes/2024-check-results/agent_outputs/w1_sources/az_wa_senate.csv")
for _, r in az[az.xlsx_candidate.notna() & az.xlsx_votes.notna()].iterrows():
    if r.xlsx_candidate == "totalvotes":
        v = int(s[s.state_abs == r.state].totalvotes.iloc[0])
    else:
        row = s[(s.state_abs == r.state) & (s.candidate == r.xlsx_candidate)]
        v = int(row.candidatevotes.iloc[0]) if len(row) else None
    print("  certified", r.state, r.xlsx_candidate, int(r.official_votes), "file", v, "OK" if v == int(r.official_votes) else "MISMATCH")

print("\n== 7. House")
h = N["house"]
print("rows", len(h), "| districts", h.groupby(["state_abs", "district"]).ngroups, "| district dtype", h.district.dtype)
print("at-large districts:", sorted(h[h.district == 0].state_abs.unique()))
print("DC rows:", h[h.state_abs == "DC"][["candidate", "party_simplified", "candidatevotes"]].values.tolist())
tv = h.groupby(["state", "district"]).apply(lambda g: (g.totalvotes == g.candidatevotes.sum()).all())
print("totalvotes == sum in all districts:", tv.all())
g = h.groupby(["state_abs", "district"]).party_simplified.agg(lambda s: ((s == "DEM").sum(), (s == "REP").sum()))
print("districts with no DEM row:", sorted(k for k, v in g.items() if v[0] == 0))
print("districts with no REP row:", sorted(k for k, v in g.items() if v[1] == 0))
print("non-vote-like candidate strings:", h.candidate[h.candidate.str.contains(r"BLANK|VOID|OVER ?VOTE|UNDER ?VOTE|EXHAUST|SPOIL")].unique().tolist())
print("backslash/curly left:", h.candidate[h.candidate.str.contains(r"\\|[\u2018\u2019\u201c\u201d]")].tolist())
print("lowercase letters left:", h.candidate[h.candidate.str.contains(r"[a-z\u00e0-\u00ff]")].tolist())
# same candidate string on DEM and REP lines in one district (collapse would stop)
both = h[h.party_simplified.isin(["DEM", "REP"])].groupby(["state_abs", "district", "candidate"]).party_simplified.nunique()
print("candidate on both DEM and REP lines:", both[both > 1].index.tolist())
# fusion lines: every OTHER row whose string matches a DEM/REP row in the district
maj = h[h.party_simplified.isin(["DEM", "REP"])][["state_abs", "district", "candidate"]]
fl = h[h.party_simplified == "OTHER"].merge(maj, on=["state_abs", "district", "candidate"])
print("fusion (minor-line) rows matching a major-line string:", len(fl))
print("  CT/NY-5 named:", fl[fl.state_abs.eq("CT") | (fl.state_abs.eq("NY") & fl.district.eq(5))][["state_abs", "district", "candidate", "party_detailed", "candidatevotes"]].values.tolist())
print("ME-2:", h[(h.state_abs == "ME") & (h.district == 2)][["candidate", "candidatevotes", "totalvotes", "source"]].values.tolist())
print("VT/ND/MN mapped:", h[h.party_detailed.isin(["REPUBLICAN, LIBERTARIAN", "DEMOCRATIC-FARMER-LABOR", "DEMOCRATIC-NONPARTISAN LEAGUE"])][["state_abs", "district", "candidate", "party_simplified"]].values.tolist())
print("write-ins not OTHER:", h[h.writein & (h.party_simplified != "OTHER")].shape[0])
# certified: WI (WEC canvass) and ME-1 (ME SoS)
txt = (DL / "wi/wi_gen.txt").read_text()
wi = {}
for m in re.finditer(r"REPRESENTATIVE IN CONGRESS DISTRICT (\d)(.*?)Office Totals:\s+([\d,]+)\s+([^\n]*)", txt, re.S):
    nums = [int(x.replace(",", "")) for x in m.group(4).split()]
    wi[int(m.group(1))] = (int(m.group(3).replace(",", "")), nums)
print("WI certified (WEC County by County Report, 2024 General Election) vs file:")
for d_, (tot, nums) in sorted(wi.items()):
    ours_ = h[(h.state_abs == "WI") & (h.district == d_)]
    print("  WI-%d total %d file %d %s | WEC cand %s file %s" % (d_, tot, ours_.candidatevotes.sum(), "OK" if tot == ours_.candidatevotes.sum() else "DIFF",
          sorted(nums), sorted(ours_.candidatevotes.tolist())))
me1 = pd.read_excel(DL / "me/cd1_final.xlsx", header=None)
t = me1[me1[1] == "CD1 TOTALS"].iloc[0]
print("ME-1 certified (ME SoS FINAL-Corrected 20241206): Alcorn %d Pingree %d Russell %d Blank %d" % (t[2], t[3], t[4], t[5]))
print("  file:", h[(h.state_abs == "ME") & (h.district == 1)][["candidate", "candidatevotes"]].values.tolist())
# TX-18 and WI-8 specials absent
print("TX-18:", h[(h.state_abs == "TX") & (h.district == 18)][["candidate", "candidatevotes"]].values.tolist())
print("WI-8:", h[(h.state_abs == "WI") & (h.district == 8)][["candidate", "candidatevotes"]].values.tolist())

print("\n== 8. Governor")
gv = N["gov"]
print(gv.groupby("state").cand_num.apply(lambda s: sorted(s.dropna().astype(int).tolist())).to_dict())
print("totalvotes == sum:", gv.groupby("state").apply(lambda g: (g.totalvotes == g.candidatevotes.sum()).all()).all())
