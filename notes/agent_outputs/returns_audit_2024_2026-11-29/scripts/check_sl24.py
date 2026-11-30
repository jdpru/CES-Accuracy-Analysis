"""Structural checks 1-7 on State_Legislative_and_Constitutional_Offices_2024.xlsx.
Writes one hit list per check to out/sl24_<check>.csv and a hit-count table to out/sl24_hits.csv."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common24 import *

d = prep("sl24")
d["nn"] = d.cand.map(normname); d["sn"] = d.cand.map(surname)
d["dk"] = [normdist(o, s) for o, s in zip(d.office_district, d.state)]
a = analysis_rows(d)
H = []  # (check, rule, hits)
def hit(check, rule, df_or_n, name=None):
    n = df_or_n if isinstance(df_or_n, (int, np.integer)) else save(df_or_n, name or check)
    H.append(dict(check=check, rule=rule, hits=int(n))); print(f"{check:6s} {int(n):6d}  {rule}")

C = ["state", "office", "office_district"]
g = d.groupby(C, dropna=False)
d["c_rows"] = g.xrow.transform("count"); d["c_sum"] = g.votes.transform("sum")
d["c_nonwi"] = d.groupby(C, dropna=False).wi.transform(lambda s: (~s).sum())

# ---------- 1 duplicates
key = ["state", "election_date", "office", "office_district", "district", "candidate", "party_original", "votes"]
hit("1a", "exact duplicate rows (state, date, office, office_district, district, candidate, party_original, votes)",
    d[d.duplicated(key, keep=False)].sort_values(key)[COLS])
nw = d[~d.wi].copy()
gg = nw.groupby(C + ["nn"], dropna=False)
nw["n"] = gg.xrow.transform("count"); nw["npo"] = gg.po.transform("nunique"); nw["nv"] = gg.votes.transform("nunique")
nw["ncs"] = gg.candidate.transform("nunique")
m = nw[nw.n > 1]
hit("1b", "same normalized candidate twice in a contest with the same party_original (non-write-in)", m[m.npo < m.n][COLS], "1b_same_cand_same_party")
hit("1b2", "fusion lines (same candidate, different party_original) - listed, not errors", m[m.npo == m.n][COLS + ["nv"]], "1b_fusion_lines")
hit("1b3", "fusion lines with identical votes on two lines", m[(m.npo == m.n) & (m.nv < m.n)][COLS], "1b_fusion_identical_votes")
hit("1b4", "fusion lines whose candidate strings are not byte-identical (fusion rule groups by exact string)",
    m[m.ncs > 1][COLS + ["nn"]], "1b_fusion_name_mismatch")
x = d[(~d.wi) & (d.votes >= 50)]
gx = x.groupby(["state", "votes"])
x = x.assign(n=gx.xrow.transform("count"), nc=gx.office_district.transform("nunique"))
hit("1c", "identical vote count (>=50) in two different contests of the same state (any candidates)",
    x[(x.n > 1) & (x.nc > 1)].sort_values(["state", "votes"])[COLS], "1c_identical_votes_diff_contest")
xs = x[(x.n > 1) & (x.nc > 1)]
xs = xs[xs.duplicated(["state", "votes", "sn"], keep=False)]
hit("1c2", "same surname and identical votes (>=50) in two different contests (row copied between contests)", xs[COLS], "1c_same_surname_votes_diff_contest")
# whole-contest vote vectors identical across contests
vec = d[d.votes.notna()].groupby(C).votes.apply(lambda s: tuple(sorted(s))).reset_index()
vec = vec[vec.votes.map(len) >= 2]
hit("1c3", "two contests with identical sorted vote vectors (>=2 rows)", vec[vec.duplicated(["state", "votes"], keep=False)], "1c_identical_contest_vectors")
# copies of federal / statewide 2024 rows (same state, votes >= 100)
fed = []
for k, vc in [("house24", "candidatevotes"), ("senate24", "candidatevotes"), ("gov24", "candidatevotes"), ("pres24", "candidatevotes")]:
    f = load(k); f = f.assign(src=k, sn=f.candidate.astype(str).map(surname), st=f.state.astype(str).str.title())
    fed.append(f[["src", "st", "sn", vc, "candidate"]].rename(columns={vc: "v", "candidate": "fed_candidate"}))
fed = pd.concat(fed); fed = fed[fed.v >= 100]
j = d[(d.votes >= 100)].merge(fed, left_on=["state", "votes"], right_on=["st", "v"])
hit("1c4", "state-legislative row with the same state and vote count (>=100) as a federal/governor 2024 row", j[COLS + ["src", "fed_candidate"]], "1c_matches_federal_row")
gd = d.groupby(["state", "office", "dk"]).office_district.nunique()
mm = gd[gd > 1].reset_index()
rows = []
for r in mm.itertuples():
    z = d[(d.state == r.state) & (d.office == r.office) & (d.dk == r.dk)]
    rows.append(dict(state=r.state, office=r.office, dk=r.dk, labels=" || ".join(map(str, z.office_district.unique())), n_rows=len(z)))
hit("1d", "one district under two label spellings (normalized key)", pd.DataFrame(rows), "1d_label_variants")
xf = d[~d.wi]; gf = xf.groupby(["state", "office", "district", "sn"])
hit("1f", "same surname in the same district number under two office_district labels",
    xf[gf.office_district.transform("nunique") > 1].sort_values(["state", "office", "district", "sn"])[COLS], "1f_same_surname_two_labels")

# ---------- 2 aggregates / non-votes
hit("2a", "row equal to the sum of the other rows in its contest (>=3 rows)",
    d[(d.c_rows >= 3) & (d.votes > 0) & np.isclose(d.votes * 2, d.c_sum)][COLS], "2a_row_eq_sum_rest")
d["t_sum"] = d.groupby(["state", "office"]).votes.transform("sum")
hit("2b", "row equal to the rest of its chamber", d[(d.votes > 0) & np.isclose(d.votes * 2, d.t_sum)][COLS], "2b_row_eq_rest_chamber")
nv = d[d.cand.str.contains(NV_RE) | d.po.str.contains(NV_RE)]
hit("2c", "non-vote label in candidate or party_original (blank, over/under, void, total, ballots cast, times counted, registered ...)", nv[COLS], "2c_nonvote_labels")
cty = d[d.office_district.astype(str).str.contains(r"(?i)\bcounty\b|parish") & ~d.state.isin(["New Hampshire", "Vermont", "Massachusetts"])]
hit("2d", "county-labelled office_district outside NH/VT/MA", cty[COLS], "2d_county_labels")
rc = d[d.cand.str.contains(r"(?i)recount") | d.po.str.contains(r"(?i)recount") | d.office_district.astype(str).str.contains(r"(?i)recount") |
       d.notes.astype(str).str.contains(r"(?i)recount")]
hit("2e", "recount mentioned in candidate, party, district or notes", rc[COLS], "2e_recount")
tv = d[d.total_votes.notna() & d.votes.notna()]
hit("2f", "votes > total_votes", tv[tv.votes > tv.total_votes * 1.0001][COLS], "2f_votes_gt_total")
ct = tv.groupby(C).agg(s=("votes", "sum"), t=("total_votes", "max"), tn=("total_votes", "nunique"), n=("xrow", "count")).reset_index()
hit("2g", "contest: sum(votes) differs from total_votes by more than 0.5% (total_votes single-valued)",
    ct[(ct.tn == 1) & ((ct.s - ct.t).abs() > 0.005 * ct.t)], "2g_contest_sum_ne_total")
hit("2h", "contest: total_votes takes more than one value", ct[ct.tn > 1], "2h_total_votes_multi")
hit("2i", "rows with a vote count but no total_votes", d[d.votes.notna() & d.total_votes.isna()][COLS], "2i_no_total_votes")

# ---------- 3 implausible totals
L = a[a.office.isin(["State House", "State Senate"])].copy()
ctl = L.groupby(C).agg(tot=("votes", "sum"), n=("xrow", "count"), n_nonwi=("wi", lambda s: (~s).sum()),
                       nvna=("votes", lambda s: s.isna().sum()), district=("district", "first")).reset_index()
ctl["contested"] = ctl.n_nonwi >= 2
# multi-member districts: estimate seats as the larger of the numbers of distinct D and R candidates (at least 1), and compare per-seat totals
nonwi = L[~L.wi]
seats = nonwi.groupby(C).apply(lambda z: max(z.loc[z.party_simplified == "Democrat", "candidate"].nunique(),
                                             z.loc[z.party_simplified == "Republican", "candidate"].nunique(), 1), include_groups=False).rename("seats_est")
ctl = ctl.join(seats, on=C); ctl["seats_est"] = ctl.seats_est.fillna(1); ctl["per_seat"] = ctl.tot / ctl.seats_est
med = ctl[ctl.tot > 0].groupby(["state", "office", "contested"]).per_seat.median().rename("med")
ctl = ctl.join(med, on=["state", "office", "contested"]); ctl["ratio_med"] = ctl.per_seat / ctl.med
hit("3a", "per-seat contest total < 0.4x or > 2.0x the state-chamber median (contested and uncontested medians separately; seats estimated)",
    ctl[(ctl.tot > 0) & ((ctl.ratio_med < 0.4) | (ctl.ratio_med > 2.0))], "3a_total_vs_median")
p = prep("sl"); p = p[(p.year == 2022) & p.office.isin(["State House", "State Senate"])]
p22 = p.groupby(["state", "office", "district"]).agg(tot22=("votes", "sum"), labels22=("office_district", lambda s: "|".join(sorted(set(map(str, s)))))).reset_index()
c24 = ctl.groupby(["state", "office", "district"]).agg(tot24=("tot", "sum"), contests24=("office_district", "nunique"),
                                                         labels24=("office_district", lambda s: "|".join(sorted(set(map(str, s)))))).reset_index()
cmp_ = c24.merge(p22, on=["state", "office", "district"], how="left"); cmp_["ratio_22"] = cmp_.tot24 / cmp_.tot22
cmp_.to_csv(OUT / "sl24_3b_vs_2022_all.csv", index=False)
hit("3b", "district total 2024/2022 ratio < 0.8 or > 2.5 (same state, chamber, district number; both > 0)",
    cmp_[(cmp_.tot24 > 0) & (cmp_.tot22 > 0) & ((cmp_.ratio_22 < 0.8) | (cmp_.ratio_22 > 2.5))], "3b_vs_2022")
pres = load("pres24"); pres = pres.assign(st=pres.state.astype(str).str.title())
pt = pres[~pres.candidate.astype(str).str.contains(NV_RE)].groupby("st").candidatevotes.sum()
ch = L.groupby(["state", "office"]).agg(tot=("votes", "sum"), districts=("office_district", "nunique")).reset_index()
ch["pres_total"] = ch.state.map(pt); ch["ratio_pres"] = ch.tot / ch.pres_total
ch.to_csv(OUT / "sl24_3c_chamber_vs_president.csv", index=False)
hit("3c", "chamber total > 1.05x the state's 2024 presidential vote (single-member chambers; listed in full in 3c file)",
    ch[(ch.ratio_pres > 1.05) & ~ch.state.isin(["Arizona", "New Hampshire", "Vermont", "West Virginia", "North Dakota", "South Dakota",
                                                "Washington", "Idaho", "Maryland", "New Jersey"])], "3c_chamber_gt_president")
hit("3d", "rows with missing votes", d[d.votes.isna()][COLS], "3d_na_votes")
hit("3e", "rows with zero votes", d[d.votes.eq(0)][COLS], "3e_zero_votes")
hit("3f", "missing-vote rows outside FL/HI/OK (the documented canceled contests)", d[d.votes.isna() & ~d.state.isin(["Florida", "Hawaii", "Oklahoma"])][COLS], "3f_na_outside_canceled")

# ---------- 4 write-ins
wi = d[d.wi]
gen = wi[wi.cand.str.fullmatch(r"(?i)\s*(write[- ]?ins?|scattering|write-in votes|write-ins?\s*\(.*\)|all others|others?|miscellaneous|w/i|"
                                r"write-in and scattering votes|scattered|write-in totals?|.*write-in.*total.*)\s*\.?")]
named = wi[~wi.index.isin(gen.index)]
ns = named.groupby(C).votes.agg(["sum", "count"])
c4 = gen.join(ns, on=C, how="inner")
hit("4a", "generic write-in row equal to the sum of named write-in rows in its contest", c4[np.isclose(c4.votes, c4["sum"]) & (c4.votes > 0)][COLS + ["sum", "count"]], "4a_generic_eq_named")
hit("4b", "contest with both a generic write-in row and named write-in rows", c4[COLS + ["sum", "count"]], "4b_generic_and_named")
lab = d[(d.cand.str.contains(r"(?i)write|\(w\)|w/i") | d.notes.astype(str).str.contains(r"(?i)write-in candidate|declared write")) &
        ~d.party_simplified.astype(str).eq("Write-In")]
hit("4c", "candidate or notes say write-in but party_simplified is not Write-In", lab[COLS], "4c_writein_not_labelled")
dr_small = d[(~d.wi) & d.party_simplified.isin(["Democrat", "Republican"]) & (d.c_nonwi >= 2) & (d.votes < 0.01 * d.c_sum) & (d.c_sum > 0)]
hit("4d", "D/R row under 1% of its contest (possible write-in entered under a party label)", dr_small[COLS], "4d_dr_under_1pct")
agg = d[d.office_district.astype(str).str.contains(r"(?i)all districts|statewide|countywide") & d.office.isin(["State House", "State Senate"])]
hit("4e", "chamber-level aggregate rows (e.g. 'All districts (write-in and scattering votes)')", agg[COLS], "4e_aggregate_rows")
wsum = d[d.office.isin(["State House", "State Senate"])].groupby(["state", "office"]).apply(
    lambda z: pd.Series(dict(total=z.votes.sum(), wi_votes=z.loc[z.wi, "votes"].sum(), wi_rows=int(z.wi.sum()))), include_groups=False).reset_index()
wsum["wi_pct"] = 100 * wsum.wi_votes / wsum.total
wsum.to_csv(OUT / "sl24_4f_writein_share_by_chamber.csv", index=False)
hit("4f", "chambers whose write-in rows exceed 2% of the chamber vote (listed in full in 4f file)", wsum[wsum.wi_pct > 2], "4f_writein_gt_2pct")

# ---------- 5 coverage
TR = Path(os.environ.get("RAW24", "")) / "tracker.csv"
cov = d[d.office.isin(["State House", "State Senate"])].groupby(["state", "office"]).agg(
    districts=("office_district", "nunique"), na_districts=("votes", lambda s: 0)).reset_index()
nad = d[d.votes.isna()].groupby(["state", "office"]).office_district.nunique()
cov["districts_all_na"] = [int(((d.state == s) & (d.office == o)).sum() and
                               d[(d.state == s) & (d.office == o)].groupby("office_district").votes.apply(lambda v: v.isna().all()).sum())
                           for s, o in zip(cov.state, cov.office)]
one = ctl[(ctl.n_nonwi == 1) & (ctl.tot > 0)].groupby(["state", "office"]).size()
cov["one_candidate_contests"] = [int(one.get((s, o), 0)) for s, o in zip(cov.state, cov.office)]
cov = cov.drop(columns="na_districts")
if TR.exists():
    t = pd.read_csv(TR)
    AB = {"AK": "Alaska", "AR": "Arkansas", "AZ": "Arizona", "CA": "California", "CO": "Colorado", "CT": "Connecticut", "DE": "Delaware", "FL": "Florida",
          "GA": "Georgia", "HI": "Hawaii", "IA": "Iowa", "ID": "Idaho", "IL": "Illinois", "IN": "Indiana", "KS": "Kansas", "KY": "Kentucky", "MA": "Massachusetts",
          "ME": "Maine", "MI": "Michigan", "MN": "Minnesota", "MO": "Missouri", "MT": "Montana", "NC": "North Carolina", "ND": "North Dakota", "NE": "Nebraska",
          "NH": "New Hampshire", "NM": "New Mexico", "NV": "Nevada", "NY": "New York", "OH": "Ohio", "OK": "Oklahoma", "OR": "Oregon", "PA": "Pennsylvania",
          "RI": "Rhode Island", "SC": "South Carolina", "SD": "South Dakota", "TN": "Tennessee", "TX": "Texas", "UT": "Utah", "VT": "Vermont", "WA": "Washington",
          "WI": "Wisconsin", "WV": "West Virginia", "WY": "Wyoming"}
    t = t[t.office.isin(["state_house", "state_senate"])].assign(state=lambda z: z.state.map(AB),
                                                                  office=lambda z: z.office.map({"state_house": "State House", "state_senate": "State Senate"}))
    cov = cov.merge(t[["state", "office", "seats_up_2024", "districts_in_file", "status"]].rename(columns={"districts_in_file": "districts_in_official_file"}),
                    on=["state", "office"], how="outer")
cov.to_csv(OUT / "sl24_5_coverage.csv", index=False)
hit("5a", "chambers where our district count differs from the raw collection's official-file district count (see 5 coverage file)",
    cov[pd.to_numeric(cov.get("districts_in_official_file"), errors="coerce").ne(cov.districts - cov.districts_all_na) & cov.districts.notna()]
    if "districts_in_official_file" in cov else cov.iloc[0:0], "5a_district_count_mismatch")
hit("5b", "contests with one non-write-in candidate (listed; compare with official lists in step 2)",
    ctl[(ctl.n_nonwi == 1) & (ctl.tot > 0)], "5b_one_candidate_contests")

# ---------- 6 labels
ps = d.groupby(["state", "po"]).party_simplified.nunique()
hit("6a", "party_original mapped to more than one party_simplified within a state", ps[ps > 1].reset_index(), "6a_po_multi_simplified")
po = d.po.str.lower()
bad = d[((po.str.contains(r"\bdem|democrat|\bdfl\b|^d$") & ~po.str.contains("rep")) & d.party_simplified.eq("Republican")) |
        ((po.str.contains(r"\brep|republican|\bgop\b|^r$") & ~po.str.contains("dem")) & d.party_simplified.eq("Democrat"))]
hit("6b", "party_simplified D/R contradicts party_original", bad[COLS], "6b_po_vs_simplified")
p22 = prep("sl"); p22 = p22[(p22.year.isin([2020, 2022])) & p22.office.isin(["State House", "State Senate"]) & p22.party_simplified.isin(["Democrat", "Republican"])]
p22["nn"] = p22.cand.map(normname)
lab22 = p22.groupby(["state", "nn"]).party_simplified.agg(lambda s: "|".join(sorted(set(s)))).rename("party_2020_22")
x6 = d[d.party_simplified.isin(["Democrat", "Republican"]) & d.office.isin(["State House", "State Senate"])].join(lab22, on=["state", "nn"])
fl = x6[x6.party_2020_22.notna() & (x6.party_2020_22.str.len() < 12) & (x6.party_2020_22 != x6.party_simplified)]
# exclude fusion-line rows of a D+R cross-nominee (both parties legitimately present in 2024)
fl = fl[~fl.set_index(C + ["candidate"]).index.isin(d[d.party_simplified.isin(["Democrat"])].set_index(C + ["candidate"]).index.intersection(
    d[d.party_simplified.isin(["Republican"])].set_index(C + ["candidate"]).index))]
hit("6c", "candidate's 2024 D/R label differs from the label the same name carried in 2020/2022 in the same state", fl[COLS + ["party_2020_22"]], "6c_party_vs_2020_22")
MOJ = re.compile(r"Ã|Â|â€|√|≠|©|�|Ã©|Ã±|\?\?")
hit("6d", "mojibake characters in candidate or office_district", d[d.cand.str.contains(MOJ) | d.office_district.astype(str).str.contains(MOJ)][COLS], "6d_mojibake")
cc = L[~L.wi].groupby(C).party_simplified.agg(nD=lambda s: (s == "Democrat").sum(), nR=lambda s: (s == "Republican").sum()).reset_index()
cand_n = L[~L.wi].groupby(C).candidate.nunique().rename("ncand")
cc = cc.join(cand_n, on=C)
multi = cc[((cc.nD >= 2) | (cc.nR >= 2))]
hit("6e", "contest with two or more D (or R) rows (multi-member districts and fusion produce these; see list)", multi, "6e_two_same_party")
hit("6f", "candidate strings with leading/trailing spaces, double spaces or a party word", d[d.candidate.astype(str).str.contains(r"^\s|\s$|\s\s|\((?:D|R|DEM|REP)\)|\bDemocrat|\bRepublican", regex=True)][COLS], "6f_name_format")

# ---------- 7 specials
s1 = d[d.special_election.eq(True)]
hit("7a", "rows with special_election TRUE", s1[COLS + ["concurrent_special", "source_url"]], "7a_special_true")
sp = re.compile(r"special|unexpired|vacan|recall|ElectionType=S", re.I)
s2 = d[d.source_url.astype(str).str.contains(sp) | d.notes.astype(str).str.contains(sp) | d.office_district.astype(str).str.contains(sp)]
hit("7b", "source_url, notes or office_district mention a special/unexpired/vacancy/recall", s2[COLS + ["concurrent_special", "source_url"]], "7b_special_text")
two = d.groupby(["state", "office", "district"]).office_district.nunique()
two = two[two > 1].reset_index()
two = two[~two.state.isin(["New Hampshire", "Vermont", "Massachusetts", "Washington", "Idaho", "South Dakota", "North Dakota", "Arizona"])]
hit("7c", "district number with two contests (office_district labels) in a chamber (excludes states whose labels are not numbered seats)", two, "7c_two_contests_same_district")
hit("7d", "rows not dated 2024-11-05", d[pd.to_datetime(d.election_date) != pd.Timestamp("2024-11-05")][COLS + ["election_date"]], "7d_not_nov5")
mx = mixed(); m24 = mx[mx.year == 2024]
hit("7e", "2024 entries on the mixed-in removal list", m24, "7e_mixed_2024")
hit("7f", "rows with concurrent_special TRUE", d[d.concurrent_special.eq(True)][COLS], "7f_concurrent_true")

pd.DataFrame(H).to_csv(OUT / "sl24_hits.csv", index=False)
print("analysis rows", len(a), "of", len(d))
