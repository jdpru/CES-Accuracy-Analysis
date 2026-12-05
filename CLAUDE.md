# CES Accuracy Analysis: notes for Claude

JD Pruett's paper on the accuracy of the Cooperative Election Study (CES), measured against election returns, CPS demographics, VEP turnout and state populations. It covers 2006–2022, unweighted, with the CES weights, and with custom ANESRake weights. Co-authors: Gabriel Li and Jon Krosnick. Target journal: POQ. **Current effort: adding 2024.**

## Pipeline

1. `code/analysisHQ.Rmd` (R, renv) does the recoding and error computation. It uses `code/utilities/*.R` and `code/CODEBOOK.xlsm`, and writes `tables_and_figures/input_tables/*.xlsx`.
2. `tables_and_figures/figuresHQ.ipynb` builds every exhibit and `output/prose_numbers.tex` (the in-text numbers, as macros). `output/` is gitignored and gets uploaded to Overleaf.
3. `sensitivity_analyses/` runs in this order: `build_flags.py`, then delete the `~/ces_sens_scratch/_cache` pickles, then `run_variants.py`, `compare.py`, `make_paper_outputs.py`. It writes `output/sensitivity_numbers.tex` (Supplement section H).
4. `manuscript.tex` and `supplementary_material.tex` are the paper.

## Notes: read the relevant one before starting a task

- `notes/2024-inclusion-change-inventory.md`: everything that must change in the code, notebooks and paper to add 2024, plus the open decisions.
- `notes/2024-defect-catalog.md`: every type of data defect seen in 2006–2022, with a mechanical check for each, JD's decision rules, the 2024 cases to expect, and the plan for the check agents. **Check agents must read this file.**
- `notes/2024-election-returns-sources.md`: where the 2024 returns come from, and known problems in each source.
- `notes/governor-2024-returns.md`: how the 2024 governor file was built. The file is `data/Benchmarks/Election Returns/Governor_Returns_2024.xlsx`.
- `notes/pre-2024-data-bug-fixes.md`: 2006–2022 fixes from Nov 15, 2026. The commits are on local main, and analysisHQ and figuresHQ need re-running.

These notes are copies of docs in JD's claude.ai Project "CES Accuracy Analysis". If you change one, tell JD, so the Project copy can be updated too.

## How JD wants work done

- **Paper prose:** delegate the drafting to a Sonnet subagent. JD finds Opus's writing weak.
- **No unsupported claims:** no qualitative or comparative claims in the paper ("larger", "a shift") without an analysis or test behind them. Report the numbers instead.
- **Headers:** never use a bolded first sentence as a header. Use a real header and a topic sentence.
- **Wording edits:** when applying JD's wording to the .tex files, push back on anything you disagree with, flag typos and grammar mistakes, and say when it's unclear which text an edit refers to.
- **Git:**
  - Commit only when asked.
  - Work on main and merge directly. No PRs.
  - No Claude or Claude Code attribution lines in commit messages.
  - Stage with `git add -A`.
  - zsh mangles heredoc commit messages, so pass the message with several `-m` flags.
- **Before editing a data file:** as earlier sessions have done, make a backup in `_backup_<date>/` next to it and report the cell-level diff.
- **Editing .xlsx files:**
  - `CODEBOOK.xlsm` uses TEXTJOIN formulas whose cached values readxl reads. Edit it in Excel, or use openpyxl with `keep_vba=True` and then recalculate.
  - For small label fixes in benchmark .xlsx files, editing the sharedStrings XML inside the zip preserves formulas and formatting.
  - New rows in `skip_conditions_final.xlsx` need both CANDIDATE and PARTY rows, the standard reason wording, and the sheet's highlighting.

## Adding 2024: where things stand (Dec 5, 2026)

- **Done and on main:**
  - The 2024 CES file (`data/CES Data/US_ces_state_other.dta`, Dataverse release 9.0, MD5 65eacac96ec49f73126411187da0aca7) and the CPS 2024 extract (`cps_00394`) are in the main checkout. Both are gitignored.
  - The five `*_2024.xlsx` returns files are tracked in `data/Benchmarks/Election Returns/`. analysisHQ, the utilities, figuresHQ, the sensitivity scripts, the lookups and the paper all include 2024, and analysisHQ runs from one `YEARS` vector.
  - The 2024 work was verified on Nov 29 by eight independent checks and a second refutation round (`notes/2024-check-results/verification_2026-11-29.md`). JD's decisions are in `notes/2024-check-results/decisions_2024.md`.
  - Also in, on Nov 29: the recodes for respondents who chose Hispanic on the race item and for non-registrants on turnout, all years.
  - Also in, Dec 3: `data/misc./ces_ballot_list_errors.csv`, one row for each of the 49 contests whose CES candidate list did not match the ballot. JD's rule: keep a contest if its winner was listed. Under it, 6 are excluded (analysisHQ adds them to the skip conditions, or drops the House districts) and 43 are kept and flagged for Supplement H. figuresHQ builds Table S.4 from it. Also in: the MN/OK/AR state-legislative returns, the reinstated chamber-years, and the 8 remaining nominee overrides. Decisions and evidence are in `notes/agent_outputs/skip_verification_2026-11-30/DECISIONS.md`, and open items in `TODO.md` there.
- **Still to do:**
  - Re-run figuresHQ, then the sensitivity analyses. The input tables were regenerated on Dec 3; figuresHQ and the sensitivity outputs predate them.
  - Then add the Supplement H sentence on the 43 kept list-error contests and the main-text sentences (`TODO.md` item 7).
  - Then re-check the sentences that interpret results, for example manuscript l.692 on anesrake and the state legislature by year.
- **R runs from the shell:** set `LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8`; otherwise accented candidate names come out garbled.
