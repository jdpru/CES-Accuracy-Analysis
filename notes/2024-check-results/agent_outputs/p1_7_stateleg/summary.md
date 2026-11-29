# p1_7_stateleg: 2024 state legislative, AG and SoS returns (E2, E3, E4, E11, E12, E13, E17, D2)

Agent p1_7_stateleg, 2026-11-15. Read-only on REPO. Everything under SCRATCH (`/private/tmp/claude-501/-Users-jdpruett-Repos-CES-Accuracy-Analysis--claude-worktrees-2024-ces-data-validation-d84163/65f05fb8-58b6-4a58-9b90-b4e337bcb08c/scratchpad`).

## What I checked

1. **tracker.csv (all 107 rows) and NOTES.md (all 609 lines).** Per-chamber format, level, status, unopposed_listed, PARTIAL reasons and districts_in_file vs seats_up are in `chamber_inventory.csv` and the readiness table below. No text in any source addressed instructions to an agent.
2. **Parsed sources.** I parsed the machine-readable sources for 46 chambers (AR CA DE FL GA IN MA ME MI MN NC ND NH NV OH OK PA SC TN VT WA WV) with `scripts/p1_7_stateleg/parse_leg.py`, which writes `leg_long.csv`. I also parsed the NY and CT text PDFs with `parse_ny_ct.py` (`leg_long_nyct.csv`). Both give district-level candidate × party-line rows. Every parsed chamber's district count matches the tracker. They were built to run these checks and are not benchmark-grade.
3. **Checks.** `analyze_leg.py` ran the checks and wrote:
   - `chamber_stats.csv` (E13 shares);
   - `party_labels.csv` (E4 label inventory);
   - `e3_dr.csv`;
   - `rule10_test.csv` (the 1-pt test);
   - `e2_fusion.csv`;
   - `d2_pairs.csv`.

   `build_inventory.py` computed the E12 ratios against the maximum district count per chamber in the 2006–2022 Ballotpedia file (`bp_max_districts.csv`, `bp_districts_by_year.csv`).
4. **E11.** I grepped every legislative text file and every CSV, XLSX and ZIP for unexpired/special/vacancy/2-year/historical. I compared 2024 senate district sets with the 2022 sets in the BP file.
5. **AG/SoS.** I used p1_3's `ag_sos_2024_parsed.csv`, plus the VT WinnerListing XLSX and the WV `summary.csv`.
6. **Precedent.** I read `skip_conditions_final.xlsx`, which has NY ST_SENATOR skip rows for 2008–2022 and NY ST_REP skip rows for 2006–2016, all with the reason 'Audit sheet shows candidates appearing on multiple party lines, including both Democratic and Republican lines.' I also checked the BP file's coding of combined labels.

## What I could not check, and why

- **AZ:** the canvass PDF is a scanned image with no text layer. I viewed p. 11 only, which has a TOTAL column and a Pima column.
- **WA AG/SoS:** the PDF is scanned. p1_3 read it visually.
- **PDF-only chambers not parsed:** AK CO HI ID IL KS KY MO MT NE NM OR RI SD TX UT WI WY. For these, E13/E17 come from the tracker and NOTES only. I grepped them for specials.
- **Sources without the data the test needs:**
  - IA has no party labels.
  - In SC, OR and the KS Senate XLSX, fusion or cross-nomination lines are not visible.
- **Specials in not-up states:** I did not check Nov-2024 specials in AL, LA, MD, MS, NJ or VA, because no source was collected for them.
- **Outside knowledge:** the not-up calendar for those six states, and McAndrew's party.
- **Rule-10 tests:** these use candidate votes including write-ins and scattering, and exclude blank and void votes (rule 7). The NY Assembly result (1.08 pt) is close to the threshold.

## Counts by check × severity (75 hits)

| check | blocker | decision | fyi | total |
|---|---|---|---|---|
| D2 | 0 | 0 | 4 | 4 |
| E2 | 0 | 1 | 4 | 5 |
| E3 | 7 | 2 | 1 | 10 |
| E4 | 1 | 1 | 9 | 11 |
| E11 | 1 | 0 | 11 | 12 |
| E12 | 1 | 0 | 17 | 18 |
| E13 | 1 | 0 | 6 | 7 |
| E16 | 0 | 0 | 1 | 1 |
| E17 | 2 | 4 | 1 | 7 |
| **all** | **13** | **8** | **54** | **75** |

