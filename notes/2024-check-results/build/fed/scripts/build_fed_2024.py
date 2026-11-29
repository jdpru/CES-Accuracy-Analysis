"""Build the 2024 President, U.S. Senate, U.S. House and Governor returns files.

Run: ~/miniconda3/envs/neuro/bin/python -I build_fed_2024.py
Writes the four ..._2024.xlsx files into REPO/data/Benchmarks/Election Returns/
and a change log per office into SCR/build/fed/out/.
"""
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
OUT.mkdir(parents=True, exist_ok=True)
DOWN = Path.home() / "Downloads"

OLD = {
    "pres": RET / "President_Returns_2008_2020.xlsx",
    "sen": RET / "US_Senate_Returns_2006_2022.xlsx",
    "house": RET / "US_House_Returns_2006_2022.xlsx",
    "gov": RET / "Governor_Returns_2006_2022.xlsx",
}
NEW = {
    "pres": RET / "President_Returns_2024.xlsx",
    "sen": RET / "US_Senate_Returns_2024.xlsx",
    "house": RET / "US_House_Returns_2024.xlsx",
    "gov": RET / "Governor_Returns_2024.xlsx",
}
SHEET = {k: pd.ExcelFile(v).sheet_names[0] for k, v in OLD.items()}
COLS = {k: list(pd.read_excel(v, nrows=0).columns) for k, v in OLD.items()}

MEDSL_PRES = "https://doi.org/10.7910/DVN/42MVDX"
MEDSL_HOUSE = "https://doi.org/10.7910/DVN/IG0UN2"
AZ_CANVASS = "https://apps.azsos.gov/election/2024/ge/canvass/20241105_GeneralCanvass_Signed.pdf"
MT_WRITEIN = "https://sosmt.gov/docs/31/post-election/66774/2024-general-election-report-state-canvass-write-in"
RI_ASCERT = "https://www.archives.gov/files/electoral-college/2024/ascertainment-rhode-island.pdf"
WA_CANVASS = "https://www.sos.wa.gov/sites/default/files/2024-12/Official%20Canvass%20of%20the%20Returns%20G2024_%20Certification%2012%2004%202024.pdf"
ME_CD1_FINAL = "https://www.maine.gov/sos/sites/maine.gov.sos/files/inline-files/Rep%20to%20Congress%20-%20District%201%20FINAL-Corrected%2020241206.xlsx"
ME_CD2_FIRST ="https://www.maine.gov/sos/sites/maine.gov.sos/files/content/assets/Nov24-20CG2-201st-20Choices.xlsx"

log = []  # (office, state, district, candidate, field, before, after, reason)


def L(office, state, district, cand, field, before, after, reason):
    log.append(dict(office=office, state=state, district=district, candidate=cand,
                    field=field, before=before, after=after, reason=reason))


def clean_name(s):
    s0 = s
    s = s.replace("\r\n", " ").replace("\r", " ").replace("\n", " ")
    s = s.replace('\\"', '"')
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = re.sub(r"\s+", " ", s).strip()
    return s


