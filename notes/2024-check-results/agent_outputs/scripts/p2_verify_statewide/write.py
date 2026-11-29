import sys,csv
O=sys.argv[1]
A='p1_3_statewide'
V=[]
def v(ref,verdict,corr,ev,notes=''): V.append([A,ref,verdict,corr,ev,notes])
v('hits#1 E15 MAINE US Senate','CONFIRMED','',
 "Override row format matches existing rows (AU:1444-1473): Year numeric, State 'MAINE' (AHQ toupper), Office 'US Senate' (AHQ:1286 sets senate Office='US Senate'), District 'statewide' (US_Senate_Returns_2024.xlsx district col = 'statewide' for all rows). force_benchmark_candidate (AU:1490) and validate_candidate_benchmark_overrides (AU:1598) match on exact, case-sensitive Candidate in merged_candidate_level_props, i.e. the RETURNS name after fix_suffix_position()+humaniformat::format_reverse() (AHQ:1330-1335), not the CES string. Ran both in R (repo renv lib): 'KOUZOUNAS, DEMI' -> 'DEMI KOUZOUNAS'; MEDSL raw candidate is already 'DEMI KOUZOUNAS' (US_senate_us_state_medsl.csv), so either source gives the same key. Unique row: xlsx Excel row 34 (R, 284,434/821,072 = 34.64%), 2nd place behind King (IND 52.07%). modal_exceptions row: Variable 'U.S. Senate' = standardize_variable_names('US Senate') (AU:1150), Category 'Republican' matches party-error Category names (AU:205-209); same shape as 2012/2018 ME rows (AU:1073-1085). CES: SenCand2Name_post='Demitroula Kouzounas', SenCand2Party_post='Republican' for all ME post respondents; she is the ONLY Republican option, so match_candidate_fuzzy's party pool (AU:1700-1712) has one element and selects her regardless of distance. Jaro recomputed with stringdist jw p=0 on lowercased strings: 0.1833 (0.5452 if case not lowered, but the code lowercases). Party guard: standardize_major_party('REP')='Republican' = CES party. CES n=237, Kouzounas 35.17% weighted (re-derived).",
 'Excel row numbers in the hit (33-36) are the ME block; Kouzounas is Excel row 34 (pandas idx 32).')
v('hits#2 E15 VERMONT US Senate','CONFIRMED','',
 "'MALLOY, GERALD' -> 'GERALD MALLOY' (R run); MEDSL raw 'GERALD MALLOY'. Unique row Excel 121 (R 116,512/363,253 = 32.07%), 2nd behind Sanders IND. CES SenCand2Name_post='Gerald Malloy' (Republican), only R option; exact case-insensitive match (score 0). Office/District/Variable/Category literals as in ME row. CES n=103, Malloy 35.81% (re-derived). No Democrat on ballot or in CES list.",'')
v('hits#3 E15 NEBRASKA US Senate (regular)','CONFIRMED','',
 "Returns rows (xlsx idx 66-68): FISCHER R 499,124, OSBORN IND 436,493, SCATTERED 2,719; special=False, concurrent_special=True, so AHQ:127 filter (!(concurrent_special & special)) keeps them and drops Ricketts/Love. Fischer top -> get_top_candidate default slice_max, no override needed; CES 'Deb Fischer' (Republican) exact match; party guard passes. Party path: calculate_state_level_party_proportions (election_return_utilities.R:2-50) pivots over ALL state-years with values_fill=0 and then ifelse(is.na(DEM),0,DEM), so NE 2024 gets DEM_Proportion=0, no NA; calculate_party_errors (AU:112) only stops on 0 or >1 benchmark rows; calculate_all_weight_proportions(ensure_parties=TRUE) (AU:1381) fills CES Democrat=0. Modal REP 53.19% vs OTHER 46.81%. No code path needs a DEM row or stops. CES NE CC24_411: 1 Osborn 143, 2 Fischer 118, 5:1, 6:2, 8:1; weighted citizens n=262: Fischer 53.37, Osborn 46.34, Other 0.28.",
 'Democrat category will be a 0-vs-0 row at party level; disclose.')
v('hits#4 E15 UTAH Governor','CONFIRMED','',
 "Governor_Returns_2024.xlsx rows 29-35: Cox R 781,431 (52.89%), King D 420,514, Lyman INDEPENDENT writein=TRUE 200,551 (13.57%) cand_num NaN. CES GovCand1/2Name_post = Brian King (Democratic)/Spencer Cox (Republican); GovCand3 blank for all UT post respondents. CC24_413 UT weighted n=349: King 31.01, Cox 59.39, Other 9.61; 40 Other write-ins, 29 contain 'lyman' or 'lyon'.",'')
