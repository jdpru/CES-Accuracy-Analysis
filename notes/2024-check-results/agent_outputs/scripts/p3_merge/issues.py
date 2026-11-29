# Issue definitions for the phase-3 merge (p3_merge).
# Each issue: id, section, final_severity, fix_type, check_ids, year, state, office, district,
# title, evidence_summary, verification, rule_applied, decision_needed, proposed_action, related
# Sections: blocker, decision, auto-resolved, pre-2024, not-checkable, fyi
I = []
def add(**k):
    base = dict(issue_id='', section='', final_severity='', fix_type='', check_ids='', year='2024',
                state='', office='', district='', title='', evidence_summary='', verification='',
                rule_applied='', decision_needed='', proposed_action='', related='')
    base.update(k); I.append(base)

# ---------------- BLOCKERS (2024) ----------------
add(issue_id='B-01', section='blocker', final_severity='blocker', fix_type='mechanical (rule 20)', check_ids='F1; A3; A4',
    state='(all)', office='ces_weighting_stage_variables.csv',
    title='Stage-classification CSV has no 2024 rows',
    evidence_summary='CSV has 19 variables x 9 years (2006-2022), 0 rows for 2024. determine_variable_metadata (AU L1235-1251) stops "Expected exactly one stage-classification row"; AHQ L1984-1999 stops on unmatched Year x Variable. Guide p.17: President in post-stratification (2020 and 2024 vote) -> Primary; Governor and Senate in the state-level adjustment -> Primary; turnout in no 2024 stage -> Voting Turnout Secondary (was Primary in 2022).',
    verification='CONFIRMED', rule_applied='rule 20',
    proposed_action='Insert the 19 drafted 2024 rows (proposed_rows/ces_weighting_stage_variables_2024.csv) after each variable\'s 2022 row. Residence Duration note corrected: the item exists (CC24_368).')
add(issue_id='B-02', section='blocker', final_severity='blocker', fix_type='mechanical (rules 2, 3)', check_ids='A9; F2',
    state='(all)', office='CODEBOOK.xlsm sheet "24"',
    title='No CODEBOOK sheet "24"; President codes moved (CC24_410)',
    evidence_summary='read_excel errors without sheet "24". CC24_410: 1 Harris 23,527; 2 Trump 18,501; 3 RFK Jr. 194; 4 Stein 376; 5 West 92; 6 Oliver 288; 8 Other 574; 9 Did not vote 260; no Not-sure code. Reusing CODEBOOK 20 rows turns West and Oliver into NA (wrongly out of the denominator) and leaves codes 3, 8, 9 unlisted, which stops recode_party_and_candidate_votes. Other item code sets unchanged except dropped slots (SenCand4, HouseCand6-8). AG/SoS must have CANDIDATE rows or they drop out of most_specific (AHQ L2058-2085). SENATOR_* must map to CC24_411 only.',
    verification='CONFIRMED-with-correction', rule_applied='rules 2, 3, 12',
    proposed_action='Add sheet "24" from proposed_rows/codebook24_vote_rows.csv (149 rows); copy the demographic blocks from sheet 22 with CC22_ -> CC24_.')
add(issue_id='B-03', section='blocker', final_severity='blocker', fix_type='mechanical', check_ids='A7; A8',
    state='(all)', office='VOTERES_rc (residence duration)',
    title='Residence item is CC24_368, not CC24_361b',
    evidence_summary='CC24_368 "How long have you lived at your present address?" (guide2024.txt:2358-2360), codes 1-6 identical to CC22_361; 55 missing among post-wave (0.11%). CC24_361b is party registration (codes 1-5); using it as the mother variable would silently recode party codes as residence categories. CC24_368 does not appear in the questionnaire text, so its wording rests on the guide only. The catalog note "residence item probably dropped" is refuted.',
    verification='CONFIRMED', rule_applied='rule 20',
    proposed_action='Mother.variable of VOTERES_rc = CC24_368 (draft codebook row 138); CC24_368 in CES_24_subset_vars.')
add(issue_id='B-04', section='blocker', final_severity='blocker', fix_type='mechanical', check_ids='A7',
    state='(all)', office='CES_24_subset_vars (AHQ:412 analogue)',
    title='9 names in the 2022 subset list do not exist in 2024',
    evidence_summary='CC22_ -> CC24_ rename gives 9 absent names (not 15): CC24_361, SenCand4Name_post, SenCand4Party_post, HouseCand6/7/8Name_post, HouseCand6/7/8Party_post. Subsetting a missing column stops the run (tested with repo renv dplyr/tibble). Proposed 73-name list: all exist, no duplicates.',
    verification='CONFIRMED-with-correction', rule_applied='',
    proposed_action='Use the 73-name CES_24_subset_vars list in out/p1_1_vars/summary.txt (adds cdid119/cdid119_post, CC24_368, CC24_410; drops the 9).')
add(issue_id='B-05', section='blocker', final_severity='blocker', fix_type='mechanical (rule 1)', check_ids='F2; A7',
    state='(all)', office='noncitizen filter (ces_citizenship_var)',
    title='No "24" entry in ces_citizenship_var: noncitizens kept silently',
    evidence_summary='Filter loops over names(ces_citizenship_var) (AHQ L471-475); without "24" it is skipped with no error. immstat == 2 for 786 of 60,000; 476 post-wave (2.30% of post-wave commonpostweight); 475 of them also cit1 == 2.',
    verification='CONFIRMED', rule_applied='rule 1',
    proposed_action='Add "24" = "immstat".')
add(issue_id='B-06', section='blocker', final_severity='blocker', fix_type='mechanical (CPS extract needs input)', check_ids='F2; A8; A10',
    state='(all)', office='analysisHQ year-keyed wiring',
    title='Year-keyed lists in analysisHQ have no 2024 entries',
    evidence_summary='No 2024 entry in pre_post_location_vars (data_structures.R L1-39), yearly_ces_wt_vars (AHQ L1704-1713), CES_24_raw read (L45-56), update_list_all_years (L533-545), update_ces_rc_datasets (L578-581), age/region/CDID/POST_STATE/clean_NAs blocks (L626-750), add_weights_to_df (L1553-1561, L1684-1692), run_weighting year vectors (L1511, L1682), discrepancy years (L1643), CPS loops seq(2006, 2022) and cps_sample_2024 (L255, L352, L509), year_mapping (L622). Each errors or omits 2024. Not every location was re-checked by the verifier.',
    verification='CONFIRMED', rule_applied='rules 4, 5',
    proposed_action='Add 2024 to each list: pre_post_location_vars "2024" = inputstate/inputstate_post; yearly_ces_wt_vars "2024" = c("commonpostweight","anesrake_weight_full","anesrake_weight_restricted"); CDID_post_rc = normalize_cd(cdid119_post). CPS 2024 extract must be supplied (N-03).',
    related='N-03')
add(issue_id='B-07', section='blocker', final_severity='blocker', fix_type='mechanical', check_ids='F2',
    state='(all)', office='figuresHQ / additionalFiguresHQ',
    title='Hard-coded year filters in the figures notebooks drop 2024 silently',
    evidence_summary="most_specific['Year'].between(2008, 2022) in figuresHQ cells 31, 33, 35 and additionalFiguresHQ cells 11, 13, 15, 17; analysis_years = range(2008, 2023, 2) with isin() in figuresHQ cell 56 and additionalFiguresHQ cells 55, 62, 64; paired_years/used_years column lists in figuresHQ cells 31 and 33; years and stage lists in cell 19; hard-coded sample rows in cells 21 and 54. The President year lists (cells 15, 24; additional 7, 9, 44) only choose 'n/a' vs '-' for empty cells and drop nothing.",
    verification='CONFIRMED-with-correction', rule_applied='',
    proposed_action='Extend every filter and list to 2024, or derive them from most_specific. Add (2024, "Target strata") to undocumented_stage_years (cell 19) and 2024 to the guide_only_patterns "Presidential vote, current election" row.')
add(issue_id='B-08', section='blocker', final_severity='blocker', fix_type='mechanical (rule 8)', check_ids='E15; F1',
    state='MAINE; VERMONT', office='US Senate', district='statewide',
    title='ME and VT Senate need nominee-override and modal-exception rows',
    evidence_summary='ME: King (I) 427,570 (52.07%), Kouzounas (R) 284,434 (34.64%), Costello (D) 88,875 (10.82%). VT: Sanders (I) 229,429 (63.16%), Malloy (R) 116,512 (32.07%), no Democrat. Without rows the candidate path benchmarks the independent and the party path benchmarks Other (2012/2018 practice forces Republican). Override strings must be the names after fix_suffix_position + humaniformat::format_reverse (AHQ:1331-1334): "DEMI KOUZOUNAS", "GERALD MALLOY" (run in R); "KOUZOUNAS, DEMI" would fail validate_candidate_benchmark_overrides and stop. CES: Kouzounas shown as "Demitroula Kouzounas" (R-only pool, Jaro 0.183); Malloy exact.',
    verification='CONFIRMED-with-correction', rule_applied='rule 8',
    proposed_action='proposed_rows/overrides_and_modal_exceptions_2024.csv (2 override rows, 2 modal rows). The paper count of major-party-nominee contests goes from 8 to 10.')
add(issue_id='B-09', section='blocker', final_severity='blocker', fix_type='mechanical (rule 11)', check_ids='E5; F2',
    state='(all)', office='President', district='nationwide',
    title='MEDSL President party_simplified uses DEMOCRAT/REPUBLICAN/LIBERTARIAN; AL WRITE-IN is NA',
    evidence_summary='party_simplified values: DEMOCRAT 51, REPUBLICAN 51, LIBERTARIAN 47, NA 1. Appended as is, assign_president_candidate_numbers and collapse_fusion_lines find no DEM/REP, so every row becomes "Other Candidates" (silent). AL WRITE-IN 8,738 (record 4294) has NA party_simplified: collapse_fusion_lines drops it from OTHER while it stays in totalvotes. Recode on party_simplified, not party_detailed (6 write-in rows carry DEMOCRATIC/REPUBLICAN in party_detailed, e.g. MD SHARON E HARRIS).',
    verification='CONFIRMED', rule_applied='rule 11; inventory section 4',
    proposed_action='Recode DEMOCRAT->DEM, REPUBLICAN->REP, everything else (including NA) -> OTHER; assert no NA.')
