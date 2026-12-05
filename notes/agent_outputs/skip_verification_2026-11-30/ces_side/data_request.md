# Returns to collect (prompt for a web agent)

Collect official November 4, 2008 (and 2010 where stated) candidate-level general-election results. One CSV row per candidate: state, year, office, district, candidate, party_as_printed, votes, source_url, source_page. Include write-in and scattering lines as separate rows. Read each document twice, independently, and report the agreement rate. Do not use Ballotpedia.

1. **Minnesota 2008 State House, all 134 districts.** Minnesota SoS, 2008 general election state representative results, final after recounts (12B and 16A were recounted).
2. **Oklahoma 2008 State Senate, the 24 regular seats up.** State Election Board 2008 general summary: https://oklahoma.gov/elections/elections-results/election-results/2008-election-results/08gen.html (contested: 5, 7, 15, 17, 21, 27, 31, 33, 37, 41, 43). List any unopposed senator who was not on the ballot.
3. **Arkansas 2008 and 2010, contested State House and State Senate districts only** (28, 1, 39 and 7): archived certified pages, https://web.archive.org/web/20131031152954/http://www.sos.arkansas.gov/electionresults/index.php?ac:show:allcontests=1&elecid=181 and https://web.archive.org/web/20161222120713/http://www.sos.arkansas.gov/electionresults/index.php?ac:show:allcontests=1&elecid=231. Our values to compare are in `State_Legislative_and_Constitutional_Offices_2006_2023.xlsx`.
4. **New York 2024 State Senate:** certified Democratic, Republican and scattering totals by district, to find the one district where our file and the state export differ by 30,000.
