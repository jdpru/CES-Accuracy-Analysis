# 2024 CES check: decisions list for JD

- **What ran.** Phase 0 (lookup keys), eight phase-1 check agents and nine phase-2 verifiers, run against the 2024 CES file, the 2024 guide and questionnaires, and the raw 2024 returns collection. The repo was read-only throughout.
- **Counts.** 832 phase-1 hits (173 blocker, 41 decision, 618 fyi) plus 43 verifier-found hits. Of 390 verdicts, 349 are CONFIRMED, 37 PARTLY, 3 UNVERIFIABLE and 1 REFUTED (MD Harris +2, dropped). Verdicts are attached to 392 hit rows; 54 verdicts are about summaries and drafts.
- **Merged.** 102 issues: 28 blockers, 15 decisions, 11 auto-resolved, 14 pre-2024, 13 not checkable yet, 21 fyi groups. The fyi groups cover 520 hit rows. They appear only in the CSV.
- **Not covered.** The 2024 state-leg, AG and SoS benchmark file does not exist yet, so its checks ran on throwaway parses. ME-2 round 1, the CPS 2024 extract and several certified canvasses are not in the collection. Nothing has run through the R pipeline end to end.
- **Files.** Everything is in `out/p3_merge/`: `merged_issues.csv`, `all_hits_annotated.csv` (each hit with its verdict and issue ID), `verdicts_not_matched_to_a_hit_row.csv`, and `proposed_rows/`.

Severity follows the merge rules. A **blocker** means the pipeline stops or a number comes out wrong. A **decision** means no rule settles the question. **Auto-resolved** means a rule settles it and the row or action exists. Verifier values replace phase-1 values wherever the two differ.

## Official-results audit of the 2024 returns (2026-11-29 to 11-30)
Full record: `notes/agent_outputs/returns_audit_2024_2026-11-29/` (summary.md, findings.csv, applied_cell_diff.csv, share-change reports).

### What was checked
- **Step 1:** a structural audit of all five 2024 returns files.
- **Step 2:** a blind proposer read of the official results (certified where the state labels them so) for every 2024 state-legislative, AG, SoS, Governor and US Senate contest, and for a US House sample plus all NY and CT districts.
  - Separate verifier agents then re-read 2,012 contests. "Separate" means a second reading, often of the same official file, not a second source. Verifiers saw why each contest was selected, but not our figures or the proposer's.
  - 5,474 of 5,513 legislative and statewide contests matched our file exactly.
  - The readers agreed on 1,981 of 2,003 contests both read (98.9%). That rate leaves out lines filtered after the results were seen (June primaries, superseded versions), and it matches names loosely and parties as D/R/Other. Every disagreement was two official versions of one result, extra context a reader recorded, or formatting.
  - Not every correction had two readings when applied: NY SD9 Lynch and the four Indiana cells rested on one reading each. Second reads (Nov 30–Dec 1) match all five; see "Second reads" below.
  - Limits are listed in the audit's `summary.md`.

