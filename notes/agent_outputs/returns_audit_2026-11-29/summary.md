# Independent returns audit (Nov 29, 2026)

The audit was run by a read-only subagent on the committed files at 8a02707. This summary is the agent's report, with Claude's checks on its claims added.
- `findings.csv`: 73 rows, each with row numbers, votes affected and the effect on shares to two decimals.
- `checks_run.md`: every rule the agent ran, with its hit count, including the checks that found nothing.
- `scripts/`: the agent's scripts, so the checks can be re-run. The hit lists in `out/` and the `cache/` are not committed (24 MB and 152 MB).

## Findings, ordered by impact on the chamber-years the paper uses
1. **Same-day special elections are counted (needs a decision).** Contests for unexpired terms or vacancies held on the November date are in about 38 used Senate chamber-years.
   - The code never filters on `special_election`. Claude confirmed this with grep, so even rows flagged TRUE are counted (OH 2012, OK 2014, TN 2014, HI 2014).
   - Most of these contests are not flagged at all, and they are not on the mixed-in list.
   - Removing them moves the D share by up to 2.8 points: OH 2012 Senate +2.83, NV 2012 −2.81, CO 2010 −2.80, IL 2020 −2.51, OR 2010 −2.33.
   - The Nov 27 rule (exclude same-day specials for the same seat; include November specials in seats with no regular race) seems to cover most of these. Check each case against it.
2. **Senate rows copied into the House.**
   - CO 2010 House HD9: Greg Brophy 34,632 is the Senate SD1 row, identical in candidate and votes. Claude verified this.
   - The agent also says Beth McCann is missing. She is in the file, but labelled District 7, so the district labels need checking before anything is added. Do not add her a second time.
   - ID 2008 House LD33A holds the Senate LD33 rows.
3. **Write-in double counts that the label check missed.** Declared write-ins were entered as ordinary candidates (party labels, no write-in label): OH 2020 House 31,901, OH 2020 Senate 1,950, IL 2020 House 243 and IL 2022 House 37. Claude verified all four exactly. They were **fixed Nov 29**: the four added rows were removed.
4. **Off-cycle specials dated as the November general.**
   - Confirmed: CA 2020 SD28, PA 2020 SD48, PA 2022 SD5, FL 2018 SD31, OK 2018 SD27, TX 2018 SD6 and SD19, WI 2018 SD10.
   - Likely: MO 2018 SD17 and TN 2018 SD14.
   - Each moves shares by 0.5 points or less.
5. **Vote-entry errors and missing contests (likely; need official returns).**
   - SC 2014 HD122–124: votes shifted by a row, and an impossible 45,049.
   - SD 2006 HD27: a +1,000 digit error, confirmed by the file's own `total_votes`.
   - Missing contests or candidates: OH 2008 HD77/78, NY 2020 Assembly, MN 2006 SD34, KS 2016 SD13, IA 2008, MO 2014.
6. **D and R labels reversed within a contest (likely).** IL 2012 House (Cross, Hays), ME 2006 Senate, KY 2010, IA 2016, UT 2008 and 2010.

## Clean
- No exact duplicate rows.
- No old and new rows side by side under different district spellings, in NH or anywhere the Klarner insertion touched.
- No Total, ballots-cast, blank, over, under or void rows in the state files.
- No generic write-in row that equals its named write-ins.
- Every added write-in row matches the plan and stays within its published total.
- This week's large replacements agree with Klarner.
- Federal files: no duplicate candidates.

## Corrections to the agent's report
- **2024 files.** The agent says `analysisHQ.Rmd` does not load the 2024 return files. That is wrong: lines 150–163 read every 2024 file alongside the 2006–2022 ones.
- **Mixed-in removal list.** The anti-join matches on office_district, candidate and year, not state. That is true, but it is low risk: a match would need the same district label and the same candidate name in two states.
- **Idaho 2014 House shares.** The agent says `notes/our_statewide_legislative_shares.csv` is 21,107 R votes short, because two rows have a blank district. That is a scan-script issue, not a data issue.
