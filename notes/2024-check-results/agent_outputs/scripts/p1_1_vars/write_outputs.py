"""Write hits.csv and codebook24 draft for p1_1_vars. Usage: python -I write_outputs.py SCRATCH"""
import sys, csv
S = sys.argv[1]; OUT = f"{S}/out/p1_1_vars"
G = "text/guides/guide2024.txt"; QP = "text/guides/questionnaire2024_post.txt"
H = []
def hit(check, sev, office, evidence, rule, decision, action, state="", district="", cands=""):
    H.append(dict(check_id=check, year=2024, state=state, office=office, district=district, candidates=cands,
                  evidence=evidence, severity=sev, rule_applied=rule, decision_needed=decision, proposed_action=action))

# ---------------- A7 ----------------
hit("A7", "blocker", "VOTERES_rc (residence duration)",
    f"Catalog note 'Residence Duration probably absent (CC24_361b only)' is REFUTED. CC24_368 label 'Residency', wording 'How long have you lived at your present address?' ({G}:2358-2360), codes 1-6 = Less than 1 month/2 to 6 months/7 to 11 months/1 to 2 years/3 to 4 years/5 or more years, identical to CC22_361 and CODEBOOK sheet 22 rows 50-56; obs 638/3395/2079/6965/8345/38510, NaN 68 (all respondents); missing among tookpost==2: 55 (0.11%). CC24_361b is 'Party Registration' ('With which party, if any, are you registered?', {G}:2137-2139; codes 1 No party/2 Dem/3 Rep/4 Other/5 Not sure). Label-text match of CC22_361 ('Residency') returns exactly one 2024 var: CC24_368 (out/p1_1_vars/a8_label_match.csv).",
    "", "", "Use CC24_368 as Mother.variable of VOTERES_rc in CODEBOOK '24' (same 6 code rows as sheet 22) and in CES_24_subset_vars. Never CC24_361b: its codes 1-5 overlap and would be silently recoded as residence categories.")
hit("A7", "blocker", "CES_24_subset_vars (AHQ:412 analogue)",
    "Mapping CES_22_subset_vars by name gives 15 names absent from the 2024 file: CC24_361, SenCand4Name_post, SenCand4Party_post, HouseCand6/7/8Name_post, HouseCand6/7/8Party_post (2024 has 3 Senate slots + 2 second-race slots, 5 House slots; file vars containing 'Cand' listed in ces24_varlist.txt). CES_24_raw[, vars] would stop. 2022 also lacks a President item; 2024 adds CC24_410.",
    "", "", "Proposed CES_24_subset_vars is in summary.md (drop SenCand4*, HouseCand6-8*; CC24_368 for CC22_361; cdid119/cdid119_post for cdid118/_post; add CC24_410, plus SenCand1/2Name2_post and Party2_post only if JD wants the 2nd-race item).")
hit("A7", "blocker", "Citizenship filter (AHQ:471-475)",
    "ces_citizenship_var has keys 06-22 only; the loop iterates names(ces_citizenship_var), so without a '24' entry the 2024 file is not filtered and noncitizens stay in (SILENT). 2024 immstat: 2 (noncitizen) = 786 of 60,000; 476 among tookpost==2; immstat NaN = 40 (25 post; kept by is.na(cit) | cit != 2). Among post respondents all 475 cit1==2 have immstat==2 (the 476th has cit1 missing); no cit1==1 respondent has immstat==2. Labels: immstat 1 naturalized, 2 noncitizen, 3-5 US-born; cit1 1 Yes 2 No.",
    "rule 1", "", "Add \"24\" = \"immstat\" to ces_citizenship_var.")
hit("A7", "fyi", "President (PresCand variables)",
    "No PresCand* variables exist in 2024 (file vars containing 'pres': presvote20post, presvote16post and their _t/page_ timing only). President options are fixed text in CC24_410 value labels: 1 Kamala Harris, 2 Donald Trump, 3 Robert F. Kennedy, Jr., 4 Jill Stein, 5 Cornel West, 6 Chase Oliver, 8 Other, 9 Did not vote for President ({QP}:2750-2761; ces24_meta.json labelset CC24_410). The same list is shown in every state (no Show-if per option).",
    "", "", "none (codebook rows carry the candidate names; see A9).")
