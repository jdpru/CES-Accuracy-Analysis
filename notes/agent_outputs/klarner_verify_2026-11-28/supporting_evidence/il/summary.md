# Illinois state legislative general election | November 4, 2014

**Finding: the supplied “our” file is the March 18 primary, not a partial November county or jurisdiction extract.** Its 205 House and 26 Senate candidate records reproduce the complete legislative roster and district sums in the Illinois State Board of Elections' `GP2014Cty.txt`. Every supplied district, candidate name (ignoring punctuation and capitalization), party group, and vote count matched. No primary candidate was left over. This establishes the election represented; the attachments do not identify the upstream code, source selection, or processing step that introduced the substitution.

**Klarner matches the November canvass.** All 173 House and 26 Senate candidate records, including named write-ins, match the official votes and D/R/Other groups. This finding is about the supplied Klarner extract, not its candidates’ literal name formatting. House District 46, for example, prints DEB CONROY, whereas Klarner gives “okeefeconroy, deborah.”

## Official sums

**Dual-party nomination:** the Board lists no candidate on both Democratic and Republican lines for the same seat and no combined D/R label in either chamber. Both-D-and-R-nominated candidate counts and votes are **0 House; 0 Senate**. With disjoint categories, House D / R / Other non-write-in / dual D+R / write-in are 1,603,122 / 1,566,984 / 5,611 / 0 / 2,309; Senate 476,373 / 569,414 / 0 / 0 / 0. See `chamber_party_buckets.csv`. This differs from the supplemental contested-district subset below.

All districts include uncontested races. “Both D and R” uses only districts with both major parties **in November**. Other includes named independents plus write-ins. Write-ins are a subset of Other, never added to it again. These are votes for legislative candidates, not statewide turnout or a count of unique voters across chambers.

| Chamber and scope | Districts | Democratic | Republican | Other | Of Other: write-in | D+R | All |
|---|---:|---:|---:|---:|---:|---:|---:|
| House, all | 118 | 1,603,122 | 1,566,984 | 7,920 | 2,309 | 3,170,106 | 3,178,026 |
| House, both D and R | 47 | 719,758 | 723,309 | 119 | 119 | 1,443,067 | 1,443,186 |
| Senate, all | 19 | 476,373 | 569,414 | 0 | 0 | 1,045,787 | 1,045,787 |
| Senate, both D and R | 7 | 234,378 | 207,538 | 0 | 0 | 441,916 | 441,916 |

The House's independent candidate was Keith E. Turner, district 60, 5,611. Seven named House write-ins received 2,309 votes. Ervin Wainwright received **0** in district 67 (printed p. 99 / PDF p. 103). The Board's online district table omits him, but both the printed official canvass and state county file include him. No unnamed scattering line was reported. This is not an assertion that all ballots bearing unqualified write-in names were tabulated.

## Why “ours” is 27–29% of November

| Chamber | Our D | Our R | Our Other | Our total | November total | Our / November | Shortfall |
|---|---:|---:|---:|---:|---:|---:|---:|
| House | 347,329 | 570,209 | 0 | 917,538 | 3,178,026 | 28.8713% | 2,260,488 |
| Senate | 108,984 | 178,484 | 0 | 287,468 | 1,045,787 | 27.4882% | 758,319 |

* **House 10, printed p. 80:** Pamela Reaves-Harris received 21,102 in November and Mark Calonder 3,638. “Ours” instead lists 2,688 and 587, together with four Democrats who do not appear on the November ballot: Antwan D. Hampton 181, Beverly Perteet 310, Derrick Smith 2,375, Eddie Winters 757. Every one is the official primary count.
* **Senate 33, printed p. 70:** Karen McConnaughay's supplied 15,721 equals the official primary district sum, Kane 10,786 plus McHenry 4,935. No primary county is missing. See `primary_diagnosis.csv` for the analogous county components for all 231 matches.
* Across both chambers, 179 nominees appear in both our and the November data, **none with the November vote count**. Ours also includes 52 people not listed for those seats in November (House 50, Senate 2), and omits 20 November candidate records (House 18, Senate 2, including the named write-ins). Removing only the 52 surplus candidates would not fix the totals.

## Sources, checking, and coverage

1. [Illinois State Board of Elections, Official Canvass, November 4, 2014 General Election](https://www.elections.il.gov/Downloads/ElectionOperations/VoteTotals/2014GEOfficialVote.pdf). Senate: printed pp. 67–73, PDF pp. 71–77. House: printed pp. 77–123, PDF pp. 81–127. One-based PDF indices include front matter. The current file and the January 2015 archived download from the Board's former URL have identical SHA-256: `2104c3e5bead3a171e4249b60ab67d55e88553e4acc865049b4488c755eff3e3`.
2. Board [general-election county file](https://www.elections.il.gov/Downloads/ElectionOperations/VoteTotals/GE2014Cty.txt) and current official all-district results ([House](https://www.elections.il.gov/ElectionOperations/ElectionVoteTotals.aspx?ID=9jUH%2fxjsZXo%3d&OfficeType=TPsWaFcg2f%2bZHFrYI%2b6FR0aY47e3tS2y); [Senate](https://www.elections.il.gov/ElectionOperations/ElectionVoteTotals.aspx?ID=9jUH%2fxjsZXo%3d&OfficeType=XmLrbPr2rU0jTLF%2f7%2fJHNA%3d%3d)). Added county votes by office, district and candidate ID; compared against every current Board candidate total and each displayed district total. For Wainwright, the omission from HTML was resolved from the print and county records. Names and full party labels follow the Board's data; where the electronic party field is empty, the write-in file transcribes the printed `W-I` designation. It is not a political affiliation.
3. [Board’s primary county file](https://www.elections.il.gov/Downloads/ElectionOperations/VoteTotals/GP2014Cty.txt). Used **only** to identify the erroneous data, not to supply any November `official_votes`. No federal, judicial, primary, special-date or other-year races enter the November results. Both input files were read only.
4. **Finality:** the authority is the Board's official canvass, cross-checked against its currently posted general-election returns, not an election-night feed. A search for later superseding legislative results, including the closest House races, found no official amendment changing these values. This does **not** certify that no discovery recount took place anywhere; individual court files, objections, and local precinct-level recount paperwork were not exhaustively audited.
5. **Unchecked districts: none among the 137 November races.** House districts 1–118 were checked. Senate districts 3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33, 36, 39, 42, 45, 48, 51, 54, 57 were checked; the 40 other Senate seats had no contest in these November returns and were not coded as zero-vote races. No recount-specific post-canvass certificate was located. This was not an independent count of ballots.

## Output guide

* `candidate_audit.csv`: 192 official non-write-in candidates, one row per candidate/district.
* `write_ins.csv`: seven separately listed official named write-in candidates, including one genuine 0; no duplication in the preceding file.
* `non_general_input_rows.csv`: all 52 primary-only input rows, with no purported November official vote or party label. Empty `our_votes` or `klarner_votes` means no input record, not zero.
* `primary_diagnosis.csv`: the 231 exact primary tuple matches, with county components and their source.
* `statewide.csv`: official, ours, and Klarner by chamber, for all districts and for districts with both D and R in November. Each comparison uses the same district set. Includes both all-vote and D+R denominators.
* `district_totals.csv`: all 137 district totals for official, ours and Klarner; separately flags districts with both major parties.
* `failed_urls.csv`: all URL requests that failed or returned unusable data during this audit, including retries/recovery. Nonofficial pages were used for source discovery only.
