# 2024 governor returns (built 2026-10-30)

File: `data/Benchmarks/Election Returns/Governor_Returns_2024.xlsx`, tracked since the 2024 build (Nov 28, 2026). It was first built at `~/Downloads/Governor_Returns_2024.xlsx`; an earlier repo copy was removed at JD's request before the build. Indiana and West Virginia were updated from official documents in round 3 (Indiana: House Journal, Jan 9, 2025: Braun 1,566,080, Stried 59; see `notes/2024-check-results/decisions_2024.md`). Same 17 columns as `Governor_Returns_2006_2022.xlsx`. 11 races, 49 rows. Build script logic: candidate votes from official sources; `totalvotes` = sum of candidate + write-in votes (blanks, over/undervotes excluded, same as 2020 rows); `cand_num` 1 = DEM, 2 = REP, NaN otherwise.

| State | Source (official) | Total | Notes |
|---|---|---|---|
| DE | Dept. of Elections GE2024 report | 498,635 | No governor write-ins reported |
| IN | **Secondary** (Ballotpedia / Green Papers / Wikipedia citing IN ENR final) | 2,879,655 | IN ENR archive is JS-only, so the number couldn't be read off the official site. The Jan 9, 2025 legislative canvass, as reported in the press, has Braun 1,566,080 (−1) and Stried 59 (vs 52) |
| MO | SoS official returns (Board of State Canvassers, Dec 5, 2024) | 2,960,266 | Write-ins = Brown, 24 |
| MT | SoS state canvass | 602,404 | No governor write-ins reported |
| NH | SoS figures via NHPR ElectionStats (SoS page links to an Excel file I couldn't open) | 813,497 | Matches Wikipedia, which cites the SoS |
| NC | NCSBE certification of Nov 26, 2024 (corrected Nov 30, 2026; the ENR data feed `er.ncsbe.gov/enr/20241105/data/results_0.txt` was 1–3 votes off) | 5,591,551 | No write-ins. Stein 3,069,499, Robinson 2,241,310 (returns audit, `notes/agent_outputs/returns_audit_2024_2026-11-29/`) |
| ND | SoS official results | 361,951 | Piepkorn's ballot label is Democratic-NPL; coded DEMOCRAT, as in 2020 |
| UT | Lt. Gov. statewide canvass | 1,477,457 | Lyman write-in 200,551 is a separate row (INDEPENDENT, writein = TRUE, OTHER). Tautuaa's 525 goes in Write-Ins. Invalid write-ins (4,464) excluded. IAP coded INDEPENDENT AMERICAN, UNA coded INDEPENDENT |
| VT | SoS canvassing committee report | 362,841 | Charlestin was DEM/PROG fusion; coded DEMOCRAT (same as Zuckerman 2020). Blanks 9,877 and overvotes 167 excluded |
| WA | SoS results (final Nov 26, 2024) | 3,861,388 | Coded by party preference |
| WV | SoS Clarity final + write-in PDF | 740,938 | 10 write-ins; their assignment to governor relies on Green Papers |

Open items:
- `cand_num` for third candidates: the 2006–2022 file sets 3/4 only when the CES listed that candidate. Resolved in the 2024 build: the CES 2024 file did not list Lyman (UT), who stays OTHER (JD, Nov 29).
- UT Lyman party coding: as a write-in he had no ballot label. Apply the "CES label" rule once the CES 2024 file is in hand.
