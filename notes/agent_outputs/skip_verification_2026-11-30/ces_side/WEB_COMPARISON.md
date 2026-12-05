# Web check against the CES-side check (Nov 30, 2026)

**Updated by [PROPOSED_CHANGES.md](PROPOSED_CHANGES.md):** the missing returns are in, NY 2024 Senate is settled (our file is right), and 34 of the 39 list-mismatch races below hold up after a web check of the ballots.

Web package: `../web_side/` (copy of JD's `skip_verification.zip`). JD's purpose: exclude races that did not happen or were cancelled, and races where the CES misreported the ballot.

## What changed in my conclusions
- **Two skips I had marked as supported are wrong: Minnesota 2008 State House and Oklahoma 2008 State Senate.** Both chambers held regular November elections (134 seats; 11 contested races plus unopposed seats). Our returns hold nothing for either, and I had counted that as support. Both files hold contests in every other even year, so this was visible in our own data. The CES has 412 and 258 answers.
  - I then checked every skipped legislative chamber-year against its own pattern of contests. No other skipped year falls where the chamber should have had an election, Arkansas aside.
- **Arkansas 2008 and 2010 (four rows):** certified Secretary of State returns exist on archive.org for all four. The web agent printed four contests, and every vote count matches our file: 2008 House 15 and Senate 30, 2010 House 4 and Senate 22. Senate 30 is the only contested 2008 Senate race. JD's "keep skipped" came before this.
- Revised count: 515 supported, 6 not, 1 needs a decision (DC 2006 House).

## What the web check confirms
- All 59 D+R and 6 Washington skips stand.
- The 120 not-elected rows, the Nebraska rows, OK 2014 AG and SC 2012 House.
- **DC 2016 AG** was off-cycle, not unelected. **DE, NH, VA SoS (all years) and OK, TX SoS (2012, 2016)** are not elected offices. I proposed both.
- **Kansas 2014 Senate:** two specials, as I proposed.

## Official facts that correct our files
- **Contests in our returns that were not on the November general ballot (the 10 I flagged by low votes, and more):** AL 2020 HD49 (Nov 17); MN 2018 SD54 (Feb 12); MS 2018 HD60, HD77; MS 2020 HD37, HD66, HD88 and SD15, SD39; MS 2022 HD119 (July 19); SC 2022 SD31 (Mar 29); VA 2018 HD24; VA 2022 HD89 (Jan 11). LA 2018 HD90's rows are the December 8 runoff, and HD33 is missing. All are in skipped chambers, so no share changes; they belong on the removal list. The proposed reasons now name only the official November contests.
- **17 more chamber-years whose reason is "Election did not occur" had November specials** (LA, MI, MS, NJ, VA). The skips hold; the reasons are reworded in `proposed_skip_changes.csv`.
- **Oregon 2024 House:** seven D+R nominees, not eight. Our eighth is Jason Kropf (HD54, 28,395), who is not on the certified ballot list as D+R. 8.225% instead of 9.661%; still skipped.
- **NY 2020 Senate:** the official total is 7,842,211 against our 7,690,972 (133,795 more named-candidate votes, 17,444 scattering). The share becomes 1.0029%, so the "174,029 write-ins to fall below 1%" in the README becomes about 22,800. NY 2022 Senate, PA 2006/2008 House and several others also differ; see the table below.
- **NY 2024 Senate:** our total is exactly 30,000 above the web agent's, all of it on Democratic candidates. One side has a digit wrong.

  | Chamber-year | Ours | Web agent | Web share |
  |---|---|---|---|
  | NY 2020 Senate | 7,690,972 | 7,842,211 | 1.003% |
  | NY 2022 Senate | 5,320,775 | 5,464,766 | 1.089% |
  | NY 2024 Senate | 7,438,253 | 7,408,253 | 1.012% |
  | NY 2024 House | 7,260,532 | 7,312,951 | 1.072% |
  | PA 2006 House | 3,974,485 | 3,866,447 | 2.873% |
  | PA 2008 House | 5,603,061 | 5,383,647 | 8.662% |
  | PA 2016 Senate | 2,724,101 | 2,754,281 | 7.627% |

  All are skipped either way. The Pennsylvania web figures are sums of displayed rows and may omit some.

## Unchanged
- **NJ 2018 State House** is kept though it was a special-only year. Both checks say the Assembly is elected in odd years.
- The VT 2012 Senate Doyle label (RDW) is unresolved on the web side. Two other candidates alone give 4.88%.

## New under JD's criterion: kept races where the CES list does not match the ballot (`ces_list_vs_ballot.csv`)
I compared every kept named contest with our returns. 61 have a major-party mismatch. The wrong-state and special/regular checks earlier found none; this is a different test.

| Class | Contests | Mean absolute error, unweighted (committed tables) |
|---|---|---|
| CES offered a major-party candidate whose party had no one on the ballot | 8 | 16.8 |
| CES offered the wrong person for a party that had a nominee | 11 | 5.3 |
| CES left out a major-party candidate with at least 5% (19 scored) | 20 | 17.6 |
| CES list partial on an open ballot (Louisiana; Texas 2006) | 17 | 11.5 |
| Extra name beside the nominee (CT 2022 SoS, HI-2 2006; already in Supplement C) | 2 | 9.7 |
| Same person, name error (MI-14, NY-7, NY-23 2014) | 3 | not a mismatch |

All kept US House rows average 7.4. Examples: FL-2 2020 (CES listed Democrat Thripp, not on the ballot; error −33.3), PA-13 2016 (−31.2), AZ-7 2012 (−21.7), MI-2 2012 (no Democrat listed, 34.2% of the vote; +18.6), CA-20 2024 (+23.4), CA-44 2018 (+24.3). 18 of the 39 in the first three rows are from 2006.
- Our returns decide "on the ballot" here. FL-16 2006 is one to check: Foley's name may have stayed on the ballot.
- Several omissions are candidates who withdrew but stayed on the ballot (for example MD-1 2012 and GA-14 2020); that is general knowledge.
