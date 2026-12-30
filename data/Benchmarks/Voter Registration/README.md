# Voter registration benchmark

The benchmark is active voter registrations divided by adult citizens, by state and year, 2006–2024. `code/analysisHQ.Rmd` reads `registration_rates_by_state.csv`.

| File | What it is |
|------|------------|
| `registration_rates_by_state.csv` | The benchmark. One row per state (and DC) and year, 510 rows. 475 have a rate. |
| `eavs_registration_by_jurisdiction.csv.gz` | Registration counts by county or town, copied unchanged from the EAC workbook below. Negative values are the EAC's codes for missing answers. |
| `build_registration_benchmark.py` | Builds both files. |

## Sources

- **Registrations.** U.S. Election Assistance Commission, *EAVS Time Series*, version 2 (2026), from <https://www.eac.gov/sites/default/files/2026-09/EAVS_Time_Series_2004_2024_Appended_Labels.xlsx>. Downloaded December 29, 2026; 135,980,005 bytes; SHA-256 `2c8c0b0094950d196930dedb8cec6af973d8208d5d0c4ff6757c085270e8e4bf`. The workbook is too large for the repo and is not needed to rebuild the benchmark.
- **Adult citizens.** `../VEP_including_ineligible_felons.xlsx`, sheet `Statewide`, the same denominator as the turnout benchmark.

## Rebuild

From the repository root, with `pandas` and `openpyxl` installed:

```bash
python "data/Benchmarks/Voter Registration/build_registration_benchmark.py"
```

To also rebuild the jurisdiction file, download the workbook and add `--workbook PATH`. The script stops if the checksum differs.

## Columns of `registration_rates_by_state.csv`

| Column | Meaning |
|--------|---------|
| `Active`, `Inactive` | Registrations summed over the jurisdictions that reported them |
| `Adult_Citizens` | Denominator |
| `Coverage`, `Coverage_Basis` | Share of the state covered by active counts, measured by registrations or, where totals are also incomplete, by jurisdictions |
| `Registration_Rate` | `Active / Adult_Citizens`, a proportion. Blank if excluded |
| `Exclusion_Reason` | Why the rate is blank |

## Rules

1. Inactive registrations are left out, as the EAC recommends for registration rates (2024 EAVS report, p. 133). They are kept in the file so the alternative can be computed.
2. A state-year needs active counts covering at least 98 percent of its registrations. Where fewer than 98 percent of jurisdictions gave a total, active counts must come from at least 95 percent of jurisdictions.
3. A count of zero is treated as not reported. In 2006, for example, Alameda County, California, is entered as zero. The exceptions are places with no registered voters in New Hampshire and Wisconsin, which report by town; these are dropped. Kalawao County, Hawaii, never reports separately and is also dropped.
4. A state-year is excluded if its active registrations are fewer than its ballots cast.
5. New York 2016 is excluded because the New York City counties reported about twice their 2014 and 2018 registrations. This is the only exclusion made by hand (`KNOWN_ERRORS` in the script).
6. North Dakota has no voter registration.

Rates above 1 are kept. They occur in 11 state-years, up to 1.12 in Alaska in 2022.
