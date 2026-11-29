"""Write hits.csv for p1_7_stateleg. Usage: python -I write_hits.py <out_dir>"""
import sys
import pandas as pd

O = sys.argv[1].rstrip("/") + "/"
L = "raw/2024_returns/legislature/"
H = []


def h(cid, st, off, dist, cands, ev, sev, rule="", dec="", act="", year=2024):
    H.append(dict(check_id=cid, year=year, state=st, office=off, district=dist, candidates=cands, evidence=ev, severity=sev,
                  rule_applied=rule, decision_needed=dec, proposed_action=act))


SK = "skip_conditions_final.xlsx rows (Skip?=TRUE) for {r}_CANDIDATE_rc and {r}_PARTY_rc, Reason '{why}'"
# ---------------- E12: chambers not up
for st, nm in [("AL", "ALABAMA"), ("LA", "LOUISIANA"), ("MD", "MARYLAND"), ("MS", "MISSISSIPPI"), ("NJ", "NEW JERSEY"), ("VA", "VIRGINIA")]:
    for off, r in [("State House", "ST_REP"), ("State Senate", "ST_SENATOR")]:
        h("E12", nm, off, "", "", f"No {st} legislative file in raw/2024_returns/legislature/ (NOTES.md 'Scope': 'No regular legislative elections were requested for AL, LA, MD, MS, NJ, or VA'); tracker.csv has no {st} legislative rows. Calendar (outside knowledge): {st} legislature elected in odd years or 2022/2026. Specials in Nov 2024 not checked (no source collected).",
          "fyi", "rule 12", "", SK.format(r=r, why="Election did not occur in this year") + " (only if the CES asked the item in this state; see p1_5 coverage)")
h("E12", "MICHIGAN", "State Senate", "", "", f"{L}MI/MI_state_house_district_sos.txt has 0 rows whose OfficeDescription contains SENATOR (parse_leg.py log 'MI_senate_rows | 0'); NOTES.md Scope: 'Michigan and Minnesota regular coverage is House only'. MI Senate 4-year terms elected 2022.",
  "fyi", "rule 12", "", SK.format(r="ST_SENATOR", why="Election did not occur in this year"))
h("E12", "MINNESOTA", "State Senate", "45", "", f"{L}MN/MN_statehouse_precinct_sos.xlsx sheet Notes: 'Includes special election for Minnesota Senate District 45' (columns MNSENR/MNSENDFL/MNSENWI/MNSENTOTAL); tracker MN row: 'Workbook Senate45 special is separate from regular House scope'. MN Senate elected 2022 (4-yr). Only-special chamber.",
  "blocker", "rule 12", "", SK.format(r="ST_SENATOR", why="Election did not occur in this year (only a special election in District 45)") + "; do NOT add the SD45 special to the 2024 benchmark file (it would become the 'statewide' MN Senate benchmark, cf. MN 2008, SC 2014)")
h("E12", "NEBRASKA", "State House", "", "", "Unicameral; only 'state_senate' tracker row (Nebraska Legislature, 25 odd districts).", "fyi", "rule 12", "", SK.format(r="ST_REP", why="Unicameral, no election"))
for st, off, ev in [("ILLINOIS", "State Senate", "20 regular contests (districts 1,4,7,...,58) + 4 unexpired-term specials in IL_legislature_county_sbe.txt lines 2290-2857; 20/59 = 0.34 of BP max (59 in 2012/2022). IL 2-4-4 cycle: 2024 is a regular year for one-third of seats."),
                    ("HAWAII", "State Senate", "8 contests in HI_legislature_district_sos.pdf; 12 seats up (4 canceled, NOTES 'HI state_senate final audit correction'); 8/21 BP max = 0.38. Regular staggered election."),
                    ("OKLAHOMA", "State House", "32 contests in OK_legislature_state_electionboard.csv vs 101 seats up (69 canceled, NOTES 'OK house'); 32/101 = 0.32. Regular election; canceled seats had no general vote.")]:
    h("E12", st, off, "", "", ev + " Ratio < 0.4 but the calendar shows a regular 2024 general, so this is not a special-only chamber.", "fyi", "rule 12 (not triggered)", "", "none (disclose); see E17 for OK")

