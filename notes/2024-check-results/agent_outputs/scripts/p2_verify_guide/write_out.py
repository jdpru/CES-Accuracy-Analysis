import csv, sys, os
out = sys.argv[1]
SA = 'p1_2_guide'
G = 'guide2024 (US_ces_guide_other.pdf)'
V = []
def v(ref, verdict, corr, ev, notes=''):
    V.append([SA, ref, verdict, corr, ev, notes])

# ---- headline claims ----
v('HEADLINE 1: President-2024 in post-stratification -> Primary', 'CONFIRMED', '',
  f'{G} p.17: post-stratified by ... "2020 Presidential vote choice, and 2024 Presidential vote choice as needed"; p.18: "presidential vote is used in the weighting process". AHQ l.198-208: Primary = Stage1 OR PostStrat; figuresHQ cell 9 adds Matching.',
  '"as needed" is undefined, but rule 20 (describe what the guide prints) gives PostStrat TRUE. Even without the 2024 item, the 2020 vote alone would make President PS TRUE under the project mapping to "Presidential vote, prior election" (same convention as 2020 row).')
v('HEADLINE 2: Senate and Governor in the state-level adjustment', 'CONFIRMED', '',
  f'{G} p.17: "post-stratified across states and statewide political races (for governor and senator)". Sentence identical to 2020 p.16.',
  'AG/SoS not named; draft correctly leaves them FALSE.')
v('HEADLINE 3: 2020 turnout in no 2024 stage; Turnout Primary(2022) -> Secondary(2024)', 'CONFIRMED', '',
  f'2022 guide pp.15-16: weighted to frame "on gender, age, race, Hispanic origin, education level, and 2020 presidential vote choice and turnout" (repo CSV 2022 Voting Turnout Stage1=TRUE). {G}: grep of full text for turnout/vote history/voted/g2020/modeled/NEP finds turnout only in the vote-validation section (p.21, TS_g2024 turnout measures) and "vote history data" (p.20, validation). Frame p.16 attaches registration only (2020/2022 CPS); frame distributions/moments p.17 are ACS demographics; PS list has registration, not turnout. Matching list (p.16) = registration x age x race x gender x education.',
  'Only generic boilerplate p.14 "variables ... available in consumer and voter databases" could hint at vote history; it names none, so rule 20 -> not documented. Turnout is not in matching either, so Secondary also under figuresHQ cell 9 (matching OR weighting). Note 2020 Turnout was already Secondary in repo CSV, so 2024 reverts to 2020 status.')
v('HEADLINE 4: common-weight cap 15; commonpostweight max 14.69, mean 1, non-missing exactly tookpost==2 (49,432)', 'CONFIRMED', 'commonpostweight max 14.692639; sum 49432.000; commonweight max 14.897042 (n 60,000)',
  f'{G} p.17: "Weights larger than 15 in the common content were trimmed". ces24.parquet: commonpostweight n=49,432, mean 1.000000, sd 1.712079, min 9.795e-05, max 14.692639, 0 cases >15; non-missing iff tookpost==2 (True for all 60,000 rows); tookpost 2=49,432, 1=10,568 (guide p.28 Yes 49,432).', '')
v('HEADLINE 5: Table 3 RMSEs 2.05/1.97/3.06/3.67/3.15 and fit to CES_Reported_Errors.xlsx', 'CONFIRMED', '',
  f'{G} p.18 Table 3 Root MSE (Std. Error): President 2.05, U.S. Senate 1.97, Governor 3.06, State Attorney General 3.67, Secretary of State 3.15; Fig.1 p.19 prints 2.0/2.0/3.1/3.7/3.1. Measure: across-state root mean squared difference between CES and actual Democratic % of the two-party vote (pp), vvweight_post, validated voters with a TargetSmart vote record, items CC24_410, CC24_411+CC24_411b, CC24_413, CC24_414a/b. CES_Reported_Errors.xlsx Sheet1 cols Year|Race|RMSE (cols D-G empty); Race labels exactly President, U.S. Senate, Governor, Attorney General, Secretary of State (no trailing spaces); 2020 rows (1.96, 2.73, 1.92, 1.92, 5.33) and 2022 rows (2.42, 2.74, 3.14, 4.43) equal the 2020/2022 guide Table 3 Root MSE column exactly.',
  'Same concept as earlier rows. Guide measure differs from the paper (two-party Dem share, vvweight_post, validated voters, pools the 2nd Senate race CC24_411b = NE only, 266 resp.; 2020 guide also pooled CC20_411b). "State Attorney General" -> "Attorney General" as in earlier years.')