# ---------------------------------------------------------------- President
def build_president():
    p = pd.read_csv(FED / "US_president_state_medsl.csv")
    p = p[p.year == 2024].copy()
    assert len(p) == 535
    out = pd.DataFrame({
        "year": 2024,
        "state": p.state,
        "state_abs": p.state_po,
        "state_fips": p.state_fips.astype(int),
        "office": "US PRESIDENT",
        "district": "nationwide",
        "stage": "gen",
        "special": False,
        "candidate": p.candidate,
        "incumbent": np.nan,
        "party_detailed": p.party_detailed,
        "writein": p.writein.astype(bool),
        "candidatevotes": p.candidatevotes.astype(int),
        "totalvotes": 0,
        "party_simplified": p.party_simplified,
        "source": MEDSL_PRES,
    })
    # names
    for i, c in out.candidate.items():
        c2 = clean_name(c)
        if c2 != c:
            L("President", out.at[i, "state_abs"], "nationwide", repr(c), "candidate", repr(c), c2, "rule 19 / F-08 name cleaning")
            out.at[i, "candidate"] = c2
    # party_simplified
    ps = out.party_simplified.map({"DEMOCRAT": "DEM", "REPUBLICAN": "REP"}).fillna("OTHER")
    for i in out.index[out.party_simplified.isna()]:
        L("President", out.at[i, "state_abs"], "nationwide", out.at[i, "candidate"], "party_simplified", "NA", "OTHER", "B-09 NA -> OTHER")
    out["party_simplified"] = ps
    # drops
    for st, cand, reason in [("VT", "SPOILED", "B-10 non-vote row (rule 7)"),
                             ("NY", "SCATTERING", "B-12 double-counts itemized NY write-ins (rule 7)")]:
        m = (out.state_abs == st) & (out.candidate == cand)
        assert m.sum() == 1, (st, cand)
        L("President", st, "nationwide", cand, "(row)", int(out.loc[m, "candidatevotes"].iloc[0]), "dropped", reason)
        out = out[~m]
    # RI Wells
    m = (out.state_abs == "RI") & (out.candidate == "WELLS, ROBERT")
    assert m.sum() == 1 and out.loc[m, "candidatevotes"].iloc[0] == 59
    out.loc[m, "candidatevotes"] = 359
    out.loc[m, "source"] = RI_ASCERT + " (RI certificate of ascertainment: Wells 359; RI Summary Results Report p.2 and FEC agree; MEDSL has 59)"
    L("President", "RI", "nationwide", "WELLS, ROBERT", "candidatevotes", 59, 359, "B-11 RI official report, ascertainment and FEC = 359")
    # PA note
    m = out.state_abs == "PA"
    out.loc[m, "source"] = MEDSL_PRES + " (note: PA certifies no write-in votes; this total is 0.35% below FEC, which lists 24,526 scattered write-ins not in PA's certified results; not added per JD 2026-11-27)"
    L("President", "PA", "nationwide", "(all PA rows)", "source", MEDSL_PRES, "MEDSL DOI + note", "D-08 JD: leave PA FEC-only write-ins out; note it")
    # add AZ, MT write-ins (verified against state canvasses)
    add = [
        ("ARIZONA", "AZ", 4, "AYYADURAI, SHIVA", "INDEPENDENT", 77, AZ_CANVASS + " (p.3 'Shiva Ayyadurai (Write-In)' 77; = AZ ascertainment and FEC)"),
        ("ARIZONA", "AZ", 4, "DE LA CRUZ, CLAUDIA", "PARTY FOR SOCIALISM AND LIBERATION", 689, AZ_CANVASS + " (p.4 'Claudia De la Cruz (Write-In)' 689; = AZ ascertainment and FEC)"),
        ("ARIZONA", "AZ", 4, "SKOUSEN, JOEL", "CONSTITUTION", 53, AZ_CANVASS + " (p.3 'Joel Skousen (Write-In)' 53; = AZ ascertainment and FEC)"),
        ("ARIZONA", "AZ", 4, "WRITE-IN", np.nan, 23, AZ_CANVASS + " (scattered write-ins: Shelton 19 p.4 + Boddie 4 p.5; = FEC WRITE-INS (SCATTERED) 23)"),
        ("MONTANA", "MT", 30, "AYYADURAI, SHIVA", "INDEPENDENT", 21, MT_WRITEIN + " (Abstract of Write-In Votes p.1: 'shiva ayyadurai' 18 + 'Dr. shiva' 3; = MT ascertainment and FEC)"),
        ("MONTANA", "MT", 30, "WRITE-IN", np.nan, 6, MT_WRITEIN + " (Abstract of Write-In Votes p.1, unnamed PRESIDENT write-in row, total 6; = FEC WRITE-INS (SCATTERED) 6)"),
    ]
    rows = []
    for state, ab, fips, cand, pdet, v, src in add:
        rows.append(dict(year=2024, state=state, state_abs=ab, state_fips=fips, office="US PRESIDENT",
                         district="nationwide", stage="gen", special=False, candidate=cand, incumbent=np.nan,
                         party_detailed=pdet, writein=True, candidatevotes=v, totalvotes=0,
                         party_simplified="OTHER", source=src))
        L("President", ab, "nationwide", cand, "(new row)", "", v, "D-08 write-in verified against state canvass")
    out = pd.concat([out, pd.DataFrame(rows)], ignore_index=True)
    # order rows: state, then MEDSL order, new rows at the end of each state
    out["_o"] = range(len(out))
    out = out.sort_values(["state", "_o"]).drop(columns="_o").reset_index(drop=True)
    # totalvotes = sum of the state's rows (as in 2008-2020, where totalvotes == sum of candidatevotes)
    old_tv = p.groupby("state_po").totalvotes.first()
    out["totalvotes"] = out.groupby("state").candidatevotes.transform("sum").astype(int)
    for st, tv in out.groupby("state_abs").totalvotes.first().items():
        if tv != old_tv[st]:
            L("President", st, "nationwide", "(all rows)", "totalvotes", int(old_tv[st]), int(tv), "recomputed as sum of the state's rows (2008-2020 convention)")
    out = out[COLS["pres"]]
    return out


