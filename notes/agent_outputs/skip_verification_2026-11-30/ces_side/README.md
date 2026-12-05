# CES-side skip verification (Nov 30, 2026)

Prompt: `../skip_verification_ces_side_prompt.md`. Input: `../skip_rows_to_verify.csv` (522 skipped contests). Returns and skip file as committed at main 2d03f46; the run first used 9d33dd8, and every output file came out identical at both. Nothing outside this folder was edited.

## Result

**Read [WEB_COMPARISON.md](WEB_COMPARISON.md) first. It updates this file after the web check: Minnesota 2008 House and Oklahoma 2008 Senate are not supported (I had counted "no rows in our file" as support), the Arkansas decision is open again, several special-election reasons changed, and 61 kept contests have a CES list that does not match the ballot.**

| `supports_skip` | Rows | Which |
|---|---|---|
| yes | 515 | everything else |
| no | 6 | Minnesota 2008 State House; Oklahoma 2008 State Senate; Arkansas 2008 and 2010, State House and State Senate |
| needs_decision | 1 | DC 2006 US House |

"Yes" has a limited meaning for the election-fact categories (no regular election, not an elected office): our returns hold no contest to compare and nothing in the CES data contradicts the skip. Whether the election took place is the web agent's question.

### Skips the data does not support
- **Arkansas 2008 and 2010, House and Senate** (reason: "Data is not available"). The file has Ballotpedia counts for every contested district:

  | Chamber-year | Districts with votes | Votes | CES respondents |
  |---|---|---|---|
  | 2008 House | 28 of 100 | 302,888 | 204 |
  | 2008 Senate | 1 of 18 | 36,814 | 196 |
  | 2010 House | 39 of 100 | 322,824 | 285 |
  | 2010 Senate | 7 of 17 | 180,544 | 280 |

  - The single-candidate districts have no votes. Used Arkansas years have the same gap: districts with votes are House 32 in 2006, 54 in 2012, 38 in 2014 and 34 in 2016; Senate 3, 18, 4 and 5.
  - Those years cite the Secretary of State; 2008 and 2010 cite Ballotpedia only. No rule as written covers the skip.
  - **JD's decision (Nov 30, 2026), made before the web check: keep all four skipped.** `supports_skip` stays `no`, because that column records what the data show against the stated reason. Only the reason wording is proposed for change.

### Needs a decision
- **DC 2006 House.** Confirmed: 1 of 18 DC respondents answered v4015. The rules set no minimum number of respondents. The smallest state-year the analysis keeps is Oregon 2006 State House (9).

## Thresholds (`threshold_recheck.csv`)
- **No skip fails its rule.** All 59 D+R cross-nominee skips and all 6 Washington skips meet the 1%-or-flip rule. `check_cross_nominee_rule()` passes for all four state offices.
- **Write-ins are in the denominator.** `total_votes` in the rule table equals the sum of every row, the chamber-wide write-in rows included, for every chamber-year.
- **Closest to 1%:**

  | Chamber-year | Share now | Write-in votes needed to fall below 1% |
  |---|---|---|
  | NY 2024 Senate | 1.008% | 61,648 |
  | NY 2020 Senate | 1.023% | 174,029 |
  | NY 2008 House | 1.038% | 219,359 |
  | NY 2024 House | 1.080% | 577,269 |
  | NY 2022 Senate | 1.119% | 632,626 |
  | NY 2008 Senate | 1.176% | 1,069,235 |
  | OR 2020 House | 1.228% | 498,024 |

  NY 2010 Senate is 0.806% and skipped only because it could flip the 0.439-point margin. More write-ins cannot change that: the share and the margin fall together.
  - Write-ins now in those denominators: NY 2024 Senate 23,133 and NY 2024 House 30,082; none in the others in the table.
- **Cited numbers that are stale:** one. NY 2014 Senate (a "Not excluded" reason, not a skip) cites 0.79%; it is now 0.784%.
- **Reasons that cite no share:** NH 2006 House (37 candidates, 7.139%), WA 2012 Senate (1.639%), WA 2016 House (4.771%), WA 2016 Senate (6.648%). WA 2016 reasons also name only one label each; the returns have three in the House (Independent Dem., Independent Rep., GOP/Independent) and two in the Senate.
- **Two wordings to know about.**
  - NH 2006 House says "cross-filed", so check 2 of `check_cross_nominee_rule()` does not read that row.
  - WA 2020 Senate's cited 0.57-point margin counts Reynolds as R. Among all other candidates the margin is 2.169, and the skip rests on the 1% test (1.598%).
