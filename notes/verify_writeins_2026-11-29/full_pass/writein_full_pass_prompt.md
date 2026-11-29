# Prompt: full write-in pass for state legislative returns (2006–2024)

Attach `writein_full_pass_input.csv`, which has 417 rows: one per state, year and chamber.

---

You are collecting official write-in vote totals for U.S. state legislative general elections, so that a research benchmark counts every write-in vote that voters cast. Accuracy matters more than coverage. Report only what official documents publish. Never infer a number, and never treat a blank as zero.

## Why this is needed
We compare survey respondents' reported votes with official returns. A respondent who wrote in any name, whether or not that person was a certified write-in candidate, reports voting "Other". So the benchmark needs **every write-in vote the official documents publish for the contest**. That means certified votes for declared write-in candidates *and* uncertified or generic write-in lines (for example "Write-in", "Scattering", "All Others", "Not Assigned", Florida's county "code 900" write-in totals, or unresolved write-ins in county canvasses).

Many states (Florida, Ohio, Michigan, Texas, Tennessee, Georgia, Kentucky, Missouri, Illinois, Kansas, Arizona and others) certify only votes for declared write-in candidates at the state level. Their county canvasses or precinct files still report the other write-in marks. We need those county lines too.

Do **not** count blank ballots, undervotes, overvotes, spoiled, void or rejected ballots. These are not votes for anyone.

## Input
`writein_full_pass_input.csv` columns:
- `state`, `year`, `office` (State House or State Senate).
- `our_total_votes`, `our_writein_votes` and `our_writein_pct`: what our file has now. Write-in votes include any rows already present.
- `districts`: the number of district contests in our file.
- `published_writein_votes_used` and `current_basis`: the figure we currently use and where it came from (blank if none).
- `why`: why the row is in scope.

Rows cover two groups:
1. **2006–2022, 19 states** where the state publication may omit uncertified write-ins: AZ, AR, CA, CO, DE, FL, GA, IL, IN, KS, KY, MI, MO, NM, OH, PA, TN, TX, UT.
2. **2024, all states**, so that 2024 follows the same rule as the earlier years.

## Step 1: determine each state's convention (once per state; re-check if the law or publication changed)
For each state, establish and cite:
- (a) Whether the state's official statewide results include all write-in votes, or only votes for declared or qualified write-in candidates.
- (b) Whether county (or town or precinct) official results report additional write-in lines.
- (c) Whether the state allows write-ins in legislative races at all. If not, report `no_writeins_allowed` with the law cited, and skip the state's rows.

If (a) is "all write-ins" and the statewide figure is published per district, the statewide figure is the answer. You do not need county files.

## Step 2: collect the totals, per state, year and chamber
- Work district by district, for regular November general-election contests only. Exclude special elections, unexpired-term contests held the same day for the same seat, recalls, and primaries.
- For each district, record the **certified named write-in votes** (each declared write-in candidate) and the **other write-in votes** (generic or unassigned lines in county or precinct reports), county by county.
- Watch for overlap. Some county "write-in" lines already include the declared write-in candidates' votes; Florida's code 900 is one example. Others exclude them. For each source, say which kind it is, and never add a named candidate's votes twice. If a county reports a total write-in line plus a named breakdown, use the total line once.
- Where a recount changed a contest, use the post-recount figures. If the recount document has no write-in line, use the pre-recount write-in figure and say so.
- Use only official sources: state election office, county election office or canvass board, or certified precinct files. Archived copies (web.archive.org) of official documents are fine. Newspapers, Ballotpedia, OpenElections and Klarner are **not** acceptable as the source of a number. You may use them only to find where an official document lives.
- If a county's figure cannot be found, record the county portion as missing (never zero), and mark the chamber total as a lower bound.

## Step 3: check your own reading
- For each district where the official document gives a contest total (total votes for the office), check: printed candidates + named write-ins + other write-ins = contest total, excluding blanks, overvotes and undervotes. Report the residual.
- Report any district where your write-in figure exceeds 25% of the contest total, with a one-line explanation (for example, an uncontested seat).
- A second worker should independently re-read a random 10% of districts (and every district over 1,000 write-in votes) from the source documents. Report the agreement rate, and resolve every disagreement by re-reading the document.

## Output (CSV, UTF-8)
1. **`writein_full_pass_chambers.csv`**, one row per input row. Columns:
   - `state`, `year`, `office`;
   - `state_convention` (`all_writeins_certified` / `declared_only_certified` / `no_writeins_allowed` / `unclear`);
   - `certified_named_writein_votes`, `other_writein_votes`, `total_writein_votes`;
   - `complete_or_lower_bound` (`complete` / `lower_bound` / `not_reported`);
   - `districts_covered`, `districts_total`;
   - `missing_portions` (district: county list);
   - `includes_named_in_generic` (yes/no/mixed);
   - `contest_total_residual_sum`;
   - `second_check_agreement`;
   - `source_urls` (semicolon-separated);
   - `note`.
2. **`writein_full_pass_districts.csv`**, one row per district component. Columns:
   - `state`, `year`, `office`, `district`, `county`;
   - `component` (named candidate's name, or the generic line's label as printed);
   - `kind` (`certified_named` / `other_writein`), `votes`;
   - `contest_total_if_printed`;
   - `source_url`, `source_page`;
   - `overlap_note`.
3. **`writein_full_pass_conventions.csv`**, one row per state and period. Columns: `state`, `years`, `convention`, `county_lines_available`, `law_or_document_cited`, `url`.
4. **`README.md`**, covering:
   - the method;
   - every state where you could not get county lines, and why;
   - every place where `total_writein_votes` is below `our_writein_votes` in the input. This matters: it may mean our file has write-in rows the official record does not support.
5. **`failed_urls.csv`** and an **`audit_trace/`** folder with the extracted text or tables behind each number.

## Scale and order
There are 417 chamber-years. Split the work by state across parallel workers. Do the 2024 rows and the largest states first (FL, TX, OH, MI, GA, IL, PA, CA, AZ, TN). Return partial results rather than nothing if you run out of time. Mark untouched rows `not_attempted`.
