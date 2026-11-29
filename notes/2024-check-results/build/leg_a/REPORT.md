# leg_a: 2024 legislature part A, AG and SoS (written by the main session from the agent's hand-back, 2026-11-28)

## Output
- `state_leg_2024_part_a.csv`: 8,029 rows. Its 14 columns match the old file's. The main session verified the column match.
- `dr_cross_nominees_2024_more.csv` is empty: there are no 2024 D+R cross-nominees in NH, MA, CT or ME.
  - The evidence is in `dr_search_2024_evidence.csv`, `web_ma/` and `web_nh/`.
  - ME was checked against general-election results only, not nomination records.
- Checks are in `checks/`. Scripts are in `scripts/`; run `parse1.py`, then `parse2.py`, `parse_statewide.py` and `build_final.py`.

## Coverage
- **Legislature, both chambers:** AR CA CT DE FL GA IN MA ME NC ND NH NV NY OH OK PA SC TN VT WA WV.
- **House only:** MI and MN. Their Senates were not up, and the MN SD45 special is left out.
- **AG:** all 10 states. **SoS:** all 7 states.
- **Not done here:** the leg_b states and AZ/IA.

## Key handling
- **office_district** strings follow each state's 2022 pattern; MA names were mapped from 2022.
- **party_simplified** is set through an explicit per-state map, which stops on any label it does not know.
- **Fusion lines** have byte-identical candidate names.
- **Cross-nominees:**
  - NY: Yeger, Williams and Felder (Assembly 1.08%, Senate 1.01%).
  - PA: McAndrew, "Democratic / Republican", coded Democrat. The strings match `cross_nominee_party.xlsx` row 26.
  - VT: 10 House and 3 Senate candidates labelled "Republican/Democratic" (6.60% and 6.03%).
- **Write-ins** are counted in votes. Rows were added for DE SD16, WV SD10 and WV HD28.
- **Left out (A-10 specials):** OH SD33, ND HD9/15/23 and SD9/15, OK SD46, MN SD45, MA 6th Worcester.
- **Canceled contests:** NA-vote rows for FL and OK, with names from Ballotpedia.
- **Recounts used once:** NH Strafford 4, Grafton 7, Hillsborough 9/17/18/24, Sullivan 5, and MN 54A.
- **IN** precinct and locality levels are summed.
- **No-party candidates** (D-07): WV Bowman and OH Wilson are coded Other, with a note.
- **NC:** four recount contests (HD32, HD105, SD18, SD42) come from the NCSBE precinct file dated Dec 3. HD85 and SD47 use the certified figures, which are 2 votes per candidate above the precinct file.
- **WA AG/SoS** match the WA export (closes N-09).

## Checks
- **Candidate sums against printed totals:** 1,600 contest checks, with 2 mismatches (the NC difference above).
- **NH:** a second source, the SoS archive, matches all 727 candidates exactly.
- **Assertions that passed:** no mojibake, no duplicate rows, non-negative votes.
- **CES coverage:** every race with CES answers has rows. District-level coverage can't be checked, because the 2024 CES file has no state-legislative district variable.
- **Correction:** the earlier throwaway NH parse was short 122,574 House votes.

## Open
- **No printed total to check sums against:** FL, IN, MI, ND, SC, WA and WV.
- **Source status:**
  - The MN source is labelled unofficial but matches every certified figure.
  - NC's final figures are unsettled for HD85/SD47 and for the four recount contests.
  - The NH files aren't marked certified.
- **Names that rely on the pipeline's name matching:** four AG/SoS names (Wells, Gross, Bautista, McCuskey).
