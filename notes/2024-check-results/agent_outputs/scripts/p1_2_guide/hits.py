import csv, sys
G = "guide2024 (US_ces_guide_other.pdf)"
H = []
def h(cid, sev, ev, rule="", q="", act="", office="", state="ALL"):
    H.append([cid, 2024, state, office, "", "", ev, sev, rule, q, act])

# A1
h("A1","fyi", f"{G} prints no codebook summary (N/mean/SD/min/max) for commonweight, commonpostweight, vvweight or vvweight_post: grep of pp.27-95 finds no entry for any weight; the 2022 guide has none either, so the 5-significant-figure comparison has nothing to compare. File (ces24.parquet): commonweight n=60000 mean=1 sd=1.459004 min=0.000113778 max=14.897042; commonpostweight n=49432 mean=1 sd=1.712079 min=0.0000979509 max=14.692639; vvweight n=39800 mean=1 sd=1.199691 min=0.000875754 max=15.093336; vvweight_post n=35997 mean=1 sd=1.358850 min=0.000101184 max=15.177642.",
  "rule 20 (describe what the guide prints)", "", "none (disclose); use the file statistics wherever the paper cites 2024 weight properties")
h("A1","fyi", f"{G} p.17: 'The vote validation weights take on a maximum value of 15 in the common content dataset.' This sentence is identical to 2022 guide p.16 (2020 p.16 said 16.311). File: vvweight max 15.093336 (40 cases >15); vvweight_post max 15.177642 (75 cases >15). The stated maximum differs from the file and appears carried forward from 2022.",
  "rule 20 (report a carried-forward figure only for its first year)", "", "none (disclose); do not cite 15 as the 2024 vv maximum. The paper uses commonpostweight, so the analysis is unaffected")
h("A1","fyi", f"{G} p.17: 'Weights larger than 15 in the common content were trimmed and the final weights normalized to equal sample size' (same sentence in 2020 p.16 and 2022 p.16). File commonpostweight max 14.692639 <= 15; mean 1.000000; sum 49432 = n. commonweight max 14.897042. Consistent with the cap.",
  "", "", "Appendix A (manuscript l.799): add the 2024 largest value '14.7 (2024)' for commonpostweight")

# A2
h("A2","decision", f"{G} pp.16-17 (Sampling Frame and Matching; Weighting) is the 2020 guide's text (2020 pp.15-16) with years advanced: ACS 2019->2023, CPS '2018 and 2020'->'2020 and 2022', presidential vote '2016 ... 2020'->'2020 ... 2024', pool 74,099->78,247, Catalist->TargetSmart. Sentences identical to 2020 (difflib ratio 1.0): 'YouGov employed a combination of two frames.' (only one frame is then described); 'The sample drawn for the CES were chosen from the YouGov Panel, along with the Dynata, Critical Mix, and Prodege panels using a six-way cross-classification ...' (2022 p.15 named Dynata, Disqo, Prodege, Generation Lab); 'The moment conditions included age, gender, education, race, plus their interactions.'; 'Additionally, for the common content, the weights were post-stratified across states and statewide political races (for governor and senator).'; trim at 15 and 7. The 2022 'modeled frame' (2022 p.15) and 'raking' (2022 p.16) are gone. Full sentence diff: out/p1_2_guide/a2_sentence_diff.csv.",
  "rule 20 (describe what the guide prints)", "Should the paper add 2024 to Supp F item 12 ('two frames', second frame undescribed) and add a new Section F item saying the 2024 frame, panel and weighting text repeats the 2020 text, so the change from 2022's modeled frame and raking can't be confirmed? (inventory decision 11)",
  "Describe 2024 as printed (2023 ACS frame; Dynata, Critical Mix, Prodege; entropy balancing then post-stratification). Extend Supp F item 12's years to 2016, 2018, 2020, 2024; draft the new item if JD agrees")
h("A2","fyi", f"{G} p.17 vote-validation paragraph is verbatim 2022 p.16: '... representative of registered voters (using the sample of registered voters in the politically representative frame).' The 2024 guide never describes a 'politically representative' frame. Its frame is the 2023 ACS with CPS registration (p.16), and 'politically representative' appears nowhere else in pp.14-17.",
  "rule 20 (describe what the guide prints)", "", "none (disclose); vvweight is not used in the analysis. Optionally add it to the new Section F item as evidence of splicing")