# ---------------- E11: specials in sources
for st, off, dist, ev in [
    ("ILLINOIS", "State Senate", "5;20;27;53", "IL_legislature_county_sbe.txt lines 2333, 2452, 2521, 2774: '(For an unexpired 2-year term)'. Same-day with the chamber's regular election; no district has both a regular and a special contest."),
    ("NORTH DAKOTA", "State House", "9;15;23", f"{L}ND/ND_state_house_district_sos.csv ContestName 'State Representative Unexpired 2-Year Term' (District 9 VoteFor=2, 15 VoteFor=2, 23 VoteFor=1); regular House districts are even-numbered + 4A/4B."),
    ("NORTH DAKOTA", "State Senate", "9;15", f"{L}ND/ND_state_senate_district_sos.csv ContestName 'State Senator Unexpired 2-Year Term' for districts 9 and 15 (24 rows)."),
    ("OHIO", "State Senate", "33", f"{L}OH/OH_legislature_county_sos.xlsx sheet 'General Assembly' header 'State Senator - District 33 / Unexpired Term Ending 12/31/2026'."),
    ("OKLAHOMA", "State Senate", "46", f"{L}OK/OK_legislature_state_electionboard.csv race_description 'FOR STATE SENATOR DISTRICT 46 (UNEXPIRED TERM)'."),
    ("UTAH", "State Senate", "12", "tracker UT state_senate: '14 regular seats ... plus District12 special two-year term' (county supplement SaltLake)."),
    ("MASSACHUSETTS", "State House", "6th Worcester (special ID 160911)", "tracker/NOTES: collector removed the 6th Worcester Special General Election file; regular ID 165454 retained. Verify the special is not re-added."),
]:
    h("E11", st, off, dist, "", ev, "fyi", "rule 12 (drop same-day specials when the chamber held a regular election); E11 anti-join practice", "",
      "Leave these contests out of the 2024 file, or include them with special_election=TRUE and add them to mixed_in_special_election_candidates.xlsx; the BP-style aggregator sums every row of the state-year, so an unflagged special is silently counted")
h("E11", "NORTH DAKOTA", "State Senate", "6;8;10;20;26;28;36;44", "", "These districts appear as regular (not 'Unexpired') contests in 2024 ND_state_senate_district_sos.csv AND as 2022 State Senate contests in State_Legislative_and_Constitutional_Offices_2006_2023.xlsx (ND 2022: 32 districts). Likely 2022-redistricting term staggering, not specials; not verified.",
  "fyi", "", "", "none (disclose); confirm ND 2022 terms if JD wants")
h("E11", "SEVERAL", "State Senate", "", "", "2022/2024 senate district overlap is expected and not a special: AR 18/18, DE 10/10, FL 18/18, IL 20/20, TX 15/15 (all seats elected in 2022 after redistricting), GA 56 (2-yr terms), WV 17 (two seats per district). PA SD5 2022 and WA SD27 2022 overlaps were 2022 specials already on the removal list. No 2024 district has two contests except NH (below).",
  "fyi", "", "", "none")
h("E11", "NEW HAMPSHIRE", "State House", "Strafford 4; Grafton 7; Hillsborough 9,17,18,24; Sullivan 5", "", f"{L}NH/house/NH_statehouse_strafford_sos.xls has a second 'District No. 4 (3) RECOUNT FIGURES' block (same 7 candidates, e.g. Howard 4199 vs 4200). Grafton 7, Hillsborough 9/17/18/24 and Sullivan 5 have interleaved 'RECOUNT' columns after each candidate. A naive parse counts the recount as an extra contest or as ~52k extra write-in votes (parse_leg.py before fix).",
  "blocker", "", "", "Returns fix when building: use the RECOUNT figures once per district and drop the original columns/block")
