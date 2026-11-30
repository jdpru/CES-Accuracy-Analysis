# Prompt 1 of 2: check the election facts behind every skipped race (web agent)

Attach `skip_rows_to_verify.csv`: 522 skipped contests, one row per state, year and office. Each pairs the party-level and candidate-level skip rows, which agree in every case.

---

You are checking a research benchmark's exclusion list. The study compares Cooperative Election Study (CES) survey reports of how people voted with official November general-election results, 2006–2024. The offices are:
- State House, State Senate, Attorney General and Secretary of State;
- a few federal and governor rows.

Some state-year contests are excluded ("skipped"). We are worried that some are skipped unnecessarily, for example on a factual premise that is wrong: a state that did hold the election, or an office that is in fact elected. Your job is to check the factual premise of each skip against official sources, and to say whether the skip follows our rules.

This prompt covers only what official election records show. A separate check, run in our codebase, covers what the CES itself showed respondents (for example, candidate lists that mixed special-election and regular candidates). Don't try to check the CES side; when a skip turns on it, mark `rule_applies` as `needs_decision` and say so.

**Sources.**
- Use official sources: state election offices, canvasses, constitutions and statutes, and the state legislature's or SoS's own pages. Archived copies are fine.
- Ballotpedia, the NCSL and the National Association of Secretaries of State can help you find a document, and they are acceptable for structural facts such as election cycles or whether an office is elected. When you rely on one, say so.
- Never infer a fact you could not find. Say `not_found`.