hit("A7", "fyi", "AG/SoS candidate variables",
    "No *_post variants of AttCand*/SecCand* exist (as in 2022). AttCand1-3Name/Party and SecCand1-3Name/Party labels end in '- post' and are '-1' for all 10,568 tookpost==1 rows, so they are the post-wave set.",
    "rule 3", "", "Use AttCand*/SecCand* as in 2022.")
hit("A7", "fyi", "Guide variable listing",
    f"guide\\file (Part III listing, {G}:990 onward): only grid / multi-select stems whose children are in the file (multrace, milstat, parent, healthins, mena_origin, CC24_hisp, CC24_asian, CC24_300/300b/300d/305/308a/308b/309d, CC24_310-341grid, CC24_406b, CC24_415_grid, CC24_416_grid, CC24_420, CC24_421_grid, CC24_430a/430b/431b/432b, CC24_440_grid/441_grid/443/444/445); 'trustfed'/'truststate' are labels of CC24_423/424. Relevant file\\guide: commonweight, commonpostweight, vvweight, vvweight_post (only in the Part II weight table, {G}:635-640), caseid, cdid118, cdid119, cdid118_post, cdid119_post, inputzip_post, regzip_post, every *Cand*Name/Party pre and post, CC24_415c/d (listed only under CC24_415_grid), TS_* (in the Vote Validation text, {G}:736-782). The 2022 guide also omits the candidate-name variables. Full lists: out/p1_1_vars/a7_guide_not_file.csv, a7_file_not_guide.csv.",
    "rule 20", "", "none (disclose; undocumented means 'unknown' per rule 20 only if a step depends on them).")
hit("A7", "fyi", "Missing rates among tookpost==2",
    "No needed variable has >=5% missing beyond the skip logic (out/p1_1_vars/a7_missing_rates_tookpost2.csv). Raw rates: CC24_401 4.89% = exactly the 2,417 votereg_post==2 not asked ('Show if askvote', {QP}:2608); CC24_410 11.37% but only 6 missing among CC24_401==5 (43,795); CC24_411 51/32,814 voters with Senate names; CC24_412 70/42,428; CC24_413 11/5,915; CC24_414a 11/9,566 with AttCand1Name; CC24_414b 14/5,453; CC24_415c 6/36,781 eligible voters; CC24_415d 9/38,853. Demographics <=0.2%. inputzip_post 99.1%, regzip_post 99.8%, votereg_f_post 98.4% missing (asked only on zip/registration non-confirmation; 2022: 98.8/99.8/98.2). vvweight/vvweight_post 27.2% missing = unvalidated (by design). cdid119_post, inputstate_post 0% missing.",
    "", "", "none")
hit("A7", "fyi", "Post-wave candidate names",
    "One post respondent, caseid 1870928502 (OH, cdid119_post 8), has '__NA__' in every *Cand*Name_post/Party_post; CC24_411/412/413 are NA for this row; commonpostweight 0.00011. No effect on scored items.",
    "", "", "none", state="OH", district="8")
hit("A7", "fyi", "CES missing-value conventions",
    "Numeric: skipped/not asked carry labels 8/9 (or 98/99) but are stored as system missing; no needed variable has an observed 8/9/98/99 used as skip code (the observed 8 in CC24_411 is 'Not sure', 8 in CC24_410 is 'Other'). Strings: pre-wave name vars are '' when there is no race; all *_post name/party vars (and AttCand/SecCand) are '-1' for every tookpost==1 row (same as 2022); SenCand1/2Name2_post and Party2_post are '__NA__' for all 49,132 non-NE post rows (NE: Preston Love Jr./Democratic, Pete Ricketts/Republican); open-text *_t vars use '__NA__' and post *_t also '-1'. recoding_utilities.R clean_NAs converts only 'NA', '' and '_NA_' (single underscore) and numeric -1, not character '-1' or '__NA__'. No scored item is affected (vote items are NA wherever names are '-1'/'__NA__'; SENATOR2 is excluded), and no chosen code points at such a slot (A9).",
    "", "", "Optional hardening: add '__NA__' and '-1' to the character branch of clean_NAs.")