v('hits#5 B3 OREGON SoS Liam Keel','PARTLY','Paravicini share = 76,170/2,142,332 = 3.56% of candidate votes (incl. Miscellaneous write-ins), not 3.43%.',
 "OR_sos_state_sos.txt (= OR_ag text, identical) lines 76-81: Linthicum (R) 897,704; Paravicini, Nathalie (PG) 76,170; Read (D)** 1,166,447; Miscellaneous 2,011. No 'Keel' anywhere in SCRATCH/text or NOTES.md. Pacific Green nominee = Nathalie Paravicini (from the abstract). CES SecCand3Name='Liam Keel', 'No party affiliation' for all OR post respondents; CC24_414b code 3: 17 valid citizen respondents, weighted 1.25% (Other 2.06%).",
 'Who Liam Keel is: UNVERIFIABLE from local files. Rule 15 bullet 2 applies as proposed.')
v('hits#6 B3 MULTIPLE President RFK Jr.','CONFIRMED','',
 "Checked all 51 units in US_president_state_medsl.csv (2024): exact 'KENNEDY, ROBERT F. JR' absent in 20: AZ FL GA HI MA ME MO NC ND NE NH NV NY OH PA SC TX UT VA WY. Respondents (tookpost==2, immstat!=2, CC24_410==3) in those states = 39 (FL 11, PA 7, TX 6, OH 3, AZ 2, NY 2, VA 2, GA/ME/MO/NH/SC/UT 1).",
 "Caution: a substring match on 'KENNEDY' wrongly finds MO (write-in row 'FUTURE MADAM POTUS JESSICA KENNEDY', 10 votes); p1 handled MO correctly.")
v('hits#7 B3 MULTIPLE President West','CONFIRMED','',"No West row in 25 states (list matches); 28 respondents (CA 10, GA 3, PA 3, FL 2, MO 2, 1 each AL AZ HI KS NJ NV OK TN). Write-in-only rows in 11 (CT DE IL IN KY MA MD NY OH TX WV).",'')
v('hits#8 B3 MULTIPLE President Stein','CONFIRMED','',"No Stein row in 11 (DC IA IN KS ND NV OH OK SD VT WY); 17 respondents (OH 13, DC/IN/KS/VT 1). Write-in-only DE IL NY.",'')
v('hits#9 B3 MULTIPLE President Oliver','CONFIRMED','',"No Oliver row in DC and TN; 4 respondents (TN). Write-in-only IL NY.",'')
v('hits#10 B4 UTAH Governor Lyman','CONFIRMED','',"See hits#4; CES offered only King and Cox.",'')
v('hits#11 B4 UTAH US Senate Bowen','CONFIRMED','',"US_Senate_Returns_2024.xlsx Excel row 118: BOWEN, CARLTON E. IAP 83,972/1,463,509 = 5.74%. CES SenCand*_post UT = Caroline Gleich (D), John Curtis (R) only.",'')
v('hits#12 B4 UTAH AG Quist','CONFIRMED','',"UT_ag_state_sos.txt lines 89-130: Brown REP 838,445; Bautista DEM 401,234; McCullough LIB 55,932; Hepworth UNA 50,053; Quist UUP 103,831 (7.16%); total 1,449,495. CES AttCand UT = Rudy Bautista, Derek Brown only.",'')
for ref,c,r in [('hits#13 B2 UTAH Governor','9.61','18.65'),('hits#14 B2 UTAH AG','8.10','14.48'),('hits#15 B2 WEST VIRGINIA Governor','0.57','6.43'),('hits#16 B2 VERMONT AG','11.06','5.08'),('hits#17 B2 MAINE US Senate','59.60','54.53'),('hits#18 B2 ALASKA President','10.16','4.05'),('hits#19 B2 RHODE ISLAND President','9.47','2.64')]:
    v(ref,'CONFIRMED','',f"Re-derived CES non-D/R weighted share {c} (commonpostweight, tookpost==2, immstat!=2, not-sure/did-not-vote excluded) vs returns non-D/R {r} (MEDSL pres with non-vote rows dropped; Governor_Returns_2024; ag_sos_2024_parsed).",'')
v('hits#20 B2 NEW YORK US Senate fusion','CONFIRMED','',"US_Senate_Returns_2024.xlsx idx 84-89: Gillibrand D 4,318,903 + WF 392,395; Sapraicone R 2,917,044 + CRV 329,070; Sare LAR 39,413; SCATTERED 13,492. After collapse minor = 52,905/8,010,317 = 0.66%; CES non-D/R 0.51% (n=2,360).",'')
v('hits#21 B1 OHIO __NA__ respondent','CONFIRMED','Minor: all five HouseCand1-5Name/Party_post slots are __NA__ for that respondent, not only HouseCand1Name_post.',
 "ces24.parquet idx 7021, caseid 1870928502, tookpost 2, inputstate_post 39; CC24_410=1, CC24_411/412/413 NaN. See summary#loader for counts.",'No effect on any estimate (not asked Sen/House).')
