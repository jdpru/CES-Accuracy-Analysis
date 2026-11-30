# Prompt: bring the 2024 election returns to the pre-2024 standard of checking

Hand this to the session working on the 2024 data. It assumes access to the repo, the ability to run read-only scripts and to launch web-enabled subagents, and the 2024 raw-returns collection (`~/Downloads/2024_returns.zip`, the evidence copy in `~/Downloads/ces_2024_evidence_2026-11-29/`).

---

## Goal
Every 2024 benchmark row must match what the official results publish, read correctly. The pre-2024 (2006–2022) returns went through these checks:
- an independent structural audit;
- a chamber-by-chamber comparison with an outside dataset (Klarner);
- proposer/verifier reads of official returns for everything flagged.

The audits turned up these kinds of error, and each one changed shares by up to several points:
- the same votes counted twice;
- a Senate contest copied into a House district;
- district totals holding only one county;
- votes shifted one row down a district list;
- a vote count belonging to a different office;
- digit typos;
- reversed D/R labels;
- missing districts and candidates;
- off-date specials dated as the November general;
- write-ins counted twice because they were entered as ordinary candidates.

Bring the 2024 files to the same standard. Klarner stops at 2022, so the outside comparison has to be a second, independent read of the official returns.

**Already done for 2024; don't redo it, but reuse it:** `notes/2024-check-results/decisions_2024.md` and `verification_2026-11-29.md`. These cover:
- the recompute of every benchmark from the returns files;
- the winner shares for Senate, Governor, AG and SoS;
- spot checks (WA/MO/MT/VT AG and SoS, all GA legislative and House rows, the WI Assembly and House);
- the cross-nominee table;
- the specials included in round 3;
- the fuzzy-match review.

What has *not* been done is a complete, contest-by-contest official verification of the 2024 state legislative file, and a structural audit of the kind below.

**Write-ins are already being collected elsewhere** (the "full write-in pass", which includes every 2024 state). Don't collect write-in totals here. Do report any place where the file's write-in rows look wrong (step 1, check 4).

## Rules (all decided by JD; apply them, don't reopen them)
1. **Standard of evidence.** A change must rest on official results read correctly: the state election office, county canvasses, certified precinct files, or official archived copies of these. Ballotpedia, news, OpenElections and MEDSL may be used to *find* documents, never as the source of a number. A second source is not required, but every change needs a second, independent reading of the official document. Never infer a number, and never treat a blank as zero.
2. **Specials.**
   - Exclude non-November specials and recalls.
   - Exclude a same-day special for a seat that also has a regular race that day.
   - Include a November special (unexpired term) in a seat with no regular race that day, flagged `special_election` TRUE and `concurrent_special` FALSE.
   - Off-date specials go in `mixed_in_special_election_candidates.xlsx`. Its key is office_district + candidate + year, with no state, so check every new key for collisions.
3. **Fusion.** A candidate's minor-party lines count toward the candidate's major party. Use one row per party line, with byte-identical candidate strings.
4. **D+R cross-nominees.** Exclude the chamber-year when cross-nominees hold ≥ 1% of the chamber vote, or enough to flip the D–R margin. Otherwise each cross-nominee counts with their registered party, set in `cross_nominee_party.xlsx`. `check_cross_nominee_rule()` must still pass.
5. **Washington hybrid labels** ("Independent Democrat" and similar). Apply the same 1% test. Below the threshold, the candidate counts as the named party.
6. **Votes.**
   - Count candidate votes plus every published write-in and scattering vote, certified or not.
   - Exclude blanks, overvotes, undervotes, void and spoiled ballots, and "Total", "Ballots cast" and "Times counted" lines.
   - A partial figure is acceptable when it is exactly what the official documents publish.
7. **Records.**
   - Back up each file before editing it (`_backup_<date>/` beside the file).
   - Record every cell change in `notes/benchmark_corrections_log.csv`, using the existing `addlog.py` / corrections-log workflow.
   - Write the evidence to `notes/agent_outputs/<name>_<date>/`.
   - Change data only after verification, and bring anything that needs a judgment call to JD first.

