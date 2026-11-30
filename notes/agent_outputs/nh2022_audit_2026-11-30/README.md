# New Hampshire 2022 legislative returns audit

Election: November 8, 2022 general election. Audit completed November 30, 2026.

## Bottom line

- All 203 House districts in all ten counties and all 24 Senate districts were read from official NH Secretary of State results.
- Official ballot-candidate lines: **773 House; 46 Senate; 819 total**. Every one maps to an input candidate with the same final vote total. No ballot candidate was missing from the input and no matched candidate vote total differed.
- District classifications: **217 match; 7 extra_in_ours; 2 party_differs; 1 district_label_differs**. House: 194 match, 9 nonmatch. Senate: 23 match, 1 nonmatch.
- House official ballot-candidate total: **2,156,564**. Input nonblank candidate-vote subtotal: **2,156,840**, or **276 higher**, explained entirely by the named write-in Allard in Merrimack 13.
- Senate official ballot-candidate total: **592,681**. Input nonblank candidate-vote subtotal: **592,681**, difference **0**.
- Six input candidate vote cells are blank. These were never converted to zero. Therefore the sums of *all* input candidate rows are formally unknown. The figures above are explicitly sums of nonblank cells; the six unknown rows have no separate ballot-candidate line in the official results. Excluding these six unmatched unknown rows and moving Allard's 276 to write-ins yields exact candidate-total agreement.
- No printed D/R or R/D cross-nominee label was found among the 819 official ballot-candidate lines. The cross-nominee file is intentionally header-only. Printed-dual-nominee counts and vote shares are 0 for both chambers; this is not a claim about unprinted primary nominations.

## Requested files and schema

1. nh2022_official_results.csv: exactly the requested columns, one row per ballot-candidate line. House candidate names preserve the abbreviated/surname form printed in the county PDF, not an invented full name. Senate names preserve the printed form. Formatting whitespace and line wraps are normalized; party capitalization is preserved.
2. nh2022_district_comparison.csv: exactly the requested columns, 227 rows. House district keys are county plus number to avoid collisions (e.g. Belknap 1); Senate keys are numbers. vote_difference means **ours minus official** and is blank if an input vote is unknown. our_rows and official_rows count candidate rows, excluding scattering. Classification concerns the district; detailed candidate mappings are in the supplement.
3. nh2022_cross_nominees.csv: zero data rows, with schema for nominations, votes by line, totals, chamber denominator and share. No unsupported values were invented to populate this file.
4. README.md: this document.
5. failed_urls.csv: two webfetch access failures, both recovered through the browser. No legislative source PDF remained inaccessible.

All CSVs use UTF-8, comma delimiters, RFC-style quoting, and CRLF row endings. Empty numeric cells mean unknown or not printed, never zero. second_read_agrees is yes for independently reread lines and not_sampled otherwise; it never means that unreviewed lines were independently verified.

## Method and source boundaries

Only official Secretary of State documents supplied numbers. The current official 2022 general-election directory linked the ten county House PDFs and the State Senate Districts 1–24 PDF. Downloads are retained under sources/ and URLs are listed in nh2022_source_manifest.csv. No Klarner, Ballotpedia, news, prior-chat totals, or inferred votes were used as numerical evidence. Search results were used to locate official documents; downloaded official documents were the transcription sources.

The first reading was split among five workers (four county groups and the Senate). Each independently transcribed the source before comparison with the input. Embedded text extraction was supplemented by rendered-page checks for wrapped surnames, continuation blocks, column order, recounts, party labels and blanks. District and candidate inventories were checked against the complete input, with surname-to-full-name mappings documented in nh2022_candidate_comparison.csv. Every input candidate row is accounted for in that supplement, including unmatched blank rows and the named write-in.

Recount figures supersede original counts. Where a later court-ordered or Ballot Law Commission column exists, it supersedes an intermediate recount. Original and recount columns were never added. recount_applied=yes means the final recount/adjudicated column or row was used, including candidates whose count was unchanged. There are 109 such candidate lines across 26 House contests and Senate 24.

F and FL annotations were retained as source metadata, not treated as separate contests or automatic label mismatches when county and number agree. Multi-member districts include every candidate once. Same-surname cases were matched within their district and party columns, not globally. In Hillsborough 25, the official winners list, printed November 28, p.15, identifies Amanda Bouldin (DEM), resolving the Bouldin surname ambiguity; Andrew's blank row has no separate official results line.

The two input rows named All districts (write-in and scattering votes) were excluded exactly as requested. Their chamber-wide totals were not verified.

## All nonmatching districts

