"""Assemble hits.csv and skip_rows_2024_draft.csv from the p1_5 intermediate outputs."""
import os

import pandas as pd

from common import ITEMS, OUT, load_ces, post_citizen

cov = pd.read_csv(os.path.join(OUT, "b9_state_office_coverage.csv"))
b10 = pd.read_csv(os.path.join(OUT, "b10_na_rates.csv"))
b12 = pd.read_csv(os.path.join(OUT, "b12_prepost_summary.csv"))
COV = "out/p1_5_coverage/b9_state_office_coverage.csv"
H = []


def hit(check_id, state, office, evidence, severity, rule="", decision="", action="", district="",
        candidates=""):
    H.append(dict(check_id=check_id, year=2024, state=state, office=office, district=district,
                  candidates=candidates, evidence=evidence, severity=severity, rule_applied=rule,
                  decision_needed=decision, proposed_action=action))


def n(state, office, col="n_substantive"):
    r = cov[(cov.state == state) & (cov.office == office)]
    return int(r[col].iloc[0])


# ---------------- B9 ----------------
ne_sub = n("NEBRASKA", "State Senator")
hit("B9", "NEBRASKA", "State Senator",
    f"CES 2024 routes NE's unicameral legislature to CC24_415c (State Senate): {ne_sub} substantive answers "
    f"(codes 1/2/3) among post-wave citizens, CC24_415d has 0 ({COV}). In 2022 NE was routed to CC22_415d "
    "(214 substantive, CC22_415c all NaN), which is why the existing NE rows skip only ST_REP (\"Unicameral, no "
    "election\", 2006-2022) and ST_SENATOR only in 2010 (skip_conditions_final.xlsx rows 466-467). NE contest exists "
    "(tracker.csv row 70, 25 seats; NOTES.md:259 'Unicameral nonpartisan chamber'); prior returns code every NE "
    "senator 'Independent/Nonpartisan' -> benchmark D 0 / R 0 / Other 1 (out/p0_F1/merged_prop_tables_combined.csv). "
    "NE State Senator appears in no year of metrics_base.xlsx / most_specific.xlsx, so 2006-2022 never scored it.",
    "blocker", rule="skip-file precedent (NE 2010 ST_SENATOR 'Unicameral, non partisan -> bad data')",
    decision="Confirm the skip. Rule 14 (keep flawed real contests) could be read as keeping it, but every prior "
    "year left NE unscored and the benchmark is 100% Other.",
    action="skip rows NEBRASKA 2024 ST_SENATOR_CANDIDATE_rc / ST_SENATOR_PARTY_rc 'Unicameral, non partisan -> bad data'")
hit("B9", "CALIFORNIA", "US Senate 2nd race",
    "MEDSL senate 2024 has a CA special=True contest (Schiff v Garvey, unexpired term); CC24_411b has 0 answers in "
    f"CA ({COV}); CC24_411b is answered only in NE (259). Contest with no item.",
    "fyi", rule="rule 3 / rule 12 (SENATOR2 dropped; concurrent special dropped)", action="none")
hit("B9", "ALL", "all 9 vote items",
    "No state x office has CES responses without a 2024 general contest: CES routing matches contest existence "
    "exactly (President 51, House 51, Senate 33, Senate 2nd race NE only, Governor 11, AG 10 = IN MO MT NC OR PA UT "
    "VT WA WV, SoS 7 = MO MT NC OR VT WA WV, State Senate 42 + NE, lower chamber 43). Not-up chambers have 0 "
    "answers: AL LA MD MS NJ VA both, MI and MN Senate, DC both. Contest sources: MEDSL president/senate/house, "
    "Governor_Returns_2024.xlsx, tracker.csv (" + COV + ").",
    "fyi", action="none; skip rows for 0-response units are optional (see skip_rows_2024_draft.csv tier)")

# ---------------- B8 ----------------
hit("B8", "NEBRASKA", "State Senator",
    "Generic options D/R/Other offered; no candidate carried a party label (nonpartisan). CC24_415c among post-wave "
    "citizens: Dem 100, Rep 108, Other 13, did not vote 11, no race 34, NaN 32. 208/221 = 94.1% unweighted, 95.1% "
    "weighted (commonpostweight) chose an absent party.",
    "blocker", rule="same as B9 NE row", action="covered by the NE ST_SENATOR skip rows")