h("A2","fyi", f"Field dates conflict within {G}: p.6 says 'The pre-election wave ... was in the field from October 1 to November 4; the post-election wave ... from November 6 to December 10.' p.14 says 'interviewed in September-October 2024 (for pre-election data)', which is 2020's phrasing (2020 p.13). File: starttime 2024-10-01 19:59:59 to endtime 2024-11-04 16:49:35; starttime_post 2024-11-06 23:34:43 to endtime_post 2024-12-10 17:55:26. The file agrees with p.6.",
  "rule 20 (where two sentences conflict, take the first)", "", "Table 5 (figuresHQ cell 21): 2024 pre 'Oct.\\ 1--Nov.\\ 4', post 'Nov.\\ 6--Dec.\\ 10'")
h("A2","fyi", f"{G} p.17: 'This approach differs from previous cycles when all respondents received a value for vvweight ...' is identical to the 2020 and 2022 guides (p.16). It is stale for 2024: the 2022 file already has vvweight missing for 18,325 of 60,000 (ces22.parquet).",
  "rule 20", "", "none (disclose)")
h("A2","fyi", f"{G} p.17 says the frame-weighted weights 'were then post-stratified by ...', the 2020 wording. The 2022 guide p.16 says 'adjusted by iterative proportional fitting (raking)'. Supp E's Post-Stratification paragraph says 'In 2022, the weights were instead raked'.",
  "rule 20 (describe what the guide prints)", "", "Supp E Post-Stratification paragraph: add 'In 2024, the guide again describes post-stratification, on the 2020 variables (2020 and 2024 presidential vote)'; Appendix A 'raking in 2022' stays")

# A3
h("A3","fyi", f"{G} p.17: the frame-distribution sentence ('weighted to match the distributions of the 2023 ACS on gender, age, race, Hispanic origin, and education level') includes Hispanic origin, but the moment conditions ('age, gender, education, race, plus their interactions') do not. Supp F item 5 recurs for 2024. Turnout is in neither list, unlike 2022.",
  "rule 20 (where two sentences conflict, take the first)", "", "Draft stage CSV: Hispanic Origin 2024 Used_in_Stage1_Weighting=TRUE. Supp F item 5 and Table F summary: years '2018--2024'")
h("A3","fyi", f"{G} p.16 'the completed cases were weighted to the sampling frame using entropy balancing', while the sentence before says 'The matched cases and the frame were combined'. Supp F item 10 recurs.",
  "rule 20", "", "Supp F item 10 and summary table: years '2018--2024'")
h("A3","fyi", f"{G} p.16: frame contents (age, race, gender, education, Hispanic origin from the ACS; registration from the CPS) vs. the matching list (registration x age x race x gender x education). Hispanic origin is on the frame but not in matching. The invitation cells (age x gender x race x education x region x sample source) add region and sample source, which no later stage uses. Registration is in matching and post-stratification (p.17) but not in the frame distributions or moment conditions. Same pattern as 2018-2022. The guide prints no distance function, so the matching list can't be checked against distance terms.",
  "rule 20", "", "none (disclose); the matrix is in summary.md")

# A4
for item, ev, act in [
 ("interactions unspecified (Supp F item 6)", "p.17 'plus their interactions' does not say which interactions", "Supp F item 6 years '2014--2024'"),
 ("target-sample strata undocumented (Supp F item 11)", "pp.14-16 describe stratified frame construction with unnamed strata, but not the target-sample draw", "figuresHQ cell 19 undocumented_stage_years: add (2024, 'Target strata'); Supp F item 11 years '2018--2024'"),
 ("second frame and how the two frames combine (Supp F item 12)", "p.16 'combination of two frames'; only the 2023 ACS frame is described", "Supp F item 12 years add 2024"),
 ("no source for the born-again target (Supp F item 9)", "p.17 lists 'born again' status for post-stratification; neither the ACS nor the CPS measures it, and no source is named", "Supp F item 9 years '2018--2024'"),
 ("no source or definition for the presidential, registration and statewide-race targets", "p.17 names 2020 and 2024 presidential vote ('as needed'), registration, and governor/senator races, but gives no source, says nothing on two-party vs. all-candidate shares, and does not explain 'as needed'", "manuscript l.462 'documentation does not clarify what these outcomes refer to' already covers this; extend to 2024"),
 ("post-election weight construction undescribed (Supp F item 17)", "p.17 table defines commonpostweight as 'Answered both waves', with no construction", "Supp F item 17 years '2016--2024'"),
 ("quality controls undescribed", "p.16 '(numbering 78,247, after quality controls were applied)'", "none (disclose); Appendix A already says this"),
 ("incentives undocumented", "no mention in pp.6-23", "none (disclose); Appendix A already says this"),
 ("language of administration not stated", "no language statement in pp.1-27; questionnaire2024_pre/post.txt contain no Spanish text and no language/translation field; ces24 has no language variable", "see the Q4 decision row"),
 ("disposition reporting base not stated", "pp.10-13 AAPOR table names no panels; see the A6 row", "see the A6 row"),
]:
    h("A4","fyi", f"{G}: {item}. Evidence: {ev}.", "rule 20 (mark an undocumented step as unknown)", "", act)