- **SC 2012 House petition share:** 6.241% (26 rows, 99,237 of 1,590,046); margin 22.073. The rules give this skip no numeric test.

## Stale reasons: the 23 `only_special_elections` rows (`only_special_detail.csv`)
- All 23 are supported under the only-specials rule. The returns hold 1 to 4 contests each (none for MN 2024 Senate), against 36 to 122 in the chamber's largest year in our file. No row in these chamber-years is on the removal list now.
- The CES asked a statewide item with no names and no legislative district. MN 2024 Senate was not asked. Respondents come from across the state (`respondents_by_congressional_district`). If districts were equal in size, 3 to 29 respondents per chamber-year would live in a contested district.
- The 13 "mixed-in special election" reasons are false now (those candidates are in the returns). `proposed_skip_changes.csv` replaces them, and the four Mississippi reasons, with "Election did not occur in this year (only a special election in District N)". The other six reasons are accurate.
- **Kansas 2014 State Senate** is in the no-regular-election category, but the returns hold two contests (D35, D37). Its reason should read like Kansas 2010.
- **Some of these contests may not be November contests.** Their vote totals are far below the same district's regular-year median:
  - AL 2020 D49 (0.24 times the median);
  - SC 2022 D31 (0.26);
  - MS 2020 D88 (0.28) and MS 2018 D60 (0.29);
  - MN 2018 D54 (0.37), MS 2020 D66 (0.38), MS 2018 D77 and MS 2022 D119 (0.39), VA 2022 D89 (0.40), MS 2020 D37 (0.42).

  Their dates were not checked here. The skips hold either way.

## CES-only skips
- **AK 2014 Governor: supported.** Every one of the 88 respondents was shown "Bryon Mallott" (D, 16 chose) and Gerald Heikes (R, 4). Other was chosen by 43 of 63; among the open-text answers, 24 are variants of Walker and 15 of Parnell. Neither shown name is in our November returns. That they were primary candidates is general knowledge, not something the repo shows.
- **ND 2022 SoS: supported.** Chelsea Clark and Frank LaRose are Ohio's candidates.
- **LA 2018 SoS: the skip has no effect.** The CES did not ask it (588 of 588 blank). Our returns rows are the November 6 field, all flagged special, so the stated December reason does not describe the data.
- **DC 2006 House:** above.

Other state's names, not known from the reasons:
- **NY 2022 SoS:** North Dakota's candidates (Powell, Howe); 2,551 answered.
- **KY 2018 AG and SoS:** Kansas's candidates. 433 and 427 answers, of which 188 each are the 2018 straight-ticket fill-in.

## Other proposed reason changes (`proposed_skip_changes.csv`, 142 skip-file rows, nothing applied)
- **DC 2016 AG** says "Not elected position", but our returns hold DC AG contests in 2014, 2018 and 2022.
- **SoS in OK and TX (2012, 2016), DE, VA and NH (all years)** say "Election did not occur in this year", but our returns hold no SoS contest for those states in any year. For the web agent to confirm.

## Inverse check (`inverse_check.csv`, report only)
- **NJ 2018 State House is kept, and should be read against the only-specials rule.** The returns hold 7 of 40 districts (5, 15, 22, 32, 34, 36, 38); 913 respondents answered. NJ 2018 Senate and NJ 2020 and 2022 House are skipped for the same situation.
- **No kept contest shows another state's names or a mixed special-and-regular list.** State-legislative items never show names, so this is about the federal offices, Governor, AG and SoS.
- **Major-party names not in our November returns for the contest: 23,** plus PA-11 2006, where the CES showed the PA-16 incumbent.
  - The two statewide ones are NM 2006 Governor (Damron) and CT 2022 SoS (Harris); the other 21 are US House districts.
  - 2006 is scored by party only.
  - Whether each was a primary, withdrawn or never-nominated candidate was not determined.
- **SC 2012 State Senate is kept.** It has 10 petition-labelled rows (3.848%); seven of them have no D or R line (3.529%). The House is skipped at 6.241%.
- **Washington:** 2010, 2012 and 2020 House hybrid labels are below the rule. The second pass notes that counting labels that are not "Independent"-type would put 2008 House at 1.123%, 2024 House at 1.785% and 2024 Senate at 3.094%. The Nov 28 decision covers Independent-type labels only.
- **Asked of nobody though our returns hold the contest (14),** so nothing is compared. KS 2018 AG and SoS and OH 2022 SoS are the contests whose names went to Kentucky and North Dakota.

