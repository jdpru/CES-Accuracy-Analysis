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
