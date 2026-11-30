# Independent second read: E8, E9, E10, E11

I extracted the requested PDFs directly, visually read Minnesota's source page, and saved the 29 lines in independent_rows_before_comparison.csv and the arithmetic in independent_arithmetic.csv before opening groupF/results.csv or its notes. Comparison.csv lists the exact outcome for each row. No first-reader files were changed.

**Agreement: 29 of 29 statewide rows, 11 districts, no discrepancies** in candidate names, party labels as printed in the cited official return, votes, write-in/scattering lines, supplied totals, dates, or regular-election classification. E8, E10 and E11 are complete in their published canvasses. For E9, the state report is complete for the two named lines but omits write-in information. A copy of a county-issued Cherokee document was read, but without an authoritative download for that county the district-wide write-in is not certified here; see below.

## Source basis and comparison to the input
- E8: Minnesota State Canvassing Board certified return, PDF p. 33/printed p. 32; page rendered because OCR loses the R heading. The certificate on PDF p. 1 confirms the November 7, 2006 general. Both candidates plus WRITE-IN** (party header WI) are missing from the input.
- E9: Kansas official statewide summary, p. 2, SD013, and official election notice p. 1 (all 40 State Senators). Both named lines were missing in the input. D/R are prefixes in the official summary; the county reports sometimes use DEM/REP.
- E10: Iowa official canvass, pp. 37, 52, 55, 56 and 60. Each district is missing one named candidate plus its SCATTERING line. In HD63, 11,265 is the correct Scott Raecker count, not 12,599. In HD74, Mark Davitt’s 8,683 is correct but he is Democrat, not Republican.
- E11: Missouri official full returns, pp. 12, 12–13, 27–28 and 30. First-reader assessment confirmed: the two HD163 candidates and a candidate in each of the other three districts are missing. No write-in line in these four complete tables; do not invent a numerical zero. Cover p. 1 identifies November 4, 2014 General and certification December 3.

| Item | District | Sum of published candidates + write-ins | Published TOTAL | Reconciliation |
|---|---:|---|---:|---|
| E8 | 34 | 21,712 + 14,630 + 33 = 36,375 | not printed | No combined total printed |
| E9 | 13 | 12,291 + 15,737 = 28,028 | not printed | Named lines only; write-ins excluded from state PDF |
| E10 | 15 | 9,679 + 3,336 + 16 = 13,031 | 14,010 | 0 over + 979 under = 979 difference; reconciles |
| E10 | 63 | 7,251 + 11,265 + 26 = 18,542 | 19,850 | 3 over + 1305 under = 1308 difference; reconciles |
| E10 | 74 | 8,683 + 8,846 + 18 = 17,547 | 17,551 | 4 over + 0 under = 4 difference; reconciles |
| E10 | 77 | 11,284 + 2,421 + 89 = 13,794 | 17,584 | 8 over + 3782 under = 3790 difference; reconciles |
| E10 | 93 | 8,548 + 2,768 + 23 = 11,339 | 12,879 | 2 over + 1538 under = 1540 difference; reconciles |
| E11 | 47 | 4,746 + 5,007 = 9,753 | 9,753 | 0 difference |
| E11 | 51 | 3,107 + 4,727 + 431 = 8,265 | 8,265 | 0 difference |
| E11 | 149 | 2,770 + 3,802 = 6,572 | 6,572 | 0 difference |
| E11 | 163 | 1,256 + 5,850 = 7,106 | 7,106 | 0 difference |

## Kansas write-in supplement
- [Bourbon County signed official canvass in November commission minutes](https://www.bourboncountyks.org/2016-minutes), section “2016 General Election Results” > State Senator, 13th District: WRITE-IN 9 (7 election day + 2 early + 0 provisional). Grant 1,418 and LaTurner 2,531. Saved Bourbon_minutes.html and Bourbon_excerpt.txt.
- [Crawford County certified Nov. 14](https://www.crawfordcountykansas.org/nov-8-2016-election.html): WRITE-IN 25 (6 advance + 19 election day + 0 provisional); Grant 7,642 and LaTurner 7,309. Saved Crawford_official.html.
- [Labette County, county-hosted abstract archived on Wayback](https://web.archive.org/web/20161223174316id_/http://www.labettecounty.com/egov/documents/1479161371_64336.pdf): PDF p. 1, State Senator 13th District lists Grant 215, LaTurner 279, Write In 2. PDF p. 6 includes signed county canvass certificate. Saved as Labette_official_wayback.pdf; byte-identical to the third-party archival copy. Three counties therefore document **36 write-ins**; not the district total.
- **Cherokee County**: the 94-page county-issued precinct report identified as OFFICIAL and dated November 14, 2016 was available from an OpenElections copy, not currently the original-hosted PDF. I independently inspected all 38 Senate result blocks: Grant 3,016, LaTurner 5,618, WRITE-IN 22; ambiguous OCR zeroes were checked visually in the scanned cells. See Cherokee_precincts_provisional.csv and groupF/KS-Cherokee-writein-crops.png. The [archived county election index](https://web.archive.org/web/20190716105303id_/http://cherokeecountyks.gov/main/elected-offices/county-clerk/voting-elections) lists both official November 8 files; Cherokee_archived_index_targets.txt preserves both original links. No matching copy from the county site or an archive of its original-file URL was located. Both readers agree that **9 + 22 + 25 + 2 = 58**, but this reconstructed count is **not accepted as an official-source-only district row** unless the county document provenance requirement is resolved. No verified district total is printed in the statewide or four county files.