## Method
- **Universe.** Self-reported noncitizens dropped, post-election state, and the 2018 straight-ticket fill-in, as in `analysisHQ.Rmd`. My counts equal `respondents_2006_2022.parquet` in 3,108 of 3,111 state-year-offices. The other three are the ones the Rmd patches by hand (OK 2014 Governor, WV 2020 AG, AK 2022 House).
- **The input file's `ces_respondents_answering` groups by pre-election state.** The analysis uses post-election state, so 242 of 492 pre-2024 input counts differ, by at most 8 respondents. The 2024 rows were blank in the input and are filled here.
- **Thresholds.** `scripts/01_thresholds_and_returns.R` evaluates the returns chunk of `analysisHQ.Rmd` itself and calls `make_bp_prop_table()` and `cross_nominee_rule_table()`. Removal key: state, office_district, candidate, year.
- **Names.** Matched on surname and given name with a spelling fallback (`scripts/matching.py`).
- **`ces_items_offered.csv`** uses `no_name_offered` where the CES showed parties only, and `ces_skip_assessment.csv` uses `not_asked` where no respondent answered. Neither value is in the prompt's list.
- **"There was no race for this office"** (2010 on) is quoted as corroboration only. Median share in kept state-years is 2 to 4%; in the no-regular-election rows it is 24 to 32%.

### CES variables
| Year | State House / Senate | AG / SoS | Governor / US Senate / US House | Names shown |
|---|---|---|---|---|
| 2006 | v4020 / v4021 | v4017 / v4018 | v4013 / v4014 / v4015 | v5001–v5012 (Gov, Senate, House) |
| 2008 | CC414_1 / CC414_2 | not asked | CC413 / CC411 / CC412 | V601–V603; the 2008 election file |
| 2010 | CC413d / CC413c | CC413a / CC413b | CC411 / CC410a / CC412 | V533–V576_post |
| 2012, 2014 | CC413d / CC413c | CC413a / CC413b | CC411 / CC410b / CC412 | GovCand, SenCand, HouseCand `_post` |
| 2016 | CC16_413d / c | CC16_413a / b | CC16_411 / 410b / 412 | same |
| 2018 | CC18_413d / c | CC18_420a / b | CC18_411 / 410b / 412 | same, plus AttCand, SecCand |
| 2020 | CC20_415d / c | CC20_414a / b | CC20_413 / 411 / 412 | same |
| 2022 | CC22_415d / c | CC22_414a / b | CC22_413 / 411 / 412 | same |
| 2024 | CC24_415d / c | CC24_414a / b | CC24_413 / 411 / 412 | same |

State-legislative items never show names. AG and SoS items show names from 2018 on.

## Second pass (`second_pass/`)
A separate agent, blind to these results, recomputed everything from the raw files in R. It reimplemented the rule instead of calling the analysis's functions. It covered the four "no" rows, DC 2006, the CES-only and wrong-state rows, a sample of the only-special rows, and every threshold.
- **Thresholds:** 575 of 575 values agree (73 chamber-years; `second_pass/agreement_thresholds.csv`). One first-pass value was corrected because of it: the SC 2012 House D-R margin was 22.511 without the fusion rule and is 22.073 with it. Agreement is after that fix.
- **The four "no" rows:** answer counts, districts with votes, rows, vote totals and party shares all agree.
- **Named-item counts:** all agree. For KY 2018 the second pass counts raw answers (245, 239); adding the 188 fill-ins gives 433 and 427. It also found that one of the 33 Arkansas 2006 House labels is a typo of District 2.

## Not checked
- Election facts (held or not, elected or appointed, dates, who was nominated): the web agent's job.
- Respondents' legislative districts. The CES has congressional district, county and ZIP only.
- Primary status of any offered name.
- VT SoS 2012 and 2016: skipped on main (3382dd3) after the input file was made, so they are not among the 522. The rule table does exclude both (Condos, 86.586% and 89.383%).

## Unrelated, for follow-up
- 296 candidate names in the 2006–2023 returns file have garbled accents ("Ra√∫l Labrador", ID 2022 AG).
- AR 2006 House "StateRepresentative District 2" is a label typo that splits one district in two.

## Files
`ces_items_offered.csv`, `ces_skip_assessment.csv`, `threshold_recheck.csv`, `proposed_skip_changes.csv`, `inverse_check.csv`; extra: `only_special_detail.csv`, `second_pass/`. Run order: `scripts/01` to `05` (01 and 02 take a work folder).
