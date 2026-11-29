# Official-source verification

## Files and coverage
- **verify_pending.csv:** all 10 pending rows.
- **verify_chambers.csv:** 224 evidence rows covering all 18 discrepant chamber/year entries, including all 30 Arizona district nominee totals and their candidates.
- **verify_spot_check.csv:** all 77 sample rows, in input order (57 retained/corrected, 20 removed).
- **verify_removed_flags.csv:** 19 problem/scope flags after reviewing all 127 removals. The other 108 removals were supported; omitted as requested.
- **wa_2020_labels.csv:** both exact labels, including their different punctuation.

Inputs were not edited; SHA-256 hashes were checked unchanged. This is an evidence audit, not a patch to your election data. Source publication/page and qualifications are in each row.

## Main findings
- Arizona2016: **2,199,388 nominee votes**, D995,357/R1,183,722/Other20,309. The proposed2,148,270 is wrong.
- Montana2008: **452,186 final**, versus452,185 before recounts. The proposed449,619 is wrong; the HD84 column-shift arithmetic reproduces its discrepancies.
- Missouri2016: Tim Wells, Independent, SD31 **11,798** explains the Other deficit. SD4 is a separately certified November8 **special**. Regular-only nominee total1,280,287; including that special yields1,361,280. Do not silently combine them.
- Massachusetts2006: Raimundo Delgado is an official Unenrolled nominee with **8,104**.
- Definite removal problems: Mario E. Magaña, OR2006 SD8 **18,767**, and Lee **Weidner**, SD2006 SD26 **3,004** (input misspells Widner). A removed record could have a replacement in your full file; that file was not supplied.
- Other removal flags: one official November write-in (Blanchard14, correctly excluded from nominee totals) and16 Oklahoma unopposed elected nominees with **no November vote count**. Do not restore their old-year votes.
- Stransky's4,901 is correct, but her input district is blank; it must be **Idaho2A**.
- Named write-ins explain ID2020+1,111, KY2020+268, MA2020+467, MT2020+6 and ME2016+27. These are reported separately in the CSVs.

## Reading conventions
- **Do not sum every row of verify_chambers.csv.** It contains candidates, district/chamber subtotals, and separate write-in/scattering evidence.
- Verdicts assess **value_checked**, not necessarily whether official_votes itself is wrong. correct supports the checked claim; wrong rejects it; source_conflict identifies a documented publication, definition, party-classification, or scope conflict; not_found means the requested fact was not verified.
- Blank official_votes means unavailable/not applicable, **not zero**. Original and final figures are in note; print-page and PDF-page distinctions are retained where available.
- **Alaska2022:** official raw first-choice SOVC and explicit RCV Round1 are different measures. official_votes uses **explicit RCV Round1**, honoring “FIRST-ROUND”; notes also give all raw first-choice originals and recount figures. All six proposed pending numbers are correct raw first-choice recount totals, while Klarner matches the earlier raw totals; neither is the explicit RCV Round1 figure. The reports are not erroneous merely because their measures differ. Do not mix conventions across years or districts. House nominee totals are239,686 raw first-choice versus240,064 using published Round1 in the seven RCV-tabulated districts and first-choice counts elsewhere.
- Same-day special/unexpired-term contests are identified rather than silently treated as regular. Wills, WV2010 SD10, is an official November2 **unexpired-term** result.
- Official publications were inspected directly or, where blocked, through search-indexed official-document text. Original official-publication scans hosted by state libraries, universities, or archival mirrors are distinguished from third-party compiled results.

## Unresolved / publication qualifications
- **[blocked] Exact user-row attribution:** the full current candidate file was not attached. This prevents proving the particular rows behind WY2012−27, SD2006's aggregate discrepancy, Utah2006's remaining1D difference, and NH2014's offsetting3D/3R residual. Verified official figures and arithmetic are supplied, not invented current-file entries.
- **[blocked] Alaska2022+466:** no official named Naneng466 tally was found. HD38 officially reports aggregate write-ins468; it cannot be assigned to one person. The suggested466 explanation remains unproven.
- **South Dakota2006:** signed recount evidence gives final chamber304,939, not proposer304,942 or ours304,987. The state summary repeats final SD3 values in both blocks; county originals establish the actual change.
- **New Hampshire2014:** three verified dual nominees total9,853, exactly the combined D/R excess. Their printed grouping is6,958 D-leading/2,895 R-leading, not6,961/2,892; the3-vote residual is unresolved. Full chamber total1,557,875 was not independently resummed.
- **[blocked] Colorado2010 SD16 correction history:** final abstract30,933/30,248 is verified; the specific county amendment date/instrument was not found. The abstract explicitly corrects earlier county/SOS miscalculations. Klarner's lower figures were not independently established as original certified figures.
- **Maine2014 SD25:** the Senate adopted the committee determination10,916/10,906;9 disputed ballots remained unallocated in its report. Do not distribute them. Manchester's November recount10,927 lost21 double-counted ballots in the legislative review.
- **Utah2006:** verified nominee total539,392 resolves conflicting printed totals using official county counts (Watson2,246, Richards226). No standalone chronological errata/recount instrument was found. These are publication discrepancies, not established changes in certified votes. Separate named write-ins are not a complete statewide scattering total.
- **Arkansas2006:** exact51 write-in and4,715 Republican-nomination issues are verified, but the full chamber total was not independently resummed.
- **[blocked] Source access:** Arizona's canvass and Iowa2008 Kerr were read as indexed official-document text after direct downloads failed. Complete PDF visual reinspection was unavailable; do not represent it as performed.
- **[blocked] Provenance of removed Julie Bauermeister3,474:** not located; official SD26 names Julie Bartling4,374 and Lee Weidner3,004. The removed Bauermeister row is not the official November nominee row.

