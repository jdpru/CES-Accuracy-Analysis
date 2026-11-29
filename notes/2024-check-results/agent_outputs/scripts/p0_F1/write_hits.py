import sys, csv
OUT = sys.argv[1]
C = ["check_id","year","state","office","district","candidates","evidence","severity","rule_applied","decision_needed","proposed_action"]
H = []
def h(*a): H.append(dict(zip(C, a)))
SL = "State_Legislative_and_Constitutional_Offices_2006_2023.xlsx"
RM = "mixed_in_special_election_candidates.xlsx"
# ---------------- F1 ----------------
h("F1",2022,"MASSACHUSETTS","State Senate","1st Suffolk and Middlesex","Lydia Edwards",
  f"{RM} row 91 office_district = '... 1st Suffolk and Middlesex District (Historical)'; returns {SL} row 40268 reads '... 1st Suffolk and Middlesex District' (no suffix), Edwards D 1,764 votes, total 1,764, dated 2022-11-08, special_election NA. AHQ L140-144 anti_join(office_district,candidate,year) matches 0 rows, so the special row stays. MA 2022 State Senate D share 69.793% with it vs 69.769% without (+0.024 pt). Still open at faab40f.",
  "blocker","rule 12","","Removal list row 91: drop ' (Historical)' from office_district so it matches returns row 40268 (or delete that returns row).")
h("F1",2018,"LOUISIANA","State House","86","Nicholas Muscarello Jr.; David Vial",
  f"{RM} rows 81-82 match 0 rows: no 'Louisiana House of Representatives District 86' rows and no Muscarello/Vial rows anywhere in {SL}. Nearest rows are HD90 2018 specials (special_election TRUE). Dead but harmless. Still open.",
  "fyi","rule 12","","None needed (nothing to remove); optionally delete rows 81-82.")
h("F1","2020; 2022","PUERTO RICO","State Senate","At-Large; 1","Eugenio Matias Perez; Wilson Colon Rivera; Juan Morales Rodriguez; Segismundo Gutierrez Jovet",
  f"{RM} rows 208-211 (state blank) match 0 returns rows. Puerto Rico is not one of the 51 CES units. Dead, harmless. Still open.",
  "fyi","rule 21","","None (optionally delete rows 208-211).")
h("F1",2018,"RHODE ISLAND","US SENATE","statewide","FONTES, PATRICIA A. -> FONTES, PATRICIA",
  "candidate_name_crosswalk entry at AHQ L1147-1148 matches 0 rows in Senate_0622_clean_fixed (join keys year, toupper(state), office, district, candidate; AHQ L1179-1218). RI 2018 Senate rows are 'FONTES, PATRICIA' 26, 'FONTES, PATRICIA J' 12, 'FONTES, PATT' 6. Still open.",
  "fyi","","","None (harmless); optionally delete the entry.")
h("F1",2018,"RHODE ISLAND","US HOUSE","1","Ugilmette, Daniel G. -> Ugilmette, Daniel",
  "Crosswalk entry at AHQ L1169-1170 matches 0 rows in House_0622 (district normalized to '1'); RI-1 2018 has only 'Ugilmette, Daniel' and 'Ugilmette, Daniel J'. Still open.",
  "fyi","","","None (harmless); optionally delete the entry.")
h("F1","2010","MAINE","Governor","statewide","LePage (R) / Cutler (I)",
  "modal_exceptions (AU L1073-1085) has 9 rows, candidate_benchmark_overrides (AU L1444-1472) 8. The one unpaired row is ME 2010 Governor -> Republican. Party table: DEM .191 / REP .381 / OTHER .428, so the exception is needed. Candidate table: LePage REP .381 is the top candidate, so no override is needed. The other 8 pair one for one with matching party (Miller R, Campbell D, Boschee D, Robitaille R, Summers R, MacGovern R, Brakey R, Zupan R). All 8 overrides resolve to exactly 1 row (validate_candidate_benchmark_overrides run in R).",
  "fyi","rule 8","","Add an assertion: every override has a modal row with the override's party, and every modal row either has an override or its Category equals the top candidate's party.")