v('hits#22 B11 NEBRASKA','CONFIRMED','',"SenCand1/2Name_post = Dan Osborn (Independent)/Deb Fischer (Republican) for all 300 NE post; SenCand1/2Name2_post = Preston Love Jr. (Democratic)/Pete Ricketts (Republican). CC24_411b non-missing in all rows only for inputstate_post 31 (266): codes 1:126, 2:131, 7:2, 8:4, 10:3 (7=Other, 8=did not vote, 10=not sure per labels).",'')
v('hits#23 B11 CALIFORNIA','CONFIRMED','',"CA SenCand1/2Name2_post = '__NA__' for all CA post respondents; CC24_411b NaN for all CA rows; CC24_411 names Schiff/Garvey.",'')
v('hits#24 D1 ARIZONA Heredia-Quintana','CONFIRMED','',"R stringdist jw (p=0, lowercased): 'Eduardo Heredia-Quintana' vs 'EDUARDO QUINTANA' = 0.1944.",'')
v('hits#25 D1 OREGON Keel->Miscellaneous','CONFIRMED','',"jw = 0.3708.",'')
v('hits#26 D1 MULTIPLE 134 non-exact matches','CONFIRMED','',"Spot-checked 8 distances in R: Kouzounas 0.1833, Heredia-Quintana 0.1944, Keel 0.3708, Elad Gross 0.3105, Ramone 0.1922, McCuskey 0.0764, Cox 0.0714, Harris 0.0625 - all equal p1's values. Not re-reviewed all 134.",'')
for i,(st,row,nm) in enumerate([('INDIANA',6,'Donald Rainwater'),('MISSOURI',10,'Bill Slantz'),('MONTANA',15,'Kaiser Leib'),('NORTH CAROLINA',22,'Mike Ross'),('NORTH DAKOTA',27,'Michael Coachman'),('WEST VIRGINIA',47,'Erika Kolenich')]):
    v(f'hits#{27+i} D4 {st} Governor','CONFIRMED','',
      f"Governor_Returns_2024.xlsx Excel row {row} = {nm} (cand_num NaN); CES GovCand3Name_post = '{nm}' for every {st.title()} post respondent. Slots 1/2 = DEM/REP = cand_num 1/2 in all 11 states.",
      "Effect is cosmetic: cand_num only feeds calculate_cand_num_proportions -> collapse_proportion_table, which sums by Party_Simplified (OTHER total unchanged); governor candidate-level uses names (candidate_level_proportions, AHQ:1289). Worth doing for consistency with 2006-2022.")
v('hits#33 D4 UTAH Governor no slot 3','CONFIRMED','',"GovCand3Name_post blank for all UT post respondents.",'')
v('summary: 2006-2022 cand_num 3/4 convention','CONFIRMED','25 rows cand_num 3 plus 3 rows cand_num 4 (IL, ME, RI 2010).',
 "REPO Governor_Returns_2006_2022.xlsx vs CES: 2022 GovCand3Name_post lists AL Blake, AK Pierce, OR Johnson = exactly the 3 cand_num-3 rows (ID Bundy 17% not listed, NaN). 2020 CES has no GovCand3 vars and the file has no cand_num 3. 2018 CES lists 9; 8 have cand_num 3 (AR IL IA NM OH OK OR SD); the 9th, AL 'Chad \"Chig\" Martin', has no returns row (see new hit). No unlisted candidate has cand_num 3 in 2018/2022. Rule: cand_num 3/4 iff CES listed and a returns row exists.",
 '2006-2016 not checked against CES (2010/2016 .dta not read).')
v('summary: ag_sos_2024_parsed.csv','CONFIRMED','',
 "All 17 contests checked against source: MO AG/SoS (MO text lines 47-66), MT AG/SoS (Total rows, MT text 463/537; headers 395-397, 470-472), NC AG/SoS (NC text 65-66, 77-78), OR AG/SoS (lines 76-94), UT AG (p.10), VT AG/SoS (VT text 90-114 and xlsx rows 29-35), WA AG/SoS (WA_ag PDF p.3 rendered and read: Hobbs 2,234,420; Whitaker 1,535,977; write-in 3,958; Serrano 1,669,884; Brown 2,093,570; write-in 3,616), WV AG/SoS (detail.xls ws 11 / ws 7 Total rows), IN AG (6,192 rows; 0 counties with 2 levels; 0 dupes), PA AG (67 counties). Every name/vote matches.",
 "VT: no DEM/PROG fusion on AG or SoS (xlsx Party Name 'DEMOCRATIC' only); DEM/PROG appears only on Gov (Charlestin, one combined line). WA_ag PDF is the full 10-page canvass and covers SoS. WV file has no party column, so rule 11's 'confirm against official returns' cannot be done from it. PA 'Votes' is a comma-formatted string column - parse before summing.")