v('HEADLINE 6: dispositions, pool, RR1, N, field dates, p.14 conflict, file times', 'CONFIRMED', 'RR3 with unrounded e=0.964433 is 0.33941 (0.33951 with e=0.964); both print 0.339',
  f'{G} pp.10-12: I 97,072; P 9,768; R 3,006; UH 182,654 (3.19); NE 4,051 (4.10); total 296,551 (sums). RR1 = I/(I+P+R+NC+O+UH+UO) = 97072/292500 = 0.33187 -> 0.332. Pool 78,247 (p.16). N 60,000 (p.6, p.14; file 60,000 rows). p.6: Oct 1-Nov 4 and Nov 6-Dec 10. p.14: "interviewed in September-October 2024" (2020 p.13 wording; 2022 said September-November). File: starttime min 2024-10-01 19:59:59, endtime max 2024-11-04 16:49:35; starttime_post min 2024-11-06 23:34:43, endtime_post max 2024-12-10 17:55:26 (n 49,432). No September interviews -> p.14 wrong, p.6 and file agree.',
  'Timezone of starttime not documented; any US offset keeps the dates within Oct 1-Nov 4 / Nov 6-Dec 10.')
v('HEADLINE 7: 2024 frame/weighting text = 2020 text with years changed; "two frames" with one described; vv paragraph from 2022 citing undescribed "politically representative frame"', 'CONFIRMED', '',
  f'Own sentence diff (scripts/p2_verify_guide/sdiff.py) of {G} pp.16-17 vs 2020 pp.15-16 and 2022 pp.15-16: "YouGov employed a combination of two frames." ratio 1.000 vs 2020; ACS 2019->2023 (+4), presidential 2016/2020->2020/2024 (+4), CPS 2018/2020->2020/2022 (+2), pool 74,099->78,247; panel list (Dynata, Critical Mix, Prodege) = 2020 (2022: Dynata, Disqo, Prodege, Generation Lab); moments, PS state sentence, trim 15/7 = 2020 verbatim. Only one frame (2023 ACS) described. vv paragraph (TargetSmart voter file ... "registered voters in the politically representative frame" ... max 15) = 2022 p.16 verbatim (ratio 0.995-1.0); 2020 said Catalist / "according to the 2020 CPS" / 16.311. "politically representative" appears nowhere else in the 2024 guide.',
  'Nuance: the CPS years were advanced by 2 (latest available CPS), not mechanically by 4, so the text was edited rather than purely find-replaced; the panel list could be stale or accurate (cannot tell). Hit row 3 lists "Catalist->TargetSmart" among 2020 edits; really that whole paragraph is the 2022 paragraph (row 4 says so).')
v('HEADLINE 8: TS_2024gvm named, variable is TS_g2024', 'CONFIRMED', '',
  f'{G} p.18 "limiting the analysis to validated voters using TS_2024gvm"; p.20 lists TS_g2024; ces24.parquet has TS_g2024 and no column containing "gvm" (TS_ vars: TS_g2024, TS_voterstatus, TS_p2024, TS_p2024_party, TS_pp2024, TS_pp2024_party, TS_state, TS_partyreg). 2020 guide used CL_2020gvm; 2022 used TS_g2022.', 'Hybrid of the 2020 name pattern and 2022 vendor prefix.')
v('HEADLINE 9: vv weights stated max 15; file 15.09/15.18', 'CONFIRMED', '',
  f'{G} p.17 "The vote validation weights take on a maximum value of 15". File: vvweight n 39,800 max 15.093336 (40 >15); vvweight_post n 35,997 max 15.177642 (75 >15).',
  'Sentence first appears in 2022 guide; the 2022 file also exceeds it (vvweight 15.017, vvweight_post 15.037), so under rule 20 the carried-forward 15 is a 2022 figure; see new_hits.')
