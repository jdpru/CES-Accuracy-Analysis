# Lookups build: 2024 entries (agent "lookups", 2026-11-28)

REPO = `/Users/jdpruett/Repos/CES Accuracy Analysis/.claude/worktrees/2024-ces-data-validation-d84163`.
Nothing committed. The only code file edited is `code/CODEBOOK.xlsm`.

## Files changed

| File | Change | Backup | Cell diff |
|---|---|---|---|
| `code/CODEBOOK.xlsm` | new sheet "24" (Excel) | `code/_backup_2026-11-28/` | `diffs/CODEBOOK_celldiff.csv` (formulas and cached values); `diffs/CODEBOOK_sheet24_vs_sheet22.csv` |
| `data/misc./ces_weighting_stage_variables.csv` | 19 rows inserted | `data/misc./_backup_2026-11-28/` | `diffs/ces_weighting_stage_variables_inserted_rows.csv`, `.diff` |
| `data/misc./CES_Reported_Errors.xlsx` | 5 rows appended | same | `diffs/CES_Reported_Errors_celldiff.csv` |
| `data/misc./skip_conditions_final.xlsx` | 62 rows appended (rows 976-1037) | same | `diffs/skip_conditions_final_celldiff.csv` |
| `data/misc./cross_nominee_party.xlsx` | 1 row appended (row 26) | same | `diffs/cross_nominee_party_celldiff.csv` |
| `data/Benchmarks/VEP_including_ineligible_felons.xlsx` | AL/TN 2024 numerators, cached rates, numerator_source column, note | `data/Benchmarks/_backup_2026-11-28/` | `diffs/VEP_including_ineligible_felons_celldiff.csv`, `diffs/VEP_changes.csv` |

Diff paths are relative to this folder. SHA-1 of the backups: `backup_sha1.txt`; of the final files: `final_sha1.txt`. Scripts: `scripts/`.

Before/after cell diffs show only the intended cells changed in every file. For CODEBOOK.xlsm, sheets 06-22, Elections and Anomaly Vars are cell-identical to the backup (formulas and cached values); all 4,705 changed cells are on the new sheet "24".

## Decisions and corrections to the drafts (read these)

