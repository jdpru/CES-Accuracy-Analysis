# Washington legislative general-election write-ins: remaining eight chamber-years

Prepared November 29–30, 2026. This collection is separate from the completed 2014 Senate package and the separate 417-row benchmark. Neither was modified.

## Result and limits

**All eight chamber totals are lower bounds, not complete statewide write-in totals.** The file covers 1,058 county-contests and 565 legislative contests. There are **731 independently verified numeric county write-in records** and **327 records with no usable final write-in line in the inspected sources**. Missing values are never zero. No number was obtained by subtracting candidates from ballots, from a denominator, or from a statewide figure.

- 2006 House: **19,077** published write-in votes/marks; **31/49 districts complete**.
- 2006 Senate: **4,155** published write-in votes/marks; **17/24 districts complete**.
- 2008 House: **20,586** published write-in votes/marks; **30/49 districts complete**.
- 2008 Senate: **5,563** published write-in votes/marks; **14/26 districts complete**.
- 2010 House: **27,167** published write-in votes/marks; **37/49 districts complete**.
- 2010 Senate: **9,945** published write-in votes/marks; **21/25 districts complete**.
- 2012 House: **30,963** published write-in votes/marks; **38/49 districts complete**.
- 2018 House: **36,345** published write-in votes/marks; **36/49 districts complete**.

House district completeness requires **both positions and every constituent county**. Senate completeness requires every constituent county. A district with one missing county is incomplete, even if its other counties have published counts.

**[blocked] Complete statewide totals:** the 327 missing final county-contest counts prevent complete totals. The exact missing counties, districts and positions are listed in the chamber/district CSVs and in the current-coverage-gap records of failed_urls.csv. A county-provided final tabulation or archived official report printing those categories is needed to resolve them.

## Files

- wa_writeins_by_county.csv: requested county table, 1,058 unique year/chamber/district/position/county keys.
- wa_writeins_by_chamber.csv: requested eight-row chamber summary.
- failed_urls.csv: consolidated historical search attempts and current gaps. Historical failures can later be resolved; use current_writein_status and record_type. An omitted category is a coverage failure, not necessarily an HTTP failure. Original per-year logs remain in the evidence archive.
- Eight wa_writeins_YEAR_house/senate.csv files: individual chamber-year county tables.
- wa_writeins_by_district.csv: 565 district-position contest summaries.
- wa_writein_categories.csv: 1,892 published category/detail rows, preserving labels and avoiding duplicate rollups.
- wa_county_candidates.csv: county candidate figures and explicit source/canonical name matching.
- wa_candidate_checks.csv: all 1,015 state candidate comparisons, with unchanged state baselines.
- wa_second_read_checks.csv: independently sourced review for every county row.
- wa_earlier_writein_counts.csv: earlier published counts excluded from final totals, including component/detail rows. Do not sum its parent categories and named detail together.
- audit_trace/: original official files, retrieved archived official copies, extracts, first/second reads, corrections, scripts and historical search logs. Historical drafts remain deliberately; these top-level CSVs and this README are the final interpretation.
- evidence_manifest.csv: paths, byte counts and SHA-256 hashes of evidence files.

All CSVs are UTF-8 with quoted fields where required. House position is 1 or 2; Senate position is blank. Year is the election year.

## Missing and review codes

- An integer, including 0, means that number was expressly published. Zero is never substituted for a blank or omitted line.
- not_printed means an inspected official result omits a usable final write-in category. It does not prove the county never published one elsewhere. A candidate-only state-hosted county result is not a complete county write-in canvass.
- not_found is reserved for an unavailable applicable source. During research some placeholders used this code; the final collection has no such unresolved source-only placeholders, because candidate-only official results were recovered for all scopes. It still has 327 unknown write-in counts.
- second_read_agrees=yes: numeric source figure independently reread and compared (731 rows).
- yes_absence_only: both readers found the category absent in the cited source; no numeric value verified (280 rows).
- unverified_numeric_count: source omission/version uncertainty reviewed, but no final number can be confirmed (47 rows: 44 in 2018 and three 2010 version conflicts). This is not an unresolved disagreement about a printed number.

The final 2018 missing codes were standardized from not_found to not_printed because an official candidate-only source was inspected; no numerical data was added. The before/after classification log is preserved.

## Counting rules

Count non-overlapping published write-in categories once. Preserve generic, named, unresolved, uncertified and rejected write-in categories as the source prints them. **Rejected marks are included where explicitly published as a write-in category**, rather than silently recast as valid votes; this scope is not directly comparable with a valid-only benchmark. Blanks, undervotes and overvotes are excluded from counts and from the delivered write-in-category table. They may remain in source documents and arithmetic audit records.

For precinct exports, sum a single reporting mode: e.g. CounterGroup=Total, not Total plus Absentee/Polling. Do not add a reported rollup to its component names. Yakima 2008 detail retains 870 published unresolved entries, which reconcile to the seven contest subtotals. County-level category counts, not the presence or spelling of a write-in name, determine inclusion.