v('HEADLINE 10: 19-row stage CSV draft vs guide (rule 20) and repo schema', 'CONFIRMED', '',
  'Header identical to REPO/data/misc./ces_weighting_stage_variables.csv (Year,Variable,Guide_Variable,Used_in_Target_Strata,Used_in_Matching,Used_in_Stage1_Weighting,Stage1_Weighting_Method,Used_in_PostStratification,Notes); same 19 Variables and Guide_Variable strings as 2022 rows. All 19 rows checked below; no TRUE/FALSE flag disagrees with the guide.',
  'Repo file is ordered by Variable then Year (171 rows = 19 x 9); the 2024 rows must be inserted after each 2022 row, not appended as a block (cosmetic; AHQ only checks duplicates). Target strata: draft uses FALSE for undocumented, matching the repo 2018-2022 convention (FALSE in CSV + figuresHQ cell 19 undocumented_stage_years), not a blank "unknown"; harmless because Target_Strata enters neither AHQ Variable_Type nor figuresHQ Primary.')

# ---- stage CSV rows ----
stage = {
 'Age Group':('TRUE matching (p.16 list), TRUE Stage1 (frame dists + moments p.17), TRUE PS (p.17)', ''),
 'Sex':('Gender in matching, frame dists, moments, PS', ''),
 'Hispanic Origin':('In frame dists (first sentence) not moments -> Stage1 TRUE (rule 20 first sentence); not in matching list or PS', 'Matches repo 2022 row'),
 'Education':('In matching, frame dists, moments, PS', ''),
 'Family Income':('Not named at any stage pp.14-17', ''),
 'Employment Status':('Not named at any stage', ''),
 'Union Membership':('Not named', ''),
 'Veteran Status':('Not named', ''),
 'Residence Duration':('Not named', ''),
 'Voting Turnout':('Not named at any stage (see HEADLINE 3); all FALSE -> Secondary', '2022 had Stage1 TRUE'),
 'Voting Method':('Not named', ''),
 'President':('PS lists 2020 and 2024 presidential vote; not in 2024 frame dists/moments (2022 had both) -> Stage1 FALSE, PS TRUE', ''),
 'U.S. Senate':('PS statewide races (governor and senator)', ''),
 'U.S. House':('Not named', ''),
 'Governor':('PS statewide races (governor and senator)', ''),
 'Attorney General':('Not named in any stage; only in Table 3 accuracy (p.18)', ''),
 'Secretary of State':('Not named in any stage; only in Table 3', ''),
 'State Senator':('Not named', ''),
 'State Representative':('Not named', ''),
}
for k,(ev,n) in stage.items():
    v(f'A3 stage CSV row 2024 {k}', 'CONFIRMED', '', f'{G} pp.16-17: {ev}. Stage1 method "Entropy balancing" p.16.', ('Target_Strata FALSE = repo convention for undocumented (rule 20 would say unknown). ' + n).strip())

