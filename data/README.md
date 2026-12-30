# Data directory

This folder holds all inputs for the CES Accuracy Analysis. Most large or external datasets are not in the repo; see below for where to get them and how they are used.

## Directory layout

| Directory | Purpose |
|-----------|---------|
| **CES Data/** | CES common-content microdata (Stata `.dta`) by year. **Not in repo**—must be downloaded. |
| **Benchmarks/** | Election returns and demographic/turnout benchmarks used to evaluate CES accuracy. |
| **misc./** | Auxiliary files: recoding helpers, exclusion lists, and one-off CES files. |
| **corrections_log/** | `benchmark_corrections_log.csv`: every cell-level change to the benchmark files above since they were first tracked, with the reason for each; the script that builds it. See its README. |
| **IPUMS CPS Artifacts/** | CPS extract metadata and downloads from the IPUMS API. **Not in repo**—created when you run the IPUMS chunk in `analysisHQ.Rmd`. |

---

## CES Data/

Cooperative Election Study common-content files, one per year. Required for the main analysis.

**You must download these yourself.** See the [main README](../README.md#download-ces-data) for links (CES Dataverse and Tufts). Place each file in `data/CES Data/`. `download_ces_data.sh` (in this folder) fetches the 2006–2022 files from Dataverse, checks each against a pinned MD5, and links the 2018 file to the name below; the 2024 file must be downloaded by hand. Filenames must match what is loaded in the **CES Datasets** chunk of `code/analysisHQ.Rmd`:

| Year | Expected filename |
|------|--------------------|
| 2006 | `cces_2006_common.dta` |
| 2008 | `cces_2008_common.dta` |
| 2010 | `cces_2010_common_validated.dta` |
| 2012 | `commoncontent2012.dta` |
| 2014 | `CCES14_Common_Content_Validated.dta` |
| 2016 | `CCES16_Common_OUTPUT_Feb2018_VV.dta` |
| 2018 | `cces18_common_vv.dta` |
| 2020 | `CES20_Common_OUTPUT_vv.dta` |
| 2022 | `CCES22_Common_OUTPUT_vv_topost.dta` |
| 2024 | `US_ces_state_other.dta` (CES 2024 Common Content, Dataverse doi:10.7910/DVN/X11EP6, Release 2; the .dta from Dataverse version 9.0, published Sep 5, 2025, saved under this name; MD5 65eacac96ec49f73126411187da0aca7) |

CES sometimes releases updated versions; if filenames change, update the paths in `analysisHQ.Rmd` to match.

---

## Benchmarks/

Reference data used to compute election accuracy (e.g., vote shares, turnout).

### Benchmarks/Election Returns/

| File | Description |
|------|-------------|
| `President_Returns_2008_2020.xlsx` | Presidential election returns by state |
| `Governor_Returns_2006_2022.xlsx` | Gubernatorial returns |
| `US_Senate_Returns_2006_2022.xlsx` | U.S. Senate returns |
| `US_House_Returns_2006_2022.xlsx` | U.S. House returns |
| `State_Legislative_and_Constitutional_Offices_2006_2023.xlsx` | State legislative and constitutional office returns. Write-in votes not listed by name are held in one chamber-wide row per chamber-year ("All districts (write-in and scattering votes)"); see `misc./writein_full_pass/` |
| `*_2024.xlsx` (President, Governor, US_Senate, US_House, State_Legislative_and_Constitutional_Offices) | 2024 rows for each office, same columns as the multi-year file; `analysisHQ.Rmd` binds each onto its multi-year file |

Loaded in `analysisHQ.Rmd` from `data/Benchmarks/Election Returns/` (one `returns_dir` for all five offices).

### Other files in Benchmarks/

| File | Description |
|------|-------------|
| `VEP_including_ineligible_felons.xlsx` | Turnout benchmark read by `analysisHQ.Rmd`: ballots counted divided by McDonald's voting-eligible population with ineligible felons added back (UF Election Lab v1.2 for 2006–2022, v0.4 for 2024; official AL, OK and TN numerators for 2024). Sheets `Statewide`, `National`, `Felon Add-Back`, `Sources & Notes`. |
| `Voter Registration/` | Registration benchmark read by `analysisHQ.Rmd`: active registrations (EAC Election Administration and Voting Survey) divided by the same adult-citizen denominator as turnout. Holds the rates, the county and town counts behind them, the script that builds both, and a README with sources and exclusion rules. |
| `VEP_Turnout_Rates.xlsx` | VEP turnout rates for 2006–2022 without the felon add-back; not read by the current pipeline. |
| `VAP_Turnout_Rates.xlsx` | VAP turnout rates (national and statewide); not read by the current pipeline. |
| `Historical_State_Population_by_Year.xlsx` | State population by year for benchmarking. |

Sources: Ballotpedia and other providers (see [Acknowledgments](../README.md#acknowledgments) in the main README).

---

## misc./

Auxiliary inputs used for recoding, filtering, or special cases.

| File | Used for |
|------|----------|
| `skip_conditions_final.xlsx` | Skip-logic / recoding rules (read in `analysisHQ.Rmd`) |
| `ces_2006_residence_answers.xlsx` | How the typed 2006 residence-duration answers were coded: one row per distinct answer that was not a plain number, had 12 or more months, was a calendar year, or was longer than the respondent had been alive, with the rule applied and the number of people. Street addresses are hidden. Read by **analysisHQ.Rmd**. |
| `ces_ballot_list_errors.csv` | One row per contest whose CES candidate list did not match the general-election ballot: whether it is excluded (only when the winner was not listed; JD, Dec 3, 2026), whether the winner was listed, the type, what the CES got wrong, the CES list, the returns, sources and decision. Read in `analysisHQ.Rmd` (excluded statewide rows are added to the skip conditions, excluded US House rows are dropped by district) and in `sensitivity_analyses/build_flags.py` (kept rows are flagged `suppC_list_mismatch`). Built by `notes/agent_outputs/skip_verification_2026-11-30/ces_side/scripts/12_build_exclusion_file.py` (in tag `archive-2026-12-05`) |
| `mixed_in_special_election_candidates.xlsx` | Special-election candidates dropped from the state legislative returns: specials for seats that also had a regular race that day, and specials held on dates other than the November general (Supplementary Material section C) |
| `NC_responents_incorrect_CD.csv` | North Carolina respondents with incorrect CD (exclusion/flagging) |
| `2008 CCES Election File (House and Senate).csv` | 2008 CES election file used in the pipeline |
| `cross_nominee_party.xlsx` | Party assigned to each D+R cross-nominee in kept chamber-years (read by `make_bp_prop_table`) |
| `ces_weighting_stage_variables.csv` | Stage at which each variable entered the CES sample design and weights, by year (Table 3; read by `analysisHQ.Rmd` and `figuresHQ.ipynb`) |
| `bls_cps_response_rates.xlsx` | BLS CPS household response rates, series LNU09300000 (Table S.2; read by `figuresHQ.ipynb`) |
| `CES_Reported_Errors.xlsx` | RMSEs reported in the CES guides (Table 12; read by `figuresHQ.ipynb`) |
| `writein_full_pass/` | Audit record of the state legislative write-in votes added on Dec 6, 2026: every official write-in line used, with its source, the netting against write-ins already in the returns, the special-election review, and the scripts that changed the returns. Not read by the pipeline. See its README. |

Other files in `misc./` may be for reference or side analyses and are not necessarily read by the pipeline.

---

## IPUMS CPS Artifacts/

Used by the **ipumsr** R package when pulling Current Population Survey data via the IPUMS API. The **CPS Datasets** section of `analysisHQ.Rmd` defines extracts, submits them, and downloads results into `data/IPUMS CPS Artifacts/` when that folder has no extracts; otherwise it reads the files already there. You need a free [IPUMS API key](https://developer.ipums.org/docs/v2/get-started/) in the `IPUMS_API_KEY` environment variable (`ipumsr::set_ipums_api_key("your key", save = TRUE)`). Alternatively, you can download CPS data manually from [IPUMS CPS](https://cps.ipums.org/cps-action/variables/group) and place the `.xml` and `.dat.gz` files in that folder.

Contents of this folder (e.g. `.xml`, `.dat.gz`) are gitignored; only the directory structure is kept in the repo. Extracts in use: `cps_00395`–`cps_00404` (2006–2024, one per year, IPUMS CPS version 14.0, extracted Dec 29, 2026; 2024 uses the 12 basic monthly samples `cps2024_01s`, `02b`–`05b`, `06s`–`12s`). They hold the same records and variables as the earlier extracts `cps_00367`–`cps_00375` (version 13.0) and `cps_00394`, plus marital status (`MARST`). The only other difference is in two person identifiers the analysis does not use (`CPSIDP`, `CPSIDV`), for 49 records in September 2022. Keep only one extract per year in this folder.
