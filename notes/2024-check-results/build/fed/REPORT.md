# fed: 2024 federal returns (written by the main session from the agent's hand-back, 2026-11-28)

## Files built
All in REPO/data/Benchmarks/Election Returns/, with the same columns as the 2006–2022 files. The main session verified the column match.

| File | Rows |
|---|---|
| President_Returns_2024.xlsx | 539 |
| US_Senate_Returns_2024.xlsx | 143 |
| US_House_Returns_2024.xlsx | 1,285 (436 districts) |
| Governor_Returns_2024.xlsx | 49 |

Scripts are in scripts/. Outputs are in out/: change_log.csv (194 cell changes), check logs, pres_vs_fec.csv, senate_vs_medsl.csv and ces_names_unmatched.csv. Downloaded official sources are in SCR/raw/fed_build_dl/.

## Key decisions
- **President:**
  - Party codes recoded to DEM/REP/OTHER.
  - Dropped VT SPOILED and NY SCATTERING.
  - RI Wells set to 359.
  - Added the AZ write-ins (77, 689, 53, 23) and the MT write-ins (21, 6).
  - No PA write-ins; the note sits in the PA source cells, because the schema has no notes column.
  - The non-vote rows are kept for `drop_president_nonvotes()` to remove, as 2008–2020 does.
- **President against FEC:** 47 of 51 state totals match exactly, and Harris and Trump match in all 51 states. The PA gap is −24,526 (the FEC-only write-ins). The other gaps are DE +1, NY +5 and WV +2.
- **Senate:**
  - concurrent_special is TRUE on all 9 CA and NE rows, and special is TRUE on the 4 special-election rows.
  - AZ and WA are cited to the certified canvasses and match them exactly.
  - NE, CA (regular race) and ME were checked against official sources.
- **House:**
  - 69 non-vote rows dropped, including ME-2 EXHAUSTED.
  - Party map: DFL and Dem-NPL → DEM; Coester → REP; write-ins → OTHER.
  - CT-1, CT-3, CT-5 and NY-5 fusion lines renamed to the candidate's major-line string.
  - At-large districts are 0. DC is included.
  - The WI-8 regular race was confirmed against the WEC report, and TX-18 holds the regular race only.
- **ME-2:** first-choice municipal returns from the Maine SoS workbook (Golden 196,388; Theriault 194,130; write-in 421). This is the same basis as the 2018 and 2022 ME-2 rows. MEDSL's numbers were the central-count "Round 1", not the final round.
- **ME-1:** corrected to the certified "FINAL-Corrected" workbook (Pingree 249,948; Alcorn 20,889; Russell 155,076).
- **Governor:** cand_num = 3 for six candidates.

## Open
- **ME-1 and ME-2:** JD should confirm the basis used (above).
- **CA Senate special:** not checked against the official statement of vote. The pipeline drops this race anyway.
- **House:** states other than WI and ME rest on MEDSL V15 alone.
- **President:** the DE, NY and WV gaps of 1–5 votes are unresolved.
- **Governor items carried over:**
  - IN is from a secondary source.
  - The WV write-in split rests on Green Papers.
  - UT Lyman's party label is unsettled.
- **Crosswalk candidates (not written):**
  - House: Sanchez, Barragan, Chuy Garcia, Velazquez, McClain-Delaney, DeVaughn-Goodwin, Armendariz-Jackson, DE Whallen/Whalen, MI-10 Salibo/Saliba.
  - Senate: AZ Heredia-Quintana, ME Kouzounas, IN Horning.
  - Governor: Ramone, King, Cox, Kolenich.
- **CES-listed House candidates not in the returns** (probably off the ballot):
  - CO-1, CO-3 and CO-8 Unity candidates;
  - GA-1, GA-4;
  - HI-1;
  - IA-1, IA-3 and IA-4 Libertarians;
  - ME-1 Bassile, MO-4, OR-5 Aasen, PA-1, VA-3.
