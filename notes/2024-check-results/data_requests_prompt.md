# Prompt: official data the build agents couldn't reach

Paste everything below the line into a Claude session that has a working browser (Claude in Chrome or Cowork). Many state election sites block scripts but load fine in a real browser. Items are in priority order, and part A matters for the 2024 paper.

---

I need official election and survey documents for a research paper. For each item below, find the official source, download it, and record what it says. Work in a real browser, because many of these sites block scripted downloads.

**Rules**
- Use only official sources: state election offices, the BLS and IPUMS. If an item points to a secondary source (Ballotpedia, Wikipedia, news), use it only to find the official document, never as the answer. If no official document exists, say so; that is a valid answer.
- Save every file you download into `~/Downloads/ces_data_requests/<item id>/`, keeping the original file name. If a page has no downloadable file, save the page as PDF ("Print → Save as PDF").
- Copy numbers exactly as printed. Don't round, and don't add up anything that the source doesn't print, unless the item asks you to.
- Write `~/Downloads/ces_data_requests/manifest.csv` with these columns: `item_id, status (found / not_published / blocked), value_or_answer, source_url, file_saved, page_or_table, date_on_document, notes`. Use one row per item, or one row per value when an item has several values.
- Don't sign in anywhere, submit forms, or pay for anything. If a site needs a login, mark the item blocked and move on.

## A. Needed for the 2024 analysis

**A1. BLS: CPS household response rate, 2024.**
- The BLS publishes household survey response rates for the Current Population Survey; start from https://www.bls.gov/osmr/response-rates/.
- I need the 2024 figure, defined the same way as the 2006–2022 figures in the same table: the annual CPS household response rate. If the table gives monthly figures, record the annual average only if BLS prints one; otherwise record all 12 months.
- Record the table's exact title and definition.

**A2. Iowa: party labels of 2024 state legislative candidates.**
- Source: the Iowa Secretary of State's official 2024 General Election candidate list (sos.iowa.gov, Elections → Candidates). The PDF or spreadsheet lists each candidate's party or "Nominated by Petition"/"No Party".
- I need the party, exactly as the list prints it, for these 8 candidates:
  - Ossian (Senate District 44);
  - Schnoes (House District 5), Podraza (HD7), Hansen (HD13), Nelson (HD43), Zahren (HD64), Oliver (HD87), Atwood (HD100).
- Also: was Kayla Koether a candidate in House District 63 in the November 5, 2024 general election, and does the certified state canvass (dated around December 2, 2024) list any votes for her?
- Save the full candidate list.

**A3. South Dakota: party of three 2024 state House candidates.**
- Source: the SD Secretary of State's official 2024 General Election candidate list (sdsos.gov, Elections & Voting).
- I need the party for:
  - Campbell (House District 6);
  - Nelson (House District 10);
  - Ness (House District 16).
- The official results booklet prints their party blank, so check the candidate list and any certification document.

**A4. Utah: was Senate District 12 a special election in 2024?**
- Source: the Utah Lieutenant Governor's office (vote.utah.gov), including the 2024 General Election official canvass and any candidate-filing or vacancy notice.
- I need the official document saying whether the November 5, 2024 Senate District 12 race was a special election to fill the rest of a term (Senator Kwan's), and when that term ends.
- Quote the sentence, and give the page.

**A5. Indiana: certified 2024 Governor results.**
- Source: the Indiana Election Division's official certified results for the November 5, 2024 general election (in.gov/sos/elections), the certified statewide canvass, not election-night results.
- I need the vote total for every Governor candidate, including the write-in candidates. Record each write-in candidate by name, especially Stried, who appears with 52 votes in one source and 59 in another.

**A6. West Virginia: official 2024 Governor write-in votes.**
- Source: the WV Secretary of State's official certified 2024 General Election results (sos.wv.gov).
- I need the vote for each named write-in candidate for Governor, and any total for all write-ins.

**A7. North Carolina: final certified results for six 2024 legislative contests.**
- Source: the NC State Board of Elections (ncsbe.gov, er.ncsbe.gov, the certified results and recount results).
- I need final certified candidate votes, after any recount, for:
  - House District 32, House District 105, Senate District 18, Senate District 42. Their recounts were pending at the November 26 certification.
  - House District 85 and Senate District 47. Two sources differ by 2 votes per candidate; I need the final certified numbers.
- Note the date of each document.

**A8. Texas and Oklahoma: an official count of total ballots cast in the November 2024 general election.**
- I already have each state's presidential vote. I need a *ballots cast* total: the number of voters who cast a ballot, which can be higher than the presidential vote. Record it only if the state publishes one.
  - **Texas:** the Secretary of State's official canvass or "Turnout and Voter Registration Figures" (sos.state.tx.us; results.texas-election.com). The figure labelled "Turnout" there equals the presidential vote (11,388,674), so it is not what I need. Look for "Total Ballots Cast" or "Voters".
  - **Oklahoma:** the State Election Board's official results (results.okelections.gov, or the Election Board's certified summary PDF). The results page shows "Statewide turnout 64.42%". I need the ballot count behind that percentage, if one is published, and the registration figure it is divided by.

**A9. Maine: any 2024 legislative candidate nominated by both the Democratic and Republican parties.**
- Source: the Maine Secretary of State's 2024 primary results, including write-in nominations, and the November 2024 candidate list (maine.gov/sos/cec/elec).
- I need a list of every 2024 state House or Senate candidate who was the nominee of both parties on the November ballot, for example by winning the other party's primary as a write-in. If there are none, say so, and say how you checked.

## B. Pre-2024 data gaps (they change the 2006–2022 numbers)

**B1. New Hampshire 2010 State House: five missing counties.**
- Source: the NH Secretary of State's official 2010 General Election results for State Representative (sos.nh.gov, election results archive).
- I need the full candidate-by-district results, with party and votes, for Belknap, Carroll, Cheshire, Coos and Grafton counties. Save the official files as they are.
- Also note any candidate listed with both a Democratic and a Republican designation (e.g. "d/r" or "r,d"), especially Coulombe in Coos District 4.

**B2. Maine 2012 State Senate District 8.**
- Source: Maine Secretary of State, 2012 general election: the sample ballot for Senate District 8, the official candidate list, or a replacement-candidate certificate (maine.gov/sos/cec/elec).
- Question: did any candidate in Senate District 8 appear on the November 2012 ballot as the nominee of both the Democratic and Republican parties? Candidates I know of: Alfond (D), Platts (Green Independent) and Brown (Republican, declared write-in?). Quote what the ballot prints.

**B3. New Hampshire 2020 State House: candidates on both party lines.**
- Source: the NH Secretary of State's 2020 General Election State Representative results and ballot information.
- I need a list of every 2020 State House candidate who appeared on the November ballot as the nominee of both the Democratic and Republican parties, with district and votes. NH labels these with both letters, e.g. "d/r". County returns alone don't prove there were none, so check the statewide candidate list or ballots.

**B4. Missouri and Oklahoma 2010 State Senate: results by district.**
- Source: the MO Secretary of State and the OK State Election Board, official 2010 general election results.
- I need the official State Senate results with the district number on each contest (candidate, party, votes, district).

**B5. Klarner state legislative election returns.**
- Source: Harvard Dataverse, "State Legislative Election Returns, 1967–2022" (Carl Klarner).
- Download the main data file and its codebook.

When you're done, give me a short summary table: item, status, and the key value or answer.
