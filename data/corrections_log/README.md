# Benchmark corrections log

`benchmark_corrections_log.csv` lists every cell-level change to the benchmark input files since each was first tracked in git: Jan 2, 2026 for the original files, and later for files added since (each has a `file added` row). Rows with commit = `WORKTREE` are not committed yet.

Files covered: the ten Election Returns files in `data/Benchmarks/Election Returns/` (the multi-year and the 2024 file for State legislative/constitutional, Governor, President, US House and US Senate), and, in `data/misc./`, `CES_Reported_Errors.xlsx`, `skip_conditions_final.xlsx`, `mixed_in_special_election_candidates.xlsx`, `cross_nominee_party.xlsx` and `ces_ballot_list_errors.csv`. File paths in the log are relative to `data/`.

Columns:
- `date`, `commit`, `commit_message`, `file`.
- `change`: `changed` (one cell), `row added`, `row deleted`, or `file added` (first tracked version; the baseline).
- `state`, `year`, `row_key` (identifying fields of the row), `column`, `old_value`, `new_value`.
- `old_row_full` / `new_row_full`: the whole row, for added and deleted rows.
- `basis`: why the change was made, filled for every change from the Nov 27, 2026 fixes (commit 906458f) on. Older commits carry only the commit message. The verification records that `basis` cites under `notes/` are in the repository's history (tag `archive-2026-12-05`).
- `official_source_url`: the official source for the new value, where one was recorded.
- `row_source_or_note`: the row's own `source_url`/`source`/`notes`/`Reason` cell.

How rows are matched between versions: exact row first, then progressively looser keys (e.g. state + date + district + candidate). A row whose key fields all changed at once (the CT rows moved to another year that also had their label cleaned, IA 2006 Hartsuch moved to SD41) appears as one `row deleted` plus one `row added` instead of a `changed` line. `total_votes` changes have no effect on results (the pipeline recomputes totals).

Large entries that are reformatting, not data changes: 9f8cd5b US Senate (source URLs and party_detailed spellings), d302a76 special-election list (rebuild of the list).

The largest data entry is f434b88 (Dec 6, 2026; 279 rows): the state legislative write-in import and special-election fixes. Its arithmetic and sources are in `data/misc./writein_full_pass/`.

`corrections_log_diff.py` (in this folder) produces the per-commit diffs that make up the log. It finds the repository from its own location, so it can be run from any folder:

```sh
python data/corrections_log/corrections_log_diff.py "data/misc./skip_conditions_final.xlsx" <commit> <commit>~1 <out_dir>
```

It writes one CSV of changed cells, added rows and deleted rows. Fill in `date`, `commit_message`, `state`, `year` and `basis`, and append the rows to the log with LF line endings. A new benchmark file must be added to `FILES` in the script, with the key columns used to match its rows.