## Step 1: structural audit (read-only scripts; no web)
Run the pre-2024 audit scripts on the 2024 files: `notes/agent_outputs/returns_audit_2026-11-29/scripts/` (`load.py`, then the `check*.py` scripts, then `build_findings.py`). Adapt the loaders to the 2024 schema where needed. The scripts were written in a cloud workspace and hard-code its paths (`/home/claude/audit_dupes/...`, `/mnt/user-data/uploads/...`, and the Klarner and write-in round folders). Point them at the repo and at a scratch output folder before running. The Klarner comparison doesn't apply to 2024, so drop it. Cover:
- `State_Legislative_and_Constitutional_Offices_2024.xlsx`, the main target;
- `US_House_Returns_2024.xlsx`, `US_Senate_Returns_2024.xlsx`, `Governor_Returns_2024.xlsx` and `President_Returns_2024.xlsx`.

At a minimum, check for:
1. **Duplicates.** Exact duplicate rows. The same candidate twice in a contest, outside fusion lines. Identical vote counts for different candidates or contests, which is how a Senate row copied into a House district shows up. The same district under two label spellings.
2. **Aggregates and non-votes.** Any row equal to the sum of the other rows in its contest. Total, ballots-cast, blank, over/under, void or exhausted rows posing as candidates. County-level rows alongside district rows. Recount rows alongside the original rows.
3. **Implausible totals.** Contest totals far from the chamber median for that state, both very low (one county only, a missing candidate) and very high (another office's count). Compare each district's total with the same district's US House or presidential vote where geography allows, or with its 2022 total.
4. **Write-in overlap.** A generic write-in row equal to its named write-ins. Write-in candidates entered under party labels with no write-in label. Any chamber where the write-in rows exceed what the official documents print.
5. **Coverage.** The number of districts per chamber against the number of seats up in 2024. Every 2024 contest in an official list should be in the file, or be a documented cancellation (FL, HI and OK canceled contests have NA rows) or a skip. List missing districts and districts with only one candidate where the official list shows two or more.
6. **Labels.** party_simplified values. D/R labels that conflict with the official candidate list. Candidates whose party differs from the label they carried in 2022 (a reversal shows up this way). Mojibake in names.
7. **Specials.** Every row with `special_election` TRUE, every contest whose source URL or notes mention a special, and every district with two contests. Classify each under rule 2.

Output: `findings.csv`, giving for each finding the rows, the votes affected, the effect on D/R/Other share to two decimals, whether the contest is used in the paper, and the status (confirmed from the data alone / likely, needs an official read / explained). Also `checks_run.md`, with every check, its rule and its hit count, zero-hit checks included.

## Step 2: contest-by-contest official verification (web subagents, proposer then verifier)
For **every** 2024 state legislative chamber in the file, not just the flagged ones, have a proposer read the official certified results and record each candidate line. That means candidate, party as printed, votes, the district's printed total, and the source URL and page. Split the work by state across parallel workers.

Then compare with our file and classify each district: matches / differs (votes, party, candidate, district) / missing in ours / extra in ours.

Then have an **independent verifier** re-read the official document for:
- every district classified as anything other than "matches";
- a random 10% of the matching districts;
- every district with more than 50,000 votes.

The verifier records its own reading before seeing the proposer's, and the two are reconciled by re-reading the document. Report the agreement rate.

Do the same for AG and SoS 2024, and for Governor and US Senate if any row has not yet been checked against a certified canvass.

For the US House, check every district where step 1 flagged something, plus a 10% sample. Where official district totals print, check that candidates plus write-ins equal the total, excluding blanks.

## Step 3: apply, and check what changed
- Bring JD a short list:
  - **verified changes**, grouped by type, with their share effects;
  - **decisions needed**, such as a new cross-nominee chamber, or a same-day special whose seat status is unclear;
  - **anything not found.**
- After JD approves, apply the changes under rule 7.
- Then re-run:
  - step 1;
  - `check_cross_nominee_rule()` for all four offices;
  - the benchmark recompute.
- Report every chamber-year whose D/R/Other share moved by ≥0.05 points.

## Deliverables
- `notes/agent_outputs/returns_audit_2024_<date>/`:
  - `findings.csv`, `checks_run.md` and `summary.md` (under 400 words);
  - `official_verification_results.csv` (one row per official candidate line);
  - `district_comparison.csv`;
  - `verifier_agreement.csv`;
  - `failed_urls.csv`;
  - an `audit_trace/` folder with the extracted tables behind each number.
- The list in step 3, for JD.
- After approval: the applied changes, the log entries, a section in a notes file such as `notes/2024-check-results/decisions_2024.md`, and the share-change report.
