import csv, sys
out = sys.argv[1]
A = "p1_6_fedreturns"
MS = "federal/US_senate_us_state_medsl.csv"
MP = "federal/US_president_state_medsl.csv"
SX = "~/Downloads/US_Senate_Returns_2024.xlsx"
GX = "~/Downloads/Governor_Returns_2024.xlsx"
ERU = "election_return_utilities.R"
V = []
def v(ref, verdict, corr, ev, notes=""):
    V.append(dict(source_agent=A, hit_ref=ref, verdict=verdict, corrected_values=corr, evidence=ev, notes=notes))

# --- 1. Senate MEDSL non-vote rows
for r, st, c, n, rec in [(87,"ME","UNDERVOTES",21375,3833),(88,"MA","UNDERVOTES",99601,3841),(89,"NY","UNDERVOTES",365232,3888),
                         (90,"NY","VOID",4895,3889),(91,"VT","SPOILED",296,3924),(92,"VT","UNDERVOTES",9336,3926),
                         (93,"WY","OVERVOTES",101,3944),(94,"WY","UNDERVOTES",6860,3946)]:
    v(f"hits.csv:r{r} (E1 US Senate {st} {c})", "CONFIRMED", "",
      f"{MS}:record {rec} {c}={n}, included in MEDSL totalvotes (sum of rows = totalvotes in every 2024 contest). Absent from {SX} (e.g. VT total 363,253 = 372,885-296-9,336). AHQ:127-128 filters only concurrent_special&special and candidate=='BLANK'.",
      "AHQ:126 reads data/Benchmarks/Election Returns/US_Senate_Returns_2006_2022.xlsx by name; neither 2024 Senate file is read today. 'xlsx already drops them' is true, but the 2024 rows still have to be appended to (or the file renamed from) the 2006_2022 xlsx. VT official canvass labels the 296 'Overvotes' (statewide/VT/VT_sos_state_sos.pdf p.1).")

# --- 2. VT SPOILED President
v("hits.csv:r83 (E1 President VERMONT SPOILED)", "CONFIRMED", "",
  f"{ERU}:162-165 president_nonvote_rows <- c(\"OVER VOTE\",\"OVERVOTE\",\"OVERVOTES\",\"OVER VOTES\",\"BLANK VOTE\",\"BLANK VOTES\",\"UNDERVOTES\",\"VOID\",\"VOID VOTE\"); :195 leftover regex \"BLANK VOTE|UNDER ?VOTE|OVER ?VOTE|VOID\". {MP}:record 4744 SPOILED=268. Ran the filter+regex in R on 2024 VT rows: SPOILED survives, leftover empty, VT total 369,690 vs FEC 369,422 (+268).",
  "Silent 0.07% inflation of the VT denominator.")

# --- 3. party_simplified
v("hits.csv:r110 (E5 President party_simplified)", "CONFIRMED", "",
  f"{MP} 2024: DEMOCRAT 51, REPUBLICAN 51, LIBERTARIAN 47, OTHER 385, blank 1. REPO President_Returns_2008_2020.xlsx: only OTHER 1136 / REP 204 / DEM 204.",
  "As-is, collapse_fusion_lines/assign_president_candidate_numbers find no DEM/REP, every row gets cand_num NA and becomes 'Other Candidates' (silent). Recode from party_simplified, not party_detailed: 6 write-in rows carry DEMOCRATIC/REPUBLICAN in party_detailed (MD Jaffe, Sharon E Harris, Boring, Newman; CO Perry, Frankel) but OTHER in party_simplified.")
v("hits.csv:r112 (E5 US Senate party_simplified)", "CONFIRMED", "",
  f"{MS} 2024: OTHER 67, REPUBLICAN 35, DEMOCRAT 33, LIBERTARIAN 13. REPO US_Senate_Returns_2006_2022.xlsx: OTHER 1163 / REP 329 / DEM 329. {SX}: OTHER 75 / REP 35 / DEM 33; per-contest DEM and REP vote sums equal MEDSL's DEMOCRAT/REPUBLICAN sums in all 32 non-NY contests.",
  "calculate_state_level_party_proportions would put every MEDSL candidate in OTHER (silent).")
