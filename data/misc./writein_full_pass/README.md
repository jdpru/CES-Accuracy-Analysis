# State-legislative write-in import (Dec 6, 2026)

This folder is the audit record for the write-in votes added to the state-legislative returns on Dec 6, 2026, in `data/Benchmarks/Election Returns/State_Legislative_and_Constitutional_Offices_2006_2023.xlsx` and `..._2024.xlsx`. Every added vote can be traced from the workbook row, through the netting arithmetic, to an official state or county canvass.

## Why the votes were added

The state-legislative benchmark scores the leading party's share of each chamber's statewide vote. Write-in votes count as Other, so they enter the denominator. Before this import, the workbooks held write-ins only where the state canvass printed them, and many states certify only declared write-in candidates. JD's rule (Dec 6, 2026): count every write-in line printed in an official state or county canvass, once, even when the state total leaves it out, because a CES respondent could have voted for a write-in candidate. Count Georgia "Unresolved Write-In" lines and Ohio "Write-In: Invalid" lines (write-in marks for names not certified). Count a declared write-in candidate who carries a party label with that party, since the CES state-legislative item offers only Democratic, Republican or Other candidate and names no candidates. A lower bound can raise a figure, never lower one.

## Where the numbers come from

From Nov 29 to Dec 4, 2026, a browser agent read the official state and county canvasses for 417 state × year × chamber rows and recorded every write-in line by district and county, with the source document and page. Its final release, "V18", has 7,838 components. Two independent checks were made before use. A stratified sample of 44 components from the previous release (V17) was read again from the original documents, with no errors; seven complete chambers were rebuilt exactly. Of V18's 190 additions over V17, 167 were checked against the original documents, with no errors (`review_v18_component_checks.csv`). The review also found 21 official county lines the agent had not adopted (Indian River, FL 2016; Fayette, GA 2006; Fayette and Douglas, GA 2024; Lorain, OH 2024). JD accepted them on Dec 6, and they are in `components.csv` with origin `accepted_2026-12-06` and their sources.

## How the additions were computed

`build_import.py` compares, for each chamber-year of regular November contests, the write-ins already in the workbooks with the full-pass write-ins, and adds only the difference. Special contests are left out on both sides. The workbooks and the special-election removal list are read as of commit 871c611, the last commit before the import.

