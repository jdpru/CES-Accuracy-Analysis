# Nevada 2008 General Election - State Assembly

## Scope and result
Complete 42-district named-candidate ledger from the Nevada Secretary of State's preserved electronic statewide return. The ledger contains **106 named candidates** in districts 1-42. It excludes write-ins from candidate and statewide party totals. The electronic statewide return has no write-in row or text, so write-ins are recorded as **not reported**, not zero.

## Statewide named-candidate totals

| Group | Votes | Share of named-candidate denominator |
|---|---:|---:|
| Democratic | 421,183 | 48.1216% |
| Republican | 401,443 | 45.8662% |
| Other | 52,622 | 6.0122% |
| D+R | 822,626 | 93.9878% |
| All named candidates | 875,248 | 100.0000% |

D/R grouping uses the official result table's printed ballot party. Other is Independent American, Libertarian, or Independent. No candidate is printed with both Democratic and Republican nominations, so the D+R co-nomination vote amount is **0**.

## Evidence and reliability
- Primary source: official preserved statewide Assembly result: https://www.nvsos.gov/SilverState2008Gen/stateAssembly.aspx. The detailed #AllRace31 through #AllRace72 tables provide all 42 districts, named candidates, printed party label, vote total and percentage. A local copy is `official_stateAssembly.html`.
- `named_candidate_ledger.csv` is the candidate-level evidence ledger. `district_ledger.csv` confirms the 42-district denominator.
- One error is resolved conservatively: AD35 Pete Goicoechea is 13,077, not 13,076. The official statewide abstract's indexed table and its listed county components agree on 13,077. Details are in `discrepancies.csv`.
- The direct abstract is currently protected by Incapsula/hCaptcha; all failed/unusable attempts are in `failed_urls.csv`. This does not leave any Assembly district missing because the preserved official statewide Assembly table was retrievable.

## Files
- `named_candidate_ledger.csv`: all named ballot candidates, exact official party label and votes.
- `district_ledger.csv`: 42 rows, per-district named-candidate D/R/Other totals.
- `statewide_totals.csv`: requested statewide totals and denominator.
- `write_ins.csv`: explicitly documents that official electronic result does not report them.
- `official_stateAssembly.html`: downloaded official source.
- `assembly_detail_extracted.json`: structured extraction from source tables.
- `discrepancies.csv`, `failed_urls.csv`, `source_manifest.csv`: audit trail.
- `QA.json`: arithmetic and coverage verification (pass = true).