hit("A7", "fyi", "New MENA race items",
    "New: mena ('Middle Eastern or North African', 1 Yes 1,860 / 2 No 58,116 / NaN 24), mena_origin_1..12 + mena_origin_t, multrace_8 'Middle Eastern', and race code 8 'Middle Eastern' (labelset race). The pipeline does not subset race (only hispanic), so no recode is affected.",
    "", "", "none (note if race is ever added).")
hit("A7", "fyi", "tookpost coding",
    "tookpost labels 1 = No (10,568), 2 = Yes (49,432); guide tabulation agrees ({G}:1011-1016). The original brief's 'tookpost=1' would select non-respondents; all rates here use tookpost==2. The pipeline does not use tookpost.",
    "", "", "none")

# ---------------- A8 ----------------
hit("A8", "fyi", "Label-text matching 2022 -> 2024",
    "All 80 CES_22_subset_vars were matched by label text (out/p1_1_vars/a8_label_match.csv). Exactly one 2024 match with the same name for every var except: CC22_361 'Residency' -> CC24_368 (name change); CC22_401 label changed ('Voted in 2022 Midterms' -> 'Voted in 2024 General election'; matched by name and identical wording/options, {QP}:2608-2615); cdid118 ('CD 118th Congress') -> 2024 cdid118/cdid119 carry bare-name labels; cdid118_post matches cdid118_post and cdid119_post (119th Congress is the 2024 House map, rule 4); SenCand4* and HouseCand6-8* have no match (slots dropped). gender4/faminc_new/immstat/cit1 names unchanged from 2022.",
    "rule 4", "", "Use cdid119_post for House geography; CC24_368 for residence.")
hit("A8", "fyi", "Post-wave versions",
    f"CC24_410/411/411b/412/413/414a/414b/415c/415d are all in the post questionnaire ({QP}:2750-2880) and carry 'post' labels where relevant; the pre-wave analogues are CC24_364a (Pres), CC24_365_voted, CC24_365b_voted, CC24_366_voted (Gov), CC24_367_voted (House) and the preference items CC24_364b/365/366/367. The CC24_41x_nv items are post-wave preference for non-voters, not vote.",
    "rule 3", "", "Use the CC24_41x post items only; never 364a/365_voted/366_voted/367_voted or *_nv.")
hit("A8", "fyi", "Guide names a variable not in the file",
    f"Guide accuracy section says it limits 'to validated voters using TS_2024gvm' ({G}:665-666); no such variable exists; the file has TS_g2024 (documented at {G}:742). The other variable names the guide cites there (vvweight_post, CC24_410, 411, 411b, 413, 414a, 414b) exist and have the stated content.",
    "rule 20", "", "none for the pipeline; record as a guide documentation error (CES_Reported_Errors / guide-problems note).")
hit("A8", "fyi", "AG and SoS items are preference items asked of non-voters",
    f"CC24_414a/414b wording: 'In the race for Attorney General/Secretary of State in $inputstate, which candidate did you prefer?' ({G}:3619, 3633), identical to 2022 ({'text/guides/guide2022.txt'}:3896, 3910). Among tookpost==2, 938 of 9,555 CC24_414a answers and 519 of 5,439 CC24_414b answers come from respondents with CC24_401 != 5 or CC24_401 not asked, despite the questionnaire's 'Show if voted' on 414b ({QP}:2867). 2022: 6,854 of 33,639 CC22_414a answers from non-voters.",
    "rule 2", "", "none (keep; no turnout filter); disclose as in prior years.")