The E3 blockers include 3 pre-2024 live defects: VT 2020, VT 2022 and OR 2022.

## Key findings

- **E12, chambers not up (verified).**
  - AL, LA, MD, MS, NJ and VA (both chambers): no source was collected, and the collector's scope note agrees.
  - MI Senate: the MI file has 0 senate rows.
  - MN Senate: only the SD45 special, according to the MN workbook's Notes sheet. This is a special-only chamber, so it gets a skip row and the SD45 special stays out of the file.
  - NE House: unicameral.
  - Three chambers fall below the 0.4 ratio but held regular elections:
    - IL Senate 0.34 (2-4-4 cycle);
    - HI Senate 0.38 (4 canceled);
    - OK House 0.32 (69 canceled).
- **E11.** Same-day unexpired-term specials sit inside regular chamber files and must not be summed into chamber totals:
  - IL SD5, SD20, SD27, SD53;
  - ND HD9, HD15, HD23 and SD9, SD15;
  - OH SD33;
  - OK SD46;
  - UT SD12.

  Recounts that must be applied once:
  - NH: the Strafford 4 recount block, plus RECOUNT columns in Grafton 7, Hillsborough 9/17/18/24 and Sullivan 5;
  - MT HD57;
  - AK HD28.

  No district holds two contests otherwise.
- **E3 / rule 10.**
  - NY Assembly: Yeger AD41 and Williams AD59 are on the D, R and CON lines; 1.08 pt, so exclude.
  - NY Senate: Felder SD22 (1.01 pt), and skipping it matches the 2008–2022 precedent.
  - VT House: 10 'Republican/Democratic' candidates, 6.6 pt.
  - VT Senate: 3 such candidates, 6.0 pt.
  - PA HD32: McAndrew is 'Democratic / Republican' at 0.49 pt, so keep him; how to code him is a decision for JD.
  - CT has no D+R candidate.
  - **Pre-2024 live defect:** in VT 2020/2022 and OR 2022, D+R cross-nominated candidates hold 4.5–6.7% of chamber votes. They are coded with a single party and no skip rows exist.
- **E2.** CT and NY fusion lines use byte-identical names, with one exception: NY SD10 'OReilly' (CSP, 393 votes). VT AG and SoS carry no DEM/PROG label.
- **E4.** Label variants:
  - WA: '(Prefers GOP Party)' ×3 maps to R; '(Prefers Culture Republican Party)' (0.12 pt) maps to Other.
  - NH 'i&d' and 'i&r' are fusion labels.
  - VT D/P maps to D.
  - ND legislative rows use 'DEM', not D-NPL.
  - UT IAP does not appear in any legislative contest.
  - OH HD97 Wilson has no party label.
  - Non-candidate columns appear in some files: ME 'TBD' and VT 'Total Ballots Cast'.
- **E13/E17.**
  - Canceled contests are omitted: FL (15 H / 2 S, all D), HI (16 H / 4 S), OK (69 H / 13 S). UT's unopposed votes exist only in the county PDFs.
  - OK House (32/101 districts have votes) and OK Senate (11/24) fail E17. This is a decision, because OK 2022 was kept with 33 districts.
  - IA has no party labels, which is a blocker.
- **D2.** The only real case is O'Reilly. The other same-last-name pairs are relatives or running mates.
- **AG/SoS.** All 17 contests have both a D and an R. The top share runs from 0.508 to 0.711, so none is uncontested and there are no 0-vote rows. There are no D+R or near-duplicate names. WV party labels come from `legislature/WV/WV_legislature_state_sos.zip` summary.csv.

## Proposed skip rows (skip_conditions_final.xlsx format: State | Year | Race | Skip? | Reason)

Each state below gets two rows, one each for `_CANDIDATE_rc` and `_PARTY_rc`. Add them only where the CES asked the item (see p1_5).