h("E11", "MONTANA", "State House", "57", "Malone (R); Rosenzweig (D)", f"{L}MT/MT_statehouse_recount_sos.pdf: recount Malone 3,785, Rosenzweig 3,802 supersedes base canvass HD57 (tracker MT house).", "fyi", "", "", "Returns fix: use recount totals for HD57")
h("E11", "ALASKA", "State House", "28", "", f"{L}AK/AK_statehouse_recount_sos.pdf (official recount summary 12/9/2024) supersedes HD28 in AK_stateleg_district_sos.pdf; use first-preference (rule 13).", "fyi", "rule 13", "", "Returns fix: HD28 first-round counts from the recount summary")

# ---------------- E2 fusion / name variants
h("E2", "NEW YORK", "State Senate", "10", "Michael A. O'Reilly (REP, CON); Michael A. OReilly (CSP)", "NY_legislature_district_sboe.txt:1001-1004: REP 25,129 + CON 2,151 + CSP 393 under 'OReilly' = candidate total 27,673 printed on line 1001. Exact-name collapse would leave 393 votes on Other.",
  "fyi", "rule 9", "", "Crosswalk entry OReilly -> O'Reilly (moot if the NY Senate is skipped, see E3)")
h("E2", "NEW YORK", "State House;State Senate", "", "", "Fusion lines with identical raw names: CON 137, WOR 90, plus CSP/WTP/PFP/CSS/LOC/TRU/POP/MVF/ER/RF singles (e2_fusion.csv). Only one raw-name variant found (O'Reilly).",
  "fyi", "rule 9", "", "none: exact-name collapse in make_bp_prop_table handles these")
h("E2", "CONNECTICUT", "State House;State Senate", "", "", "CT_legislature_district_sos.txt: 156 Independent/WFP lines (House 56 IND + 61 WFP; Senate 21 + 18) whose names are byte-identical to the D or R line in the same district (e2_fusion.csv raw_differs=FALSE for all). No D+R cross-nomination in 2024 (unlike CT 2008).",
  "fyi", "rule 9", "", "none if each fusion line is written as its own row with the same candidate string and office_district")
h("E2", "SOUTH CAROLINA", "State House;State Senate", "", "", f"{L}SC/SC_legislature_district_sos.zip summary.csv lists each candidate once with one party code and the code prefixed to the name ('REP Wes Climer', 'WRK Kiral Mace', 'ALN Sarah Work'). Separate fusion lines (if any) are not visible, so rule 9/10 cannot be tested; SC 2012 Senate was skipped for D+R cross-filing.",
  "decision", "", "Accept the SC summary (one label per candidate) or pull SC per-party-line results to test for D+R cross-nomination?", "Strip the party-code prefix from names; obtain line-level SC data if JD wants the rule-10 test")

# ---------------- E3 cross-filing
h("E3", "NEW YORK", "State House", "41;59", "Kalman Yeger (DEM/REP/CON 37,348); Jaime R. Williams (DEM/REP/CON 41,030)", "NY_legislature_district_sboe.txt:2499-2501 and 2773-2775. Rule-10 test (rule10_test.csv): assembly D share 54.82 (ambiguous->D) vs 53.74 (->R or Other) = 1.08 pt >= 1 pt. Near the threshold; denominators exclude Blank/Void, include Scattering.",
  "blocker", "rule 10", "", "Skip rows NEW YORK 2024 ST_REP_CANDIDATE_rc and ST_REP_PARTY_rc, Reason 'Audit sheet shows candidates appearing on multiple party lines, including both Democratic and Republican lines.' (same wording as NY 2006-2016)")