v("hits.csv:r111 (E5 President ALABAMA WRITE-IN)", "CONFIRMED", "",
  f"{MP}:record 4294 WRITE-IN 8,738, party_simplified blank. Ran {ERU} assign_president_candidate_numbers() + calculate_cand_num_proportions() in R on 2024 AL rows: any(NA=='DEM') is NA, so the row fails the stop filter (.has_dem & .has_rep), the fused filter and the !(...) filter. It disappears with no stop. totalvotes (recomputed earlier in drop_president_nonvotes) still includes it, so AL proportions sum to 0.996 and OTHER is 0.39 pt low.",
  "Silent, no stop.")

# --- 4. MEDSL vs FEC
v("hits.csv:r142 (E7 President DC)", "CONFIRMED", "", f"{MP} DC rows sum 328,404; totalvotes 325,869 = FEC; OVERVOTES 460 + UNDERVOTES 2,075 = 2,535.", "")
v("summary.txt: 9-state MEDSL>FEC excess", "CONFIRMED", "DC +2,535; HI +5,535; ID +12,409; MA +39,262; ME +11,072; NH +4,844; NY +118,060 (residual +105); VT +3,463; WY +2,075",
  "Recomputed (MEDSL row sum minus FEC TOTAL VOTES): every residual after dropping OVERVOTES/UNDERVOTES/VOID/SPOILED is 0, except NY +105. NY: MEDSL lists 5 small write-ins (McNeil 5, O'Donnell 20, Future Madam POTUS 18, Hubbard 6, Scollin 51 = 100) plus SCATTERING 100, and FEC shows scattered 100, so 100 is double-counted. Stein 46,703 vs 46,698 (+5).",
  "On MEDSL's totalvotes the DC excess is 0 (DC totalvotes already = FEC). Only the row sum is high.")
v("hits.csv:r143 (E7 President NEW YORK)", "PARTLY", "",
  f"Numbers right: rows sum 8,380,555 vs totalvotes 8,381,429 (-874). The proposed_action ('MEDSL totalvotes already excludes the blank/void rows') is wrong for NY: there totalvotes includes the 117,955 UNDERVOTES+VOID.",
  "No pipeline effect: totalvotes is recomputed.")
v("hits.csv:r148 (E7 President ARIZONA)", "CONFIRMED", "", "FEC AZ: Ayyadurai 77, De la Cruz 689, Skousen 53, scattered 23 (=842). MEDSL has none of them.", "")
v("hits.csv:r149 (E7 President MARYLAND HARRIS +2)", "REFUTED", "MEDSL Kamala Harris 1,902,577 = FEC 1,902,577 (diff 0)",
  f"{MP}:record 4515 HARRIS, KAMALA D. 1,902,577. The +2 is MEDSL record 4530 'SHARON E HARRIS' (write-in, 2 votes, a different person), merged in by a last-name match.",
  "False positive.")
v("hits.csv:r150 (E7 President PENNSYLVANIA)", "CONFIRMED", "",
  "FEC PA WRITE-INS (SCATTERED) 24,526; MEDSL has only 4 rows. PA's own county file (statewide/PA/PA_ag_county_sos.xlsx, 'President of the United States') also has no write-in rows (Harris 3,423,042; Trump 3,543,308; Stein 34,538; Oliver 33,318, all = MEDSL).",
  "Still a decision (rule 7 favors including the FEC write-ins). The same omission hits PA Senate in the xlsx (see new_hits).")
v("hits.csv:r151 (E7 President RHODE ISLAND Wells)", "PARTLY", "Wells = 359 (FEC and RI official agree); MEDSL 59 is wrong",
  "The RI official summary is in the collection: legislature/RI/RI_legislature_district_sos.pdf p.2 (also RI_statehouse_district_sos.pdf): Robert \"Robby\" Wells 359; Write-In Totals 2,727; Total Votes Cast 513,386 = FEC. So it can be told from the files.",
  "Re-graded: a returns fix settled by the official source (rule 7), not a decision.")

# --- 5. AZ/WA unofficial; AZ scattered
v("hits.csv:r324 (E18 US Senate ARIZONA unofficial)", "CONFIRMED", "",
  f"{MS}:records 3799-3801 unofficial=True, version 11/20/25 (Quintana 75,868; Lake 1,595,761; Gallego 1,676,335). {SX} rows 2-4 carry identical values with source doi PEJ5QU.",
  "No AZ certified Senate canvass in the collection (AZ legislature text has no US Senate). Stays a decision.")
v("hits.csv:r327 (E18 US Senate WASHINGTON unofficial)", "CONFIRMED", "",
  f"{MS}:records 3930-3932 unofficial=True, version 11/20/25 (Garcia 1,549,187; Cantwell 2,252,577; OTHER 10,627). {SX} rows 130-132 are identical (OTHER renamed SCATTERED).",
  "No WA certified US Senate source in the collection.")