hit("B8", "ALL", "Attorney General; Secretary of State",
    "2024 AG/SoS items are candidate-level, not generic: CC24_414a/414b labels are $AttCandN/$SecCandN name+party; "
    "slots 1=D and 2=R in all 10 AG and 7 SoS states, with a third slot in MO (Lib), PA (Constitution), VT (GMPJ) AG "
    "and MO (Green), MT (Lib), OR (NAV) SoS. No generic party option, so the NC AG 2012 problem can't arise.",
    "fyi", action="none (candidate/slot vs returns party check belongs to B6, p1_3)")
hit("B8", "ALL", "State Senator; State Representative",
    "The per-district absent-party share can't be computed: the CES has no state-legislative district variable "
    "(only inputzip, countyfips, cdid), and the 2024 state-leg benchmark file isn't built. The tracker lists "
    "omitted unopposed winners (FL 105/120 house and 18/20 senate, OK 32/101 and 12/24, HI 35/51 and 8/12; "
    "NOTES.md:36-305) where a respondent picking the absent party is likely. Code 5 'There was no race for this "
    "office' in a chamber that is up: AK Sen 29, OR Sen 49, IL Sen 105, PA Sen 104, FL Sen 103 (" + COV + ").",
    "fyi", rule="rule 14 (keep and disclose)",
    action="none (disclose); recompute the uncontested share per chamber in the Section H feed once the file exists")

# ---------------- B10 ----------------
hit("B10", "ALL", "straight-ticket",
    "No straight-ticket, party-line or ticket item in 2024 (or 2022): a regex over all 694 variable labels and all "
    "value labels in ces24_meta.json and ces22_meta.json, and over questionnaire2024_pre/post.txt and guide2024.txt, "
    "matches only 'Heterosexual / straight' (sexuality; questionnaire2024_pre.txt:5200).",
    "fyi", rule="rule 18 (confirmed: no fill needed)", action="none")
hit("B10", "ALL", "all vote items",
    "Among post-wave self-reported voters (CC24_401==5, N=43,795), the unasked (NaN) rate in states where the item "
    "is asked is <=0.3% for every item (max: House and Senate ND 1.1%, SoS VT 1.9%). No state block's NaN rate is "
    "more than twice 2022's (+2 pt floor). Vote items are asked only of 401==5 (and 23 of 401==4); 2,417 tookpost==2 "
    "respondents have NaN CC24_401 and no vote items.",
    "fyi", rule="rule 2", action="none (out/p1_5_coverage/b10_na_rates.csv)")
code_lab = {"US House": {11: "did not vote in race", 13: "not sure"},
            "US Senate": {6: "did not vote in race", 8: "not sure"},
            "Attorney General": {5: "not sure"},
            "State Senator": {4: "did not vote in race", 5: "no race"},
            "State Representative": {4: "did not vote in race", 5: "no race"}}
d24 = post_citizen(load_ces(24, ["tookpost", "inputstate", "inputstate_post", "immstat", "CC24_401"]
                            + [v[0] for v in ITEMS.values()]))
v24 = d24[d24.CC24_401 == 5]
fl = b10[b10.flag_nonsub == True]
for _, r in fl.iterrows():
    var = ITEMS[r.office][0]
    vc = v24[v24.STATE == r.state][var].value_counts()
    br = ", ".join(f"{code_lab.get(r.office, {}).get(int(k), int(k))}={int(c)}" for k, c in vc.items()
                   if int(k) not in ITEMS[r.office][2])
    hit("B10", r.state, r.office,
        f"Non-substantive share among voters {r.nonsub_rate24:.3f} (2024) vs {r.nonsub_rate22:.3f} (2022), more than "
        f"2x; NaN rate {r.nan_rate24:.3f} vs {r.nan_rate22:.3f}, so routing isn't hiding answers. 2024 non-substantive "
        f"codes: {br} (n voters {int(r.n_voters24)}). b10_na_rates.csv",
        "fyi", rule="rule 2 (respondent-chosen DK / didn't vote / no race are missing)", action="none")