h("E3", "NEW YORK", "State Senate", "22", "Simcha Felder (DEM/REP/CON 74,999)", "NY_legislature_district_sboe.txt:1188-1190; rule-10 move 1.01 pt. Precedent: skip_conditions_final.xlsx has NY ST_SENATOR skip rows for every year 2008-2022 with this reason.",
  "blocker", "rule 10; precedent", "", "Skip rows NEW YORK 2024 ST_SENATOR_CANDIDATE_rc and ST_SENATOR_PARTY_rc, Reason 'Audit sheet shows candidates appearing on multiple party lines, including both Democratic and Republican lines.'")
h("E3", "VERMONT", "State House", "Franklin_1;Franklin_2;Franklin_4;Franklin_5;Franklin_6;Rutland_8;Washington-Orange", "Bartley; Branagan; Dickinson; Walker; Oliver; Hango; Laroche; Gregoire; Malay; Mcfaun (all 'Republican/Democratic')", "VT/house/VT_statehouse_<district>_sos.csv party row 'Republican/Democratic'; 10 candidates, 30,014 votes = 6.6% of chamber candidate votes; D share 63.6 (->D) vs 57.0 (->R/Other) = 6.6 pt.",
  "blocker", "rule 10", "", "Skip rows VERMONT 2024 ST_REP_CANDIDATE_rc and ST_REP_PARTY_rc, Reason 'Party-level benchmark ambiguous: candidates whose official label names a major party without being simply that party (candidates cross-filed as both Democratic and Republican) received enough votes that assigning them to the Democratic or Republican Party could change the compared party or move its share by at least 1 point.'")
h("E3", "VERMONT", "State Senate", "Franklin;Lamoille", "Randy Brock; Robert W. Norris; Richard A. Westman ('Republican/Democratic')", "VT/senate/VT_statesenate_Franklin_sos.csv and _Lamoille_sos.csv; 39,892 votes = 6.0% of chamber; D share 60.8 (->D) vs 54.8 = 6.0 pt.",
  "blocker", "rule 10", "", "Skip rows VERMONT 2024 ST_SENATOR_CANDIDATE_rc and ST_SENATOR_PARTY_rc, same rule-10 reason wording as NH 2006")
h("E3", "PENNSYLVANIA", "State House", "32", "JOE MCANDREW ('Democratic / Republican')", f"{L}PA/PA_legislature_district_sos.xlsx Party Name 'Democratic / Republican', 31,207 votes; rule-10 move 0.49 pt (< 1 pt), compared party unchanged.",
  "decision", "rule 10 (keep)", "Which party_simplified for McAndrew? The CES shows no state-leg names, so rule 11 cannot settle it. Precedent varies: VT 2020-22 coded such candidates Republican; OR 2022 split 4 R / 1 D.", "Keep PA House; code McAndrew per JD (he is the Democratic incumbent: outside knowledge, unverified)")
h("E3", "NEW HAMPSHIRE", "State House", "Carroll 6; Rockingham 38", "Kayla Hewitt (i&d 2,862); Janet Larsen (i&r 5,007)", "NH house workbooks party suffix 'i&d' / 'i&r' (Independent + one major). One major party only: fusion, not cross-filing.",
  "fyi", "rule 9", "", "Code Hewitt Democrat, Larsen Republican")
h("E3", "OREGON", "State House;State Senate", "", "", "2024 source is the Blue Book (statewide/OR/OR_ag_state_sos.pdf, text lines ~100-400) with a single party letter per candidate (e.g. 'Smith, David Brock (R)**'); cross-nominations are not shown. OR 2022 in the 2006-2023 file had 'Democratic Party, Republican Party' candidates with 5.96% (House) and 4.47% (Senate) of chamber votes.",
  "decision", "", "Pull an OR source listing all nominating parties (SoS abstract) before deciding rule 10 for OR 2024?", "Obtain OR abstract of votes with full party nominations; rerun the rule-10 test")