v('summary: loader __NA__/-1 recode','CONFIRMED','',
 "Counts in ces24.parquet (64 *Cand*Name/Party vars): '__NA__' = 1 in each Gov/House/Sen *_post var (the OH respondent) and 49,132 in each SenCand*Name2/Party2_post var (all non-NE post respondents; 49,432-300). '-1' = 10,568 in every *_post var and every Att/Sec var, all tookpost==1. Pre-wave vars contain only '' (no -1/__NA__). No other column contains '__NA__'.",
 'Harmless today (post-only analysis), recode still advisable.')
v('summary: items asked vs office up (check 10)','CONFIRMED','',
 "Post respondents with a non-98/99 answer: CC24_411 in exactly 33 states (the 2024 Class I list, no DC), CC24_411b only NE, CC24_413 exactly the 11 governor states, CC24_414a exactly IN MO MT NC OR PA UT VT WA WV, CC24_414b exactly MO MT NC OR VT WA WV. 0 answers with a blank/__NA__ name; within each up state names are constant (only exception the OH __NA__ case).",'')
with open(f'{O}/verdicts.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['source_agent','hit_ref','verdict','corrected_values','evidence','notes']); w.writerows(V)
N=[
['B10',2024,'MULTIPLE (AG: IN MO MT NC OR PA UT VT WA WV; SoS: MO MT NC OR VT WA WV)','Attorney General; Secretary of State','statewide','',
 "CC24_414a/b are 'which candidate did you prefer?' items asked of non-voters too: among post respondents with names, CC24_401 codes 1-4 gave 528 AG answers (1:269, 2:94, 3:79, 4:86) and 321 SoS answers; Sen CC24_411 has 18 such answers. questionnaire2024_post.txt:2867 says 414b 'Show if voted and ...' but data contradict it. Same in 2022 (CC22_414a 4,516 non-voter answers), so the 2006-2022 AG/SoS series already includes them.",
 'fyi','rule 2 (vote choice has no turnout filter)','','none (disclose that AG/SoS are preference items including non-voters, as in 2022)'],
['E8',2024,'NORTH CAROLINA','Governor','statewide','Josh Stein; Mark Robinson',
 "Governor_Returns_2024.xlsx rows 20-21 (source NCSBE ENR feed): Stein 3,069,496, Robinson 2,241,309. Certified NCSBE canvass in SCRATCH/text/returns/statewide/NC/NC_ag_state_sos.txt lines 56-59: Stein 3,069,499, Robinson 2,241,310; Ross 176,392, Smith 54,738, Turner 49,612 equal.",
 'fyi','','','optional returns fix: use certified canvass values (changes shares by <0.0001 pt)'],
['B3',2018,'ALABAMA','Governor','statewide','Chad "Chig" Martin',
 "cces18_common_vv.dta GovCand3Name and GovCand3Name_post = 'Chad \"Chig\" Martin' for AL; Governor_Returns_2006_2022.xlsx 2018 AL has only Ivey, Maddox and Write-ins 2,637 (rows 224-226). Listed off-ballot candidate; the only 2018 CES-listed 3rd candidate without a cand_num 3 row.",
 'fyi','rule 15 (bullet 2)','','none (keep his respondents in the denominator like Other); add to pre-2024 list'],
['E6',2018,'NEW MEXICO','Governor','statewide','Bob Walsh',
 "Governor_Returns_2006_2022.xlsx row 242: Walsh, Bob LIBERTARIAN party_simplified 'OtHER' (typo), cand_num 3, 0 votes. collapse_proportion_table would pivot it into a stray 'OtHER' column, which select() drops; 0 votes so no numeric effect.",
 'fyi','rule 21 (fix labels at source)','','returns fix: party_simplified = OTHER'],
['B5',2024,'VERMONT','Governor','statewide','Esther Charlestin',
 "VT_ag_state_sos.xlsx WinnerListing row 19: GOVERNOR, Party 'DEM/PROG', ESTHER CHARLESTIN 79,217 (one combined line). Governor_Returns_2024.xlsx row 37 codes her DEMOCRAT/DEM with the same 79,217; CES GovCand1Party_post 'Democratic'. No split lines to collapse.",
 'fyi','rule 9, rule 11','','none (catalog §3 VT DEM/PROG item resolved)'],
]
with open(f'{O}/new_hits.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['check_id','year','state','office','district','candidates','evidence','severity','rule_applied','decision_needed','proposed_action']); w.writerows(N)
from collections import Counter; print(Counter(r[2] for r in V), len(V), len(N))