v("hits.csv:r325 (E18 US Senate CALIFORNIA special unofficial)", "CONFIRMED", "", f"{MS}:records 3804-3805 unofficial=True, version 20241212; CA regular rows 3802-3803 unofficial=False.", "Dropped by AHQ:127 (rule 12).")
v("hits.csv:r326 (E18 US Senate NEBRASKA special unofficial)", "CONFIRMED", "", f"{MS}:records 3869-3870 unofficial=True, version 20241212.", "Dropped by AHQ:127 (rule 12).")
v("hits.csv:r152 (E7 US Senate ARIZONA SCATTERED 850)", "CONFIRMED", "",
  f"{SX} row 5: SCATTERED, W, writein TRUE, 850, source https://en.wikipedia.org/wiki/2024_United_States_Senate_election_in_Arizona. MEDSL has no AZ write-in row. AZ total 3,348,814 vs MEDSL 3,347,964.",
  "Size is plausible: AZ President write-ins in FEC total 842. The source is not certified.")
v("hits.csv:r153-158 (E7 US Senate NY/AZ xlsx vs MEDSL)", "CONFIRMED", "",
  "Gillibrand xlsx 4,318,903+392,395 = 4,711,298 vs MEDSL 4,711,669 (+371); Sapraicone 2,917,044+329,070 = 3,246,114 vs 3,246,690 (+576); Sare 39,413 vs 39,421; scattered 13,492 vs 13,490. All other 31 states plus the 2 specials match MEDSL exactly (non-vote rows aside).", "")

# --- 6. ME/VT overrides
v("hits.csv:r316 (E15 US Senate MAINE, MEDSL)", "CONFIRMED", "override Candidate string 'DEMI KOUZOUNAS'",
  "MEDSL record 3831 DEMI KOUZOUNAS, party REPUBLICAN, 284,434 (34.6%). CES 2024 SenCand2 ME = Demitroula Kouzounas (Republican); SenCand1 = Angus King (Independent).",
  "The string is right whichever file is used (see r319).")
v("hits.csv:r318 (E15 US Senate VERMONT, MEDSL)", "CONFIRMED", "override Candidate string 'GERALD MALLOY'",
  "MEDSL record 3919 GERALD MALLOY, REPUBLICAN, 116,512 (32.1%); there is no Democrat. CES SenCand2 VT = Gerald Malloy (Republican).", "")
v("hits.csv:r319 (E15 US Senate MAINE, xlsx strings)", "PARTLY",
  "2024, \"MAINE\", \"US Senate\", \"statewide\", \"DEMI KOUZOUNAS\"  (not \"KOUZOUNAS, DEMI\")",
  "AHQ:1331-1334: merged_candidate_level_props passes Candidate through fix_suffix_position() and humaniformat::format_reverse() before validate_candidate_benchmark_overrides (AHQ:1745) and get_top_candidate. Ran that in R: 'KOUZOUNAS, DEMI' -> 'DEMI KOUZOUNAS'. The existing rows follow this ('BRAKEY, ERIC L.' -> 'ERIC L. BRAKEY'; 'ZUPAN, LAWRENCE  #' -> 'LAWRENCE # ZUPAN'; 'SUMMERS, CHARLES E., JR.' -> 'CHARLES E. SUMMERS JR.'). The drafted xlsx string would fail validate_* and stop the run.",
  "Need for the row confirmed; string wrong. The summary's claim that the strings depend on which Senate file is adopted is refuted: both files give the same normalized string. Modal row 2024,\"MAINE\",\"U.S. Senate\",\"Republican\" matches the format of the existing modal_exceptions (accuracy_utilities.R:1073-1084).")
v("hits.csv:r321 (E15 US Senate VERMONT, xlsx strings)", "PARTLY",
  "2024, \"VERMONT\", \"US Senate\", \"statewide\", \"GERALD MALLOY\"  (not \"MALLOY, GERALD\")",
  "Same normalization: format_reverse('MALLOY, GERALD') = 'GERALD MALLOY' (run in R). xlsx row 121: MALLOY, GERALD, R, REP, 116,512.",
  "Modal row 2024,\"VERMONT\",\"U.S. Senate\",\"Republican\" is correct.")
