# 2024 returns audit (Nov 29–30, 2026)

## What was checked
- **Step 1, structure:** all five 2024 returns files (main 5fa4560). See `checks_run.md` for 63 checks, zero-hit ones included.
- **Step 2, official reads:** every 2024 state legislative chamber (85), AG and SoS (17), Governor (11) and US Senate (35) contest, from official certified documents. The US House got a 10% sample plus flags (49 districts), then all 26 NY and 5 CT districts.
  - Proposers read blind. Independent verifiers re-read 2,012 contests: all non-matches, 10% of matches, all above 50,000 votes, and follow-ups.

## Results
- **Agreement:** 5,474 of 5,513 legislative and statewide contests match our file exactly. Readers agree on 1,981 of 2,003 contests both read (98.9%).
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

## Decisions for JD
1. **WA HD20-1 Apana, "(Prefers Culture Republican Party)":** count as R (WA House R +0.12) or keep Other.
2. **SC SD29:** use the certified recount (recommended), or the SEC's uncertified Lee County tabulation.
3. **ME HD98:** keep 2,942 from the later corrected workbook (recommended), or 2,941 from the recount release.
4. **Indiana:** Election Division table or precinct archive for HD63 and AG. They differ by 1 vote per candidate.
5. **MN SD45 special:** the lone 2024 MN Senate contest. Recommend leaving it out.

## Not found
- AZ LD2 recount and MN HD14B post-recount total: no official document reachable or published.
- US Senate MI, WI, PA: single official read only (bot checks); it matches ours.

Write-ins were reported, not changed. Page images and downloads are in `~/Downloads/ces_2024_returns_audit_2026-11-30/`.
