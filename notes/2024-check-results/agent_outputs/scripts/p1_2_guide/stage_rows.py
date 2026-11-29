import csv, sys
out = sys.argv[1]
TS = "Target strata are not documented in the 2024 guide (pp. 14-16 describe frame construction 'by stratified sampling' with unnamed strata, but not the draw of the target sample), so Used_in_Target_Strata is FALSE as for 2018-2022; add (2024, 'Target strata') to undocumented_stage_years."
M = "Matching: 'weighted Euclidean distance metric conditioning on registration status x age x race x gender x education' (p. 16); no distance function is printed."
F = "Frame weighting (entropy balancing, p. 16): frame distributions 'gender, age, race, Hispanic origin, and education level' (p. 17); moment conditions 'age, gender, education, race, plus their interactions' (p. 17)."
P = "Post-stratification (p. 17): 'age, gender, education, race, born again status, voter registration status, 2020 Presidential vote choice, and 2024 Presidential vote choice as needed', plus 'across states and statewide political races (for governor and senator)'. No target source is given for any post-stratification variable."
NONE = "No corresponding variable is named at any stage of the 2024 guide (pp. 14-17)."
rows = [
 ("Age Group","Age","FALSE","TRUE","TRUE","TRUE", f"Direct mapping to the guide's Age row. Named in the matching list (p. 16), the frame distributions and moment conditions (p. 17) and the post-stratification list (p. 17). {TS}"),
 ("Sex","Gender","FALSE","TRUE","TRUE","TRUE", f"Sex maps to the guide's Gender row. Named in the matching list (p. 16), the frame distributions and moment conditions (p. 17) and the post-stratification list (p. 17). {TS}"),
 ("Hispanic Origin","Hispanic origin","FALSE","FALSE","TRUE","FALSE", "For Stage-1 weighting, the variable is named among the frame distributions matched (p. 17, 'gender, age, race, Hispanic origin, and education level') but not among the enumerated moment conditions (p. 17); rule 20 (first sentence) gives TRUE, as for 2018-2022. It is on the 2023 ACS frame (p. 16) but not in the matching list (p. 16) or the post-stratification list (p. 17). Direct mapping to the guide's Hispanic origin row."),
 ("Education","Education","FALSE","TRUE","TRUE","TRUE", f"Direct mapping to the guide's Education row. Named in the matching list (p. 16), the frame distributions and moment conditions (p. 17) and the post-stratification list (p. 17). {TS}"),
 ("Family Income","Family income","FALSE","FALSE","FALSE","FALSE", f"Direct mapping to the guide's Family income row. {NONE}"),
 ("Employment Status","Employment status","FALSE","FALSE","FALSE","FALSE", f"Direct mapping to the guide's Employment status row. {NONE}"),
 ("Union Membership","","FALSE","FALSE","FALSE","FALSE", NONE),
 ("Veteran Status","","FALSE","FALSE","FALSE","FALSE", NONE),
 ("Residence Duration","","FALSE","FALSE","FALSE","FALSE", f"{NONE} The residence-duration item may be absent from the 2024 file (only CC24_361b); see the A7 check."),
 ("Voting Turnout","Turnout, earlier election","FALSE","FALSE","FALSE","FALSE", "Turnout (2020 or any other election) is not named at any stage of the 2024 guide: not on the frame (p. 16, which attaches registration only, from the 2020 and 2022 CPS), not among the frame distributions or moment conditions (p. 17), and not in the post-stratification list (p. 17). This differs from 2022, whose frame distributions included turnout. Voter registration is used (matching p. 16; post-stratification p. 17) but is a different variable. The analysis outcome is mapped to the guide's Turnout, earlier election row."),
 ("Voting Method","","FALSE","FALSE","FALSE","FALSE", NONE),
 ("President","Presidential vote, prior election","FALSE","FALSE","FALSE","TRUE", "Post-stratification lists both '2020 Presidential vote choice' (prior election) and '2024 Presidential vote choice as needed' (current election) (p. 17); the accuracy section says 'presidential vote is used in the weighting process' (p. 18). Presidential vote is not among the 2023 ACS frame distributions or moment conditions (p. 17), unlike 2022. Target source and the meaning of 'as needed' are not stated. Add 2024 to the guide_only_patterns row 'Presidential vote, current election' / Post-stratification. The analysis outcome is mapped to the guide's Presidential vote, prior election row."),
 ("U.S. Senate","Vote choice, U.S. senator","FALSE","FALSE","FALSE","TRUE", "'for the common content, the weights were post-stratified across states and statewide political races (for governor and senator)' (p. 17). The target source and the share definition (two-party or all-candidate) are not stated. The analysis outcome is mapped to the guide's Vote choice, U.S. senator row."),
 ("U.S. House","","FALSE","FALSE","FALSE","FALSE", NONE),
 ("Governor","Vote choice, governor","FALSE","FALSE","FALSE","TRUE", "'for the common content, the weights were post-stratified across states and statewide political races (for governor and senator)' (p. 17). The target source and the share definition are not stated. The analysis outcome is mapped to the guide's Vote choice, governor row."),
 ("Attorney General","","FALSE","FALSE","FALSE","FALSE", f"{NONE} Attorney general appears only as an accuracy comparison office (pp. 18-19, Table 3)."),
 ("Secretary of State","","FALSE","FALSE","FALSE","FALSE", f"{NONE} Secretary of state appears only as an accuracy comparison office (pp. 18-19, Table 3)."),
 ("State Senator","","FALSE","FALSE","FALSE","FALSE", NONE),
 ("State Representative","","FALSE","FALSE","FALSE","FALSE", NONE),
]
with open(out, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["Year","Variable","Guide_Variable","Used_in_Target_Strata","Used_in_Matching","Used_in_Stage1_Weighting","Stage1_Weighting_Method","Used_in_PostStratification","Notes"])
    for v, gv, ts, m, s1, ps, note in rows:
        w.writerow([2024, v, gv, ts, m, s1, "Entropy balancing", ps, note])
print(len(rows))
