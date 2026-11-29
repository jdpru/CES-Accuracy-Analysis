# Round 3: official documents JD collected (2026-11-28): proposals and verification

**Status (Nov 28, 2026): applied.** JD accepted the recommendations; see decisions_2024.md round 3 and `applied/`.

**Process.** JD ran `data_requests_prompt.md`; the returned files are in SCR/raw/data_requests (manifest copied here). A proposer agent drafted cell-level changes (`proposed_changes.csv`, `nh2010_house_rows.csv`, `ut_sd12_rows.csv`; claims in `PROPOSER_CLAIMS.md`). An independent verifier then re-extracted every value from the source files.

## Verified and ready to apply (2024 files on this branch)
| Item | Change | Evidence |
|---|---|---|
| A1 BLS | `bls_cps_response_rates.xlsx`: add row 31 for 2024 (12 months, Annual 69.5) and row 30 for 2023 (Annual 70.3); B10 → "2006 to 2024"; update the download-date comment in figuresHQ cell 54 | API series LNU09300000 (`LNU09300000_2022_2024.json`) is the same series as the file: all 13 overlapping 2022 values match. The OSMR PDF matches 81 months. |
| A2 IA | party_original "(no party label)" → "No Party" on rows 8688, 8711, 8716, 8733, 8819, 8876, 8938, 8974, with candidate-list citations. No share change. | IA candidate list: all 223 candidates match our rows. Koether is not on the ballot, so the exclusion stands. |
| A3 SD | Rows 11113, 11130, 11162: party_original → "DEM", with official citation. Row 11118 → "Fedora Sutton-Butler". No share change. | SD candidate CSV and certified canvass pp.15–17 |
| A5 IN Gov | Braun 1,566,081 → 1,566,080; Stried 52 → 59; totalvotes 2,879,655 → 2,879,661; source → House Journal, Jan 9 2025, pp.39–40 | The 92 county columns sum to these totals |
| A6 WV Gov | Citation only (write-ins 5 + 3 + 2 = 10, which equals our row 50) | WV write-in PDF p.2 |
| A7 NC | Citations and notes only. The SD47 notes in `proposed_changes.csv` are swapped (verifier): Hughes's ENR figure is 42,247 and Hise's is 75,607. | Dec 11 Supplemental Abstract; Nov 26 certification |

## Needs JD's decision
1. **Same-day vacancy specials in 2024.**
   - **Background:** main's `pre-2024-data-bug-fixes.md` §10 records JD's Nov 27 decision 2: "Include November specials in seats with no regular race that day". 2006–2022 now keeps them. The 2024 build followed the older A-10 note and left them out.
   - **Affected 2024 seats (none has a regular race):**
     - UT SD12;
     - IL SD5, 20, 27 and **53** (the proposer missed SD53);
     - ND SD9, SD15, HD9, HD15, HD23;
     - OH SD33;
     - OK SD46.
   - **Stays out:** MA 6th Worcester, because a regular race was held for the same seat. MN SD45 also stays out, because the MN Senate has no regular election.
   - **Effects:**
     - UT Senate D 20.29 → 22.02.
     - IL Senate D 58.58 → 58.03 with all four IL seats (SD53 alone is −3.1 pts).
     - ND, OH and OK effects not yet computed.
2. **SD Senate 17, Davis:** two official SoS documents disagree.
   - The certified canvass (Nov 12, 2024, p.10) gives 7,796.
   - The Feb 2025 "Election Returns" booklet, which we used, gives 5,997.
   - SD Senate R share: 78.399 → 78.510 if the canvass figure is used.
3. **Oklahoma numerator:** "Total Voters Who Voted on 11-5-24 = 1,573,274" (Vote Oklahoma! booklet p.14).
   - It matches the official 64.42% turnout and EAVS.
   - It is a count of voters, so the label should say that rather than "total ballots cast".
   - The booklet's 2022 figure (1,153,203) differs slightly from UF's (1,153,284).
   - Proposed:
     - AE39 1,575,000 → 1,573,274;
     - OK rate 0.52657 → 0.52599;
     - national rate 0.644858 → 0.644851.

## Closed by the documents (no data change)
- **A8 Texas:** no official ballots-cast count, so it stays on UF.
- **A9:** no 2024 ME cross-nominees.
- **B2:** ME 2012 SD8 has no D+R nominee (Brown was a declared write-in, 48 votes).
- **B3:** no NH 2020 House cross-nominees.
- **B1 NH 2010 House and B4 MO/OK 2010 Senate:** main already committed these (e54bc08, c955528), and the verifier checked main's rows against the PDFs.
  - The returned manifest has 22 wrong values in the NH recount districts; the PDFs, and main, are right.
  - NH 2010 House cross-nominees hold 0.39% against a 19.6-pt margin, so the chamber is kept.
  - Coulombe and Wall are in main's `cross_nominee_party.xlsx` with exact strings.

## Issues the verifier found in the proposer's work
1. **High:** IL SD53 was missed, and no rows were built for the IL, ND, OH or OK specials.
2. **High:** SD Senate 17 votes conflict between official documents. The proposer cited the canvass without checking its votes.
3. **Medium:** decision 2 was presented as settled for 2024, but it was recorded for pre-2024, and this branch's A-10 still says to keep the specials out.
4. **Medium:** the proposer called main's NH 2010/MO/OK work uncommitted; it is committed. The fallback of adding only the 171 rows would leave the other NH 2010 rows and Wall's district stale. Merge main instead.
5. **Low:**
   - The NC SD47 notes are swapped.
   - The OK source label is imprecise.
   - Small count slips: 11 withdrawn SD candidates (not 12), and 81 BLS months compared (not 80).
6. **Low (knock-on):** NH 2010 has no scatter rows, which matches NH 2008–2022 practice but not rule 7.

## Merge note
Main's e54bc08 changed `skip_conditions_final.xlsx` and `cross_nominee_party.xlsx`, and this branch also changes both. They are binary files, so the merge has to rebuild main's version with the 2024 rows appended, as was done for d5dd3bc.
