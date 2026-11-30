# 2024 verification (Nov 29, 2026)

## How it was run
- **Checks:** eight independent read-only checks, one each for:
  - analysisHQ;
  - CODEBOOK and recodes;
  - the output tables;
  - the election returns;
  - the other benchmarks and lookups;
  - figuresHQ;
  - the paper and sensitivity analyses;
  - the repo state.
- **Second round:** three more agents tried to refute the substantive findings by recomputing them from the raw files.
- **Mechanical findings:** re-checked directly in the main session.
- **Where things are:** the scripts and full reports are in the session scratchpad (`verify2024/`). This file is the durable summary.

## Verified correct
- **analysisHQ:**
  - Every per-year step runs from `YEARS`.
  - All 85 subset variables for 2024 exist in `US_ces_state_other.dta` (MD5 65eacac96ec49f73126411187da0aca7).
  - `commonpostweight` is non-missing exactly for the 49,432 post-wave respondents.
  - `cdid119_post` and `inputstate_post` are correct.
  - The CPS 2024 sample IDs equal IPUMS's own list.
  - Both anesrake runs converge.
  - The returns bind with identical schemas.
- **CODEBOOK sheet "24":**
  - Its value codes equal the .dta labels for all 46 recoded variables, plus President.
  - The cached TEXTJOIN values are present.
  - **Recompute:** every 2024 unweighted CES estimate, recomputed independently from the .dta, matches the input tables to 1e-13 with identical n. This covers national, state, and every office including 436 House rows.
- **Benchmarks:**
  - Every 2024 party and candidate benchmark recomputes exactly from the returns files.
  - The 33 Senate, 11 Governor, 10 AG and 7 SoS winner shares match certified results.
  - Spot checks against official sources match exactly: WA/MO/MT/VT AG and SoS, all GA legislative and House rows, all WI Assembly and House districts.
  - The VEP 2024 numerators, denominators (UF v0.4 plus felons) and cached rates are exact for all 51 states. National turnout is 0.644851.
  - CPS 2024: 944,897 records aged 18+, and the same rule reproduces every earlier year's count. The BLS rates match the live API.
- **Coverage:**
  - Every 2024 contest absent from the outputs has a skip row, and the skip rows come in complete CANDIDATE/PARTY pairs.
  - The 2024 cross-nominee rule table matches the skip file.
  - Coverage matches 2020 and 2022.
- **figuresHQ:**
  - A fresh re-run reproduces every output byte-for-byte.
  - 2024 appears in every by-year table and figure.
  - About 60 prose macros were recomputed independently and match.
- **Paper:**
  - All macros, `\input` paths and cite keys resolve.
  - The 2024 facts match the guide.
  - Section H matches the sensitivity results.
- **Main:** has every tracked 2024 file. The 2024 CES file and the CPS 2024 extract (gitignored) were copied into the main checkout on Nov 29.