# ---------------- B12 ----------------
for _, r in b12.iterrows():
    hit("B12", "ALL", r.comparison.split(":")[0],
        f"{r.comparison}: {r.n_disagree} of {r.n_both} disagree ({r.share:.2%}) among post-wave citizens with "
        "substantive answers in both waves, compared by normalized candidate name (pre names from *CandNName, post "
        "from *_post; House restricted to cdid119==cdid119_post). out/p1_5_coverage/b12_prepost_summary.csv, "
        "b12_prepost_disagreements.csv",
        "fyi", rule="rule 3 (post-wave only)", action="none")
hit("B12", "ALL", "Governor",
    "CC24_366_voted (pre-wave early vote) offers only GovCand1/2 + Other (codes 1, 2, 7). CC24_366 (intent) and "
    "CC24_413 (post) offer GovCand3. Early-voting third-candidate voters (e.g. IN Rainwater) show as Other pre.",
    "fyi", rule="rule 3", action="none")

# ---------------- B13 ----------------
sub = cov[cov.contest_2024 & (cov.n_substantive > 0)]
mn = sub.nsmallest(3, "n_substantive")
hit("B13", "ALL", "all scored units",
    "No state x office unit has n<10 substantive post-wave citizen answers. Smallest: "
    + "; ".join(f"{r.state} {r.office} {r.n_substantive}" for _, r in mn.iterrows())
    + ". House by district (cdid119_post, 436 units): min 35 (CA-52), median 94 "
    "(out/p1_5_coverage/house_district_join.csv). DC House 105.",
    "fyi", rule="threshold 10 (catalog suggestion)", action="none")

# ---------------- C3 ----------------
hit("C3", "ALL", "state keys",
    "51-unit key sets agree: CES inputstate_post value labels (51, excluding 98/99) = observed tookpost==2 states (51, "
    "no unlabelled codes) = MEDSL president 2024 = MEDSL house 2024 = turnout Statewide sheet (toupper; the 2024 "
    "column has no NA) = Felon Add-Back 2024. Subset tables use only canonical uppercase names: MEDSL senate and "
    "US_Senate_Returns_2024.xlsx (33), Governor_Returns_2024.xlsx (11), tracker.csv (44, abbreviations; needs an "
    "abbreviation-to-name map). skip_conditions_final.xlsx has 50 names: VERMONT has never had a skip row. No "
    "whitespace or case problems. out/p1_5_coverage/c3_state_keys.csv",
    "fyi", rule="rule 21", action="none; if the VT rows in the skip draft are adopted, VERMONT enters the skip file")
hit("C3", "ALL", "State legislature / AG / SoS",
    "The pipeline-format state-leg file State_Legislative_and_Constitutional_Offices_2006_2023.xlsx stores state in "
    "title case ('Alabama') and includes territories ('American Samoa'), unlike the uppercase CES/skip keys. The "
    "2024 rows must follow the same convention as the existing rows, so the pipeline's uppercasing still applies.",
    "fyi", rule="rule 21", action="build check for the 2024 state-leg rows (p1_7)")

# ---------------- D3 ----------------
hit("D3", "CALIFORNIA", "US Senate 2nd race",
    "Returns contest (MEDSL special=True) with no CES responses; the only state x office anti-join in either "
    "direction across 9 offices x 51 states.",
    "fyi", rule="rule 12", action="none")
hit("D3", "ALL", "US House",
    "State x district outer join, CES (inputstate_post, cdid119_post with 0->1, House substantive answers) vs MEDSL "
    "2024 GEN districts: 436 both, 0 CES-only, 0 returns-only. out/p1_5_coverage/house_district_join.csv",
    "fyi", action="none")
hit("D3", "ALL", "State Senator; State Representative",
    "At chamber level, CES-with-responses = tracker chambers exactly (42 senates + NE, 43 lower). District-level "
    "anti-join not possible (no CES state-leg district). Returns are PARTIAL for FL, HI, MN house, NH and OK "
    "(tracker.csv rows 38-39, 42-43, 61, 71-72, 81-82).",
    "fyi", action="none (district gaps belong to E13, p1_7)")

