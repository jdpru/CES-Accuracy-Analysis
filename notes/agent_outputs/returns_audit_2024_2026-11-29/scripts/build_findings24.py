"""Write findings.csv for the 2024 audit: step-1 structural findings and their resolution after step 2.
status: confirmed (from the data alone) | likely (needs an official read) | explained | verified-change | decision | not-found.
usage: python -I build_findings24.py <changes.csv> <out findings.csv>
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common24 import *
CH = pd.read_csv(sys.argv[1]); OUTF = sys.argv[2]
SL = "State_Legislative_and_Constitutional_Offices_2024.xlsx"
rows = []
def add(step, status, file, state, office, district, xrows, votes, eff, desc, resolution):
    rows.append(dict(id=f"F{len(rows)+1:02d}", step=step, status=status, file=file, state=state, office=office, district=district,
                     rows=xrows, votes_affected=votes, share_effect=eff, used_in_paper=(used(state, 2024, office) if office in RACE else ""),
                     description=desc, resolution=resolution))
def ch(state, office, district=None):
    z = CH[(CH.state == state) & (CH.office == office)]
    if district is not None: z = z[z.district.astype(str) == str(district)]
    return z
def chrows(z): return ";".join(str(int(x)) for x in z.xrow)
def chvotes(z): return float((z.new - z.old).abs().sum())

# ---------------- verified changes (step 2)
for (fk, st, off, dist), z in CH[CH.new.notna() & (CH.new != CH.old)].groupby(["file", "state", "office", "district"], sort=False):
    fname = {"sl24": SL, "gov24": "Governor_Returns_2024.xlsx", "senate24": "US_Senate_Returns_2024.xlsx", "house24": "US_House_Returns_2024.xlsx"}[fk]
    detail = "; ".join(f"{c} ({p}) {int(a):,} -> {int(b):,}" for c, p, a, b in zip(z.candidate, z.party, z.old, z.new))
    add(2, "verified-change", fname, st, off, dist, chrows(z), chvotes(z), z.share_effect.iloc[0],
        "Our values differ from the final certified official figures: " + detail, z.basis.iloc[0])

# ---------------- decisions
add(2, "decision", SL, "Washington", "State House", "20-1", "7558", 8295, effect("Washington", "State House", remove=[7558], add={"R": 8295}),
    'Melvin Kaleolani Apana is printed "(Prefers Culture Republican Party)" in the certified canvass (p.7) and coded Other. The Nov 28 hybrid-label rule covers "Independent"-type labels; below 1% they count as the named party.',
    "Decide whether 'Culture Republican' is a hybrid label naming Republican (count R; 0.12% of the chamber, below 1%) or a separate party (keep Other).")
add(2, "decision", SL, "South Carolina", "State Senate", "29", chrows(ch("South Carolina", "State Senate", 29)), 0, "",
    "Besides the certified recount (verified change above), the SC Election Commission's Lee County Recount Evaluation (Nov 26, 2024) gives a 'Final Tabulation' of Chaplin 24,783, Malloy 24,529 (288 double-scanned Lee ballots removed). It is a staff analysis; the State Board never re-certified it.",
    "Recommend the certified recount figures (24,838 / 24,751 / 53).")
add(2, "decision", SL, "Maine", "State House", "98", "", 1, "",
    "The SOS recount update prints Lebida 2,941; the later 'Rep to the Legislature FINAL - Corrected' workbook (Dec 6) prints 2,942, and its TBC 6,186 adds up only with 2,942. Ours = 2,942. Webb 2,996 in both.",
    "Recommend keeping 2,942 (the later corrected certified workbook).")
add(2, "decision", SL, "Indiana", "State House", "63", "", 2, "",
    "Indiana's Election Division results table ('certified', updated Dec 31, 2024) prints Lindauer 21,652, Kendall 6,710; the Dec 13 precinct archive (= ours, = proposer) prints 21,651 / 6,709. The same +1 pattern holds for AG (Rokita 1,669,587, Wells 1,168,513 vs ours one lower). For Governor, ours equals the House Journal of Jan 9, 2025 (the joint-convention return), which differs from both.",
    "Decide which Indiana source governs; recommend the Election Division certified table for legislative and AG, and the House Journal (ours) for Governor.")
add(2, "decision", SL, "Minnesota", "State Senate", "45", "", 0, "",
    "A November 5 special election for a vacancy in Senate District 45 (certified; 56,818 votes) is not in our file. The Minnesota Senate was otherwise not up in 2024, so including it (rule 2: November special in a seat with no regular race) would create a 2024 MN Senate benchmark from a single district.",
    "Decide whether a chamber-year made of a lone special counts; recommend leaving it out (no regular election for the chamber).")
# ---------------- not found / single read
add(2, "not-found", SL, "Arizona", "State House", "2", "", 0, "",
    "Maricopa County recounted LD 2 (results announced Dec 9, 2024). The official recount report is behind a Cloudflare check; ours and both readings have the certified canvass figures (Simacek 47,801, Wilmeth 46,942, Bradshaw 46,810, Simes 15,946). Unofficial reports give Wilmeth 46,943, Bradshaw 46,809.",
    "Needs a person to open the Maricopa/azsos recount report in a browser.")
add(2, "not-found", SL, "Minnesota", "State House", "14B", "", 1, "",
    "Partial recount (3 Sherburne precincts): official recount pages show Wolgamott -1 in the recounted precincts; no official document prints a post-recount district total (the amended canvass covers 54A only). Ours = certified canvass (Wolgamott 10,005, Ek 9,814).",
    "No change under rule 1 (never infer a number). 48B's partial recount changed nothing.")
add(2, "not-found", "US_Senate_Returns_2024.xlsx", "Michigan", "US Senate", "statewide", "", 0, "",
    "The verifier could not reach the certified results (MVIC behind Cloudflare). The proposer's reading of the official page matches ours.", "Single official read; matches ours.")
add(2, "not-found", "US_Senate_Returns_2024.xlsx", "Wisconsin", "US Senate", "statewide", "", 0, "",
    "The verifier could not reach the WEC report (Cloudflare). The proposer's reading of the WEC county report matches ours.", "Single official read; matches ours.")
add(2, "not-found", "US_Senate_Returns_2024.xlsx", "Pennsylvania", "US Senate", "statewide", "", 0, "",
    "electionreturns.pa.gov is behind a bot check; the verifier recorded no statewide figure (county sums of the official export equal ours). The proposer's reading of the official page matches ours. The statewide recount was halted after Casey conceded.", "Single official read; matches ours.")
# ---------------- explained (step 1 hits and step 2 differences that need no change)
E = [
 (1, SL, "", "", "", "Structure: no exact duplicates (1a), no candidate twice in a contest (1b), no row or contest copied between contests (1c2, 1c3), no district under two spellings (1d), no aggregate or non-vote rows (2a, 2b, 2c, 4e), no county-level rows (2d). The 267 identical vote counts across contests (1c) are different candidates; the 13 matches to federal rows (1c4) are coincidences.", "No action."),
 (1, SL, "", "", "", "Fusion: 760 fusion-line rows; none with identical votes on two lines, and every candidate's lines use byte-identical names (1b3, 1b4), so the fusion rule groups them correctly.", "No action."),
 (1, SL, "", "", "", "total_votes equals the sum of the contest's rows in every contest (2f-2i = 0), so it is derived, not printed, and cannot serve as an internal check.", "No action; step 2 compared with printed totals instead."),
 (1, SL, "Florida/Hawaii/Oklahoma", "", "", "118 rows with missing votes are the canceled contests (FL 17, HI 19, OK 82); step 2 confirmed each against official candidate lists (names differ only in format). Candidate and party came from Ballotpedia, but no number did.", "No action."),
 (1, SL, "", "", "", "Coverage: district counts equal the seats up in every chamber; the extra contests are the November specials already included (IL SD 5/20/27/53, OH SD 33, UT SD 12, OK SD 46, ND SD 9/15 and HD 9/15/23), each in a seat with no regular race that day (7a, 7b, 7c).", "No action."),
 (1, SL, "", "", "", "Step-1 outliers (3a per-seat totals, 3b ratio to 2022, 13 D/R label changes from 2020/2022, 4b/4c write-in coding) were all re-read in step 2 and match the official documents (e.g. GA HD56 Mainor, WY HD44 Filer and WV switchers are printed with their 2024 party; CO HD37/61, WA LD14, MT HD61 totals are as printed).", "No action."),
 (2, SL, "South Dakota", "State Senate", "17", "Ours 7,796 (certified state canvass, JD Nov 28); the Feb 2025 Election Returns booklet prints 5,997; the Clay and Union county abstracts support 7,796.", "Prior decision confirmed."),
 (2, SL, "South Dakota", "State House", "6/10/16", "The booklet cuts off the party of Campbell, Nelson and Ness; the certified state canvass prints DEM; ours codes all three D.", "Ours correct."),
 (2, SL, "Vermont", "State Senate", "Bennington/Orange/Orleans/Windsor", "The SOS Winner Listing is 1-2 votes lower than the Election Archive for 9 candidates; ours = archive. The BEN-2 town return shows write-ins for printed candidates credited to them (17 V.S.A. 2587(c)(1)), which explains the archive figures.", "Ours correct."),
 (2, SL, "Massachusetts", "State House", "6th Worcester", "The March 5, 2024 special election is a separate contest; ours has the November regular only.", "Ours correct."),
 (2, SL, "Iowa", "State House", "63", "Koether's 984 Winneshiek votes appear in the results export but not in the certified canvass; ours leaves them out with a note.", "Ours correct."),
 (2, SL, "North Carolina", "State House/Senate", "HD85, SD47", "The precinct file differs by 1-3 votes in Mitchell County; ours = the certified Nov 26 PDF.", "Ours correct."),
 (2, SL, "Oklahoma", "State Senate", "48", "Unexpired-term seat decided in the June primary (Nikki Nice, D); no general-election votes; not in our file.", "No effect; could be added as an NA row for completeness."),
 (2, SL, "Hawaii", "State House/Senate", "HD1, SD5", "HD1's candidate died and the seat is filled by appointment; SD5 vacancy was decided in the primary. No general-election votes.", "No effect."),
 (2, "Governor_Returns_2024.xlsx", "Utah", "Governor", "statewide", "Our 'Write-Ins / SCATTERED' 525 row is the Tautuaa/Fisk write-in ticket; 'INVALID WRITE IN' (4,464) is excluded both by the canvass total and by us.", "Label fix only (candidate name)."),
 (2, "Governor_Returns_2024.xlsx", "Indiana", "Governor", "statewide", "Ours = House Journal of Jan 9, 2025 (Braun 1,566,080; Stried 59), the legally published return; the Election Division table and the precinct archive differ by 1-7.", "Ours correct."),
 (2, "US_House_Returns_2024.xlsx", "Maine", "US House", "2", "Ours = municipal first-choice returns (JD decision, same basis as 2018/2022); the RCV round-1 summary prints Golden 197,151, Theriault 194,445.", "Prior decision."),
 (2, "US_House_Returns_2024.xlsx", "Florida/Oklahoma", "US House", "FL-20, OK-3", "Unopposed; MEDSL's 1-vote placeholder where the official result prints no votes. Share is 100% either way.", "No effect."),
 (2, "US_Senate_Returns_2024.xlsx", "", "US Senate", "", "MEDSL aggregates named write-ins into one row in 10 states; the totals equal the official named write-ins.", "No effect."),
 (2, "US_Senate_Returns_2024.xlsx", "Mississippi", "US Senate", "statewide", "The SOS Official Recapitulation (Nov 22) and the signed Certification of Vote (Dec 2) differ; ours = the certification.", "Ours correct."),
]
for step, f, st, off, dist, desc, res in E:
    add(step, "explained", f, st, off, dist, "", "", "", desc, res)
W = [("West Virginia", "SD10 Forbes 20; HD28 Smith 115"), ("Montana", "HD22 Whitaker 34; HD33 Hoiland 263; HD41 peppers 1"),
     ("Oregon", "'Miscellaneous' write-ins in every contest"), ("Kentucky", "SD29 all-write-in contest, 19,402 votes"), ("Wyoming/Rhode Island", "write-ins above 2% of the chamber")]
for st, d in W:
    add(1 if "above 2%" in d or "SD29" in d else 2, "explained", SL, st, "", "", "", "", "",
        f"Write-ins (reported, not changed; the write-in pass owns these): {d}. Named write-ins in our file come from the state's separate official write-in report where the canvass does not print them.", "Write-in pass.")
pd.DataFrame(rows).to_csv(OUTF, index=False)
print(pd.DataFrame(rows).status.value_counts().to_string())