# ---- hits.csv rows ----
H = [
 ('row0 A1 fyi: guide prints no weight codebook stats; file stats', 'CONFIRMED', '', 'grep of guide2024.txt for "weight": only pp.15-19 methods text and p.17 table; no N/mean/SD/min/max for any weight. Own stats equal the hit to 6 dp (commonweight max 14.897042, cpw 14.692639, vvweight 15.093336, vvweight_post 15.177642; all means 1.000000).', ''),
 ('row1 A1 fyi: vv max 15 stated, carried from 2022', 'CONFIRMED', '', 'p.17 sentence = 2022 p.16 verbatim; 2020 p.16 said 16.311. File >15 counts 40 / 75 confirmed.', '2022 file also >15 (15.017/15.037): new_hits.'),
 ('row2 A1 fyi: common-weight cap 15 consistent', 'PARTLY', 'manuscript line is l.795 at faab40f, not l.799', 'p.17 trim sentence identical 2020/2022/2024; cpw max 14.692639, sum 49,432.', 'Appendix A sentence "The largest value of the weight used in each released file was ..." is at manuscript.tex l.795.'),
 ('row3 A2 decision: pp.16-17 = 2020 text with years advanced', 'CONFIRMED', '', 'See HEADLINE 7. Supp F item 12 currently lists 2016, 2018, 2020 (supplementary_material.tex l.508).', 'Minor: "Catalist->TargetSmart" is not a 2020 edit; the vv paragraph is 2022 verbatim. CPS advanced +2, not +4. Decision question stands.'),
 ('row4 A2 fyi: vv paragraph verbatim 2022, cites undescribed politically representative frame', 'CONFIRMED', '', 'See HEADLINE 7.', ''),
 ('row5 A2 fyi: field dates p.6 vs p.14; file agrees with p.6', 'CONFIRMED', '', 'See HEADLINE 6.', ''),
 ('row6 A2 fyi: "differs from previous cycles" vvweight sentence stale', 'CONFIRMED', '', 'Sentence present in 2020 p.16, 2022 p.16, 2024 p.17; ces22.parquet vvweight missing 18,325 of 60,000.', ''),
 ('row7 A2 fyi: post-stratified (2020 wording) vs 2022 raking', 'CONFIRMED', '', '2024 p.17 "were then post-stratified by"; 2022 p.16 "adjusted by iterative proportional fitting (raking)"; Supp l.431 "In 2022, the weights were instead raked".', ''),
 ('row8 A3 fyi: Hispanic origin in frame dists, not moments; turnout in neither', 'CONFIRMED', '', 'p.17 two sentences as quoted. Supp F item 5 years 2018--2022 (l.501).', ''),
 ('row9 A3 fyi: completed vs matched cases weighted', 'CONFIRMED', '', 'p.16 "The matched cases and the frame were combined" then "the completed cases were weighted to the sampling frame". Supp F item 10 2018--2022.', ''),
 ('row10 A3 fyi: frame vs matching vs invitation cells', 'CONFIRMED', '', 'p.16 frame: age, race, gender, education, Hispanic origin + CPS registration; invitation cells add region, sample source; matching: registration x age x race x gender x education; no distance function printed (p.15 generic only).', ''),
 ('row11 A4 fyi: interactions unspecified', 'CONFIRMED', '', 'p.17 "plus their interactions".', ''),
 ('row12 A4 fyi: target strata undocumented', 'CONFIRMED', '', 'p.16 "stratified sampling ... with selection within strata" names no strata; p.14 promises "Details on how the target sample is drawn are provided below" (boilerplate also in 2020 and 2022) but none follow.', ''),
 ('row13 A4 fyi: second frame undescribed', 'CONFIRMED', '', 'p.16.', ''),
 ('row14 A4 fyi: born-again target source', 'CONFIRMED', '', 'p.17 lists "born again" status; no source anywhere in pp.14-19.', ''),
 ('row15 A4 fyi: no source/definition for presidential, registration, statewide targets', 'CONFIRMED', '', 'p.17; manuscript l.462 sentence exists as cited.', ''),
 ('row16 A4 fyi: post-weight construction undescribed', 'CONFIRMED', '', 'p.17 table only.', ''),
 ('row17 A4 fyi: quality controls undescribed', 'CONFIRMED', '', 'p.16.', ''),
 ('row18 A4 fyi: incentives undocumented', 'CONFIRMED', '', 'grep "incentive|points|reward|compensat" in guide2024.txt: only l.832 (turnout-validation prose) and a policy item.', ''),
 ('row19 A4 fyi: language not stated', 'CONFIRMED', '', 'grep english/spanish/language in guide2024.txt: only Hispanic-origin items; questionnaires: only Hispanic-origin item text; no language variable in ces24_varlist.txt.', ''),
 ('row20 A4 fyi: disposition base not stated', 'CONFIRMED', '', 'pp.10-13 AAPOR calculator has a single "2024 CES" column; no panel named.', ''),
 ('row21 A4 decision: "administered in English"', 'CONFIRMED', '', 'manuscript.tex l.789 "administered in English" as cited; evidence as row 19.', 'Legitimate decision; no rule settles it.'),
 ('row22 A5 decision: 2023 ACS PUMS release after Oct 1 field start', 'UNVERIFIABLE', '', 'No release date in any local file; outside knowledge only (agent flagged it as such). p.16 says completed interviews "were then matched to the target frame", i.e. matching after interviewing, so the cited ACS may postdate field start without contradiction.', 'If pursued, apply consistently: 2020 guide cites the 2019 ACS with fieldwork from Sept 29, 2020, the same structure, and the paper does not flag it. CPS 2020/2022 predate 2024 field, so Supp F item 15 does not recur (confirmed).'),
 ('row23 A5 fyi: weighted sum vs weighted Euclidean', 'CONFIRMED', '', 'p.15 "weighted sum of the individual distance functions"; p.16 "weighted Euclidean distance metric".', 'Without a printed d(x,y) it cannot be shown to be a mislabel (squared d would make it Euclidean-like); agent already keeps Supp F item 16 at 2008-2016.'),
 ('row24 A5 fyi: MSE vs SE wording; SE formula has sqrt in PDF', 'CONFIRMED', '', 'p.18 sentence verbatim in 2020 and 2022 guides; p.19 rendered image shows SE = sqrt(p(1-p)/n_eff).', ''),
 ('row25 A5 fyi: TS_2024gvm', 'CONFIRMED', '', 'See HEADLINE 8.', ''),
 ('row26 A5 fyi: cover date April 2025 vs Release 2 Aug 18 2025', 'CONFIRMED', '', 'p.1 cover "April 2025", footnote "Data Release 2 occured on August 18, 2025"; p.20 matching "June and July 2025"; pdfinfo CreationDate 2025-09-03.', ''),
 ('row27 A6 decision: completes 97,072 > pool 78,247, unlike 2020/2022', 'CONFIRMED', '', '2020 guide I=60,466 vs pool 74,099; 2022 I=64,957 vs 80,233; 2024 I=97,072 vs 78,247 (diff 18,825 = 19.4% of I). Supp E l.434 rests the YouGov-only inference on that pattern, as stated.', ''),
 ('row28 A6 fyi: RR1 and other rates recompute', 'CONFIRMED', 'RR3 with unrounded e = 0.33941', 'Own recompute: RR1 0.33187, RR2 0.36526, e 0.96443, COOP1 0.88371, CON1 0.37554, REF1 0.01028.', ''),
 ('row29 A6 fyi: tookpost codes, weight non-missing patterns', 'CONFIRMED', '', 'cpw non-missing iff tookpost==2; vvweight iff TS_voterstatus non-missing; vvweight_post iff both (all True); guide p.28 tookpost Yes 49,432.', ''),
 ('row30 A4 fyi: President-2024 Primary', 'CONFIRMED', '', 'See HEADLINE 1.', ''),
 ('row31 A4 fyi: Gov/Senate Primary; Turnout -> Secondary', 'CONFIRMED', '', 'See HEADLINES 2-3.', 'figuresHQ cell 56 analysis_years = 2008-2022, so its switching-variable assertions do not see 2024 until extended; they would hold.'),
 ('row32 A1 fyi: Table 3 values; add 5 xlsx rows', 'CONFIRMED', '', 'See HEADLINE 5. Bias column 0.39, 0.53, 1.12, 1.27, 0.51 confirmed.', ''),
]
for r in H: v(*r)

