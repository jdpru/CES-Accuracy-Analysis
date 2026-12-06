# Pre-2024 data bug fixes (Nov 15, 2026; updated Nov 27)

Bugs that change the 2006–2022 numbers. Sections 1–6 are committed locally on main:
- de78291: fixes 1–3. Fix 2's skip file was first touched in fc514cf.
- e2a29ae: fix 4 and the skip-file dedup.
- 6b95e8d: fix 5.
- faab40f: fix 6.

These commits are NOT pushed: GitHub push is blocked from the Cowork sandbox, so JD needs to run `git push` from his own terminal. analysisHQ.Rmd and figuresHQ.ipynb need re-running.

Section 10 (Nov 27) is committed in 906458f and a9f2c47.

**Rule for all offices:** a candidate's minor-party (fusion) lines count toward that candidate and their major party. Where each office applies it:
- House and Senate party tables: `calculate_state_level_party_proportions()`.
- State offices: `make_bp_prop_table()` (PrimaryParty).
- Governor: the returns file already combines lines.
- Candidate-level House, Senate, Governor and state offices: votes summed per candidate.
- President: `collapse_fusion_lines()` (fix 4).

## 1. Maine CD-2 2022 House rows (US_House_Returns_2006_2022.xlsx)
- Before: Poliquin 1,146,142, Golden 1,165,136, Bond 21,655, "BALLOT, EXHAUSTED" 322,778, write-in 393, total 2,656,104. Golden = 43.9%.
  - The Golden and Poliquin numbers were their round-2 counts (165,136; 146,142) with a stray leading "1". Bond and write-in were round-1 counts.
  - 322,778 is the report's TOTAL ballots line: 316,382 continuing + 1,020 overvotes + 5,376 undervotes. It is not an exhausted count.
- After: round-1 counts, matching how 2018 CD-2 is coded. Golden 153,074, Poliquin 141,260, Bond 21,655, write-in 393, total 316,382 (continuing ballots). Golden = 48.4%. Exhausted row deleted.
- Verified against the official tabulation (Maine Legislature LLDC, elec_20221108v.pdf).

### Independent verification of all Maine RCV-era races (Nov 15, verifier agent with maine.gov access)
- Checked: House 2018/2020/2022 both districts, Senate 2018/2020, President 2020.
  - Every candidate count matches the official SOS files.
  - No other race mixes round-1 and round-2 counts.
  - 2022 CD-2 confirmed against the SOS RCV report, including 322,778 = total ballots.
- Two stored totals include blank ballots: 2022 CD-1 (358,138 vs 349,176 in candidate votes; the difference is 8,962 blanks) and 2020 President (828,305, which includes 8,844 blanks).
  - No effect on results. Every House path recomputes totals from candidate votes (`recalculate_total_votes` statewide or district; the 2006 district path computes its own). `drop_president_nonvotes()` drops the BLANK VOTES row and recomputes the President total.
- 2018 Senate: the 64-vote row we label "RILEY, JAMES N., JR." is labeled "Others" in the SOS file. It is OTHER either way, so it has no effect.
- 2018 CD-1 and CD-2 have no write-in rows. Official files show no separate write-in count, and in CD-2 the four candidates sum exactly to continuing ballots.

### Why some House stored totals exceed candidate votes
After fix 5, 48 of 3,932 House races have a stored total above the sum of candidate votes.
- 44 are 2022.
  - The 2022 rows were hand-collected from state election sites: 99.6% of 2022 rows have a `source` URL, and no 2006–2020 row has one.
  - In states that report blanks, undervotes or spoiled ballots (NY, MA, HI, IA, ME, VT, WY), the collected "total" is total ballots cast rather than votes for candidates.
  - The gaps are 1–5% typically, and largest in lopsided or uncontested races: MA-4 28.6%, NY-13 17.5%, NY-9 14.1%.
- 4 are pre-2022 and tiny (≤0.6%), probably small write-in or scattering lines missing from the source (not verified): OH-11 2008 (185), RI-1 2008 (20), RI-2 2008 (31), NY-5 2018 (971; Meeks unopposed).
- No effect on results, because stored totals are never used (see above).
- No House rows are blank, over or under-vote rows posing as candidates. The only odd label is RI 2016 "None of the Above" (5 votes per district), a write-in name counted as OTHER.

## 2. Skip rows with a nonexistent variable (skip_conditions_final.xlsx)
- 12 rows used `ST_HOUSE_CANDIDATE_rc` / `ST_HOUSE_PARTY_rc`. The pipeline's variable is `ST_REP_*`, so they never matched. Rows: NY 2006, 2008, 2012, 2014, 2016; CT 2008. Renamed to `ST_REP_*`.
- Dedup: 5 State/Year/Race keys appeared twice with different Reason text, and both copies said Skip = TRUE. One row was deleted per key, keeping the reasons:
  - KS 2018 ST_SENATOR_PARTY: replaced "Special election" with the more informative "Election removed because all candidates for this race were mixed-in special election candidates".
  - MS 2018 ST_REP_PARTY; MS 2020 ST_REP_PARTY and ST_SENATOR_PARTY; MS 2022 ST_REP_PARTY: kept the original reason and appended "Also: all candidates for this race were mixed-in special election candidates." Each reason said something the other did not.
  - The file now has 872 rows and no duplicate keys.

## 3. Senate fusion lines counted as Other (analysisHQ.Rmd)
- Senate now uses `calculate_state_level_party_proportions()`, like the House. The Senate candidate-level table already summed lines per candidate.
- Benchmark Other share, old → new:
  - NY: 2006 12.9→2.0, 2010 14.6→1.5, 2016 12.0→2.2, 2018 9.5→0.1, 2022 10.7→0.5.
  - CT: 2010 4.3→1.6, 2012 7.6→2.1, 2016 7.7→2.2, 2018 3.9→1.1, 2022 1.8→0.0.
  - SC: 2014 8.9→7.0, 2016 5.1→2.5.