# ---------------- skip-related returns findings ----------------
hit("E3", "NEW YORK", "State Senator",
    f"Precedent: NY ST_SENATOR skipped every year 2008-2022 (skip_conditions_final.xlsx rows 586-607, 'Audit sheet "
    f"shows candidates appearing on multiple party lines...'). The 2024 CES has {n('NEW YORK','State Senator')} "
    "substantive answers. The 2024 NY source is the NYSBOE PDF with separate fusion lines (NOTES.md:527). The p1_7 "
    "interim parse (leg_long.csv) doesn't include NY yet, so the 2024 D+R audit is unconfirmed.",
    "blocker", rule="catalog §3 precedent ('NY fusion: skip the NY state senate, per precedent')",
    action="skip rows NEW YORK 2024 ST_SENATOR_CANDIDATE_rc / ST_SENATOR_PARTY_rc (precedent wording)")
hit("E3", "NEW YORK", "State Representative",
    f"NY ST_REP was skipped 2006-2016 but kept 2018-2022. 2024 CES {n('NEW YORK','State Representative')} "
    "substantive answers. Whether 2024 Assembly candidates hold both D and R lines is unverified (NY not yet in p1_7 "
    "leg_long.csv).",
    "decision", rule="rule 10 once E3 numbers exist",
    decision="Skip NY Assembly 2024 only if p1_7's E3 finds D+R cross-filing that passes rule 10's 1-pt test?",
    action="conditional skip rows NEW YORK 2024 ST_REP_* (draft tier 'conditional')")
hit("E3", "VERMONT", "State Representative; State Senator",
    "p1_7 interim leg_long.csv (non-special rows): candidates labeled 'Republican/Democratic' hold 4.76% of the VT "
    "House vote (11 candidates: Franklin_1/2/4/5/6, Rutland_8, Washington-Orange) and 5.30% of the VT Senate vote "
    "(Brock, Norris in Franklin; Westman in Lamoille). Assigning them to either party moves the share by more than "
    "1 pt. VT has never had a skip row (2006-2022 VT state-leg kept, though R/D cross-filing is longstanding in VT).",
    "decision", rule="rule 10",
    decision="Rule 10 says exclude. Confirm with p1_7's final E3 numbers. Also: were 2006-2022 VT chambers ever "
    "tested (possible live inconsistency)?",
    action="skip rows VERMONT 2024 ST_REP_* and ST_SENATOR_* (rule-10 cross-filed wording; draft tier 'conditional')",
    candidates="Branagan; Bartley; Dickinson; Walker; Oliver Jr; Laroche; Hango; Gregoire; Malay; McFaun; Brock; Norris; Westman")
hit("E3", "PENNSYLVANIA", "State Representative",
    "HD32 Joe McAndrew 'Democratic / Republican' = 0.49% of the PA House vote (p1_7 leg_long.csv), below rule 10's "
    "1-pt threshold.",
    "fyi", rule="rule 10 (below threshold, keep)", action="none (disclose)", district="32", candidates="Joe McAndrew")

hits = pd.DataFrame(H)
hits.to_csv(os.path.join(OUT, "hits.csv"), index=False)
print(hits.groupby(["check_id", "severity"]).size())

# ---------------- skip rows draft ----------------
CAND = ("Conditional formatting, not a static fill: C (Race) contains 'CANDIDATE' -> light aqua "
        "(theme accent5 #4BACC6, tint 0.6 ~ #B7DEE8, dxfId 1)")
PART = ("Conditional formatting, not a static fill: C (Race) contains 'PARTY' -> light orange "
        "(theme accent6 #F79646, tint 0.6 ~ #FCD5B5, dxfId 0)")


def reason_hl(reason):
    r = reason.lower()
    if "candidate" in r:
        return "; E (Reason) also aqua (its text contains 'candidate')"
    if "party" in r:
        return "; E (Reason) also orange (its text contains 'party')"
    return "; E (Reason) unhighlighted"


R_NOT = "Election did not occur in this year"
R_NE = "Unicameral, non partisan -> bad data"
R_NY = ("Audit sheet shows candidates appearing on multiple party lines, including both Democratic and "
        "Republican lines.")
R_X = ("Party-level benchmark ambiguous: candidates whose official label names a major party without being simply "
       "that party (candidates cross-filed as both Democratic and Republican) received enough votes that assigning "
       "them to the Democratic or Republican Party could change the compared party or move its share by at least 1 point.")
