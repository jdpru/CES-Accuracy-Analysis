# S5 resolved: Utah State Senate 28, 2012-11-06

The three counties account for **165 generic write-ins**. The state workbook prints **33,967 named votes**; it has no SD28 generic write-in column. **34,132** is the calculated sum including generic marks, not a printed statewide contest total. No missing number was substituted with zero.

|County|Geoffrey L. Chesnut|Evan J. Vickers|Generic write-ins|Printed county SD28 total|Difference|
|---|---:|---:|---:|---:|---:|
|Beaver|357|1,972|11|2,340|0|
|Iron|2,600|13,611|114|16,325|0|
|Washington|2,937|12,490|40|15,467|0|
|District (calculated)|5,894|28,073|165|34,132 (sum)|0|

**Beaver.** [County Statement of Votes Cast](https://beaver.utah.gov/DocumentCenter/View/1476/GEMS-SOVC-REPORT), printed p. 32 of 54. Read the bottom jurisdiction-wide Total line, not the preceding precinct total: “Write-In Votes” 11. Original `Beaver-2012-SOVC.pdf`, layout excerpt `Beaver-p32.txt`, image `Beaver-page/page_032.png`.

**Iron.** [Archived original official county HTML](https://web.archive.org/web/20130117160512id_/http://www.ironcounty.net/departments/Clerk/elec2012/results.htm), `iron-archive.html`. November 20, 2012, 11:35:08 county “OFFICIAL RESULTS”; “STATE SENATE D28”, 55 of 55 precincts: Write-in Votes 114. `Iron-official-extract.txt`. The county-issued scanned Election Summary Report, PDF p. 1 lower right, separately reproduces the same figures, and a separate signed canvass certificate is preserved; these were located in the OpenElections source-document collection and are corroborating copies only. No result here depends on a third-party tabulation.

**Washington.** [Archived county results landing page](https://web.archive.org/web/20130314144346id_/http://www.washco.utah.gov/clerk/2012/11/results.php), preserved as `wash-march2013.html`, links the [certified November county workbook](https://web.archive.org/web/20130314145001id_/http://www.washco.utah.gov/clerk/pdf/2012election/201211%20Municipal%20General%20Election%20Results.xls). The filename says Municipal, but the **workbook title says Washington County, Utah, Regular General Election, November 6, 2012** and has complete federal and state elections as well as local contests. Original `Washington-201211-certified.xls`; `Washington-cell-extract.tsv` contains exact coordinates independently extracted from the original BIFF workbook. On `Summary`, ED8 is “State Senate 28”, EH9 is “Write-In”; rows 11–15 in that column show Polling 20, Early 2, Absentee 18, Paper at Polls 0, Provisional 0. Row 17 gives total votes EC17=15,467; ED17=2,937; EF17=12,490; EH17=40. Its two candidate counts also agree with the state's final Washington counts. A separately preserved mirror of a raw precinct export agrees (jurisdiction `999999`, office `301200`, “Election Total”, lines 69195–69212). The `30` in its label `Write-in 30` is not its number of votes.

**Why Washington's inline HTML is rejected:** the November 13 capture expressly says certified results are still to come. Its 2,675 / 11,329 / 37 table survived unchanged in subsequent copies, even after the updated landing page described results as certified and added the actual downloadable final workbook. Only the attachment agrees with both named state canvass tallies. Do not use 37 or combine it with the final candidate counts.

**State cross-check.** [Utah statewide General Canvass](https://vote.utah.gov/wp-content/uploads/2023/09/2012-General-Canvass-Report.xls), original `Utah-2012-General-Canvass.xls`. Multi-County Senate columns T:U, county rows 3/13/29 and total row 32, with row 33 OFFICE SUM. Named totals 5,894+28,073=33,967. Districtwide generic 11+114+40=165; all-line district sum 33,967+165=34,132 also equals the three printed county totals. The named-only state total is not a discrepancy.

**Independent verification.** Both primary `iaKnp0TY49AEyTYD` and second reader `aB1DlZOXrGtiuxcX` reported independent reads of the original certified Washington workbook (same candidate, generic and total cells) and agreement on the three-county write-in total. See `tried-urls.csv` for retrievals and `SHA256SUMS.txt` for the four reporting originals; other saved pages are search evidence only.