| State | Year | Race | Skip? | Reason |
|---|---|---|---|---|
| ALABAMA, LOUISIANA, MARYLAND, MISSISSIPPI, NEW JERSEY, VIRGINIA | 2024 | ST_REP_*, ST_SENATOR_* | TRUE | Election did not occur in this year |
| MICHIGAN | 2024 | ST_SENATOR_* | TRUE | Election did not occur in this year |
| MINNESOTA | 2024 | ST_SENATOR_* | TRUE | Election did not occur in this year (only a special election in District 45) |
| NEBRASKA | 2024 | ST_REP_* | TRUE | Unicameral, no election |
| NEW YORK | 2024 | ST_SENATOR_*, ST_REP_* | TRUE | Audit sheet shows candidates appearing on multiple party lines, including both Democratic and Republican lines. |
| VERMONT | 2024 | ST_REP_*, ST_SENATOR_* | TRUE | Party-level benchmark ambiguous: candidates whose official label names a major party without being simply that party (candidates cross-filed as both Democratic and Republican) received enough votes that assigning them to the Democratic or Republican Party could change the compared party or move its share by at least 1 point. |
| OKLAHOMA | 2024 | ST_REP_*, ST_SENATOR_* | (decision) | only if JD skips under E17 |
| NEBRASKA | 2024 | ST_SENATOR_* | (decision) | 'Unicameral, non partisan -> bad data' if JD follows 2010 rather than 2012–22 |
| VERMONT | 2020, 2022 | ST_REP_*, ST_SENATOR_* | TRUE (pre-2024 fix) | rule-10 wording above |
| OREGON | 2022 | ST_REP_*, ST_SENATOR_* | TRUE (pre-2024 fix) | rule-10 wording above |

Special-removal or crosswalk rows for the 2024 file:
- Leave out these specials: IL SD5, SD20, SD27, SD53; ND HD9, HD15, HD23, SD9, SD15; OH SD33; OK SD46; UT SD12; MN SD45; MA 6th Worcester special (ID 160911). If they are included instead, set special_election=TRUE and add them to `mixed_in_special_election_candidates.xlsx`.
- Crosswalk: 'Michael A. OReilly' → 'Michael A. O'Reilly' (NY SD10). This is moot if the NY Senate is skipped.

## Transformations needed to build the 2024 state-leg/AG/SoS file in the Ballotpedia schema

The target columns, from `State_Legislative_and_Constitutional_Offices_2006_2023.xlsx` (Sheet1, 108,710 × 14), are: `state, election_date, office_district, office, district, candidate, party_original, party_simplified, votes, total_votes, special_election, source_url, concurrent_special, notes`.

1. **Keys.**
   - `state`: the full state name ("New York"); the pipeline upper-cases it.
   - `election_date`: a real date, 2024-11-05. The pipeline takes the year from it.
   - `office`: exactly "State House", "State Senate", "Attorney General" or "Secretary of State".
   - `office_district`: one unique string per contest, for example "New York State Assembly District 41".
     - For multi-seat or position contests, use one string per contest: WA "Pos. 1/2", ID A/B, NH county+district, VT and MA named districts, SD 26A/26B and 28A/28B, MN 1A.
   - `district`: numeric where it can be. It is NaN for named districts, as in 2006–2022.
   - AG/SoS: `district` is NaN and `office_district` equals the office.
2. **Party.**
   - `party_simplified` must be exactly "Democrat" or "Republican". Any other string counts as Other.
   - Map the per-state codes: DEM, Dem, D, d, DFL, Democratic, 'Democratic Party', '(Prefers Democratic Party)'; and REP, Rep, R, r, Republican, '(Prefers Republican Party)', '(Prefers GOP Party)'.
   - Fusion labels go to their one major party: VT D/P and P/D, R/L, NH i&d and i&r.
   - Keep the raw label in `party_original`.
   - Rule 10: D+R labels and candidates on both lines go into a skip row (NY, VT) or get an explicit coding (PA HD32). 'Culture Republican' becomes Other.
   - IA needs party labels from another source. Record where each party comes from.
   - Blank-party candidates stay Other unless sourced: OH HD97 Wilson, WV HD50 Bowman, UT Belmont.
3. **Fusion (rule 9).** Write one row per party line, with a byte-identical `candidate` string within the `office_district`. `make_bp_prop_table` collapses rows by exact name. Canonicalize name variants first; the one found is O'Reilly.
4. **Names.** Strip decorations:
   - GA '(I)' and '(Rep)';
   - the SC party-code prefix;
   - OH '(WI)*';
   - NC '(Write-In)';
   - TN 'Write-In - ';
   - AZ '*';
   - OR '**';
   - NE '✔'.

   Also join NE names split across two lines, unwrap CA names that contain newlines, and verify the OR OCR spellings against the images.