specs = [
    ("NEBRASKA", "ST_SENATOR", R_NE, "required", "State Senator",
     "2024 CES moved NE to CC24_415c (221 substantive); nonpartisan chamber; precedent 2010 wording"),
    ("NEW YORK", "ST_SENATOR", R_NY, "required", "State Senator",
     "NY state senate skipped 2008-2022 per precedent; confirm the D+R audit with p1_7 E3"),
    ("NEW YORK", "ST_REP", R_NY, "conditional", "State Representative",
     "only if p1_7 E3 finds D+R cross-filing passing rule 10; precedent kept NY Assembly 2018-2022"),
    ("VERMONT", "ST_REP", R_X, "conditional", "State Representative",
     "rule 10: R/D cross-filed candidates 4.76% of vote (p1_7 interim parse); confirm"),
    ("VERMONT", "ST_SENATOR", R_X, "conditional", "State Senator",
     "rule 10: R/D cross-filed candidates 5.30% of vote (p1_7 interim parse); confirm"),
    ("DISTRICT OF COLUMBIA", "SENATOR", "Not elected position", "precedent (0 responses)", "US Senate",
     "DC Senate row every year 2006-2022; the CES didn't ask it in DC"),
    ("ALASKA", "SECSTATE", "Not elected position", "precedent (0 responses)", "Secretary of State",
     "recurring row 2018-2022"),
    ("UTAH", "SECSTATE", "Not elected position", "precedent (0 responses)", "Secretary of State",
     "recurring row 2018-2022 (UT elects a Lt. Gov.)"),
    ("NEBRASKA", "ST_REP", "Unicameral, no election", "precedent (0 responses)", "State Representative",
     "NE row every year (wording used in 2006/10/14/18/22)"),
]
for st in ["ALABAMA", "LOUISIANA", "MARYLAND", "MISSISSIPPI", "NEW JERSEY", "VIRGINIA"]:
    specs.append((st, "ST_REP", R_NOT, "precedent (0 responses)", "State Representative",
                  "no 2024 regular legislative general (NOTES.md:34); CES asked nothing"))
    specs.append((st, "ST_SENATOR", R_NOT, "precedent (0 responses)", "State Senator",
                  "no 2024 regular legislative general (NOTES.md:34); CES asked nothing"))
specs.append(("MICHIGAN", "ST_SENATOR", R_NOT, "precedent (0 responses)", "State Senator",
              "MI Senate not up (NOTES.md:34: MI coverage is House only)"))
specs.append(("MINNESOTA", "ST_SENATOR", "Election did not occur in this year (only a special election in District 45)",
              "precedent (0 responses)", "State Senator",
              "MN Senate not up; SD45 special on the 2024 ballot (NOTES.md:385); precedent wording from MN 2008/KS 2010"))
for race, reason, note in [("ST_REP", "Not elected position", "DC has no state legislature (precedent: DC 2010 only)"),
                           ("ST_SENATOR", "Not elected position", "DC has no state legislature (precedent: DC 2010 only)"),
                           ("SECSTATE", "Not elected position", "precedent DC 2010-2016"),
                           ("AG", R_NOT, "DC AG elected 2014/2018/2022, not 2024 (outside knowledge)")]:
    specs.append(("DISTRICT OF COLUMBIA", race, reason, "optional (0 responses)",
                  {"ST_REP": "State Representative", "ST_SENATOR": "State Senator",
                   "SECSTATE": "Secretary of State", "AG": "Attorney General"}[race], note))

rows = []
for st, stem, reason, tier, office, note in specs:
    nn = n(st, office) if office in ITEMS else None
    for kind, hl in (("CANDIDATE", CAND), ("PARTY", PART)):
        rows.append({"State": st, "Year": 2024, "Race": f"{stem}_{kind}_rc", "Skip?": True, "Reason": reason,
                     "highlighting": hl + reason_hl(reason), "tier": tier,
                     "ces24_substantive_n": nn, "note": note})
sk = pd.DataFrame(rows)
sk.to_csv(os.path.join(OUT, "skip_rows_2024_draft.csv"), index=False)
print(sk.groupby("tier").size())