# ---------------------------------------------------------------- Senate
def build_senate():
    s = pd.read_excel(DOWN / "US_Senate_Returns_2024.xlsx")
    assert len(s) == 143
    assert list(s.columns) == COLS["sen"], s.columns
    s = s.copy()
    # non-vote rows
    nv = s.candidate.str.upper().str.contains(r"BLANK|UNDER ?VOTE|OVER ?VOTE|VOID|SPOIL|EXHAUST|REJECT|TOTAL")
    for i in s.index[nv]:
        L("Senate", s.at[i, "state_abs"], "statewide", s.at[i, "candidate"], "(row)", s.at[i, "candidatevotes"], "dropped", "non-vote row (rule 7)")
    s = s[~nv]
    # AZ: cite the certified canvass for every row (all four match it exactly; w1_sources/az_wa_senate.csv)
    for i in s.index[s.state_abs == "AZ"]:
        before = s.at[i, "source"]
        page = " (p.5; SCATTERED 850 = sum of the 7 certified named write-ins: Prosser 82, Williams 535, Beckett 103, Bozic 12, Petty 24, Rodriguez 2, Sanders 92)" if s.at[i, "candidate"] == "SCATTERED" else " (p.5)"
        s.at[i, "source"] = AZ_CANVASS + page
        L("Senate", "AZ", "statewide", s.at[i, "candidate"], "source", before, s.at[i, "source"], "D-09 certified AZ canvass (signed 2024-11-25)")
    for i in s.index[s.state_abs == "WA"]:
        before = s.at[i, "source"]
        s.at[i, "source"] = WA_CANVASS + " (p.2)"
        L("Senate", "WA", "statewide", s.at[i, "candidate"], "source", before, s.at[i, "source"], "D-09 certified WA canvass (2024-12-04)")
    # flags: concurrent_special TRUE for CA and NE (both races), special TRUE on the specials
    for c in ["special", "concurrent_special", "writein"]:
        assert s[c].isin([True, False]).all() and s[c].notna().all(), c
        s[c] = s[c].astype(bool)
    cs = s.state_abs.isin(["CA", "NE"])
    assert (s.concurrent_special == cs).all()
    sp = s[s.special]
    assert set(sp.state_abs) == {"CA", "NE"}
    assert set(sp.candidate) == {"SCHIFF, ADAM B.", "GARVEY, STEVE", "RICKETTS, PETE", "LOVE, PRESTON, JR."}
    s = s[COLS["sen"]].reset_index(drop=True)
    return s


