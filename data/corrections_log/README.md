# Benchmark corrections log

`benchmark_corrections_log.csv` lists every cell-level change to the benchmark input files since each was first tracked in git (Jan 2, 2026), with the Nov 27, 2026 fixes in commit 906458f. Rows with commit = `WORKTREE` are not committed yet.

Files covered: the five Election Returns files (State legislative/constitutional, Governor, President, US House, US Senate), `CES_Reported_Errors.xlsx`, `skip_conditions_final.xlsx`, and `mixed_in_special_election_candidates.xlsx`.

Columns:
- `date`, `commit`, `commit_message`, `file`.
- `change`: `changed` (one cell), `row added`, `row deleted`, or `file added` (first tracked version; the baseline).
- `state`, `year`, `row_key` (identifying fields of the row), `column`, `old_value`, `new_value`.
- `old_row_full` / `new_row_full`: the whole row, for added and deleted rows.
- `basis` and `official_source_url`: filled for the Nov 27 changes only. URLs come from the verification records kept in the repository's history (tag `archive-2026-12-05`, folder `notes/`). Older commits carry only the commit message.
- `row_source_or_note`: the row's own `source_url`/`source`/`notes`/`Reason` cell.

How rows are matched between versions: exact row first, then progressively looser keys (e.g. state + date + district + candidate). A row whose key fields all changed at once (the CT rows moved to another year that also had their label cleaned, IA 2006 Hartsuch moved to SD41) appears as one `row deleted` plus one `row added` instead of a `changed` line. `total_votes` changes have no effect on results (the pipeline recomputes totals).

Large entries that are reformatting, not data changes: 9f8cd5b US Senate (source URLs and party_detailed spellings), d302a76 special-election list (rebuild of the list).

`corrections_log_diff.py <file> <commit> <parent>` (in this folder) produces the per-commit diffs that make up the log.