h("A4","decision", f"{G} never states the survey language: no language sentence in pp.1-27, no Spanish wording in questionnaire2024_pre.txt or questionnaire2024_post.txt (no '¿', 'Usted' or 'elecci'), and no language variable among the 694 columns of ces24.parquet. Manuscript App A l.789 says 'administered in English' for all years.",
  "rule 20 (mark an undocumented step as unknown)", "Keep 'administered in English' for 2024 on the strength of the English-only questionnaire, or reword it to 'questionnaires published in English; the guides do not state the language of administration'?",
  "Recommend the reword (it is accurate for every year); otherwise keep it and cite the questionnaire")

# A5
h("A5","decision", f"{G} p.16: the frame was drawn 'from the full 2023 ACS citizen sample ... (using the person weights on the public use file)', and pre-election fieldwork began October 1, 2024 (p.6; file starttime min 2024-10-01). OUTSIDE KNOWLEDGE, NOT VERIFIED FROM FILES: the Census Bureau released 2023 ACS 1-year estimates in mid-September 2024 and, I believe, the 1-year PUMS in mid-to-late October 2024, which would be after field start. Matching of completed interviews (p.16) and weighting happen after field, so the 2023 PUMS could have been used there even if the target draw used something else. CPS 2020 and 2022 (p.16) predate the field period, so the Supp F item 15 problem does not recur.",
  "", "Confirm the 2023 ACS 1-year PUMS release date. If it is after Oct 1, 2024, add 2024 to a Supp F timing item (like item 15)?", "Check the Census release schedule; otherwise none (disclose)")
h("A5","fyi", f"{G} p.15 defines the overall distance as 'a weighted sum of the individual distance functions', but p.16 calls it 'a weighted Euclidean distance metric'. This is the same mislabel as Supp F item 16, but no function is printed for 2018-2024.",
  "rule 20", "", "none (disclose); Supp F item 16 stays 2008-2016 because it rests on printed functions")
h("A5","fyi", f"{G} p.18: 'The Mean Squared Error is approximately the same size as the theoretically derived Sampling Standard Error', which compares MSE with an SE. Table 3 compares 'Root MSE (Std. Error)' with 'Expected Std. Error'. The label does not match the formula; the text is unchanged since 2020/2022. The p.19 SE formula is correct in the PDF (sqrt present; the text extract dropped it).",
  "", "", "none; Table 12 uses the Root MSE column")
h("A5","fyi", f"{G} p.18 restricts the accuracy analysis to 'validated voters using TS_2024gvm'. No such variable exists in the guide's validation list (p.20: TS_g2024) or in ces24.parquet (TS_g2024 present). The name follows the 2020 'CL_2020gvm' pattern.",
  "", "", "none (disclose); mention it to the A8 agent")
h("A5","fyi", f"{G} cover (p.1) is dated 'April 2025', but its footnote cites Data Release 2 on August 18, 2025, and p.20 says vote-validation matching 'was performed in June and July 2025'. The guide is the Release 2 version under a stale cover date.",
  "", "", "Cite the guide as the Release 2 version (2025) in CESBib.bib")