os.makedirs(out, exist_ok=True)
with open(os.path.join(out,'verdicts.csv'),'w',newline='') as f:
    w = csv.writer(f); w.writerow(['source_agent','hit_ref','verdict','corrected_values','evidence','notes']); w.writerows(V)

NH = [
 ['A1', 2022, '', '', '', '', '2022 guide p.16: "The vote validation weights take on a maximum value of 15 in the common content dataset." ces22.parquet: vvweight max 15.0172751, vvweight_post max 15.0370306 (and commonpostweight max 15.5040478 > the stated trim at 15, already disclosed as "15.5 (2022)" in manuscript l.795). So the 15 the 2024 guide repeats was already inexact in its first year.', 'fyi', 'rule 20 (report a carried-forward figure only for the first year it appears)', '', 'none (disclose); catalog section 5 list. Do not cite 15 as a vv maximum for 2022 or 2024'],
 ['A2', 2024, '', '', '', '', f'{G} p.16: CPS years moved 2018/2020 (2020 guide) -> 2020/2022 (+2) while ACS and presidential years moved +4 and the "two frames"/panel sentences are 2020 verbatim. The frame text was edited, not only find-replaced; the stale-text finding should say "the 2020 text with years updated", not imply a mechanical copy.', 'fyi', 'rule 20 (describe what the guide prints)', '', 'Wording note for the new Section F item proposed in p1_2_guide row 3'],
 ['A1', 2024, '', 'U.S. Senate', '', '', f'{G} p.18: the guide Senate RMSE (1.97) pools CC24_411 and CC24_411b (2nd Senate race; non-missing for 266 respondents, all inputstate_post=31 NE). The paper drops SENATOR2 items (rule 3). The 2020 guide pooled CC20_411b too, so the xlsx concept is unchanged across years.', 'fyi', 'rule 3', '', 'none (disclose if the paper compares its Senate RMSE with the guide figure)'],
]
with open(os.path.join(out,'new_hits.csv'),'w',newline='') as f:
    w = csv.writer(f); w.writerow(['check_id','year','state','office','district','candidates','evidence','severity','rule_applied','decision_needed','proposed_action']); w.writerows(NH)
from collections import Counter
print(Counter(r[2] for r in V), len(V))
