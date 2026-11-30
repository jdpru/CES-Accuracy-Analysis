# Checks run: 2024 structural audit (step 1)

Files: `State_Legislative_and_Constitutional_Offices_2024.xlsx` (12,217 rows) and the 2024 US House, US Senate, Governor and President files, as committed at main 5fa4560 (special-election removal key includes state since a3a8693). Read-only. Scripts: `scripts/check_sl24.py`, `scripts/check_fed24.py`, helpers in `scripts/common24.py`; hit lists in `out/` (not committed). Row numbers are Excel rows (header = row 1).

Analysis rows are rebuilt as analysisHQ.Rmd builds them: the special-election anti-join on (state, office_district, candidate, year), then the fusion rule and the cross-nominee assignments of `make_bp_prop_table()`.

## State legislative and constitutional offices

| Check | Rule | Hits | Result |
|---|---|---|---|
| 1a | exact duplicate rows (state, date, office, office_district, district, candidate, party_original, votes) | 0 | none |
| 1b | same normalized candidate twice in a contest with the same party_original (non-write-in) | 0 | none |
| 1b2 | fusion lines (same candidate, different party_original) - listed, not errors | 760 | listed, not errors |
| 1b3 | fusion lines with identical votes on two lines | 0 | none |
| 1b4 | fusion lines whose candidate strings are not byte-identical (fusion rule groups by exact string) | 0 | none |
| 1c | identical vote count (>=50) in two different contests of the same state (any candidates) | 267 | all different candidates (1c2 = 0): chance |
| 1c2 | same surname and identical votes (>=50) in two different contests (row copied between contests) | 0 | none |
| 1c3 | two contests with identical sorted vote vectors (>=2 rows) | 0 | none |
| 1c4 | state-legislative row with the same state and vote count (>=100) as a federal/governor 2024 row | 13 | coincidences (different candidates) |
| 1d | one district under two label spellings (normalized key) | 0 | none |
| 1f | same surname in the same district number under two office_district labels | 4 | different people (Kennedy, Sullivan) |
| 2a | row equal to the sum of the other rows in its contest (>=3 rows) | 0 | none |
| 2b | row equal to the rest of its chamber | 0 | none |
| 2c | non-vote label in candidate or party_original (blank, over/under, void, total, ballots cast, times counted, registered ...) | 3 | false positives: Blankenbeker, Blankenbush |
| 2d | county-labelled office_district outside NH/VT/MA | 0 | none |
| 2e | recount mentioned in candidate, party, district or notes | 448 | notes recording that recount figures were used |
| 2f | votes > total_votes | 0 | none |
| 2g | contest: sum(votes) differs from total_votes by more than 0.5% (total_votes single-valued) | 0 | none |
| 2h | contest: total_votes takes more than one value | 0 | none |
| 2i | rows with a vote count but no total_votes | 0 | none |
| 3a | per-seat contest total < 0.4x or > 2.0x the state-chamber median (contested and uncontested medians separately; seats estimated) | 76 | mostly NH/VT multi-member and floterial districts; all re-read in step 2, as printed |
| 3b | district total 2024/2022 ratio < 0.8 or > 2.5 (same state, chamber, district number; both > 0) | 32 | uncontested 2022 seats and 2024 redistricting (WI, OH, MT); re-read in step 2, as printed |
| 3c | chamber total > 1.05x the state's 2024 presidential vote (single-member chambers; listed in full in 3c file) | 0 | none |
| 3d | rows with missing votes | 118 | FL/HI/OK canceled contests |
| 3e | rows with zero votes | 28 | write-in lines printed as 0 |
| 3f | missing-vote rows outside FL/HI/OK (the documented canceled contests) | 0 | none |
| 4a | generic write-in row equal to the sum of named write-in rows in its contest | 0 | none |
| 4b | contest with both a generic write-in row and named write-in rows | 5 | NH Merrimack 14, NC HD18/HD84/SD31, WI AD1: aggregate and named write-ins printed separately; matches official |
| 4c | candidate or notes say write-in but party_simplified is not Write-In | 4 | AZ qualified write-ins coded by printed party (Dempsey D 1,112: D -0.04 in AZ Senate) |
| 4d | D/R row under 1% of its contest (possible write-in entered under a party label) | 0 | none |
| 4e | chamber-level aggregate rows (e.g. 'All districts (write-in and scattering votes)') | 0 | none |
| 4f | chambers whose write-in rows exceed 2% of the chamber vote (listed in full in 4f file) | 5 | KY SD29 all-write-in contest; WY, RI print write-ins per contest |
| 5a | chambers where our district count differs from the raw collection's official-file district count (see 5 coverage file) | 2 | ID and WA count seats/positions, not districts |
| 5b | contests with one non-write-in candidate (listed; compare with official lists in step 2) | 1607 | compared with official lists in step 2 |
| 6a | party_original mapped to more than one party_simplified within a state | 1 | OR D+R combined label (OR chambers excluded by the 1% rule) |
| 6b | party_simplified D/R contradicts party_original | 0 | none |
| 6c | candidate's 2024 D/R label differs from the label the same name carried in 2020/2022 in the same state | 13 | re-read in step 2: party switchers printed with 2024 party (GA Mainor, WV Jeffries/Eldridge/Campbell/Pritt, WY Filer) |
| 6d | mojibake characters in candidate or office_district | 0 | none |
| 6e | contest with two or more D (or R) rows (multi-member districts and fusion produce these; see list) | 288 | multi-member districts and fusion |
| 6f | candidate strings with leading/trailing spaces, double spaces or a party word | 0 | none |
| 7a | rows with special_election TRUE | 29 | November specials in seats with no regular race (included per rule 2) |
| 7b | source_url, notes or office_district mention a special/unexpired/vacancy/recall | 29 | same 29 rows |
| 7c | district number with two contests (office_district labels) in a chamber (excludes states whose labels are not numbered seats) | 67 | MN A/B subdistricts only |
| 7d | rows not dated 2024-11-05 | 0 | none |
| 7e | 2024 entries on the mixed-in removal list | 0 | none |
| 7f | rows with concurrent_special TRUE | 0 | none |

