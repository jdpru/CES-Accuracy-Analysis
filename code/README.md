# Code directory

R code for the CES Accuracy Analysis: loading data, recoding CES and CPS, computing weights, and comparing survey aggregates to election returns.

## Main script

| File | Role |
|------|------|
| **analysisHQ.Rmd** | Single entry point. Run from top to bottom to reproduce the full analysis. Sources all utilities, reads data from `../data/`, and writes summary tables to `../tables_and_figures/input_tables/`. |

**Run order:** Open the project via the root **CES Accuracy Analysis.Rproj**, then run **analysisHQ.Rmd** from top to bottom. See the [main README](../README.md#getting-started) for data setup (CES data, IPUMS API key, etc.).

At the top of **analysisHQ.Rmd**, the setup chunk sets the knitr root directory to the project root, which the [here](https://here.r-lib.org/) package finds from the `.here` file at the top of the repo, so paths resolve from any working directory.

---

## Utilities (`utilities/`)

Helper scripts are sourced at the start of **analysisHQ.Rmd**. Paths are relative to the **project root**, not the `code/` folder.

| File | Purpose |
|------|---------|
| **recoding_utilities.R** | Codebook-driven recoding: `read.codebook()`, `apply_codebook_and_recode()`, `recode_the_vals()`, and helpers to align CES and CPS variables using **CODEBOOK.xlsm**. |
| **data_structures.R** | Year-specific variable names and structures: state/district variables by year, CES House/Senate/Governor candidate name variables, and other lookup lists used across recoding and accuracy steps. |
| **election_return_utilities.R** | Election-return processing: state-level party proportions, candidate-level proportions, and functions that shape and merge benchmark returns (President, Governor, Senate, House, state offices) for comparison with CES. |
| **accuracy_utilities.R** | Accuracy pipeline: `create_accuracy_config()`, extraction of comparison variables, skip logic, and RMSE/error calculations comparing CES (unweighted, CES weights, ANESRake full/restricted) to benchmarks. Turnout and voter registration use administrative benchmarks; other demographics and voting method use the CPS. |

---

## Other files in `code/`

| File | Purpose |
|------|---------|
| **CODEBOOK.xlsm** | Excel workbook (with macros) that defines CES and CPS variable recodes by year. Used by **recoding_utilities.R**. Keep it in `code/` next to **analysisHQ.Rmd**; if you change recodes, edit the codebook and re-run the recoding chunks. |

---

## Outputs

**analysisHQ.Rmd** writes these tables to **`../tables_and_figures/input_tables/`**:

- `metrics_base.xlsx`
- `most_specific.xlsx`
- `national_errors.xlsx`
- `vars_used_by_anesrake.xlsx`

The repo includes these files from the final run. They are the inputs for **figuresHQ.ipynb** in `../tables_and_figures/`, which builds every table, figure, and in-text number the paper uses and writes them to `../tables_and_figures/output/` (`main/`, `supplementary/`, and `prose_numbers.tex`). See the [main README](../README.md#overview) for what each part is and how the paper is built.
