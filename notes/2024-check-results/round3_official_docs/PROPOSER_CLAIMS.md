# Proposer's claims to verify (main session's record of the proposer report, 2026-11-28)

The machine-readable proposals are in proposed_changes.csv (160 rows), nh2010_house_rows.csv and ut_sd12_rows.csv. Each claim below is the proposer's.

## A1 BLS
- The BLS OSMR PDF p.4 (Chart 1 table, CPS column) gives monthly rates only. 2024: 69.5, 70.0, 67.2, 69.7, 70.2, 69.6, 70.2, 70.5, 69.7, 69.5, 69.3, 69.1.
- The BLS API (LNU09300000; file SCR/raw/data_requests/bls/LNU09300000_2022_2024.json) gives Annual 2024 = 69.5, 2023 = 70.3, 2022 = 72.9.
- Our bls_cps_response_rates.xlsx matches the PDF on all 80 monthly values for 2016–2022.
- **Proposal:** add a 2024 row (12 months + Annual 69.5), optionally 2023, and change header B10 to "2006 to 2024".

## A2 Iowa
- All eight are "No Party" on the official candidate list (A2/generalcandidatelist.pdf):
  - Ossian SD44 (p.2); Schnoes HD5, Podraza HD7, Hansen HD13 (p.3); Nelson HD43 (p.5); Zahren HD64 (p.6); Oliver HD87 (p.7); Atwood HD100 (p.8).
- Our rows 8688, 8711, 8716, 8733, 8819, 8876, 8938 and 8974 have party_original "(no party label)" and party_simplified "Independent/Nonpartisan".
- All 223 listed candidates (102 D, 104 R, 9 L, 8 No Party) match our non-write-in IA rows exactly.
- **Koether:** not on the ballot (HD63 p.6: Bergan R only). The certified canvass p.117 gives Bergan 13,566 and write-in 288. Our rows 8873/8874 match.
- **Proposal:** party_original → "No Party", plus citations. No share change.

## A3 South Dakota
- Campbell HD06, Nelson HD10 and Ness HD16 are DEM in A3/2024GeneralCandidateList.csv (lines 87, 102, 123). The certified canvass pp.15–17 also prints "- DEM" (wrapped onto a second line). Votes are 3,546, 4,045 and 2,918.
- All 159 of our SD rows match the CSV's parties. The 12 CSV-only candidates are "(Withdrawn…)".
- **Proposal:** rows 11113, 11130 and 11162 → party_original "DEM", with the official citation. Row 11118 "Fedora Sutton- Butler" → "Fedora Sutton-Butler".

## A4 Utah SD12
- **What it was:** a vacancy election for the unexpired 2-year term (Notice of Election p.3 F(vii); 2025 Senate Journal Day 1 pp.3–4; certification p.4).
- **Votes:** Kwan DEM 18,424; Weeks-Rohner REP 14,201 (Salt Lake County canvass p.5).
- **The rule:** on Nov 27 JD decided to "Include November specials in seats with no regular race that day", and 175 specials were taken off mixed_in_special_election_candidates.xlsx. The code never filters special_election. In 2006–2022, specials in seats not otherwise up were kept (OH 2012, OK 2014, OR 2016, TN 2014, HI 2014 Senate).
- **Proposal:** include SD12 (ut_sd12_rows.csv). UT Senate D 20.288 → 22.021; R 69.915 → 68.651; Other 9.797 → 9.328.
- **Same logic applies to the other A-10 exclusions:** IL SD5/20/27, ND SD9/15 and HD9/15/23, OH SD33, OK SD46, none of which has a regular 2024 race. MA 6th Worcester (same seat as a regular race) and MN SD45 (Senate not up) stay out.

## A5 Indiana Governor
- The Journal of the House, Joint Convention, Jan 9 2025 (JH-2025-01-09-003.pdf) pp.39–40 gives Braun 1,566,080, McCormick 1,183,741, Rainwater 129,781 and Stried 59. The 92 county columns sum to these totals.
- The portal export gives 1,566,082 / 1,183,742 / 129,781 / 52.
- Ours: Braun 1,566,081 (row 4) and Stried 52 (row 7); totalvotes 2,879,655.
- **Proposal:** Braun 1,566,080, Stried 59, totalvotes 2,879,661, source → Journal.

## A6 West Virginia Governor
- The write-in PDF p.2 gives Meadows 5, Caldwell 3, Green 2; no aggregate is printed.
- Our row 50 "Write-Ins" = 10.
- **Proposal:** source citation only.

## A7 North Carolina
- The Dec 11 Supplemental Composite Abstract matches our four recount contests (SD18, HD32, SD42, HD105).
- HD85 and SD47: the Nov 26 certification (pp.12, 7) equals ours. The ENR display differs by −2/−2 and −1/−3.
- **Proposal:** no vote change; update source_url and notes on 10 rows, and correct the note wording on 4 rows.

## A8 Oklahoma turnout
- The "Vote Oklahoma!" booklet p.14 gives "Total Voters Who Voted on 11-5-24 = 1,573,274". Registered voters are 2,442,211, so turnout is 64.420%, matching the official 64.42%. It also equals EAVS.
- **Proposal (VEP Statewide sheet):**
  - AE39: 1,575,000 → 1,573,274.
  - K39 cached: 0.526565127079389 → 0.525988078565523.
  - AG39: → "state official total ballots cast".
  - National B11: 0.644858415916643 → 0.644851316602207 (156,777,585 / 243,122,067).
  - National D11: → 0.636150589511062.
  - Sources & Notes A23: update the text.
- **Texas:** no ballots-cast count, so it stays on UF.

## A9, B2, B3 (confirmations)
- **A9:** no 2024 ME D+R nominees. Pietrowicz (R HD104) lost the primary, 57 to 661.
- **B2:** ME 2012 SD8 had Alfond D and Platts Green Independent. Brown was a declared write-in with 48 votes, so there is no D+R nominee.
- **B3:** no NH 2020 House D+R nominees.

## B1 NH 2010 House (main has since committed a rebuild in e54bc08)
- The manifest's 171 values are wrong in the recount districts (Cheshire 4/6, Grafton 6/10): 22 values. Examples: Smith 1,750 should be 1,746; Byrnes 1,346 → 1,571; Mirski 1,592 → 1,741.
- All 171 rows of main's rebuild for the five counties match the county PDFs.
- Coulombe is d&r, 2,699 (Manual p.320). The other 2010 D+R is Wall, Strafford 7, 4,920.
- **1% rule:** cross-nominee share 7,619 / 1,936,357 = 0.3935%, against a D−R margin of 19.62 points, so the chamber is kept. Shares D 40.218 / R 59.447 / O 0.335.
- Coulombe needs a cross_nominee_party.xlsx row (main has one).

## B4 MO/OK 2010 Senate
- All 31 MO and 20 OK vote counts match. Only the office_district labels are wrong (main fixed them in e54bc08).

## B5 Klarner
- A cross-check only. Klarner matches main's NH 2010 House except Strafford 2 (−1 for each of 4 candidates: recount vs Ballot Law Commission).