h("F1",2006,"CONNECTICUT; VERMONT","US Senate","statewide","Lieberman (OTHER .497); Sanders (OTHER .654)",
  "Party table: CT 2006 DEM .397 / REP .096 / OTHER .506; VT 2006 DEM 0 / REP .324 / OTHER .676. Neither state is in modal_exceptions or the skip file, so the modal benchmark is Other. ME and VT 2012/2018 instead force Republican. 2006 is party-only (CODEBOOK '06' has only SENATOR_PARTY_rc). US_Senate_Returns rows: CT Lieberman party_detailed 'DEM/CFL*' -> OTHER 564,095, Lamont DEM 450,844, Schlesinger REP 109,198; VT Sanders IND 171,638, Tarrant REP 84,924, Ericson 'REP/IND' -> OTHER 1,735. Lieberman's 'DEM/CFL*' label also triggers rule 10 (it names a major party).",
  "decision","","Rule 8 forces the major-party nominee when an independent wins. Should 2006 CT and VT Senate get modal_exceptions (CT Democrat Lamont, VT Republican Tarrant), or is Other right for a party-only item?","If yes: modal_exceptions rows (2006, CONNECTICUT, U.S. Senate, Democrat) and (2006, VERMONT, U.S. Senate, Republican). No override is needed (no candidate path in 2006).")
h("F1","2006-2022","(various)","(skip file)","","",
  "skip_conditions_final.xlsx: 872 rows, all Skip?=TRUE, integer years, 50 distinct uppercase states (no Vermont rows), no whitespace, 0 duplicate State/Year/Race (the 5 duplicates were removed in e2a29ae). 407 rows can never fire: 123 ST_REP/ST_SENATOR_CANDIDATE_rc rows (not in race_maps, not in any CODEBOOK sheet), and 284 rows whose race variable is not in that year's CODEBOOK sheet (AG/SECSTATE_CANDIDATE 2006-2016, SECSTATE 2008 AK, HOUSE/SENATOR_CANDIDATE 2006 DC). Detail: out/p0_F1/skip_conditions_checked.csv (in_codebook_year).",
  "fyi","rule 14","","None (the CANDIDATE+PARTY row pairs follow the skip-file format).")
h("F1",2022,"ALASKA; DISTRICT OF COLUMBIA; INDIANA; UTAH; WASHINGTON","SoS; Senate; AG; SoS; AG","statewide","",
  "Sample respondent-level match for 2022 (ces22.parquet + CODEBOOK '22' mappings): skip rows at xlsx rows 52-53, 152-153, 220-221, 758-759 and 812-813 match 0 CES respondents. They are safety rows that never fire. Other years can't be checked without the runtime CES tables.",
  "fyi","","","None.")
h("F1",2014,"KANSAS","State Senate","35; 37","Richard Wilborn; Molly Baumgardner",
  f"Skip rows 236-237 say 'Election did not occur in this year', but {SL} has 2 KS State Senate rows for 2014-11-04 (Wilborn 20,149; Baumgardner 19,461; special_election False). The chamber wasn't up in 2014, so the skip is right; the returns rows are probably mislabeled specials (E11/E12).",
  "fyi","rule 12","","None (the skip already excludes them).")
h("F1",2018,"NEW MEXICO","Governor","statewide","Walsh, Bob",
  "Governor_Returns_2006_2022.xlsx row 242 has party_simplified 'OtHER' (0 votes), which gives an extra 'OtHER' level in collapse_proportion_table (AHQ L1088-1105). The proportion is 0, so there is no numeric effect.",
  "fyi","rule 11","","Returns fix: party_simplified 'OtHER' -> 'OTHER'.")
h("F1","2010-2022","NEBRASKA","State Senate","statewide","",
  f"NE State Senate is skipped only in 2010 (skip rows 466-467, 'Unicameral, non partisan -> bad data'). In 2006-2008 and 2012-2022 it is benchmarked: every row in {SL} is 'Independent Not Affiliated' / 'Independent/Nonpartisan', so the benchmark is 100% Other. 2024: 221 post-wave respondents answered CC24_415c in NE.",
  "decision","","Should NE State Senate be skipped in every year, as in 2010 (nonpartisan), or kept as 100% Other? 2024 needs the same choice.","If skip: add NEBRASKA ST_SENATOR_PARTY_rc + ST_SENATOR_CANDIDATE_rc rows for 2024 (and the other years) with the reason 'Unicameral, non partisan -> bad data'.")