# ---------------- A9 ----------------
hit("A9", "blocker", "President (CC24_410) code drift vs 2020",
    "2024 codes: 1 Kamala Harris 23,527; 2 Donald Trump 18,501; 3 Robert F. Kennedy, Jr. 194; 4 Jill Stein 376; 5 Cornel West 92; 6 Chase Oliver 288; 8 Other 574; 9 Did not vote for President 260; NaN 16,188 (ces24.parquet; guide tabulation agrees). No 'Not sure' code; labels show no party. CODEBOOK '20' rows 157-170 (CC20_410): codes 1,2,4,5,6,7 = Biden, Trump, Other, NA, NA, NA. Reusing them: 4 Stein -> Other (ok by luck), 5 West and 6 Oliver -> NA (wrongly dropped from the denominator, rule 2), 3/8/9 unlisted -> raw levels '3','8','9'; PRES_PARTY_rc '8' is then treated as a column name and recode_party_and_candidate_votes stops (AHQ ~L870).",
    "rule 2", "", "Add CODEBOOK '24' rows PRES_CANDIDATE_rc and PRES_PARTY_rc as drafted in out/p1_1_vars/codebook24_vote_rows_draft.csv (codes 1,2,3,4,5,6,8,9).")
hit("A9", "fyi", "PRES_CANDIDATE_rc label strings",
    "MEDSL President 2024 (raw/2024_returns/federal/US_president_state_medsl.csv): 'HARRIS, KAMALA D.' (DEMOCRAT, 51 rows) and 'TRUMP, DONALD J.' (REPUBLICAN, 51 rows). fix_suffix_position is a no-op on both; humaniformat::format_reverse gives 'KAMALA D. HARRIS' / 'DONALD J. TRUMP'; match_candidate_fuzzy is case-insensitive exact first (AU:1693). Labels 'Kamala D. Harris' and 'Donald J. Trump' therefore match exactly. Not executed: humaniformat is not installed on this machine (expected output is inferred from the function's documented behavior). The FEC xlsx has last names only (wide columns HARRIS, TRUMP), so it is not a name source. Side note: the 2020 label 'Joseph R. Jr. Biden' differs from fix_suffix_position+format_reverse('BIDEN, JOSEPH R. JR.') which should be 'JOSEPH R. BIDEN JR.', so 2020 probably matched by Jaro, not exactly (unverified).",
    "rule 19", "", "Use 'Kamala D. Harris' and 'Donald J. Trump'; after the first 2024 run confirm Match_Score == 0 for President rows.")
hit("A9", "fyi", "Senate/House/Gov/AG/SoS/state legislature code sets",
    "Codes are unchanged from CODEBOOK '22' except dropped slots: CC24_411 1-3 slots, 5 Other, 6 DNV race, 7 DNV, 8 Not sure (sheet 22 rows 141-158 also have code 4 SenCand4); CC24_411b 1,2,7,8,9,10; CC24_412 1-5 slots, 10 Other, 11/12/13 (sheet 22 codes 6-8 -> HouseCand6-8, rows 184-186/197-199/210-212); CC24_413 1-3, 4 Other, 5/6/7; CC24_414a/b 1-3, 4 Other, 5 Not sure; CC24_415c/d 1 D, 2 R, 3 Other, 4 DNV, 5 no race. The .dta label sets omit the questionnaire's 'I did not vote' codes (411:7, 411b:9, 412:12, 413:6); none observed. No unlabeled observed code in any needed variable; no moved Other/Not-sure code (out/p1_1_vars/a9_value_labels_freqs.csv, a9_codebook22_vs_24labels.csv).",
    "", "", "Drop the SenCand4 and HouseCand6-8 rows; keep the 'I did not vote' codes mapped to NA (see draft).")
hit("A9", "fyi", "SENATOR2EARLY_rc (CC24_365b_voted)",
    "2024 label set has 7 'Other' (2 obs), absent from the sheet 22 block (rows 173-177: 1,2,8,9). Unlisted -> raw level '7'. Pre-wave item, excluded from recode_party_and_candidate_votes and never used.",
    "rule 3", "", "Add code 7 -> Other to the SENATOR2EARLY_rc row (or drop the row).")
hit("A9", "fyi", "Chosen code vs empty slot",
    "For CC24_411, 411b, 412, 413, 414a and 414b, in every state no respondent (tookpost==2) chose slot code N where slot-N name was blank/'-1'/'__NA__', and no chosen slot had a name with a blank party (out/p1_1_vars/a9_chosen_code_empty_slot.csv is empty).",
    "", "", "none")