## Our rules (apply these as written; don't substitute your own)
1. **November general elections only.** A contest is compared only if a regular November general election for that office (or that chamber) was held statewide that year. Each skip reason below is a rule we chose:
   - **No regular election:** "Election did not occur in this year".
   - **Only specials:** a chamber-year whose only contests were special elections ("only a special election in District X", "mixed-in special election candidates", Mississippi's nonpartisan specials).
   - **Non-November date:** a December runoff or a general held in December.
2. **Not an elected office.** For example, an appointed Attorney General or Secretary of State, or DC's U.S. Senate seats.
3. **D+R cross-nominees.** We skip a state legislative chamber-year when candidates nominated by both the Democratic and Republican parties, on the November ballot, hold at least 1% of the chamber's vote, or enough to flip the D−R margin.
4. **Washington "party preference" labels.** We skip when labels such as "Independent Democratic" or "Ind. Republican" hold at least 1% of the chamber vote, or enough to flip the D−R margin.
5. **Nebraska.** The legislature is unicameral (no State House) and nonpartisan (no party benchmark).
6. **South Carolina 2012 State House:** 26 petition candidates after the ballot decertifications, 6.2% of the vote.
7. **The CES listed the wrong candidates.** North Dakota 2022 SoS showed Ohio's candidates. Alaska 2014 Governor showed primary candidates.
8. **No usable returns.** Arkansas 2008 and 2010 State House and Senate: "the SoS has only bound paper ballots on site". Oklahoma 2014 AG: unopposed, no votes reported.
9. **Too few CES respondents.** DC 2006 House. This one is checked on the CES side only; mark it `needs_decision`.

## Input columns
- `state`, `year`, `office`, `category`.
- `reason_party_row`, `reason_candidate_row`: the stated reasons.
- `ces_respondents_answering`: how many CES respondents gave an answer for that office in that state-year (blank for 2024). The CES asked many of these questions even where no election was held, so a count above zero does not mean an election occurred.
- `our_return_rows`, `our_return_votes`: what our returns file holds for that contest. Blank means nothing.
- `our_rows_flagged_special`.
- `dr_cross_nominees_listed`: for the cross-nominee skips, each candidate as name [district] nominations votes, from an earlier official-source inventory. Blank for 2024.

## Task, by category
1. **`no_regular_election` (283).** Confirm that no regular November general election for that office was held statewide that year:
   - Give the state's election cycle for the office or chamber, with a source.
   - Watch staggered senates. Some states elect part of the Senate every two years; an "all-or-nothing" assumption would be wrong there.
   - Watch odd-year states (VA, NJ, LA, MS, KY) and term-length changes after redistricting, such as 2-4-4 senate terms. In those years a chamber may be fully up when it normally isn't.
   - List any November special elections held for that office that year.
2. **`only_special_elections` (23).** List every contest for that chamber on the November ballot that year. For each, give:
   - the district;
   - whether it was a special or regular election;
   - the date;
   - partisan or nonpartisan ballot;
   - the candidates and votes.

   Say whether any regular contest was held.
3. **`not_an_elected_office` (121).** Confirm, with a constitutional, statutory or official source, that the office was not filled by statewide popular election in that year. Note any year in which it was elected, for example a special election or a change in law.
4. **`dr_cross_nominees` (59).** For each listed candidate, confirm from the official November canvass that the ballot printed both a Democratic and a Republican nomination, and give the votes by line.
   - Flag any listed candidate who was not a D+R nominee on the November ballot. A write-in win in the other party's primary that doesn't appear as a November ballot line does not count.
   - Flag D+R nominees missing from the list.
   - For 2024 the list is blank: build it from the official canvass.
   - Report the D+R nominees' total votes, and the chamber's total candidate votes, from the official canvass.
5. **`wa_hybrid_label` (6).** Confirm each candidate's printed party-preference label and votes from the SoS results. Report the share of the chamber vote they hold.
6. **`nebraska` (20).** Confirm unicameral and nonpartisan ballots in each year. A source per decade is enough.
7. **`returns_unavailable` (Arkansas 2008 and 2010, State House and Senate).** Find out whether official candidate-level general-election results for these chamber-years now exist online:
   - from the Arkansas SoS, including archived pages, county clerks, or the SoS election-results archive;
   - our file already holds some rows for them: 136, 19, 139 and 25.

   Report what exists and its URLs, and whether it covers every district. Don't collect the full results; that's a separate job.
8. **`december_general_or_runoff`, `unopposed_no_returns`, `sc_2012_petition`, `ces_listed_wrong_candidates`, `few_ces_respondents`.** Confirm the factual premise:
   - the Louisiana 2018 SoS election dates;
   - Oklahoma 2014 AG unopposed, with no votes printed;
   - SC 2012: 26 petition candidates and their share;
   - the actual November ballot candidates for ND 2022 SoS and AK 2014 Governor.

   The CES's own candidate lists and respondent counts aren't on the web; don't try to check those. Mark `few_ces_respondents` `needs_decision` without research.

**Second read.** A second worker independently re-checks:
- every row you mark `premise_wrong` or `partly_wrong`;
- every cross-nominee and hybrid-label row;
- a random 10% of the rest.

Reconcile disagreements against the source, and report the agreement rate.

## Output (CSV, UTF-8)
1. **`skip_verification.csv`**, one row per input row. Columns:
   - `state`, `year`, `office`, `category`;
   - `premise_status`: `confirmed`, `premise_wrong`, `partly_wrong` or `not_found`;
   - `what_the_sources_show`: one or two sentences with the specific facts, such as "Senate districts 1–24 odd-numbered were up in 2008";
   - `rule_applies`: yes, no, or `needs_decision`, with a one-line reason;
   - `regular_contests_held`: count, if any;
   - `special_contests_held`: list;
   - `source_url`, `source_detail`;
   - `second_read_agrees`.
2. **`cross_nominee_check.csv`**, one row per D+R candidate. Columns:
   - `state`, `year`, `office`, `district`, `candidate`;
   - `nominations_as_printed`, `votes_by_line`, `total_votes`;
   - `in_our_list` (yes/no), `is_dr_on_november_ballot` (yes/no);
   - `source_url`, `source_page`.

   Add one summary row per chamber-year with the D+R total, the chamber total and the share.
3. **`special_contests.csv`**: every contest found under items 1–2. Columns:
   - `state`, `year`, `office`, `district`, `date`, `type` (special/regular);
   - `ballot` (partisan/nonpartisan);
   - `candidate`, `party_as_printed`, `votes`;
   - `source_url`.
4. **`arkansas_availability.md`**: what official Arkansas 2008/2010 legislative results exist, with URLs and coverage.
5. **`README.md`**:
   - method and sources;
   - every row where the premise is wrong;
   - agreement rate;
   - anything not found.
6. **`failed_urls.csv`**.

Zip everything as `skip_verification.zip`.