# 2024 entries required
h("F1",2024,"(all)","(all)","","",
  "ces_weighting_stage_variables.csv has 19 Variables x 9 years (2006-2022), no 2024 rows. determine_variable_metadata (AU L1235-1251) stops 'Expected exactly one stage-classification row' for every 2024 variable; AHQ L1984-1999 stops on unmatched Year x Variable.",
  "blocker","","","Add 19 rows for Year 2024 (Age Group, Education, Employment Status, Family Income, Sex, Union Membership, Veteran Status, Hispanic Origin, Residence Duration, Voting Turnout, Voting Method, President, U.S. Senate, U.S. House, Governor, Attorney General, Secretary of State, State Senator, State Representative), drafted by the A3 agent.")
h("F1",2024,"MAINE","US Senate","statewide","KING, ANGUS S., JR. (OTHER) / KOUZOUNAS, DEMI (REP)",
  "US_Senate_Returns_2024.xlsx rows: King OTHER 427,570; Kouzounas REP 284,434; Costello DEM 88,875; Cherry 20,193. Top candidate is OTHER, and there is no 2024 override or modal row. Without them the candidate path benchmarks King and the party path benchmarks Other. The name after fix_suffix_position + format_reverse (checked in R) is 'DEMI KOUZOUNAS'.",
  "blocker","rule 8","","candidate_benchmark_overrides: 2024, \"MAINE\", \"US Senate\", \"statewide\", \"DEMI KOUZOUNAS\". modal_exceptions: 2024, \"MAINE\", \"U.S. Senate\", \"Republican\".")
h("F1",2024,"VERMONT","US Senate","statewide","SANDERS, BERNIE (OTHER) / MALLOY, GERALD (REP)",
  "US_Senate_Returns_2024.xlsx rows: Sanders OTHER 229,429; Malloy REP 116,512; there is no DEM candidate. The name after formatting is 'GERALD MALLOY'.",
  "blocker","rule 8","","candidate_benchmark_overrides: 2024, \"VERMONT\", \"US Senate\", \"statewide\", \"GERALD MALLOY\". modal_exceptions: 2024, \"VERMONT\", \"U.S. Senate\", \"Republican\".")
h("F1",2024,"NEBRASKA","US Senate","statewide","FISCHER, DEB (REP) / OSBORN, DAN (OTHER)",
  "Regular race: Fischer REP 499,124 (53.2%); Osborn 436,493; scattered 2,719. Top candidate and modal party are both REP, so no override or modal row is needed. CES CC24_411 in NE shows Osborn (slot 1) and Fischer (slot 2), the regular race; CC24_411b shows Love/Ricketts, the special.",
  "fyi","rule 8; rule 12","","None. Describe the race (catalog E15).")
h("F1",2024,"NEW YORK","State Senate","statewide","",
  "Every year 2006-2022 has a NY ST_SENATOR skip row for fusion ('Audit sheet shows candidates appearing on multiple party lines...'; 2022 rows 606-607). 2024: 2,276 post-wave respondents answered CC24_415c in NY.",
  "fyi","rule 10; catalog §3","","Skip rows: NEW YORK, 2024, ST_SENATOR_PARTY_rc and ST_SENATOR_CANDIDATE_rc, TRUE, same reason text as 2022 (once E3 confirms D+R cross-filing in 2024).")
h("F1",2024,"(all)","CES_Reported_Errors.xlsx","","",
  "Has 36 Year x Race keys for 2006-2022, no 2024. Table 12 (figuresHQ cell 47) outer-joins on Year/Race, so 2024 would show '-' for the guide value. Nothing stops.",
  "fyi","rule 20","","Add the 2024 guide RMSE rows (Year 2024; Race in President/U.S. Senate/Governor/Attorney General/Secretary of State) if the 2024 guide reports them.")
# ---------------- F2 ----------------
h("F2",2024,"NORTH CAROLINA","US House","","",
  "filter_nc_if_needed (AU L1319-1336) fires only when year == 2020 (and NC_flag_df is read at AHQ L226-228). The 2024 CES has no cd_change_flag or other CD-change variable: none of its 694 variables has flag/change in its name or label.",
  "fyi","rule 17","","None. The C1 name-set check (CES HouseCand names vs. district returns) replaces it for 2024.")
h("F2",2024,"FLORIDA","US House","25 (DWS)","Debbie Wasserman Schultz",
  "The FL-23 2014 exclusions (AHQ L988; AU L143-151 party; AU L504-513 candidate) are hard-coded to 2014. In 2024, DWS is shown as 'Democratic' (HouseCand1Party_post, cdid119_post 25). The full B6 party-mismatch scan belongs to the House agent.",
  "fyi","rule 16","","None.")