hit("A9", "fyi", "AG/SoS/Governor slot order",
    "AG (IN MO MT NC OR PA UT VT WA WV), SoS (MO MT NC OR VT WA WV) and Governor (DE IN MO MT NC ND NH UT VT WA WV): slot 1 is Democratic and slot 2 Republican in every state, so the sheet 22 note 'All 1 are dem, all 2 are rep' holds for 2024. Slot 3: Gov IN/MO/MT/NC/WV Libertarian, ND Independent (Coachman); AG MO Libertarian, PA Constitution, VT 'Green Mountain Peace and Justice Party of Vermont'; SoS MO Green, MT Libertarian, OR 'No party affiliation'. UT Gov has no slot 3 (Lyman write-in not offered). out/p1_1_vars/a9_slot_party_by_state.csv.",
    "", "", "none (UT Lyman: E15/B4 agents).")
hit("A9", "fyi", "Senate slot order",
    "Slot 1 Democratic / slot 2 Republican in 30 of 33 CC24_411 states. ME: slot1 Angus King (Independent), slot2 Demitroula Kouzounas (R), slot3 David Costello (Democratic). NE: slot1 Dan Osborn (Independent), slot2 Deb Fischer (R) (the regular race). VT: slot1 Bernie Sanders (Independent), slot2 Gerald Malloy (R). The pipeline reads party from the slot variable, so no mis-map. CC24_411b is NE only (Preston Love Jr. D / Pete Ricketts R; 266 answers): it is the special. CA has no second-race slots (one Senate item).",
    "rule 8; rule 12", "", "ME/VT: override + modal-exception rows (E15 agent); NE CC24_411 is the regular race; drop CC24_411b (rule 3/12).", state="ME;NE;VT", cands="King;Osborn;Sanders")
hit("A9", "fyi", "House slot order",
    "421 post state x cdid119_post units. 22 have slot1 not Democratic or slot2 not Republican: same-party CA-12, CA-16, CA-34, WA-9 (D-D), LA-4, WA-4 (R-R); no slot 2 (D only) MA-1..7, FL-20, PA-3, TX-9, TX-20; non-D slot1 NC-3 (Lib), NV-2 (Ind), TX-19 (Ind); TX-30 slot2 Lib; CA-37 slot2 NPP. In 15 R-only districts (AL-3/4/5, KY-4/5, IL-15/16, NC-6, TX-1/11/13/25, MS-3, OK-3, CA-20; 1,649 post respondents) slot1 is blank and slot2 holds the Republican. No district has more than one distinct slot-1 or slot-2 name. out/p1_1_vars/a9_house_districts_nonstandard_slot_order.csv.",
    "", "", "none here (positional slot order is not assumed for the House; B/C agents compare with returns).")
hit("A9", "decision", "State Senate (CC24_415c) in Nebraska",
    "CC24_415c is shown in NE (exclusion list in questionnaire is [1,22,24,26,27,28,34,51] = AL LA MD MI MN MS NJ VA; {QP}:2877); 266 NE post respondents answered (D 100, R 108, Other 13, DNV 11, no race 34). The NE Legislature is unicameral and nonpartisan. Skip file has NEBRASKA ST_SENATOR rows only for 2010 ('Unicameral, non partisan -> bad data'), none for 2012-2022. CC24_415d correctly excludes NE. No 415c/415d answers from post-states in the exclusion lists (6/4 from movers whose pre-state was excluded).".replace("{QP}", QP),
    "rule 14", "NE state senate was not skipped in 2012-2022 but was in 2010: skip it in 2024 (and retro-check prior years), or benchmark it as before?",
    "If skipped: skip rows NEBRASKA | 2024 | ST_SENATOR_CANDIDATE_rc | TRUE | Unicameral, non partisan -> bad data; and the same for ST_SENATOR_PARTY_rc.", state="NE")