v("hits.csv:r317,r320 (E15 NEBRASKA regular)", "CONFIRMED", "",
  "Fischer R 499,124 (53.2%); Osborn 436,493 + scattered 2,719 = OTHER 46.8%; no D. CES SenCand1 = Dan Osborn (Independent), SenCand2 = Deb Fischer (Republican). The top candidate is offered, and modal R is correct without exceptions.", "")

# --- 7. missing columns
v("hits.csv:r342 (FMT President columns)", "PARTLY", "only `district` (= 'nationwide') is required",
  f"Columns AHQ/{ERU} use from President: year, state, office, district, candidate, party_detailed, party_simplified, candidatevotes, totalvotes (drop_president_nonvotes groups by district; calculate_cand_num_proportions selects district; get_top_candidate filters District==district). state_abs, stage, special, incumbent, source and writein are never referenced (grep of AHQ + utilities).",
  "A missing district stops the run if the 2024 file is read alone. If it is appended to the 2008_2020 xlsx with NA, get_top_candidate's District filter returns NULL and President 2024 silently has no candidate benchmark. The other columns are cosmetic parity only.")
v("hits.csv:r343 (FMT US Senate MEDSL columns)", "PARTLY", "only concurrent_special (and special as logical) matter; source/state_abs unused",
  "AHQ:127 is the only use of concurrent_special/special. In R, !(NA==TRUE & TRUE) is NA and dplyr::filter drops it, while !(NA==TRUE & FALSE) is TRUE.",
  "If MEDSL rows are bound under the 2006_2022 xlsx with concurrent_special NA, the CA/NE special rows are dropped and the regulars kept, which is the right result by accident. If MEDSL is read alone, the filter errors (column not found).")
v("hits.csv:r348 (FMT US Senate MEDSL text flags)", "PARTLY", "not a blocker if read with readr::read_csv",
  "readr::parse_logical(c('True','False')) gives TRUE FALSE, and guess_parser gives 'logical' (run in R). The problem appears only if the strings go into an xlsx: then read_excel yields character and 'True'==TRUE is FALSE, so the special rows would be kept and merged with the regular race (silent). writein/unofficial are unused.",
  "")
v("hits.csv:r351 (FMT Senate CA/NE concurrent flags)", "PARTLY", "",
  f"xlsx part confirmed: CA rows 6-7 and NE rows 68-70 special=FALSE/concurrent=TRUE; CA rows 8-9 and NE rows 71-72 TRUE/TRUE; all other 134 rows FALSE/FALSE (concurrent TRUE = 9). The MEDSL claim 'as is, CA and NE would each sum regular+special' is wrong for NA: NA concurrent_special drops the special rows (see r343). A merge happens only if concurrent_special is filled FALSE or special is read as text.",
  "")
v("hits.csv:r347 (FMT President writein text)", "CONFIRMED", "", "writein is 'True'/'False' text in the CSV.", "Harmless: no pipeline code references writein for President.")

# --- 8. verdicts
v("summary.txt: President verdict 'close, ~7 transforms'", "CONFIRMED",
  "Required: recode party_simplified (incl. AL WRITE-IN -> OTHER); add district='nationwide'; drop VT SPOILED; drop NY SCATTERING 100 (double count); RI Wells 59->359; append to the President_Returns_2008_2020.xlsx path. Decisions: PA +24,526, AZ +842, MT +27 FEC write-ins. Cosmetic only: state_abs/stage/special/incumbent/source/writein-logical. CA PETER\\r\\nSONSKI clean (harmless).",
  "51 states, each with exactly one DEMOCRAT row (HARRIS, KAMALA D.) and one REPUBLICAN row (TRUMP, DONALD J.), checked. NY pre-collapsed (WORKING FAMILIES / DEMOCRAT 4,619,195 = FEC).",
  "The RI fix is settled (not a decision). Several listed transforms are not needed by the pipeline.")
v("summary.txt: Senate verdict 'xlsx ready once override rows are added'", "PARTLY",
  "Override strings must be 'DEMI KOUZOUNAS' / 'GERALD MALLOY'. Add PA write-ins (decision).",
  f"{SX}: same 16 columns in the same order as US_Senate_Returns_2006_2022.xlsx, identical dtypes, real bools, stage 'gen', district 'statewide', office 'US SENATE', state_abs/state_fips equal to the old file's, DEM/REP/OTHER only, totalvotes = row sum in every contest, CA/NE flags right, no non-vote rows, 33 states = the 33 CES 2024 Senate states. NY D/WF and R/CRV split lines get merged correctly by calculate_state_level_party_proportions (main_party per candidate) and candidate_level_proportions (sum by candidate).",
  "Format-ready, but the drafted xlsx-format override strings would stop the run. PA has no write-in row (2006-2022 PA Senate rows had SCATTERED in 5 of 6 years). AZ/WA unofficial and the AZ Wikipedia row remain.")
