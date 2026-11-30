# Prompt: verify President, US Senate, Governor and US House returns, 2006–2022

Run this as two jobs, A and B. Each needs its own input file; `federal_gov_contest_summary.csv` goes with both.

- **Part A** (President 2008–2020, US Senate and Governor 2006–2022; 745 contests): attach `pres_senate_gov_2006_2022_our_rows.csv` and `federal_gov_contest_summary.csv`.
- **Part B** (US House 2006–2022; 3,932 district contests): attach `us_house_2006_2022_our_rows.csv` and `federal_gov_contest_summary.csv`.

---

You are checking our November general-election returns against the official results, for a research benchmark. The standard is that we read the official results correctly. A second confirming source is not required.

**Sources.**
- For Governor, and wherever a question of finality arises, use the state's own certified canvass, statement of vote, or official results site. Archived copies are fine.
- For President, US Senate and US House you may also use the official federal compilations of the states' certified results: the Clerk of the House's *Statistics of the Presidential and Congressional Election* (one per election, every district) and the FEC's *Federal Elections* reports. Where one of these and the state canvass disagree, record both, and use the state's final certified figure.
- MIT Election Lab, Dave Leip, Ballotpedia, Wikipedia and news can help you find a document. They are never the source of a number.
- Never infer a number, and never treat a blank as zero.

## Why
We just checked Attorney General and Secretary of State against the official canvasses and found several large errors. Examples: primary totals entered as general-election totals, a Republican coded as a Democrat, Election Day votes entered without early and absentee votes, and a write-in total credited to a named candidate. These four offices have never been checked the same way. We compare each state's party and candidate shares with survey reports, so a wrong count, a missing candidate, a wrong party, or a missing or double-counted line changes the benchmark directly.

## Input
**`*_our_rows.csv`** has these columns:
- `office`, `year`, `state`;
- `district`: "statewide", "nationwide" for President, or the House district number;
- `stage`, `special`, `concurrent_special`;
- `candidate`, `party_detailed`, `party_simplified`;
- `writein`: TRUE for rows we hold as write-ins;
- `candidatevotes`, `totalvotes`, `source`, `notes`.

**`federal_gov_contest_summary.csv`** has one row per contest: number of rows, sum of candidate votes, stored total, and whether a write-in row exists.

Our conventions, which you should not "correct":
- **Fusion:** where a candidate appears on several party lines, each line is its own row, as in New York, Connecticut and South Carolina.
- **Maine ranked-choice contests:** first-round counts.
- **Alaska 2022:** first-choice counts after the recount.
- **Georgia and Louisiana:** the November election, not a later runoff.

## Task
1. **Coverage.** For each office and year, list every state, and for the House every district, that held a regular or special November general election.
   - Flag contests missing from our file, and rows in our file for contests that were not a November general election.
   - Specials: our file marks unexpired-term specials with `special` = TRUE. Report every November special, and say whether that seat also had a regular contest the same day.
2. **Every candidate line.** For each contest, record each candidate's final official total, after any recount that changed it, with the party label exactly as printed. For fusion candidates, record each line separately plus the candidate total.

   Record write-ins separately, as published:
   - named certified write-ins;
   - an uncertified, "other" or scattering line;
   - the total of both.

   Exclude blanks, overvotes, undervotes and "none of these candidates". If no write-in figure is published, say so.
3. **Compare with our rows**, contest by contest. Match candidates by surname plus votes where names are abbreviated. Classify each contest:
   - `match`;
   - `votes_differ`: give ours, official, and the difference for each candidate;
   - `candidate_missing_in_ours`;
   - `extra_in_ours`: not on the November ballot, a duplicate, or another office's candidate;
   - `party_differs`: only for a real difference, such as D vs R or Libertarian vs Green, not wording;
   - `wrong_election`: primary, runoff, election night, or another year;
   - `writein_problem`: a published write-in total missing from ours, a write-in total credited to a named candidate, or a named write-in counted both as its own row and inside a write-in total.

   A contest can carry more than one classification.
4. **Watch for:**
   - California and Washington top-two contests with two candidates of the same party.
   - Louisiana's November open primary.
   - Georgia contests that went to a runoff.
   - States that publish separate Election Day, early and absentee columns: use the total.
   - Amended or recounted canvasses: use the final version.
   - D+R cross-nominated candidates: report them.
   - Districts where the candidate was unopposed and the state printed no votes: report "no votes printed"; do not enter zero.
5. **Second read.** A second worker independently re-reads, from the source document:
   - every contest not classified `match`;
   - a random 10% of matching contests.

   Reconcile any disagreement by re-reading the document, and report the agreement rate.

Work state by state, and don't stop early. Every contest needs a classification, or an explicit `not_found` with the URLs tried. For Part B, the Clerk's statistics volume for each year covers every district. Use it for the first pass, then go to the state canvass for any district that doesn't match, or whose figures look non-final.

## Output (CSV, UTF-8; prefix files with `A_` or `B_`)
1. **`official_results.csv`**, one row per official candidate line. Columns:
   - `office`, `year`, `state`, `district`;
   - `candidate_full_name`, `party_as_printed`;
   - `line_votes`, `candidate_total_votes`;
   - `recount_applied` (yes/no), `special_election` (yes/no);
   - `source_url`, `source_page`, `document_title`;
   - `second_read_agrees` (yes/no/not_checked).
2. **`writeins.csv`**, one row per contest. Columns:
   - `office`, `year`, `state`, `district`;
   - `certified_writein_votes`, `uncertified_or_scatter_votes`, `total_writein_votes`;
   - `named_writeins` (name: votes; …);
   - `published` (yes/no/partial), `source_url`, `note`.
3. **`comparison.csv`**, one row per contest. Columns:
   - `office`, `year`, `state`, `district`, `classification`;
   - `our_rows`, `official_candidates`;
   - `our_total_votes`, `official_candidate_total_votes`;
   - `our_dem_share`, `official_dem_share`, `our_rep_share`, `official_rep_share`;
   - `detail`: candidate-level differences;
   - `note`.
4. **`coverage.csv`**. Columns:
   - `office`, `year`, `state`, `district`;
   - `held_nov_general` (yes/no), `special` (yes/no), `in_our_file` (yes/no);
   - `note`.
5. **`README.md`**: method, sources by state, recounts and amended canvasses used, agreement rate, every contest not found, and anything surprising.
6. **`failed_urls.csv`**.

Zip each part as `federal_gov_verification_A.zip` or `federal_gov_verification_B.zip`.