## Federal and governor files

| Check | House | Senate | Governor | President |
|---|---|---|---|---|
| exact_dup | 0 | 0 | 0 | 0 |
| fusion_identical_votes | 0 | 0 | 0 | 0 |
| fusion_lines | 78 | 6 | 0 | 0 |
| fusion_name_mismatch | 0 | 0 | 0 | 0 |
| identical_votes_diff_contest | 2 | 0 | 0 | 0 |
| mojibake | 0 | 0 | 0 | 0 |
| na_votes | 0 | 0 | 0 | 0 |
| named_wi_with_generic | 2 | 0 | 1 | 42 |
| nonvote_rows | 1 | 1 | 0 | 16 |
| party_label_check | 0 |  |  |  |
| row_eq_sum_rest | 0 | 0 | 0 | 0 |
| same_cand_same_party | 0 | 0 | 0 | 0 |
| special_rows | 0 |  |  |  |
| sum_gt_total | 0 | 0 | 0 | 0 |
| sum_lt_total | 1 | 1 | 0 | 0 |
| total_multi | 0 | 0 | 0 | 0 |
| zero_or_one_votes | 3 | 0 | 0 | 51 |

Federal notes: no duplicates or copied rows. MD-3 and MD-6 "Other write-ins" are both 862 (both match the official reading). MA-4 "All Others" 7,279 plus named write-in Fadel 1,099 match the official reading. Utah Governor: the 525 "Write-Ins" row is the Tautuaa/Fisk ticket (not an overlap with Lyman). FL-20 and OK-3 carry MEDSL 1-vote placeholders. President non-vote rows (16) are removed in code by `drop_president_nonvotes()`; Nevada "None of these" is kept by rule. 3c (chamber total vs presidential vote): no single-member chamber above 1.05.

## Step 2 (official verification)

See `summary.md`. Scripts: `scripts/compare.py` (readings vs our files), `scripts/select_verify.py` (verifier selection), `scripts/reconcile.py` (verifier vs proposer and vs ours), `scripts/build_changes.py` (cell-level changes and share effects), `scripts/build_findings24.py`.