# ---------------------------------------------------------------- House
def build_house():
    h = pd.read_csv(FED / "US_house_us_district_medsl.tab", keep_default_na=False, na_values=[""], low_memory=False)
    h["line"] = h.index + 2  # physical line number, header = 1
    h = h[h.year == 2024].copy()
    assert len(h) == 1353 and (h.special == False).all() and (h.stage == "GEN").all() and (h["mode"] == "TOTAL").all()
    # 1. non-vote rows, by whole-string match against the drafted list
    fx = pd.read_csv(REPO / "notes/2024-check-results/proposed_rows/returns_fixes_2024.csv", dtype=str)
    fx = fx[fx.file.str.contains("house") & fx.action.str.startswith("drop")]
    drop_lines = set(int(x) for x in fx.record_or_line)
    assert len(drop_lines) == 69
    d = h[h.line.isin(drop_lines)]
    assert len(d) == 69
    # the drafted state/district/candidate must match the row on that line
    chk = d.merge(fx.assign(line=fx.record_or_line.astype(int))[["line", "state", "district", "candidate"]], on="line", suffixes=("", "_fx"))
    assert (chk.state == chk.state_fx).all() and (chk.district.astype(str) == chk.district_fx).all() and (chk.candidate == chk.candidate_fx).all()
    nonvote = {"BLANK", "BLANKS", "BLANK VOTES", "VOID", "OVER VOTES", "UNDER VOTES", "EXHAUSTED BALLOTS"}
    assert set(d.candidate) <= nonvote
    # no other row carries a non-vote string
    rest = h[~h.line.isin(drop_lines)]
    assert not rest.candidate.isin(nonvote).any()
    assert not rest.candidate.str.contains(r"^(BLANK|VOID|OVER ?VOTE|UNDER ?VOTE|EXHAUST|SPOIL|REJECT|TOTAL)", regex=True).any()
    for _, r in d.iterrows():
        L("House", r.state_po, r.district, r.candidate, "(row)", int(r.candidatevotes), "dropped", "B-15/B-18 non-vote row (rule 7), line %d" % r.line)
    h = rest.copy()

    notes = pd.Series(np.nan, index=h.index, dtype=object)
    source = pd.Series(MEDSL_HOUSE, index=h.index, dtype=object)
    party = h.party.where(h.party != "NA", np.nan)

    # 2. fusion lines named by party (rule 9, B-17)
    fus = [(32663, "CT", 1, "WORKING FAMILIES", "JOHN B. LARSON", "WORKING FAMILIES"),
           (32668, "CT", 3, "INDEPENDENT", "MICHAEL MASSEY", "INDEPENDENT"),
           (32680, "CT", 5, "WORKING FAMILIES", "JAHANA HAYES", "WORKING FAMILIES"),
           (33256, "NY", 5, "CONSERVATIVE", "PAUL KING", None)]
    for line, st, dist, old, new, pdet in fus:
        i = h.index[h.line == line]
        assert len(i) == 1
        i = i[0]
        assert h.at[i, "state_po"] == st and h.at[i, "district"] == dist and h.at[i, "candidate"] == old
        # the major-line row with that exact string must exist
        assert ((h.state_po == st) & (h.district == dist) & (h.candidate == new) & (h.party.isin(["DEMOCRAT", "REPUBLICAN"]))).sum() == 1
        h.at[i, "candidate"] = new
        L("House", st, dist, old, "candidate", old, new, "B-17 rule 9: fusion line named by party; major-line string")
        if pdet is not None and pd.isna(party[i]):
            party[i] = pdet
            L("House", st, dist, new, "party_detailed", "NA", pdet, "B-17 party line label (MEDSL put it in candidate)")
        notes[i] = "Fusion line: MEDSL names this row '%s'; renamed to the candidate's major-line string (rule 9)." % old
        if st == "NY":
            notes[i] += " NY SBOE: 'Paul King (CON, CS) 5,840'."

    # 3. names
    for i in h.index:
        c = h.at[i, "candidate"]
        c2 = clean_name(c).upper()
        if c2 != c:
            L("House", h.at[i, "state_po"], h.at[i, "district"], c, "candidate", c, c2, "F-08 backslash quotes / curly apostrophes / case")
            h.at[i, "candidate"] = c2

    # 4. party_simplified (B-16)
    dem = {"DEMOCRAT", "DEMOCRATIC-FARMER-LABOR", "DEMOCRATIC-NONPARTISAN LEAGUE"}
    rep = {"REPUBLICAN", "REPUBLICAN, LIBERTARIAN"}
    ps = np.where(h.party.isin(dem), "DEM", np.where(h.party.isin(rep), "REP", "OTHER"))
    ps = pd.Series(ps, index=h.index)
    wi_major = h.writein & (ps != "OTHER")
    for i in h.index[wi_major]:
        L("House", h.at[i, "state_po"], h.at[i, "district"], h.at[i, "candidate"], "party_simplified", ps[i], "OTHER", "B-16 write-in tagged %s -> OTHER" % h.at[i, "party"])
    ps[wi_major] = "OTHER"
    for i in h.index[h.party.isin(dem - {"DEMOCRAT"}) | (h.party == "REPUBLICAN, LIBERTARIAN")]:
        L("House", h.at[i, "state_po"], h.at[i, "district"], h.at[i, "candidate"], "party_simplified", "(OTHER under exact map)", ps[i], "B-16 %s" % h.at[i, "party"])
        if h.at[i, "party"] == "REPUBLICAN, LIBERTARIAN":
            notes[i] = "Party 'REPUBLICAN, LIBERTARIAN' (one combined line); coded REP, the CES label (rule 11)."

    # 5. ME-2: Maine SoS first-choice (round 1) counts (rule 13, B-18)
    me = pd.read_excel(DL / "me/cd2_1st_choices.xlsx", header=None)
    tot = me[me[2] == "Statewide Totals"]
    assert len(tot) == 1
    tot = tot.iloc[0]
    assert list(me.iloc[0, 3:8]) == ["Golden, Jared Forrest", "Theriault, Austin", "Others", "BLANK", "TBC"]
    golden, theriault, others, blank, tbc = (int(tot[k]) for k in range(3, 8))
    assert golden + theriault + others + blank == tbc == 402936
    for cand, v in [("JARED F. GOLDEN", golden), ("AUSTIN THERIAULT", theriault)]:
        i = h.index[(h.state_po == "ME") & (h.district == 2) & (h.candidate == cand)]
        assert len(i) == 1
        i = i[0]
        L("House", "ME", 2, cand, "candidatevotes", int(h.at[i, "candidatevotes"]), v, "B-18 rule 13: Maine SoS round-1 (first-choice) count replaces MEDSL final-round count")
        h.at[i, "candidatevotes"] = v
        source[i] = ME_CD2_FIRST
        notes[i] = ("First-choice count from Maine SoS 'Nov24 CG2 1st Choices' (Statewide Totals; 1st choice results reported by the municipalities), "
                    "as in 2018 and 2022. MEDSL had the certified RCV central-count Summary Report (11/15/2024), whose 'Round 1' (Golden 197,151, "
                    "Theriault 194,445, exhausted 11,340) comes after write-ins are eliminated and skipped first rankings are advanced. Blanks 11,997 excluded (rule 7).")
    # 5b. ME-1: MEDSL predates the SoS correction; use 'Rep to Congress - District 1 FINAL-Corrected 20241206'
    m1 = pd.read_excel(DL / "me/cd1_final.xlsx", header=None)
    assert list(m1.iloc[0, 2:7]) == ["ALCORN, ETHAN WELD", "PINGREE, CHELLIE", "RUSSELL, RONALD C.", "BLANK", "TBC"]
    t1 = m1[m1[1] == "CD1 TOTALS"].iloc[0]
    a, pi, ru, bl, tb = (int(t1[k]) for k in range(2, 7))
    assert a + pi + ru + bl == tb
    for cand, v in [("ETHAN WELD ALCORN", a), ("CHELLIE PINGREE", pi), ("RONALD C. RUSSELL", ru)]:
        i = h.index[(h.state_po == "ME") & (h.district == 1) & (h.candidate == cand)]
        assert len(i) == 1
        i = i[0]
        L("House", "ME", 1, cand, "candidatevotes", int(h.at[i, "candidatevotes"]), v, "certified ME SoS 'FINAL-Corrected 20241206' replaces MEDSL's pre-correction count")
        h.at[i, "candidatevotes"] = v
        source[i] = ME_CD1_FINAL
        notes[i] = "Maine SoS 'Rep to Congress - District 1 FINAL-Corrected 20241206' (CD1 TOTALS); MEDSL V15 had the pre-correction count. No write-in column in the certified file; blanks 13,654 excluded."
    assert ((h.state_po == "ME") & (h.district == 1)).sum() == 3

    new = h[(h.state_po == "ME") & (h.district == 2)].iloc[[0]].copy()
    new["candidate"] = "WRITEIN"
    new["party"] = "NA"
    new["writein"] = True
    new["candidatevotes"] = others
    new["fusion_ticket"] = False
    new["line"] = -1
    new.index = [h.index.max() + 1]
    h = pd.concat([h, new])
    party = pd.concat([party, pd.Series([np.nan], index=new.index)])
    ps = pd.concat([ps, pd.Series(["OTHER"], index=new.index)])
    source = pd.concat([source, pd.Series([ME_CD2_FIRST], index=new.index)])
    notes = pd.concat([notes, pd.Series(["Maine SoS first-choice 'Others' column (declared write-in Diana Merenda and other write-ins), round 1."], index=new.index)])
    L("House", "ME", 2, "WRITEIN", "(new row)", "", others, "B-18 round-1 'Others' (write-ins) from Maine SoS first-choice file")

    out = pd.DataFrame({
        "year": 2024,
        "state": h.state,
        "state_abs": h.state_po,
        "state_fips": h.state_fips.astype(int),
        "office": "US HOUSE",
        "district": h.district.astype(int),
        "stage": "gen",
        "special": False,
        "candidate": h.candidate,
        "Incumbent": np.nan,
        "party_detailed": party,
        "writein": h.writein.astype(bool),
        "candidatevotes": h.candidatevotes.astype(int),
        "totalvotes": 0,
        "party_simplified": ps,
        "cand_num": np.nan,
        "concurrent_special": False,
        "notes": notes,
        "incumbent": np.nan,
        "source": source,
    })
    out["_o"] = h.line.replace(-1, 10**9).values
    out = out.sort_values(["state", "district", "_o"]).drop(columns="_o").reset_index(drop=True)
    # totalvotes = sum of the district's rows after the drops
    old_tv = h.groupby(["state_po", "district"]).totalvotes.first()
    out["totalvotes"] = out.groupby(["state", "district"]).candidatevotes.transform("sum").astype(int)
    for (st, dist), tv in out.groupby(["state_abs", "district"]).totalvotes.first().items():
        if tv != old_tv[(st, dist)]:
            L("House", st, dist, "(all rows)", "totalvotes", int(old_tv[(st, dist)]), int(tv), "recomputed as sum of the district's candidate rows")
    # cand_num: 1 = top DEM major line, 2 = top REP major line (2006-2022 convention; cosmetic)
    for (st, dist), g in out.groupby(["state_abs", "district"]):
        for party_, num in [("DEM", 1), ("REP", 2)]:
            gg = g[g.party_simplified == party_]
            if len(gg):
                out.loc[gg.candidatevotes.idxmax(), "cand_num"] = num
    out = out[COLS["house"]]
    return out