add(issue_id='B-10', section='blocker', final_severity='blocker', fix_type='mechanical (rule 7)', check_ids='E1; F2',
    state='VERMONT', office='President', district='nationwide',
    title='VT President "SPOILED" 268 passes the non-vote filter',
    evidence_summary='US_president_state_medsl.csv record 4744 SPOILED 268 (0.07% of 372,885). drop_president_nonvotes drops only the exact strings in president_nonvote_rows; the leftover regex BLANK VOTE|UNDER ?VOTE|OVER ?VOTE|VOID misses it. Full scan: it is the only 2024 President non-vote string that escapes.',
    verification='CONFIRMED', rule_applied='rule 7',
    proposed_action='Drop the row at build; add "SPOILED" to president_nonvote_rows and SPOIL to the leftover regex.')
add(issue_id='B-11', section='blocker', final_severity='blocker', fix_type='mechanical (rule 7)', check_ids='E7',
    state='RHODE ISLAND', office='President', district='nationwide',
    title='RI President: Wells is 359, MEDSL has 59',
    evidence_summary='MEDSL record 4694 WELLS, ROBERT 59; FEC 359; RI official Summary Results Report (legislature/RI/RI_legislature_district_sos.pdf p.2): Robert "Robby" Wells 359, Total Votes Cast 513,386 = FEC. Phase 1 called it undecidable; the official report is in the collection.',
    verification='CONFIRMED-with-correction', rule_applied='rule 7',
    proposed_action='Set Wells candidatevotes = 359 (OTHER share +0.06 pt).')
add(issue_id='B-12', section='blocker', final_severity='blocker', fix_type='mechanical (rule 7)', check_ids='E1; E7',
    state='NEW YORK', office='President', district='nationwide',
    title='NY President SCATTERING 100 double-counts five itemized write-ins',
    evidence_summary='MEDSL lists five minor write-ins totalling 100 and also SCATTERING = 100 (record 4639); FEC scattered = 100. After non-vote rows are dropped the only NY residual vs FEC is +105 (this 100 plus Stein 46,703 vs 46,698).',
    verification='CONFIRMED', rule_applied='rule 7',
    proposed_action='Drop the NY SCATTERING row (or the five itemized rows). Effect about 0.001% of the NY total.')
add(issue_id='B-13', section='blocker', final_severity='blocker', fix_type='mechanical', check_ids='FMT',
    state='(all)', office='President', district='nationwide',
    title='MEDSL President has no district column',
    evidence_summary='drop_president_nonvotes groups by district; calculate_cand_num_proportions selects it; get_top_candidate filters District == district. Read alone, a missing district stops the run; appended with NA, President 2024 silently gets no candidate benchmark. state_abs, stage, special, incumbent, source and writein are never referenced (cosmetic parity only).',
    verification='CONFIRMED-with-correction', rule_applied='inventory section 4',
    proposed_action='Add district = "nationwide" and append the 2024 rows to the President_Returns_2008_2020.xlsx path (renamed 2008_2024).')
add(issue_id='B-14', section='blocker', final_severity='blocker', fix_type='mechanical', check_ids='E1; E5; FMT; E7',
    state='(all)', office='US Senate', district='statewide',
    title='Build 2024 Senate from US_Senate_Returns_2024.xlsx, not raw MEDSL',
    evidence_summary='Raw MEDSL Senate keeps 8 non-vote rows the Senate path would sum (ME UNDERVOTES 21,375; MA 99,601; NY UNDERVOTES 365,232 and VOID 4,895; VT SPOILED 296 and UNDERVOTES 9,336; WY OVERVOTES 101 and UNDERVOTES 6,860), codes DEMOCRAT/REPUBLICAN (every candidate would be OTHER), and has no concurrent_special. The xlsx has the repo 16 columns, DEM/REP/OTHER, real booleans, correct CA/NE concurrent flags, no non-vote rows, 33 states = the CES Senate states; NY D/WF and R/CRV split lines merge correctly. AHQ:126 reads US_Senate_Returns_2006_2022.xlsx by name, so neither 2024 file is read today. The xlsx is undocumented (created 2026-10-31, same session as the Governor file).',
    verification='CONFIRMED-with-correction', rule_applied='rule 7; rule 12',
    proposed_action='Append the xlsx rows to the Senate file AHQ reads; document its provenance in notes/. Open items: AZ/WA unofficial rows and AZ Wikipedia scattered (D-09); PA write-ins (D-08).',
    related='D-08; D-09')
add(issue_id='B-15', section='blocker', final_severity='blocker', fix_type='mechanical (rule 7)', check_ids='E1',
    state='DC; HI; ID; ME; MA; NH; NY; VT; WY', office='US House',
    title='68 House non-vote rows in 45 districts would enter the denominator',
    evidence_summary='No House non-vote filter exists (recalculate_total_votes sums every row). MEDSL has 69 such rows; 68 are here and ME-2 EXHAUSTED BALLOTS is B-18. Rows: BLANK x27 (NY 26, ME-1), VOID x14 (NY), BLANKS x9 (MA), OVER VOTES x9 and UNDER VOTES x6 (DC, ID, NH, WY), BLANK VOTES x3 (HI x2, VT), Winner-share effect of keeping them, from -1.52 pt (NH-1 Pappas) to -26.88 pt (MA-4 Auchincloss 70.30% vs 97.19%); MA-3, MA-5, MA-6 -22.7 to -24.6 pt. "ERIC BLANKENBURG" (NC-4) shows that any filter must match whole strings. MEDSL 2016-2022 carries the same row types, so the repo House file was presumably cleaned the same way.',
    verification='CONFIRMED', rule_applied='rule 7',
    proposed_action='Drop the rows listed in proposed_rows/returns_fixes_2024.csv (whole-string match: BLANK, BLANKS, BLANK VOTES, VOID, OVER VOTES, UNDER VOTES, EXHAUSTED BALLOTS). Optional guard: a whole-string non-vote stop in the House and Senate paths.')
add(issue_id='B-16', section='blocker', final_severity='blocker', fix_type='mechanical (rules 9, 11)', check_ids='B6; E5; E6',
    state='VERMONT; MINNESOTA; NORTH DAKOTA', office='US House',
    title='MEDSL House has no party_simplified; an exact-match map drops Coester, 5 MN DFL and ND Dem-NPL to OTHER',
    evidence_summary='The 2024 builder has to create party_simplified from MEDSL "party". An exact-match map (DEMOCRAT->DEM, REPUBLICAN->REP, else OTHER) codes VT-AL Mark Coester "REPUBLICAN, LIBERTARIAN" (line 33696, 104,451, fusion_ticket TRUE) OTHER: VT REP House share 0 instead of 29.79% (104,451/350,616). Same failure for 5 MN DEMOCRATIC-FARMER-LABOR rows (Bohman 33068, Morrison 33074, Hendricks 33083, Peters 33086, Schultz 33089; 844,123 votes) and ND DEMOCRATIC-NONPARTISAN LEAGUE Hammer (33420): ND DEM share 0 instead of 30.36%. CES shows Coester "Republican" (all 115 VT post respondents) and the MN/ND nominees "Democratic". 2006-2022 file maps DFL->DEM (4 rows) and DNL->DEM (8). clean_party_names is CES-side and is not the cause. Write-ins labelled DEMOCRAT (AZ-2 Alexander 22, CO-1 Norris 88) should be OTHER.',
    verification='CONFIRMED-with-correction', rule_applied='rules 9, 11',
    proposed_action='Map DEMOCRAT, DEMOCRATIC-FARMER-LABOR, DEMOCRATIC-NONPARTISAN LEAGUE -> DEM; REPUBLICAN and "REPUBLICAN, LIBERTARIAN" -> REP; write-ins and all else -> OTHER; keep party_detailed. Assert every label containing DEMOCRAT or REPUBLICAN is mapped or listed by hand.')
add(issue_id='B-17', section='blocker', final_severity='blocker', fix_type='mechanical (rule 9)', check_ids='E2; E19',
    state='CONNECTICUT; NEW YORK', office='US House', district='CT-1; CT-3; CT-5; NY-5',
    title='Four MEDSL House fusion lines carry a party name instead of the candidate',
    evidence_summary='CT-1 line 32663 "WORKING FAMILIES" 10,861 = Larson (CT SOV CD1): Larson 59.85% as aggregated, 63.13% with the line. CT-5 line 32680 "WORKING FAMILIES" 8,931 = Hayes: 50.75% -> 53.40%. CT House DEM 57.69 -> 58.85 with both. CT-3 line 32668 "INDEPENDENT" 5,018 = Massey (R): 39.55 -> 41.08; CT REP 40.14 -> 40.43. NY-5 line 33256 "CONSERVATIVE"/COMMON SENSE 5,840 = Paul King (NY SBOE p.16): 23.25 -> 25.65 (24.46 -> 26.98 once BLANK is dropped); NY REP 42.34 -> 42.41. A full scan found no other party-only or blank-name House line. (hits.csv figures 61.88/65.28 and 52.13/54.85 dropped the line from the denominator; the verifier figures are used.)',
    verification='CONFIRMED-with-correction', rule_applied='rule 9',
    proposed_action='Put the endorsed candidate\'s exact major-line string on each row (JOHN B. LARSON, MICHAEL MASSEY, JAHANA HAYES, PAUL KING); keep the party line.')