- **Belknap 1, party_differs:** Sean Kavanagh is Democratic Party in the input, but the official county PDF, p.1, prints Kavanagh, r. Both have 892. The literal source label is preserved; this finding does not establish that the candidate's actual party was Republican or authorize silently correcting the input to Republican. The official publication may contain a label error.
- **Carroll 2, extra_in_ours:** Ray Gilmore, Independent, blank input votes; no separate candidate line in the official return, p.1.
- **Coos 5, extra_in_ours:** Gaston Gingues, Republican Party, blank input votes; no separate candidate line in the official return, p.1.
- **Hillsborough 25, extra_in_ours:** Andrew Bouldin, blank input votes. The sole Bouldin result is 899, matched to Amanda using the official winners list. County p.3; winners list p.15.
- **Hillsborough 39, extra_in_ours:** Brian Bagley, blank input votes; no separate official candidate line, p.4.
- **Hillsborough 44, extra_in_ours:** Gary Hopper, blank input votes; no separate official candidate line, p.6.
- **Merrimack 13, extra_in_ours:** James Allard's 276 is stored as a Republican candidate row in the input. County p.1 prints Allard w-in separately from the four ballot-candidate columns and from Scatter 8. Those 276 belong in the separate named-write-in record for this audit, not the ballot-candidate sum. The vote number itself is not wrong.
- **Rockingham 26, party_differs:** Scott Forte is Independent in the input; county p.3 prints Forte, sgi, with 505 in both. The PDF does not define sgi, so the audit records the exact label rather than assuming it is equivalent to Independent. Hamblet has 1,387.
- **Strafford 16, district_label_differs:** County p.2 prints Dover Ward 16 (1) where a district heading is expected; its voting unit is Dover Ward 3. The contest is aligned to Strafford 16. Both candidate votes and parties agree.
- **Senate 16, extra_in_ours:** Michael Yakubovich, Republican Party, blank input votes; not a separate line in the official district results, p.12. Keith Murphy and June Trisciani match exactly.

An extra_in_ours classification means no separate *ballot-candidate results line* exists in the inspected official publication, or the source explicitly separates it as a write-in. It is not a broader finding about withdrawal dates, primary eligibility, or every historical ballot version.

## Independent second reading

The independent readers used the original official PDFs, not the first reader's extracted tables. Their transcriptions were frozen before comparison. Two separate workers reread the House selections; the coordinator independently transcribed all Senate districts before seeing the Senate first-reader extraction. Machine comparison then aligned names using punctuation/whitespace normalization and checked complete candidate rosters, exact printed party labels, final votes, recount selection, source pages and published district scatter fields.

Coverage:
- All **10 nonmatching districts**.
- All **24 Senate districts**.
- A reproducible chamber-stratified random sample of at least 10% of matching districts: **20 of 194 matching House districts**, and **3 of 23 matching Senate districts**. Rounding up gives 23 of 217 matching districts (10.60%). The Senate sample is contained within the required all-Senate read.
- Seven further matching House districts were also read while preparing the blind sample.

Randomization: House county-number keys were sorted using English numeric order, then Fisher–Yates shuffled using xorshift32 with seed 20261130. After first classification, nonmatches were removed from that fixed order and the first 20 matches selected. The Senate matching district numbers were numerically sorted and shuffled using the same algorithm with seed 20261131; selected districts were 20, 17, 13. The House sample was: Hillsborough 38; Hillsborough 26; Hillsborough 20; Hillsborough 32; Rockingham 2; Coos 4; Merrimack 10; Strafford 6; Hillsborough 19; Cheshire 16; Carroll 3; Strafford 2; Carroll 4; Rockingham 24; Merrimack 25; Carroll 6; Rockingham 33; Hillsborough 3; Merrimack 14; Rockingham 23.

**Initial agreement: 163/163 candidate lines (100%); 60/60 district candidate rosters (100%).** No numerical, party-label, roster, source-page or recount-selection disagreements required reconciliation. Published scattering fields also agreed, including explicit unknowns; agreement about reading a published field is not a claim that an unknown or pre-recount scatter figure is final. Read-count and purpose are recorded in nh2022_second_read_log.csv. The frozen readings and district metadata are retained in nh2022_independent_read_evidence.json. The remaining 656 candidate lines are marked not_sampled, not falsely marked yes.

## Recounts and final adjudications

The official final December recount schedule agrees with all completed recount indicators in the county and Senate returns. Completed House contests:
- Belknap 6.
- Coos 5 and 7.
- Grafton 7 and 18.
- Hillsborough 5, 9, 10, 16, 29, 35, 42 and 45.
- Merrimack 1, 5, 11 and 12.
- Rockingham 1, 5 and 6.
- Strafford 4, 8 and 9.
- Sullivan 5, 6 and 8.
- Senate 24 is the sole completed Senate recount.

Hillsborough 2 and 12 were called off before completion; Senate 12 was rescinded. Their original published totals were retained, not labeled completed recounts. nh2022_recounts.csv includes completed, incomplete and rescinded contests and source pages.