v("summary.txt: Governor verdict 'ready'", "CONFIRMED",
  "Open item corrected: the CES did not list Lyman (UT GovCand3 blank), so no cand_num 3 is needed for UT. The CES lists a 3rd candidate in IN, MO, MT, NC, ND, WV (see new_hits); no numeric effect.",
  f"{GX}: same 17 columns and order as Governor_Returns_2006_2022.xlsx (state_fips int vs float, harmless). Each of the 11 states has exactly one DEM row with cand_num 1 and one REP row with cand_num 2, and every other row is NA. special/writein/Incumbent are real bools (Incumbent TRUE: Gianforte, Cox, Scott). party_simplified is only DEM/REP/OTHER (no 'OtHER'). totalvotes = sum in all 11. Checked against officials in the collection: VT (Scott 266,439 ... write-in 891, total 362,841 excl. over/blank), MO (all 5 rows incl. write-in 24, total 2,960,266), MT (232,644/15,191/354,569), UT (all 7 incl. Tautuaa write-in 525; INVALID WRITE IN 4,464 excluded, total 1,477,457) all match exactly. NC differs by 3/1 votes (new_hits).",
  "cand_num only decides DEM/REP vs 'Other Candidates' in calculate_cand_num_proportions; Cand_Num is not used after that.")
v("summary.txt: House non-vote rows = 69", "CONFIRMED", "", "Recount of federal/US_house_us_district_medsl.tab 2024: BLANK 27, VOID 14, OVER VOTES 9, BLANKS 9, UNDER VOTES 6, BLANK VOTES 3, EXHAUSTED BALLOTS 1 = 69; plus the ERIC BLANKENBURG false positive (hits E1 House: 69 blocker + 1 fyi).", "Only the count was checked (another verifier has the House).")

# --- 9. fyi sample
v("hits.csv:r205 (E9 President CA PETER\\r\\nSONSKI)", "CONFIRMED", "", f"{MP}:record 4318 contains an embedded CR LF (physical lines 4318-4319).", "")
v("hits.csv:r159 (E9 House AZ-2 backslash-quote)", "CONFIRMED", "", "House record 32479: CHARLES \\\"CHARLIE\\\" EVERETTE HOLT, JR.", "")
v("hits.csv:r160 (E9 House AZ-7 RAúL)", "CONFIRMED", "", "House record 32498: RAúL M. GRIJALVA", "")
v("hits.csv:r214 (E14 House CA-12)", "CONFIRMED", "", "Tran 97,849 / Simon 185,176, both DEMOCRAT.", "")
v("hits.csv:r239 (E16 House IL-15)", "CONFIRMED", "", "Miller 308,825 of 310,234 = 99.55%; Bonnett 1,409.", "")
v("hits.csv:r245 (E16 House KY-5)", "CONFIRMED", "", "Rogers 261,407, the only row.", "")
v("hits.csv:E16 President 0-vote rows (36)", "CONFIRMED", "", "36 rows with 0 votes, all writein=True; WV 22, MD 3, WI 3, IL 2, KY 2, UT 2, CT 1, OH 1.", "")
v("hits.csv:r153 (E7 Senate NY Sare)", "CONFIRMED", "", "MEDSL 39,421 vs xlsx 39,413.", "")
v("hits.csv:r96,r97 (E1 NV None of these candidates)", "CONFIRMED", "", "Senate 44,380 in both files; kept under rule 7.", "")
v("hits.csv:r323,r328-330 (E18 source columns)", "CONFIRMED", "", "xlsx sources: doi PEJ5QU 136, elections.ny.gov 6, wikipedia 1. Governor: 49/49 rows have a URL. MEDSL President/Senate have no source column.", "")