add(issue_id='B-18', section='blocker', final_severity='blocker', fix_type='needs input (round-1 counts); EXHAUSTED drop mechanical', check_ids='E1; E10',
    state='MAINE', office='US House', district='2',
    title='ME-2: EXHAUSTED BALLOTS row in the denominator; counts are probably final-round',
    evidence_summary='MEDSL lines 32950-32952: Golden 197,151, Theriault 194,445, EXHAUSTED BALLOTS 11,340, no write-in row. Golden 48.93% with the exhausted row, 50.35% without. MEDSL 2022 ME-2 mixes final-round finalist counts with the eliminated candidate\'s round-1 count (Golden 165,136 vs round-1 153,074 in the repo file), so 2024 MEDSL is probably final-round too. With two ballot candidates, round 1 differs only by transferred write-ins (2022 write-ins 393), so the share should move well under 0.1 pt once the exhausted row is dropped. No ME House source is in the collection.',
    verification='CONFIRMED', rule_applied='rules 7, 13',
    proposed_action='Drop the EXHAUSTED row now; replace ME-2 with the Maine SoS round-1 counts (including write-ins) when obtained.',
    related='N-02')
add(issue_id='B-19', section='blocker', final_severity='blocker', fix_type='mechanical', check_ids='FMT',
    state='(all)', office='US House',
    title='MEDSL House is not in the repo House schema',
    evidence_summary='Missing state_abs, Incumbent/incumbent, party_detailed, party_simplified, cand_num, concurrent_special, notes, source; extra state_po, state_cen, state_ic, runoff, party, mode, unofficial, version, fusion_ticket; flags are text. District integer with at-large 0 (normalize_cd maps 0 -> 1). 436 contests incl. DC. Names are FIRST LAST (2022 file mostly LAST, FIRST), so any crosswalk or override must use the exact 2024 strings.',
    verification='UNVERIFIED', rule_applied='inventory section 4',
    proposed_action='Rename party -> party_detailed, create party_simplified (B-16), add the missing columns (cand_num NA, concurrent_special NA as in 2008-2022, source = MEDSL DOI V15), write logical flags.')
add(issue_id='B-20', section='blocker', final_severity='blocker', fix_type='mechanical (rule 14; 2010 precedent)', check_ids='B8; B9; E17; F1',
    state='NEBRASKA', office='State Senator',
    title='NE unicameral legislature routed to the State Senate item; needs a skip row',
    evidence_summary='CC24_415c is shown in NE: 266 answers (D 100, R 108, Other 13, did not vote 11, no race 34); 221 substantive; 95.1% weighted chose a party absent from a nonpartisan chamber. Every NE senator is Other in the returns, so the benchmark is 100% Other and the Other error would be about -94 pt. The "keep" practice of 2012-2022 is not a precedent: NE never reached the analysis in those years (CES routed NE to the lower-chamber item, which "Unicameral, no election" rows skip). 2010, the one earlier year NE answered the senate item, was skipped. Phase-1 agents asked this as a decision; the verifiers showed the only precedent is the 2010 skip.',
    verification='CONFIRMED-with-correction', rule_applied='rule 14 (CES artifact); 2010 skip precedent',
    proposed_action='Skip rows NEBRASKA 2024 ST_SENATOR_CANDIDATE_rc / ST_SENATOR_PARTY_rc "Unicameral, non partisan -> bad data".')
add(issue_id='B-21', section='blocker', final_severity='blocker', fix_type='mechanical (catalog section 3 precedent)', check_ids='E3; E2; D2',
    state='NEW YORK', office='State Senator',
    title='NY State Senate skip (fusion, Felder D+R)',
    evidence_summary='Precedent: NY ST_SENATOR skipped 2008-2022. 2024: Felder SD22 DEM/REP/CON 74,999 (NY SBOE txt:1188-1190). Move 1.008 pt if all his votes move, 0.71 pt if only the REP/CON lines move. 2,276 substantive CES answers. The O\'Reilly name variant (SD10, CSP line 393) is moot once skipped.',
    verification='CONFIRMED-with-correction', rule_applied='catalog section 3 (NY senate precedent); rule 10',
    proposed_action='Skip rows NEW YORK 2024 ST_SENATOR_CANDIDATE_rc / _PARTY_rc with the NY audit wording.', related='D-01')
add(issue_id='B-22', section='blocker', final_severity='blocker', fix_type='needs JD (D-01)', check_ids='E3',
    state='NEW YORK', office='State Representative',
    title='NY Assembly skip, if rule 10 is read as the maximum move',
    evidence_summary='Yeger AD41 DEM/REP/CON 37,348 and Williams AD59 DEM/REP/CON 41,030 (NY SBOE txt:2499-2501, 2773-2775); 78,378 of 7,260,531 Assembly votes. D share 57.89 (cross-filers D) vs 56.81 (R or Other): move 1.080 pt. If only the REP/CON line votes move: 0.41 pt. 2,255 substantive CES answers. NY Assembly was skipped in every year with a D+R candidate (2006, 2008, 2012, 2014, 2016) and kept only when there was none (2010, 2018-2022).',
    verification='CONFIRMED-with-correction', rule_applied='rule 10 (reading open)',
    decision_needed='See D-01.',
    proposed_action='If D-01 = maximum reading: skip rows NEW YORK 2024 ST_REP_CANDIDATE_rc / _PARTY_rc with the NY audit wording (required). If line-split reading: no skip; build the Assembly with one row per party line.', related='D-01')
add(issue_id='B-23', section='blocker', final_severity='blocker', fix_type='mechanical (rule 10)', check_ids='E3',
    state='VERMONT', office='State Representative; State Senator',
    title='VT legislature both chambers: D+R cross-filers move the share 6.6 / 6.0 pt',
    evidence_summary='House: 10 "Republican/Democratic" candidates, 30,014 of 454,994 votes = 6.60%; D share 63.6 (counted D) vs 57.0 (R or Other). Senate: Brock, Norris (Franklin), Westman (Lamoille), 39,892 of 662,047 = 6.03%; 60.8 vs 54.8. Modal party D in every scenario. (Phase-1 4.76%/5.30% came from a stale parse.) VERMONT has never had a skip row, so these are the first VT rows in the file.',
    verification='CONFIRMED-with-correction', rule_applied='rule 10',
    proposed_action='Skip rows VERMONT 2024 ST_REP_* and ST_SENATOR_* with the cross-filed rule-10 wording (already used verbatim in the skip file).', related='L-01')
add(issue_id='B-24', section='blocker', final_severity='blocker', fix_type='needs input', check_ids='E17',
    state='IOWA', office='State Representative; State Senator',
    title='IA legislative source has no party labels',
    evidence_summary='IA_legislature_county_sos.zip detail.xls (SpreadsheetML): names and votes for 100 House / 25 Senate contests, no party. A party benchmark cannot be built from it.',
    verification='CONFIRMED', rule_applied='rule 11',
    proposed_action='Add party labels from the IA SoS candidate list (or Ballotpedia, recorded as secondary) and record party_source.', related='N-06')
add(issue_id='B-25', section='blocker', final_severity='blocker', fix_type='needs input (transcription)', check_ids='E17',
    state='ARIZONA', office='State Representative; State Senator',
    title='AZ legislative canvass is a scanned PDF',
    evidence_summary='AZ_legislature_district_sos.pdf has no text layer (RICOH scan; text extract 19 bytes). p.11 shows a district TOTAL column and a Pima column, so the MEDSL Pima no-district problem does not apply. House districts elect 2 seats.',
    verification='UNVERIFIED', rule_applied='',
    proposed_action='Transcribe or OCR pp. 7-14; check district totals.', related='N-01')
add(issue_id='B-26', section='blocker', final_severity='blocker', fix_type='mechanical', check_ids='E13',
    state='INDIANA', office='State Representative; State Senator',
    title='IN legislative CSV mixes Precinct and Locality levels',
    evidence_summary='DataEntryLevelName Precinct (7,164 rows) and Locality (233); no county reports both. Precinct-only aggregation loses 23 House and 2 Senate districts (77/23 instead of 100/25). File is byte-identical to statewide/IN/IN_ag_county_sos.csv.',
    verification='CONFIRMED', rule_applied='rule 7',
    proposed_action='Sum both levels when aggregating.')
add(issue_id='B-27', section='blocker', final_severity='blocker', fix_type='mechanical', check_ids='E11',
    state='NEW HAMPSHIRE; MONTANA; ALASKA', office='State Representative',
    title='Legislative recounts must replace, not add to, the canvass',
    evidence_summary='NH: Strafford 4 second "RECOUNT FIGURES" block (6 named candidates plus write-ins) and interleaved RECOUNT columns in Grafton 7, Hillsborough 9/17/18/24, Sullivan 5; a naive parse adds a contest or about 52k write-in votes. MT HD57 recount (Malone 3,785, Rosenzweig 3,802). AK HD28 recount summary (12/9/2024), first-preference counts.',
    verification='CONFIRMED-with-correction', rule_applied='rules 7, 13',
    proposed_action='Use each recount once and drop the superseded figures.')
add(issue_id='B-28', section='blocker', final_severity='blocker', fix_type='mechanical', check_ids='E4',
    state='MAINE; VERMONT; NEVADA', office='State Representative; State Senator',
    title='Non-candidate columns in legislative sources',
    evidence_summary='ME HD8 column "TBD" (5,309 = total ballots); "Total Ballots Cast" in 75 of 125 VT district CSVs; NV XML RaceTopTwo duplicate elements; winner markers in NE/AZ/OR names.',
    verification='CONFIRMED', rule_applied='rule 7',
    proposed_action='Drop TBD/TBC/Total Ballots Cast/Undervotes/Overvotes/Blanks columns; read only Race elements in the NV XML.')

