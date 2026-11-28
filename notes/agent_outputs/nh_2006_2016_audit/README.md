# New Hampshire general-election candidate audit

## Scope and input preservation

House: 2008, 2012, 2014, 2016. Senate: 2006, 2008, 2010, 2012, 2014, 2016. The supplied input was read, not edited. An exact copy is under original_input/.

Audited 3,129 supplied rows against 3,193 official ballot-candidate records. 3,004 rows match under the documented normalization rules; 123 have one or more mismatches, including 9 extra duplicates. Two additional rows are named-write-in entries outside the ballot-candidate inventory (Hager classification inferred). Found 75 missing official ballot candidates and 46 wrong-district rows. Issue counts overlap.

## Files

- Ten *_official_candidates.csv files: requested official candidate fields, final selected votes, ordered nominations, affiliation, and source/page notes.
- Ten *_comparison.csv files: every supplied row, with separate name, party, vote, district and own-party results. input_row is 1-based data-row number; physical CSV line is input_row + 1.
- Ten *_missing_candidates.csv, ten *_wrong_district_rows.csv and ten *_extra_input_rows.csv files. Empty outputs retain headers.
- summary_by_year_chamber.csv: counts and votes by exclusive D-only, R-only, Other and D+R categories.
- dual_nominees.csv: D+R nominees and their share of chamber candidate votes. all_multiple_nominations.csv additionally covers Independent/Republican, Undeclared/Republican and Independent/Democratic labels.
- vote_reconciliation.csv: complete arithmetic bridge from input votes to official selected ballot-candidate totals. Every residual is zero.
- all_input_comparisons.csv and all_missing_candidates.csv combine the year/chamber files.
- county_summary.csv; official_records_with_metadata.json; source_notes/; source_documents/; failed_urls.csv; source_file_manifest.csv.
- validate_handoff.mjs validates all output CSVs and the input copy. Run with Node: node validate_handoff.mjs. audit_code/ preserves comparison/build logic and reviewed identity aliases.

## Counting and comparison rules

Votes are candidate votes, NOT turnout or ballots cast. Multi-member House districts allow multiple choices. Seats are counted once per county/district, never once per candidate. Named general-election write-ins and scattering are excluded from ballot-candidate counts and votes; primary write-in winners who became general-election ballot nominees remain included. Known exclusions and blank scattering totals remain in source notes. No zero was invented for a blank total.

D-only, R-only, Other and D+R are mutually exclusive. Every D+R nominee is counted once, separately from D-only and R-only. Other includes minor/independent labels and non-D/R multiple-label combinations. The chamber-vote denominator excludes named write-ins and scattering. Nomination order is retained; party_code in the metadata preserves source abbreviation/punctuation.

Surname-only names, initials, surname-first ordering, line-wrap hyphens, spacing and punctuation are accepted when identity is unique. Reviewed malformed names and appended party codes are flagged. Documented source spelling conflicts are noted rather than hidden; some full names retain apparent printed typos. No input value is used as official evidence. Cross-district matches are searched within the same year/chamber; source-confirmed candidate identities determine the correct county/district. Duplicate rows are explicitly flagged, not counted as additional official candidates.

The column registered_party reports documented party/caucus affiliation for multiple nominees, not a private voter-registration lookup. Unknown affiliation is blank. Nomination alone is not treated as evidence of personal party. All 13 D+R candidate-election records have separately documented own affiliation.

## Results by year and chamber

### 2006 State Senate
- 24 districts; 24 seats; 46 ballot candidates; 392,951 selected candidate votes.
- D-only: 22 candidates / 197,783 votes. R-only: 22 / 167,874. Other: 0 / 0. D+R: 2 / 27,294 (6.945904% of chamber candidate votes).
- Input: 46 rows; missing official candidates 0; wrong-district rows 0; duplicates 0; nonballot extras 0.

### 2008 State House
- 103 districts; 400 seats; 731 ballot candidates; 2,714,432 selected candidate votes.
- D-only: 375 candidates / 1,376,430 votes. R-only: 342 / 1,309,198. Other: 11 / 15,035. D+R: 3 / 13,769 (0.507252% of chamber candidate votes).
- Input: 728 rows; missing official candidates 6; wrong-district rows 27; duplicates 1; nonballot extras 2.

### 2008 State Senate
- 24 districts; 24 seats; 49 ballot candidates; 639,313 selected candidate votes.
- D-only: 24 candidates / 330,098 votes. R-only: 24 / 306,525. Other: 1 / 2,690. D+R: 0 / 0 (0.000000% of chamber candidate votes).
- Input: 49 rows; missing official candidates 0; wrong-district rows 0; duplicates 0; nonballot extras 0.

### 2010 State Senate
- 24 districts; 24 seats; 48 ballot candidates; 438,227 selected candidate votes.
- D-only: 24 candidates / 186,093 votes. R-only: 24 / 252,134. Other: 0 / 0. D+R: 0 / 0 (0.000000% of chamber candidate votes).
- Input: 48 rows; missing official candidates 0; wrong-district rows 0; duplicates 0; nonballot extras 0.

### 2012 State House
- 204 districts; 400 seats; 739 ballot candidates; 2,125,588 selected candidate votes.
- D-only: 362 candidates / 1,032,245 votes. R-only: 362 / 1,074,249. Other: 14 / 12,927. D+R: 1 / 6,167 (0.290131% of chamber candidate votes).
- Input: 737 rows; missing official candidates 10; wrong-district rows 11; duplicates 8; nonballot extras 0.

### 2012 State Senate
- 24 districts; 24 seats; 50 ballot candidates; 643,235 selected candidate votes.
- D-only: 23 candidates / 325,063 votes. R-only: 24 / 312,407. Other: 3 / 5,765. D+R: 0 / 0 (0.000000% of chamber candidate votes).
- Input: 50 rows; missing official candidates 0; wrong-district rows 0; duplicates 0; nonballot extras 0.