Important finality checks:
- Rockingham 6: county p.1 explicitly prints final BLC figures of **1,208 Litchfield and 1,231 Turer**. BLC decisions of November 28, p.3, ordered inclusion of 27 absentee ballots (10 and 17 respectively). The November 17 notice's intermediate Turer figure of 1,213 differs from the county's intermediate 1,214, so final values were read directly from the final BLC columns, never reconstructed by addition.
- Hillsborough 16: county p.2's **court-ordered** row supersedes the earlier recount: Infantine 1,903; Gagne 1,824; Mosley 1,798; Hillhouse 1,643. The Secretary's response and withdrawn BLC appeals support finality.
- Hillsborough 29: both four-candidate recount blocks on county p.3 were used, not only one block.
- Coos 7: county p.2 and BLC decision p.2 support Greer 2,450 and Kelley 2,452.
- Strafford 8: county p.1 remains a **970–970 tie**. Appeals were withdrawn; the later House resolution and February 2023 special election did not rewrite the November 2022 vote counts.
- Senate 24: final recount figures are **14,308 Gargiulo and 18,020 Altschiller**, versus original 14,286 and 17,969. County-clerk corrections are noted in the source. Subsequent April 2023 BLC proceedings supplied no vote-total relief.

No additional numerical adjustment beyond the final published result columns was needed. Relevant official notices, BLC decisions, correspondence, schedule, winners list and later procedural records are saved under sources/recount/ and linked in the source manifest. Statutory recounts of other races in the same precincts were not mistaken for legislative totals.

## Candidate totals by county

- Belknap: 8 districts; 37 ballot-candidate lines; 87,798 votes.
- Carroll: 8 districts; 30 ballot-candidate lines; 78,066 votes.
- Cheshire: 18 districts; 43 ballot-candidate lines; 89,266 votes.
- Coos: 7 districts; 16 ballot-candidate lines; 20,901 votes.
- Grafton: 18 districts; 42 ballot-candidate lines; 85,035 votes.
- Hillsborough: 45 districts; 241 ballot-candidate lines; 709,720 votes.
- Merrimack: 30 districts; 86 ballot-candidate lines; 190,626 votes.
- Rockingham: 40 districts; 181 ballot-candidate lines; 641,931 votes.
- Strafford: 21 districts; 71 ballot-candidate lines; 194,354 votes.
- Sullivan: 8 districts; 26 ballot-candidate lines; 58,867 votes.

House sum: 2,156,564. Senate: 24 districts; 46 lines; 592,681 votes. These sums include all candidates in multi-member and floterial contests, but exclude all unnamed scattering and named write-ins.

## Scattering, write-ins and remaining limitations

nh2022_scatter_writeins.csv records 227 district scatter entries and the two separately printed named write-ins: Tofts, 272 (Belknap 2), and Allard, 276 (Merrimack 13). Neither named-write-in figure is added to ballot-candidate totals. Scatter is repeated in official_results only for convenient district context; never sum that repeated column across candidates.

The scatter field means a *published district figure*, not a warranty that it was recounted. **Coos 5's 3 is printed on the original Berlin row; the recount scatter cell is blank.** The supplement explicitly labels it original_only_recount_blank. No post-recount value was inferred.

There are 41 unknown published district scatter totals: 36 House and 5 Senate. Blanks, absent columns, and dashes remain blank. In particular:
- Senate 1 and 11 lack printed scatter totals; complete municipal entries sum to 16 and 3 respectively, but these arithmetic sums were not substituted into the printed-total field.
- Senate 12 and 13 have both missing district totals and missing Nashua ward figures. Available municipal entries sum to 3 and 8 respectively, but are incomplete, not statewide-eligible totals.
- Senate 24 publishes no scatter column with its recount.
- Rockingham 26 has an unlabeled 7 after Forte. With no Scatter header, it was not assigned to scatter or any candidate.
- Rockingham 32 prints a scatter total of 3 although its two municipal figures are 2 and 3. The printed total is preserved and the inconsistency noted, not silently replaced by 5.
- Numerous House totals/columns are blank, including Hillsborough 27, Strafford 12/18 and Sullivan 3/4/6. Partial town figures are noted, not presented as complete district totals.

The 19 numeric Senate printed totals sum to 709; this is not a statewide scattering total. The supplied chamber-wide write-in rows were outside this task and were not validated.

Source metadata quirks retained: Merrimack 30 visibly prints (21) in its seat-count position; no seat count was inferred from that apparent typo. Some floterial contests lack an explicit F/FL marker; county and number, rather than inferred seat metadata, identify each contest.

No candidate vote total or district was left unresolved. The unresolved matters concern literal-party-label interpretation (especially sgi and the Kavanagh source label), missing/inconsistent scattering, and source heading/seat metadata, all documented above. No number was inferred from a blank.

## Supporting files and reproducibility

- nh2022_candidate_comparison.csv: all 826 input candidate rows, with full input name, printed official name, both votes and parties, and district finding.
- nh2022_scatter_writeins.csv: separate source scatter and named-write-in records, provenance and caveats.
- nh2022_second_read_log.csv: all 60 independently reread districts and selection reasons.
- nh2022_recounts.csv: all completed and incomplete/rescinded legislative recount cases.
- nh2022_source_manifest.csv: official URLs and archived local PDF filenames.
- nh2022_independent_read_evidence.json: first and frozen independent transcriptions, complete district metadata, selected random samples and adjudication evidence.
- nh2022_our_rows.csv: untouched copy of the supplied input.
- sources/: downloaded official PDFs. source_sha256.txt records their file hashes.

The archive contains the requested outputs and the supporting evidence. No input file was edited and no corrected dataset was substituted for the audit.
