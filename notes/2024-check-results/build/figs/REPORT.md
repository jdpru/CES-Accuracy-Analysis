# figs: figuresHQ and droppedFiguresHQ extended to 2024 (written by the main session from the agent's hand-back, 2026-11-28)

## What changed
Only `tables_and_figures/figuresHQ.ipynb` and `droppedFiguresHQ.ipynb` were edited. The originals and edit scripts are in SCR/build/figs.

### One years definition (figuresHQ cell 9)
- **Constants:** `FIRST_YEAR = 2006`, `STUDY_LAST_YEAR = 2024`, `MATCH_FIRST_YEAR = 2008`.
- **Derived from the data:** `YEARS` comes from the years in `most_specific`, checked to be the even years with no gaps; `LAST_YEAR = YEARS[-1]`. `MATCH_YEARS` and `PRESIDENTIAL_YEARS` are derived too.
- **Guard:** `require_years()` stops the notebook when a hand-entered per-year table lacks a year that is in the data.
- **Effect:** today the exhibits are the 2006–2022 versions, and 2024 is picked up automatically once it is in the input tables.

### Hard-coded ranges replaced
- Cells 15, 19, 24, 31, 33, 35, 41, 47, 49, 54, 56 and 66.
- **Table 4:** the column spec is now derived from the number of years.
- **Table 12:** restricted to `YEARS`. Before this, the guide's 2024 RMSEs silently added a 2024 column.
- **CompletionRateRecentMin/Max:** stays 2018–2022, per JD.

### New macros in prose_numbers.tex
| Macro | Today | With 2024 |
|---|---|---|
| `\FirstYear` | 2006 | 2006 |
| `\LastYear` | 2022 | 2024 |
| `\MatchFirstYear` | 2008 | 2008 |
| `\NumYears` | nine | 10 |
| `\NumMatchYears` | eight | nine |
| `\YearSpan` | 17 | 19 |

The notebook's captions and notes now use these macros.

## 2024 content (prints only once 2024 is in the inputs)
- **Table 4:**
  - The 2024 column comes from `ces_weighting_stage_variables.csv`.
  - `(2024, "Target strata")` is marked undocumented.
  - 2024 is added to "Presidential vote, current election".
  - **Needs JD's OK:** 2024 was also added to seven guide-only rows: Race (matching, frame weighting, post-stratification), Born again (post-stratification), State of residence (post-stratification) and Voter registration (matching, post-stratification). The reason is that the 2024 guide repeats the 2020 sampling and weighting text with only the years changed.
- **Table 5:** a 2024 row (60,000; 33.2%; Oct. 1–Nov. 4; Nov. 6–Dec. 10). The note is not changed.
- **Table S.2:** the 2024 CPS count is a TODO that stops the notebook. A BLS 2024 CPS response rate is also needed in `bls_cps_response_rates.xlsx`.
- **Table S.10 sources:** draft 2024 rows (MEDSL, state canvasses, UF v0.4, AL/TN official totals). Not compiled.

## Tests
- On a snapshot of the current inputs, 16 of 17 .tex files are equal once the macros are expanded. The 17th is Table 12, which loses the guide-only 2024 column, as intended.
- With HEAD's lookups, all 17 are equal.
- PDFs are byte-identical once the creation date is stripped. The 29 droppedFiguresHQ outputs are identical.
- A synthetic 2024 wave runs end to end and produces 10-column tables.
- LaTeX was not compiled, because there is no TeX installation here.

## Hard-coded year spans in the paper (not edited)
- **Study span** (`\FirstYear`, `\LastYear`, `\NumYears`, `\YearSpan`):
  - manuscript.tex 263 (abstract), 294, 325, 475, 585, 594, 707, 774, 777, 823 (CPS)
  - supplementary_material.tex 365, 749 (CPS)
- **Matching-era span** (`\MatchFirstYear`, `\LastYear`, `\NumMatchYears`):
  - manuscript.tex 513, 572, 578, 585, 594, 807
  - supplementary_material.tex 262, 434, 483 (only if section F is extended)
- **Spans ending in `\LastYear`, valid only if the design fact held in 2024:**
  - manuscript.tex 346, 417, 459, 781, 795 (also add "14.7 (2024)" to the max-weight list)
  - supplementary_material.tex 322, 599, 260, 773 (773 needs a check)
- **Hand edits or results to re-check after the rerun:**
  - Supplement section F items (lines 326, 419–434, 501–513, 603–681).
  - manuscript.tex 837 (turnout source: add v0.4 and the AL/TN totals).
  - Result-dependent wording at manuscript.tex 517, 691, 698, 709.
  - Supplement 738 and 754.

## Open
- **Table 4:** the seven guide-only 2024 entries need JD's OK.
- **`\NumYears` at 10:** "10" or "ten".
- **Inputs:** the 2024 CPS count and the BLS rate.
- **Table S.10:** wording is a draft.
- **Figure 3:** ylim is fixed at 11; the notebook only warns if the data exceed it.
- **droppedFiguresHQ:** cells 32, 42, 49, 51 and 62 are left as they were. The turnout sentence becomes incomplete with 2024.