# ---------------- DECISIONS ----------------
add(issue_id='D-01', section='decision', final_severity='decision', fix_type='needs JD', check_ids='E3',
    state='NEW YORK', office='State Representative; State Senator',
    title='Rule 10 reading for NY cross-filers: whole vote or only the R/CON lines?',
    evidence_summary='Assembly: 1.080 pt (78,378 / 7,260,531) if Yeger and Williams\' whole vote moves; 0.41 pt if only their REP+CON line votes move (30,080). Senate: 1.008 pt (Felder 74,999 / 7,438,221) vs 0.71 pt. Rule 10 says "could ... move its share by >=1 pt". make_bp_prop_table puts a D+R candidate entirely in D.',
    verification='CONFIRMED-with-correction', rule_applied='rule 10',
    decision_needed='Which reading of rule 10 applies to candidates on both D and R lines?',
    proposed_action='Recommend the whole-vote (maximum) reading: it matches "could", and NY Assembly precedent (skipped in every year with a D+R candidate). Then NY Assembly is skipped (B-22). NY Senate is skipped either way by precedent (B-21).', related='B-21; B-22')
add(issue_id='D-02', section='decision', final_severity='decision', fix_type='needs JD', check_ids='E3',
    state='PENNSYLVANIA', office='State Representative', district='HD32',
    title='PA HD32 McAndrew "Democratic / Republican": which party_simplified?',
    evidence_summary='One combined row, 31,207 votes = 0.495 pt of 6,309,792; PA House R 52.65 / D 46.60, so the compared party cannot change. Rule 10 keeps the chamber (<1 pt). The CES shows no state-leg names, so rule 11 cannot settle the coding. Precedent varies: VT 2020-22 coded such candidates R; OR 2022 5 R (House) / 1 D (Senate); VT 2006/08/14 mixed. Under the pipeline\'s PrimaryParty rule a candidate with a D row is D (election_return_utilities.R:277-285).',
    verification='PARTLY', rule_applied='rule 10 (keep)',
    decision_needed='Code McAndrew Democrat, Republican or Other?',
    proposed_action='Recommend Democrat, matching the pipeline rule that a candidate with a Democratic line is Democrat. Whether the 7 sub-1-pt NY/CT skips of 2006-2018 should stand (and so whether PA 2024 should be skipped for consistency) is L-04.', related='L-04')
add(issue_id='D-03', section='decision', final_severity='decision', fix_type='needs JD', check_ids='E17; E12',
    state='OKLAHOMA', office='State Representative; State Senator',
    title='OK legislature: votes exist for fewer than half the seats',
    evidence_summary='House 32 of 101 seats have votes (69 canceled, 31.7%); Senate 11 regular contests of 24 seats (13 canceled, 45.8%), plus the SD46 unexpired special. Precedent: OK House had 48, 55, 36, 34, 36, 73, 101, 40, 33 contests in 2006-2022 (6 of 9 years <50%) and was never skipped; HI 2018 (63% NA) kept.',
    verification='CONFIRMED-with-correction', rule_applied='rule 14',
    decision_needed='Keep OK 2024 (with NA rows for canceled seats) or skip it under E17?',
    proposed_action='Recommend keep and disclose (precedent in 6 of 9 earlier years). Conditional skip rows are drafted in proposed_rows/skip_rows_2024.csv.')
add(issue_id='D-04', section='decision', final_severity='decision', fix_type='needs JD', check_ids='E17',
    state='MINNESOTA', office='State Representative',
    title='MN House source: certified major-party workbook or complete "unofficial" text file?',
    evidence_summary='MN_statehouse_precinct_sos.xlsx (certified) has only R, DFL and write-in columns. MN_statehouse_district_sos.txt has all 400 candidate rows incl. FPI/AF/IA/LIB/G but sits on a page labelled "Unofficial Results".',
    verification='UNVERIFIED', rule_applied='rule 7 (minor-party votes belong in the denominator)',
    decision_needed='Which MN House source?',
    proposed_action='Recommend the TXT (rule 7 needs the minor-party votes), with its R/DFL totals checked against the certified workbook and a source note.')
add(issue_id='D-05', section='decision', final_severity='decision', fix_type='needs JD', check_ids='E2; E3',
    state='SOUTH CAROLINA', office='State Representative; State Senator',
    title='SC legislature: party lines are not visible, so rule 10 cannot be tested',
    evidence_summary='SC summary.csv lists each candidate once with one party code prefixed to the name ("REP Wes Climer", "WRK Kiral Mace"). SC 2012 Senate was skipped for D+R cross-filing (2.26 pt).',
    verification='UNVERIFIED', rule_applied='rules 9, 10',
    decision_needed='Accept one label per candidate, or obtain per-party-line SC results and run the rule-10 test first?',
    proposed_action='Recommend obtaining line-level results (SC has a skipped D+R precedent); until then accept and disclose.', related='N-07')
add(issue_id='D-06', section='decision', final_severity='decision', fix_type='needs JD', check_ids='E3',
    state='OREGON', office='State Representative; State Senator',
    title='OR legislature: the Blue Book shows one party letter, hiding cross-nominations',
    evidence_summary='2024 source prints a single party letter per candidate. OR 2022 had D+R cross-nominated candidates holding 5.96 pt (House) and 4.73 pt (Senate) of chamber votes, both above rule 10\'s 1 pt.',
    verification='CONFIRMED', rule_applied='rule 10',
    decision_needed='Obtain the OR SoS abstract with all nominating parties and rerun rule 10, or accept the Blue Book coding?',
    proposed_action='Recommend obtaining the abstract: the 2022 shares suggest the 2024 test may well exceed 1 pt.', related='N-07; L-02')
add(issue_id='D-07', section='decision', final_severity='decision', fix_type='needs JD', check_ids='E4',
    state='OHIO; WEST VIRGINIA; UTAH', office='State Representative',
    title='Legislative candidates printed with no party',
    evidence_summary='OH HD97 Scott Wilson (12,120; other HD97 candidates carry parties), WV HD50 Bowman, UT Patrick Belmont (Cache county report). Coding Wilson Other vs a major party changes the HD97 contest.',
    verification='UNVERIFIED', rule_applied='',
    decision_needed='Source their parties from SoS candidate lists, or code them Other as printed?',
    proposed_action='Recommend sourcing from the SoS candidate lists (party_source = manual); default Other if not found.')
add(issue_id='D-08', section='decision', final_severity='decision', fix_type='needs JD', check_ids='E7',
    state='PENNSYLVANIA; ARIZONA; MONTANA', office='President; US Senate',
    title='Add FEC write-in totals that MEDSL and the Senate file lack?',
    evidence_summary='President: PA MEDSL has no write-ins; FEC scattered 24,526 (MEDSL total 7,034,206 vs FEC 7,058,732, -0.347%). AZ: FEC write-ins 842 (Ayyadurai 77, De la Cruz 689, Skousen 53, scattered 23; -0.025%). MT: 27. Senate: the PA rows in US_Senate_Returns_2024.xlsx have no write-in row (total 6,963,137), and neither does the PA SoS county file; 2006-2022 PA Senate had SCATTERED in 5 of 6 years (FEC-sourced). The FEC 2024 Senate file is not in the collection.',
    verification='CONFIRMED', rule_applied='rule 7',
    decision_needed='Add second-source (FEC) write-in rows where the primary source omits them?',
    proposed_action='Recommend yes (rule 7 counts write-ins and scattering in the denominator): add PA 24,526, AZ 842 and MT 27 to President; add PA Senate scattered once the FEC Senate file is obtained.', related='N-05')
add(issue_id='D-09', section='decision', final_severity='decision', fix_type='needs JD', check_ids='E18; E7',
    state='ARIZONA; WASHINGTON', office='US Senate', district='statewide',
    title='AZ and WA Senate rows flagged unofficial; AZ scattered row from Wikipedia',
    evidence_summary='MEDSL marks the AZ regular (3 rows) and WA (3 rows) unofficial = TRUE; the 2024 xlsx copies the same numbers (source = MEDSL DOI). The xlsx adds AZ SCATTERED 850 cited to Wikipedia (plausible size: AZ President write-ins in FEC total 842; 0.025% of the AZ total). No AZ or WA certified Senate canvass is in the collection. The CA and NE specials, also flagged, are dropped by rule 12.',
    verification='CONFIRMED', rule_applied='rule 7',
    decision_needed='Accept the MEDSL-unofficial AZ/WA figures and the Wikipedia scattered row, or require certified canvasses?',
    proposed_action='Recommend obtaining the AZ and WA certified canvasses and replacing the rows; if not available, keep and disclose (shares move <0.03 pt).', related='N-05')
add(issue_id='D-10', section='decision', final_severity='decision', fix_type='needs JD', check_ids='G1',
    year='2024', state='AL; MS; MO; OK; PA; TN; TX', office='Turnout (VEP incl. felons)',
    title='Turnout numerators: keep 7 rounded UF estimates or use presidential votes?',
    evidence_summary='VEP file Statewide AE: AL 2,270,000 (+0.217% vs FEC 2,265,090; rate -0.126 pt if replaced), MS 1,250,000 (+1.791%; -0.988 pt), MO 3,000,000 (+0.156%; -0.099), OK 1,575,000 (+0.564%; -0.295), PA 7,075,000 (+0.230% vs FEC 7,058,732; -0.164), TN 3,080,000 (+0.524%; -0.297), TX 11,400,000 (+0.099%; -0.055). National rate 0.64480 -> 0.64446 (-0.035 pt) if all 7 are replaced. Unrounded states run +0.21% to +2.84% above presidential votes (median +1.04%). Precedent: 2016-2022 kept UF rounded estimates as published (e.g. 2020 AL 2,325,000); presidential votes were used only where UF gave no total (2012 AL, MS, MO, OK, PA, TX). The file has no flag column.',
    verification='CONFIRMED', rule_applied='',
    decision_needed='Keep the UF estimates, replace them, or keep and footnote?',
    proposed_action='Recommend keep and footnote (2016-2022 precedent); add a numerator_source column.')