# ---------------- A10 ----------------
hit("A10", "fyi", "Weights in the file",
    f"Four weights: commonweight (N 60,000, mean 1.000, SD 1.459, min 0.000114, max 14.897), commonpostweight (N 49,432, mean 1.000, SD 1.712, min 0.000098, max 14.693), vvweight (N 39,800, SD 1.200, max 15.093), vvweight_post (N 35,997, SD 1.359, max 15.178). commonpostweight is non-missing exactly for tookpost==2 (49,432 / 0 non-post); max 14.693 <= stated cap 15 ({G}:618-619); sums equal N. vvweight N = TS_voterstatus non-missing (39,800); vvweight_post = those with tookpost==2. All four are in the guide's table ({G}:635-640); no undocumented weight. Stats in out/p1_1_vars/weight_stats.csv.",
    "rule 5", "", "Use commonpostweight; add \"2024\" = c(\"commonpostweight\", \"anesrake_weight_full\", \"anesrake_weight_restricted\") to the weight config (AHQ:1711-1713).")
hit("A10", "fyi", "Vote-validation weights exceed the stated cap",
    f"Guide: 'The vote validation weights take on a maximum value of 15' ({G}:623-624). vvweight max 15.0933 (40 values > 15), vvweight_post max 15.1776 (75 values > 15).",
    "rule 5", "", "none (not used); pass to the A1 agent as a guide-vs-file discrepancy.")
hit("A10", "fyi", "Very small post weights",
    "commonpostweight: 2,987 post respondents (6.0%) below 0.001 and 5,216 (10.6%) below 0.01 (2022: 5 and 65); Kish effective n 12,574 vs 16,556 in 2022 (commonweight 2024: 145 below 0.001, n_eff 19,178). Tiny weights are concentrated among registered self-reported non-voters (CC24_401 1-4 for 47% of tiny-weight rows vs 4% of others; consistent with post-stratification on 2024 vote) and in FL (26.6% of FL post respondents).",
    "rule 5", "", "none (disclose lower effective n for 2024; affects SEs and turnout/demographic items more than vote choice).", state="FL")

