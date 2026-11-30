# Flagged legislative contests: official-source verification

## Scope and status

All 136 input rows and all 36 items have been examined. Each item has an answer, official-source evidence, and an independent second reading. The final files contain 145 November result lines across 51 contests and 34 supplemental off-date lines across 11 contests. All 179 published lines agree after independent rereading. All 46 available printed-total comparisons reconcile after the documented scope adjustments. The package distinguishes verified published results from missing information. It does not turn an omitted line into zero or a county subtotal into a district total.

**Remaining limitations:** see the final coverage notes below. Agreement between readers means agreement on the cited records, not proof that an incomplete publication contains every vote cast.

## Files

- `contest_verification_results.csv`: requested November results, including November special/unexpired-term contests. Exact requested columns.
- `contest_verification_answers.csv`: one row for each of the 36 items. Exact requested columns.
- `contest_verification_offdate_results.csv`: supplemental results identifying the input's off-date special elections, plus the Texas SD19 runoff. Kept separate so these cannot accidentally be restored to a November-only analysis.
- `contest_checks.csv`: per-contest arithmetic, printed-total definitions, nonadditive overlaps, and reconciliation adjustments. A blank printed total is not zero.
- `failed_urls.csv`: actual access failures and retrieval problems, with recovery details where available. A failed URL is not necessarily a missing item.
- `audit_trace/`: input copy, original official documents or relevant complete original pages, extracted tables/text, rendered evidence, first-reader working files, independent transcriptions, comparisons, and reproducible assembly/check scripts.
- `audit_trace/assembly_validation.json`: machine checks of coverage, dates, numeric fields, duplicate keys, source fields, and second-read coverage.

Do not concatenate working CSVs inside `audit_trace/` with the final outputs. They include superseded first-reader versions, independently duplicated readings, and explicitly provisional leads.

## Main findings

- **S1–S6:** Each district had one November contest for an unexpired term, not two contests. Both named candidates belong to that single contest. Hawaii's Lance Tashima is not on the certified November return; Utah's Geoffrey L. Chesnut is misspelled in the input.
- **S7–S8:** West Virginia elected two different senators in each district, one for a regular term and the other for an unexpired term. The answers identify each candidate pair.
- **O1–O3 and R1–R7:** No regular November contest for the specified seat in the specified year was found in the complete official November inventories. These are affirmative absence findings supported by the documents, not unsuccessful name searches. The off-date file identifies the actual elections. Texas SD6's final December canvass differs from all four supplied counts.
- **E1–E6:** The official records establish the Colorado district misassignments, Idaho's Senate candidates misfiled as House Seat A, South Carolina's shifted counts, Arizona Bolding's 28,360, North Carolina Baker's 18,378, and Ohio's district totals rather than first-county counts.
- **E7:** All nine New York districts were checked at the party-line and county-column level. Seven inputs use only one county; AD124 misassigns candidate/party-line values. Every requested district's write-in aggregate is preserved. Multiple fusion lines remain separate.
- **E8–E11:** Missing districts/candidates and other errors are documented, including Iowa HD63's 11,265 for Scott Raecker and Mark Davitt's Democrat label in HD74.
- **E12–E17:** Party errors are confirmed for E12–E16. Maine E17 instead swaps the candidates' vote counts: Cathy Martin 4,891; John Martin 8,449. Their input party labels were correct.

## Method and field definitions

1. Numbers come from official state election records, county canvasses/certified returns, or archived copies of those official publications. Official legislative journals and state publications establish terms or reproduce certificates where needed. Secondary sources were used only as discovery leads, never as final numeric authority. Explicitly provisional third-party mirrors are not promoted into final counts without official-origin recovery.
2. First readers gathered sources and transcribed every published candidate/party line for the specified contests. Second readers independently returned to the sources and recorded their own readings before comparing with the first-reader output. Relevant PDF layouts, headings, continuation pages, county columns, and total rows were checked rather than trusting text extraction alone.
3. `party_as_printed` retains the literal party wording or abbreviation in the cited official return, or the ballot/certified list when separately cited. It is not normalized to a shared vocabulary. Blank party cells mean no party label was printed. Most sources are official returns, not physical ballot facsimiles: exact visual ballot typography was not independently established for every contest. Official ballot images are included where recovered, notably Hawaii 2020, West Virginia 2016 and Pennsylvania 2022.
4. `regular_or_special` describes the seat/term being filled, not merely the statewide event heading. A November report headed General Election can contain a special vacancy election. `seat_or_term` separates West Virginia's concurrent seats and Idaho's A/B seats.
5. `votes` is a printed or explicitly county-aggregated count from official sources. No blank became zero. Explicit zero-vote named or generic rows are retained, such as Barbara A. Elliott and Maine's Other.
6. Write-in/scattering categories retain their source labels. An aggregate can include named detail, invalid entries, or no disaggregation at all; the notes explain each material case. Do not assume every source's category means valid unnamed write-in votes.
7. `contest_total_if_printed` preserves the source's printed total, whose scope varies. Some totals include blank/void/under/overvotes; Utah S5's OFFICE SUM covers named candidates only. Ohio E6 uses the printed total of its sole candidate, explicitly identified as such. No combined total is invented where only separate candidate totals are printed.
8. `our_rows_correct` evaluates the input rows and their completeness/classification, not whether normalized party text matches literal abbreviations. `partly` commonly means correct votes but wrong parties, term flags, or missing write-ins. Confidence pertains to the supported findings; specific missing coverage is identified separately.
9. Rows absent because no November contest existed do not receive fictitious zero-vote placeholders. Their answers and official absence evidence remain in the answers file and audit notes.

