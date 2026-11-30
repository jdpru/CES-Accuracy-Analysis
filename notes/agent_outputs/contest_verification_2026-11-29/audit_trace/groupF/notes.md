# Group F: E8, E9, E10, E11 | first read

29 state-published result lines in 11 regular November general elections. The five Iowa SCATTERING totals and the Minnesota WRITE-IN** line are included. No write-in line or contest total was generated merely because the official source omitted one. Parties are transcribed from each state’s cited result, not normalized into shared categories; where the result uses abbreviations the supporting expansions are listed below. These are returns labels, not a separate inspection of ballot images. No fusion lines in these contests. Independent review not performed by this first reader; all second_read_agrees cells intentionally blank.

## E8: Minnesota Senate 34, November 7, 2006

Source: Minnesota State Canvassing Board certificate, document 0701430, dated November 21, 2006. [Archived state scan](https://web.archive.org/web/20250318233302id_/https://officialdocuments.sos.mn.gov/Files/GetDocument/78135), **printed page 32 / PDF page 33**. Local original: MN-canvass.pdf. The scan visibly labels the columns R, DFL, WI (the OCR omits R); see MN-SD34-page33.png. The official [archived results table](https://web.archive.org/web/20240918045057id_/https://electionresults.sos.mn.gov/Results/Index?ersElectionId=55&scenario=StateSenate) expands these to Republican, Democratic-Farmer-Labor, and Write-In. Its candidate totals match, including the 33 write-ins, even though the web display is labelled unofficial. MN-SD34-certified.txt and MN-SD34-web.txt preserve the readings. [Official record](https://officialdocuments.sos.mn.gov/Document/Details/85881).

District totals: Ortman 21,712 = 21,053 + 0 + 659; Helmer 14,630 = 14,134 + 0 + 496; WRITE-IN** 33 = 31 + 0 + 2 (counties: Carver, Hennepin, Scott). Their sum is 36,375, **calculated, not printed**. No assessment against a printed combined total.

## E9: Kansas Senate 13, November 8, 2016

[State official vote totals](https://www.sos.ks.gov/elections/16elec/2016_General_Election_Official_Results.pdf), p. 2, Kansas Senate 013; KS.pdf and KS-pages.txt. The state prefixes candidate names with D- or R-. The [state Senate precinct workbook](https://sos.ks.gov/elections/16elec/2016_General_Election_Kansas_Senate_Precinct_Level_Results.xlsx) expands them to Democratic and Republican. Its 276 district-13 candidate/precinct records (KS-SD13-precincts.csv) independently sum to Grant 12,291 and LaTurner 15,737. County subtotals (Grant/LaTurner) are Bourbon 1,418/2,531; Cherokee 3,016/5,618; Crawford 7,642/7,309; Labette 215/279. Named candidate sum 28,028, **calculated, not printed**. The [2016 state election notice](https://www.sos.ks.gov/elections/16elec/2016%20Election%20Information.pdf) lists November 8 and all 40 state senators.

**Write-in limitation: not_found for district-wide official-host total.** The state summary and precinct file do not supply a write-in row. Three official county sources cover only part of the district: [Crawford County certified returns](https://www.crawfordcountykansas.org/nov-8-2016-election.html) report 25 (6 advance, 19 election day, 0 provisional); [Bourbon County commission minutes](https://www.bourboncountyks.org/2016-minutes/), November 14 canvass, report 9 (7 election day, 2 early, 0 provisional). [Labette County abstract, p. 1](https://web.archive.org/web/20161223174316id_/http://www.labettecounty.com/egov/documents/1479161371_64336.pdf) reports 2. Partial subtotal 36, **not a district total**. See KS-Crawford-SD13.txt and KS-Bourbon-SD13.txt.

**Discovery leads excluded from results.csv:** The [archived Cherokee county index](https://web.archive.org/web/20190716105303id_/http://cherokeecountyks.gov/main/elected-offices/county-clerk/voting-elections) names the November 8 official precinct and summary reports. Its download no longer serves the PDF, and the exact download URL had no archived capture. The county-issued 94-page official precinct report was read from a nongovernmental OpenElections mirror (KS-Cherokee-official-precinct-report.pdf). All 38 distinct precinct rows are preserved in KS-Cherokee-SD13-precinct-blocks.txt; the PDF crops in KS-Cherokee-writein-crops.png resolve zeros mistranscribed by OCR. They sum to 22 write-ins. The Labette file, also preserved on the nongovernmental host and now matched byte-for-byte to the archived official county PDF (KS-Labette-county-abstract.pdf), printed page 1 of 6, lists LaTurner 279, Grant 215, Write In 2. [Cherokee scan](https://raw.githubusercontent.com/openelections/openelections-sources-ks/master/Cherokee/2016%20Cherokee%2C%20KS%20precinct-level%20election%20results.pdf); [Labette scan](https://raw.githubusercontent.com/openelections/openelections-sources-ks/master/Labette/2016%20Labette%2C%20KS%20precinct-level%20election%20results.pdf). **Provisional only: 9 + 25 + 22 + 2 = 58**, withheld from official-only result CSV because the Cherokee PDF has not been matched to a working official-host original or an archive capture of such an original.

## E10: Iowa House, November 4, 2008

[State of Iowa Official Canvass Summary, official original](https://sos.iowa.gov/elections/pdf/2008/OfficialCanvass2008General.pdf) / [archived PDF](https://web.archive.org/web/20240523085606id_/https://sos.iowa.gov/elections/pdf/2008/OfficialCanvass2008General.pdf). IA.pdf and IA-pages.txt. Exact party text includes **Democrat** and **Nominated By Petition**. The heading SCATTERING is a write-in category, with no party printed. Exclude OVER VOTES and UNDER VOTES from candidate lines; include them when reconciling the canvass’s printed TOTAL. For each row, raw gap = TOTAL minus valid vote lines (two named candidates plus SCATTERING).

| HD | printed/PDF page | Named + scattering | Over | Under | Printed TOTAL | Raw gap | Unexplained gap |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 15 | 37 | 13031 | 0 | 979 | 14010 | 979 | 0 |
| 63 | 52 | 18542 | 3 | 1305 | 19850 | 1308 | 0 |
| 74 | 55 | 17547 | 4 | 0 | 17551 | 4 | 0 |
| 77 | 56 | 13794 | 8 | 3782 | 17584 | 3790 | 0 |
| 93 | 60 | 11339 | 2 | 1538 | 12879 | 1540 | 0 |

## E11: Missouri House, November 4, 2014

[Missouri Official Election Returns](https://www.sos.mo.gov/CMSImages/ElectionResultsStatistics/2014GeneralElection.pdf), as announced December 3, 2014 by the Board of State Canvassers. MO.pdf and MO-pages.txt. The heading Total Votes is a valid-vote total. No write-in lines printed in any of the four contests; absence is not an explicit zero.

| HD | Printed/PDF pages | Sum of published candidates | Printed Total Votes | Difference |
|---:|:---|:---|---:|---:|
| 47 | p. 12 | 4746 + 5007 | 9753 | 0 |
| 51 | pp. 12-13 | 3107 + 4727 + 431 | 8265 | 0 |
| 149 | pp. 27-28 | 2770 + 3802 | 6572 | 0 |
| 163 | p. 30 | 1256 + 5850 | 7106 | 0 |

The HD51 table continues from page 12 to 13; HD149's total carries from page 27 to 28.