for st, rows in [("VERMONT", "House 2020 6.73%, 2022 6.28%; Senate 2020 6.65%, 2022 4.97% (12/11/4/3 rows, all coded Republican)"), ("OREGON", "House 2022 5.96% (5 rows coded Republican); Senate 2022 4.47% (1 row coded Democrat)")]:
    for y in ([2020, 2022] if st == "VERMONT" else [2022]):
        h("E3", st, "State House;State Senate", "", "", f"Pre-2024 live defect. State_Legislative_and_Constitutional_Offices_2006_2023.xlsx party_original 'Democratic Party, Republican Party' (D+R cross-nominated): {rows}. No skip rows exist for these state-years; rule 10's 1-pt test would exclude them.",
          "blocker", "rule 10", "", f"Skip rows {st} {y} ST_REP_* / ST_SENATOR_* (check each chamber's 1-pt test first); add to the catalog section 5 list", year=y)

# ---------------- E4 labels
h("E4", "WASHINGTON", "State House;State Senate", "SD9; HD9-1; HD20-2", "Mark G. Schoesler (57,974); Mary Dye (50,468); Ed Orcutt (66,170)", f"{L}WA/WA_stateleg_district_sos.csv Party '(Prefers GOP Party)'.", "fyi", "rule 11 (GOP = Republican; precedent fix of 'Prefers G.O.P.')", "", "party_simplified 'Republican'")
h("E4", "WASHINGTON", "State House", "HD20-1", "Melvin Kaleolani Apana (8,295)", "Party '(Prefers Culture Republican Party)'; rule-10 move 0.12 pt.", "fyi", "rule 10 (keep; < 1 pt)", "", "Keep chamber; party_simplified 'Other' (not simply Republican)")
h("E4", "WASHINGTON", "State House;State Senate", "", "", "All WA labels are '(Prefers X Party)': Democratic 112 rows, Republican 100, GOP 3, Culture Republican 1, Conservative 1, Libertarian 2, '(States No Party Preference)' 4; write-ins have party ' '. House contests are position-numbered ('LEGISLATIVE DISTRICT 1 - State Representative Pos. 1'), mixed case.",
  "fyi", "rule 11", "", "Map '(Prefers Democratic Party)'->Democrat, '(Prefers Republican Party)'/'(Prefers GOP Party)'->Republican; one office_district per position")
h("E4", "VERMONT", "State House;State Senate", "", "", "VT CSV party rows 'Democratic/Progressive' (8) and 'Progressive/Democratic' (6), 'Republican/Libertarian' (1): one major party each. Precedent (2006-2022 file): 'Democratic/Progressive' and 'Democratic Party, Vermont Progressive Party' coded Democrat.",
  "fyi", "rule 9", "", "Code D/P and P/D Democrat, R/L Republican (moot if VT chambers are skipped under rule 10)")
h("E4", "NORTH DAKOTA", "State House;State Senate", "", "", "ND legislative CSVs use PartyCode 'DEM' (42 rows), not 'Democratic-NPL'; 'NON' = write-in rows; one 'IND'.", "fyi", "", "", "Map DEM->Democrat; no NPL issue in the legislative file")
h("E4", "UTAH", "State House;State Senate", "", "", "'(IAP)' appears once in UT_legislature_district_sos.txt (line 52, a statewide header), not in a legislative contest. Patrick Belmont (House, Cache county report) has a blank party as printed (tracker UT house).",
  "fyi", "rule 11", "", "Leave Belmont as Other unless JD supplies a source")
h("E4", "OHIO", "State House", "97", "Scott Wilson (12,120)", f"{L}OH/OH_legislature_county_sos.xlsx 'General Assembly' header 'Scott Wilson' with no '(D)'/'(R)' suffix (tracker OH house notes it); other HD97 candidates carry parties.",
  "decision", "", "What party is Scott Wilson (HD97)? The source prints none; coding him Other vs a major party changes the HD97 contest.", "Confirm from OH SoS candidate list; otherwise code Other")