add(issue_id='D-11', section='decision', final_severity='decision', fix_type='needs JD', check_ids='E6',
    state='(all)', office='all returns files',
    title='Adopt a party_source column for hand-coded party labels?',
    evidence_summary='No 2024 or 2006-2022 file separates source labels from hand fills. 2024 rows that would be manual: Coester (B-16), UT Lyman (write-in), IN Stried, UT Tomeny (UNA), VT Charlestin (DEM/PROG), ND Piepkorn (Dem-NPL), WA Ferguson/Reichert ("Prefers"), Write-Ins rows, MN DFL and ND Dem-NPL House rows.',
    verification='CONFIRMED', rule_applied='',
    decision_needed='Add party_source {returns, manual} plus party_source_note to the 2024 files (and backfill 2006-2022 later)?',
    proposed_action='Recommend adding it for 2024 with a stopifnot on its values, and listing manual rows in Supp. C; backfill with the pre-2024 work.')
add(issue_id='D-12', section='decision', final_severity='decision', fix_type='needs JD (paper text)', check_ids='A2',
    state='(all)', office='CES guide: frame and weighting text',
    title='Supp. F: the 2024 frame and weighting text is the 2020 text with years updated',
    evidence_summary='Guide pp.16-17 match 2020 pp.15-16 sentence by sentence with years advanced (ACS 2019 -> 2023; presidential vote 2016/2020 -> 2020/2024; pool 74,099 -> 78,247) and the CPS advanced by 2 (2018/2020 -> 2020/2022). "YouGov employed a combination of two frames" (only one described), the panel sentence, the moment conditions and the post-stratification sentence are verbatim 2020. The vote-validation paragraph is verbatim 2022 and cites a "politically representative frame" the 2024 guide never describes. The 2022 modeled frame and raking are gone.',
    verification='CONFIRMED', rule_applied='rule 20 (describe what the guide prints)',
    decision_needed='Extend Supp. F item 12 ("two frames") to 2024 and add a new Section F item saying the 2024 text repeats 2020\'s, so the change from 2022 cannot be confirmed?',
    proposed_action='Recommend yes, worded as "the 2020 text with years updated" (not a mechanical copy, since the CPS years moved by 2).')
add(issue_id='D-13', section='decision', final_severity='decision', fix_type='needs JD (paper text)', check_ids='A4',
    state='(all)', office='CES guide: language of administration',
    title='"Administered in English" for 2024',
    evidence_summary='No language statement in guide pp.1-27; no Spanish wording in either questionnaire text; no language variable among the 694 columns. Manuscript App. A l.789 says "administered in English" for all years.',
    verification='CONFIRMED', rule_applied='rule 20',
    decision_needed='Keep the sentence on the strength of the English-only questionnaire, or reword it?',
    proposed_action='Recommend rewording to "questionnaires published in English; the guides do not state the language of administration" (true for every year).')
add(issue_id='D-14', section='decision', final_severity='decision', fix_type='needs JD (paper text)', check_ids='A6',
    state='(all)', office='CES guide: case dispositions',
    title='Table 5 note and Supp. E: what base do the 2024 dispositions cover?',
    evidence_summary='Guide p.10: I 97,072, P 9,768, R 3,006, UH 182,654, NE 4,051 (sum 296,551); RR1 0.332 recomputes (p.12). Completes 97,072 exceed the matching pool of 78,247 (p.16), the reverse of 2020 (60,466 < 74,099) and 2022 (64,957 < 80,233), which is the basis for calling those years "apparently YouGov-only". The guide names no panels in the AAPOR table.',
    verification='CONFIRMED', rule_applied='rule 20',
    decision_needed='How should Table 5\'s note and Supp. E describe the 2024 base?',
    proposed_action='Suggested text: "the 2024 guide does not identify which panels the dispositions cover; its completes (97,072) exceed the matching pool (78,247)". Edit figuresHQ cell 21 NOTE_MAIN and the Supp. E paragraph.')
add(issue_id='D-15', section='decision', final_severity='decision', fix_type='needs JD (paper text)', check_ids='A5',
    state='(all)', office='CES guide: frame timing',
    title='Was the 2023 ACS PUMS released after the Oct. 1 field start?',
    evidence_summary='Frame drawn from "the full 2023 ACS citizen sample" (p.16); field started Oct. 1, 2024 (p.6; file starttime). The PUMS release date is outside knowledge and could not be verified from local files. Matching happens after interviewing (p.16), so a later release is not a contradiction. The 2020 guide has the same structure (2019 ACS, field from Sept. 29, 2020) and the paper does not flag it. CPS 2020/2022 predate the field period, so Supp. F item 15 does not recur.',
    verification='UNVERIFIED', rule_applied='rule 20',
    decision_needed='Add 2024 to a Supp. F timing item?',
    proposed_action='Recommend no new item, for consistency with 2020, unless the release date is checked and shows a problem 2020 lacks.', related='N-15')

# ---------------- AUTO-RESOLVED ----------------
add(issue_id='A-01', section='auto-resolved', final_severity='auto-resolved', fix_type='mechanical (D4 convention)', check_ids='D4; FMT',
    state='IN; MO; MT; NC; ND; WV', office='Governor',
    title='Governor cand_num = 3 for the six CES-listed third candidates',
    evidence_summary='CES GovCand3 = Rainwater (IN), Slantz (MO), Leib (MT), Ross (NC), Coachman (ND), Kolenich (WV); Governor_Returns_2024.xlsx has cand_num NA for them. 2006-2022 convention: 25 rows cand_num 3 plus 3 rows cand_num 4. UT lists no third candidate (no Lyman slot). Cosmetic: OTHER totals are unchanged.',
    verification='CONFIRMED', rule_applied='D4 convention', proposed_action='proposed_rows/governor_cand_num_2024.csv.')
add(issue_id='A-02', section='auto-resolved', final_severity='auto-resolved', fix_type='mechanical (rule 20)', check_ids='A1; F1',
    state='(all)', office='CES_Reported_Errors.xlsx',
    title='Add the 2024 guide RMSEs',
    evidence_summary='Guide p.18 Table 3 (vvweight_post, validated voters): President 2.05, U.S. Senate 1.97, Governor 3.06, State Attorney General 3.67, Secretary of State 3.15 (Figure 1, p.19, rounded). Without rows Table 12 shows "-" for 2024; nothing stops. The guide Senate figure pools CC24_411 and CC24_411b (NE special, 266 respondents), as in 2020.',
    verification='CONFIRMED', rule_applied='rule 20', proposed_action='proposed_rows/ces_reported_errors_2024.csv (5 rows, no trailing spaces; "State Attorney General" -> "Attorney General").')
add(issue_id='A-03', section='auto-resolved', final_severity='auto-resolved', fix_type='mechanical (precedent)', check_ids='E12; B9',
    state='AL; LA; MD; MS; NJ; VA; MI; MN; NE; DC; AK; UT; NY', office='state legislature; SoS; Senate',
    title='Skip rows for offices not up or not elected (0 CES answers)',
    evidence_summary='No 2024 regular legislative general in AL, LA, MD, MS, NJ, VA (calendar is outside knowledge; nothing collected); MI Senate not up (0 senate rows); MN Senate only the SD45 special (keep SD45 out of the file); NE House unicameral; DC Senate, AK/UT SoS not elected; optional DC and NY SoS rows. All have 0 CES answers, and AU:177/AU:522 skip 0-response units, so these rows are cosmetic. MN Senate was filed as a blocker in phase 1; the verifier showed it cannot reach the pipeline.',
    verification='CONFIRMED', rule_applied='rule 12; skip-file precedent', proposed_action='proposed_rows/skip_rows_2024.csv (tiers "precedent" and "optional").')
add(issue_id='A-04', section='auto-resolved', final_severity='auto-resolved', fix_type='none needed (rules 3, 12)', check_ids='B11; E15; E18; D3; F2; E11',
    state='NEBRASKA; CALIFORNIA; TEXAS', office='US Senate; US House',
    title='Concurrent specials: the pipeline keeps the regular races',
    evidence_summary='NE: CC24_411 = Osborn vs Fischer (regular); CC24_411b = Love vs Ricketts (special, 266 answers, all NE). CA: one item for regular and special (both Schiff/Garvey); AHQ drops concurrent_special & special. TX-18: only the regular race is in MEDSL. CA/NE specials flagged unofficial are dropped anyway. NE regular has no Democrat (disclose).',
    verification='CONFIRMED', rule_applied='rules 3, 12', proposed_action='CODEBOOK "24" maps SENATOR_* to CC24_411 only; drop CC24_411b.')
add(issue_id='A-05', section='auto-resolved', final_severity='auto-resolved', fix_type='mechanical (hardening)', check_ids='B1; B5; C1; A7',
    state='OHIO (1 respondent); (all)', office='CES candidate strings',
    title='Recode "__NA__" and "-1" candidate strings to NA on load',
    evidence_summary='caseid 1870928502 (OH-8, weight 0.00011) has "__NA__" in every *Cand*_post slot and was not asked 411/412/413. SenCand*Name2_post is "__NA__" for all 49,132 non-NE post respondents; post-name variables are "-1" for the 10,568 non-post rows. clean_NAs converts only "NA", "", "_NA_" and numeric -1. No scored item is affected today.',
    verification='CONFIRMED', rule_applied='rule 2', proposed_action='Add "__NA__" and "-1" to the character branch of clean_NAs.')