Write-ins already in the workbooks are the rows labelled write-in, plus named write-in candidates the workbooks carry under a party or Independent label. These are matched by name within the district (`named_matches.csv`: 366 matches, 130 of them under non-write-in labels, such as all of Ohio 2022's named write-ins filed as Independent). Some county write-in lines already include the named write-ins (Maricopa, for example). In those districts, any workbook candidate not already counted whose votes do not exceed the line is treated as inside it (`inclusive_line_netting.csv`). The same is done for Cook County, Illinois 2012, by district (constant `ILADJ` in the script). Both steps can only lower an addition.

Where every district label maps to the workbook's and the workbook has no chamber-wide write-in row, the new total is the sum over districts of the larger of the two figures (`district_detail.csv`). Otherwise it is the larger of the two chamber totals. The addition is the new total minus what the workbook already had, and it is never negative.

## Result

Of the 306 chamber-years compared, 192 were raised, by 770,553 votes in all. In 63 of them the existing chamber-wide row ("All districts (write-in and scattering votes)") was raised; in the other 129 a chamber-wide row was added, counted as Other. The 2024 file had no such rows before. Six of the 192 rely on a full-pass total the agent marked complete; the other 186 are lower bounds. The Arizona 2022 State Senate chamber row was also lowered by 31 votes, because Eric Perkins (SD20) has a row of his own and is inside R1's Pima write-in line; the chamber now matches the published 34,309. The net change is +770,522 votes. Every changed row's `notes` cell gives the full-pass total, the write-ins already counted and the method, and cites this folder.

| Year | Chamber-years raised | Votes added |
|---|---|---|
| 2006 | 20 | 34,165 |
| 2008 | 17 | 52,299 |
| 2010 | 21 | 49,885 |
| 2012 | 17 | 86,897 |
| 2014 | 14 | 22,773 |
| 2016 | 20 | 93,375 |
| 2018 | 19 | 54,397 |
| 2020 | 15 | 87,543 |
| 2022 | 18 | 72,700 |
| 2024 | 31 | 216,519 |

The changes were committed in f434b88, and the cell-level changes are also in `data/corrections_log/benchmark_corrections_log.csv` (commit 8d2ed44).

## Files

| File | What it holds |
|---|---|
| `components.csv` | Every write-in line used: state, year, office, district, county, label, kind (`certified_named` or `other_writein`), votes, the contest total where printed, source URL and page, and the agent's note on overlaps. Frozen input. |
| `chamber_status.csv` | The full pass's per-chamber summary: complete or lower bound, districts covered, state convention, sources. Frozen input. |
| `state_conventions.csv` | Each state's write-in law and reporting convention as the full pass recorded them. |
| `special_contests.csv` | Special contests in the returns, kept or dropped, used to leave specials out of the comparison. Frozen input. |
| `review_v18_component_checks.csv` | The independent check of V18's additions against the original documents. |
| `chamber_import.csv` | Per chamber-year: workbook write-ins, netting adjustments, full-pass total, new total, votes added, method. |
| `district_detail.csv` | Per district, for the chamber-years computed by district. |
| `named_matches.csv`, `inclusive_line_netting.csv` | The netting described above. |
| `flags.csv` | Anything the build could not resolve (empty). |
| `applied_changes.csv` | Each workbook change: file, sheet row, old and new votes. |
| `specials_review.csv`, `specials_applied.csv`, `apply_specials.py` | The special-election review, the changes it led to, and the script that made them (run once, after `apply_import.py`). |
| `build_import.py`, `apply_import.py` | The scripts. `build_import.py` can be re-run at any time and should reproduce the tables. `apply_import.py` was run once and refuses to run on workbooks that already carry the import. |

## Special elections

The full pass left special contests out. JD's rule (Dec 6, 2026) keeps state-legislative specials held on general-election day in November and excludes all others. Every special in a scored chamber-year was then checked against official sources, as were most in skipped chamber-years; 13 in skipped chamber-years, 12 of them in Mississippi, were not researched (`specials_review.csv`: one row per contest or edit, with its source URL, page and finding), and `apply_specials.py` made the following changes (`specials_applied.csv`).

In scored chamber-years, two specials were missing published write-ins: Tennessee 2014 SD30, where the Shelby County statement of votes prints 41 write-ins that the state canvass leaves out, and Tennessee 2018 SD2 (unexpired term), where the state canvass prints 402 votes for the write-in candidate J. Nathan Higdon. Both were added as rows of their own; Higdon's votes were not in the 2018 Senate chamber-wide row. The other specials in scored chamber-years print no write-in line, bar or do not tally write-ins, or already had theirs in the file. Two contests were also corrected. The Connecticut 2022 HD71 rows were the February 22, 2022 special, not the November race; they were replaced by the regular November contest (William Pizzuto, unopposed, 5,346 votes; 2022 Statement of Vote, p. 54). Montana 2022 SD39 is a November special with no regular race, like SD15, but only one of its two candidates was on the special-election removal list (`data/misc./mixed_in_special_election_candidates.xlsx`); that entry was removed so the contest is complete.

In chamber-years that are skipped (no effect on results), write-in lines were added for four November specials (Minnesota 2018 SD13, Virginia 2018 HD8 and 2020 HD29, Washington 2020 SD38), and four specials held on other dates were added to the removal list (Minnesota 2018 SD54, Feb 12; South Carolina 2022 SD31, Mar 29; Virginia 2018 HD24, Dec 18; Virginia 2022 HD89, January). Alabama 2020 HD49 was held on November 17, 2020, not on general-election day, but is dated November 3 in the returns; it is in a skipped chamber-year and was left as it is. Ohio 2012 SD1 and SD17 and 2024 SD33 were checked only in the state canvass, which prints no write-ins; the county boards' sites refused automated requests.

## Not covered

Most chamber-years remain lower bounds. About 31,600 county portions were still open when the full pass stopped, 85% of them never searched, and no records requests were sent.