with open(out + "/verdicts.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["source_agent","hit_ref","verdict","corrected_values","evidence","notes"])
    w.writeheader(); w.writerows(V)

N = []
def n(check, office, state, cand, ev, sev, rule, dec, act, district="statewide"):
    N.append(dict(check_id=check, year=2024, state=state, office=office, district=district, candidates=cand, evidence=ev,
                  severity=sev, rule_applied=rule, decision_needed=dec, proposed_action=act))
n("E15", "US Senate", "MAINE|VERMONT", "DEMI KOUZOUNAS|GERALD MALLOY",
  "AHQ:1331-1334 normalizes Candidate with fix_suffix_position() + humaniformat::format_reverse() before validate_candidate_benchmark_overrides (AHQ:1745). R output: 'KOUZOUNAS, DEMI' -> 'DEMI KOUZOUNAS', 'MALLOY, GERALD' -> 'GERALD MALLOY'. p1_6's xlsx-format strings would fail validation and stop.",
  "blocker", "rule 8", "", "candidate_benchmark_overrides: 2024,\"MAINE\",\"US Senate\",\"statewide\",\"DEMI KOUZOUNAS\"; 2024,\"VERMONT\",\"US Senate\",\"statewide\",\"GERALD MALLOY\". modal_exceptions: 2024,\"MAINE\",\"U.S. Senate\",\"Republican\"; 2024,\"VERMONT\",\"U.S. Senate\",\"Republican\"")
n("E7", "President", "RHODE ISLAND", "WELLS, ROBERT",
  f"{MP}:record 4694 WELLS, ROBERT 59. FEC 359. RI official Summary Results Report (legislature/RI/RI_legislature_district_sos.pdf p.2): Robert \"Robby\" Wells 359; Total Votes Cast 513,386 (= FEC).",
  "blocker", "rule 7", "", "returns fix: set Wells candidatevotes = 359 (OTHER share +0.06 pt)")
n("E7", "US Senate", "PENNSYLVANIA", "SCATTERED (missing)",
  f"{SX} rows 99-103: no write-in row, total 6,963,137. PA SoS county file (statewide/PA/PA_ag_county_sos.xlsx, 'United States Senator') also has no write-ins. 2006-2022 US_Senate_Returns PA had SCATTERED in 2006, 2012, 2016, 2018, 2022 (FEC-sourced). FEC President PA scattered is 24,526 (federal/US_president_state_fec.xlsx row 40), so Senate PA write-ins are probably of similar size (FEC Senate file not in the collection).",
  "decision", "", "Add a PA Senate SCATTERED row from the FEC 2024 Senate results (rule 7), matching the PA President decision?", "returns fix (if yes): add PA SCATTERED, W, writein TRUE, from FEC federal-elections-2024")
n("FMT(inv §4)", "Governor", "INDIANA|MISSOURI|MONTANA|NORTH CAROLINA|NORTH DAKOTA|WEST VIRGINIA", "Rainwater|Slantz|Leib|Ross|Coachman|Kolenich",
  f"CES 2024 GovCand3Name_post/GovCand3Party_post (tookpost==2): IN Donald Rainwater (Lib), MO Bill Slantz (Lib), MT Kaiser Leib (Lib), NC Mike Ross (Lib), ND Michael Coachman (Ind), WV Erika Kolenich (Lib). UT lists only King and Cox (no Lyman). {GX}: these candidates have cand_num NA. 2006-2022 file gives CES-listed third candidates cand_num 3 (e.g., 2022 AL Blake, OR Johnson).",
  "fyi", "", "", "codebook consistency: set cand_num = 3 for the six rows (no numeric effect: OTHER either way; Cand_Num is not used downstream). Drop the 'cand_num 3 for Lyman' open item.")
n("E7", "Governor", "NORTH CAROLINA", "Stein, Josh|Robinson, Mark",
  f"{GX} rows 20-21 (source er.ncsbe.gov ENR feed): Stein 3,069,496; Robinson 2,241,309. NC 'Results by Contest' dated 2024-11-26 (statewide/NC/NC_sos_state_sos.pdf p.1): Stein 3,069,499; Robinson 2,241,310. Ross, Smith and Turner match.",
  "fyi", "rule 7", "", "none (disclose), or update to the canvass figures (4 votes)")
n("E7", "President", "DELAWARE", "JILL STEIN AND RUDOLPH WARE|SUPREME, VERMIN",
  f"{MP}:records 4356 (Stein, write-in) and 4361 (Supreme, CONSERVATIVE PARTY) are both exactly 914, and FEC DE shows STEIN 914 and SUPREME 914. The identical values may be a copy error shared by both sources. Unverified: no DE source in the collection.",
  "fyi", "", "", "check against the DE Department of Elections official results; none if confirmed")

with open(out + "/new_hits.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["check_id","year","state","office","district","candidates","evidence","severity","rule_applied","decision_needed","proposed_action"])
    w.writeheader(); w.writerows(N)
from collections import Counter
print(Counter(x['verdict'] for x in V), len(V), len(N))