# A6
h("A6","decision", f"{G} p.10 AAPOR dispositions: I=97,072 complete, P=9,768, R=3,006, UH=182,654 (3.19 'Nothing returned'), NE=4,051; total 296,551 (all sum correctly). Matching pool (p.16) = 78,247; released N = 60,000 (pp.6, 14; file 60,000). Completes exceed the pool, the reverse of 2020 (60,466 < 74,099) and 2022 (64,957 < 80,233), on which Table 5's note and Supp E rest their claim that 2020 and 2022 'appear to' be YouGov-only. 2024 is either pooled YouGov plus vendors, with 18,825 (19.4%) removed by quality controls, or something else; the guide names no panels in the AAPOR table.",
  "rule 20 (describe what the guide prints)", "How should Table 5's note and Supp E describe the 2024 completion-rate base? Suggest: 'the 2024 guide does not identify which panels the dispositions cover; its completes (97,072) exceed the matching pool (78,247)'.",
  "Edit figuresHQ cell 21 NOTE_MAIN and the Supp E 'Case Dispositions' paragraph once JD decides")
h("A6","fyi", "RR1 recomputes: 97072/(97072+9768+3006+0+0+182654+0)=0.33187, so the guide's 0.332 (p.12) is right. The other rates also recompute: RR2 0.36526 (0.365), e=(I+P+R)/(I+P+R+NE)=109846/113897=0.96443 (0.964), RR3 97072/(109846+0.964*182654)=0.33951 (0.339), RR4 0.37367 (0.374), COOP1 0.88370 (0.884), REF1 0.01028 (0.010), CON1 0.37554 (0.376).",
  "", "", "Table 5: completion rate '33.2\\%'; Table S.6 RR1 0.332")
h("A6","fyi", "In the staged ces24.parquet, tookpost uses raw codes 1='No' (10,568) and 2='Yes' (49,432) (ces24_meta.json value_labels.tookpost; 2022 is the same). Post-election completes = 49,432, matching guide p.28. commonpostweight is non-missing for exactly the 49,432 with tookpost=2; vvweight_post (35,997) is non-missing only when tookpost=2 and TS_voterstatus is non-missing; vvweight (39,800) equals TS_voterstatus non-missing; commonweight is non-missing for all 60,000. The brief's 'tookpost==1' means Yes, which is raw code 2.",
  "", "", "Table S.6 post-election completes 49,432. Warn other agents: filter on tookpost==2 in the raw parquet")

# Questions / Table 12
h("A4","fyi", f"Inventory decision 2 settled: {G} p.17 lists '2020 Presidential vote choice, and 2024 Presidential vote choice as needed' among the post-stratification variables, and p.18 says 'presidential vote is used in the weighting process'. President-2024 is therefore Primary, as in 2020.",
  "rule 20 (describe what the guide prints)", "", "Stage CSV: President 2024 Used_in_PostStratification=TRUE (draft). figuresHQ cell 19 guide_only_patterns: add 2024 to 'Presidential vote, current election' Post-stratification. Manuscript l.462 'with presidential vote added in 2020' still holds", office="President")
h("A4","fyi", f"{G} p.17: post-stratification 'across states and statewide political races (for governor and senator)'. Governor and Senate stay Primary in 2024, so the figuresHQ cell 56 assertion holds. 2020 turnout and 2020 presidential vote are NOT in the 2024 frame weights (p.17 frame distributions and moments are ACS demographics only); 2020 presidential vote is in post-stratification. Voting Turnout changes from Primary (2022) to Secondary (2024).",
  "rule 20", "", "Stage CSV draft rows as written; check figuresHQ assertions that expect Turnout's type to be constant", office="Governor; U.S. Senate; Turnout")
h("A1","fyi", f"{G} p.18 Table 3 'Survey Accuracy in 2024 CES Sample for Statewide Offices' (vvweight_post, validated voters) reports Root MSE: President 2.05, U.S. Senate 1.97, Governor 3.06, State Attorney General 3.67, Secretary of State 3.15. Bias: 0.39, 0.53, 1.12, 1.27, 0.51. Figure 1 (p.19) shows the same values rounded (2.0, 2.0, 3.1, 3.7, 3.1).",
  "", "", "Add 5 rows to CES_Reported_Errors.xlsx (Year, Race, RMSE): 2024 President 2.05; 2024 U.S. Senate 1.97; 2024 Governor 3.06; 2024 Attorney General 3.67; 2024 Secretary of State 3.15 (no trailing spaces; 'State Attorney General' maps to 'Attorney General')", office="President; U.S. Senate; Governor; Attorney General; Secretary of State")

with open(sys.argv[1], "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["check_id","year","state","office","district","candidates","evidence","severity","rule_applied","decision_needed","proposed_action"])
    w.writerows(H)
import collections
print(collections.Counter((r[0], r[7]) for r in H))