A printed inclusive contest total is used only if it includes candidates plus the included write-in categories and excludes blanks/undervotes/overvotes. Ballots Cast, Times Counted, and Total Votes explicitly excluding write-ins are not such totals. An empty inclusive-total field means no comparable total was printed, not zero. Computed sums are shown as checks, never misrepresented as printed cells.

## Independent audit and reconciliation

Separate second readers reopened original official files or archived official copies for every numeric county figure. Disagreements were resolved against legible original cells/crops, with failed transcriptions and before/after values retained. In particular, Klickitat and Thurston 2006 transcription errors were corrected; eight omitted Thurston 2012 printed totals were restored. Final numeric comparisons have **zero unresolved disagreements**.

- 254 comparable printed inclusive county totals reconcile exactly.
- All 1,015 statewide candidate entries have complete county candidate coverage.
- **1,003 candidate sums match exactly.** The other **12 differences are documented recount/source-version differences**, not silently forced to agree. See wa_candidate_checks.csv.
- Explicit same-contest aliases retain the source labels: Wally Nash / Wally Emberson-Nash and Keith Nils Ljunghamm / Keith Ljunghammar. Other normalizations preserve source spelling separately and match unique candidate identity, not invented votes.
- Final validation has no duplicate scope keys, category-sum discrepancies, arithmetic errors, or unreviewed numeric values.

## Recounts and source-version qualifications

1. **Spokane 2006 LD6 House 1:** county recount register prints 85 write-ins in both columns. Its Machine Recount candidate figures are Barlow 26,226 and Serben 25,966; Original Count is 26,228 and 25,968, matching the state workbook. Preserve those printed labels. The register's chronology conflicts with contemporary news; it is not claimed resolved. Each county-to-state candidate difference is -2. The printed 55,681 includes 2 overvotes and 3,402 undervotes and is not used as a valid-vote total. The unverified-origin GitHub CSV is lead-only; none of its other Spokane write-in figures was accepted.
2. **Spokane 2008 LD6 House 2:** the official SOS recount report prints Ahern 35,034 and Driscoll 35,106, respectively +1 and -1 versus the original state export. No write-in count is printed there.
3. **Snohomish 2008 LD44 House 2:** December 15 recount replaces 104 write-ins with **63**; Loomis 34,353 (+34) and Hope 34,487 (+50). No inclusive valid-vote total is printed on the recount sheet.
4. **Pierce 2010 LD25 House 2:** December 6 amendment gives Morrell 24,894 (+22), Zeiger 24,923 (+4), and **110 write-ins**. The ballots figure is not a valid-vote total.
5. **King 2010 LD41 Senate:** recount gives Gordon 29,838 (+2), Litzow 30,030 unchanged, and **94 write-ins** unchanged.
6. **Douglas 2010 LD12 House 1/2:** older November 22 pages print 340 and 86 write-ins, but final candidate abstracts add four candidate votes per contest and omit write-ins. These older counts are preserved only in wa_earlier_writein_counts.csv and the source audit, **not** in final chamber totals.
7. **Whatcom 2010 LD42 House 2:** December 3 amended report gives Buys 30,607 (-1) and Linville 30,458 (+4), but no write-in line. Earlier November 94 consists of 36 valid/named and 58 other write-ins. Those counts and the named detail are preserved separately, not carried into the final total. Candidate-only total 61,065 is not used as an inclusive total.
8. **Whatcom 2018 LD42 House 1:** recount gives Boneau 36,161 (-1), Van Werven 36,242 unchanged, and **90 write-ins**, for printed inclusive total 72,493. The original state baseline is retained.

This is an all-published-categories collection with incomplete final county coverage, not a statewide certified official aggregate. The source/version notes are part of the data, not optional caveats.

## Contest scope

Includes general-election legislative contests in the official state frame: House both positions in 2006, 2008, 2010, 2012 and 2018; Senate in 2006, 2008 and 2010. Includes explicitly published unexpired/combined-term contests: Senate LD34 in 2008 and LD41 in 2010; House LD34 position2 short/full term in 2008; House LD18 position1 and LD46 position1 combined short/full terms in 2012. Combined-term entries are counted once, not duplicated. Do not compare this scope with a regular-term-only benchmark without filtering.

## Evidence and reproduction

Official state archives establish the contest frame and unchanged candidate baseline; county originals supply write-in counts, supplemented by archived official documents. Source URLs and exact pages/sheets/rows are recorded in the CSVs and per-year audit. Failed guessed links are retained as failures, not cited as successful sources. Search results and third-party mirrors were leads, not numerical authority unless the official original itself was independently established.

From audit_trace, run node finalize_reviews.cjs, then node build_delivery.cjs to rebuild final CSVs from frozen corrected fragments and independent second reads. Historical acquisition scripts may reconstruct older first reads; do not run them over the frozen fragments without reapplying the logged corrections. Per-year second-reader programs reproduce their independent comparisons. final_review_validation.json and delivery_validation.json contain the machine-readable final checks.

The small results ZIP contains this README, all top-level CSVs and compact validation records. The separate evidence ZIP contains audit_trace and its hash manifest. No other agent's benchmark data is included or changed.