1. **PA House 2024 margin: 6.05, not 5.55.** The drafted Reason said "cannot flip the 5.55-point D-R margin". The rule's margin (cross_nominee_rule_table, and every existing "Not excluded" row I recomputed: NY 2014/16/18 Senate, CT 2008, NY 2006/2014 House) is |D - R| among non-cross-nominee candidates over the chamber total. For PA 2024 that is |2,940,522 - 3,322,232| / 6,309,792 = 6.05 pts (share 31,207 / 6,309,792 = 0.49%). Source: `out/p1_7_stateleg/leg_long.csv` (PA_legislature_district_sos.xlsx). 5.55 is the margin with McAndrew counted as D. `decisions_2024.md` line 25 still says 5.55.
2. **PA "Not excluded" wording.** The file's existing rows read "1 D+R cross-nominated candidate hold only ... Previously excluded for any D+R candidate." I used the draft's "holds" (the file's "candidate hold" is a typo in 10 existing rows, not fixed) and left out "Previously excluded for any D+R candidate." (PA 2024 was never excluded). This is the only Reason in the 62 rows whose wording is not already in the file (checked with numbers masked).
3. **Skip rows are exact existing wording.** All 2024 skip reasons match wording already in the file: "Unicameral, non partisan -> bad data" (NE 2010), "Not elected position", "Unicameral, no election", "Election did not occur in this year", "... (only a special election in District 45)", and the a9f2c47 cross-nominee form "N candidate(s) nominated by both ... (x% of the chamber vote). Rule (Nov 27, 2026): ...". I did not use the f93112f form ("were nominated ... Source: D+R cross-nomination inventory"), because that inventory does not cover 2024. Shares were rechecked: NY Senate 74,999/7,438,221 = 1.01%; NY Assembly 78,378/7,260,531 = 1.08% (NY totals from leg_long_nyct.csv); VT House 30,014/454,994 = 6.60%; VT Senate 39,892/662,047 = 6.03% (leg_long.csv); OR 9.66% / 15.69% are from the drafts (ORESTAR, w1_sources), not recomputed.
4. **Not added:** the 4 conditional OK rows (D-03: JD chose keep and disclose). Added: required (NE Senate), cross-nominee (NY x2, VT x2, OR x2, PA House FALSE), precedent and optional tiers. No 2024 rows existed before. None of the 62 keys duplicates an existing row, and there are no duplicate State-Year-Race keys in the file. VERMONT was already a key; it is not new.
5. **Highlighting.** The sheet's highlighting is conditional formatting (containsText "CANDIDATE" gives dxf 1, light aqua; "PARTY" gives dxf 0, light orange) on `A1:E235 A238:E1048576`. New rows 976-1037 fall inside that range, so they are highlighted like the existing rows, including the aqua on Reason cells whose text contains "candidate". The conditionalFormatting XML, styles.xml and theme are byte-identical to the backup.
6. **CODEBOOK: 8 drafted codes dropped.** They have no 2024 value label and 0 cases: CC24_411 code 7 (SENATOR_CANDIDATE/PARTY), CC24_411b code 9, CC24_412 code 12 (all three HOUSE rows), CC24_413 code 6 (both GOV rows). Each was "I did not vote" carried from 2022. The other 141 drafted rows are used as written. The vote area keeps 2022's row span exactly (rows 141-268, 128 rows), so no other block moved.
7. **McAndrew key.** office_district "Pennsylvania House of Representatives District 32" follows PA 2018-2023 in `State_Legislative_and_Constitutional_Offices_2006_2023.xlsx`. 2006-2016 used "State House of Representatives District N"; 2022 and his 2023 special use the "Pennsylvania ..." form. candidate "Joe McAndrew" is his 2023 special-election spelling. The 2024 builder must use exactly these strings, or check 4 of check_cross_nominee_rule stops the run ("assignments that match no kept cross-nominee"). "Registered Democrat" rests on the PA House member list (palegis.us, w3 own_party.csv), not on a voter-registration record.
8. **Dependencies for the returns builders.** The OR, NY and VT 2024 skip rows say "nominated by both". Check 2 stops the run if the 2024 returns for those chambers show no D+R candidates. OR is the risk: the official abstract prints one letter per candidate. The builder must carry the second nominations from ORESTAR as rows or labels.

## 1. CODEBOOK.xlsm sheet "24"

How it was built: `scripts/codebook24_plan.py` computed the edits from sheet "22", the drafted rows and `ces24_meta.json`. `scripts/codebook24.applescript` then drove Microsoft Excel to:
- open the REPO workbook (no dialogs);
- `copy worksheet "22" after "22"` and rename the copy "24";
- clear and rewrite G141:L268 and N141:N268;
- set the six single cells below;
- `calculate full`, save as .xlsm and close.
The two workbooks JD had open in Excel were not touched. Excel re-serialized `vbaProject.bin` (54,784 to 56,320 bytes) and `calcChain.xml`, as any Excel save does. No VBA was edited.

Edits outside the vote area (from the plan log):
- G50 CC22_361 -> **CC24_368** (residence; B-03. CC24_361b, party registration, is not used)
- G64 CC22_401 -> CC24_401; I64 "Voted in 2022 Midterms" -> "Voted in 2024 General election"
- K66 mojibake "I thought about voting this time â\x80\x93 but didn't." -> the 2024 label with an en dash. Sheet 22 keeps its mojibake; K is not read by the recode.
- K69 "...November 2022 General Election." -> "...November 2024 General Election."
- G70 CC22_403 -> CC24_403 (VOTEHOW_rc; not in the draft; 2024 codes 1-4 and labels identical to 2022)

All other mother variables (gender4, educ, cit1, hispanic, milstat_1, milstat_3, votereg, region, employ, union, faminc_new) exist in 2024 with the 2022 code sets. The CPS side (A-F) is copied unchanged from sheet "22" (no CPS 2024 extract to check against). Vote area, in order: PRES_CANDIDATE_rc and PRES_PARTY_rc (CC24_410; 2020 rows 157-170 as template). Then SENATOR_CANDIDATE/PARTY (CC24_411), SENATOREARLY (CC24_365_voted), SENATOR2 (CC24_411b), SENATOR2EARLY (CC24_365b_voted), HOUSE / HOUSE_CANDIDATE / HOUSE_PARTY (CC24_412), GOV x2 (CC24_413), AG x2 (CC24_414a), SECSTATE x2 (CC24_414b), ST_SENATOR_PARTY (CC24_415c) and ST_REP_PARTY (CC24_415d). Existing.labels (K) are the 2024 value labels. The 2022 N notes moved with their blocks; the "All 1 are dem, all 2 are rep" note was rechecked for 2024: AttCand1Party and SecCand1Party are always Democratic, and AttCand2Party and SecCand2Party always Republican.

CC24_410 codes: 1 Harris -> "Kamala D. Harris", 2 Trump -> "Donald J. Trump", 3 RFK, 4 Stein, 5 West, 6 Oliver, 8 Other -> "Other", 9 Did not vote for President -> NA (B-02). Label check: MEDSL "HARRIS, KAMALA D." / "TRUMP, DONALD J." go through `humaniformat::format_reverse` to "KAMALA D. HARRIS" / "DONALD J. TRUMP" (checked in R). That matches the labels case-insensitively, the same convention as 2020 ("Donald J. Trump"). No label contains a comma.

Checks run (`codebook24_verify_output.txt`):
- every cell of "24" equals "22" except the planned edits: 0 deviations;
- every TEXTJOIN cached value on "24" and "22" equals the join of its range: 0 mismatches;
- every 2024 mother variable tabulated against its code list: **no unlisted codes** for any of the 45 CES variable rows (table below; full tabulation in `tab24_mother_vars.txt`).

### Code-list check (every CES Variable.name row on sheet 24)

| Sheet row | Mother variable | Variable.name | Code list | Codes in 2024 data | Unlisted |
|---|---|---|---|---|---|
| 3 | gender4 | SEX_rc | 1,2,3,4 | 1,2,3,4 | none |
| 8 | educ | EDUC_rc | 1,2,3,4,5,6 | 1,2,3,4,5,6 | none |
| 26 | cit1 | CITIZEN_rc | 1,2 | 1,2 | none |
| 32 | hispanic | HISPAN_rc | 1,2 | 1,2 | none |
| 42 | milstat_1 | CUR_MIL_rc | 1,2 | 1,2 | none |
| 46 | milstat_3 | VETSTAT_rc | 1,2 | 1,2 | none |
| 50 | CC24_368 | VOTERES_rc | 1,2,3,4,5,6 | 1,2,3,4,5,6 | none |
| 57 | votereg | VOTEREG_rc | 1,2,3 | 1,2,3 | none |
| 64 | CC24_401 | VOTED_rc | 1,2,3,4,5 | 1,2,3,4,5 | none |
| 70 | CC24_403 | VOTEHOW_rc | 1,2,3,4 | 1,2,3,4 | none |
| 91 | employ | EMPSTAT_rc | 1,2,3,4,5,6,7,8,9 | 1,2,3,4,5,6,7,8,9 | none |
| 113 | union | UNION_rc | 1,2,3 | 1,2,3 | none |
| 122 | faminc_new | FAMINC_rc | 1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,97 | 1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,97 | none |
| 141 | CC24_410 | PRES_CANDIDATE_rc | 1,2,3,4,5,6,8,9 | 1,2,3,4,5,6,8,9 | none |
| 150 | CC24_410 | PRES_PARTY_rc | 1,2,3,4,5,6,8,9 | 1,2,3,4,5,6,8,9 | none |
| 159 | CC24_411 | SENATOR_CANDIDATE_rc | 1,2,3,5,6,8 | 1,2,3,5,6,8 | none |
| 166 | CC24_411 | SENATOR_PARTY_rc | 1,2,3,5,6,8 | 1,2,3,5,6,8 | none |
| 173 | CC24_365_voted | SENATOREARLY_rc | 1,2,3,7,8,9 | 1,2,3,7,8,9 | none |
| 180 | CC24_411b | SENATOR2_rc | 1,2,7,8,10 | 1,2,7,8,10 | none |
| 186 | CC24_365b_voted | SENATOR2EARLY_rc | 1,2,7,8,9 | 1,2,7,9 | none |
| 192 | CC24_412 | HOUSE_rc | 1,2,3,4,5,10,11,13 | 1,2,3,4,5,10,11,13 | none |
| 201 | CC24_412 | HOUSE_CANDIDATE_rc | 1,2,3,4,5,10,11,13 | 1,2,3,4,5,10,11,13 | none |
| 210 | CC24_412 | HOUSE_PARTY_rc | 1,2,3,4,5,10,11,13 | 1,2,3,4,5,10,11,13 | none |
| 219 | CC24_413 | GOV_CANDIDATE_rc | 1,2,3,4,5,7 | 1,2,3,4,5,7 | none |
| 226 | CC24_413 | GOV_PARTY_rc | 1,2,3,4,5,7 | 1,2,3,4,5,7 | none |
| 233 | CC24_414a | AG_CANDIDATE_rc | 1,2,3,4,5 | 1,2,3,4,5 | none |
| 239 | CC24_414a | AG_PARTY_rc | 1,2,3,4,5 | 1,2,3,4,5 | none |
| 245 | CC24_414b | SECSTATE_CANDIDATE_rc | 1,2,3,4,5 | 1,2,3,4,5 | none |
| 251 | CC24_414b | SECSTATE_PARTY_rc | 1,2,3,4,5 | 1,2,3,4,5 | none |
| 257 | CC24_415c | ST_SENATOR_PARTY_rc | 1,2,3,4,5 | 1,2,3,4,5 | none |
| 263 | CC24_415d | ST_REP_PARTY_rc | 1,2,3,4,5 | 1,2,3,4,5 | none |
| 270 | faminc_new | FAMINC_OVERTIME_rc | 1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,97 | 1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,97 | none |
| 292 | educ | HS_GRAD_DUM_rc | 1,2,3,4,5,6 | 1,2,3,4,5,6 | none |
| 313 | educ | SOME_COLLEGE_DUM_rc | 1,2,3,4,5,6 | 1,2,3,4,5,6 | none |
| 333 | educ | ASSC_2_DUM_rc | 1,2,3,4,5,6 | 1,2,3,4,5,6 | none |
| 352 | educ | BACH_DUM_rc | 1,2,3,4,5,6 | 1,2,3,4,5,6 | none |
| 372 | educ | POSTGRAD_DUM_rc | 1,2,3,4,5,6 | 1,2,3,4,5,6 | none |
| 414 | region | NORTHEAST_DUM_rc | 1,2,3,4 | 1,2,3,4 | none |
| 428 | region | MIDWEST_DUM_rc | 1,2,3,4 | 1,2,3,4 | none |
| 441 | region | SOUTH_DUM_rc | 1,2,3,4 | 1,2,3,4 | none |
| 455 | region | WEST_DUM_rc | 1,2,3,4 | 1,2,3,4 | none |
| 468 | employ | EMP_DUM_rc | 1,2,3,4,5,6,7,8,9 | 1,2,3,4,5,6,7,8,9 | none |
| 480 | employ | UNEMP_DUM_rc | 1,2,3,4,5,6,7,8,9 | 1,2,3,4,5,6,7,8,9 | none |
| 491 | employ | NILF_DUM_rc | 1,2,3,4,5,6,7,8,9 | 1,2,3,4,5,6,7,8,9 | none |
| 504 | employ | RETIRED_DUM_rc | 1,2,3,4,5,6,7,8,9 | 1,2,3,4,5,6,7,8,9 | none |

### readxl verification (R, run from the main checkout, reading the REPO file by absolute path)

`scripts/verify_lookups.R`, full output in `verify_lookups_R_output.txt` (renv cache warnings omitted). Sheets "22" and "24" are read as `read.codebook` does: `read_excel(sheet, skip = 1)`, CES side = columns 7:12, CPS side = columns 1:6. Every Variable.name row on both sheets has a non-NA Codes and New.labels, with equal lengths. The last block runs the pipeline's own `recode.df()` on a toy frame using the sheet-24 rows.

```
readxl 1.5.0.1 
== CODEBOOK.xlsm sheets: 06, 08, 10, 12, 14, 16, 18, 20, 22, 24, Elections, Anomaly Vars 
sheet 22: 70 variable rows (CES 43, CPS 27); Codes NA: 0; New.labels NA: 0; Codes/New.labels length mismatch: 0
sheet 24: 72 variable rows (CES 45, CPS 27); Codes NA: 0; New.labels NA: 0; Codes/New.labels length mismatch: 0

CES side of sheet 24 as readxl reads it (Variable.name rows):
   Mother.variable Variable.name         Codes                                    
1  gender4         SEX_rc                1,2,3,4                                  
2  educ            EDUC_rc               1,2,3,4,5,6                              
3  cit1            CITIZEN_rc            1,2                                      
4  hispanic        HISPAN_rc             1,2                                      
5  milstat_1       CUR_MIL_rc            1,2                                      
6  milstat_3       VETSTAT_rc            1,2                                      
7  CC24_368        VOTERES_rc            1,2,3,4,5,6                              
8  votereg         VOTEREG_rc            1,2,3                                    
9  CC24_401        VOTED_rc              1,2,3,4,5                                
10 CC24_403        VOTEHOW_rc            1,2,3,4                                  
11 employ          EMPSTAT_rc            1,2,3,4,5,6,7,8,9                        
12 union           UNION_rc              1,2,3                                    
13 faminc_new      FAMINC_rc             1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,97
14 CC24_410        PRES_CANDIDATE_rc     1,2,3,4,5,6,8,9                          
15 CC24_410        PRES_PARTY_rc         1,2,3,4,5,6,8,9                          
16 CC24_411        SENATOR_CANDIDATE_rc  1,2,3,5,6,8                              
17 CC24_411        SENATOR_PARTY_rc      1,2,3,5,6,8                              
18 CC24_365_voted  SENATOREARLY_rc       1,2,3,7,8,9                              
19 CC24_411b       SENATOR2_rc           1,2,7,8,10                               
20 CC24_365b_voted SENATOR2EARLY_rc      1,2,7,8,9                                
21 CC24_412        HOUSE_rc              1,2,3,4,5,10,11,13                       
22 CC24_412        HOUSE_CANDIDATE_rc    1,2,3,4,5,10,11,13                       
23 CC24_412        HOUSE_PARTY_rc        1,2,3,4,5,10,11,13                       
24 CC24_413        GOV_CANDIDATE_rc      1,2,3,4,5,7                              
25 CC24_413        GOV_PARTY_rc          1,2,3,4,5,7                              
26 CC24_414a       AG_CANDIDATE_rc       1,2,3,4,5                                
27 CC24_414a       AG_PARTY_rc           1,2,3,4,5                                
28 CC24_414b       SECSTATE_CANDIDATE_rc 1,2,3,4,5                                
29 CC24_414b       SECSTATE_PARTY_rc     1,2,3,4,5                                
30 CC24_415c       ST_SENATOR_PARTY_rc   1,2,3,4,5                                
31 CC24_415d       ST_REP_PARTY_rc       1,2,3,4,5                                
32 faminc_new      FAMINC_OVERTIME_rc    1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,97
33 educ            HS_GRAD_DUM_rc        1,2,3,4,5,6                              
34 educ            SOME_COLLEGE_DUM_rc   1,2,3,4,5,6                              
35 educ            ASSC_2_DUM_rc         1,2,3,4,5,6                              
36 educ            BACH_DUM_rc           1,2,3,4,5,6                              
37 educ            POSTGRAD_DUM_rc       1,2,3,4,5,6                              
38 region          NORTHEAST_DUM_rc      1,2,3,4                                  
39 region          MIDWEST_DUM_rc        1,2,3,4                                  
40 region          SOUTH_DUM_rc          1,2,3,4                                  
41 region          WEST_DUM_rc           1,2,3,4                                  
42 employ          EMP_DUM_rc            1,2,3,4,5,6,7,8,9                        
43 employ          UNEMP_DUM_rc          1,2,3,4,5,6,7,8,9                        
44 employ          NILF_DUM_rc           1,2,3,4,5,6,7,8,9                        
45 employ          RETIRED_DUM_rc        1,2,3,4,5,6,7,8,9                        
   New.labels                                                                                                                                                                                                                                                                                 
1  Male,Female,NA,NA                                                                                                                                                                                                                                                                          
2  Did not grad high school,High school graduate,Some college,2-year,4-year,Post-grad                                                                                                                                                                                                         
3  Citizen,Not citizen                                                                                                                                                                                                                                                                        
4  Hispanic,Not hispanic                                                                                                                                                                                                                                                                      
5  Serving,Not serving                                                                                                                                                                                                                                                                        
6  Veteran,Non-veteran                                                                                                                                                                                                                                                                        
7  Less than 1 year,Less than 1 year,Less than 1 year,1-2 years,3-4 years,5 years or longer                                                                                                                                                                                                   
8  Registered,Not registered,NA                                                                                                                                                                                                                                                               
9  Did not vote,Did not vote,Did not vote,Did not vote,Voted                                                                                                                                                                                                                                  
10 In person,In person,By mail,NA                                                                                                                                                                                                                                                             
11 Employed,Employed,Unemployed,Unemployed,Retired,Not in labor force,Not in labor force,Not in labor force,Not in labor force                                                                                                                                                                
12 Current union member,Not current union member,Not current union member                                                                                                                                                                                                                     
13 Less than $10 000,$10 000 - $19 999,$20 000 - 29 999,$30 000 - $39 999,$40 000 - $49 999,$50 000 - $59 999,$60 000 - $99 999,$60 000 - $99 999,$60 000 - $99 999,$100 000 - $149 999,$100 000 - $149 999,150 000 or more,150 000 or more,150 000 or more,150 000 or more,150 000 or more,NA
14 Kamala D. Harris,Donald J. Trump,Other,Other,Other,Other,Other,NA                                                                                                                                                                                                                          
15 Democrat,Republican,Other,Other,Other,Other,Other,NA                                                                                                                                                                                                                                       
16 SenCand1Name_post,SenCand2Name_post,SenCand3Name_post,Other,NA,NA                                                                                                                                                                                                                          
17 SenCand1Party_post,SenCand2Party_post,SenCand3Party_post,Other,NA,NA                                                                                                                                                                                                                       
18 Cand1,Cand2,Cand3,Other,NA,NA                                                                                                                                                                                                                                                              
19 Cand1,Cand2,Other,NA,NA                                                                                                                                                                                                                                                                    
20 Cand1,Cand2,Other,NA,NA                                                                                                                                                                                                                                                                    
21 HouseCand1Name_post,HouseCand2Name_post,HouseCand3Name_post,HouseCand4Name_post,HouseCand5Name_post,Other,NA,NA                                                                                                                                                                            
22 HouseCand1Name_post,HouseCand2Name_post,HouseCand3Name_post,HouseCand4Name_post,HouseCand5Name_post,Other,NA,NA                                                                                                                                                                            
23 HouseCand1Party_post,HouseCand2Party_post,HouseCand3Party_post,HouseCand4Party_post,HouseCand5Party_post,Other,NA,NA                                                                                                                                                                       
24 GovCand1Name_post,GovCand2Name_post,GovCand3Name_post,Other,NA,NA                                                                                                                                                                                                                          
25 GovCand1Party_post,GovCand2Party_post,GovCand3Party_post,Other,NA,NA                                                                                                                                                                                                                       
26 AttCand1Name,AttCand2Name,AttCand3Name,Other,NA                                                                                                                                                                                                                                            
27 AttCand1Party,AttCand2Party,AttCand3Party,Other,NA                                                                                                                                                                                                                                         
28 SecCand1Name,SecCand2Name,SecCand3Name,Other,NA                                                                                                                                                                                                                                            
29 SecCand1Party,SecCand2Party,SecCand3Party,Other,NA                                                                                                                                                                                                                                         
30 Democrat,Republican,Other,NA,NA                                                                                                                                                                                                                                                            
31 Democrat,Republican,Other,NA,NA                                                                                                                                                                                                                                                            
32 Less than $10 000,$10 000 - $19 999,$20 000 - 29 999,$30 000 - $39 999,$40 000 - $49 999,$50 000 - $59 999,$60 000 - $99 999,$60 000 - $99 999,$60 000 - $99 999,$100 000 - $149 999,$100 000 - $149 999,150 000 or more,150 000 or more,150 000 or more,150 000 or more,150 000 or more,NA
33 Did not grad high school,Otherwise,Otherwise,Otherwise,Otherwise,Otherwise                                                                                                                                                                                                                 
34 Otherwise,Otherwise,Some college,Otherwise,Otherwise,Otherwise                                                                                                                                                                                                                             
35 Otherwise,Otherwise,Otherwise,Associate's degree,Otherwise,Otherwise                                                                                                                                                                                                                       
36 Otherwise,Otherwise,Otherwise,Otherwise,Bachelor's degree,Otherwise                                                                                                                                                                                                                        
37 Otherwise,Otherwise,Otherwise,Otherwise,Otherwise,Post-grad                                                                                                                                                                                                                                
38 Northeast,Otherwise,Otherwise,Otherwise                                                                                                                                                                                                                                                    
39 Otherwise,Midwest,Otherwise,Otherwise                                                                                                                                                                                                                                                      
40 Otherwise,Otherwise,South,Otherwise                                                                                                                                                                                                                                                        
41 Otherwise,Otherwise,Otherwise,West                                                                                                                                                                                                                                                         
42 Employed,Employed,Otherwise,Otherwise,Otherwise,Otherwise,Otherwise,Otherwise,Otherwise                                                                                                                                                                                                    
43 Otherwise,Otherwise,Unemployed,Unemployed,Otherwise,Otherwise,Otherwise,Otherwise,Otherwise                                                                                                                                                                                                
44 Otherwise,Otherwise,Otherwise,Otherwise,Otherwise,Not in labor force,Not in labor force,Not in labor force,Otherwise                                                                                                                                                                       
45 Otherwise,Otherwise,Otherwise,Otherwise,Retired,Otherwise,Otherwise,Otherwise,Otherwise                                                                                                                                                                                                    

CES Variable.name set identical to sheet 22 (plus PRES): TRUE 
CPS side of 24 identical to 22: TRUE 

CES variables whose mother/codes/labels differ between 22 and 24:
   Variable.name         M22             C22                        
1  VOTERES_rc            CC22_361        1,2,3,4,5,6                
2  VOTED_rc              CC22_401        1,2,3,4,5                  
3  VOTEHOW_rc            CC22_403        1,2,3,4                    
4  SENATOR_CANDIDATE_rc  CC22_411        1,2,3,4,5,6,7,8            
5  SENATOR_PARTY_rc      CC22_411        1,2,3,4,5,6,7,8            
6  SENATOREARLY_rc       CC22_365_voted  1,2,3,4,7,8,9              
7  SENATOR2_rc           CC22_411b       1,2,7,8,10                 
8  SENATOR2EARLY_rc      CC22_365b_voted 1,2,8,9                    
9  HOUSE_rc              CC22_412        1,2,3,4,5,6,7,8,10,11,12,13
10 HOUSE_CANDIDATE_rc    CC22_412        1,2,3,4,5,6,7,8,10,11,12,13
11 HOUSE_PARTY_rc        CC22_412        1,2,3,4,5,6,7,8,10,11,12,13
12 GOV_CANDIDATE_rc      CC22_413        1,2,3,4,5,6,7              
13 GOV_PARTY_rc          CC22_413        1,2,3,4,5,6,7              
14 AG_CANDIDATE_rc       CC22_414a       1,2,3,4,5                  
15 AG_PARTY_rc           CC22_414a       1,2,3,4,5                  
16 SECSTATE_CANDIDATE_rc CC22_414b       1,2,3,4,5                  
17 SECSTATE_PARTY_rc     CC22_414b       1,2,3,4,5                  
18 ST_SENATOR_PARTY_rc   CC22_415c       1,2,3,4,5                  
19 ST_REP_PARTY_rc       CC22_415d       1,2,3,4,5                  
20 PRES_CANDIDATE_rc     <NA>            <NA>                       
21 PRES_PARTY_rc         <NA>            <NA>                       
   L22                                                                                                                                                                                   
1  Less than 1 year,Less than 1 year,Less than 1 year,1-2 years,3-4 years,5 years or longer                                                                                              
2  Did not vote,Did not vote,Did not vote,Did not vote,Voted                                                                                                                             
3  In person,In person,By mail,NA                                                                                                                                                        
4  SenCand1Name_post,SenCand2Name_post,SenCand3Name_post,SenCand4Name_post,Other,NA,NA,NA                                                                                                
5  SenCand1Party_post,SenCand2Party_post,SenCand3Party_post,SenCand4Party_post,Other,NA,NA,NA                                                                                            
6  Cand1,Cand2,Cand3,Cand4,Other,NA,NA                                                                                                                                                   
7  Cand1,Cand2,Other,NA,NA                                                                                                                                                               
8  Cand1,Cand2,NA,NA                                                                                                                                                                     
9  HouseCand1Name_post,HouseCand2Name_post,HouseCand3Name_post,HouseCand4Name_post,HouseCand5Name_post,HouseCand6Name_post,HouseCand7Name_post,HouseCand8Name_post,Other,NA,NA,NA        
10 HouseCand1Name_post,HouseCand2Name_post,HouseCand3Name_post,HouseCand4Name_post,HouseCand5Name_post,HouseCand6Name_post,HouseCand7Name_post,HouseCand8Name_post,Other,NA,NA,NA        
11 HouseCand1Party_post,HouseCand2Party_post,HouseCand3Party_post,HouseCand4Party_post,HouseCand5Party_post,HouseCand6Party_post,HouseCand7Party_post,HouseCand8Party_post,Other,NA,NA,NA
12 GovCand1Name_post,GovCand2Name_post,GovCand3Name_post,Other,NA,NA,NA                                                                                                                  
13 GovCand1Party_post,GovCand2Party_post,GovCand3Party_post,Other,NA,NA,NA                                                                                                               
14 AttCand1Name,AttCand2Name,AttCand3Name,Other,NA                                                                                                                                       
15 AttCand1Party,AttCand2Party,AttCand3Party,Other,NA                                                                                                                                    
16 SecCand1Name,SecCand2Name,SecCand3Name,Other,NA                                                                                                                                       
17 SecCand1Party,SecCand2Party,SecCand3Party,Other,NA                                                                                                                                    
18 Democrat,Republican,Other,NA,NA                                                                                                                                                       
19 Democrat,Republican,Other,NA,NA                                                                                                                                                       
20 <NA>                                                                                                                                                                                  
21 <NA>                                                                                                                                                                                  
   M24             C24                L24                                                                                                                 
1  CC24_368        1,2,3,4,5,6        Less than 1 year,Less than 1 year,Less than 1 year,1-2 years,3-4 years,5 years or longer                            
2  CC24_401        1,2,3,4,5          Did not vote,Did not vote,Did not vote,Did not vote,Voted                                                           
3  CC24_403        1,2,3,4            In person,In person,By mail,NA                                                                                      
4  CC24_411        1,2,3,5,6,8        SenCand1Name_post,SenCand2Name_post,SenCand3Name_post,Other,NA,NA                                                   
5  CC24_411        1,2,3,5,6,8        SenCand1Party_post,SenCand2Party_post,SenCand3Party_post,Other,NA,NA                                                
6  CC24_365_voted  1,2,3,7,8,9        Cand1,Cand2,Cand3,Other,NA,NA                                                                                       
7  CC24_411b       1,2,7,8,10         Cand1,Cand2,Other,NA,NA                                                                                             
8  CC24_365b_voted 1,2,7,8,9          Cand1,Cand2,Other,NA,NA                                                                                             
9  CC24_412        1,2,3,4,5,10,11,13 HouseCand1Name_post,HouseCand2Name_post,HouseCand3Name_post,HouseCand4Name_post,HouseCand5Name_post,Other,NA,NA     
10 CC24_412        1,2,3,4,5,10,11,13 HouseCand1Name_post,HouseCand2Name_post,HouseCand3Name_post,HouseCand4Name_post,HouseCand5Name_post,Other,NA,NA     
11 CC24_412        1,2,3,4,5,10,11,13 HouseCand1Party_post,HouseCand2Party_post,HouseCand3Party_post,HouseCand4Party_post,HouseCand5Party_post,Other,NA,NA
12 CC24_413        1,2,3,4,5,7        GovCand1Name_post,GovCand2Name_post,GovCand3Name_post,Other,NA,NA                                                   
13 CC24_413        1,2,3,4,5,7        GovCand1Party_post,GovCand2Party_post,GovCand3Party_post,Other,NA,NA                                                
14 CC24_414a       1,2,3,4,5          AttCand1Name,AttCand2Name,AttCand3Name,Other,NA                                                                     
15 CC24_414a       1,2,3,4,5          AttCand1Party,AttCand2Party,AttCand3Party,Other,NA                                                                  
16 CC24_414b       1,2,3,4,5          SecCand1Name,SecCand2Name,SecCand3Name,Other,NA                                                                     
17 CC24_414b       1,2,3,4,5          SecCand1Party,SecCand2Party,SecCand3Party,Other,NA                                                                  
18 CC24_415c       1,2,3,4,5          Democrat,Republican,Other,NA,NA                                                                                     
19 CC24_415d       1,2,3,4,5          Democrat,Republican,Other,NA,NA                                                                                     
20 CC24_410        1,2,3,4,5,6,8,9    Kamala D. Harris,Donald J. Trump,Other,Other,Other,Other,Other,NA                                                   
21 CC24_410        1,2,3,4,5,6,8,9    Democrat,Republican,Other,Other,Other,Other,Other,NA                                                                

recode.df on a toy frame with the sheet-24 rows:
  CC24_410 CC24_368        VOTERES_rc PRES_CANDIDATE_rc PRES_PARTY_rc
1        1        1  Less than 1 year  Kamala D. Harris      Democrat
2        2        2  Less than 1 year   Donald J. Trump    Republican
3        3        3  Less than 1 year             Other         Other
4        5        4         1-2 years             Other         Other
5        6        5         3-4 years             Other         Other
6        8        6 5 years or longer             Other         Other
7        9       NA              <NA>                NA            NA
8       NA        1  Less than 1 year              <NA>          <NA>

```

## 2. ces_weighting_stage_variables.csv (B-01)

The 19 drafted rows were inserted directly after each variable's 2022 row, in the file's own format: LF line endings, minimal quoting, TRUE/FALSE, empty for NA. The writer was first checked to reproduce the existing file byte for byte. `git diff` shows 19 insertions and 0 deletions. R `read_csv` with analysisHQ's col_types gives 0 parse problems, 19 rows for every year 2006-2024, and no duplicate Year x Variable. In 2024 the Primary variables are Age, Sex, Hispanic Origin, Education, President, U.S. Senate and Governor. Voting Turnout is Secondary (it was Primary in 2022), as the drafts state. The flags were not re-derived from the guide.

Rows added (git diff -U0; the line numbers are the new file's):

```
@@ -10,0 +11 @@ Year,Variable,Guide_Variable,Used_in_Target_Strata,Used_in_Matching,Used_in_Stag
+2024,Age Group,Age,FALSE,TRUE,TRUE,Entropy balancing,TRUE,"Direct mapping to the guide's Age row. Named in the matching list (p. 16), the frame distributions and moment conditions (p. 17) and the post-stratification list (p. 17). Target strata are not documented in the 2024 guide (pp. 14-16 describe frame construction 'by stratified sampling' with unnamed strata, but not the draw of the target sample), so Used_in_Target_Strata is FALSE as for 2018-2022; add (2024, 'Target strata') to undocumented_stage_years."
@@ -19,0 +21 @@ Year,Variable,Guide_Variable,Used_in_Target_Strata,Used_in_Matching,Used_in_Stag
+2024,Sex,Gender,FALSE,TRUE,TRUE,Entropy balancing,TRUE,"Sex maps to the guide's Gender row. Named in the matching list (p. 16), the frame distributions and moment conditions (p. 17) and the post-stratification list (p. 17). Target strata are not documented in the 2024 guide (pp. 14-16 describe frame construction 'by stratified sampling' with unnamed strata, but not the draw of the target sample), so Used_in_Target_Strata is FALSE as for 2018-2022; add (2024, 'Target strata') to undocumented_stage_years."
@@ -28,0 +31 @@ Year,Variable,Guide_Variable,Used_in_Target_Strata,Used_in_Matching,Used_in_Stag
+2024,Hispanic Origin,Hispanic origin,FALSE,FALSE,TRUE,Entropy balancing,FALSE,"For Stage-1 weighting, the variable is named among the frame distributions matched (p. 17, 'gender, age, race, Hispanic origin, and education level') but not among the enumerated moment conditions (p. 17); rule 20 (first sentence) gives TRUE, as for 2018-2022. It is on the 2023 ACS frame (p. 16) but not in the matching list (p. 16) or the post-stratification list (p. 17). Direct mapping to the guide's Hispanic origin row."
@@ -37,0 +41 @@ Year,Variable,Guide_Variable,Used_in_Target_Strata,Used_in_Matching,Used_in_Stag
+2024,Education,Education,FALSE,TRUE,TRUE,Entropy balancing,TRUE,"Direct mapping to the guide's Education row. Named in the matching list (p. 16), the frame distributions and moment conditions (p. 17) and the post-stratification list (p. 17). Target strata are not documented in the 2024 guide (pp. 14-16 describe frame construction 'by stratified sampling' with unnamed strata, but not the draw of the target sample), so Used_in_Target_Strata is FALSE as for 2018-2022; add (2024, 'Target strata') to undocumented_stage_years."
@@ -46,0 +51 @@ Year,Variable,Guide_Variable,Used_in_Target_Strata,Used_in_Matching,Used_in_Stag
+2024,Family Income,Family income,FALSE,FALSE,FALSE,Entropy balancing,FALSE,Direct mapping to the guide's Family income row. No corresponding variable is named at any stage of the 2024 guide (pp. 14-17).
@@ -55,0 +61 @@ Year,Variable,Guide_Variable,Used_in_Target_Strata,Used_in_Matching,Used_in_Stag
+2024,Employment Status,Employment status,FALSE,FALSE,FALSE,Entropy balancing,FALSE,Direct mapping to the guide's Employment status row. No corresponding variable is named at any stage of the 2024 guide (pp. 14-17).
@@ -64,0 +71 @@ Year,Variable,Guide_Variable,Used_in_Target_Strata,Used_in_Matching,Used_in_Stag
+2024,Union Membership,,FALSE,FALSE,FALSE,Entropy balancing,FALSE,No corresponding variable is named at any stage of the 2024 guide (pp. 14-17).
@@ -73,0 +81 @@ Year,Variable,Guide_Variable,Used_in_Target_Strata,Used_in_Matching,Used_in_Stag
+2024,Veteran Status,,FALSE,FALSE,FALSE,Entropy balancing,FALSE,No corresponding variable is named at any stage of the 2024 guide (pp. 14-17).
@@ -82,0 +91 @@ Year,Variable,Guide_Variable,Used_in_Target_Strata,Used_in_Matching,Used_in_Stag
+2024,Residence Duration,,FALSE,FALSE,FALSE,Entropy balancing,FALSE,No corresponding variable is named at any stage of the 2024 guide (pp. 14-17). The residence-duration item is in the 2024 file as CC24_368 (Residency; guide2024.txt:2358-2360).
@@ -91,0 +101 @@ Year,Variable,Guide_Variable,Used_in_Target_Strata,Used_in_Matching,Used_in_Stag
+2024,Voting Turnout,"Turnout, earlier election",FALSE,FALSE,FALSE,Entropy balancing,FALSE,"Turnout (2020 or any other election) is not named at any stage of the 2024 guide: not on the frame (p. 16, which attaches registration only, from the 2020 and 2022 CPS), not among the frame distributions or moment conditions (p. 17), and not in the post-stratification list (p. 17). This differs from 2022, whose frame distributions included turnout. Voter registration is used (matching p. 16; post-stratification p. 17) but is a different variable. The analysis outcome is mapped to the guide's Turnout, earlier election row."
@@ -100,0 +111 @@ Year,Variable,Guide_Variable,Used_in_Target_Strata,Used_in_Matching,Used_in_Stag
+2024,Voting Method,,FALSE,FALSE,FALSE,Entropy balancing,FALSE,No corresponding variable is named at any stage of the 2024 guide (pp. 14-17).
@@ -109,0 +121 @@ Year,Variable,Guide_Variable,Used_in_Target_Strata,Used_in_Matching,Used_in_Stag
+2024,President,"Presidential vote, prior election",FALSE,FALSE,FALSE,Entropy balancing,TRUE,"Post-stratification lists both '2020 Presidential vote choice' (prior election) and '2024 Presidential vote choice as needed' (current election) (p. 17); the accuracy section says 'presidential vote is used in the weighting process' (p. 18). Presidential vote is not among the 2023 ACS frame distributions or moment conditions (p. 17), unlike 2022. Target source and the meaning of 'as needed' are not stated. Add 2024 to the guide_only_patterns row 'Presidential vote, current election' / Post-stratification. The analysis outcome is mapped to the guide's Presidential vote, prior election row."
@@ -118,0 +131 @@ Year,Variable,Guide_Variable,Used_in_Target_Strata,Used_in_Matching,Used_in_Stag
+2024,U.S. Senate,"Vote choice, U.S. senator",FALSE,FALSE,FALSE,Entropy balancing,TRUE,"'for the common content, the weights were post-stratified across states and statewide political races (for governor and senator)' (p. 17). The target source and the share definition (two-party or all-candidate) are not stated. The analysis outcome is mapped to the guide's Vote choice, U.S. senator row."
@@ -127,0 +141 @@ Year,Variable,Guide_Variable,Used_in_Target_Strata,Used_in_Matching,Used_in_Stag
+2024,U.S. House,,FALSE,FALSE,FALSE,Entropy balancing,FALSE,No corresponding variable is named at any stage of the 2024 guide (pp. 14-17).
@@ -136,0 +151 @@ Year,Variable,Guide_Variable,Used_in_Target_Strata,Used_in_Matching,Used_in_Stag
+2024,Governor,"Vote choice, governor",FALSE,FALSE,FALSE,Entropy balancing,TRUE,"'for the common content, the weights were post-stratified across states and statewide political races (for governor and senator)' (p. 17). The target source and the share definition are not stated. The analysis outcome is mapped to the guide's Vote choice, governor row."
@@ -145,0 +161 @@ Year,Variable,Guide_Variable,Used_in_Target_Strata,Used_in_Matching,Used_in_Stag
+2024,Attorney General,,FALSE,FALSE,FALSE,Entropy balancing,FALSE,"No corresponding variable is named at any stage of the 2024 guide (pp. 14-17). Attorney general appears only as an accuracy comparison office (pp. 18-19, Table 3)."
@@ -154,0 +171 @@ Year,Variable,Guide_Variable,Used_in_Target_Strata,Used_in_Matching,Used_in_Stag
+2024,Secretary of State,,FALSE,FALSE,FALSE,Entropy balancing,FALSE,"No corresponding variable is named at any stage of the 2024 guide (pp. 14-17). Secretary of state appears only as an accuracy comparison office (pp. 18-19, Table 3)."
@@ -163,0 +181 @@ Year,Variable,Guide_Variable,Used_in_Target_Strata,Used_in_Matching,Used_in_Stag
+2024,State Senator,,FALSE,FALSE,FALSE,Entropy balancing,FALSE,No corresponding variable is named at any stage of the 2024 guide (pp. 14-17).
@@ -172,0 +191 @@ Year,Variable,Guide_Variable,Used_in_Target_Strata,Used_in_Matching,Used_in_Stag
+2024,State Representative,,FALSE,FALSE,FALSE,Entropy balancing,FALSE,No corresponding variable is named at any stage of the 2024 guide (pp. 14-17).
```

## 3. CES_Reported_Errors.xlsx (A-02)

Rows 38-42 were appended in Year, Race, RMSE form, numbers in General format, with cell styles copied from the 2022 rows. The helper columns source and issue_id were dropped. Race labels have no trailing spaces and each matches a label already in the file. All five values were checked against the guide (`US_ces_guide_other.pdf` p.18, Table 3, Root MSE column).

| Row | Year | Race | RMSE |
|---|---|---|---|
| 38 | 2024 | President | 2.05 |
| 39 | 2024 | U.S. Senate | 1.97 |
| 40 | 2024 | Governor | 3.06 |
| 41 | 2024 | Attorney General | 3.67 |
| 42 | 2024 | Secretary of State | 3.15 |

## 4. skip_conditions_final.xlsx

62 rows were appended at Excel rows 976-1037, columns State, Year, Race, Skip?, Reason only, as CANDIDATE/PARTY pairs (each pair checked to have the same Skip? and Reason). Types match the existing rows: text, integer, text, boolean, text, with the default style. The file was edited with openpyxl, which also wrote the previous version. `openxlsx::read.xlsx`, as analysisHQ calls it, reads 1,036 rows, with Skip? logical and Year numeric.

Reason texts:

- R1: `Unicameral, non partisan -> bad data`
- R2: `Party-level benchmark ambiguous: 1 candidate nominated by both the Democratic and Republican parties (1.01% of the chamber vote). Rule (Nov 27, 2026): a state legislative chamber-year is excluded from the party comparison when candidates nominated by both the Democratic and Republican parties hold at least 1% of the chamber vote, or enough to flip the D-R margin.`
- R3: `Party-level benchmark ambiguous: 2 candidates nominated by both the Democratic and Republican parties (1.08% of the chamber vote). Rule (Nov 27, 2026): a state legislative chamber-year is excluded from the party comparison when candidates nominated by both the Democratic and Republican parties hold at least 1% of the chamber vote, or enough to flip the D-R margin.`
- R4: `Party-level benchmark ambiguous: 10 candidates nominated by both the Democratic and Republican parties (6.60% of the chamber vote). Rule (Nov 27, 2026): a state legislative chamber-year is excluded from the party comparison when candidates nominated by both the Democratic and Republican parties hold at least 1% of the chamber vote, or enough to flip the D-R margin.`
- R5: `Party-level benchmark ambiguous: 3 candidates nominated by both the Democratic and Republican parties (6.03% of the chamber vote). Rule (Nov 27, 2026): a state legislative chamber-year is excluded from the party comparison when candidates nominated by both the Democratic and Republican parties hold at least 1% of the chamber vote, or enough to flip the D-R margin.`
- R6: `Not elected position`
- R7: `Unicameral, no election`
- R8: `Election did not occur in this year`
- R9: `Election did not occur in this year (only a special election in District 45)`
- R10: `Not excluded: 1 D+R cross-nominated candidate holds only 0.49% of the chamber vote and cannot flip the 6.05-point D-R margin; counted with their registered party (Democratic). Rule (Nov 27, 2026): a state legislative chamber-year is excluded from the party comparison when candidates nominated by both the Democratic and Republican parties hold at least 1% of the chamber vote, or enough to flip the D-R margin.`
- R11: `Party-level benchmark ambiguous: 8 candidates nominated by both the Democratic and Republican parties (9.66% of the chamber vote). Rule (Nov 27, 2026): a state legislative chamber-year is excluded from the party comparison when candidates nominated by both the Democratic and Republican parties hold at least 1% of the chamber vote, or enough to flip the D-R margin.`
- R12: `Party-level benchmark ambiguous: 3 candidates nominated by both the Democratic and Republican parties (15.69% of the chamber vote). Rule (Nov 27, 2026): a state legislative chamber-year is excluded from the party comparison when candidates nominated by both the Democratic and Republican parties hold at least 1% of the chamber vote, or enough to flip the D-R margin.`

Rows added (Reason codes refer to the list above):

| Excel row | State | Year | Race | Skip? | Reason |
|---|---|---|---|---|---|
| 976 | NEBRASKA | 2024 | ST_SENATOR_CANDIDATE_rc | True | R1 |
| 977 | NEBRASKA | 2024 | ST_SENATOR_PARTY_rc | True | R1 |
| 978 | NEW YORK | 2024 | ST_SENATOR_CANDIDATE_rc | True | R2 |
| 979 | NEW YORK | 2024 | ST_SENATOR_PARTY_rc | True | R2 |
| 980 | NEW YORK | 2024 | ST_REP_CANDIDATE_rc | True | R3 |
| 981 | NEW YORK | 2024 | ST_REP_PARTY_rc | True | R3 |
| 982 | VERMONT | 2024 | ST_REP_CANDIDATE_rc | True | R4 |
| 983 | VERMONT | 2024 | ST_REP_PARTY_rc | True | R4 |
| 984 | VERMONT | 2024 | ST_SENATOR_CANDIDATE_rc | True | R5 |
| 985 | VERMONT | 2024 | ST_SENATOR_PARTY_rc | True | R5 |
| 986 | DISTRICT OF COLUMBIA | 2024 | SENATOR_CANDIDATE_rc | True | R6 |
| 987 | DISTRICT OF COLUMBIA | 2024 | SENATOR_PARTY_rc | True | R6 |
| 988 | ALASKA | 2024 | SECSTATE_CANDIDATE_rc | True | R6 |
| 989 | ALASKA | 2024 | SECSTATE_PARTY_rc | True | R6 |
| 990 | UTAH | 2024 | SECSTATE_CANDIDATE_rc | True | R6 |
| 991 | UTAH | 2024 | SECSTATE_PARTY_rc | True | R6 |
| 992 | NEBRASKA | 2024 | ST_REP_CANDIDATE_rc | True | R7 |
| 993 | NEBRASKA | 2024 | ST_REP_PARTY_rc | True | R7 |
| 994 | ALABAMA | 2024 | ST_REP_CANDIDATE_rc | True | R8 |
| 995 | ALABAMA | 2024 | ST_REP_PARTY_rc | True | R8 |
| 996 | ALABAMA | 2024 | ST_SENATOR_CANDIDATE_rc | True | R8 |
| 997 | ALABAMA | 2024 | ST_SENATOR_PARTY_rc | True | R8 |
| 998 | LOUISIANA | 2024 | ST_REP_CANDIDATE_rc | True | R8 |
| 999 | LOUISIANA | 2024 | ST_REP_PARTY_rc | True | R8 |
| 1000 | LOUISIANA | 2024 | ST_SENATOR_CANDIDATE_rc | True | R8 |
| 1001 | LOUISIANA | 2024 | ST_SENATOR_PARTY_rc | True | R8 |
| 1002 | MARYLAND | 2024 | ST_REP_CANDIDATE_rc | True | R8 |
| 1003 | MARYLAND | 2024 | ST_REP_PARTY_rc | True | R8 |
| 1004 | MARYLAND | 2024 | ST_SENATOR_CANDIDATE_rc | True | R8 |
| 1005 | MARYLAND | 2024 | ST_SENATOR_PARTY_rc | True | R8 |
| 1006 | MISSISSIPPI | 2024 | ST_REP_CANDIDATE_rc | True | R8 |
| 1007 | MISSISSIPPI | 2024 | ST_REP_PARTY_rc | True | R8 |
| 1008 | MISSISSIPPI | 2024 | ST_SENATOR_CANDIDATE_rc | True | R8 |
| 1009 | MISSISSIPPI | 2024 | ST_SENATOR_PARTY_rc | True | R8 |
| 1010 | NEW JERSEY | 2024 | ST_REP_CANDIDATE_rc | True | R8 |
| 1011 | NEW JERSEY | 2024 | ST_REP_PARTY_rc | True | R8 |
| 1012 | NEW JERSEY | 2024 | ST_SENATOR_CANDIDATE_rc | True | R8 |
| 1013 | NEW JERSEY | 2024 | ST_SENATOR_PARTY_rc | True | R8 |
| 1014 | VIRGINIA | 2024 | ST_REP_CANDIDATE_rc | True | R8 |
| 1015 | VIRGINIA | 2024 | ST_REP_PARTY_rc | True | R8 |
| 1016 | VIRGINIA | 2024 | ST_SENATOR_CANDIDATE_rc | True | R8 |
| 1017 | VIRGINIA | 2024 | ST_SENATOR_PARTY_rc | True | R8 |
| 1018 | MICHIGAN | 2024 | ST_SENATOR_CANDIDATE_rc | True | R8 |
| 1019 | MICHIGAN | 2024 | ST_SENATOR_PARTY_rc | True | R8 |
| 1020 | MINNESOTA | 2024 | ST_SENATOR_CANDIDATE_rc | True | R9 |
| 1021 | MINNESOTA | 2024 | ST_SENATOR_PARTY_rc | True | R9 |
| 1022 | DISTRICT OF COLUMBIA | 2024 | ST_REP_CANDIDATE_rc | True | R6 |
| 1023 | DISTRICT OF COLUMBIA | 2024 | ST_REP_PARTY_rc | True | R6 |
| 1024 | DISTRICT OF COLUMBIA | 2024 | ST_SENATOR_CANDIDATE_rc | True | R6 |
| 1025 | DISTRICT OF COLUMBIA | 2024 | ST_SENATOR_PARTY_rc | True | R6 |
| 1026 | DISTRICT OF COLUMBIA | 2024 | SECSTATE_CANDIDATE_rc | True | R6 |
| 1027 | DISTRICT OF COLUMBIA | 2024 | SECSTATE_PARTY_rc | True | R6 |
| 1028 | DISTRICT OF COLUMBIA | 2024 | AG_CANDIDATE_rc | True | R8 |
| 1029 | DISTRICT OF COLUMBIA | 2024 | AG_PARTY_rc | True | R8 |
| 1030 | NEW YORK | 2024 | SECSTATE_CANDIDATE_rc | True | R6 |
| 1031 | NEW YORK | 2024 | SECSTATE_PARTY_rc | True | R6 |
| 1032 | PENNSYLVANIA | 2024 | ST_REP_CANDIDATE_rc | False | R10 |
| 1033 | PENNSYLVANIA | 2024 | ST_REP_PARTY_rc | False | R10 |
| 1034 | OREGON | 2024 | ST_REP_CANDIDATE_rc | True | R11 |
| 1035 | OREGON | 2024 | ST_REP_PARTY_rc | True | R11 |
| 1036 | OREGON | 2024 | ST_SENATOR_CANDIDATE_rc | True | R12 |
| 1037 | OREGON | 2024 | ST_SENATOR_PARTY_rc | True | R12 |

## 5. cross_nominee_party.xlsx

Row 26 was appended with styles copied from row 25:

| state | year | office | office_district | candidate | assigned_party | basis |
|---|---|---|---|---|---|---|
| Pennsylvania | 2024 | State House | Pennsylvania House of Representatives District 32 | Joe McAndrew | Democrat | Below the 1% cross-nomination threshold, so the chamber-year is kept; registered Democrat on a single combined "Democratic / Republican" line (JD decision Nov 27, 2026). |

The office_district choice is explained in decision 7 above.

## 6. VEP_including_ineligible_felons.xlsx (D-10)

How the file works:
- Statewide K = AE/AF: the 2024 rate is a live formula of the numerator (AE, "2024 Total Turnout") and the denominator (AF, VEP plus ineligible felons, a static value).
- The felon add-back lives only in AF. "Felon Add-Back" column J references Statewide!AF, never AE.
- National B11 = SUM(AE3:AE53)/SUM(AF3:AF53). D11 adds the overseas-eligible C11 to the denominator.
- So changing AE3 and AE45 affects exactly K3, K45, B11 and D11. The denominators and felon counts do not change.

The file was written by LibreOffice, and an openpyxl round trip would drop every cached formula value that readxl reads. So the zip XML was edited in place (`scripts/vep_numerators.py`):
- the two numerators were replaced;
- the four dependent cached values were recomputed in Python, in IEEE double (the integer sums are exact), and written with 15 significant digits as LibreOffice writes them;
- formulas were left as they are.
Every XML part is still well-formed. readxl reads the new cached values.

How 2006-2022 store the numerator source: grey fill on the rate cell (theme 2, tint -0.1) marks "highest office votes", and the Sources & Notes sheet explains it (A17). That convention was kept as is. The new **numerator_source** column is Statewide **column AG (33)**, right after the 2024 AE/AF pair: header in AG2 with AF2's style, values in AG3-AG53. It says "state official total ballots cast" for Alabama and Tennessee and "UF Election Lab v0.4 estimate" for the other 49. `select(1:11)` is unaffected: analysisHQ's read, `slice(-n())` and all three `stopifnot` conditions pass in R, giving columns State and 2006 through 2024, 51 rows. Sources & Notes A23 gives both official sources with URLs.

| | Old (UF v0.4) | New | Rate before | Rate after | Change |
|---|---|---|---|---|---|
| Alabama | 2,270,000 | 2,272,911 (AL SoS "Official Total Ballots Cast", total row) | 0.582533888973147 | 0.583280918114469 | +0.0747 pt |
| Tennessee | 3,080,000 | 3,090,161 (TN SoS county-submitted turnout report, "Total Votes Cast") | 0.568991619381554 | 0.570868737512897 | +0.1877 pt |
| National rate (B11) | | | 0.644804648687032 | 0.644858415916643 | +0.0054 pt |
| National incl. overseas (D11) | | | 0.636104551267848 | 0.636157593037219 | +0.0053 pt |

Both figures were read again from the official PDFs in `raw/w2_turnout_writeins/{al,tn}/`: AL total row 2,272,911; TN "Total: ... 3,090,161". MO, MS, OK, PA and TX keep their UF figures. The denominator AF is unchanged (AL 3,896,769; TN 5,413,085).

Cells changed:

| Sheet | Cell | Before | After |
|---|---|---|---|
| Statewide | AE3 | 2270000 | 2272911 |
| Statewide | K3 (cached =AE3/AF3) | 0.582533888973147 | 0.583280918114469 |
| Statewide | AE45 | 3080000 | 3090161 |
| Statewide | K45 (cached =AE45/AF45) | 0.568991619381554 | 0.570868737512897 |
| National | B11 (cached) | 0.644804648687032 | 0.644858415916643 |
| National | D11 (cached) | 0.636104551267848 | 0.636157593037219 |
| Statewide | AG2 |  | numerator_source |
| Sources & Notes | A23 |  | 2024 numerators (Nov 28, 2026; JD decision D-10, Nov 27, 2026): the state's official total ballots cast where it publish... |

AG3-AG53 hold the 51 numerator_source values: 2 official and 49 UF (listed in `diffs/VEP_changes.csv`).

## R read-back of the other lookups (as analysisHQ reads them)

```
== ces_weighting_stage_variables.csv
parse problems: 0 ; rows per year:

2006 2008 2010 2012 2014 2016 2018 2020 2022 2024 
  19   19   19   19   19   19   19   19   19   19 
duplicate Year x Variable: 0 
               Variable Used_in_Target_Strata Used_in_Matching Used_in_Stage1_Weighting Used_in_PostStratification Primary
1             Age Group                 FALSE             TRUE                     TRUE                       TRUE    TRUE
2                   Sex                 FALSE             TRUE                     TRUE                       TRUE    TRUE
3       Hispanic Origin                 FALSE            FALSE                     TRUE                      FALSE    TRUE
4             Education                 FALSE             TRUE                     TRUE                       TRUE    TRUE
5         Family Income                 FALSE            FALSE                    FALSE                      FALSE   FALSE
6     Employment Status                 FALSE            FALSE                    FALSE                      FALSE   FALSE
7      Union Membership                 FALSE            FALSE                    FALSE                      FALSE   FALSE
8        Veteran Status                 FALSE            FALSE                    FALSE                      FALSE   FALSE
9    Residence Duration                 FALSE            FALSE                    FALSE                      FALSE   FALSE
10       Voting Turnout                 FALSE            FALSE                    FALSE                      FALSE   FALSE
11        Voting Method                 FALSE            FALSE                    FALSE                      FALSE   FALSE
12            President                 FALSE            FALSE                    FALSE                       TRUE    TRUE
13          U.S. Senate                 FALSE            FALSE                    FALSE                       TRUE    TRUE
14           U.S. House                 FALSE            FALSE                    FALSE                      FALSE   FALSE
15             Governor                 FALSE            FALSE                    FALSE                       TRUE    TRUE
16     Attorney General                 FALSE            FALSE                    FALSE                      FALSE   FALSE
17   Secretary of State                 FALSE            FALSE                    FALSE                      FALSE   FALSE
18        State Senator                 FALSE            FALSE                    FALSE                      FALSE   FALSE
19 State Representative                 FALSE            FALSE                    FALSE                      FALSE   FALSE

== skip_conditions_final.xlsx (openxlsx::read.xlsx, as AHQ)
rows 1036 ; class Skip? logical ; Year numeric 
                  State Skip?  n
1               ALABAMA  TRUE  4
2                ALASKA  TRUE  2
3  DISTRICT OF COLUMBIA  TRUE 10
4             LOUISIANA  TRUE  4
5              MARYLAND  TRUE  4
6              MICHIGAN  TRUE  2
7             MINNESOTA  TRUE  2
8           MISSISSIPPI  TRUE  4
9              NEBRASKA  TRUE  4
10           NEW JERSEY  TRUE  4
11             NEW YORK  TRUE  6
12               OREGON  TRUE  4
13         PENNSYLVANIA FALSE  2
14                 UTAH  TRUE  2
15              VERMONT  TRUE  4
16             VIRGINIA  TRUE  4
2024 duplicate State-Year-Race: 0 

== cross_nominee_party.xlsx
          state year      office                                    office_district      candidate assigned_party
23 Pennsylvania 2020 State House Pennsylvania House of Representatives District 122  Doyle Heffley     Republican
24 Pennsylvania 2020 State House   Pennsylvania House of Representatives District 7 Mark Longietti       Democrat
25 Pennsylvania 2024 State House  Pennsylvania House of Representatives District 32   Joe McAndrew       Democrat

== CES_Reported_Errors.xlsx
  Year               Race RMSE
1 2022        U.S. Senate 2.42
2 2022           Governor 2.74
3 2022   Attorney General 3.14
4 2022 Secretary of State 4.43
5 2024          President 2.05
6 2024        U.S. Senate 1.97
7 2024           Governor 3.06
8 2024   Attorney General 3.67
9 2024 Secretary of State 3.15

== VEP_including_ineligible_felons.xlsx (as AHQ)
statewide stopifnot passed; columns: State | 2006 | 2008 | 2010 | 2012 | 2014 | 2016 | 2018 | 2020 | 2022 | 2024 
      State              2022              2024
1   ALABAMA 0.369352992224868 0.583280918114469
2 TENNESSEE 0.330542984211295 0.570868737512897
   Year              Rate Overseas Eligible Rate incl. Overseas Eligible
1  2006 0.414623520243290           4417527            0.405926933012940
2  2008 0.626433899163336           4972217            0.612046088273086
3  2010 0.421461275166715           4972217            0.411963493038862
4  2012 0.589487860548799           5127418            0.576099991553271
5  2014 0.369362402786277           5345814            0.360794632110314
6  2016 0.604597751659065           4739596            0.592353627160938
7  2018 0.504770729765420           4971025            0.494310966041099
8  2020 0.666184922456773           4971025            0.652654391101516
9  2022 0.464851379277306           4400000            0.456516759313418
10 2024 0.644858415916643           3325217            0.636157593037219
ncol(Statewide) 33 ; last column name: numerator_source 

    UF Election Lab v0.4 estimate state official total ballots cast                              <NA> 
                               49                                 2                                 1 
```

## Left undone or uncertain

- **analysisHQ has not been run.** Nothing here went through the full pipeline, and the 2024 state-legislative returns file does not exist yet. So `check_cross_nominee_rule()` has not been run against the new skip and assignment rows. See decisions 7 and 8 above (OR D+R rows, the McAndrew strings).
- **CPS side of sheet "24"** is a copy of 2022's. CPS 2024 codes are unchecked (no extract).
- **Stage-variable flags and OR shares** are taken from the drafts as written. I verified the RMSEs, the AL/TN numerators, the NY/VT/PA shares and the PA margin myself.
- **Unchanged decisions doc:** `decisions_2024.md` line 25 still shows the PA margin as 5.55. The rule definition gives 6.05.
- **Pre-existing issues seen but left alone:** the "candidate hold" typo in 10 existing "Not excluded" Reasons; the mojibake in sheet "22" K66 (fixed only on "24"); the VEP header sentence in A1 that mentions only grey cells.
- **Other sessions' edits:** the working tree also has uncommitted edits by other agents to analysisHQ.Rmd, utilities/*.R, data/README.md and sensitivity_analyses/. I did not make or touch them.
