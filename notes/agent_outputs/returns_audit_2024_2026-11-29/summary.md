# 2024 returns audit (Nov 29–30, 2026; corrected Dec 5, 2026)

## What was checked
- **Step 1, structure:** all five 2024 returns files (main 5fa4560). See `checks_run.md` for 63 checks, zero-hit ones included.
- **Step 2, official reads:** every 2024 state legislative chamber (85), AG and SoS (17), Governor (11) and US Senate (35) contest, from official documents (certified where the state labels them so; `certified_status` in `official_verification_results.csv` records which). The US House got a 10% sample plus flags (49 districts), then all 26 NY and 5 CT districts.
  - Proposers read blind. Separate verifier agents re-read 2,012 contests: all non-matches, 10% of matches, all above 50,000 votes, and follow-ups.

## Results
- **Agreement:** 5,474 of 5,513 legislative and statewide contests match our file exactly. Readers agree on 1,981 of 2,003 contests both read (98.9%; see Limits for how that rate is built).
- **Disagreements (22):** all are two official versions of one result, extra context a reader recorded, or name formatting. No two readers transcribed the same document differently.
- **Structural defects:** none of the 2006–2022 kinds (duplicates, copied contests, aggregate rows, off-date specials).

## Verified changes (18 contests, 43 cells; `proposed_changes.csv`)
- **Not yet in our file:**
  - Recounts: SD HD15, VT Bennington 1, VT Windsor 3, SC SD29, NM HD57.
  - Amendments: NY Nassau (SD5, SD6, SD9, AD14).
- **Certified canvass instead of live results data:** NC Governor.
- **MEDSL values short of certified totals:** US Senate CT and NY; US House NY-3, 4, 21, 23 and CT-2, 5.
  - NY-21 corrects a swapped county line.
- **Share effects:**
  - Only NY-21 moves a share by 0.05 points or more: D −0.15, R +0.15 within the contest.
  - Every state legislative chamber moves by under 0.01.

**Applied Nov 30, 2026** with JD's decisions below: 178 cells (`applied_cell_diff.csv`, corrections log, backups in `_backup_2026-11-30/`). The cross-nominee check passes. Shares moving 0.05+ points: WA House (R +0.12, Apana) and NY-21 (`share_change_report_*.csv`).

When applied, five of these cells rested on one reading each, not two: NY SD9 Lynch and the four Indiana cells from decision 4. An earlier version of this summary implied every change had two readings. Second reads followed (below).

## Decisions for JD (all answered Nov 30; see `notes/2024-check-results/decisions_2024.md`)
1. **WA HD20-1 Apana, "(Prefers Culture Republican Party)":** counted as R (WA House R +0.12). The label names the Republican Party, like "(Prefers GOP Party)" and "Cut Taxes G.O.P." (WA 2008 House). The Nov 28 hybrid-label rule covers "Independent"-type labels only, so it does not apply; the Nov 30 notes wrongly cited it (corrected Dec 5).
2. **SC SD29:** the certified recount, not the SEC's uncertified Lee County tabulation.
3. **ME HD98:** 2,942 from the later corrected workbook, not 2,941 from the recount release.
4. **Indiana:** the Election Division table for HD63 and AG, not the precinct archive. They differ by 1 vote per candidate, all in Dubois County, and both are flagged certified.
5. **MN SD45 special:** the lone 2024 MN Senate contest; left out.

## Second reads (Nov 30–Dec 1, 2026)
- **NY SD9 Lynch 70,422:** matches. No live official source was reachable (elections.ny.gov behind a Cloudflare check; Nassau's page now shows 2026), so a second reader, given no figures, transcribed the saved Nassau County BOE report ("Official Results", Run Date 01/07/25, Internet Archive copy of 2025-01-12). This tests the transcription, not the source: it is the same file the first read used. No state document seen prints 70,422; the state's amended PDF prints 40,422 (Nassau column) and 70,405 (totals), and its revision history lists "James Lynch (DEM) +17" under 1/7/2025 Nassau.
- **Indiana HD63 and AG:** all four cells match a fresh fetch of the Election Division table (ENRHistorical; UpdatedDate 12/31/2024; "These results are final."). The archive (settings "Certified":"T", VersionCode 20241213_160047) is 1 lower per candidate, all in Dubois County; the Dubois clerk's summary report (11/14/2024) matches the table. The ENRHistorical page says certified statewide totals are most accurately represented in the table view (a generic notice).
- **Found in passing, not changed:** the Indiana table is 1 vote above our President (Harris, West), US Senate (Banks, McCray) and US House 8 (Messmer, Hurt) rows, the same Dubois pattern; the figures are in `decisions_2024.md`. Left for the federal and governor check.
- The readers' working files were lost in a scratchpad cleanup on Dec 4; the figures come from their reports.

## Limits
- **Not fully blind:** verifiers' lists gave each contest's selection reason (for example "not a match: differs") and a district label hint, though not our figures or the proposer's. The reader who reconciled SC SD29 and NM HD57 was shown the competing figures.
- **"Independent" reads:** a separate reading by another agent, often of the same official file the build used, not a separate source.
- **98.9% agreement:** it leaves out lines filtered after the results were seen (June primaries, superseded versions), matches names loosely, and compares parties as D/R/Other.
- **Official vs. certified:** many sources are official results without a certification label.
- **Archive copies:** the NY state certified and amended XLSX files and the state's 2024 results page were read from Internet Archive copies after the live elections.ny.gov pages returned 403. The briefs allowed official archived copies. The state PDF was downloaded directly from the state's ElectionStats link.
- **NY amendment date:** the amended workbook's file name says "amended-12.11.2024", but the state's results page (archive copy of 2025-03-03) lists it as approved 02.25.2025, and its revision history runs to 1/21/2025. Notes that said "Dec 11" were corrected Dec 5. The data files' source notes quote the file name.

## Not found
- AZ LD2 recount and MN HD14B post-recount total: no official document reachable or published.
- US Senate MI, WI, PA: single official read only (bot checks); it matches ours.

Write-ins were reported, not changed. Page images and downloads are in `~/Downloads/ces_2024_returns_audit_2026-11-30/`.