## Outliers investigated: data features, not pipeline errors
- **Governor 2024 RMSE (8.3 vs the guide's 3.06):**
  - The guide uses `vvweight_post` and the Democratic two-party share; with that definition its 3.06 reproduces exactly. Ours uses `commonpostweight` and the winner's share.
  - The same gap exists in 2020 and 2022.
- **ND 2024 President (−22.5 weighted):** the error is already in the raw responses: 102 respondents, 24 points off unweighted.
- **2024 weighted turnout (97.2%):** `commonpostweight` gives registered non-voters near-zero weight (median 0.002).
- **Turnout denominator:** respondents who report not being registered skip CC401 in every year 2012–2024 and drop out of the denominator. This is consistent across years but not disclosed.

## Confirmed problems
See the session report of Nov 29 for the fix list and the decisions needed from JD:
- Hispanic-origin universe across years;
- the break in state-legislative write-ins;
- the turnout denominator.

## Fix list applied (JD, Nov 29, 2026: "Yes, apply fix list")
- **Paper:**
  - Table S.7 has a 2024 column (and both source variables for Hispanic origin and turnout).
  - IPUMS CPS 13.0 is cited for 2006–2022 and 14.0 for 2024 (new bib entry `flood_ipums_v14`).
  - Manuscript l.496: "in 2020 and 2024".
  - D-13: "Self-administered web questionnaires published in English."
  - The year ranges in Supp B and Supp F items 7 and 8 are updated.
  - "aged 18 and over" is added to the CPS sample-size sentences.
  - Supp C exclusions are rewritten with the current rules and counts. The D+R rule excludes 58 chamber-years and the Washington hybrid-label rule 6, plus NH 2006 House, SC 2012 House and Nebraska. This also covers the paper to-do in `pre-2024-data-bug-fixes.md` §11.
  - D-03: a paragraph on Oklahoma's canceled contests.
  - D-12: a new Supp F item 18 on the 2024 text repeating 2020's.
  - A Sonnet subagent drafted the prose.
- **figuresHQ:**
  - Table 12's note now states each source's definition (weight, share, validated voters), and its values round half up (2024 guide 2.05 → 2.1, 3.15 → 3.2).
  - The data-sources note adds Oklahoma's official count and the Pennsylvania/FEC write-in gap (D-08).
  - The Table S.2 note says "aged 18 and over".
  - Figure 3 ticks label both end years (2006, 2012, 2018, 2024).
  - Stale comments are fixed.
  - A scratch run gave 0 errors.
- **Lookup:** the 2024 Residence Duration note in `ces_weighting_stage_variables.csv` cites "2024 guide p. 57".
- **Repo:**
  - 12 `.pyc` files and 11 broken renv symlinks under `notes/2024-check-results/` are untracked, and that folder now has its own `.gitignore`.
  - CLAUDE.md "where things stand", `notes/governor-2024-returns.md`, the inventory CES file name, `data/README.md` and the root README are updated.
- **Deferred to after JD's re-run:** result-dependent sentences, for example manuscript l.692 (anesrake versus matching for the state legislature by year), whose years may change with the Nov 29 recodes.

## Evidence copy
The scratch-only source documents and scripts (about 600 MB) are copied to `~/Downloads/ces_2024_evidence_2026-11-29/` (README inside). The two raw collections they came from are `~/Downloads/2024_returns.zip` and `~/Downloads/ces_data_requests.zip`.

## Remaining items done (JD, Nov 29, 2026: "do everything except write-ins")
- **Evidence:** copied to `~/Downloads/ces_2024_evidence_2026-11-29/` (see above).
- **renv:**
  - The four packages with broken cache links (clue, janitor, munsell, snakecase) are reinstalled with `renv::repair()`. clue is now 0.3-68; CRAN no longer serves 0.3-66.
  - `renv.lock` is re-snapshotted: 45 → 174 packages, at the installed versions that produced the Nov 28–29 results. analysisHQ loads packages from a character vector, so they are snapshotted explicitly. The new `.renvignore` keeps renv's scanner out of `notes/` and `data/`.
  - Supplement C now cites stringdist 0.9.17, the version installed and used, not 0.9.15.
- **Candidate names:** `fix_suffix_position()` now handles "FIRST LAST, JR." (the 2024 House file) and lower-case suffixes ("Pallone, Frank Jr."). That fixes 182 names that `format_reverse()` was printing as "Jr. Sanford D. Bishop" or "Frank Jr. Pallone", in all years. The test is a pair of full runs, without and with the fix.
- **Paper (pre-existing):**
  - The unsupported "if anything, larger sample sizes yielded larger errors" is removed.
  - "sections A--G" → "A--H".
  - Supp A cites the manuscript heading "Conventional Post-Stratification".
  - The Supp G CPS fragment now has a subject.
- **Not done, needs JD:** the eight commits on main with Claude attribution lines (e54bc08, c955528, bedb9f4, 89bebcb, 59c9ab7, 8960657, 7912240, 3f4eb19). Removing them means rewriting main's shared history.
- **Name-fix test result:**
  - Two full runs at main ae1f96a, without and with the fix. Every numeric column in most_specific, metrics_base and national_errors is identical.
  - 658 True_Candidate rows now read correctly, and none still has a misplaced "Jr."/"Sr.".
  - Supplement C counts are updated to 4,733 contests = 3,270 exact + 1,461 string distance + 2 manual.