5. **Votes.** Use candidate votes only, including write-ins and scattering (rule 7). Drop these columns and rows: Blank, Void, Undervotes, Overvotes, TBC, 'TBD' (ME HD8), 'Total Ballots Cast' (VT), 'Total Votes', and NV `RaceTopTwo`.
   - Aggregate precinct- and county-level sources to the district: AR, FL, IN (sum the Precinct and Locality levels together), MA, MI, NC, ND, PA, TN, KS.
   - Use district totals, never added county subtotals: UT multi-county races, NY, CT.
6. **Recounts.** Use the recount once, and apply it to:
   - NH: the Strafford 4 block, plus the columns in Grafton 7, Hillsborough 9/17/18/24 and Sullivan 5;
   - MT HD57;
   - AK HD28, using first-round counts (rule 13).
7. **Canceled and unopposed contests.** Add rows with `votes` = NA, following the Ballotpedia convention, for FL (15 H / 2 S), HI (15 H / 4 S; no row for HD1) and OK (69 H / 13 S), using the NOTES.md lists. Every other chamber already prints its unopposed votes.
8. **Specials.** Set `special_election` to TRUE or FALSE for every row; leaving it empty is not allowed. Exclude the specials listed above, or list them in the removal file. Set `concurrent_special` to FALSE.
9. **Read settings.** The file is read with `guess_max = 20000`. Fill `total_votes`, `concurrent_special` and `notes` near the top, or give them explicit types, so a sparse column isn't read as the wrong type when 2024 rows are appended.
10. **Sources.** Put `source_url` on every row. Note the secondary-source rows: the Ballotpedia lists for canceled contests, and the MN TXT that is labelled unofficial. Several 'legislature' files are byte-identical to statewide files (PA, NC, IN, MO, UT, WV, VT); one parse can feed both.
11. **AG/SoS.** Build from p1_3's parsed file:
    - WV party from `summary.csv`;
    - WA labels "Prefers X Party" mapped as above;
    - drop VT overvotes and blanks;
    - a second-source check for the WA values, which were read from a scan.

## Files

All files are in `out/p1_7_stateleg/`:
- `hits.csv` (75 rows) and this summary;
- the readiness table, also in `readiness_table.md`;
- `chamber_inventory.csv`, `chamber_stats.csv`, `party_labels.csv`, `rule10_test.csv`, `e3_dr.csv`, `e2_fusion.csv`, `d2_pairs.csv`;
- `leg_long.csv`, `leg_long_nyct.csv`, `bp_max_districts.csv`, `bp_districts_by_year.csv`.

Scripts are in `scripts/p1_7_stateleg/`.

## Per-chamber readiness table