h("F2",2024,"(all)","President","nationwide","Harris / Trump",
  "assign_president_candidate_numbers (election_return_utilities.R) swaps slots only for 2008/2016. CC24_410 labels are 1='Kamala Harris', 2='Donald Trump', so the default DEM=1/REP=2 is correct for 2024. The raw MEDSL 2024 President file, however, has party_simplified 'DEMOCRAT'/'REPUBLICAN'/'LIBERTARIAN', not DEM/REP/OTHER. Appended unrecoded, every cand_num would be NA and collapse_fusion_lines would find no major line.",
  "blocker","rule 11","","When building President_Returns_2008_2024.xlsx, recode party_simplified to DEM/REP/OTHER (existing 2008-2020 rows use DEM/REP/OTHER).")
h("F2",2024,"VERMONT","President","statewide","SPOILED",
  "US_president_state_medsl.csv 2024 VERMONT 'SPOILED' 268 votes (total 372,885). drop_president_nonvotes drops only the exact strings in president_nonvote_rows (OVERVOTES, UNDERVOTES, VOID...), and its leftover guard regex is 'BLANK VOTE|UNDER ?VOTE|OVER ?VOTE|VOID', so SPOILED passes silently into the denominator. The other 2024 nonvote rows (DC, HI, ID, ME, MA, NH, NY, WY OVERVOTES/UNDERVOTES/VOID) are caught. NV 'NONE OF THESE CANDIDATES', NY/WI SCATTERING and MA WRITE-IN are kept, correctly.",
  "blocker","rule 7","","Add 'SPOILED' to president_nonvote_rows and to the leftover regex, or drop it when building the 2024 President file.")
h("F2",2024,"MASSACHUSETTS; NEW YORK","President","statewide","",
  "The MA/NY merged-row fix (drop_president_nonvotes ny_fix/ma_drop, stopifnot(nrow(found) == 4)) is keyed to 2008/2012. The 2024 MEDSL MA/NY rows have no merged 'BLANK VOTE/SCATTERING' row: MA has UNDERVOTES 39,262 and WRITE-IN 19,737; NY has UNDERVOTES 71,560, VOID 46,395 and SCATTERING 100. The stopifnot still passes as long as the combined file keeps the 2008/2012 rows unchanged.",
  "fyi","rule 7","","None. Keep the 2008/2012 rows verbatim in the rebuilt President file, or the stopifnot fails.")
h("F2",2024,"(all)","US Senate","statewide","",
  "The Senate non-vote filter (AHQ L128) is the exact string 'BLANK' (RI 2008). US_Senate_Returns_2024.xlsx has no BLANK/UNDER/OVER/VOID/SPOILED rows (only SCATTERED in 23 states, and NV NOTA). Raw MEDSL Senate 2024 does have UNDERVOTES (ME 21,375; MA 99,601; NY 365,232), VOID (NY 4,895), SPOILED (VT 296) and OVERVOTES (WY 101); nothing in the Senate path would drop them.",
  "fyi","rule 7","","Build 2024 Senate from US_Senate_Returns_2024.xlsx, not raw MEDSL. Optionally replace the 'BLANK' filter with a non-vote regex guard on Senate and House.")
h("F2",2024,"CALIFORNIA; NEBRASKA","US Senate","statewide","Schiff/Garvey; Fischer/Osborn",
  "Concurrent-special filter (AHQ L125: drop concurrent_special & special). US_Senate_Returns_2024.xlsx flags concurrent_special TRUE on 9 rows (CA 4, NE 5) and special TRUE on 4 (CA 2, NE 2), so the filter keeps the regular races. CES: NE CC24_411 is the regular race and CC24_411b (259 post-wave, NE only) the special; CA asks only CC24_411 (same candidates). This is the analogue of the 2008 MS/WY row_in_state drop (AHQ L95-98).",
  "fyi","rule 3; rule 12","","None. The CODEBOOK '24' sheet must map SENATOR_* to CC24_411 only, never CC24_411b.")
h("F2",2024,"(all)","House; Senate","","",
  "The 2008 separate candidate-name file (AHQ L63-112) has no 2024 analogue: names are in the main file (HouseCand1-5Name_post, SenCand1-3Name_post, SenCand1-2Name2_post, GovCand1-3Name_post, AttCand1-3Name / SecCand1-3Name, labeled '- post').",
  "fyi","","","None.")