add(issue_id='A-06', section='auto-resolved', final_severity='auto-resolved', fix_type='none needed', check_ids='A9; D1',
    state='(all)', office='President',
    title='President labels "Kamala D. Harris" / "Donald J. Trump" match the normalized returns names',
    evidence_summary='humaniformat 0.6.0 is installed in the main repo renv library (the worktree library is empty, which is why phase 1 reported it missing). fix_suffix_position + format_reverse gives "KAMALA D. HARRIS" / "DONALD J. TRUMP" (run in R); case-insensitive exact match = TRUE. Side note: 2020 Biden matched by Jaro (0.0916), not exactly.',
    verification='CONFIRMED-with-correction', rule_applied='rule 19', proposed_action='Use the drafted labels; confirm Match_Score == 0 for President after the first 2024 run.')
add(issue_id='A-07', section='auto-resolved', final_severity='auto-resolved', fix_type='mechanical (rules 9, 10, 11)', check_ids='E4; E2; E3',
    state='WA; VT; NH; ND; WV; (all)', office='state legislature; AG; SoS',
    title='Canonicalize state-leg, AG and SoS party labels to exactly "Democrat"/"Republican"',
    evidence_summary='WA "(Prefers Democratic Party)" -> Democrat, "(Prefers Republican Party)"/"(Prefers GOP Party)" -> Republican, "(Prefers Culture Republican Party)" -> Other (0.12 pt); VT D/P and P/D -> Democrat (House 4.96%, Senate 10.49% of votes; BP precedent), R/L -> Republican; NH i&d -> Democrat, i&r -> Republican; ND DEM -> Democrat; AR/CA/CT/DE/GA/... variants per party_labels.csv. WV AG/SoS party from WV_legislature_state_sos.zip summary.csv. VT AG/SoS carry DEMOCRATIC only (no DEM/PROG). make_bp_prop_table counts only "Democrat" as D.',
    verification='CONFIRMED', rule_applied='rules 9, 10, 11', proposed_action='Explicit per-state map in the builder; assert the output set.')
add(issue_id='A-08', section='auto-resolved', final_severity='auto-resolved', fix_type='mechanical (rule 14; BP convention)', check_ids='E13',
    state='FL; HI; OK; UT', office='state legislature',
    title='Canceled and unopposed legislative contests',
    evidence_summary='Canceled contests omitted: FL 15 House / 2 Senate (all D), HI 15 House + HD1 vacancy / 4 Senate, OK 69 House / 13 Senate. UT unopposed winners print votes only in county canvasses. FL computed D share (House 40.6%, Senate 40.9%) excludes D-safe seats; FL 2022 (38% NA) was kept.',
    verification='CONFIRMED', rule_applied='rule 14', proposed_action='Add votes = NA rows for canceled contests (no HD1 row); take UT multi-county totals from the statewide PDF and single-county totals from county PDFs; disclose.')
add(issue_id='A-09', section='auto-resolved', final_severity='auto-resolved', fix_type='mechanical', check_ids='D2; E2; C3; E19; E7',
    state='(all)', office='state legislature; AG; SoS',
    title='Legislative builder hygiene: names, encodings, fusion rows, totals',
    evidence_summary='Strip decorations (GA "(I)"/"(Rep)", SC party prefixes, OH "(WI)*", NC "(Write-In)", TN "Write-In - ", AZ "*", OR "**", NE check marks, split NE names, CA embedded newlines). FL TXT is latin-1, not UTF-8. CT (156) and NY fusion lines use byte-identical names; write one row per line. NY: use the "Total Votes by Party" column, not the county column. WY zip sheet is a stale 2022 template. Pipeline-format file stores state in title case and includes territories.',
    verification='CONFIRMED', rule_applied='rules 9, 19, 21', proposed_action='Builder steps in the 2024 build checklist.')
add(issue_id='A-10', section='auto-resolved', final_severity='auto-resolved', fix_type='mechanical (rule 12)', check_ids='E11',
    state='IL; ND; OH; OK; UT; MA', office='state legislature',
    title='Same-day unexpired-term specials inside regular legislative files',
    evidence_summary='IL SD5, SD20, SD27, SD53 ("unexpired 2-year term"); ND HD9, HD15, HD23, SD9, SD15; OH SD33; OK SD46; UT SD12 (special status from the collector\'s notes only; N-08); MA 6th Worcester special (ID 160911) removed by the collector. No district holds both a regular and a special contest.',
    verification='CONFIRMED', rule_applied='rule 12', proposed_action='Leave them out of the 2024 file, or include them with special_election = TRUE and add them to mixed_in_special_election_candidates.xlsx.', related='N-08')
add(issue_id='A-11', section='auto-resolved', final_severity='auto-resolved', fix_type='mechanical (rule 8)', check_ids='F1',
    state='(all)', office='modal_exceptions / overrides',
    title='Assert that every modal exception matches one error row and pairs with an override',
    evidence_summary='keep_modal_only (AU L1056-1103) silently ignores an exception whose Variable is misspelled and silently deletes the modal row when the Category has no error row. Today\'s 9 exceptions all match; 8 pair with overrides; ME 2010 Governor is legitimately unpaired (LePage R is the top candidate, Other leads at party level).',
    verification='CONFIRMED', rule_applied='rule 8', proposed_action='stopifnot: each modal_exceptions row inner-joins exactly one error_df row and pairs with an override or the top candidate\'s party.')

# ---------------- PRE-2024 LIVE DEFECTS ----------------
add(issue_id='L-01', section='pre-2024', final_severity='blocker', fix_type='mechanical (rule 10); handled separately', check_ids='E3', year='2006; 2008; 2014; 2020; 2022',
    state='VERMONT', office='State Representative; State Senator',
    title='VT legislature D+R cross-filers in 10 scored chamber-years, no skip rows',
    evidence_summary='party_original "Dem/Rep" or "Democratic Party, Republican Party". Share of chamber vote: House 2006 6.33, 2008 1.09, 2014 1.19, 2020 6.73, 2022 6.28; Senate 2006 4.49, 2008 4.36, 2014 4.53, 2020 6.65, 2022 4.97. Coding: 2020/2022 all R; 2006/2008/2014 split D/R (one Independent). All 10 are scored (metrics_base). Rule 10 excludes all 10. Skipping VT 2024 (B-23) while keeping these is inconsistent.',
    verification='CONFIRMED', rule_applied='rule 10', proposed_action='Skip pairs VERMONT 2006/2008/2014/2020/2022 ST_REP_* and ST_SENATOR_* with the cross-filed wording, or disclose (proposed_rows/pre2024_candidate_rows.csv).')
add(issue_id='L-02', section='pre-2024', final_severity='blocker', fix_type='mechanical (rule 10); handled separately', check_ids='E3', year='2022',
    state='OREGON', office='State Representative; State Senator',
    title='OR 2022 legislature D+R cross-nominees, no skip rows',
    evidence_summary='House 5.96 pt (5 rows coded R, 110,529 / 1,853,751); Senate 4.73 pt after the special anti-join (4.47 raw; SD4 1 row coded D, 43,219).',
    verification='CONFIRMED-with-correction', rule_applied='rule 10', proposed_action='Skip pairs OREGON 2022 ST_REP_* / ST_SENATOR_*.')
add(issue_id='L-03', section='pre-2024', final_severity='decision', fix_type='needs JD', check_ids='E3', year='VT 2010-2018; OR 2006-2018',
    state='VERMONT; OREGON', office='State Representative; State Senator',
    title='VT 2010/2012/2016/2018 and OR 2006-2018 cannot be tested for rule 10',
    evidence_summary='These years have no D+R labels at all, while other VT years have 2-16 such candidates; OR combined labels start in 2020. Cross-nominations were probably collapsed upstream.',
    verification='UNVERIFIED', rule_applied='rule 10', decision_needed='Pull official canvasses to test, or disclose as untestable?', proposed_action='If sourced, rerun rule 10 per chamber-year.')
add(issue_id='L-04', section='pre-2024', final_severity='decision', fix_type='needs JD', check_ids='E3', year='2006-2018',
    state='NEW YORK; CONNECTICUT', office='State Representative; State Senator',
    title='Seven NY/CT chamber-years are skipped although the D+R move is below 1 pt',
    evidence_summary='NY House 2006 0.84, 2014 0.94; NY Senate 2010 0.81, 2014 0.79, 2016 0.92, 2018 0.72; CT House 2008 0.66. Other skipped chamber-years are >= 1 pt (NY House 2008/2012/2016 1.04/1.35/1.67; NY Senate 2008/2012/2020/2022 1.18/2.54/1.02/1.12; SC Senate 2012 2.26). Precedent is "any D+R candidate -> skip"; rule 10 keeps < 1 pt. PA House 2024 (0.49 pt) is kept under rule 10.',
    verification='CONFIRMED', rule_applied='rule 10 vs precedent', decision_needed='Keep the seven skips (and then skip PA 2024 too), or remove them so every year follows rule 10?', proposed_action='Either delete the 7 x 2 skip rows and disclose, or extend "any D+R" to PA 2024 (conditional PA rows drafted).', related='D-02')
add(issue_id='L-05', section='pre-2024', final_severity='decision', fix_type='needs JD', check_ids='F1', year='2006',
    state='CONNECTICUT; VERMONT', office='US Senate',
    title='2006 CT and VT Senate: independent winner, no modal exception',
    evidence_summary='CT DEM .397 / REP .096 / OTHER .506 (Lieberman "DEM/CFL*" 564,095); VT DEM 0 / REP .324 / OTHER .676 (Sanders 171,638). ME/VT 2012/2018 force Republican. 2006 is party-only, and the 2006 CES item named Lieberman (code 6) and Sanders (7), coded Other, so the Other benchmark compares like with like.',
    verification='CONFIRMED', rule_applied='rule 8', decision_needed='Add modal_exceptions (2006, CONNECTICUT, Democrat) and (2006, VERMONT, Republican)?', proposed_action='Rows drafted in proposed_rows/pre2024_candidate_rows.csv.')