## Every failed URL
Failures include HTTP errors, empty/unreadable extraction, wrong content types, and recovered browser challenges. Successful alternate routes are noted. URLs merely supplied but never attempted are not called failures. Local decoding/rendering errors are not URL failures.

- <https://www.elections.alaska.gov/results/22GENR/>
  HTTP 403 Forbidden (webfetch); recovered via official election detail page
- <https://elections.alaska.gov/results/22GENR/15_recount_rcv.txt>
  Webfetch returned UTF-16 text with embedded NULs; readable corresponding PDF used successfully (not an HTTP failure).
- <https://elections.alaska.gov/results/22GENR/E_recount_rcv.txt>
  Webfetch returned UTF-16 text with embedded NULs; readable corresponding PDF used successfully (not an HTTP failure).
- <https://apps.azsos.gov/election/2016/General/Official%20Signed%20State%20Canvass.pdf>
  403 for direct fetch and curl; webfetch empty. Official indexed text retrieved successfully via websearch.
- <https://azmemory.azlibrary.gov/assets/displaypdf/102723>
  403 direct fetch; webfetch empty.
- <https://www.sos.wa.gov/elections/data-research/2020-general-election-summary>
  Page not found (soft 404).
- <https://sos.iowa.gov/elections/pdf/2008/OfficialCanvass2008General.pdf>
  Error: HTTP 403 webfetch returned no readable content; curl also HTTP 403 (same URL as prior fetch failure)
- <https://sos.iowa.gov/elections/pdf/2008/officialcanvass2008general.pdf>
  Error: HTTP 403
- <http://results.enr.clarityelections.com/AR/74831/Web02-state.203322/#/c/C_4>
  Navigation timed out; resulting page HTTPS returned 403 Forbidden nginx
- <https://results.enr.clarityelections.com/AR/74831/Web02-state.203322/>
  403 Forbidden nginx
- <https://www.elections.il.gov/electionoperations/DownloadVoteTotals.aspx>
  webfetch returned empty content; browser succeeded and downloadable tables were read
- <https://sos.wyo.gov/Elections/Docs/2012/2012GeneralResults.aspx>
  webfetch returned empty body; browser succeeded and official PDF retrieved
- <https://sdsos.gov/elections-voting/election-resources/election-history/2006_general_election_legislature_official_returns.aspx>
  Official site Error: Page not found
- <https://electiondatabase.nhpr.org/document/693?page=242>
  Initial direct fetch expected PDF but returned HTML viewer; recovered by inspecting embedded official-PDF URL.
- <https://electiondatabase.nhpr.org/data/serve_file_pages_for_item/49380/Election>
  HTTP404; legacy source endpoint unavailable; recovered actual manual through new viewer embedded PDF.
- <https://www.sos.nh.gov/elections>
  HTTP403 Forbidden via webfetch.
- <https://nh.electionstats.com/data/serve_file_pages_for_item/48734/Election>
  Old domain redirects to ElectionStats site-not-found; webfetch also encountered closed/untracked browser tab.
- <https://scholars.unh.edu/cgi/viewcontent.cgi?article=1063&context=court>
  Direct PDF fetch HTTP403; webfetch returned no readable content. Repository catalog accessible; recovered same official publication from NHPR/Civera mirror.
- <http://sos.nh.gov/2014GenResults.aspx>
  HTTP503 Service Unavailable.
- <http://www.daviscountyutah.gov/clerk/election/election-results-group/historical-results>
  webfetch aborted; recovered through browser HTTPS and official linked report
- <https://www.nvsos.gov/SOSelectionPages/results/2008StateWideGeneral/ElectionSummary.aspx>
  Direct fetch returned Incapsula challenge instead of results; browser retry succeeded
- <https://www.nvsos.gov/SOSelectionPages/results/2008StateWideGeneral/Clark.aspx>
  Direct fetch returned Incapsula challenge instead of results; browser retry succeeded
- <https://www.nvsos.gov/SOSelectionPages/results/2016StateWideGeneral/ElectionSummary.aspx>
  Direct fetch returned Incapsula challenge instead of results; browser retry succeeded