### JD's answers (Nov 30, 2026): "Yes, apply them", plus decisions 1–5
1. **WA HD20-1 Apana**, "(Prefers Culture Republican Party)" in the certified canvass: counted as Republican.
   - The label names the Republican Party, so it counts as Republican, as "Cut Taxes G.O.P." (WA 2008 House) and "(Prefers GOP Party)" do. Apana holds 0.12% of the WA House vote.
   - The Nov 28 hybrid-label rule does not apply: it covers "Independent"-type labels only. (Corrected Dec 5, 2026. The Nov 30 wording here, in the returns file's note and in the corrections log said this applied the hybrid-label rule. Had that rule covered every non-standard Republican label, "(Prefers GOP Party)" 1.666% plus Apana 0.119% would put WA House 2024 at 1.785%, above 1%.)
   - No source suggests another party. The CES item offers only Democratic, Republican or Other candidate.
   - JD: "do whichever you think".
2. **SC SD29:** the recount certified by the State Board on Nov 15 (Chaplin 24,838, Malloy 24,751, write-in 53). The SEC's uncertified Lee County tabulation is not used.
3. **ME HD98:** keep Lebida 2,942 from the later "FINAL - Corrected" workbook, not the recount release's 2,941.
4. **Indiana:** the Election Division's results table (ENRHistorical, updated Dec 31, 2024) for House 63 and AG. Each candidate is 1 vote above the precinct archive. Both sources are flagged certified: the archive's settings carry "Certified":"T" (version 20241213_160047). The ENRHistorical page says certified statewide totals are most accurately represented in the table view (a generic notice that names no contest). The whole difference is in Dubois County, whose clerk's summary report (11/14/2024) matches the table. Governor stays on the House Journal return.
5. **MN Senate 45 special** (held Nov 5; neither candidate was in another 2024 general contest): left out. The skip file already excludes MN Senate 2024 ("only a special election in District 45").

### Applied (Nov 30, 2026)
- **Files:** `State_Legislative_and_Constitutional_Offices_2024.xlsx`, `Governor_Returns_2024.xlsx`, `US_Senate_Returns_2024.xlsx`, `US_House_Returns_2024.xlsx`. Backups are in `_backup_2026-11-30/`.
- **Cells:** 178 changed, every one logged in `notes/benchmark_corrections_log.csv`:
  - 47 vote cells and 1 party cell;
  - the recomputed contest totals;
  - source and notes cells citing the official document.
- **Corrections, state legislature:**
  - Recounts: SD HD15, VT Bennington 1 and Windsor 3, SC SD29, NM HD57.
  - NY Nassau amendments: SD5, SD6, SD9, AD14.
  - Indiana: HD63 and AG.
  - WA: Apana's party.
- **Corrections, statewide and federal:**
  - Governor: NC, from the certified canvass.
  - US Senate: CT and NY.
  - US House: NY-3, NY-4, NY-21, NY-23, CT-2 and CT-5. The NY rows were MEDSL's copy of the Dec 9, 2024 original certification, not the amended one. The amended workbook's file name says "amended-12.11.2024", but the state's results page (Internet Archive copy of 2025-03-03) lists it as approved 02.25.2025, and its revision history runs to 1/21/2025.
- **Checks after applying:**
  - `check_cross_nominee_rule()` passes for all four state offices.
  - Step 1 hit counts change only as the corrections imply (WA 20-1 now has two R rows; new notes mention recounts).
- **Share moves of 0.05 points or more:**
  - WA House 2024: R +0.12, Other −0.12.
  - NY-21: D −0.15, R +0.15 within the contest.
  - Every other chamber-year and contest moved less than 0.02.
- **Not found:**
  - AZ LD2 recount: behind a Cloudflare check, so it needs a person in a browser.
  - MN HD14B: no official post-recount district total is published.
  - US Senate MI, WI and PA: one official read each, matching ours.
- **Fact for JD:** Maine's SOS labels the CD-2 RCV round-1 summary as the certified result. Ours uses the municipal first-choice returns, under the earlier decision.

### Second reads (Nov 30–Dec 1, 2026)
JD asked for second reads of the five corrections that rested on one reading. All five match what was applied.
- **NY SD9 Lynch 70,422:** a fresh reader found no live official source (elections.ny.gov is behind a Cloudflare check, and Nassau's results page now shows 2026). A second reader, given no figures, transcribed the saved Nassau County BOE report ("Official Results", Run Date 01/07/25, Internet Archive copy of 2025-01-12) as 70,422. That checks the transcription, not the source, because it is the same file the first read used. No state document seen prints 70,422: the state's amended PDF prints 40,422 in the Nassau column and 70,405 in its totals, and its revision history lists "9th SD - James Lynch (DEM) +17" under 1/7/2025 Nassau.
- **Indiana HD63 (Lindauer 21,652, Kendall 6,710) and AG (Rokita 1,669,587, Wells 1,168,513):** a fresh reader fetched the Election Division table again and matched all four; see decision 4 for the sources.
- **Indiana federal rows (not changed):** the same table is 1 vote above ours for President (Harris 1,163,604, West 723), US Senate (Banks 1,659,417, McCray 1,097,062) and US House 8 (Messmer 219,942, Hurt 95,312), the same Dubois pattern. For Governor it prints Braun 1,566,082, McCormick 1,183,742 and Stried 52; ours keeps the House Journal's 1,566,080, 1,183,741 and 59. These were left for the federal and governor check.
- The readers' working files were lost in a scratchpad cleanup on Dec 4. The figures above come from their reports.

## JD's answers, round 3 (2026-11-28): official documents

These supersede rounds 1 and 2 where they differ. JD accepted the recommendations in `round3_official_docs/REVIEW.md` ("Yes, as recommended"). Every change is applied on the branch with backups in `_backup_2026-11-28/` beside each file. The cell diffs and scripts are in `round3_official_docs/applied/`.

- **A-10 is superseded.** The 2024 same-day unexpired-term specials in seats with no regular 2024 race are included, following JD's Nov 27 rule for 2006–2022 ("Include November specials in seats with no regular race that day").
  - **Rows added:** 29, flagged special_election TRUE and concurrent_special FALSE, like most kept pre-2024 specials. Seats: UT SD12; IL SD5, 20, 27 and 53; ND SD9, SD15, HD9, HD15 and HD23; OH SD33; OK SD46.
  - **Sources:** values re-read from the raw official files the build used. Each contest is checked against its printed total, county sum or vote-type sum.
  - **Still excluded:** MA 6th Worcester (same seat as a regular race) and MN SD45 (the MN Senate is skipped for 2024).
- **SD Senate 17 (Davis):** 5,997 → 7,796, from the certified canvass (Nov 12, 2024, p. 10: Clay 3,094 + Union 4,702). The Feb 2025 booklet prints 5,997.
- **Oklahoma turnout numerator:** 1,575,000 (UF) → 1,573,274, "Total Voters Who Voted on 11-5-24" (Vote Oklahoma! booklet p. 14). numerator_source reads "state official count of voters who voted". OK rate 0.526565 → 0.525988; national B11 0.644858 → 0.644851.
- **Applied as verified:**
  - BLS 2023 and 2024 rows (annual 70.3 and 69.5).
  - IA "No Party" labels on 8 rows, and the Koether note.
  - SD DEM labels on 3 rows, and Sutton-Butler.
  - IN Governor House Journal figures: Braun 1,566,080, Stried 59, total 2,879,661.
  - WV and NC citations. The SD47 notes are corrected; the proposer had swapped them.
- **Main merged:** main 89bebcb (e54bc08, bedb9f4: NH 2006–2016 and the MO/OK/CO/GA fixes) is in the branch.
  - `skip_conditions_final.xlsx` and `cross_nominee_party.xlsx` were rebuilt as main's versions plus the 62 and 1 rows for 2024.
  - The 2024 Nebraska skip reasons now use main's new wording.
- **Run check (Nov 28, 2026, 23:35):** analysisHQ re-run on main 89bebcb and on the branch. The 2006–2022 rows of most_specific, metrics_base, national_errors and vars_used_by_anesrake are identical to main. In 2024 only the intended benchmarks moved: State Senate in IL, ND, OH, OK, SD and UT; ND State House; IN Governor; OK turnout and national turnout. No CES estimate changed.
- **R locale:** Rscript runs in this environment default to the C locale, which garbles accented names in True_Candidate/CES_Candidate (e.g. "Barrag��N"). JD's committed outputs are clean. Every run script now sets LANG/LC_ALL=en_US.UTF-8.
- **Fuzzy matches 2024:** all 157 unique 2024 pairs with Match_Score > 0 are the same person (party-restricted pool). No crosswalk rows needed.
- **Stale skip reasons fixed:** 46 Reason cells over 24 chamber-years (VT, OR, NH 2014 Senate, PA 2010 Senate) now cite the counts and shares that `cross_nominee_rule_table()` computes on current data. No Skip value changed. Diff: `round3_official_docs/applied/skip_reason_celldiff.csv`.
- **CPS 2024 count (Table S.2):** 944,897 = records aged 18+ in cps_00394. The rule reproduces 2020 (1,001,837) and 2022 (964,927) exactly.
- **Sensitivity flags:** build_flags.py adds ME and VT 2024 Senate (nominee benchmark) and OR SoS 2024 (CES listed Keel, not on the ballot) as list mismatches.
- **Paper:**
  - Year spans now use the macros.
  - Added: Table 2 2024 row; max weight 14.7 (2024); Tables S.5/S.6 2024 rows; the 2024 non-citizen count (786); "eight" → "10" major-party-nominee contests; "four" → "five" list mismatches; "four" → "five" pool-size years (2024: 23.3% discarded); the D-14 Supp. E sentence; the `mcdonald_turnout_2024` bib entry.
  - Sonnet drafted the turnout-source sentences, the section E/F 2024 extensions and the Oregon SoS sentence. Edit 5b was not applied, because table ces_stages has no "interactions" row although supplement l.615 says it does.
- **Run with 2024 (Nov 29, 2026):**
  - analysisHQ (UTF-8): 2006–2022 identical to main 89bebcb; numbers identical to the C-locale run.
  - figuresHQ runs end to end with 0 cell errors; Table S.2 2024 = 944,897 / 69.5%; Table 5 2024 row present.
  - Section C match counts: 4,733 contests = 3,266 exact + 1,465 distance + 2 manual (max 0.52).
- **Secondary-variable trend (JD, Nov 29, 2026: Option 1, the HC3 regression test governs).** Matching-only trend is now p = 0.034 (permutation p = 0.087), against 0.095 without 2024.
  - Manuscript l.590: "a statistically significant trend …, although the permutation test did not reach conventional significance".
  - Manuscript l.708: "rose significantly ($p$ = …; permutation $p$ = …)".
  - Supplement section H: reports the ranges across the four sets through six new macros. Regression p is 0.030–0.037, permutation p 0.069–0.097, weighted p 0.662–0.813.
  - make_paper_outputs.py now asserts, in every set, HC3 p < .05 and permutation p >= .05 for the matching-only trend, and weighted p >= .05.
  - `sensitivity_numbers.tex` and Table S.H1 were regenerated with SCRATCH set to an isolated folder. Options drafted by Sonnet: `scratchpad/paper/trend_wording_options.md`.
- **Remaining open items (JD, Nov 29, 2026: "apply all" recommendations).**
  - **Table 4:** the seven guide-only 2024 marks are accepted. Race (matching, frame weighting, post-stratification), born-again (post-stratification), state of residence (post-stratification) and registration (matching, post-stratification) are each stated in the 2024 guide pp. 16–17.
  - **Year count:** keep "10". The paper uses numerals for counts of 10 or more, and no sentence starts with \NumYears.
  - **ME-1/ME-2:** confirmed as built. ME-2 uses first-choice municipal returns (Golden 196,388; Theriault 194,130; write-ins 421), the same basis as 2018 and 2022. ME-1 uses the certified FINAL-Corrected workbook.
  - **Supplement l.615:** the sentence claimed Table 4 has an "interactions among the above" row, which it never had. It is rewritten to say the table lists main effects only (Sonnet draft).
  - **UT 2024 Governor, Lyman (write-in, 13.6%):** stays Independent/OTHER, following Murkowski in AK 2010 Senate (a registered Republican write-in, coded OTHER). Cox remains the benchmark.
- **Hispanic origin and turnout recodes (JD, Nov 29, 2026: "Yes, recode both"; found by the 2024 verification, see `verification_2026-11-29.md`).** Implemented in analysisHQ.Rmd, section "Adjust Hispanic origin and turnout". The race and post-election registration items are added to the CES subsets through `ces_race_var` and `ces_post_reg_var`.
  - **Hispanic origin:**
    - Respondents who chose Hispanic on the race item (V211 in 2010, `race` in 2012–2024, code 3) are coded Hispanic.
    - The CES asked the Hispanic-origin item only of the others in 2010–2020, coded them "No" in 2018, left about half missing in 2022, and coded all of them "Yes" in 2024.
    - Respondents set from race: 2010 3,850; 2012 3,923; 2014 3,638; 2016 4,858; 2018 4,553; 2020 4,846; 2022 2,616; 2024 0.
    - Unweighted national error before → after: 2010 +6.69 → −0.40; 2012 +8.07 → +0.98; 2014 +8.08 → +1.69; 2016 +8.18 → +0.76; 2018 +9.30 → +1.57; 2020 +10.18 → +2.35; 2022 +4.64 → +0.60; 2024 +1.34 unchanged.
    - anesrake-Full no longer selects Hispanic origin in 2012–2022.
  - **Turnout:**
    - Respondents who report not being registered in the post-election wave (V203_post in 2010, `votereg_post` in 2012–2024, code 2) skip the turnout item, and are now coded "Did not vote". The benchmark denominator, VEP with felons added back, counts all adult citizens.
    - 2006 and 2008 asked everyone, so they are unchanged. "Don't know" on registration stays missing.
    - Respondents recoded: 2010 1,403; 2012 2,067; 2014 3,872; 2016 3,105; 2018 3,134; 2020 2,499; 2022 2,714; 2024 1,971.
    - CES-weighted national error, 2024: +32.69 → +23.92 (97.2% → 88.4%).
  - **Test:** a full run in a separate worktree at main ddb3adb plus this change. All 176 other national unweighted and CES-weighted rows are identical. The committed input tables were not regenerated (JD will re-run).
- **Knock-ons of the write-in rows added on main (6074cf0, 43b49cb), JD Nov 29, 2026:**
  - **Skip reasons:** five "Not excluded" reasons now cite the D–R margin on the returns with write-ins. CT 2008 House 26.06 → 26.01; NY 2014 House 9.10 → 9.08; NY 2014 Senate 5.76 → 5.74; NY 2016 Senate 10.13 → 10.12; NY 2018 Senate 18.07 → 18.03. That is 10 cells, CANDIDATE and PARTY rows. A recheck of every cross-nominee skip row against the rule table found 0 problems. Diff: `round3_official_docs/applied/skip_margin_refresh_2026-11-29.csv`. Backup: `data/misc./_backup_2026-11-29/`.
  - **`sensitivity_analyses/state_leg_uncontested/run.py`:** drops the chamber-wide "All districts (write-in and scattering votes)" rows before counting districts. They are matched by label, because VT, MA and AK named districts also have no district number (1,415 real contests in 2006–2023).
  - **Labels:** the 330 chamber-wide write-in rows in the 2006–2023 file now have party_simplified "Write-In", like the 219 named write-ins in that file and the 2024 file's write-in rows. They had "Other". Both labels are counted as Other, so every chamber share is identical, and readxl column types are unchanged. Diff: `round3_official_docs/applied/writein_label_2026-11-29.csv`. Backup: `data/Benchmarks/Election Returns/_backup_2026-11-29/`.

## JD's answers, round 2 (2026-11-27)

These supersede round 1 below where they differ.

**Cross-nominees: aligned with main's rule (a9f2c47).** Main now excludes a state-legislative chamber-year from the party comparison when candidates nominated by both the Democratic and Republican parties hold at least 1% of the chamber vote, or enough to flip the D-R margin. Cross-nominees in kept chambers are counted with their registered party. The 2024 rows now use main's exact Reason wording (`proposed_rows/skip_rows_2024.csv`, tier "cross-nominee 1% rule"). The 2024 cross-nominee list, in the same columns as main's `notes/dr_cross_nominees_known.csv`, is `proposed_rows/dr_cross_nominees_2024.csv`.

| Chamber | Cross-nominees | Share of chamber vote | Result |
|---|---|---|---|
| NY Assembly | Yeger, Williams | 1.08% | Skip (D-01: JD yes) |
| NY Senate | Felder | 1.01% | Skip |
| OR House | 8 | 9.66% | Skip (new, D-06) |
| OR Senate | 3 | 15.69% | Skip (new, D-06) |
| VT House | 10 | 6.60% | Skip |
| VT Senate | 3 | 6.03% | Skip |
| PA House | McAndrew | 0.49% (margin 6.05 pts, counting only candidates who are not cross-nominees) | **Kept**, coded Democrat. The earlier draft had Skip = TRUE here; now FALSE with main's "Not excluded" wording. |

- **D+minor and R+minor lines (JD's rule-10 question).** Already handled as JD described. Main's rule for all offices: a candidate's minor-party lines count toward that candidate and their major party (`make_bp_prop_table` PrimaryParty for state offices, `calculate_state_level_party_proportions` for House and Senate, `collapse_fusion_lines` for President). The 1% rule applies only when both the Democratic and Republican lines are present.
- **One exclusion path.** All exclusions go through one place in code: `skip_conditions_final.xlsx` read by `should_skip_race()` (accuracy_utilities.R:1341). Two pieces sit outside code:
  - **The 1% test.** It was computed by hand from `notes/dr_cross_nominees_known.csv` and typed into the skip file.
  - **Party coding.** `make_bp_prop_table` still gives a candidate with both D and R rows to the Democrats (`any(Democrat)`), not to their registered party. In the current data every kept cross-nominee is a registered Democrat, so no number is wrong today, but the rule is written in two places that could disagree.
  - Proposed: move the list to `data/misc./` with a `registered_party` column; have one function compute the share and margin, use `registered_party` for listed candidates, and stop if the skip file disagrees.
- **D-02 own-party rule: yes.** Tie-break when registration and caucus differ: registration, as in main (e.g. Felder 2016).
- **D-10 turnout: official results where they exist, otherwise the UF estimate.** No highest-office figures.
  - AL 2,272,911 (SoS "Official Total Ballots Cast").
  - TN 3,090,161 (SoS county-submitted turnout report).
  - MO, MS, OK, PA and TX keep the UF figures:
    - MO's official figure is the highest race.
    - MS has none.
    - OK's official results site shows only "Statewide turnout 64.42%" (checked in a browser 2026-11-27), with no ballot count.
    - PA's DOS gives only 77.1% of registered voters.
    - TX's SoS turnout equals presidential votes.
  - Add a numerator_source column.
- **D-08 PA write-ins: leave out (JD 2026-11-27).** The FEC's 24,526 is not in PA's certified results. Adding it would mean auditing every PA year against FEC. Keep the PA rows as certified and note that the PA total is 0.35% below FEC's because PA certifies no write-ins. AZ 842 and MT 27 are still added.
- **Cross-nominee code: already in progress elsewhere.** At 23:44 on 2026-11-27, another session left uncommitted edits on main:
  - `make_bp_prop_table()` gains `race_col`, `skip_conditions` and `cross_nominee_party` arguments.
  - `analysisHQ.Rmd` reads the new `data/misc./cross_nominee_party.xlsx`.
  - Cross-nominees in kept chambers take their assigned party.
  - An unassigned cross-nominee in a chamber that isn't skipped stops the run.

  **Update (2026-11-28): the rule check is built,** as `cross_nominee_rule_check.patch` (next to this file), against main's working tree.
  - It adds `CROSS_NOMINEE_SHARE_THRESHOLD`, `cross_nominee_rule_table()` and `check_cross_nominee_rule()` to `election_return_utilities.R`, and replaces the other session's "unresolved" block with one call.
  - Margin definition: |D − R| among all non-cross-nominee candidates, with fusion lines counted per candidate, divided by the chamber total. The chamber-year is excluded when the cross-nominee share is ≥ 1% or ≥ that margin. This reproduces the share and margin in all 29 cross-nominee skip-file reasons exactly.
  - It stops when:
    1. a chamber-year the rule excludes is not skipped;
    2. a chamber-year is skipped for cross-nominees but the rule keeps it (or the returns have none);
    3. a kept cross-nominee has no assigned party;
    4. an assignment matches no kept cross-nominee.
  - Tests: on the current data all four offices pass, with output identical to the other session's version. Four broken inputs each stop with the right message.
  - Not applied: a hook blocks this worktree session from editing the main checkout.
- **D-13, D-15.** As in round 1.
- **D-14.**
  - **Table 5 note:** no new text. The table is complete without it: 2024 gets no YouGov-only marker, like 2008–2012.
  - **"Disposition table":** fine to keep.
  - **Supp. E, inserted after "(74,099 and 80,233).":** "The 2024 guide reverses this pattern: its disposition table counts 97,072 completes, more than the 78,247 interviews that entered matching. The clue used to infer a YouGov-only base in 2020 and 2022 therefore does not hold in 2024, and because the table names no panels, the 2024 rate cannot be shown to cover YouGov panelists only and may include external-panel interviews, so we do not compare it with the 2018--2022 rates or include it in the range below." (Sonnet draft.)
  - **Range macros:** 2024 stays out of `\CompletionRateRecentMin`/`Max`.
- **Inventory.**
  - 1: do not freeze the restricted ANESRake set.
  - 8: later.
  - 9: yes, refactor into one years list.
  - 10: yes, year macros.
- **L-15 SC 2012 Senate: correct it.**
  - Main's skip file still excludes SC 2012 Senate ("1 candidate ... 2.26% of the chamber vote"). That candidate is the two SD26 rows wrongly named "Tom Young".
  - Fix:
    - Rename the rows to Setzler (D) and Vaughters (R), per the SC official results.
    - Set Skip to FALSE for ST_SENATOR_CANDIDATE/PARTY 2012.
    - Drop the row from `dr_cross_nominees_known.csv`.
  - Confirm against the SC 2012 official results before applying.

## JD's answers and follow-up checks (2026-11-27)

These answers supersede the recommendations further down where they differ. The follow-up outputs are in `agent_outputs/w1_sources/`, `w2_turnout_writeins/` and `w3_crossfiled_party/`, plus `agent_outputs/q5_past_dr_candidates.csv`.

| ID | Status | Answer / finding |
|---|---|---|
| D-01 NY cross-filers | **Open: JD to confirm** | The state-legislature items are party-only (CC24_415c/d: "Democratic candidate / Republican candidate / Other candidate"), so there is no candidate-level benchmark for the state legislature. The pipeline gives a candidate's whole vote to Democrat if any of their lines is Democratic (`make_bp_prop_table`). Yeger, Williams and Felder are all Democrats (w3; secondary sources). Recommendation: skip the NY Assembly and Senate at party level. |
| D-10 Turnout numerators | **Open: JD to choose MO/MS/TX** | All seven are UF estimates; v0.4 is the latest version. Exact figures exist for AL 2,272,911 (SoS = EAVS), TN 3,090,161 (SoS = EAVS), PA 7,074,875 (EAVS, consistent with DOS's 77.1%) and OK 1,573,274 (EAVS). TX: EAVS 11,488,820. MO: no clean figure (SoS 2,995,376 is the highest race; EAVS 3,126,837 is implausibly high). MS: no official total (FEC president 1,228,008). Proposed: use exact figures for AL/TN/PA/OK, EAVS for TX, and presidential votes for MO and MS; add a numerator_source column. UF used EAVS for AL/MO/PA/TN/TX in 2022. |
| D-08 FEC write-ins | Yes, with one item open | AZ 842 is **verified** against the SoS canvass; it is four itemized rows (Ayyadurai 77, De la Cruz 689, Skousen 53, scattered 23). MT 27 is **verified** against the SoS abstract (Ayyadurai 21, scattered 6). PA 24,526 is **not verified**: only FEC has it, and the PA certified results list no write-ins (open: add with a note, or leave out). No other state is missing write-ins. FEC has not published 2024 Senate results. |
| D-03 OK legislature | Keep and disclose | As recommended. |
| D-02 PA McAndrew | **Rule changed** | Not "Democrat by default". New rule: code each D+R cross-filed candidate by their **own party** (registration or caucus), with party_source = manual and a note, and still apply rule 10 to the chamber. McAndrew: a single "Democratic / Republican" line (31,207 votes, no separate counts). He won the D primary and the R nomination by write-in, and caucuses Democratic, so he is coded Democrat (manual). PA House is kept (0.495 pt). |
| D-02 follow-up: past miscoding | Found | The past file coded D+R candidates inconsistently (134 rows). Miscoded in scored chamber-years: VT 2020 Senate (Nitka and Mazza, Democrats coded R; 3.13 pts; D share 56.4 → 59.5), VT 2022 Senate (Sears; 2.27 pts) and VT 2020 House (Sullivan; 0.47 pts). All three are also L-01 years that rule 10 says to skip. NH 2008–16 "D and R rows" are different people (false positive). New pre-2024 item L-15: SC 2012 Senate was skipped as a D+R cross-filer, but the returns file wrongly names both SD26 rows "Tom Young". Official results show Setzler (D) and Vaughters (R), so the skip rests on a data error. |
| D-09 AZ/WA Senate | Resolved | Certified canvasses obtained: AZ signed Nov 25, 2024; WA Dec 4, 2024. The US_Senate_Returns_2024.xlsx numbers match both exactly. The AZ write-ins total 850 = the "SCATTERED 850" row, now citable to the canvass (p.5) instead of Wikipedia. MEDSL's unofficial flags are stale. |
| D-04 MN House | As recommended | Use the full text file, checked against the certified R/DFL totals. |
| D-05 SC | Resolved | The final ENR detail XML and SCEC candidate tracking show every 2024 legislative candidate on exactly one party line: no fusion and no D+R. Keep SC. |
| D-06 OR | **Resolved: new skip** | The official abstract prints one letter per candidate, but ORESTAR filings list every nomination. 11 candidates were D+R (second nomination by write-in). House 8 (HD10, 16, 29, 47, 54, 57, 58, 60): 9.66% of the chamber vote. Senate 3 (SD21, 29, 30): 15.69%. Rule 10 excludes **both OR chambers in 2024**; skip rows needed. |
| D-07 No-party candidates | As recommended, with a note | WV HD50 Bowman: "No Affiliation" (WV SoS) → Other. UT HD3 Belmont: "Unaffiliated" (Lt. Gov. filings) → Other. OH HD97 Scott Wilson: no party in the official Guernsey County canvass; "Independent" is unconfirmed → Other. All three have party_source = manual, with a note. |
| D-11 party_source | Yes | |
| D-12 Supp. F | As recommended | |
| D-13 Language | Changed | The sentence becomes exactly "questionnaires published in English". |
| D-14 Table 5 note | Yes; exact text below | Avoid "dispositions" in new text. |
| D-15 ACS timing | Nothing added | |

**D-14 text to add.**
- Table 5 note (figuresHQ cell 21, `NOTE_MAIN`), after "...entering matching.": "The 2024 guide does not say which panels its rate covers, and it reports more completed interviews (97,072) than the number entering matching (78,247)."
- Supplement section E, after "(74,099 and 80,233).": "The 2024 guide does not say which panels its figures cover either, and its count of completed interviews (97,072) is larger than the number that entered matching (78,247), so the comparison used for 2020 and 2022 cannot be made."
- Keep 2024 out of `\CompletionRateRecentMin`/`Max`.

**Inventory decisions (2024-inclusion-change-inventory §1).** 2, 3, 4, 5 and 7 are settled by the guide and the checks. 6 is D-10. Still open for JD: 1 (freeze the restricted ANESRake set), 8 (table layout; at figures time), 9 (refactor into one years list) and 10 (year macros).

## Decisions for JD (original list, 2026-11-15)

### D-01. Rule 10 for NY cross-filers: does the whole vote move, or only the R/CON lines?
Two NY Assembly members ran on the DEM, REP and CON lines: Yeger (AD41, 37,348 votes) and Williams (AD59, 41,030). Together they hold 78,378 of 7,260,531 Assembly votes. The Assembly D share is 57.89 if they count as D and 56.81 if they count as R or Other, a move of 1.080 pt. If only their REP and CON line votes can move, the move is 0.41 pt. The Senate figures for Felder (SD22) are 1.008 pt and 0.71 pt. Rule 10 asks whether the labels "could" move the share by at least 1 pt. Options: (a) whole vote, which skips the NY Assembly (B-22); (b) R/CON lines only, which keeps the Assembly, with one row per party line. The NY Senate is skipped either way, by the catalog's section 3 precedent (B-21). **Recommendation: (a).** "Could" points to the maximum move. NY Assembly precedent agrees: it was skipped in every year with a D+R candidate (2006, 2008, 2012, 2014, 2016) and kept only in years with none (2010, 2018–2022).

### D-02. PA HD32 McAndrew ("Democratic / Republican"): which party_simplified?
The PA source has one combined row for him, 31,207 votes, or 0.495 pt of the 6,309,792 PA House votes. PA House is R 52.65 / D 46.60, so the compared party cannot change, and rule 10 keeps the chamber. Rule 11 cannot settle the coding because the CES shows no state-leg names. Precedent is mixed. VT 2020–22 coded such candidates R. OR 2022 coded 5 R in the House and 1 D in the Senate. VT 2006, 2008 and 2014 split them within the same year. Options: Democrat, Republican, or Other. **Recommendation: Democrat.** This matches the pipeline's own rule that a candidate with a Democratic line counts as Democrat (election_return_utilities.R:277-285). Whether PA should instead be skipped, to match the seven sub-1-pt NY/CT skips of 2006–2018, is the pre-2024 question L-04. Conditional PA skip rows are drafted.

### D-03. OK legislature: votes exist for fewer than half the seats up
Of 101 House seats, 32 have vote totals; 69 were canceled. In the Senate, 11 of 24 seats have votes (13 canceled), plus the SD46 unexpired-term special. E17 flags chambers below 50%. Precedent: the OK House had 48, 55, 36, 34, 36, 73, 101, 40 and 33 contests in 2006–2022. That is under 50% in 6 of 9 years, and the chamber was never skipped. HI 2018, with 63% NA, was also kept. Options: keep the chamber with NA rows for the canceled seats, or skip it. **Recommendation: keep and disclose** (rule 14 and the 2006–2022 practice). Conditional skip rows are drafted with new reason wording.

### D-04. MN House source
The certified workbook (MN_statehouse_precinct_sos.xlsx) has only R, DFL and write-in columns. The text file (MN_statehouse_district_sos.txt) has all 400 candidate rows, including FPI, AF, IA, LIB and G, but sits on a page labelled "Unofficial Results". Options: certified but missing minor parties, or complete but labelled unofficial. **Recommendation: the text file,** with its R and DFL totals checked against the certified workbook and a source note. Rule 7 needs the minor-party votes in the denominator.

### D-05. SC legislature: party lines are not visible
SC's summary.csv lists each candidate once, with one party code prefixed to the name ("REP Wes Climer"). Fusion or cross-nomination lines cannot be seen, so rule 10 cannot be tested. SC 2012 Senate was skipped for D+R cross-filing at 2.26 pt. Options: accept one label per candidate and disclose, or obtain per-line results first. **Recommendation: obtain the line-level results,** because SC has a skipped D+R precedent. Accept and disclose only if they can't be had.

### D-06. OR legislature: the Blue Book hides cross-nominations
The 2024 source prints a single party letter per candidate. In 2022, D+R cross-nominated OR candidates held 5.96 pt of House votes and 4.73 pt of Senate votes, both over rule 10's 1 pt. 2022 has no skip rows (L-02). Options: obtain the SoS abstract that lists every nominating party and rerun rule 10, or accept the single-letter coding. **Recommendation: obtain the abstract.** The 2022 shares make a 2024 result over 1 pt plausible.

### D-07. Legislative candidates printed with no party
Three candidates have no party in their sources: OH HD97 Scott Wilson (12,120 votes), WV HD50 Bowman and UT Patrick Belmont. The other HD97 candidates carry parties, so coding Wilson as Other or as a major party changes that contest. Options: source the parties from SoS candidate lists, or code all three Other as printed. **Recommendation: source them** (party_source = manual), and code Other where nothing is found.

### D-08. Add FEC write-in totals where the primary source omits them?
MEDSL President has no PA write-ins, while FEC reports 24,526 scattered. As a result the MEDSL PA total is 0.347% below FEC (7,034,206 vs 7,058,732). AZ lacks 842 FEC write-ins (0.025%) and MT lacks 27. In the Senate, the PA rows in US_Senate_Returns_2024.xlsx have no write-in row, and neither does the PA SoS county file. The 2006–2022 PA Senate rows had SCATTERED in 5 of 6 years, sourced from FEC. The FEC 2024 Senate file is not in the collection. Options: add the FEC rows, or keep the primary sources as they are. **Recommendation: add them.** Rule 7 puts write-ins and scattering in the denominator. The President rows are drafted (`returns_fixes_2024.csv`, tier "if D-08 = yes"); the PA Senate row needs the FEC file.

### D-09. AZ and WA Senate rows flagged unofficial; AZ scattered row from Wikipedia
MEDSL marks the AZ regular race (3 rows) and WA (3 rows) unofficial. The 2024 Senate xlsx copies those numbers. It also adds an AZ SCATTERED row of 850, cited to Wikipedia. That size is plausible: FEC AZ President write-ins total 842, and 850 is 0.025% of the AZ total. No AZ or WA certified Senate canvass is in the collection. The CA and NE specials are also flagged, but rule 12 drops them. Options: accept the figures and disclose, or require the certified canvasses. **Recommendation: obtain the certified canvasses and replace the rows.** If they can't be had, keep and disclose; shares move by less than 0.03 pt.

### D-10. Turnout numerators: seven rounded UF estimates
Seven 2024 total-ballot figures in the VEP file are UF estimates rounded to the thousand. Each is shown against FEC presidential votes, with the turnout-rate change if replaced:

| State | UF figure | vs FEC presidential votes | Rate change if replaced |
|---|---|---|---|
| AL | 2,270,000 | +0.217% | −0.126 pt |
| MS | 1,250,000 | +1.791% | −0.988 pt |
| MO | 3,000,000 | +0.156% | −0.099 pt |
| OK | 1,575,000 | +0.564% | −0.295 pt |
| PA | 7,075,000 | +0.230% | −0.164 pt |
| TN | 3,080,000 | +0.524% | −0.297 pt |
| TX | 11,400,000 | +0.099% | −0.055 pt |

Replacing all seven moves the national rate from 0.64480 to 0.64446 (−0.035 pt). Unrounded states run +0.21% to +2.84% above presidential votes (median +1.04%), so rounding alone doesn't make the estimates outliers. Precedent: 2016–2022 kept UF's rounded estimates as published, and presidential votes were used only where UF gave no total (2012 AL, MS, MO, OK, PA, TX). Options: keep, replace, or keep and footnote. **Recommendation: keep and footnote, and add a numerator_source column.**

### D-11. Add a party_source column?
No returns file, 2024 or earlier, separates labels taken from the source from labels filled by hand. The 2024 rows that would be manual:
- Coester (B-16)
- UT Lyman (write-in)
- IN Stried
- UT Tomeny (UNA)
- VT Charlestin (DEM/PROG)
- ND Piepkorn (Dem-NPL)
- WA Ferguson and Reichert ("Prefers")
- the Write-Ins rows
- the MN DFL and ND Dem-NPL House rows

Options: add party_source {returns, manual} plus party_source_note now, or leave it out. **Recommendation: add it for 2024,** assert its values in the pipeline, list the manual rows in Supp. C, and backfill 2006–2022 with the pre-2024 work.

### D-12. Supp. F: the 2024 frame and weighting text is the 2020 text with years updated
Guide pp.16–17 follow the 2020 guide's pp.15–16 sentence by sentence, with the years advanced:
- ACS 2019 → 2023;
- presidential vote 2016/2020 → 2020/2024;
- matching pool 74,099 → 78,247;
- CPS 2018/2020 → 2020/2022 (moved by two years, not four).

Several sentences are 2020 verbatim: "YouGov employed a combination of two frames" (only one frame is then described), the panel sentence, the moment conditions and the post-stratification sentence. The vote-validation paragraph is 2022 verbatim and cites a "politically representative frame" that the 2024 guide never describes. Options: extend Supp. F item 12 to 2024 and add a new item saying the change from 2022's modeled frame and raking cannot be confirmed, or leave Supp. F as it is. **Recommendation: add both.** Word it as "the 2020 text with years updated", not a mechanical copy.

### D-13. "Administered in English" for 2024
Guide pp.1–27 contain no statement of the survey language. Neither questionnaire text has Spanish wording, and none of the file's 694 columns is a language variable. Manuscript App. A l.789 says "administered in English" for all years. Options: keep the sentence on the strength of the questionnaire, or reword it. **Recommendation: reword it** to "questionnaires published in English; the guides do not state the language of administration", which is true for every year.

### D-14. Table 5 note and Supp. E: what base do the 2024 dispositions cover?
Guide p.10 reports I 97,072, P 9,768, R 3,006, UH 182,654 and NE 4,051 (sum 296,551). RR1 0.332 (p.12) recomputes. The completes (97,072) exceed the matching pool (78,247, p.16). In 2020 and 2022 the completes were below the pool (60,466 < 74,099 and 64,957 < 80,233), and that gap is the paper's basis for calling those years "apparently YouGov-only". The 2024 AAPOR table names no panels. **Recommendation:** "the 2024 guide does not identify which panels the dispositions cover; its completes (97,072) exceed the matching pool (78,247)". Put it in figuresHQ cell 21 NOTE_MAIN and in the Supp. E paragraph.

### D-15. Was the 2023 ACS PUMS released after the October 1 field start?
The frame was drawn from "the full 2023 ACS citizen sample" (p.16), and fieldwork began October 1, 2024 (p.6). The PUMS release date is outside knowledge and could not be verified locally. Matching happens after interviewing (p.16), so a later release would not be a contradiction. The 2020 guide has the same structure (2019 ACS, field from September 29, 2020), and the paper does not flag it. **Recommendation: add no new Supp. F item,** for consistency with 2020, unless a check of the release date shows a problem that 2020 doesn't have.

## Blockers

The fix column says whether the fix is mechanical (a rule settles it) or needs JD or a missing input.

| ID | Issue | Effect | Fix | Type |
|---|---|---|---|---|
| B-01 | ces_weighting_stage_variables.csv has no 2024 rows | Stops (AU L1235-1251, AHQ L1984-1999) | Insert the 19 drafted rows after each 2022 row | mechanical (rule 20) |
| B-02 | No CODEBOOK sheet "24"; CC24_410 codes moved (5 West, 6 Oliver, 8 Other, 9 DNV) | Stops; reusing the 2020 rows drops West (92) and Oliver (288) from the denominator | Add sheet "24" from the 149 drafted rows | mechanical (rules 2, 3) |
| B-03 | Residence item is CC24_368; CC24_361b is party registration | Wrong number: party codes 1–5 recoded silently as residence | VOTERES_rc mother = CC24_368 | mechanical |
| B-04 | 9 names in the 2022 subset list absent in 2024 (verifier count; phase 1 said 15) | Stops | Use the 73-name 2024 list | mechanical |
| B-05 | ces_citizenship_var has no "24" | 476 post-wave noncitizens (2.30% weighted) kept silently | Add "24" = "immstat" | mechanical (rule 1) |
| B-06 | analysisHQ year-keyed lists lack 2024 | Stops or omits 2024 | Add 2024 entries; cdid119_post | mechanical; CPS extract needs input |
| B-07 | Figures notebooks filter to 2008–2022 | 2024 silently dropped | Extend between(), range(2008, 2023, 2), year and column lists | mechanical |
| B-08 | ME and VT Senate: independent winners | Benchmarks the independent and Other | Overrides "DEMI KOUZOUNAS", "GERALD MALLOY" plus modal rows (R) | mechanical (rule 8) |
| B-09 | MEDSL President party_simplified is DEMOCRAT/REPUBLICAN; AL WRITE-IN is NA | All rows become Other; AL loses 8,738 from OTHER | Recode to DEM/REP/OTHER; NA → OTHER | mechanical (rule 11) |
| B-10 | VT President SPOILED 268 not filtered | +0.07% in the VT denominator | Drop; add to president_nonvote_rows | mechanical (rule 7) |
| B-11 | RI President Wells 59 in MEDSL; RI official report and FEC say 359 | OTHER understated 0.06 pt | Set 359 | mechanical (rule 7) |
| B-12 | NY President SCATTERING 100 double-counts itemized write-ins | +100 votes (~0.001%) | Drop the row | mechanical (rule 7) |
| B-13 | MEDSL President has no district column | Stops, or silently no 2024 candidate benchmark | Add district = "nationwide"; append to the President file | mechanical |
| B-14 | Raw MEDSL Senate: 8 non-vote rows, DEMOCRAT coding, no concurrent_special; AHQ reads only the 2006–2022 file | Wrong numbers (e.g. NY undervotes 4.36%) or no 2024 Senate | Append US_Senate_Returns_2024.xlsx rows; document the file | mechanical |
| B-15 | 68 House non-vote rows in 45 districts | Winner shares 1.52 to 26.88 pt low (MA-4 70.30% vs 97.19%) | Drop by whole-string match | mechanical (rule 7) |
| B-16 | House party map: Coester "REPUBLICAN, LIBERTARIAN", 5 MN DFL, ND Dem-NPL become OTHER | VT REP 0 vs 29.79%; ND DEM 0 vs 30.36%; MN DEM −844,123 votes | Map DFL/DNL → DEM, Coester → REP; write-ins → OTHER | mechanical (rules 9, 11) |
| B-17 | CT-1, CT-3, CT-5, NY-5 fusion lines named by party | Larson 59.85 → 63.13; Hayes 50.75 → 53.40; Massey 39.55 → 41.08; King 23.25 → 25.65 | Put the candidate's major-line string on each row | mechanical (rule 9) |
| B-18 | ME-2: EXHAUSTED BALLOTS row; counts probably final-round | Golden 48.93% vs 50.35% | Drop the row now; replace with Maine SoS round 1 | needs input (rule 13) |
| B-19 | MEDSL House not in the repo schema | Stops | Rename/add columns, logical flags, source | mechanical |
| B-20 | NE unicameral routed to CC24_415c (221 substantive answers) | Other error about −94 pt vs a 100%-Other benchmark | Skip NE ST_SENATOR, 2010 wording | mechanical (rule 14; the only precedent is the 2010 skip) |
| B-21 | NY State Senate, Felder D+R | Rule-10 move 1.008 pt (0.71 by lines) | Skip, precedent wording | mechanical (catalog §3) |
| B-22 | NY Assembly, Yeger and Williams D+R | 1.080 pt whole-vote, 0.41 pt by lines | Skip if D-01 = (a) | needs JD (D-01) |
| B-23 | VT legislature cross-filers: House 6.60%, Senate 6.03% | D share moves 6.6 / 6.0 pt | Skip both chambers, rule-10 wording | mechanical (rule 10) |
| B-24 | IA legislative source has no party labels | No party benchmark possible | Party labels from the IA SoS candidate list | needs input |
| B-25 | AZ legislative canvass is a scanned PDF | Cannot be read | Transcribe pp. 7–14 | needs input |
| B-26 | IN CSV mixes Precinct and Locality levels | 23 House and 2 Senate districts lost | Sum both levels | mechanical |
| B-27 | NH, MT HD57 and AK HD28 recounts | Double counts (about 52k NH write-ins in a naive parse) | Use each recount once | mechanical |
| B-28 | Non-candidate columns (ME TBD, VT Total Ballots Cast, NV RaceTopTwo) | Become candidate rows | Drop them | mechanical |

B-20 was framed as a decision in phase 1. The verifiers showed that 2012–2022 never scored NE: the CES routed NE to the lower-chamber item, which the "Unicameral, no election" rows skip. That leaves the 2010 skip as the only precedent.

## Auto-resolved

| ID | Item | Rule | Row or action |
|---|---|---|---|
| A-01 | Governor cand_num 3 for the CES-listed third candidates in IN, MO, MT, NC, ND, WV (cosmetic) | D4 convention | `governor_cand_num_2024.csv` |
| A-02 | 2024 guide RMSEs into CES_Reported_Errors | rule 20 | `ces_reported_errors_2024.csv` |
| A-03 | Skip rows for offices not up or not elected (0 CES answers; cosmetic, AU:177) | rule 12, precedent | `skip_rows_2024.csv`, tiers precedent and optional |
| A-04 | Concurrent specials (NE, CA, TX-18): regular races kept; drop CC24_411b | rules 3, 12 | CODEBOOK maps SENATOR to CC24_411 |
| A-05 | "__NA__" and "-1" candidate strings (one OH respondent, non-NE Name2 slots) | rule 2 | clean_NAs hardening |
| A-06 | President labels match ("KAMALA D. HARRIS", run in R with humaniformat 0.6.0) | rule 19 | none |
| A-07 | Legislative, AG and SoS party-label map (WA Prefers, VT D/P, NH i&d/i&r, ND DEM, WV from summary.csv) | rules 9–11 | builder map |
| A-08 | Canceled contests: NA rows for FL, HI, OK; UT county totals | rule 14 | builder |
| A-09 | Builder hygiene: name decorations, FL latin-1, byte-identical fusion names, NY party column, stale WY sheet | rules 9, 19, 21 | builder |
| A-10 | ~~Same-day unexpired-term specials in IL, ND, OH, OK, UT, MA kept out~~ Superseded Nov 28, 2026 (round 3): included, except MA 6th Worcester | rule 12 | builder or removal list |
| A-11 | Assert that modal_exceptions match error rows and pair with overrides | rule 8 | stopifnot |

## Pre-2024 live defects (handled separately)

JD will handle these changes to 2006–2022 numbers separately. Draft rows are in `proposed_rows/pre2024_candidate_rows.csv`.

- **L-01. VT legislature D+R cross-filers, 10 scored chamber-years with no skip rows.** House: 2006 6.33, 2008 1.09, 2014 1.19, 2020 6.73, 2022 6.28 pt. Senate: 2006 4.49, 2008 4.36, 2014 4.53, 2020 6.65, 2022 4.97 pt. Rule 10 excludes all ten. Skipping VT 2024 (B-23) while keeping these years is inconsistent.
- **L-02. OR 2022 legislature, D+R cross-nominees.** House 5.96 pt; Senate 4.73 pt after the special anti-join (4.47 in the raw file). No skip rows.
- **L-03. Years that cannot be tested.** VT 2010/2012/2016/2018 and OR 2006–2018 carry no combined labels, probably because cross-nominations were collapsed upstream. Decision: source the canvasses, or disclose the years as untestable.
- **L-04. Seven NY/CT chamber-years skipped below 1 pt.** NY House 2006 0.84 and 2014 0.94; NY Senate 2010 0.81, 2014 0.79, 2016 0.92 and 2018 0.72; CT House 2008 0.66. Precedent was "any D+R candidate → skip", while rule 10 keeps chambers under 1 pt. Decision: keep these skips (and then skip PA 2024 too), or remove them.
- **L-05. 2006 CT and VT Senate have no modal exception.** CT is Other .506 (Lieberman); VT is Other .676 (Sanders). The 2006 CES item named both independents, so Other compares like with like. Decision.
- **L-06. MA 2022 removal row 91 doesn't match ("(Historical)").** The Edwards special stays in the benchmark: D +0.024 pt.
- **L-07. Six other dead removal rows and two dead crosswalk entries.** Removal rows: LA 2018 HD86, plus the Puerto Rico rows, whose names are mojibake. Crosswalk: RI FONTES, RI-1 Ugilmette. All harmless.
- **L-08. Garbled names.** 119 state-office candidate names are mojibake (e.g. ID AG 2022 "Ra√∫l Labrador").
- **L-09. OK 2008 Senate skip reason.** It says "Election did not occur"; the data are probably just missing.
- **L-10. AL 2018 Gov.** The CES listed Chad "Chig" Martin, who is not in the returns (rule 15: keep).
- **L-11. NM 2018 Gov Walsh.** party_simplified is "OtHER" (0 votes).
- **L-12. CT 2022 House fusion lines.** The lines are kept as OTHER ("FAMILIES, WORKING", "INDEPENDENT"), against rule 9. Sizes were not computed.
- **L-13. 2022 guide's stated vv maximum of 15 was already inexact.** The 2022 file has 15.017 and 15.037.
- **L-14. Notes with no numeric effect.** 407 skip rows can never fire; KS 2014 Senate rows are probably mislabeled specials; NE State Senate was never scored except in the 2010 skip.

## 2024 build checklist

### President (rebuild from MEDSL V10.1, append to the 2008–2020 file)
1. Recode party_simplified: DEMOCRAT → DEM, REPUBLICAN → REP, everything else and NA → OTHER (AL WRITE-IN record 4294). Assert no NA (B-09).
2. Add district = "nationwide" (B-13).
3. Drop VT SPOILED (record 4744) and NY SCATTERING (record 4639) (B-10, B-12).
4. Set RI Wells to 359 (record 4694) (B-11).
5. If D-08 = yes, add the FEC write-ins: PA 24,526, AZ 842, MT 27.
6. Clean "PETER\r\nSONSKI" (record 4318). Every later record sits on physical line record + 1.
7. Keep the 2008/2012 MA/NY rows verbatim, so the stopifnot(nrow == 4) still passes.

### Senate (use US_Senate_Returns_2024.xlsx)
1. Append its 143 rows to the Senate file AHQ:126 reads (B-14).
2. Document the file's provenance in notes/ (created 2026-10-31; 136 rows from MEDSL V8, 6 NY rows from NYS BOE, 1 AZ row from Wikipedia).
3. AZ, WA and PA Senate rows per D-08 and D-09.

### House (rebuild from MEDSL V15)
1. Drop the 69 non-vote rows by whole-string match (`returns_fixes_2024.csv`) (B-15, B-18).
2. Rename party → party_detailed. Create party_simplified with the DFL/DNL/Coester map, and code write-ins OTHER (B-16).
3. Name the four fusion lines: CT-1 Larson, CT-3 Massey, CT-5 Hayes, NY-5 King (B-17).
4. Replace ME-2 with the Maine SoS round-1 counts (B-18).
5. Add state_abs, cand_num, concurrent_special, notes, incumbent and source; write logical flags (B-19).
6. Clean the 41 backslash-quote names and the curly apostrophes (F-08).
7. Use the exact 2024 FIRST LAST strings in any crosswalk.

### Governor (Governor_Returns_2024.xlsx is ready)
1. Optionally set cand_num = 3 in six rows (A-01). Lyman stays NA.
2. Add party_source if D-11 = yes.

### State legislature, AG, SoS (Ballotpedia schema: state, election_date, office_district, office, district, candidate, party_original, party_simplified, votes, total_votes, special_election, source_url, concurrent_special, notes)
1. Build from the raw sources. Parse the 18 PDF-only chambers. Transcribe AZ (B-25). Add IA party labels (B-24).
2. Set party_simplified to exactly "Democrat"/"Republican" with an explicit per-state map. Record the raw label in party_original (A-07). Code McAndrew per D-02.
3. Fusion: one row per party line with a byte-identical candidate string (rule 9).
4. Votes: candidate votes including write-ins. Drop the TBD, Total Ballots Cast, Blank, Void, Under and Over columns (B-28). Sum IN's Precinct and Locality levels (B-26). Apply the NH, MT and AK recounts once (B-27). Take NY district totals from "Total Votes by Party".
5. Add NA rows for the FL, HI and OK canceled contests, with no HI HD1 row (A-08).
6. Keep out the same-day specials and MN SD45; set special_election on every row (A-10).
7. Read the FL file as latin-1, strip the name decorations, and assert no mojibake (A-09).
8. Fill total_votes, concurrent_special and notes near the top of the file, or type them explicitly (the file is read with guess_max = 20000).
9. AG/SoS from `out/p1_3_statewide/ag_sos_2024_parsed.csv`: WV party from summary.csv, WA second-source check (N-09).
10. After the build, rerun E2–E17 and D2 (N-01).

### analysisHQ and utilities
- Add the "24" citizenship entry (B-05) and the 73-name subset list (B-04).
- Add 2024 entries to pre_post_location_vars, yearly_ces_wt_vars, the CDID/age/region/POST_STATE/clean_NAs blocks, update lists, year_mapping, run_weighting, add_weights_to_df and the CPS loops (B-06).
- Read the 2024 Senate and President rows (B-13, B-14).
- Add "SPOILED" to president_nonvote_rows and the leftover regex (B-10).
- Optional: a whole-string non-vote guard on the House and Senate paths.
- Add the 4 override and modal rows (B-08) and the modal-exception assertion (A-11).
- Add "__NA__" and "-1" to clean_NAs (A-05).

### figuresHQ and additionalFiguresHQ
- Extend every between(2008, 2022), range(2008, 2023, 2), paired_years, used_years, years and stage list to 2024 (B-07). Locations: figuresHQ cells 19, 21, 31, 33, 35, 54, 56; additionalFiguresHQ cells 11, 13, 15, 17, 55, 62, 64.
- Add (2024, "Target strata") to undocumented_stage_years, and 2024 to the guide_only_patterns "Presidential vote, current election" row.
- Table 5's 2024 row: see Facts for the paper.

### Lookups
- **CODEBOOK.xlsm:** sheet "24" (B-02, B-03).
- **ces_weighting_stage_variables.csv:** 19 rows (B-01).
- **skip_conditions_final.xlsx:**
  - required now: NE ST_SENATOR, NY ST_SENATOR, VT both chambers;
  - per D-01: NY ST_REP;
  - per D-03: OK;
  - optional: the precedent rows.
  Drop the helper columns when appending. VERMONT is a new state key.
- **CES_Reported_Errors.xlsx:** 5 rows (A-02).
- **Governor file:** cand_num (A-01).

## Not checkable yet / inputs still needed

- **N-01. State-leg, AG and SoS file.** The 2024 benchmark file is not built. There are 85 raw chambers. 46 were parsed for these checks only, not to benchmark grade. 18 PDF-only chambers were not parsed: AK CO HI ID IL KS KY MO MT NE NM OR RI SD TX UT WI WY. AZ is a scanned image. WA AG/SoS was read visually from a scan.
- **N-02. ME-2 round 1.** No Maine US House source is in the collection (B-18).
- **N-03. CPS 2024 extract** (cps_sample_2024), needed for the anesrake weights.
- **N-04. WI-8.** Whether the MEDSL contest is the regular race or the same-day special can't be told from the files. Both races had the same two candidates.
- **N-05. AZ and WA certified Senate canvasses, and the FEC 2024 Senate file** (D-08, D-09).
- **N-06. IA party labels and the AZ transcription** (B-24, B-25).
- **N-07. OR nominations and SC party lines:** the OR abstract with all nominating parties, and SC per-line results (D-05, D-06).
- **N-08. UT SD12.** Its special status rests only on the collector's notes.
- **N-09. WA AG/SoS:** a second source for the scanned values.
- **N-10. Candidate identities, none of them benchmark candidates:**
  - NV-2 Kidd and PA-2 Bashir;
  - OR SoS Liam Keel;
  - ME-1 Bassile and OR-5 Aasen (possibly withdrawn);
  - the B3 third-slot names;
  - cross-year name collisions (Matt Hill, Phil Anderson, Alfeia Goodwin, Kevin Hoyt).
- **N-11. Checks that need files or runtime tables we don't have:**
  - respondent CD geography (no zip-to-CD crosswalk);
  - 2006–2020 skip rows at respondent level;
  - modal exceptions against runtime error rows;
  - CES_Reported_Errors against calculated RMSEs;
  - E6 cross-year party coding for 2024 AG/SoS/state-leg candidates;
  - the UF v0.4 CSV;
  - the per-district absent-party share;
  - the President NA rate against 2020;
  - Nov-2024 specials in AL, LA, MD, MS, NJ, VA;
  - NH certification wording;
  - the IN Governor secondary source.
- **N-12. DE President.** Stein and Supreme both show exactly 914 in MEDSL and FEC.
- **N-13. 2023 ACS PUMS release date** (D-15).

## Facts for the paper

All page numbers refer to the 2024 guide (US_ces_guide_other.pdf, 95 pp.). The p2_verify_guide agent confirmed every item below.

### Table 2 (non-YouGov providers)
2024: Dynata, Critical Mix, Prodege (p.16). The panel sentence is verbatim 2020 (see D-12).

### Table 4 (stage classification; `proposed_rows/ces_weighting_stage_variables_2024.csv`)
- **President-2024: Primary.** p.17 lists "2020 Presidential vote choice, and 2024 Presidential vote choice as needed" among the post-stratification variables, and p.18 says "presidential vote is used in the weighting process". "As needed" is not defined.
- **Governor and U.S. Senate: Primary.** p.17: "post-stratified across states and statewide political races (for governor and senator)". The figuresHQ cell 56 assertion holds.
- **Voting Turnout: Primary in 2022 → Secondary in 2024.** Turnout appears in neither the frame (p.16) nor the frame distributions, moment conditions or post-stratification list (p.17). Registration is used, but it is a different variable.
- **Age, Sex and Education:** matching (p.16), Stage-1 entropy balancing and post-stratification (p.17).
- **Hispanic Origin:** Stage 1 TRUE. It is in the frame distributions (p.17) but not the moment conditions; rule 20 takes the first sentence.
- **No stage at all:** family income, employment, union, veteran, residence, voting method, House, AG, SoS, and both state-legislative chambers.
- **Target strata:** undocumented (pp.14–16), coded FALSE as in 2018–2022.

### Table 5 (sample description)
- Field dates: pre-election October 1–November 4; post-election November 6–December 10 (p.6). The file agrees: starttime 2024-10-01 to endtime_post 2024-12-10. p.14 says "September–October", the 2020 phrasing; rule 20 takes the first sentence.
- N = 60,000 (pp.6, 14).
- Completion rate 33.2% (RR1, p.12). Note wording: D-14.

### Table S.5 (frame sources)
- ACS file: 2023, "full 2023 ACS citizen sample ... person weights on the public use file" (p.16).
- Registration: 2020 and 2022 CPS, registration only (p.16).
- Other attached variables: none described.
- "Two frames", with one described (p.16; Supp. F item 12).

### Table S.6 (disclosure)
- Panels: YouGov, Dynata, Critical Mix, Prodege.
- Dispositions (p.10): 97,072 / 9,768 / 3,006 / 182,654 / 4,051 (78,247 in the matching pool, p.16).
- RR1 0.332 (p.12; recomputed 0.33187). The other rates also recompute: RR2 0.365, RR3 0.339, RR4 0.374, COOP1 0.884.
- Post-election completes: 49,432 (p.28; tookpost == 2).
- Weight: commonpostweight.

### CES_Reported_Errors 2024 (p.18 Table 3; Figure 1 on p.19 shows the same values rounded)

| Office | Root MSE | Bias |
|---|---|---|
| President | 2.05 | 0.39 |
| U.S. Senate | 1.97 | 0.53 |
| Governor | 3.06 | 1.12 |
| State Attorney General | 3.67 | 1.27 |
| Secretary of State | 3.15 | 0.51 |

The guide computes these on vvweight_post and validated voters. It names the filter variable "TS_2024gvm" (p.18), which does not exist; the file has TS_g2024 (p.20). Its Senate figure pools CC24_411 with CC24_411b (the NE special, 266 respondents), as in 2020; the paper drops the second race (rule 3).

### Other facts
- **Weights:**
  - commonpostweight max 14.692639, mean 1, non-missing exactly for the 49,432 post-wave respondents. The trim cap is 15 (p.17). Appendix A (manuscript l.795) should add "14.7 (2024)".
  - vvweight max 15.09 and vvweight_post max 15.18, against the stated maximum of 15 (p.17). That sentence first appears in 2022, and the 2022 file already exceeds it, so under rule 20 report it for 2022 only.
  - 6.0% of post-wave weights are below 0.001 (26.6% of FL post respondents), against 5 respondents in 2022. Kish effective n is 12,574, against 16,556 in 2022.
- **Supp. E post-stratification:** 2024 again describes post-stratification on age, gender, education, race, born-again status, registration, and 2020 and 2024 presidential vote (p.17). The 2022 raking is gone.
- **Supp. F items that recur for 2024:** item 5 (Hispanic origin), 6 (interactions unspecified, p.17), 9 (no source for the born-again target), 10 (completed vs. matched cases, p.16), 11 (target strata), 12 (two frames) and 17 (post-election weight construction).
  - Item 16 stays 2008–2016: p.15 says "weighted sum" and p.16 says "weighted Euclidean", but no function is printed for 2018–2024.
  - Item 15 does not recur: CPS 2020 and 2022 predate the field period.
- **Guide version:** the cover is dated April 2025, but the guide cites Data Release 2 (August 18, 2025), and vote-validation matching was "performed in June and July 2025" (p.20). Cite it as the Release 2 version (2025).
- **Stale sentences:** the vote-validation paragraph's "differs from previous cycles" sentence (p.17) is stale, since 2022 already had missing vvweight for 18,325 cases. The text compares "Mean Squared Error" with a standard error (p.18), but Table 3 reports Root MSE.
- **Major-party-nominee overrides:** these contests go from 8 to 10 with ME and VT 2024 (B-08).
- **Contests to describe:**
  - NE regular Senate: Fischer (R) 53.19% vs. Osborn (I) 46.52%, no Democrat.
  - UT Governor: Lyman, a write-in with 13.57%, was not offered by the CES.
  - OR SoS: the CES listed Liam Keel, who is not in the returns, while Paravicini (PG, 3.56%) was on the ballot.
  - CA: respondents answered one Senate item for two races with the same candidates.