add(issue_id='L-06', section='pre-2024', final_severity='blocker', fix_type='mechanical (rule 12)', check_ids='F1', year='2022',
    state='MASSACHUSETTS', office='State Senate', district='1st Suffolk and Middlesex',
    title='MA 2022 removal-list row 91 does not match ("(Historical)" suffix)',
    evidence_summary='Lydia Edwards special 1,764 votes (returns row 40268) stays in the MA 2022 State Senate benchmark: D 69.7927% with vs 69.7685% without (+0.024 pt).',
    verification='CONFIRMED', rule_applied='rule 12', proposed_action='Drop " (Historical)" from row 91 office_district.')
add(issue_id='L-07', section='pre-2024', final_severity='fyi', fix_type='optional cleanup', check_ids='F1', year='2018-2022',
    state='LA; PR; RI', office='removal list; crosswalk',
    title='Six other dead removal rows and two dead crosswalk entries',
    evidence_summary='Removal rows 81-82 (LA 2018 HD86: no such returns rows); rows 208-211 (Puerto Rico: the returns rows exist but their names are mojibake). Crosswalk RI 2018 "FONTES, PATRICIA A." (AHQ L1147) and RI-1 2018 "Ugilmette, Daniel G." (L1169) match nothing. All harmless.',
    verification='CONFIRMED-with-correction', rule_applied='rule 12', proposed_action='Optionally delete.')
add(issue_id='L-08', section='pre-2024', final_severity='fyi', fix_type='build check', check_ids='F1', year='2006-2022',
    state='(various)', office='State legislative / AG',
    title='Mojibake in 119 state-office candidate names',
    evidence_summary='UTF-8 read as Mac Roman ("√≠" for i-acute), e.g. ID AG 2022 "Ra√∫l Labrador" REP 367,579 (row 21655). Party-level benchmarks unaffected; candidate-level AG rows fall to Jaro.',
    verification='CONFIRMED', rule_applied='rules 19, 21', proposed_action='Fix at source when convenient; assert no "√"/"Ã" in the 2024 build.')
add(issue_id='L-09', section='pre-2024', final_severity='fyi', fix_type='reword', check_ids='E12', year='2008',
    state='OKLAHOMA', office='State Senator',
    title='OK 2008 Senate skip reason says no election; data is probably just missing',
    evidence_summary='OK elects half its Senate every even year (2024 odd districts 3-47; BP 2016 and 2020 have 19 and 13 contests). Outside knowledge, not checked against a 2008 source.',
    verification='UNVERIFIED', rule_applied='', proposed_action='Reword to "Data is not available" or source the 2008 returns.')
add(issue_id='L-10', section='pre-2024', final_severity='fyi', fix_type='none (rule 15)', check_ids='B3', year='2018',
    state='ALABAMA', office='Governor',
    title='AL 2018 Gov: CES listed Chad "Chig" Martin, who is not in the returns',
    evidence_summary='cces18 GovCand3Name(_post) = Chad "Chig" Martin; returns have Ivey, Maddox, write-ins 2,637 only. The only 2018 CES-listed third candidate without a cand_num 3 row.',
    verification='UNVERIFIED', rule_applied='rule 15', proposed_action='None; keep his respondents in the denominator.')
add(issue_id='L-11', section='pre-2024', final_severity='fyi', fix_type='mechanical', check_ids='F1; E6', year='2018',
    state='NEW MEXICO', office='Governor',
    title='NM 2018 Gov Walsh party_simplified "OtHER"',
    evidence_summary='Governor_Returns_2006_2022.xlsx row 242, 0 votes; creates a stray level that select() drops. No numeric effect.',
    verification='CONFIRMED', rule_applied='rule 21', proposed_action='Set to OTHER.')
add(issue_id='L-12', section='pre-2024', final_severity='blocker', fix_type='mechanical (rule 9); handled separately', check_ids='E19', year='2022',
    state='CONNECTICUT', office='US House',
    title='CT 2022 House fusion lines kept as OTHER ("FAMILIES, WORKING", "INDEPENDENT")',
    evidence_summary='p1_6 notes the 2022 repo House file keeps the same unnamed CT fusion lines as OTHER, inconsistent with rule 9. Sizes not computed.',
    verification='UNVERIFIED', rule_applied='rule 9', proposed_action='Attribute each line to its candidate from the CT SOV.')
add(issue_id='L-13', section='pre-2024', final_severity='fyi', fix_type='disclose', check_ids='A1; A10', year='2022',
    state='(all)', office='CES guide: weights',
    title='2022 guide weight maxima already inexact',
    evidence_summary='2022 guide p.16 "vote validation weights take on a maximum value of 15": 2022 file vvweight 15.017, vvweight_post 15.037; commonpostweight 15.504 (126 > 15; already disclosed as 15.5). Under rule 20 the carried-forward 15 is a 2022 figure.',
    verification='CONFIRMED', rule_applied='rule 20', proposed_action='Do not cite 15 as a vv maximum for 2022 or 2024.')
add(issue_id='L-14', section='pre-2024', final_severity='fyi', fix_type='none', check_ids='F1', year='2006-2022',
    state='(various)', office='skip file; NE; KS',
    title='Other pre-2024 notes (no numeric effect)',
    evidence_summary='407 skip rows can never fire (race not in that year\'s CODEBOOK); 2022 safety rows match 0 respondents; KS 2014 Senate rows probably mislabeled specials (already skipped); NE State Senate never scored 2006-2022 except the 2010 skip.',
    verification='CONFIRMED', rule_applied='', proposed_action='None.')

# ---------------- NOT CHECKABLE YET ----------------
add(issue_id='N-01', section='not-checkable', final_severity='blocker', fix_type='needs input / build', check_ids='E2-E17; D2; B8',
    state='(all)', office='state legislature; AG; SoS',
    title='2024 state-leg, AG and SoS benchmark file is not built',
    evidence_summary='85 raw chambers in mixed formats. 46 were parsed for these checks only (not benchmark grade); 18 PDF-only chambers were not parsed (AK CO HI ID IL KS KY MO MT NE NM OR RI SD TX UT WI WY); AZ is a scanned image. AG/SoS: 17 contests parsed (ag_sos_2024_parsed.csv), WA read visually from a scan. All 17 AG/SoS contests have a D and an R (top share 0.508-0.711).',
    verification='UNVERIFIED', proposed_action='Build in the Ballotpedia schema per the 2024 build checklist; rerun E2-E17 and D2 on the built file.')
add(issue_id='N-02', section='not-checkable', final_severity='blocker', fix_type='needs input', check_ids='E10', state='MAINE', office='US House', district='2',
    title='ME-2 round-1 counts', evidence_summary='No ME US House source in the collection (the ME legislature xlsx has no House rows).', verification='UNVERIFIED', rule_applied='rule 13',
    proposed_action='Pull the Maine SoS round-1 report.', related='B-18')
add(issue_id='N-03', section='not-checkable', final_severity='blocker', fix_type='needs input', check_ids='F2', state='(all)', office='CPS 2024 extract',
    title='CPS 2024 extract for the anesrake weights', evidence_summary='AHQ CPS loops (L255, L352, L509) need cps_sample_2024; no 2024 CPS extract was supplied.', verification='UNVERIFIED',
    proposed_action='Supply the CPS 2024 extract.', related='B-06')
add(issue_id='N-04', section='not-checkable', final_severity='fyi', fix_type='needs input', check_ids='E11; FMT', state='WISCONSIN', office='US House', district='8',
    title='WI-8: regular or special count?', evidence_summary='MEDSL has one contest (Wied 240,040, Lyerly 178,666, scattering 272), special = FALSE; the same two candidates ran in the same-day special (outside knowledge). Benchmark winner and party are the same either way; share difference unknown.', verification='UNVERIFIED', rule_applied='rule 12',
    proposed_action='Check against the WI Elections Commission canvass.')
add(issue_id='N-05', section='not-checkable', final_severity='fyi', fix_type='needs input', check_ids='E18; E7', state='ARIZONA; WASHINGTON; PENNSYLVANIA', office='US Senate',
    title='Certified AZ/WA Senate canvasses and the FEC 2024 Senate file', evidence_summary='Needed for D-08 and D-09. Not in the collection.', verification='UNVERIFIED', proposed_action='Obtain.', related='D-08; D-09')
add(issue_id='N-06', section='not-checkable', final_severity='blocker', fix_type='needs input', check_ids='E17', state='IOWA; ARIZONA', office='state legislature',
    title='IA party labels and AZ transcription', evidence_summary='See B-24, B-25.', verification='UNVERIFIED', proposed_action='Obtain IA candidate list; transcribe AZ.', related='B-24; B-25')
add(issue_id='N-07', section='not-checkable', final_severity='decision', fix_type='needs input', check_ids='E3', state='OREGON; SOUTH CAROLINA', office='state legislature',
    title='OR full nominations and SC per-line results', evidence_summary='See D-05, D-06.', verification='UNVERIFIED', proposed_action='Obtain.', related='D-05; D-06')
add(issue_id='N-08', section='not-checkable', final_severity='fyi', fix_type='needs input', check_ids='E11', state='UTAH', office='State Senator', district='12',
    title='UT SD12 special status', evidence_summary='The official county canvass prints "STATE SENATE DISTRICT 12 (Vote for 1)" with no special marker; special status rests on the collector\'s notes (NOTES.md 416, 575).', verification='UNVERIFIED', rule_applied='rule 12',
    proposed_action='Confirm from the UT canvass notice or candidate list before dropping SD12.', related='A-10')