- Verified in R by running the Rmd's own Senate code on the real returns file:
  - All 304 state-years match an independent calculation (each candidate's votes summed across all their lines, assigned to DEM/REP if any line is DEM/REP).
  - Shares sum to 1.
  - The `calculate_party_errors()` lookup (Office == "US Senate", is.na(District)) finds exactly one row per state-year. The District column comes from house_prop_table's 2006 district rows.

## 4. President fusion lines (election_return_utilities.R)
- `assign_president_candidate_numbers()` only numbered DEM/REP lines, so NY's WF, Conservative and Independence lines fell into "Other Candidates" in both the party and candidate tables.
- New `collapse_fusion_lines()`, called at the top of `assign_president_candidate_numbers()`, merges each major-party candidate's lines into one row with summed votes. It stops if a candidate is on both DEM and REP lines. Both callers in analysisHQ.Rmd (party and candidate tables) pick it up.
- Tested in R: votes conserved, same row count, no duplicate cand_num, shares sum to 1. Only NY changes:
  - 2008: D 60.80→62.88, R 31.65→36.03, Other 7.56→1.09.
  - 2012: D 61.23→63.32, R 31.48→35.19, Other 7.28→1.48.

## 5. OH-11 2018 House rows copied from 2008 (US_House_Returns_2006_2022.xlsx)
- 2018 Fudge 212,485 and Goldstein 36,705 were the 2008 counts (Fudge vs. Pekarek). The stored total of 250,660 was already the 2018 figure.
- Corrected to Fudge 206,138 and Goldstein 44,486. With Bell's 36 write-ins, the rows sum to 250,660. Fudge's share goes from 84.8% to 82.2%.
- Scanned all four federal returns files for vote counts repeated across years in the same state/district (≥1,000 votes). Only two other matches turned up:
  - TX-35, 5,236 in 2018 and 2020: a verified coincidence (Patterson 2018; Mata Sr. 2020).
  - NJ Senate, 3,544 in 2012 and 2014: both real (see verification below).

## 6. Defect-catalog items checked Nov 15 (commit faab40f)
These were items 1, 2, 3, 6 and 7 in `2024-defect-catalog-and-check-plan.md` §5.
- **Table 12 guide RMSEs:** fixed. Stripped trailing spaces from 8 `Race` values in CES_Reported_Errors.xlsx (2008/2020 Senate, 2012/2022 Governor, 2016/2018 AG, 2016 SoS, 2020 President). Those cells had printed "--" in the Data guide row.
- **NH 2012 Hillsborough-37 (State House, not Senate):** fixed.
  - The two "McGuire" rows are two different people: Kevin T. McGuire (R, 6,772) and Vivian L. McGuire (D, 5,581). It is an 11-seat district with 11 D and 11 R candidates.
  - The rows are now K. McGuire and V. McGuire, so the R votes no longer group with the Democrat.
  - After this fix, no name appears on both D and R lines in any non-skipped state-year. The other 23 such cases are all in skipped state-years.
- **CT 2012 HD2:** the deletion was right for 2012, but those rows are needed in 2014 (see the correction below). The 2012 race is Carter R 5,342 + I 374 vs. DeMoura 4,921, total 10,637.
- **CT 2016 HD90:** dropped Fishbein's special-election row (6,570; total 11,322). The regular election is Fishbein 7,051 (R 6,643 + I 408) vs. Reynolds 4,860, total 11,911.
- **Galvin AK-AL:** see the correction below.
- **ND SoS 2022 (Ohio names):** confirmed from the CES 2022 data. 112 of 113 ND respondents shown names saw Chelsea Clark (D) and Frank LaRose (R), Ohio's candidates; ND's actual candidates were Howe (R), Powell (D-NPL) and Tuttle (independent). Still undescribed in the paper; the text belongs in Supplement C's "candidate list did not match the ballot" paragraph, with the prose going to a Sonnet subagent.
  - Ohio respondents themselves were almost never asked SoS in 2022 (3 answers), and Ohio 2022 SoS does not appear in most_specific.xlsx.

### Verifier agent 3 results (Nov 15): items 1–9 of the follow-up prompt
- **Match official sources:**
  - OH-11 2018 (House Clerk 2018).
  - NY President 2008 and 2012 lines (Clerk).
  - All Senate fusion lines in NY, CT and SC; no missing minor lines.
  - NH McGuires: two people, with separate full-name entries in the NH Manual 2013.
  - CT HD90 2016: two same-day elections (CT Statement of Vote, pp. 177–178).
  - NJ 3,544 in both years (NJ official tallies).
  - Guide RMSEs for 2006 and 2010–2022.
- **Source conflicts, no change made:**
  - NY 2010 Senate: ours = FEC, and equals the Clerk's combined Schumer total of 3,047,880. NY's archived original return is about 650 votes different.
  - NY 2016 Senate: ours = NY's revised return (Mar 2017). The earlier Clerk report differs by a few votes.
  - NJ 2012: the Clerk has Turkavage at 3,532.
- **2008 guide RMSEs are NOT in the 2008 guide.** It reports standardized RMSEs (President 0.964, Governor 0.876, Senate 1.256), so our 2.43, 3.22 and 4.65 have no documented source there. The Senate 4.65 newly appears in Table 12 after the whitespace fix. Nov 27: JD believes they came from another source and is checking; do not blank them meanwhile. **Resolved Nov 29:** JD found the source: Ansolabehere and Rivers (2013), "Cooperative Survey Research," Table 2, p. 319, "Root mean squared error" (President 2.43, U.S. Senator 4.65, Governor 3.22); BibTeX key `ansolabehere_cooperative_2013`. Values kept; the Table 12 note and the manuscript sentence that calls them guide values need to cite this source.
- Weighting note for the Table 12 text: the guides' accuracy tables use different weights across years (e.g. vvweight_post and validated voters in 2018–2022), so describe them as the guides' published weighted figures.

### Corrections to the Nov 15 work
- **Galvin AK-AL 2020.** The 2020 general ballot listed her as "Democratic Nominee" (the 2018 ballot said "Alaska Democratic Party Nominee"; her registration was undeclared/nonpartisan), while the CES showed "Independent". Nov 27 decision: no skip. Our returns and the CES both code her as Other, so the party comparison is consistent, and House is also compared at the candidate level.
- **CT HD2:**
  - The rows deleted from 2012 (Fay 3,287; Carter R 4,110 + I 308) are the official 2014 result.
  - The rows labeled 2014 (Allie-Brennan vs. Duff, total 11,742) were 2016.
  - CT 2016 was missing districts 1, 2 and 3. Districts 1–3 were shifted by a cycle in 2012–2016.
  - Fixed Nov 27 (section 10).

## 7. Agent 2 audit of 110 multi-total contests (files received Nov 15)
Files: election_returns_audit.csv (492 rows; copy in notes/), contest_findings.csv, connecticut_hd2_2006_2022.csv. All 484 input rows match our file exactly.

### What actually affects results
- 253 DROP rows:
  - 82 are already removed by mixed_in_special_election_candidates.xlsx.
  - 124 are in unused state-years (odd years, skipped, or territories).
  - **47 are live:**
    - Oklahoma 2008: 27 rows that are 2006 results (exact duplicates of the 2006 rows). The first count of 21 was wrong; all 27 were checked on Nov 27.
    - CT: 7 rows, shifted one cycle.
    - Specials and recalls: CA 2018 SD29 recall "No" votes recorded as Newman; CA 2022 AD62 June special; MI 2006 HD29 and MI 2016 HD11 same-day partial-term specials; WI 2018 AD42 June special; PR (unused).
    - Wrong district: GA 2010 Golden belongs in SD8; IA 2006 Hartsuch belongs in SD41.
    - Two blank-vote withdrawn candidates: CT 2022 HD144, ME 2022 HD27.
- 8 ADD rows: CT 2014 HD3 Gonzalez 2,171 and Wilson 230; MI 2006 HD29 Barr 1,110 and Shattuck 0; KY 2010 HD41 Gibson 6; plus 3 CT fusion splits.
- 54 CHANGE rows have no effect on results: total_votes is unused; PR names; party_original changes that stay Other; a 1-vote NH change.
  - The CT 2018/2020 fusion splits (Feehan; HD48 Smith and Shilosky) also don't change party sums, and the 2018+ CT rows store combined labels. Recommendation: skip them.

### Where "DROP" is the wrong action (the rows must move instead)
- CT HD25: the 2010 rows for Mayo 78 and Ouellette 55 belong to 2012, where the contest total of 4,862 needs them.
- CT HD1–3 are shifted one cycle in 2012–2016:
  - The 2012 label holds both the 2012 and the 2014 races (HD1: Ritter 3,566 and Lerman 328 are 2014; HD3: Wilson 230 is 2014).
  - The 2014 label holds 2016 races: HD2 verified; HD3 Gonzalez 4,454 verified; HD1 Ritter 5,662 vs. Lerman 489 now confirmed by agent 4 (official contest 4810, total 6,151).
  - 2016 is missing HD1–3.
  - Still unconfirmed: whether HD3 2016 had any candidate besides Gonzalez.
- CT HD1: the 2008 row Kenneth Lerman 398 (total 5,129) is 2010's (agent 2 said drop, agent 4 lists it as missing from 2010), so move it to 2010.
- GA Golden and IA Hartsuch: keep the rows (only the district label is wrong). Statewide sums are unaffected either way.
  - GA 2010 SS has labels 7 and 8 shifted, and label 9 is missing; all races are present and there are no duplicates.
- Other checks: no other CT district has the same candidate and votes in two years, so the shift is confined to HD1–3 and HD25.

### Effect of the full plan on state-level party shares
- OK 2008 SH: D −0.92, R +1.07.
- CA 2018 SS: D −0.42.
- CT 2016 SH: D +0.36.
- CT 2014 SH: D −0.26.
- CA 2022 SH: D −0.23.
- MI 2006 SH: D −0.22.
- CT 2012 SH: D −0.10.
- MI 2016 SH: D −0.08.
- Everything else: under 0.05.

### Decisions for JD (decided Nov 27, section 10)
- Same-day specials for the same seat (CT 2016 HD90, MI 2006 HD29, MI 2016 HD11): exclude.
- Non-November specials and recalls: exclude.

## 8. Major-party candidates with wrong party labels in state-legislative returns
Found by scanning for districts won by a candidate labeled non-D/R. Input for the agent: notes/party_label_audit_input.csv (1,539 rows).
- **MI 2016 State House (severe):**
  - Labels are swapped within districts, e.g. Rabhi, Greig, Schor, Brinks and Hoadley (all D) are labeled Green or Libertarian.
  - The benchmark reads D 55.8 / R 29.8 / Other 14.4. Libertarians are credited with 438k votes in 25 districts.
- **MO 2010 State House:**
  - 24 districts are won by candidates labeled Libertarian, Constitution or Independent who are Republicans (Weter, Barnes, Lichtenegger, Leara, Schad, Haefner…).
  - office_district is garbled ("State Republican Partyresentative"), suggesting a bad find-and-replace.
- **GA 2012 State House:** 6 major-party winners labeled Independent (Abrams, Williams, Bennett and Smith are D; Casas and Kelley are R).
- **ID 2006 State Senate:** Brad Little (R) is labeled Constitution; Jim Hammond (R) is labeled Independent.
- **CT 2010 State House:** 4 Democrats (Altobello, Larson, McCrory, Edmonds-Walker) have only an Independent line. Either the D line is missing or the label is wrong.
- **IN 2006 State House:** 4 non-D/R winners (Voegele, Thomas, Aguilar, Kelver). Not checked.
- **SC 2012 State House:** 5 petition-candidate winners (Felder, Ridgeway, Rivers, Ryhal, Hardee). They were real petition candidates after the 2012 ballot decertifications. Decided Nov 27: exclude the chamber-year.
- Legitimate cases, no action: NE (nonpartisan), the territories, VT Progressives, AK independents, WY Roscoe and Burt, RI Filippi.

## 9. Agent 4 party-label audit results (Nov 15)
Files: party_label_audit.csv (1,539 rows + 11 missing lines), _summary, _missing_extra, _special_cases, _failed_urls. Mismatches are counted against official sources.
- **MI 2016 SH:** 223 wrong party labels (93 D→R, 59 R→D, 23 Lib→D, among others). It looks like a party column shifted between rows.
  - 3 HD11 partial-term same-day rows (falls under the same-day-special decision).
  - 6 missing lines: Beth McGrath (unaffiliated) 3,643 in HD39, plus 5 write-ins of 2–26 votes.
- **MO 2010 SH:** 184 wrong labels (72 R→D, 53 D→R, 15 Constitution→R, among others).
  - District 14 is missing entirely: Meadows D 4,542, Conway R 8,886.
  - Missing named write-in: Miller (HD72) 598.
  - Garbled district names.
- **IN 2006 SH:** labels are all correct, but **all 175 vote counts are wrong**. Each candidate carries the previous row's votes (a one-row shift). The fix is to replace every count with the official one.
- **GA 2012 SH:** 10 label fixes:
  - 7 Independent → D/R (Abrams, Williams, Bennett, Smith → D; Casas, Kelley, Hopper → R).
  - 2 stray-quote labels ('Democratic Party"').
  - Kidd D → Independent.
- **ID 2006 SS:** Little and Hammond → R. Missing named write-in Dan Roberts (SD34) 720.
- **CT 2010 SH:**
  - Altobello, Larson, McCrory and Edmonds-Walker → Democratic (their only line).
  - Labriola (HD131) votes 2,193 → 6,652.
  - Lerman 398 missing (the misfiled 2008 row; move it).
  - Mayo and Ouellette are 2012 rows (move them).
- **SC 2012 SH:** McEachern R→D, Brady D→R. Vote fixes: Putnam 12,543→12,534, Tallon 12,379→12,319, Wood 9,282→9,828.
- **Benchmark shifts from applying the official values (statewide shares):**
  - MI 2016: D −6.70, R +19.39, Other −12.70.
  - MO 2010: D −2.32, R +12.92.
  - IN 2006: D −1.86, R +6.81.
  - ID 2006: R +4.18.
  - GA 2012: D +2.09, R +1.05.
  - CT 2010: D +1.21.
  - SC 2012: D +0.52, R −0.52.
- **SC 2012 petition candidates:** 26 were on the ballot as Petition. Official 2012 party filings show 20 R (74,864 votes, 4.71% of the statewide vote) and 6 D (24,373, 1.53%).
  - Caveats: Steinberger's R affiliation comes from news only; Merritt filed as D but called himself an independent by October.
  - Assigning them would cut Other from 6.9% to about 0.6%. Decided Nov 27: exclude the chamber-year instead.

### Undetectable-error risk and the cross-check
- The IN 2006 vote shift was invisible to every internal check: contest totals were recomputed from the shifted votes, and party labels were correct.
- The MI and MO label shifts show up as cross-year party flips (24% and 21% of D/R candidates vs. ≤6.5% elsewhere). No other state-year looks like that.
- An independent cross-check needs an external dataset: Klarner State Legislative Election Returns 1967–2022 (Harvard Dataverse), which is blocked from Cowork.
  - Our statewide shares for every chamber-year are in notes/our_statewide_legislative_shares.csv (recomputed after the Nov 27 fixes), which goes to the agent with the comparison prompt.

## 10. Fixes applied Nov 27 (commits 906458f, a9f2c47)
JD's decisions (Nov 27):
1. Exclude same-day same-seat specials.
2. Include November specials in seats with no regular race that day.
3. Exclude SC 2012 State House.
4. No Galvin skip.
5. On hold: JD is checking where the 2008 guide values came from; do not blank them.
6. Build a corrections log.

Backups of the pre-fix files: `_backup_2026-11-27/` beside each file. Cell-level record of everything below: `notes/benchmark_corrections_log.csv` (README `notes/benchmark_corrections_log.md`; diff script `notes/corrections_log_diff.py`). The log covers every change to the five returns files, the skip file, the special-removal list and CES_Reported_Errors.xlsx since each was first tracked (Jan 2026).

### State_Legislative_and_Constitutional_Offices_2006_2023.xlsx (108,697 rows incl. header)
- Agent-4 party labels and votes applied for MI 2016, MO 2010, GA 2012, ID 2006, CT 2010 and SC 2012. All 175 IN 2006 vote counts replaced, and IN 2006 total_votes recomputed.
- 6 MO 2010 names restored that the old find-and-replace had damaged (Witte, Fischer, Peters-Baker, Shumake, Ragsdale, Lindemann).
- CT rows moved to their true year: 2008 HD1 Lerman → 2010; 2010 HD25 Mayo, Ouellette → 2012; 2012 HD1 Ritter 3,566, Lerman 328 and HD3 Wilson 230 → 2014; old 2014 HD1–3 rows → 2016.
- 18 rows added: CT 2014 HD2 (Carter R 4,110 + I 308, Fay 3,287) and HD3 Gonzalez 2,171; MI 2006 HD29 Barr 1,110 and Shattuck 0; KY 2010 HD41 Gibson 6; MI 2016 McGrath 3,643 and five write-ins; MO 2010 District 14 (Meadows 4,542, Conway 8,886) and Miller write-in 598; ID 2006 SD34 Roberts write-in 720.
- 30 rows deleted: the 27 OK 2008 copies of 2006 rows, and withdrawn blank-vote candidates CT 2022 HD144 Boccuzzi, CT 2022 HD5 Jones and ME 2022 HD27 Vaillancourt. A duplicate CT 2014 HD3 Wilson row created by the move was also removed.
- IA 2006 Hartsuch relabeled SD41. GA 2010 Golden left as is (no statewide effect).
- 1,158 garbled district labels cleaned (MO 2006/2008/2010, OH 2010). About 150 candidate names elsewhere still carry pasted party words (cosmetic; not fixed).
- Not applied: CT fusion splits, total_votes rewrites, PR names.

### mixed_in_special_election_candidates.xlsx (274 → 107 rows)
- Removed 175 November-day specials in seats with no regular race (decision 2). This includes Alaska 2020 SD-M, which the first pass missed because Alaska districts are letters.
- Removed MA 2018 1st Suffolk Senate Collins 50,180 and Osgood 22: the regular November result, listed by mistake.
- Added 10 specials to exclude: CA 2018 SD29 recall (Newman 66,197), CA 2022 AD62 (McKinnor, Pullen-Miles), MI 2006 HD29 (Jones), MI 2016 HD11 (Plawecki, Pope, Sosnowski), WI 2018 AD42 (Rubinstein), PR ×2.
- 7 keys still match nothing (LA HD86 2018 ×2, MA 1st Suffolk & Middlesex 2022, PR ×4). Harmless.

### skip_conditions_final.xlsx (872 → 874 rows)
- SC 2012 ST_REP_CANDIDATE_rc and ST_REP_PARTY_rc, Skip TRUE (26 petition candidates, 6.2% of the vote).

### Checks after the fixes
- All seven agent-4 state-years match the official D/R/Other shares exactly (CT 2010 52.05/46.82/1.12; GA 2012 36.95/62.74; ID 2006 35.76/63.06; IN 2006 49.15/49.89; MI 2016 49.13/49.20/1.67; MO 2010 38.46/59.80; SC 2012 35.53/57.60).
- CT has 151 districts every even year; no CT contest has more than one total; no removal key matches more than one row; no garbled labels are left.
- 38 chamber-years move by ≥0.05 point (37 used in the paper). Largest: MI 2016 SH R +19.4; MO 2010 SH R +12.9; IN 2006 SH R +6.8; ID 2006 SS R +4.2; IL 2020 SS R −3.1; AK 2020 SS D −2.5; TN 2018 SS R +2.3; HI 2020 SS R +2.2.
- Party-flip scan: MI 2018 and MO 2012 no longer flag; the highest rate left is AL 2014 House at 6.5%.
- Third-party-winner scan: only real independents remain, except Oregon 2016 State House.

### Oregon 2016 audit results (applied Nov 27, commit a9f2c47)
Agent output: `notes/agent_outputs/oregon_2016_audit.csv` and `_summary.md`. Source: certified SOS results PDF (votes), SOS results site (nominations). Backup: `_backup_2026-11-27_oregon/`.
- 11 party labels fixed: Verbeek → R; Greenlick, Doherty, Williamson, Southwick, Gallia → D; Hershiser, Cousineau, De Klotz → R; Haffner → Libertarian; Langley (Independent, Republican) → R under the fusion rule.
- 11 vote counts fixed: HD30–33 carried the count from two candidates earlier (Mason, Witt, Miller, Bobek, Boone, Verbeek, Greenlick); HD3 Wilson and Johnson held HD5's counts; McMenamin 9,199 → 9,799 and Tlustos-Arnold 18,472 → 18,742 were typos.
- Added Bill Kennemer (R, HD39) 22,160. Fixed 15 names and the "State Senator Dsitrict 25" label.
- Result: House D 50.49 / R 44.91 / Other 4.60 (was 46.49 / 44.23 / 9.28), equal to the official shares excluding write-ins. Senate moves under 0.05.
- Not added: district write-in totals (9,033 House, 6,809 Senate votes). The file has no Oregon write-in rows in any year, and only 8 states have any.
- 12 candidates were nominated by both major parties (House: Olson, Sprenger, Greg Smith, Barreto, Bentz as R+D; Malstrom, Witt, Gorsek as D+R. Senate: Baertschiger, Hansell R+D; Hass, Burdick D+R). Under the cross-nomination rule below, both Oregon 2016 chambers are excluded from the party comparison.

### D+R cross-nomination rule (decided Nov 27)
- The fusion rule covers only minor-party lines: a D candidate who is also on the Working Families or Independent line counts as D. It says nothing about a candidate nominated by both Democrats and Republicans. The earlier wording "any Democratic line counts as D" was wrong and is withdrawn (it is still how `PrimaryParty` in `make_bp_prop_table()` is coded; it only acts on chamber-years that stay in under the rule below).
- A D+R cross-nomination that is a data error gets fixed in the returns. A real one triggers the rule.
- Rule (state legislature, party comparison): exclude the chamber-year when D+R cross-nominees hold at least 1% of the chamber vote, or enough to flip the D−R margin. This is the test already used for NH 2006 and WA 2012/2016. Below the threshold, cross-nominees count with their registered party. State legislatures have no candidate-level comparison, so CANDIDATE skip rows are added only for consistency.
- Excluded: NY House 2008, 2012, 2016; NY Senate 2008, 2010 (flip: 0.81% vs a 0.44-point margin), 2012, 2020, 2022; SC 2012 Senate (Tom Young, 2.26%; possibly a data error, being verified); VT House and Senate 2006, 2008, 2014, 2020, 2022; OR House and Senate 2016, 2022; NH 2006 House (unchanged).
- Back in (were excluded for any D+R candidate): CT 2008 House (Johnston, 0.66%), NY 2006 House (Seminerio, Cymbrowitz, Hikind, 0.84%), NY 2014 House (Kearns, 0.94%), NY 2014 Senate (Diaz, 0.79%), NY 2016 and 2018 Senate (Felder, 0.92% and 0.72%). All are registered Democrats with their larger vote on the D line. Felder caucused with Senate Republicans in 2013–2018; his votes count as D.
- 748 of 803 chamber-years are now used. Known D+R candidates: `notes/dr_cross_nominees_known.csv` (132). An inventory agent is checking for hidden cases (other Oregon years, VT 2010–2018, other states) and verifying the known list.
- Paper text: Supplement C's exclusion count and description of the fusion/cross-nomination exclusions need updating.

### D+R cross-nomination inventory applied (Nov 28; commits 545bfa1, f93112f)
- Code (545bfa1): `make_bp_prop_table()` no longer counts any D line as D. Minor-party lines still fold into the candidate's major party. A D+R cross-nominee (separate lines, or a party_original naming both parties) gets the party in `data/misc./cross_nominee_party.xlsx`; an unassigned one in a race that is not skipped stops the run. Tested in R against the previous version: identical shares in every non-skipped state-year. The agent on main is adding `check_cross_nominee_rule()` (uncommitted when f93112f was made); the f93112f data passes all four of its checks.
- Inventory: `notes/agent_outputs/dr_cross_nominees_inventory.csv` (350 qualifying appearances; handoff notes beside it). 349 matched to our rows; the 202 that our file showed with one party now have their official nominations in party_original.
- 30 more chamber-years excluded under the 1% rule: PA House 2006–2018 and Senate 2008–2016; OR House 2010, 2012, 2014, 2018, 2020 and Senate 2012, 2014, 2018; VT House and Senate 2010, 2012, 2016, 2018; NH Senate 2006 and 2014. VT is now excluded in every year, PA through 2018, OR except 2006 and 2008. 719 of 803 chamber-years are used.
- SC 2012 Senate back in: the D+R "Tom Young" rows in SD26 were Nikki Setzler (D, 21,856) and Deedee Vaughters (R, 14,246); Young ran in SD24 (R/Petition).
- Kept cross-nominees given their registered party (all in `cross_nominee_party.xlsx`, now 24 entries): NH House 2008 Stohl R, Garrity R, Wall D; 2010 and 2012 Wall D; 2014 Wall D, Ebel D, Kidder R; 2016 Wall, Ebel, Keans D; 2018 Bergeron, Wall D; MA 2014 Calter D; PA 2020 Longietti D, Heffley R. Effects: MA 2014 House D +0.71; NH House D +0.09 to +0.74 (2008–2016).
- PA votes fixed: Sainato 2008 24,924 → 24,294; Eichelberger 2010 33,168 → 67,457 (Blair County was missing); Longietti 2020 28,297 → 28,282; Heffley 2020 28,398 → 28,339.
- Open: Maine 2012 Senate District 8 (D+R status unresolved; one district is about 3% of the chamber vote, so a cross-nominee there would exclude the chamber-year); NH 2020 House (count unknown; other NH House years run 0.3–0.7%). States beyond the 12 audited case by case were only screened legally.

### New problem: New Hampshire 2010 House is missing five counties
- Belknap, Carroll, Cheshire, Coos and Grafton are absent: 66 districts and 1.47M votes, versus 102 districts and 2.67M in 2008. The source_url column says "outreach". The chamber-year is used in the paper. Coulombe (D/R, Coos 4, 2,699) cannot be added until Coos is present.
- Our 2010 rows: `notes/nh_2010_house_ours.csv`. An agent prompt for the full official returns is in the master checklist.
- District-count scan, other flags: MO and OK 2010 Senate have lost district labels (candidates and votes present); the other low counts look like unopposed seats left off the ballot. The Klarner check compares district counts.

### Oregon 2016 State House as first found (now fixed, see above)
- Democratic winners carry wrong labels: Williamson (HD36) Libertarian, Doherty (HD35) Independent, Greenlick (HD33) Republican. Witt (D, HD31) has 2,498 votes to Miller's 11,473, which looks like shifted votes.
- Other gets about 9% of the statewide vote. The chamber-year is used in the paper and has no skip. The cross-year flip scan did not catch it.
- The SOS PDF is blocked from Cowork. The agent prompt is in the master checklist; its input is `notes/oregon_2016_audit_input.csv`.

### Still to do
- JD: run the cross-nomination inventory and Klarner prompts, re-run analysisHQ.Rmd → figuresHQ.ipynb → sensitivity analyses, and tell Matthew and Gabriel. The Nov 27 work is committed without the `_backup_*` folders.

## 11. Fixes applied Nov 28 (commits d5dd3bc, e54bc08, and the NH 2006–2016 commit)
Cell-level record of everything below: `notes/benchmark_corrections_log.csv`. Backups: `_backup_2026-11-28*` beside each file (not committed).

### Cleanup (d5dd3bc)
- NE 2018 AG Argyrakis row deleted (withdrew; not on the ballot). GA 2012 HD30 and MI 2006 HD29 special flags set to False. 16 names damaged by the old find-and-replace restored.
- Removal list: MA 2022 key fixed; 6 dead keys deleted (LA HD86 2018 ×2, PR ×4); 101 rows.
- Federal files: `#`/`*` markers stripped from 7 US Senate names (override for VT 2018 Zupan updated); 17 US House names normalized, TX-3 Srivastava and OH-10 Esrati fixed, 48 contests' totalvotes set to the candidate sum; Governor "Gimenez, Carmen Jackie" and OTHER; President JACOB-FAMBRO. The President and Governor files were patched in the XML because openpyxl drops cached formula values.
- OK 2014 AG skip reason rewritten (Pruitt unopposed; no AG votes in the returns).

### New Hampshire 2010 House replaced (e54bc08)
- The 526 unofficial "outreach" rows (five counties missing) were replaced by 750 rows from the official NH SOS county returns, final after recounts: 103 districts, 1,936,357 votes. Source and per-row pages: `notes/agent_outputs/nh_2010_house_official_candidates.csv` and `nh_2010_house_HANDOFF.md`; the returns' notes column cites it on every row.
- Cross-nominees Coulombe (Coos 4) and Wall (Strafford 7), both Democrats, are in `cross_nominee_party.xlsx`.

### Colorado, Georgia, MO/OK (e54bc08)
- Source: official audit, `notes/agent_outputs/official_audit_2026-11-28/`.
- CO 2010 AG: deleted the "Dan Maes / Tambor Williams" row (the governor ticket). CO SoS: deleted 2010 "Danny E. Stroud" (a House candidate) and a blank 2022 "Jeff Orrok" row; Pam Anderson 2022 1,045,482 → 1,045,582; Campbell → American Constitution Party; Thorne → Unaffiliated (write-in).
- GA 2010 HD30: note that Dunahoo was the only candidate. MO and OK 2010 Senate district labels restored.

### Skip file (e54bc08)
- WA 2016 State House excluded under the hybrid-label rule: seven "Independent Democratic" party-preference candidates, 198,091 votes (3.4%). Same wording as WA Senate 2012/2016.
- Nebraska: State Senate excluded explicitly in all nine years (nonpartisan ballot; the returns have no party labels), and the State House reasons now say there is no lower chamber. No result changes: CES left the State Senate item blank for Nebraska respondents in every year except 2010, which was already skipped.

### New Hampshire 2006–2016 replaced with official returns
- Source: NH SOS county and Senate returns (final after recounts), cross-checked to the Manual for the General Court. Audit package: `notes/agent_outputs/nh_2006_2016_audit/` (README; `vote_reconciliation.csv` bridges our old totals to the official ones with zero residual).
- Replaced chamber-years: House 2008, 2012, 2014, 2016; Senate 2006, 2008, 2010, 2012, 2014, 2016 (3,129 old rows → 3,193 official rows).
- What was wrong before: 2008 House 6 missing candidates, 27 wrong-district rows, a duplicate and 2 non-ballot rows; 2012 House 10 missing and 8 Strafford rows duplicated as Sullivan; 2014 House 59 missing candidates (116,363 votes); 2016 House one 5-vote error; 2006 Senate Letourneau/Estabrook parties reversed; 2008 Senate an Independent Moderate (2,690) counted as D; 2014 Senate Pierce (D+R) shown as Independent.
- Statewide shares (D/R), before → after: 2008 House 52.08/47.64 → 51.00/48.57; 2008 Senate 52.05/47.95 → 51.63/47.95; 2012 House 48.93/50.83 → 48.85/50.67; 2014 House 41.50/57.76 → 43.27/55.98. 2016 House, 2010/2012/2016 Senate unchanged. 2006 and 2014 Senate stay excluded (D+R 6.9% and 4.0%).
- Labels: a minor line plus one major party counts as that party (fusion rule): Roll, Stiller Ward (I+R, 2008), Lachance (U+R), Madigan (I+R, 2012) → R; Cheney (I+D, 2016) → D. D+R cross-nominees in the kept House years are 0.29–0.74% of the vote with no flip, so they count with their documented party; their `cross_nominee_party.xlsx` keys now use the official district strings.
- Known gaps in the audit: the 2014 House all-vote figure of 1,559,968 is 17 votes off the selected candidate total plus scattering; Timothy J. Smith (Hillsborough 17) is 1,178 in the county recount but 1,188 in a Manual appendix (1,178 used).
- Still unofficial: NH 2006 House (county-level aggregates, wrong election date; excluded) and NH 2018–2022 (not audited).

### Klarner cross-check (findings; fixes pending the verification agent)
- Compared every used chamber-year with Klarner's district totals: 93 used chamber-years flagged. Ours looks wrong in IL 2014 (both chambers, 27–29% of the vote), MD 2010 and 2014 (both chambers, about 20% low), OH 2010 Senate (Buehrer 8,579,800), IN 2006 Senate (one row shifted), CO 2010 Senate, UT 2006, KY 2006 Senate, OK 2008 and 2010 House, AK 2012, NH 2014 House (now fixed above), and party labels in MT 2008 House, NV 2008 Senate, TN 2012 Senate and SD 2006 Senate. SC 2008 is exactly 2× Klarner (unclear which is right).
- Klarner is wrong for NH 2022, VT 2018 Senate and ID 2020 HD2B. Write-in and nonpartisan coding differences are left as they are.
- Inputs for the verification agent: `notes/klarner_verify_districts.csv` (860 rows) and `notes/klarner_verify_chamber_years.csv` (67).

### Still to do
- JD: run the Klarner verification prompt; then apply its fixes and re-run analysisHQ.Rmd → figuresHQ.ipynb → sensitivity analyses, and tell Matthew and Gabriel.
- Paper (via Sonnet subagent): the cross-nomination 1% rule, the hybrid-label rule (WA), Nebraska's exclusion, the SC 2012 House exclusion, the updated exclusion count, and a sentence on returns corrected from official sources.

## 12. Klarner verification audit applied (Nov 29; commits 59c9ab7 and 7912240)
Decisions (JD, Nov 28): apply the official values; hybrid-label rule covers "Independent"-type Washington labels only, with below-threshold ones counted as the party they name; AR 2006 Mark Martin R. JD added (Nov 28): change our data only where a finding in real data is verified.

Source: `notes/agent_outputs/klarner_verify_2026-11-28/` (the agent's README, part_A/part_B, input_only, supporting_evidence ledgers). Backups: `_backup_2026-11-29/` beside each file. Cell-level record: `notes/benchmark_corrections_log.csv`.

### Verification standard used
- A change was applied only when a second independent source agrees with the official value. 1,591 of 1,608 inserted rows have exactly the same votes and party in Klarner's SLER. The 4 that Klarner lists under a different name form (Conroy IL HD46, O'Donnell MD 29C ×2, Cobb-Hunter SC HD66) were matched by hand.
- Removed rows (127) are absent from both the official returns and Klarner: off-date specials (TX 2020 SD14/SD30, KY 2020 SD26/SD38, AR 2018 SD16/SD29), March primary candidates (IL 2014), shifted rows (CO 2010 incl. Treasurer Kennedy 842,877), duplicated or extra rows (OK 2008/2010).
- Not changed because ours already equals the official count: AR 2006 House (Martin already R), WV 2006/2008/2010 rows, MT 2020 (Klarner has a stray leading 1 in three counts), ID 2020 HD2.
- Pending exact counts (10 rows, applied from the official recount/amendment source, marked PENDING VERIFICATION in notes): AK 2022 HD15 and SD E (first-round after recount; Klarner 1–2 votes lower), CO 2010 SD16 (amended abstract; Klarner 24–51 lower), ME 2014 SD25 (adjudicated; Klarner ±8–14). Our old values were far off in each.
- Follow-on fixes found by checking each chamber-year against the official totals: OK 2010 House 14 extra rows removed (duplicates and other candidates in 11 districts; absent from official and Klarner, 67,799 votes); IA 2006 House 6 petition/minor nominees added (6,394 votes, exactly the gap to Klarner).

### Result
- 51 of 69 audited chamber-years now equal the official D/R/total exactly. Of the rest, 9 are known conventions (named write-ins we keep: ID 2020, KY 2020, MA 2020, MT 2020; NH 2014 dual nominees; AR 2006 Martin; UT 2006 source errata; AK 2022 House and ME 2016 small Other/D differences) and 9 need verification (AZ 2016 Senate, MO 2016 Senate, MT 2008 House, MA 2006 Senate Delgado, ME 2014 Senate, AK 2012 both, SD 2006 Senate, WY 2012 House). File: `notes/verify_2026-11-29/chamber_totals_vs_official.csv`.
- 64 chamber-years move by ≥0.05 point; 60 are used in the paper. Largest D-share moves: OH 2010 SS +39.0, IN 2006 SS −28.7, CO 2010 SS −28.3, IL 2014 SH +12.6, IL 2014 SS +7.6, MT 2008 SH −5.9, NV 2008 SS +5.8, OK 2010 SH −5.8, KY 2006 SS +5.3.

### Washington hybrid labels
- Excluded (labels in our returns and in the official SOS labels agree): WA 2014 State House (Hurst "Independent Dem.", Benn "Independent R", Fortunato "Ind. Republican"; 1.41%) and WA 2018 State Senate (Wang, Pham "Independent Republican"; 2.15%). Already excluded: WA Senate 2012 and 2016, WA House 2016.
- Below threshold, counted as the named party: party_simplified set to R for "Cut Taxes G.O.P." (2008 House), "Independent R", "GOP/Independent", "Independent-GOP" (7 rows).
- Held: WA 2020 Senate (Reynolds) and 2020 House (Moore). The audit says their ballot label was "Ind. Republican"; our returns say "Republican Party", so the label needs verifying before the 2020 Senate (1.60%) is excluded.

### Oregon 2008 Senate: no change (correction to the Nov 28 recommendation)
- The seven D+R "cross-nominations" were write-in wins in the other party's primary. The official November abstract and ORESTAR print one party for each (`supporting_evidence/or_nominations/findings.md`). Our rule looks at the November returns, so they are not cross-nominees there.

### Independent verifier results (Nov 29; commit 7912240)
Output: `notes/agent_outputs/legislative_returns_verification_2026-11-29/` (README and five CSVs). Backups: `_backup_2026-11-29b/`.
- Spot check: 72 of 77 applied changes confirmed exactly; the other 5 are conventions or the Stransky district below. Of the 127 removals, 108 confirmed outright; the 19 flags are 16 Oklahoma unopposed winners (our removed counts were the previous election's; correct to remove), one Colorado write-in (Blanchard 14; correct to exclude as a nominee), and Magaña (OR 2006 SD8) and Weidner (SD 2006 SD26), which are in our file under corrected spellings (the verifier did not have the full file).
- The 10 pending rows are confirmed. Alaska 2022 uses the official raw first-choice count after the recount, the same measure as every other Alaska 2022 row (the RCV Round 1 report differs slightly by definition).
- Applied: AK 2012 HD34 (Kreiss-Tomkins 4,125 → 4,130; Thomas 4,091 → 4,098) and SD J (French 7,593 → 7,605; Bell 7,542 → 7,546) recounts; ME 2014 SD10/SD15 Dec 1 certified counts (Cushing 10,434, Fontaine 4,597, Cornell du Houx 4,600, Katz 11,938); UT 2006 official county counts (Watson 2,241 → 2,246; Richards 266 → 226); WY 2012 HD9 Kenworthy 358 → 385; added Tim Wells (MO 2016 SD31, Independent, 11,798) and Raimundo Delgado (MA 2006 2nd Bristol and Plymouth, Unenrolled, 8,104); removed AK 2022 HD38 "Myron Naneng" 466 (not an official nominee; the return shows only McCormick and 468 aggregate write-ins); ID 2014 Stransky district set to 2A.
- WA 2020: printed labels confirmed as "(Prefers Ind Republican Party)" for Moore (House, 0.35%, stays in, counts R) and "(Prefers Ind. Republican Party)" for Reynolds; WA 2020 State Senate excluded (1.60%; D−R margin 0.57).
- Our values confirmed and the audit's "official" totals wrong: AZ 2016 Senate (ours 2,199,388 is right) and MT 2008 House (ours 452,186 is right).
- MO 2016 SD4 was a separately certified November 8 special in a seat with no regular race; it stays in under the Nov 27 decision.

### State after both passes
- 58 of 69 audited chamber-years equal the official totals exactly. The rest: our write-in convention (ID 2020, KY 2020, MA 2020, MT 2020, ME 2016 Aiguier 27 counted as D, AR 2006 Sargent 51), NH 2014 dual nominees (convention; 3-vote residual), AR 2006 Martin (R, confirmed by the official roster), AZ 2016 and MT 2008 (ours right), UT 2006 (1 vote), and SD 2006 Senate (ours 48 above the final 304,939, in SD8 +30 and SD30 +18; the verifier gave district totals only, so the candidate rows are not changed).
- SD 2006 Senate fixed (Nov 29, uncommitted): Toates SD8 4,065 → 4,035 and Lintz SD30 6,942 → 6,924 per the official returns; the chamber now equals the final 304,939. Source: `notes/agent_outputs/election_facts_audit_2026-11-29/`.
- Also checked there: CT 2016 HD3 had only Gonzalez (4,454), so the file is right. NH 2020 House has no D+R ballot labels (0%); our total equals the official ballot total plus the one named write-in we keep (Devoid, 296).
- Write-ins (decided by JD, Nov 29): keep the named write-ins already in our file. The official nominee-only totals exclude them; the difference is about 1,900 votes across these chamber-years, under 0.1 point in each. Later the same day JD decided to add all official write-ins as well (next subsection).

### Write-in and scattering votes added (Nov 29, uncommitted)
- Decisions (JD, Nov 29):
  - Count every published write-in vote, certified or not, because a CES respondent who wrote in an uncertified name still reports Other. Blanks, overvotes and undervotes are not votes.
  - The standard is that we read the official documents correctly; a second source is not required.
  - A partial total is fine when it is what the documents publish.
- Method: one row per chamber-year ("All districts (write-in and scattering votes)", party Write-in, counted as Other). It holds the published total minus the write-in rows already in the file. A row counts as already in the file if it is a generic write-in, scattering or "all others" row, or if it is a named write-in whose surname and exact votes match an audit list, whatever its party.
- Applied to 411 chamber-years. Published write-ins total 2,099,609 votes; 174,889 were already in the file, so 1,924,720 were added in 334 rows. Every chamber-year's change equals the plan, and in none do the file's write-in rows exceed the published total.
- Correction to the first application earlier on Nov 29: it recognized only named write-ins as already in the file. Generic "Write-In" rows (AL 2006 and 2010, ND 2010–2016, and others) were added a second time, about 118,000 votes in total. The file was restored from `_backup_2026-11-29d/` and the corrected plan applied.
- Basis by type:
  - Round 1 official figure equal to Klarner, or confirmed by round 2.
  - Round 2 verifier readings where the first pass misread: AK 2014 Senate 1,945, UT 2022 House 5,450, IL 2014 House 2,309.
  - Inclusive totals (state-certified named write-ins plus county write-in lines): FL 2014 and 2020, KY 2020, MO 2006/2014/2020, TN 2012/2018/2020, GA 2008, KS 2020, OH 2012. Most are lower bounds, because the verifier inspected only some counties.
  - State named totals for TX 2006 and 2020, FL 2006 and 2008, and TN 2006 and 2008.
  - Round 3 official county and district sums: Arizona 2010–2018 (2016 and 2018 complete; 2010–2014 missing a few county portions) and New Hampshire (published scattering only; many towns leave it blank).
  - Not added: DE 2006 (the proposed figures were printed Independent Party of Delaware votes) and NH 2012 and 2016 Senate (no official document found).
- Known inconsistency: in states that certify only declared write-ins (FL, OH, MI, TX, TN, GA, KY, MO, IL, KS, AZ and others), only the chamber-years listed above have the uncertified county write-ins. The rest have the certified figure, which in Florida runs about a tenth of the full count. The 2024 file has the same mix: AZ, FL, OH, MI and TN 2024 are near 0%, KY 2024 Senate is 2.4%.
- Effect on the 707 chamber-years used in the paper: 275 change and 81 move 0.5 point or more. The largest moves are WY 2012 Senate R 86.16 → 82.11, WY 2022 Senate R 78.59 → 75.31 and AK 2018 Senate D 41.82 → 39.78.
- Second correction (Nov 29, after the independent audit in `notes/agent_outputs/returns_audit_2026-11-29/`): four more chamber-years double-counted declared write-ins entered as ordinary candidates (party labels, no write-in label), which neither name list nor label check caught: OH 2020 House (31,901; 18 candidates such as Conrad, McCaulay, Leist and Clark in HD72), OH 2020 Senate (1,950; Keller, Taylor), IL 2020 House (243; Walker-Thomas) and IL 2022 House (37). Their added rows were removed; the published totals are already in the file. 330 rows now add 1,891,123 votes.
- Arizona county follow-up (Nov 29): the official county results for the missing portions add Santa Cruz 2010 (Senate 14, House 22) and Navajo 2014 (Senate 145, House 353). The official Graham, Yuma, Cochise and Greenlee county files print no write-in figure, so AZ 2010–2014 stay lower bounds of what is published. File: `notes/verify_writeins_2026-11-29/az_county_followup/`.
- Per-row basis and source URLs: `notes/verify_writeins_2026-11-29/writein_apply_plan.csv`. Round 1–3 agent outputs are in the same folder.
- Turnout is not affected: it comes from the VEP file, not from these returns.

### Off-date specials added to the removal list (Nov 29)
- The independent audit (`notes/agent_outputs/returns_audit_2026-11-29/`) found special elections held on other dates but recorded as the November general. Under the Nov 27 rule (exclude non-November specials), 22 rows were added to `mixed_in_special_election_candidates.xlsx` (101 → 123 rows; every key matches exactly one row):
  - CA 2020 SD28: May 12, 2020 special general; confirmed on the SOS canvass page (Melendez 105,940, Romero 85,311).
  - TX 2018 SD19: July 31, 2018 special; confirmed on the SOS page (8 candidates, 26,207).
  - FL 2018 SD31 (April 10), OK 2018 SD27 (Feb 13), WI 2018 SD10 (Jan 16), PA 2020 SD48 and PA 2022 SD5: each row's own official source URL is the state's special-election page. These pages could not be fetched from here.
- After verification, TX 2018 SD6 (December 11 special), MO 2018 SD17 (June 5) and TN 2018 SD14 (March 13) were added too (8 more rows; 131 in all). None of the ten seats had a regular November contest that year; the complete official November lists show this, so nothing is missing from our file.
- Added Dec 5, 2026 (133 rows; analysisHQ not yet re-run): OK 2018 HD51, Boles (R) 1,501 and Murdock (D) 580. The returns file dates these rows 2018-11-06, but their source URL is the state's March 6, 2018 special-election PDF (unexpired term), which prints exactly these counts, and the official November 6 results have no HD51 contest. The rows had been taken off this list on Nov 27 under decision 2 only because of the wrong date. Effect on the OK 2018 House benchmark: R 58.94 → 58.91, D 40.14 → 40.17; contested districts 74 → 73 (Supp C l.353 updated). A scan of every row whose source URL carries a date different from its election date found no other case; the rest are certification or recount dates, file numbering, or unused odd years. HD33 (Talley, Phillips; no votes) is correct: it was not on the November ballot.
- Verification prompt for these and the other audit findings: `notes/agent_outputs/returns_audit_2026-11-29/followup/`.
- Same-day specials (about 38 used Senate chamber-years): 37 are the only contest in their district, so they stay in under the Nov 27 rule (include November specials in seats with no regular race). Seven share a district with a regular contest and are in the verification prompt.

### Contest verification applied (Nov 29)
Source: `notes/agent_outputs/contest_verification_2026-11-29/`. Every figure was read from official returns, and a second worker re-read each item. The script that applied the fixes is `apply_cv.py` in the same folder. Backup: `_backup_2026-11-29e/`.
- **Same-day specials (S1–S8).** S1–S6 (FL 2010 SD27, HI 2010 SD22, HI 2020 SD16, NV 2012 SD9, UT 2012 SD28, WA 2014 SD28): each district had one November contest, for an unexpired term, and no regular race. S7–S8 (WV 2010 SD10, WV 2016 SD3): two different seats. All stay in under the Nov 27 rule. Their `special_election` flags are wrong but are not used by the analysis, so they were left alone.
- **Rows corrected in the returns file:**
  - CO 2010 House: deleted Brophy's Senate row from HD9; moved McCann to HD8 and Miklosi to HD9; added Angela Williams (D, HD7) 18,938.
  - ID 2008 House LD33 seat A: the Senate candidates were replaced with Thompson (R) 7,465 and Shively (D) 7,195.
  - SC 2014 House: Bowers 8,602, Bradley 9,744, Erickson 7,340. The 45,049 belonged to a solicitor race.
  - Single counts: AZ 2018 LD27 Bolding 28,360; NC 2022 SD14 Baker 18,378; OH 2008 HD77 Zehringer 45,695 and HD78 Adams 44,838 (district totals).
  - NY 2020 Assembly AD64, 98, 110, 115, 116, 119, 124 and 139: replaced with every official party line. Seven had held only one county; AD124 was missing Reid (D) 21,053.
  - Added missing contests and candidates: MN 2006 SD34 (Ortman, Helmer, write-in 33); KS 2016 SD13 (Grant, LaTurner); IA 2008 (Lensing, Garvin, Sorenson, Brewer, McClure; Raecker 12,599 → 11,265; Davitt → D); MO 2014 (Basye, Grigsby, Rone; HD163 Jarrett and Flanigan).
  - Fixed party labels: IL 2012 (Cross, Hays → R; Manley, Langendorf → D); KY 2010 HD72; UT 2008 HD34 (also Benton → Constitution); UT 2010 HD33; IA 2016 HD47.
  - ME 2006 SS35: the two Martins' votes were swapped.
  - Removed HI 2020 Tashima, who was not a certified candidate; renamed Chestfun → Chesnut.
- **Write-in lines.** District write-in lines were not added where the chamber already has a write-in row; the published chamber total includes them. Two of those rows are too low, because the state canvass prints only named write-ins:
  - UT 2010 House: HD33 alone has 10 write-ins; the row holds 1.
  - UT 2012 Senate: SD28 has 165; the row holds 1.
  The full write-in pass covers Utah. WA 2014 Senate has no write-in row (SD28 alone has 172), and Washington is outside that pass.
- **Checks.** Every corrected contest now equals the official candidate lines. The only exception is Utah's zero-vote registered write-in (Elliott), which was not added. The D+R cross-nominee checks still pass.
- **Effect on used chamber-years.** 19 change. The largest moves: CO 2010 House D +1.54, SC 2014 House D +1.15, ME 2006 Senate D +0.66, OH 2008 House D −0.66, IL 2012 House D −0.53, IA 2008 House R −0.86. Every other move is ≤0.37.

### Follow-ups (Nov 29, late)
- **Maine 2012 Senate District 8 resolved (open item from section 10): no D+R cross-nominee.** The SoS final candidate list for SS 8 has only Alfond (Democrat) and Platts (Green Independent). The Republican who filed (Doherty) is not on it. The official return also lists John M. Brown, a declared Republican write-in. No change needed.
- **Special-election flags.** `special_election` = TRUE and `concurrent_special` = FALSE are now set on the 16 rows of the eight verified unexpired-term contests (S1–S8 of the contest verification). This is the same convention as the 2024 file's kept specials. The analysis does not use the flag, so no share changes.
- **Done by the other session (commit 4e4b039):**
  - Five skip reasons now cite the new D–R margins.
  - `state_leg_uncontested/run.py` drops the chamber-wide write-in rows.
  - The 330 chamber-wide write-in rows now have party_simplified "Write-In".
- **Still open, small:**
  - **KS 2016 SD13 Cherokee County write-ins.** No official copy of the county report was found.
  - The removal-list join has no state key. That is harmless today, because every one of the 131 keys matches exactly one row.
- **WA 2014 Senate write-ins added (Nov 29).** The chamber's write-in row holds 5,269, a lower bound: Stevens County (LD7) prints no write-in figure.
  - The figure is summed from the official results of 17 counties, covering 38 county–district pieces, each re-read independently.
  - The county candidate sums reproduce all 48 statewide candidate totals.
  - It includes Benton LD8's 109 rejected write-in marks, under the all-published rule, and Pierce LD28's 172 (the unexpired-term contest, kept).
  - Evidence: `notes/verify_writeins_2026-11-29/wa_2014_senate/`.
- **WA 2006–2012 and 2018 write-ins added (Nov 30; commit d93ac84).** Write-in rows now cover the chamber-years the analysis uses: House 2006, 2008, 2010, 2012 and 2018, and Senate 2006, 2008 and 2010. WA 2012, 2016, 2018 and 2020 Senate and 2014 and 2016 House are skipped (hybrid labels), so they get no rows.
  - Totals: House 19,077 / 20,586 / 27,167 / 30,963 / 36,345; Senate 4,155 / 5,563 / 9,945.
  - All are lower bounds. Many smaller eastern counties, and Spokane in most years, print no write-in line; 731 of 1,058 county-contests have a published figure. Each figure was re-read independently.
  - The totals include every published category (unresolved, uncertified and rejected write-ins), same as WA 2014.
  - The county candidate sums reproduce the SoS statewide candidate totals. Checking our candidate rows against those totals turned up one wrong count and five contests where ours predates a recount. All six were corrected in the same commit:
    - **A.J. Cooper, 2018 LD15 Position 2:** ours had 5,748; the SoS export prints 13,202. That moves the 2018 House D share up by about 0.1 point.
    - **Recounts:** 2008 LD6 Position 2 and LD44 Position 2, 2010 LD25 Position 2, the 2010 LD41 Senate seat, and 2010 LD42 Position 2 now use the official recount or amended certification, a change of 1–50 votes per candidate. Spokane 2006 LD6 is left as is, because the county's recount labels conflict.
  - Evidence: `notes/verify_writeins_2026-11-29/wa_remaining_years/`.

## 13. Attorney General and Secretary of State, 2006–2022 (Nov 30; commit ac24166)
Source: `notes/agent_outputs/ag_sos_verification_2026-11-30/` (README, comparison, official results, write-ins, second-read audit). All 357 contests were read from official certified canvasses; every non-match and a 10% sample of matches were re-read by a second worker. Script: `apply_ag_sos.py` there. Backup: `_backup_2026-11-30b/`.
- **Large errors fixed:**
  - IL 2014 AG and SoS: our counts were wrong and reversed both winners. Now Madigan 2,142,558 / Schimpf 1,360,763 / Koyl (L) 99,903 and White 2,374,849 / Webster 1,134,452 / Michel (L) 104,498.
  - UT 2008 AG: Shurtleff (R) was coded Democrat and Hill (D) Libertarian. D share 69.3 → 26.6.
  - MD 2010 and 2014 AG: our counts were the Election Day column only; now the all-methods totals.
  - KS 2010 SoS: Langseth 139,896 → 13,896.
  - OH 2010 AG: Owens is Constitution, not Democrat (D −3.4).
  - WA 2022 SoS: the 129,933 labeled Brad Klippert (R) is the canvass's undifferentiated WRITE-IN total; recoded as write-ins (R −4.4).
  - OK 2010 AG: removed Prawdzienski 35,665 (a Lieutenant Governor candidate) and a duplicate 100-vote Pruitt row.
  - LA 2018 SoS (skipped): added the two missing finalists, Ardoin 298,657 and Collins-Greenup 289,097.
- **Small corrections** to the final amended or recounted canvass: AR 2018 AG and SoS, AR 2022 AG (signed declarations), ID 2018 SoS Humble (transposed digits), IL 2006 AG and SoS, IN 2018 SoS, IN 2020 AG, NC 2016 AG and SoS, NY 2010 AG (amended return; scattering 1,159), OH 2018 AG and SoS, WV 2012 SoS, WI 2006 SoS. Labels only: IA 2014 Highland, UT 2014 Hansen (Constitution), NY 2014 WEP (Women's Equality).
- **Write-ins:** 123 contests get a write-in row (209,753 votes): the published write-in total minus write-in rows already in the file. Most of the rest publish no write-in figure.
- **Effect:** 67 contests move by 0.05 point or more, 15 by 0.5 or more.
- **Not changed:**
  - KS 2018 AG and SoS: the archived Nov 30 official PDF equals ours; the PDF now at the same address prints revised totals (up to 792 votes lower), with no stated cause.
  - ID 2022 SoS Gaylord: two official publications disagree (2,753 vs 2,778); ours is 2,753.
  - Rows with blank votes for people not on the November ballot (e.g. IL 2022 SoS Jesse White, ID 2022 AG Scanlin): no numeric effect; they bear on the CES-side skip check.
  - Guam and Northern Mariana Islands AG contests (not in the analysis).
- **VT SoS 2012 and 2016 (decided by JD, Nov 30; commit 3382dd3):** Condos was the Democratic and Republican nominee (official return labels Democratic/Progressive/Working Families/Republican and Democratic/Republican) with 87–89% of the vote. His labels now match the return, and SECSTATE_PARTY_rc is skipped for both years under the D+R rule; the candidate comparison is kept.
- **Spot-checked by me against sources (Nov 30):** IL 2014 AG and SoS (Ballotpedia citing the State Board; our old numbers were the March primary totals, Madigan 427,539/427,639 and Schimpf 640,595), UT 2008 AG labels, MD 2010 and 2014 AG all-methods totals (official MD pages), KS 2010 Langseth 13,896, OH 2010 Owens (Constitution), WA 2022 SoS WRITE-IN 129,933 (official page), OK 2010 Prawdzienski on the Lieutenant Governor line (official page), LA 2018 finalists, VT Condos labels (official VT archive document). All agree with the applied values.

## 14. New Hampshire 2022 State House and Senate (Nov 30; commit 3382dd3)
Source: `notes/agent_outputs/nh2022_audit_2026-11-30/` (README, official results, comparison, recounts, scatter/write-ins, official PDFs). All 203 House and 24 Senate districts were read from the official SoS PDFs, final after recounts; the second read agreed on 163 of 163 lines.
- Every one of the 819 ballot-candidate lines matches our votes. No candidate is missing.
- **Fixed:** the NH 2022 House write-in row (1,916) already included James Allard's 276 (Merrimack 13), a named write-in who also has his own row, so 276 votes were counted twice. The row is now 1,640. The same check found MN 2020 named write-ins counted inside the published WRITE-IN line and again as their own rows (House 18A Carpentier 7, Galvan 16; 28A Mastenbrook 64; Senate 28 Leitzen 3; confirmed on the official canvass); those write-in rows are now 6,054 and 3,833.
- **Not changed:** Belknap 1 Kavanagh is printed "r" on the general-election PDF, but the official primary results show him winning the Democratic primary; he stays D. Rockingham 26 Forte "sgi" (Other either way). Six blank-vote rows for people not on the ballot (no numeric effect).
- **Residual risk:** a scan of small-vote named candidates in chamber-years with a write-in row found about 60 other rows (about 4,700 votes in all, mostly real minor-party candidates in CT, MN, ME and elsewhere) whose write-in status was not checked. Even if all were write-ins counted twice, no chamber-year would move by more than a few hundredths of a point. List: `notes/agent_outputs/nh2022_audit_2026-11-30/possible_named_writeins_scan.csv`.