h("E4", "SEVERAL", "State House;State Senate", "", "", "Label variants needing canonicalization to exactly 'Democrat'/'Republican' (party_labels.csv): AR DEM/REP plus D/R (6 rows); CA DEM/REP; CT 'Democratic Party'/'Republican Party'; DE 'Democratic Party'; FL Democrat/Republican; GA Dem/Rep; IN/MA/ME/PA/TN/VT Democratic/Republican; MI DEMOCRATIC/REPUBLICAN; MN DFL/R; NC/ND/NV/OK/SC/WV DEM/REP; NH d/r; NY DEM/REP; OH D/R; WA '(Prefers ...)'. IA has no party labels at all (see E17).",
  "fyi", "inventory section 4 (party exactly 'Democrat'/'Republican')", "", "Explicit per-state mapping table in the 2024 build; assert the output set is {Democrat, Republican, other strings}")
h("E4", "SEVERAL", "State House;State Senate", "", "", "Non-candidate columns that must not become candidate rows: ME HD8 column 'TBD' (5,309 = total ballots; Collins 1,096 + Quint 3,865 + blanks) in ME_statehouse_district_sos.xlsx; 'Total Ballots Cast' column in 75 of 125 VT district CSVs; NV XML 'RaceTopTwo' duplicate elements; NE/AZ/OR/VT-PDF winner markers in names.",
  "blocker", "", "", "Returns fix when building: drop TBD/TBC/Total Ballots Cast/Undervotes/Overvotes/Blanks columns; read only Race elements in NV XML")

# ---------------- D2
h("D2", "NEW YORK", "State Senate", "10", "Michael A. O'Reilly / Michael A. OReilly", "Same person, apostrophe dropped on the CSP line (NY_legislature_district_sboe.txt:1004); SequenceMatcher 1.00 after normalization.", "fyi", "rule 9", "", "Crosswalk entry (moot if NY Senate skipped)")
h("D2", "SEVERAL", "State House", "GA HD41; NH Hillsborough 4; VT Grand_Isle-Chittenden; VT Windsor_3", "Andrea Smith/Michael Smith; Ray Newman/Sue Newman; Michael R. Morgan/Leland Morgan; Keith Stern/Judith Stern", "Same last name, different first names (d2_pairs.csv); different people (GA pair are opposing parties; the others are running mates in multi-member districts).", "fyi", "", "", "none (false positives: relatives)")
h("D2", "SEVERAL", "State House;State Senate", "", "", "Name decorations that defeat exact matching: GA '(I) (Rep)' suffixes; SC party-code prefixes; OH '(WI)*'; NC '(Write-In)'; TN 'Write-In - Name'; AZ '*' winner and '(Write-In)'; OR '**' winner; NE '✔' winner and names split over two lines; VT AG PDF 'Charity R. Clark*'; AZ HD11 printed 'Joseph Charles Charles Dailey'; OR Blue Book text has OCR-like typos ('Wlnsvey', 'Kathloeen').",
  "fyi", "rule 19 context", "", "Strip decorations in the builder; verify OR names against the image")

# ---------------- E13 / E17
h("E13", "FLORIDA", "State House;State Senate", "House 21,41,44,88,92,95-99,101,104,107-109; Senate 15,17", "15 + 2 Democrats (NOTES 'Florida house/senate omitted unopposed winners')", "FL_legislature_county_sos.txt has 105/120 House and 18/20 Senate districts; canceled contests are all Democratic, so the computed D share (House 40.6%, Senate 40.9%) excludes D-safe seats. Precedent: BP file FL 2022 has 38% all-NA districts and was kept.",
  "fyi", "rule 14", "", "Add NA-vote rows per BP convention; disclose (Supp. section H)")
h("E13", "HAWAII", "State House;State Senate", "House 2,9,10,18,19,23,25,26,28,33,35,36,43,44,51 (+HD1 vacancy); Senate 1,4,19,24", "", "HI_statehouse_district_sos.pdf (final report) omits 16 House and 4 Senate canceled contests (NOTES 'HI ... final audit correction'). HD1: no general (deceased candidate, appointment), must not get a winner row.",
  "fyi", "rule 14", "", "NA-vote rows for the 15 + 4 canceled contests; no row for HD1; disclose")
