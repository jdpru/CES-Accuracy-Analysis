# leg_b: 2024 legislature part B (written by the main session from the agent's hand-back, 2026-11-28)

## Output
- `state_leg_2024_part_b.csv`: 4,159 rows, 2,055 contests, 20 states.
  - AK AZ CO HI IA ID IL KS KY MO MT NE NM OR RI SD TX UT WI WY.
- `dr_cross_nominees_2024_more.csv`: Oregon's 11 cross-nominees, the same people as in the draft list.
- Supporting files: `chamber_summary.csv` and `checks_combined.txt`.
  - Scripts are in `scripts/`. Page images are in `img/`. IA downloads are in SCR/raw/leg_b_downloads/IA/.

## Main session's merge (2026-11-28)
- Parts A and B were combined into REPO/data/Benchmarks/Election Returns/State_Legislative_and_Constitutional_Offices_2024.xlsx.
  - 12,188 rows, 44 states. The script is SCR/scripts/merge_leg.py.
- The flags are written as text "TRUE"/"FALSE", as in the old file. readxl column types are identical to the old file's.
- R test (SCR/scripts/test_leg2024.R): `make_bp_prop_table` plus `check_cross_nominee_rule` pass for all four offices, 2006–2024.
  - 2024 excluded: NY House 1.08%, NY Senate 1.01%, OR House 9.66%, OR Senate 15.69%, VT House 6.60%, VT Senate 6.03%.
  - 2024 kept: PA House at 0.49%, against a 6.05-point margin.

## Checks (agent)
- total_votes equals the sum of votes in all 2,055 contests.
- No mojibake and no duplicate rows. The 19 NA rows are HI canceled contests.
- Contest counts match the seats up in every chamber.
- Official totals matched in every state, by printed contest totals, county sums or recomputed percentages. Examples:
  - TX 165/165.
  - OR 75/75, with chamber totals equal to D-06.
  - IA 125/125, matched candidate by candidate to the certified canvass.

## Calls for JD
1. **IA party labels** come from the official results summary, because the candidate list was blocked.
   - 8 candidates have no party in either source (probably petition candidates) and are coded Independent/Nonpartisan.
   - Koether HD63 (984 votes) is in the 12/16 export but not the 12/02 certified canvass, so she was dropped.
2. **SD HD6 Campbell, HD10 Nelson and HD16 Ness:** the official booklet prints no party. They were coded Democrat by hand, from Ballotpedia and SDPB.
3. **Write-ins with a party label** are coded by that party, following the CO 2008 precedent. CO SD23 Bobko (D, 1,731) and AZ SD28 Dempsey (D, 1,112) are the large ones.
4. **KY SD29** was an all-write-in race: 11 candidates, all coded Write-In.
5. **UT SD12** is excluded as a same-day special (likely, but no official document confirms the term).
6. **UT HD3 Belmont:** UNA, coded Independent/Nonpartisan, with the D-07 note.
7. **Recounts:**
   - AK HD28 and MT HD57 recounts are applied.
   - CO HD16 is taken from an abstract said to include recounts.
8. **AK** uses first-choice votes.
9. **NE:** 25 nonpartisan rows are built. NE is skipped (B-20), so these rows can be dropped.
10. **MT** names are surnames only, as the canvass prints them.
11. **UT** has no write-in rows, because no canvass itemizes them.

## Not done
- The cross-year party-consistency check (E6) was not run.