| State | Chamber | Up 2024? | Format / level | Parseable? | Contests in file / seats up | E12 ratio | Share of districts with no D or no R | Share NA (canceled) | Blockers / build notes |
|---|---|---|---|---|---|---|---|---|---|
| AK | house | yes | pdf;directory / district | PDF (text) | 40 / 40 | 0.98 |  |  | PDF text; RCV: use first-preference summary (rule 13); HD28 recount summary supersedes |
| AK | senate | yes | pdf;directory / district | PDF (text) | 10 / 10 | 0.53 |  |  | PDF text; RCV: use first-preference summary (rule 13); HD28 recount summary supersedes |
| AL | house | no | none (not collected)  | - |  |  |  |  | NOT UP: skip rows 'Election did not occur in this year' |
| AL | senate | no | none (not collected)  | - |  |  |  |  | NOT UP: skip rows 'Election did not occur in this year' |
| AR | house | yes | xlsx;pdf / precinct | yes (parsed here) | 100 / 100 | 1.0 | 0.51 | 0.0 | precinct XLSX -> aggregate; party codes REP/DEM plus R/D variants |
| AR | senate | yes | xlsx;pdf / precinct | yes (parsed here) | 18 / 18 | 0.51 | 0.722 | 0.0 | precinct XLSX -> aggregate; party codes REP/DEM plus R/D variants |
| AZ | house | yes | pdf / district | PDF (scanned, NO) | 30 / 60 | 1.0 |  |  | SCANNED PDF, no text layer: transcribe/OCR; House 2-seat districts; '*' and '(Write-In)' in names |
| AZ | senate | yes | pdf / district | PDF (scanned, NO) | 30 / 30 | 1.0 |  |  | SCANNED PDF, no text layer: transcribe/OCR; House 2-seat districts; '*' and '(Write-In)' in names |
| CA | house | yes | xlsx / district | yes (parsed here) | 80 / 80 | 1.0 | 0.212 | 0.0 | none beyond names with embedded newlines; same-party top-two races (E14, other agent) |
| CA | senate | yes | xlsx / district | yes (parsed here) | 20 / 20 | 0.95 | 0.2 | 0.0 | none beyond names with embedded newlines; same-party top-two races (E14, other agent) |
| CO | house | yes | pdf / district | PDF (text) | 65 / 65 | 1.0 |  |  | PDF text (abstract dated 2025-06-17) |
| CO | senate | yes | pdf / district | PDF (text) | 18 / 18 | 0.9 |  |  | PDF text (abstract dated 2025-06-17) |
| CT | house | yes | pdf / district | PDF (text; parsed here) | 151 / 151 | 1.0 | 0.291 | 0.0 | PDF text; fusion lines (IND/WFP) with identical names: write one row per line (rule 9); no D+R |
| CT | senate | yes | pdf / district | PDF (text; parsed here) | 36 / 36 | 1.0 | 0.167 | 0.0 | PDF text; fusion lines (IND/WFP) with identical names: write one row per line (rule 9); no D+R |
| DE | house | yes | csv;pdf / district | yes (parsed here) | 41 / 41 | 1.0 | 0.488 | 0.0 | write-in supplement PDF (SD16 McVay, no party) |
| DE | senate | yes | csv;pdf / district | yes (parsed here) | 10 / 10 | 0.48 | 0.9 | 0.0 | write-in supplement PDF (SD16 McVay, no party) |
| FL | house | yes | txt (tab-delimited) / county | yes (parsed here) | 105 / 120 | 0.88 | 0.15 | 0.125 | county TXT -> aggregate; canceled D-unopposed omitted (15 H / 2 S): add NA rows |
| FL | senate | yes | txt (tab-delimited) / county | yes (parsed here) | 18 / 20 | 0.45 | 0.15 | 0.1 | county TXT -> aggregate; canceled D-unopposed omitted (15 H / 2 S): add NA rows |
| GA | house | yes | xlsx / district | yes (parsed here) | 180 / 180 | 1.0 | 0.5 | 0.0 | strip '(I)' and '(Rep)/(Dem)' from names |
| GA | senate | yes | xlsx / district | yes (parsed here) | 56 / 56 | 1.0 | 0.589 | 0.0 | strip '(I)' and '(Rep)/(Dem)' from names |
| HI | house | yes | pdf / district | PDF (text) | 35 / 51 | 0.69 |  | 0.314 | PDF text; canceled omitted (15 H + HD1 vacancy / 4 S): NA rows, no HD1 row |
| HI | senate | yes | pdf / district | PDF (text) | 8 / 12 | 0.38 |  | 0.333 | PDF text; canceled omitted (15 H + HD1 vacancy / 4 S): NA rows, no HD1 row |
| IA | house | yes | zip (xls) / county | SpreadsheetML (no parties) | 100 / 100 | 1.0 |  |  | NO PARTY LABELS in source: add from another source |
| IA | senate | yes | zip (xls) / county | SpreadsheetML (no parties) | 25 / 25 | 0.74 |  |  | NO PARTY LABELS in source: add from another source |
| ID | house | yes | pdf / district | PDF (text) | 35 / 70 | 0.5 |  |  | PDF text; House A/B seat contests per district |
| ID | senate | yes | pdf / district | PDF (text) | 35 / 35 | 1.0 |  |  | PDF text; House A/B seat contests per district |
| IL | house | yes | pdf / county | PDF (text) | 118 / 118 | 1.0 |  |  | PDF text |
| IL | senate | yes | pdf / county | PDF (text) | 24 / 20 regular | 0.34 |  |  | PDF text; drop 4 unexpired specials (SD5,20,27,53) |
| IN | house | yes | csv / precinct | yes (parsed here) | 100 / 100 | 1.0 | 0.4 | 0.0 | CSV mixes Precinct and Locality levels: sum both |
| IN | senate | yes | csv / precinct | yes (parsed here) | 25 / 25 | 1.0 | 0.6 | 0.0 | CSV mixes Precinct and Locality levels: sum both |
| KS | house | yes | pdf / district | PDF (text) | 125 / 125 | 1.0 |  |  | PDF text (Senate precinct XLSX is 5 inconsistent sheets; use PDF) |
| KS | senate | yes | pdf;xlsx / precinct | PDF (text) | 40 / 40 | 1.0 |  |  | PDF text (Senate precinct XLSX is 5 inconsistent sheets; use PDF) |
| KY | house | yes | pdf / county | PDF (text) | 100 / 100 | 1.0 |  |  | PDF text; SD29 11 write-ins labelled 'Write-In' |
| KY | senate | yes | pdf / county | PDF (text) | 19 / 19 | 0.9 |  |  | PDF text; SD29 11 write-ins labelled 'Write-In' |
| LA | house | no | none (not collected)  | - |  |  |  |  | NOT UP: skip rows 'Election did not occur in this year' |
| LA | senate | no | none (not collected)  | - |  |  |  |  | NOT UP: skip rows 'Election did not occur in this year' |
| MA | house | yes | csv / precinct | yes (parsed here) | 160 / 160 | 1.0 | 0.812 | 0.0 | 200 per-district precinct CSVs; 'All Others' = write-ins; keep 6th Worcester special out |
| MA | senate | yes | csv / precinct | yes (parsed here) | 40 / 40 | 0.98 | 0.725 | 0.0 | 200 per-district precinct CSVs; 'All Others' = write-ins; keep 6th Worcester special out |
| MD | house | no | none (not collected)  | - |  |  |  |  | NOT UP: skip rows 'Election did not occur in this year' |
| MD | senate | no | none (not collected)  | - |  |  |  |  | NOT UP: skip rows 'Election did not occur in this year' |
| ME | house | yes | xlsx / district | yes (parsed here) | 151 / 151 | 1.0 | 0.245 | 0.0 | drop 'TBD'/'TBC'/'Blank' columns (HD8 'TBD' = total ballots) |
| ME | senate | yes | xlsx / district | yes (parsed here) | 35 / 35 | 1.0 | 0.086 | 0.0 | drop 'TBD'/'TBC'/'Blank' columns (HD8 'TBD' = total ballots) |
| MI | house | yes | txt / county | yes (parsed here) | 110 / 110 | 1.0 | 0.009 | 0.0 | county TXT -> aggregate |
| MI | senate | no | none (MI txt has 0 senate rows)  | - |  |  |  |  | NOT UP: skip rows 'Election did not occur in this year' |
| MN | house | yes | xlsx;txt / precinct | yes (parsed here) | 134 / 134 | 1.0 | 0.052 | 0.0 | decision: certified XLSX is major-party only vs unofficial-labelled full TXT |
| MN | senate | no (special SD45 only) | MNSEN* columns in MN_statehouse_precinct_sos.xlsx  | - |  |  |  |  | NOT UP (special SD45 only): skip rows; keep SD45 out of file |
| MO | house | yes | pdf / district | PDF (text) | 163 / 163 | 1.0 |  |  | PDF text |
| MO | senate | yes | pdf / district | PDF (text) | 17 / 17 | 0.94 |  |  | PDF text |
| MS | house | no | none (not collected)  | - |  |  |  |  | NOT UP: skip rows 'Election did not occur in this year' |
| MS | senate | no | none (not collected)  | - |  |  |  |  | NOT UP: skip rows 'Election did not occur in this year' |
| MT | house | yes | pdf / county | PDF (text) | 100 / 100 | 1.0 |  |  | PDF text; HD57 recount supersedes; write-in abstract HD22/33/41 |
| MT | senate | yes | pdf / county | PDF (text) | 25 / 25 | 0.93 |  |  | PDF text; HD57 recount supersedes; write-in abstract HD22/33/41 |
| NC | house | yes | pdf;zip / district | yes (parsed here) | 120 / 120 | 1.0 | 0.25 | 0.0 | precinct TXT (or certified PDF) -> aggregate; '(Write-In)' names |
| NC | senate | yes | pdf;zip / district | yes (parsed here) | 50 / 50 | 1.0 | 0.16 | 0.0 | precinct TXT (or certified PDF) -> aggregate; '(Write-In)' names |
| ND | house | yes | csv / county | yes (parsed here) | 27 / 46 | 0.69 | 0.417 | 0.0 | CSV county rows -> aggregate; drop unexpired specials (H9,15,23; S9,15); 2-seat House districts |
| ND | senate | yes | csv / county | yes (parsed here) | 25 / 23 | 0.72 | 0.435 | 0.0 | CSV county rows -> aggregate; drop unexpired specials (H9,15,23; S9,15); 2-seat House districts |
| NE | house | no (unicameral) |   | - |  |  |  |  | unicameral: skip row |
| NE | senate | yes | pdf / county | PDF (text) | 25 / 25 | 1.0 |  |  | decision: nonpartisan, no party labels in PDF; '✔' and two-line names |
| NH | house | yes | xls;xlsx / precinct | yes (parsed here) | 203 / 400 | 0.98 | 0.221 | 0.0 | 10 county workbooks; RECOUNT block (Strafford 4) and RECOUNT columns (Grafton 7, Hillsborough 9/17/18/24, Sullivan 5): use recount once; i&d/i&r fusion; multi-member; status unknown |
| NH | senate | yes | xls / precinct | yes (parsed here) | 24 / 24 | 1.0 | 0.0 | 0.0 | 10 county workbooks; RECOUNT block (Strafford 4) and RECOUNT columns (Grafton 7, Hillsborough 9/17/18/24, Sullivan 5): use recount once; i&d/i&r fusion; multi-member; status unknown |
| NJ | house | no | none (not collected)  | - |  |  |  |  | NOT UP: skip rows 'Election did not occur in this year' |
| NJ | senate | no | none (not collected)  | - |  |  |  |  | NOT UP: skip rows 'Election did not occur in this year' |
| NM | house | yes | pdf / district | PDF (text) | 70 / 70 | 1.0 |  |  | PDF text; full 70/42 coverage (MEDSL gap does not apply) |
| NM | senate | yes | pdf / district | PDF (text) | 42 / 42 | 1.0 |  |  | PDF text; full 70/42 coverage (MEDSL gap does not apply) |
| NV | house | yes | xml / district | yes (parsed here) | 42 / 42 | 1.0 | 0.238 | 0.0 | XML: read Race elements only, ignore RaceTopTwo |
| NV | senate | yes | xml / district | yes (parsed here) | 10 / 10 | 0.83 | 0.2 | 0.0 | XML: read Race elements only, ignore RaceTopTwo |
| NY | house | yes | pdf / county | PDF (text; parsed here) | 150 / 150 | 1.0 | 0.387 | 0.0 | SKIP (rule 10: Yeger, Williams D+R, 1.08 pt); district headers present (MEDSL blank-district issue does not apply) |
| NY | senate | yes | pdf / county | PDF (text; parsed here) | 63 / 63 | 1.0 | 0.333 | 0.0 | SKIP (precedent 2008-22; Felder D+R); O'Reilly name variant |
| OH | house | yes | xlsx / county | yes (parsed here) | 99 / 99 | 1.0 | 0.162 | 0.0 | wide XLSX; drop SD33 unexpired special; '(WI)*' names; HD97 Wilson no party (decision) |
| OH | senate | yes | xlsx / county | yes (parsed here) | 17 / 16 | 0.89 | 0.062 | 0.0 | wide XLSX; drop SD33 unexpired special; '(WI)*' names; HD97 Wilson no party (decision) |
| OK | house | yes | csv / state | yes (parsed here) | 32 / 101 | 0.32 | 0.753 | 0.683 | E17 decision: 69 H / 13 S canceled (no votes); SD46 special |
| OK | senate | yes | csv / state | yes (parsed here) | 12 / 24 | 0.44 | 0.625 | 0.542 | E17 decision: 69 H / 13 S canceled (no votes); SD46 special |
| OR | house | yes | pdf / district | PDF (text) | 60 / 60 | 1.0 |  |  | Blue Book PDF text: single party letter, cross-nominations not shown (E3 untestable); '**' and OCR typos |
| OR | senate | yes | pdf / district | PDF (text) | 15 / 15 | 0.83 |  |  | Blue Book PDF text: single party letter, cross-nominations not shown (E3 untestable); '**' and OCR typos |
| PA | house | yes | xlsx / county | yes (parsed here) | 203 / 203 | 1.0 | 0.468 | 0.0 | county XLSX -> aggregate; HD32 McAndrew 'Democratic / Republican' (0.49 pt, keep; party decision) |
| PA | senate | yes | xlsx / county | yes (parsed here) | 25 / 25 | 0.96 | 0.32 | 0.0 | county XLSX -> aggregate; HD32 McAndrew 'Democratic / Republican' (0.49 pt, keep; party decision) |
| RI | house | yes | pdf / district | PDF (text) | 75 / 75 | 1.0 |  |  | PDF text (same file both chambers) |
| RI | senate | yes | pdf / district | PDF (text) | 38 / 38 | 1.0 |  |  | PDF text (same file both chambers) |
| SC | house | yes | zip (CSV) / district | yes (parsed here) | 124 / 124 | 1.0 | 0.621 | 0.0 | CSV; strip party-code name prefix; fusion lines invisible (decision) |
| SC | senate | yes | zip (CSV) / district | yes (parsed here) | 46 / 46 | 1.0 | 0.522 | 0.0 | CSV; strip party-code name prefix; fusion lines invisible (decision) |
| SD | house | yes | pdf / county | PDF (text) | 37 / 70 | 1.0 |  |  | PDF text; 2-seat districts + 26A/B, 28A/B |
| SD | senate | yes | pdf / county | PDF (text) | 35 / 35 | 1.0 |  |  | PDF text; 2-seat districts + 26A/B, 28A/B |
| TN | house | yes | xlsx;pdf / precinct | yes (parsed here) | 99 / 99 | 1.0 | 0.394 | 0.0 | precinct XLSX (10 slot columns) -> aggregate; 'Write-In - Name' |
| TN | senate | yes | xlsx;pdf / precinct | yes (parsed here) | 16 / 16 | 0.84 | 0.375 | 0.0 | precinct XLSX (10 slot columns) -> aggregate; 'Write-In - Name' |
| TX | house | yes | pdf / district | PDF (text) | 150 / 150 | 1.0 |  |  | PDF text |
| TX | senate | yes | pdf / district | PDF (text) | 15 / 15 | 0.48 |  |  | PDF text |
| UT | house | yes | pdf / district | PDF (text) | 75 / 75 | 1.0 |  |  | statewide PDF + 8 county PDFs, no double-adding; SD12 special; Belmont blank party |
| UT | senate | yes | pdf / district | PDF (text) | 15 / 14 | 0.88 |  |  | statewide PDF + 8 county PDFs, no double-adding; SD12 special; Belmont blank party |
| VA | house | no | none (not collected)  | - |  |  |  |  | NOT UP: skip rows 'Election did not occur in this year' |
| VA | senate | no | none (not collected)  | - |  |  |  |  | NOT UP: skip rows 'Election did not occur in this year' |
| VT | house | yes | csv;xlsx;json / district | yes (parsed here) | 109 / 150 | 1.0 | 0.413 | 0.0 | SKIP (rule 10: R/D cross-nominations, ~6 pt); per-district CSVs; drop 'Total Ballots Cast' |
| VT | senate | yes | csv;xlsx;json / district | yes (parsed here) | 16 / 30 | 1.0 | 0.125 | 0.0 | SKIP (rule 10: R/D cross-nominations, ~6 pt); per-district CSVs; drop 'Total Ballots Cast' |
| WA | house | yes | csv / district | yes (parsed here) | 49 / 98 | 0.5 | 0.398 | 0.0 | '(Prefers X Party)' labels; GOP->R; Culture Republican->Other; position-numbered House seats |
| WA | senate | yes | csv / district | yes (parsed here) | 25 / 25 | 0.96 | 0.2 | 0.0 | '(Prefers X Party)' labels; GOP->R; Culture Republican->Other; position-numbered House seats |
| WI | house | yes | pdf / county | PDF (text) | 99 / 99 | 1.0 |  |  | PDF text |
| WI | senate | yes | pdf / county | PDF (text) | 16 / 16 | 0.89 |  |  | PDF text |
| WV | house | yes | zip;pdf / county | yes (parsed here) | 100 / 100 | 1.0 | 0.44 | 0.0 | summary CSV; write-in supplement PDF; HD50 Bowman blank party |
| WV | senate | yes | zip;pdf / county | yes (parsed here) | 17 / 17 | 1.0 | 0.471 | 0.0 | summary CSV; write-in supplement PDF; HD50 Bowman blank party |
| WY | house | yes | pdf;zip / district | PDF (text) + XLSX | 62 / 62 | 1.0 |  |  | PDF text (zip has stale 2022 sheet) |
| WY | senate | yes | pdf;zip / district | PDF (text) + XLSX | 15 / 15 | 0.94 |  |  | PDF text (zip has stale 2022 sheet) |