h("E13", "UTAH", "State House", "5,7,14,24,36,46,50,51,54,55,56,60,61,72,73,74", "", "Statewide canvass p27 lists these unopposed winners without votes; votes are only in the county canvasses under legislature/UT/counties/ (tracker UT house). Builder must take multi-county totals from the statewide PDF and single-county totals from county PDFs without double-adding.",
  "fyi", "", "", "Returns build: per-district source map (state vs county PDF)")
h("E13", "SEVERAL", "State House;State Senate", "", "", "Share of votes in districts lacking a D or an R candidate (chamber_inventory.csv): DE Senate 0.80, MA House 0.75, AR Senate 0.67, MA Senate 0.65, SC House 0.55, IN Senate 0.55, GA Senate 0.54. These are real uncontested races with votes printed.",
  "fyi", "rule 14", "", "none (disclose; feeds Section H sensitivity)")
h("E17", "OKLAHOMA", "State House", "", "69 canceled seats (NOTES 'OK house' list)", "Only 32/101 districts have vote totals (31.7% < 50%). Precedent: OK House 2022 had 33 districts in the BP file and was kept; HI House 2018 (63% NA) kept; only AR 2008/2010 (no data) skipped.",
  "decision", "", "Keep OK House 2024 (rule 14, like 2022) or skip under E17 (<50% of districts with votes)?", "If kept: NA rows for 69 canceled seats and disclose; if skipped: OKLAHOMA 2024 ST_REP_* skip rows")
h("E17", "OKLAHOMA", "State Senate", "", "13 canceled seats", "11 regular contests with votes of 24 seats up (45.8% < 50%); SD46 is an unexpired-term special (E11).",
  "decision", "", "Keep OK Senate 2024 or skip under E17?", "As for the OK House")
h("E17", "IOWA", "State House;State Senate", "", "", f"{L}IA/IA_legislature_county_sos.zip detail.xls (SpreadsheetML) has candidate names and votes for 100/25 contests but no party labels (tracker IA rows). A party benchmark cannot be built from this file alone.",
  "blocker", "", "", "Add party labels from the IA SoS candidate list or Ballotpedia before building; record party_source")
h("E17", "ARIZONA", "State House;State Senate", "", "", f"{L}AZ/AZ_legislature_district_sos.pdf is a scanned image (Producer 'RICOH IM C4500'; text/returns/.../AZ_legislature_district_sos.txt is 19 bytes). Page 11 viewed: district TOTAL column and a Pima column are present, so the MEDSL Pima no-district problem does not apply to this source; House districts elect 2 seats.",
  "blocker", "", "", "Manual transcription or OCR of pp. 7-14, then verify district totals")
h("E17", "MINNESOTA", "State House", "", "", f"{L}MN/MN_statehouse_precinct_sos.xlsx (certified) has only R/DFL/WI columns; MN_statehouse_district_sos.txt (all 400 candidate rows incl. FPI/AF/IA/LIB/G) sits on a page labelled 'Unofficial Results' (tracker MN house PARTIAL).",
  "decision", "", "Use the unofficial-labelled candidate-level TXT (complete) or the certified major-party-only workbook (minor parties lost from the denominator)?", "Recommend TXT with source note; cross-check R/DFL totals against the workbook")
h("E17", "NEBRASKA", "State Senate", "", "", "NE_state_senate_state_sos.txt prints no party labels (nonpartisan; winner marker '✔'). Precedent: the 2006-2022 file codes every NE senator Other (Independent Not Affiliated / Nonpartisan); 2010 skipped as 'Unicameral, non partisan -> bad data'.",
  "decision", "", "Skip NE 2024 ST_SENATOR as nonpartisan, or keep with all-Other coding as 2012-2022?", "Follow JD's 2012-2022 practice")