add(issue_id='N-09', section='not-checkable', final_severity='fyi', fix_type='needs input', check_ids='E13', state='WASHINGTON', office='Attorney General; Secretary of State',
    title='WA AG/SoS values read from a scan', evidence_summary='WA_ag_state_sos.pdf (full canvass, covers SoS) has no text layer; values read visually from p.3.', verification='UNVERIFIED', proposed_action='Second-source check (WA SoS export or MEDSL).')
add(issue_id='N-10', section='not-checkable', final_severity='fyi', fix_type='needs input', check_ids='B2; B3; E6', state='(various)', office='House; SoS; Senate',
    title='Candidate identities and ballot status', evidence_summary='NV-2 Robert/Greg Kidd, PA-2 Haroon/Aaron Bashir, OR SoS Liam Keel, ME-1 Bassile and OR-5 Aasen (possibly withdrawn candidates), the B3 third-slot names, and cross-year identities (Matt Hill VT, Phil Anderson WI, Alfeia Goodwin PA, Kevin Hoyt VT). None is a benchmark candidate.', verification='UNVERIFIED', proposed_action='None needed for the numbers; disclose.')
add(issue_id='N-11', section='not-checkable', final_severity='fyi', fix_type='needs input', check_ids='C1; F1; E6; G1', state='(all)', office='various',
    title='Checks that need files or runtime tables not available', evidence_summary='Respondent CD geography (no zip-to-CD crosswalk); 2006-2020 skip rows at respondent level and modal_exceptions vs runtime error rows (need runtime CES tables); CES_Reported_Errors vs calculated_rmse (needs most_specific); E6 cross-year party coding for 2024 AG/SoS/state-leg candidates (no built file); UF v0.4 CSV for G1 (not local); per-district absent-party share (no CES state-leg district variable); President NA rate vs 2020 (2020 not staged); Nov-2024 specials in AL LA MD MS NJ VA; NH certification wording; IN Governor secondary source (internal consistency only); 2006-2016 cand_num vs CES lists.', verification='UNVERIFIED', proposed_action='Run after the 2024 build and first pipeline run.')
add(issue_id='N-12', section='not-checkable', final_severity='fyi', fix_type='needs input', check_ids='E7', state='DELAWARE', office='President',
    title='DE Stein and Supreme both exactly 914', evidence_summary='MEDSL records 4356 and 4361 and FEC both show 914; may be a shared copy error. No DE source in the collection.', verification='UNVERIFIED', proposed_action='Check the DE official results.')
add(issue_id='N-13', section='not-checkable', final_severity='fyi', fix_type='needs input', check_ids='A5', state='(all)', office='CES guide',
    title='2023 ACS PUMS release date', evidence_summary='Outside knowledge only; see D-15.', verification='UNVERIFIED', proposed_action='Check the Census release schedule if D-15 is pursued.', related='D-15')

# ---------------- FYI groups ----------------
def fyi(i, t, c, ev, act='none (disclose)', rule='rule 14', ver='CONFIRMED', st='(various)', off=''):
    add(issue_id=i, section='fyi', final_severity='fyi', fix_type='none', check_ids=c, state=st, office=off,
        title=t, evidence_summary=ev, verification=ver, rule_applied=rule, proposed_action=act)
fyi('F-01','House Other-share gaps over 5 pts (small n)','B2','34 districts, Other share 5.3-28.8 pts above the official not-offered share; Other is never modal.', off='US House')
fyi('F-02','House third-slot names not on the ballot or wrong names','B3; B2','14 names, 0-4 respondents each; CO-1/3/8 Unity names are wrong names for a real Unity candidate (reclassified B3 -> B2); ME-1 and OR-5 possibly withdrawn candidates. Rule 15: keep as Other.', rule='rule 15', ver='CONFIRMED-with-correction', off='US House')
fyi('F-03','House candidates >=5% or runner-up not offered','B4','CA-20 Boudreaux, MA-1 Milleron, MA-2 Shea, NC-6 Hayes, DC Freeman/Brown, ID-2, IL-4, UT-2. Every winner offered.', off='US House')
fyi('F-04','Non-exact name matches reviewed (Jaro)','D1','House 277 non-exact (144 benchmark, all correct); statewide 134 (all correct); CES misspellings DE Whallen, LA-1 Shale, MI-10 Salibo; AZ Heredia-Quintana; OR Keel -> Miscellaneous (no match, never used).', rule='rule 19')
fyi('F-05','Uncontested, same-party, jungle and >=99% races','E13; E14; E15; E16; B6; E7','22 uncontested House districts; same-party CA-12/16/20/34, WA-4/9, LA-4; LA open primary (no runoff; LA-6 Fields 50.8%); AK two Democrats; 38 House contests without a D or an R; FL-20 and OK-3 1-vote placeholders (100% either way).', off='US House')
fyi('F-06','NV-2 Kidd and PA-2 Bashir identities (not benchmark candidates)','B2','Last-name-only matches; no benchmark or party-share effect either way. Severity lowered from decision to fyi by the verifier.', rule='rule 15', ver='CONFIRMED-with-correction', off='US House')
fyi('F-07','Statewide list notes: off-ballot extras and not-offered candidates','B2; B3; B4; E15; B5','OR SoS: CES listed Liam Keel (17 respondents, 1.25%); Paravicini (PG, 3.56% of candidate votes) was not offered (rule 15). RFK Jr. (20 states, 39 respondents), West (25), Stein (11), Oliver (DC, TN) listed where not on the ballot. Not offered: UT Lyman (13.57%), UT Quist (7.16%), UT Bowen (5.74%). NE regular: no Democrat. VT Charlestin DEM/PROG one combined line (coded DEM).', rule='rules 14, 15', ver='CONFIRMED-with-correction')
fyi('F-08','Name-string debris in MEDSL','E9','41 House names with backslash quotes; lowercase accented letters (VELáZQUEZ etc.); curly apostrophes (NY-4 D\'Esposito, MD-1 O\'Brien); CA President "PETER\\r\\nSONSKI". Affects exact matching only.', act='Clean in the builder', rule='rule 19')
fyi('F-09','CES coverage and routing checks (no hits that change numbers)','B8; B9; B10; B12; B13; C3; D3','Routing matches contest existence; 40 blocks doubled their respondent-chosen non-substantive share (fyi, rule 2); pre/post disagreement 0.65-4.2%; smallest unit 57 (AK State Senate); 436 = 436 House districts.', rule='rule 2')
fyi('F-10','CES file vs guide: variables, missing codes, weights','A7; A8; A9; A10','Post-wave items only; tookpost 2 = Yes; AG/SoS have no _post variants; slot orders; 6% of post-wave respondents have commonpostweight < 0.001 (5 in 2022); effective n 12,574 vs 16,556 in 2022; vv weights slightly exceed 15 (trim-then-normalize).', rule='rules 3, 5, 20', ver='CONFIRMED-with-correction')
fyi('F-11','Real party-label changes across years','E6','24 candidates whose label changed between 2018-2022 and 2024, each matching its own source (e.g. Koppie, Loyd, Kenderes, NE nonpartisan legislators).', rule='rule 11')
fyi('F-12','Turnout file notes','G1; G2','Grey banding in A1 is column banding, not a flag; G2 denominators within 0.1% in all 51 states (max TX -1,012); total ballots >= presidential votes in all 51.', rule='')
fyi('F-13','Second-source reconciliations below 0.02 pt','E7; E8','NY Senate xlsx (NYS BOE certified) vs MEDSL: Gillibrand -371, Sapraicone -576, Sare -8; CT SOV vs MEDSL House CD2/CD5 differences < 0.02 pt; NC Gov canvass vs ENR 3-4 votes; MEDSL President excess over FEC fully explained by non-vote rows.', rule='rule 7')
fyi('F-14','President non-vote rows already caught; NV NOTA kept','E1; E16','OVERVOTES/UNDERVOTES/VOID in DC, HI, ID, ME, MA, NH, NY, VT, WY dropped by drop_president_nonvotes; NV "None of these candidates" kept (rule 7); 36 zero-vote President write-in rows harmless.', rule='rule 7')
fyi('F-15','RCV checks that passed','E10','AK-AL MEDSL = official first-preference summary (the RCV round-1 report differs by 0.08 pt for Begich); AK and ME President and ME Senate have no RCV artifacts.', rule='rule 13')
fyi('F-16','Source columns missing on MEDSL President and House','E18','No source column on MEDSL President/House; Governor and Senate xlsx carry source on every row.', act='Add source (DOI + version) in the build', rule='')
fyi('F-17','Key checks passed (2024 federal and governor files)','E19; FMT','No NA keys, expected office names, 51/33/11 states; Governor file matches the repo schema; House district coding fine.', rule='', ver='UNVERIFIED')
fyi('F-18','Guide documentation notes for the paper','A1-A6','See "Facts for the paper" in decisions_2024.md.', rule='rule 20')
fyi('F-19','Year-keyed fixes with no 2024 analogue','F2; B10','NC wrong-CD filter, FL-23, MA/NY merged rows, 2008 name file, straight-ticket fill, manual party fills, turnout/population: none needed for 2024. No straight-ticket item (rule 18 confirmed).', rule='rules 17, 18')
fyi('F-20','State-leg checks with no action','E12; E11; D2; E13; E16; E17','IL Senate 0.34, HI Senate 0.38, OK House 0.32 ratios are regular staggered elections; ND Senate 2022/2024 overlap (cause unverified); same-last-name pairs are relatives; uncontested shares by chamber (DE Senate 0.80, MA House 0.75 ...).', rule='rule 14')
fyi('F-21','AG and SoS are preference items answered by non-voters','A8; B10','938 of 9,555 AG and 519 of 5,439 SoS answers from respondents not reporting a vote (528/321 with CC24_401 codes 1-4); same in 2022 (rule 2 keeps them).', rule='rule 2')