## Arithmetic that requires care

- **Arizona E4:** The official county summary prints Bolding 28,360, Rodriguez 31,521, and Write-In Candidate 1,157, total 61,038. The official named-write-in return attributes 47 to Julian “Jul” Szymanski. Those 47 are included in 1,157. Both official lines are retained to satisfy candidate-detail and aggregate coverage. Summing all four displayed rows yields 61,085, an overcount of 47. `contest_checks.csv` deducts that nonadditive detail; no invented official row of 1,110 is created.
- **New York E7:** Candidate-party lines plus Scattering total 488,172. The nine printed inclusive totals sum to 552,047, because they also include 63,670 Blank and 205 Void. The 63,875 difference is fully explained, not an unaccounted vote discrepancy.
- **Iowa E10/E16:** Printed TOTAL includes under/overvotes. Checks preserve the raw difference and the separate excluded-category adjustment. Candidate totals are not inflated to make them match ballot totals.
- **Pennsylvania R3, supplemental off-date file:** The published Write-In 109 comprises 70 assigned-name entries, 33 VOID, and 6 BLANK. Shawn Dillon's one write-in is already among the 70, not an additional Democratic ballot line. The published 30,694 reconciles to the gross category, not to a valid-write-in-only interpretation.
- **Unreported write-ins:** No standalone zero is inserted when an official report lists no write-in line. Known districtwide coverage gaps are described below rather than silently ignored.

## Independent review and disagreements

All final published lines are marked `second_read_agrees=yes` only after the independent reading and resolution of differences. All 36 answer decisions were independently examined. Review is source-independent transcription, not independent discovery of every source or a completely blinded experiment.

The main resolved issues were source scope and field interpretation:

- Arizona needed both the county write-in aggregate and the overlapping named detail. The additional county line was independently reread before inclusion.
- An initial parent-review worksheet for Illinois incorrectly expanded DEM/REP, recorded incorrect county subtotals, and treated calculated candidate sums as printed contest totals. Rerendering the original pages confirmed the first reader's output: literal DEM/REP, correct candidate totals, and blank combined-total fields. The incorrect review worksheet is retained clearly marked SUPERSEDED, with the resolution beside it. No final Illinois candidate count changed.
- A concern about a possible Missouri SD17 November election was resolved by full-page rereading: the November Senate roster contains only even districts; a District 17 entry elsewhere is a House contest. June's special was the relevant input election.
- Different descriptive wording, such as special versus unexpired term, did not represent different contests. The final output retains the documented term classification.

No unresolved numeric disagreement remains for the published final rows. Missing provenance or omitted source coverage is a different issue and is not converted into reader agreement on an unknown count.

## Source and review map

Each results row contains its specific URL and page/table locator. These dossiers contain additional term/absence evidence and arithmetic:

- S1–S6: `audit_trace/groupA/notes.md`; `audit_trace/reviewA/notes.md`.
- S7–S8, O1–O3, R4: `audit_trace/groupB/notes.md`; `audit_trace/reviewB/comparison.md`.
- R1–R3, R5–R7: `audit_trace/groupC/notes.md`; `audit_trace/reviewC/C_second_read_audit.md`.
- E1, E1b, E2–E6: `audit_trace/groupD/notes.md`; `audit_trace/reviewD/review.md`.
- E7: `audit_trace/groupE/notes.md`; `audit_trace/reviewE/E7_comparison_audit.md`.
- E8–E11: `audit_trace/groupF/notes.md`; `audit_trace/reviewF/`.
- E12–E17: `audit_trace/groupG/notes.md`; `audit_trace/parent_review/groupG-review.md` and individual source readings.

The final coverage note records any remaining `not_found` components, the verified scope, and the searches performed. The original documents and page-level evidence, rather than the narrative summaries alone, are retained for re-audit.

## Final coverage and not-found component

**[blocked] E9, Kansas 2016 Senate District 13: districtwide write-in total `not_found` under the official-source rule.** Both named candidates and their party labels/votes are verified. Official county sources establish Bourbon 9 + Crawford 25 + Labette 2 = 36 write-ins across three counties only. A Cherokee county-issued precinct report on a nongovernmental mirror yields 22, independently read by two workers, but its original county-host file/archived original could not be recovered. The provisional district sum 58 is excluded from every final result row. The missing piece is an authenticated official-host or archived-official copy of Cherokee County's November 8, 2016 certified precinct/summary report.

Attempts included the state official summary and precinct workbook; four county election sites; Bourbon commission canvass minutes; Crawford certified returns; the archived Labette abstract; Cherokee's archived official election index and its linked download; and archive capture searches. Exact URLs and failures are in the retrieval log and groupF/reviewF dossiers. No entire item or named-candidate contest remains not_found.

**Utah S5 is resolved:** Beaver 11 + Iron 114 + Washington 40 = 165 write-ins. All three components were independently checked against official county records, including Washington's archived certified workbook rather than its stale inline webpage. See `audit_trace/S5_writein_gap/README.md`. The named-only printed 33,967 and calculated inclusive 34,132 are both retained with distinct meanings.

The separate limitation on physical ballot typography is described in the field definitions: official printed return labels are verified throughout; actual ballot facsimiles were not located for every contest.