# ---------------------------------------------------------------- Governor
def build_governor():
    g = pd.read_excel(DOWN / "Governor_Returns_2024.xlsx")
    assert len(g) == 49 and list(g.columns) == COLS["gov"]
    g = g.copy()
    cn = pd.read_csv(REPO / "notes/2024-check-results/proposed_rows/governor_cand_num_2024.csv")
    for _, r in cn.iterrows():
        m = (g.state == r.state) & (g.candidate == r.candidate)
        assert m.sum() == 1, r.candidate
        i = g.index[m][0]
        assert i + 2 == r.excel_row and pd.isna(g.at[i, "cand_num"])
        g.at[i, "cand_num"] = 3.0
        L("Governor", g.at[i, "state_abs"], "statewide", r.candidate, "cand_num", "NA", 3, "A-01 CES listed this third candidate (%s)" % r.ces_GovCand3_post)
    for c in ["special", "writein", "Incumbent"]:
        assert g[c].notna().all()
        g[c] = g[c].astype(bool)
    return g[COLS["gov"]]


def write(df, key):
    with pd.ExcelWriter(NEW[key], engine="openpyxl") as xw:
        df.to_excel(xw, sheet_name=SHEET[key], index=False)


if __name__ == "__main__":
    built = {"pres": build_president(), "sen": build_senate(), "house": build_house(), "gov": build_governor()}
    for k, df in built.items():
        write(df, k)
        print(k, NEW[k].name, df.shape)
    pd.DataFrame(log).to_csv(OUT / "change_log.csv", index=False)
    print("log rows", len(log))