cols = ["check_id", "year", "state", "office", "district", "candidates", "evidence", "severity", "rule_applied", "decision_needed", "proposed_action"]
with open(f"{OUT}/hits.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); [w.writerow(h) for h in H]

# ---------------- CODEBOOK '24' draft (CES side columns G-L) ----------------
def block(mother, name, label, rows):
    codes = ",".join(str(c) for c, _, _ in rows); new = ",".join(n for _, _, n in rows)
    out = [[mother, name, label, codes, "", new]]
    out += [["", "", "", c, e, n] for c, e, n in rows]
    return out
R = []
pres = [(1, "Kamala Harris", "Kamala D. Harris"), (2, "Donald Trump", "Donald J. Trump"), (3, "Robert F. Kennedy, Jr.", "Other"),
        (4, "Jill Stein", "Other"), (5, "Cornel West", "Other"), (6, "Chase Oliver", "Other"), (8, "Other", "Other"), (9, "Did not vote for President", "NA")]
R += block("CC24_410", "PRES_CANDIDATE_rc", "Pres vote post", pres)
R += block("CC24_410", "PRES_PARTY_rc", "Pres vote post", [(c, e, {1: "Democrat", 2: "Republican", 9: "NA"}.get(c, "Other")) for c, e, _ in pres])
def slots(off, k, f, suf): return [(i, f"${off}Cand{i}Name ($" + f"{off}Cand{i}Party)", f"{off}Cand{i}{f}{suf}") for i in range(1, k + 1)]
sen_tail = [(5, "Other", "Other"), (6, "I did not vote in this race", "NA"), (7, "I did not vote", "NA"), (8, "Not sure", "NA")]
R += block("CC24_411", "SENATOR_CANDIDATE_rc", "Senate vote post", slots("Sen", 3, "Name", "_post") + sen_tail)
R += block("CC24_411", "SENATOR_PARTY_rc", "Senate vote post", slots("Sen", 3, "Party", "_post") + sen_tail)
R += block("CC24_365_voted", "SENATOREARLY_rc", "Senate vote", [(1, "$SenCand1Name ($SenCand1Party)", "Cand1"), (2, "$SenCand2Name ($SenCand2Party)", "Cand2"), (3, "$SenCand3Name ($SenCand3Party)", "Cand3"), (7, "Other", "Other"), (8, "I'm not sure", "NA"), (9, "I didn't vote in this election", "NA")])
R += block("CC24_411b", "SENATOR2_rc", "Senate vote 2nd race post", [(1, "$SenCand1Name2 ($SenCand1Party2)", "Cand1"), (2, "$SenCand2Name2 ($SenCand2Party2)", "Cand2"), (7, "Other", "Other"), (8, "I did not vote in this race", "NA"), (9, "I did not vote", "NA"), (10, "Not sure", "NA")])
R += block("CC24_365b_voted", "SENATOR2EARLY_rc", "Senate vote 2nd race", [(1, "$SenCand1Name2 ($SenCand1Party2)", "Cand1"), (2, "$SenCand2Name2 ($SenCand2Party2)", "Cand2"), (7, "Other", "Other"), (8, "I'm not sure", "NA"), (9, "I didn't vote in this election", "NA")])
house_tail = [(10, "Other", "Other"), (11, "I did not vote in this race", "NA"), (12, "I did not vote", "NA"), (13, "Not sure", "NA")]
R += block("CC24_412", "HOUSE_rc", "House vote post", slots("House", 5, "Name", "_post") + house_tail)
R += block("CC24_412", "HOUSE_CANDIDATE_rc", "House vote post", slots("House", 5, "Name", "_post") + house_tail)
R += block("CC24_412", "HOUSE_PARTY_rc", "House vote post", slots("House", 5, "Party", "_post") + house_tail)
gov_tail = [(4, "Other", "Other"), (5, "I did not vote in this race", "NA"), (6, "I did not vote", "NA"), (7, "Not sure", "NA")]
R += block("CC24_413", "GOV_CANDIDATE_rc", "Governor vote post", slots("Gov", 3, "Name", "_post") + gov_tail)
R += block("CC24_413", "GOV_PARTY_rc", "Governor vote post", slots("Gov", 3, "Party", "_post") + gov_tail)
st_tail = [(4, "Other", "Other"), (5, "Not sure", "NA")]
R += block("CC24_414a", "AG_CANDIDATE_rc", "State Vote - AG", slots("Att", 3, "Name", "") + st_tail)
R += block("CC24_414a", "AG_PARTY_rc", "State Vote - AG", slots("Att", 3, "Party", "") + st_tail)
R += block("CC24_414b", "SECSTATE_CANDIDATE_rc", "State Vote - SOS", slots("Sec", 3, "Name", "") + st_tail)
R += block("CC24_414b", "SECSTATE_PARTY_rc", "State Vote - SOS", slots("Sec", 3, "Party", "") + st_tail)
leg = [(1, "Democratic candidate", "Democrat"), (2, "Republican candidate", "Republican"), (3, "Other candidate", "Other"), (4, "Did not vote in this race", "NA"), (5, "There was no race for this office", "NA")]
R += block("CC24_415c", "ST_SENATOR_PARTY_rc", "Vote State legislature -- $inputstate State Senate", leg)
R += block("CC24_415d", "ST_REP_PARTY_rc", "Vote State legislature -- $LowerChamberName", leg)
R += block("CC24_368", "VOTERES_rc", "Residency", [(1, "Less than 1 month", "Less than 1 year"), (2, "2 to 6 months", "Less than 1 year"), (3, "7 to 11 months", "Less than 1 year"), (4, "1 to 2 years", "1-2 years"), (5, "3 to 4 years", "3-4 years"), (6, "5 or more years", "5 years or longer")])
R += block("CC24_401", "VOTED_rc", "Voted in 2024 General election", [(1, "I did not vote in the election this November.", "Did not vote"), (2, "I thought about voting this time – but didn't.", "Did not vote"), (3, "I usually vote, but didn't this time.", "Did not vote"), (4, "I attempted to vote but did not or could not.", "Did not vote"), (5, "I definitely voted in the November 2024 General Election.", "Voted")])
with open(f"{OUT}/codebook24_vote_rows_draft.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["Mother.variable", "Variable.name", "Variable.label", "Codes", "Existing.labels", "New.labels"]); w.writerows(R)
print(len(H), "hits;", len(R), "codebook rows")
