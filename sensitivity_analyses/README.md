# Sensitivity analyses (Supplementary Material section H)

These scripts test whether the paper's conclusions depend on the contests documented in Supplementary Material section C (list errors, nominee benchmarks, fusion voting, specials, hand corrections) or on the question format. Each analysis reruns `tables_and_figures/figuresHQ.ipynb` with a set of contests removed and compares the results with the base run.

## Running

Run `figuresHQ.ipynb` first. Then, from this folder:

```sh
python3 build_flags.py && python3 run_variants.py && python3 compare.py && python3 make_paper_outputs.py
```

Use the same Python environment as `figuresHQ.ipynb`. `run_variants.py` works in a scratch folder (`SCRATCH`, default `~/ces_sens_scratch`) and never modifies the notebook. `JOBS` sets how many variants run at once (default 3). If the input tables change, delete the pickles in `$SCRATCH/_cache/` before rerunning.

## Files

| File | What it does |
|---|---|
| `build_flags.py` | Writes `flagged_races.csv`: one row per contest and flag. The flags and their definitions are in the script's docstring. |
| `nonmajor_not_offered.csv` | Input to `build_flags.py`: contests where the CES did not list a minor-party or independent candidate who finished second. |
| `run_variants.py` | Reruns `figuresHQ.ipynb` once per variant, with the flagged contests dropped right after the data are loaded. The variants are listed in `VARIANTS` at the top of the script. Each variant's outputs go to `results/<variant>/`. |
| `compare.py` | Collects the prose numbers and changed tables across variants into `results/`. |
| `make_paper_outputs.py` | Writes Table S.11 (`tables_and_figures/output/supplementary/TableS11_sensitivity_exclusions.tex`) and the `\Sens*` macros (`tables_and_figures/output/sensitivity_numbers.tex`). It stops with an error if a rerun no longer supports the wording of section H. |

`results/` is generated and not tracked.

The two question-format variants that drop party-level items (`A2_named_only`, `A2_named_statewide`) remove Governor 2008. A check in the cell that builds Table S.3 and Figure S.1 then fails, so neither is produced for those variants. Every other output is produced.