### 2014 State House
- 204 districts; 400 seats; 721 ballot candidates; 1,557,875 selected candidate votes.
- D-only: 350 candidates / 667,115 votes. R-only: 360 / 869,241. Other: 8 / 11,666. D+R: 3 / 9,853 (0.632464% of chamber candidate votes).
- Input: 662 rows; missing official candidates 59; wrong-district rows 8; duplicates 0; nonballot extras 0.

### 2014 State Senate
- 24 districts; 24 seats; 46 ballot candidates; 464,494 selected candidate votes.
- D-only: 23 candidates / 215,070 votes. R-only: 22 / 230,950. Other: 0 / 0. D+R: 1 / 18,474 (3.977231% of chamber candidate votes).
- Input: 46 rows; missing official candidates 0; wrong-district rows 0; duplicates 0; nonballot extras 0.

### 2016 State House
- 204 districts; 400 seats; 715 ballot candidates; 2,189,224 selected candidate votes.
- D-only: 364 candidates / 1,006,845 votes. R-only: 344 / 1,154,813. Other: 4 / 11,442. D+R: 3 / 16,124 (0.736517% of chamber candidate votes).
- Input: 715 rows; missing official candidates 0; wrong-district rows 0; duplicates 0; nonballot extras 0.

### 2016 State Senate
- 24 districts; 24 seats; 48 ballot candidates; 688,526 selected candidate votes.
- D-only: 24 candidates / 342,052 votes. R-only: 24 / 346,474. Other: 0 / 0. D+R: 0 / 0 (0.000000% of chamber candidate votes).
- Input: 48 rows; missing official candidates 0; wrong-district rows 0; duplicates 0; nonballot extras 0.

## 2014 House reconciliation and unresolved source conflict

The selected ballot-candidate total is **1,557,875**, compared with 1,441,502 in the supplied file. The audit finds 59 missing ballot candidates. The input-to-official arithmetic is fully reconciled in vote_reconciliation.csv.

The separately reported 1,559,968 figure is NOT reproduced by the inspected sources. Adding 1,620 published scattering votes and 456 named write-in votes to the selected candidate total produces **1,559,951**, leaving an unexplained **17-vote difference**. These exclusions are not mixed into the ballot-candidate total.

Timothy J. Smith, Hillsborough 17: the official county PDF and workbook explicit RECOUNT total and Manual general summary say **1,178**; the Manual recount appendix printed p.454 says **1,188**, visually confirmed. The primary county recount value 1,178 is selected, with the conflict unresolved. Selecting the appendix value would add 10 votes and leave a 7-vote difference to 1,559,968. It would not eliminate the discrepancy. Renny Cushing’s BLC total of 3,030 is incorporated rather than the Manual summary’s 3,029.

## Other material findings

- 2008 House: six missing ballot candidates, 27 wrong-district rows, one duplicated Beck/Recount pair, and two nonballot rows.
- 2012 House: ten missing candidates and eight duplicated Strafford 22–25 rows mislabeled Sullivan; 11 wrong-district rows in all.
- 2014 House: 59 missing candidates and eight wrong-district rows.
- 2016 House: all 715 ballot candidates are present. John Joseph Carr, Hillsborough 26, has 1,890 official votes versus input 1,895, explaining the five-vote difference.
- 2006 Senate: the input simplified parties for dual nominees Letourneau and Estabrook are reversed relative to documented Republican and Democratic affiliations. 2014 Senate David Pierce is Democratic, not Independent.
- Official sources can contain errors: 2008 Senate Steve Spratt is 12,330 in SOS returns versus 12,300 in the Manual; SOS is used. House Headd 2008 and Rosano 2012 nomination typos are adjudicated with corroborating official primary and Manual general evidence. All variants remain documented.

## Explicit limitations / [blocked] details

- [blocked] The reported 2014 House all-vote figure 1,559,968 remains unreconciled by 17 votes under the selected county recount totals; the Smith 10-vote source conflict remains unresolved.
- [blocked] Contemporaneous personal affiliation could not be established for Kevin Roll and Laura Stiller Ward (2008), or Joseph Lachance and Richard P. Madigan (2012). Their ordered non-D/R multiple-nomination labels are preserved. See additional-own-party-evidence.json.
- Some scattering totals are blank or arithmetically inconsistent. The package does not claim a certified statewide all-vote total where sources omit figures. Candidate totals are independently selected from the official candidate columns/rows.
- No 2017 Manual was located. Complete official 2016 county/Senate results and official nominee lists supplied votes and full names instead. NHPR’s 2016 identity compilation contains demonstrably incorrect person joins and was not used as final name authority.
- Final published recount rows/columns are used and compared with Manual recount appendices where available. The package documents inspected BLC evidence; it does not claim that a complete independent BLC decision collection was recovered for every year.

## Provenance and reproducibility

All 50 Senate 2012 totals are additionally cross-checked against original SOS returns. For Senate 2014, five candidates in Districts 9–11 are cross-checked to the original SOS workbook; the remaining 41 use the official following-session Manual after documented original-file retrieval failures.

Primary sources are NH Secretary of State county/Senate returns, including preserved Wayback copies. Subsequent official Manuals supply full names and recount cross-checks. Official 2016 nominee lists supply full names. Third-party biography/affiliation evidence is clearly separated from official vote authority. Per-record source URLs/pages and complete source notes retain disagreements and failed URLs. Identical downloaded documents are stored once; source_file_manifest.csv maps original local files to their deduplicated archive path. SHA256SUMS.txt covers all delivered files except itself.

Generated for historical published-election research. No electoral system or voter-registration database was accessed.
