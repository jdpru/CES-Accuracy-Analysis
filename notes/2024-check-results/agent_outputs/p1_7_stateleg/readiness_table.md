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