h("F2",2024,"(all)","all vote items","","",
  "The 2018 straight-ticket fill (AHQ L426-462, CC18_408/409) has no 2024 analogue: no 2024 variable label matches straight, ticket or party-line.",
  "fyi","rule 18","","None (confirms the rule 18 note).")
h("F2",2024,"(all)","Gov/Sen/House/AG/SoS","","",
  "The manual party fills (AHQ L762-793: Begich 2022, Petsonk 2020, OK Gov 2014) are year-keyed. In 2024, 0 slots have a name present with a blank party, and 0 chosen vote codes point to a blank slot name (all Name/Party slot pairs checked).",
  "fyi","","","None.")
h("F2",2024,"(all)","noncitizen filter","","",
  "ces_citizenship_var (AHQ L471-475) has entries only for 06-22; the filter loops over its names, so without '24' it is skipped with no error. The 2024 file has immstat (2 = noncitizen): 476 post-wave noncitizens would be kept.",
  "blocker","rule 1","","Add \"24\" = \"immstat\" to ces_citizenship_var.")
h("F2",2024,"(all)","pipeline wiring","","",
  "Year-keyed lists with no 2024 entry. Each one errors or silently omits 2024: pre_post_location_vars (data_structures.R L1-39; needs \"2024\" = inputstate/inputstate_post); yearly_ces_wt_vars (AHQ L1704-1713; \"2024\" = commonpostweight); CODEBOOK.xlsm has no sheet '24' (apply_codebook_and_recode; read_excel errors); CES_24_raw read (AHQ L45-56) and CES_24_subset_vars (L413-423); update_list_all_years (L533-545); update_ces_rc_datasets (L578-581); age groups, region, CDID (cdid119_post), POST_STATE factor and clean_NAs blocks (L626-750); add_weights_to_df full and restricted (L1553-1561, L1684-1692); run_weighting year vectors (L1511, L1682); discrepancy years (L1643); CPS: cps_sample_2024 and seq(2006, 2022) loops (L255, L352, L509); year_mapping (L622).",
  "blocker","","","Add a 2024 entry to each list. Use cdid119_post for CDID_post_rc (catalog C1).")
h("F2",2024,"(all)","most_specific filter","","",
  "The most_specific filter (AHQ L2058-2085) keeps AG/SoS at party level only for Year <= 2016 and at candidate level for Year >= 2018. 2024 AG/SoS therefore enter only if the CODEBOOK '24' sheet defines AG_CANDIDATE_rc / SECSTATE_CANDIDATE_rc (from CC24_414a/b and the AttCand/SecCand Name vars); otherwise they drop out silently. The 2024 CES asked AG in exactly the 10 states with AG races (IN MO MT NC OR PA UT VT WA WV) and SoS in exactly the 7 with SoS races, so no statewide 2024 skip rows are needed for AG/SoS/Gov/Senate (DC has no CC24_411 answers).",
  "fyi","","","The CODEBOOK '24' sheet must include the AG/SECSTATE CANDIDATE and PARTY rows.")
h("F2",2024,"(all)","figuresHQ / additionalFiguresHQ","","",
  "Hard-coded year filters silently drop 2024: most_specific['Year'].between(2008, 2022) (figuresHQ cells 31, 33, 35; additionalFiguresHQ cells 11, 13, 15, 17); the President year list [2008, 2012, 2016, 2020] (figuresHQ cell 24; additional cells 7, 9); the years list and stage lists in cell 19; the sample-description rows in cells 21 and 54.",
  "blocker","","","Extend each to 2024 (or derive the year lists from the data).")
h("F2",2024,"(all)","turnout / population","","",
  "VEP_including_ineligible_felons.xlsx already has a 2024 National rate (0.644805) and a 2024 Statewide column; AHQ select(1:11) keeps State plus 2006-2024 exactly. Historical_State_Population_by_Year.xlsx has 2024. Nothing to add.",
  "fyi","","","None. If another year is added later, widen select(1:11).")
with open(OUT+"/hits.csv","w",newline="") as f:
    w = csv.DictWriter(f, fieldnames=C); w.writeheader(); w.writerows(H)
from collections import Counter
print(Counter((x["check_id"], x["severity"]) for x in H))
