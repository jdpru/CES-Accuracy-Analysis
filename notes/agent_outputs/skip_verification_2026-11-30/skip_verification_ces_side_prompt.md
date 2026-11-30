# Prompt 2 of 2: check every skipped race against what the CES data shows (Claude Code, in the repo)

Run this in Claude Code at the repo root (`CES Accuracy Analysis`). It needs no web access. Its input is in the repo: `notes/agent_outputs/skip_verification_2026-11-30/skip_rows_to_verify.csv`, with 522 skipped contests, one row per state, year and office.

---

You are checking the study's exclusion list, `data/misc./skip_conditions_final.xlsx`. The study compares CES respondents' reported votes with official November returns. Some state-year races are skipped. We are worried some are skipped unnecessarily.

A separate web agent is checking the official election facts behind each skip: whether an election was held, whether the office is elected, and who was nominated. Your job is the part only the data can answer: what the CES actually asked and showed respondents, and whether the numbers behind each data-based skip still hold.

**Don't edit any data file, the skip file, or `code/analysisHQ.Rmd`;** another session is working there. Write findings and proposed changes to `notes/agent_outputs/skip_verification_2026-11-30/ces_side/`.

## Where things are
- **CES data:** `data/CES Data/*.dta`, 2006–2022. If you can find the 2024 CES file in the repo, use it too; otherwise mark 2024 `not_checked`.
- **Respondent-level answers:** the recoded `*_PARTY_rc` and `*_CANDIDATE_rc` answers are in `sample_size_analysis/extract/respondents_2006_2022.parquet` (also `.rds`). The raw candidate-name and party variables the CES showed respondents are in the `.dta` files; their names change by year, so use the CES guides or codebooks.
- **How the analysis builds its races:** see `code/analysisHQ.Rmd` (read only) and `code/utilities/election_return_utilities.R` (`make_bp_prop_table()`, `check_cross_nominee_rule()`).
- **Returns:** `data/Benchmarks/Election Returns/State_Legislative_and_Constitutional_Offices_2006_2023.xlsx` and `_2024.xlsx`, plus the federal and governor files.
- **Supporting files:**
  - `data/misc./mixed_in_special_election_candidates.xlsx`, the rows removed from the returns;
  - `data/misc./cross_nominee_party.xlsx`;
  - `notes/agent_outputs/dr_cross_nominees_inventory.csv`.
- **Background:** `notes/pre-2024-data-bug-fixes.md`, sections 10–12, for how the skip rules evolved.

## Tasks
1. **What the CES showed, for every skipped contest.** For each state-year-office in the input (and each district, for legislative races), record:
   - the candidate names and parties the CES offered respondents;
   - how many respondents answered, and how the answers split: each candidate, "Other", "Not sure", and "didn't vote in this race".

   Then match each offered candidate to our returns. Classify the match:
   - `regular` (a November regular-election candidate);
   - `special` (a November special-election candidate);
   - `primary_only`;
   - `other_state`;
   - `not_in_returns`.
2. **Classify the CES item for each skipped contest:**
   - `no_names_offered`;
   - `regular_only`;
   - `special_only`;
   - `mixed_special_and_regular`: in one district's list, or across the state's lists;
   - `primary_candidates`;
   - `wrong_candidates`.

   Say whether the classification supports the skip under the rules below.
3. **Recompute every data-based threshold from the current returns,** using the analysis's own code path. Apply the mixed-in removal list first. Count the chamber-wide write-in rows in the denominator, as the analysis does; check whether it does.
   - **D+R cross-nominees:** skip when they hold at least 1% of the chamber vote, or enough to flip the D−R margin.
   - **Washington party-preference labels:** the same 1%-or-flip test.
   - **SC 2012 petition share.**

   Several cross-nominee skips sit just above 1%:

   | Chamber-year | Share |
   |---|---|
   | NY 2020 Senate | 1.02% |
   | NY 2024 Senate | 1.01% |
   | NY 2008 House | 1.04% |
   | NY 2024 House | 1.08% |
   | NY 2022 Senate | 1.12% |
   | NY 2008 Senate | 1.18% |
   | OR 2020 House | 1.23% |

   Write-in rows are still being added to the returns, so report each share to three decimals, and how many write-in votes would push it below 1%.

   List every skip whose cited number no longer matches the current data, and every skip that no longer meets its rule.
4. **Stale reasons.** 13 skip rows say "Election removed because all candidates for this race were mixed-in special election candidates". Since Nov 27, November specials in seats with no regular race are no longer removed, so those candidates are back in the returns. For each of these chamber-years, and for the rest of the 23 rows in category `only_special_elections`:
   - list the contests in our returns;
   - list what the CES offered;
   - list the respondents who answered, and from which districts.

   Then propose an accurate reason, or say the skip is unsupported.
5. **CES-only skips:**
   - DC 2006 House: count the respondents.
   - AK 2014 Governor ("CES has primary candidates but not general"): show the names offered.
   - ND 2022 SoS (Ohio names): confirm.
   - Louisiana 2018 SoS: what the CES asked.

   For each, say whether the data supports the stated reason.
6. **Inverse check (report only, don't propose fixes).** List contests that are *not* skipped where the CES offered a mixed special-and-regular list, primary candidates, or another state's names. These are the same problem in the other direction.

## Rules to apply (as written; don't substitute your own)
- **Elections.** Compare only regular November general elections. Skip a chamber-year whose only contests were specials. Exclude same-day specials for a seat that also had a regular race. Include a November special in a seat with no regular race when the chamber held regular elections that year.
- **CES items.** Skip a race when the CES item can't be matched to the November contest:
  - wrong state's candidates;
  - primary candidates;
  - a mix of special and regular candidates that makes it impossible to tell which contest a respondent voted in.
- **Thresholds.** D+R cross-nominees and Washington party-preference labels: 1% of the chamber vote, or enough to flip the D−R margin.

## Output (in `notes/agent_outputs/skip_verification_2026-11-30/ces_side/`)
1. **`ces_items_offered.csv`**, one row per state-year-office-district-candidate offered. Columns:
   - `state`, `year`, `office`, `district`;
   - `ces_variable`, `candidate_shown`, `party_shown`;
   - `n_chose`, `match_class`, `returns_candidate`, `returns_votes`.
2. **`ces_skip_assessment.csv`**, one row per input row. Columns:
   - `state`, `year`, `office`, `category`;
   - `ces_item_class`, `n_answered`, `answer_split`;
   - `supports_skip` (yes/no/needs_decision), `why`.
3. **`threshold_recheck.csv`**. Columns:
   - `state`, `year`, `office`, `rule`;
   - `share_cited_in_reason`, `share_now`, `dr_margin_now`;
   - `still_meets_rule`;
   - `writein_votes_to_drop_below_1pct`.
4. **`proposed_skip_changes.csv`**: proposed edits only, not applied. Columns:
   - `state`, `year`, `race`;
   - `current_skip`, `proposed_skip`;
   - `current_reason`, `proposed_reason`;
   - `evidence`.
5. **`inverse_check.csv`**.
6. **`README.md`**: method, the CES variables used each year, every skip the data does not support, and what you could not check.

Show your code in `scripts/` in the same folder. A second, independent pass should recompute the counts in tasks 1–3 for every row you mark `supports_skip = no` and report agreement.