h("E17", "NEW HAMPSHIRE", "State House;State Senate", "", "", "Official SoS workbooks; certification wording not found (tracker official_status unknown, PARTIAL; user accepted).", "fyi", "", "", "none (record source)")

# ---------------- build-format notes
h("E13", "INDIANA", "State House;State Senate", "", "", f"{L}IN/IN_legislature_county_sos.csv mixes DataEntryLevelName 'Precinct' (7,164 leg rows) and 'Locality' (233); no county reports at both levels. Precinct-only aggregation loses 23 House and 2 Senate districts (77/23 vs 100/25). Byte-identical to statewide/IN/IN_ag_county_sos.csv.",
  "blocker", "", "", "Returns build: sum both levels")
h("E13", "WYOMING", "State Senate", "", "", f"{L}WY/WY_alloffices_state_sos.zip '2024 General Results Summaries - OFFICIAL.xlsx' sheet 'Statewide Senate Odd' is titled 'Wyoming General Election - August 16, 2022' with '#REF!' rows (stale template).", "fyi", "", "", "Use the WY PDFs or the 'Statewide Senate Even' sheet only")

# ---------------- AG / SoS
h("E2", "VERMONT", "Attorney General;Secretary of State", "", "Charity R. Clark; Sarah Copeland Hanzas", "statewide/VT/VT_ag_state_sos.xlsx WinnerListing rows 28-34: AG Clark 'DEMOCRATIC', SoS Copeland Hanzas 'DEMOCRATIC'; no DEM/PROG label on either (DEM/PROG appears only for Auditor Hoffer, out of scope). PDF text line 110-114 totals match.",
  "fyi", "rule 9", "", "none")
h("E4", "SEVERAL", "Attorney General;Secretary of State", "", "", "AG/SoS labels to canonicalize (p1_3 ag_sos_2024_parsed.csv): WA 'Prefers Democratic Party'/'Prefers Republican Party'; NC/UT DEM/REP; OR D/R/PG; VT DEMOCRATIC/REPUBLICAN; IN/MO/MT/PA Democratic/Republican. No D+R or major-hyphenated label in any AG/SoS contest.",
  "fyi", "inventory section 4", "", "Map to 'Democrat'/'Republican'")
h("E4", "WEST VIRGINIA", "Attorney General;Secretary of State", "", "JOHN JB McCUSKEY (REP 501,452); TERESA TORISEVA (DEM 214,654); KRIS WARNER (REP 510,992); THORNTON COOPER (DEM 207,238)", "Party is absent in raw/wv_unzipped/*/detail.xls but present in legislature/WV/WV_legislature_state_sos.zip summary.csv lines 19-20 (SoS) and 26-27 (AG), totals identical to p1_3. Name differs across files ('John \"JB\" McCuskey' in detail.xls).",
  "fyi", "rule 11", "", "Take party from summary.csv; record party_source='returns'")
h("E16", "SEVERAL", "Attorney General;Secretary of State", "", "", "All 17 AG/SoS contests have a D and an R; top share ranges 0.508 (PA AG) to 0.711 (WV SoS). No contest >= 99%; no 0-vote rows.", "fyi", "", "", "none")
h("D2", "SEVERAL", "Attorney General;Secretary of State", "", "", "Pairwise scan of AG/SoS candidates within each contest: no pair with SequenceMatcher > 0.8, a shared last name, or containment.", "fyi", "", "", "none")
h("E13", "WASHINGTON", "Attorney General;Secretary of State", "", "", "statewide/WA/WA_ag_state_sos.pdf is scanned (no text layer); p1_3 read p.3 visually; it covers both AG and SoS (tracker). Values not machine-verified.", "fyi", "", "", "Second-source check (WA SoS results export or MEDSL) before use")

df = pd.DataFrame(H)
df.to_csv(O + "hits.csv", index=False)
print(df.groupby(["check_id", "severity"]).size().unstack(fill_value=0))
print(len(df))
