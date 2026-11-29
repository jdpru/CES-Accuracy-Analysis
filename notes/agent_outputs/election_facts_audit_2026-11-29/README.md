# Official election-facts audit

## Findings

1. Connecticut, November 8, 2016, State House District 3: Minnie Gonzalez was the only ballot candidate, Democratic Party, 4,454 votes. No District 3 write-in votes were credited in the separate write-in canvass.
2. South Dakota, November 7, 2006, State Senate: District 8 Dan Sutton (D) 5,456 and John Toates (R) 4,035, total 9,491. Toates's supplied 4,065 is 30 too high. District 30 Catherine Ratliff (D) 4,356 and Jim Lintz (R) 6,924, total 11,280. Lintz's supplied 6,942 is 18 too high. Neither district separately prints a write-in count; the named candidates exhaust the printed district totals.
3. New Hampshire, November 3, 2020, State House: no d/r or r/d labels appeared among 781 ballot nominees across all 204 districts in the ten official county worksheets. The requested printed-label list is empty, so individual affiliation evidence is not applicable. This is NOT independent proof that nobody received two nominations in the primary/acceptance process. The combined vote share under the user's printed-results criterion is 0%.

## Contents and interpretation

- election_facts_audit.csv: the requested 13-column CSV, with 13 data rows.
- README.md: findings, methodology, source qualifications, and every failed URL.
- Bracketed CSV entries are calculated summaries, not candidates. Blank counts mean not separately reported.
- November general elections only. The original research did not edit files; these handoff files were created at the user's subsequent request.
- Official sources only were used to establish findings. Source URLs and page/cell references are in the CSV. The source documents themselves are not bundled.

## Final-count and source qualifications

Connecticut: the November 2 nominee roster, p.7, independently confirms Gonzalez was alone:
https://portal.ct.gov/-/media/sots/ElectionServices/lists/List_of_Candidates/CANDIDIATELISTASOFNOV2pdf.pdf?la=en#page=7
The House canvass certification is dated November 30, 2016 (Statement of Vote printed p.256 / PDF p.260). The declaration naming Gonzalez is printed p.254 / PDF p.258. The tally is printed p.90 / PDF p.94; write-in canvass printed p.240 / PDF p.244.

South Dakota: the official returns book incorporates recounts, explicitly identifying Senate Districts 3 (PDF p.25) and 12 (PDF p.27). Neither District 8 nor 30 has a recount entry. A separate signed certification date for these counts was not verified. District 30 is on PDF p.24, and District 8 on PDF p.25; these are physical PDF page numbers, not district order.
Official returns index:
https://sdsos.gov/elections-voting/election-resources/election-history/official-election-returns.aspx
The November 30, 2006 official winners roster confirms Sutton and Lintz as winners but does not supply counts:
https://sdsos.gov/elections-voting/election-resources/election-history/2006/2006_general_election_official_winners_list.aspx

New Hampshire: all ten county House workbooks linked from the official 2020 general-election index were inspected. Recount figures replace original counts, rather than being added to them. The ballot-candidate denominator is 2,686,881; named write-ins are R. Burke 117 (Belknap 4) and Rick Devoid 296 (Merrimack 8), yielding 2,687,294 votes for all named candidates. Unnamed Scatter is excluded from both denominators; including it would not change the zero-percent share. The denominator is a calculation from official returns, not a separately published statewide certified total. Only the 2020 county-results sheet was counted in Rockingham, not its auxiliary 'dist 2' sheet.
Independent official PDF cross-checks:
https://www.sos.nh.gov/sites/g/files/ehbemt561/files/documents/2020%20GE%20Election%20Tallies/2020-ge-house-coos.pdf#page=2
Coos 6 prints 'Hatch, d', 1,307 votes.
https://www.sos.nh.gov/sites/g/files/ehbemt561/files/documents/2020%20GE%20Election%20Tallies/2020-ge-house-rockingham.pdf#page=3
Rockingham 25 prints 'Pantelakos, d', 2,111; Rockingham 27 'Somssich, d', 1,696; Rockingham 29 'Meuse, d', 2,035. Republican candidate cells are blank.
https://files.portsmouthnh.gov/files/cityclerk/genel110320.pdf#page=1
The City of Portsmouth's November return independently prints these three as (D), with the same counts.

## Every failed URL or retrieval

Recovered failures are included. Redirect destinations are listed separately.

1. Partial PDF response; recovered:
https://portal.ct.gov/-/media/sots/electionservices/statementofvote_pdfs/2016statementofvotepdf.pdf?rev=05bd4d31e3284e2a8d485a77762891e6
2. HTTP 403; recovered through browser:
https://www.sos.nh.gov/elections/2020-election-results/2020-general-election-results
3. HTTP 403 through two non-browser readers; recovered through browser fetch:
https://www.sos.nh.gov/sites/g/files/ehbemt561/files/inline-documents/sonh/2020-ge-house-belknap.xls
4. Redirected to a Page not found page:
https://sdsos.gov/Division%20of%20Elections/Historical/election-history-search.aspx
5. Error-page destination, despite HTTP 200:
https://sdsos.gov/404.aspx?aspxerrorpath=/Division%20of%20Elections/Historical/election-history-search.aspx
6. HTTP 403; recovered through browser fetch:
https://www.sos.nh.gov/sites/g/files/ehbemt561/files/documents/2020%20GE%20Election%20Tallies/2020-ge-house-coos.pdf
7. HTTP 403; recovered through browser redirect:
https://sos.nh.gov/elections/elections/election-results/2020-election-results/2020-general-election-results
8. HTTP 503:
https://sos.nh.gov/media/l4odlvyb/general-election-winners.pdf
9. HTTP 403:
https://www.rochesternh.gov/city-of-rochester-nh/news/sample-ballots-available-online-clerk%E2%80%99s-office
10. Redirected to a missing PDF:
https://www.rochesternh.net/sites/g/files/vyhlif1131/f/pages/skm_c754e20092818070.pdf
11. HTTP 404 destination:
https://www.rochesternh.gov/sites/g/files/vyhlif1131/f/pages/skm_c754e20092818070.pdf
