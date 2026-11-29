# Utah House, November 7, 2006: all 75 districts recovered

**162 named candidates; 75/75 districts. Nothing remains blocked for the requested named-candidate totals.** Excludes every write-in, including designated names. No statewide write-in total is claimed: not all official county reports give all such votes. Final district counts and names are not drawn from an input or a secondary compilation.

## Results and merge files

* `chambers.csv`: one replacement row. D 177,729, R 340,031, Other 21,632; D+R 517,760; all named votes 539,392. D/R percentages of all named votes: 32.9499%/63.0397%. Of D+R: 34.3265%/65.6735%.
* `candidates.csv`, `coverage.csv`: replace just the 21 unchecked rows and eleven district keys in the prior audit: 1, 2, 4, 53, 54, 55, 67, 68, 69, 70, 73. All 21 match Klarner on count, district and party group; ours omitted the races. The initially flagged 11/20/25 were already completed and are not repeated as new comparisons.
* `statewide_candidates.csv`, `district_totals.csv`, `rollup_evidence.csv`: all 162 source-backed candidate counts and 75 district sums. Replace the whole previous partial Utah 2006 House rollup, not just its new rows. `statewide_candidates.csv` retains party labels from the cited returns or, where the state header was clipped, the official voter pamphlet. The separate `archived_state_canvass_page` field uses the standalone archived PDF numbering. The `state_canvass_page` field uses the modern combined PDF numbering, where applicable.
* `county_components.csv`: 74 source county/candidate values for the 11 recovered keys. Every candidate's components sum to the printed district TOTAL. `statewide_conventions.csv`: adopted and literal-state-TOTAL alternatives.

## Source chain

The archived [December 2006 Utah Elections Office general results](https://web.archive.org/web/20061224083556id_/http://elections.utah.gov/2006.election.results.htm) links separate “State House (multi-county)” and “State House (single-county)” PDFs. [Multi](https://web.archive.org/web/20090331113632id_/http://elections.utah.gov/2006_canvass_multihouse.pdf) and [single](https://web.archive.org/web/20090331113637id_/http://elections.utah.gov/2006_canvass_singlehouse.pdf) are exact archived government-hosted files, not third-party transcriptions. Both searchable versions were created March 28, 2007 from the same official workbook, `06 General Election Canvass Results & Percentages.xls`. `later_multi.pdf` (3 pp.) and `later_single.pdf` (11 pp.) are local copies. The originally posted December 2006 scans are `original_multi.pdf` and `original_single.pdf`; they have no text layer. The combined version published today misplaces Senate tables at pp. 19–20; the separate original contains the real House tables. `source_manifest.csv` provides exact archive URLs and SHA-256 hashes; `attempts.tsv`, `failed_urls.csv` record downloads/failures including earlier relevant b_west attempts. Files held under `../b_west` were read only.

**Multi PDF locations:** HD1/2/4 p. 1; HD53/54 p. 2; HD55/67/68/69/70/73 p. 3. The same source confirms the existing HD11/20/25 county recoveries without duplicating that work. Page 3 actually records an Iron County return in HD73; the legislative membership certificate's territorial description is not used to infer votes. The pre-election pamphlet is not a general-election result: the HD55 results have only Mathis and Flake, and the HD70 results only McIff.

## Two internal state arithmetic errors

All single-county printed TOTAL columns were compared with their state county entries. Two conflict. Both are visible in the December scanned state sheets as well as the March text editions, and both have independent official county corroboration:

* **HD19, Richard J. Watson (D):** official Davis general election report, State Rep, Dist 19, **2,246**. State single-house p. 3, Davis row **2,246**, but TOTAL **2,241** (combined state p. 10).
* **HD51, Michael T. Richards (Constitution):** Salt Lake's December 5 official results p. 10, **226**. State single-house p. 8, Salt Lake row **226**, but TOTAL **266** (combined state p. 15).

The adopted nominee rollup uses the internally and independently corroborated county figures. Literal state TOTALs would instead give D 177,724, R 340,031, Other 21,672, all 539,427 (35 higher). The Klarner chamber total 539,428 exceeds the literal named TOTAL sum by one; do not infer a cause from that arithmetic alone. For the close HD45/49 races, the official Dec. 5 Salt Lake report pp. 8/9 and March state report agree: Black 3,792 / Walker 3,810; Seegmiller 4,560 / Curtis 4,580. March state publication is after the 2006 recounts. County and state source URL/page locator are supplied per candidate.

**Reproduction:** `node final.cjs` rebuilds the candidate and chamber files using the read-only b_west/attachments and the saved official returns. `node qa.cjs` verifies counts, component sums, alternate statewide conventions and the two single-county print errors. The intermediate `known.cjs` log reports those two expected mismatches in a naïve TOTAL-row check; they are resolved above. `QA.json` contains the reviewed final checks.
