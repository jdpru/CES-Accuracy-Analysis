# Proposed changes (Nov 30, 2026; nothing applied)

JD's decisions: lift Arkansas, skip NJ 2018 State House, propose exclusions for the 39 list-mismatch races.

## 1. Returns (`proposed_return_rows.csv`, `proposed_return_edits.csv`)
Source: `collected_returns/official_candidate_returns.csv`. "Re-read" is my own read of the cited official page.

| What | Change | Check |
|---|---|---|
| MN 2008 State House | 286 rows, 2,764,289 votes | Every vote count in all 134 districts re-read on the SoS page: 0 differences. DFL 87, R 47. 138 write-in lines summed into one chamber row, as in 2010 and 2012 |
| OK 2008 State Senate | 22 rows, 333,355 votes | All 22 candidate counts re-read on the State Election Board page: 22 match. Unopposed senators are not printed, as in our other Oklahoma years |
| AR 2008, 2010 | HD76 2010 Lenderman 3,865 to 3,965; SD19 2010 write-ins 221 added; source_url on 159 rows | 158 of our 159 vote counts equal the certified archived pages; 3,965 re-read on the page |
| NY 2024 State Senate | none | Our file is right. The official amended certification differs only in the three Nassau districts (SD5, 6, 9; 32 votes), already corrected here. The earlier web agent's total was 30,000 short |

Run through `make_bp_prop_table()` and the cross-nominee check with those rows added and the six skips removed, all pass:

| Chamber-year | Benchmark D / R | CES respondents |
|---|---|---|
| MN 2008 House | 54.87 / 43.81 | 412 |
| OK 2008 Senate | 45.43 / 54.57 | 258 |
| AR 2008 House | 50.26 / 43.98 | 204 |
| AR 2008 Senate | 44.99 / 55.01 | 196 |
| AR 2010 House | 44.64 / 49.99 | 285 |
| AR 2010 Senate | 39.95 / 59.35 | 280 |

**AR 2008 Senate rests on one contested district of 18.** AR 2006 Senate (three districts) is already used.

## 2. Skip file (`proposed_skip_changes.csv`)
- Remove: MN 2008 ST_REP, OK 2008 ST_SENATOR, AR 2008 and 2010 ST_REP and ST_SENATOR (12 rows). Apply the returns first.
- Add: NJ 2018 ST_REP and NM 2006 GOV (4 rows).
- The rest are reason wording.

## 3. Races where the CES list was wrong (`proposed_contest_exclusions.csv`)
The ballot facts were checked on the web (`ballot_facts.csv`: FEC and Clerk for the federal races except CA-20 2024, Clerk only; Wikipedia for NM Governor 2006).

| Decision | Races |
|---|---|
| Exclude | 36: 35 US House districts and NM 2006 Governor. HI-2 2006 and LA-4 2014 were added on Nov 30 |
| Do not exclude | FL-16 2006 (Foley) and FL-17 2018 (Freeman): the printed names. OR-1 2008: no Republican was printed. CT 2006 Senate: false alarm. (MD-1 2012: JD said leave in on Nov 30, then exclude on Dec 2; see section 7) |

| Type | Races | Mean absolute error, unweighted | Earlier rule (`notes/2024-defect-catalog.md`) |
|---|---|---|---|
| Left out a candidate who was on the ballot | 17 | 19.5 | B4: runner-up not offered in 19 House units, "PI rule says no change is needed". CA-20 2024 was logged under it in November |
| Listed a candidate whose party had no one on the ballot | 9 | 16.0 | None for a major-party name (rule 15 covers third names, counted as other) |
| Named the wrong person for a party | 10 | 5.6 | Rule 15: in party-only items, count a wrong same-party name as that party (written for HI-2 2006). Seven are 2006 (six House, NM Governor) |

**The first and third types conflict with rules JD or the PI already set.** JD's Nov 30 purpose (exclude races where the CES got the ballot wrong) supports excluding them. The earlier rules support keeping them. The list of the 19 units was not saved, so overlap with the 17 is not confirmed beyond CA-20 2024.

- **HI-2 2006:** Hanabusa lost the September 2006 primary, 24,487 to 23,643. No recount, withdrawal or substitution found. Only Hirono and Hogue were on the November ballot. The file shows 27 respondents given Hanabusa and 25 given Hirono. Supplement C says the CES recommended counting Hanabusa as the Democrat.
- **LA-4 2014:** the CES listed Justin Ansley (D). Ansley withdrew before the primary (Ballotpedia, search excerpt); FEC 2014 shows Fleming and Lord only.
- **Size:** mean absolute error of the 36 is 14.8 points (unweighted). Removing the 35 House districts moves the House mean absolute error, CES weights, from 7.314 to 7.240 (4,277 to 4,242 contests); 2006 changes most, 7.65 to 7.21.
- **Three left out candidates who had quit but were printed** (CA-44 2018, GA-14 2020, CA-20 2024).

### How to apply
The skip file has no district key: a HOUSE row would drop the whole state. The code handles one district by hand (FL-23 2014) in three places. Proposed: save the 35 districts as `data/misc./ces_ballot_mismatch_districts.csv` (year, state, district, reason) and, where FL-23 is dropped, drop these too:
- `analysisHQ.Rmd` ~l.1012: filter `House_0622_party_accuracy` (it feeds the statewide and the 2006 district tables);
- `accuracy_utilities.R` ~l.146: filter `ces_filtered` on POST_STATE_rc and CDID_post_rc for HOUSE_PARTY_rc, every year in the list;
- `accuracy_utilities.R` ~l.508: the `next` for the candidate comparison.
The sensitivity scripts' flags and Supplement C then need the new count.

## 4. Related points
- **CT 2022 SoS** stays in (Supplement C). The other 16 Louisiana and Texas 2006 open-ballot races are not proposed.
- **Done on Nov 30 (worktree, uncommitted):** Haugen (OR-1 2008) `party_simplified` REP to OTHER and `cand_num` 2 to blank (Clerk: Independent; FEC footnote: Independent Party candidate in the general). Backup `_backup_2026-11-30d/`. Oregon 2008 R share 29.37 to 25.91, Other 9.04 to 12.51, D unchanged; no scored contest changes. Supplement C: the 2006 House item showed candidate names (57 one-candidate districts, 1,761 respondents, none chose the other party) and the HI-2 count of 25. If HI-2 is excluded, that paragraph needs rewriting.
- **Withdrawn:** MD-1 2012 LaFerla stays D: the file codes write-ins printed with a party as that party, and the CES listed LaFerla as D.
- **OR 2024 House, Kropf (HD54): not changed.** ORESTAR filings (Democrat and, as write-in nominee, Republican) and Ballotpedia say D+R; the web audit says the Sept 5 ballot directive does not. I could not read the directive (the Oregon site returned errors on every try). Either way the chamber stays skipped (8.2% or 9.7%).

## 5. Blind rebuild of the CES lists (Dec 1; `blind_lists/`, script `10_compare_blind_lists.py`)
A second agent, blind to this folder, rebuilt every US House, Senate, Governor, AG and SoS list 2006–2024 in R and compared it with our returns: 5,323 contests, every answer code, no minimum share. It did not check ballots on the web. **All 36 proposed races were found again, with the same names.** CT Senate 2006 and OR-1 2008, already "no", did not come up as mismatches. No whole list of the 36 belongs to another district or year; PA-11's Pitts was PA-16's candidate, beside the right Democrat.

| Found by the rebuild, missed or screened out by my list | Evidence | Proposal |
|---|---|---|
| WA-9 2018: Sarah Smith (D, 32.1%) not offered | FEC and Clerk: two Democrats. My script matched both Smiths to Adam Smith | exclude (same as CA-6 and CA-44 2018). Error +9.2, n=70 |
| IN-1 2016: Meyer (R) offered, no Republican printed | FEC W, Clerk "Write-in (Independent)", 17 votes. My script matched Meyer to the write-in row | exclude. Error −4.7, n=121 |
| NY-9 2008: Donohue shown as R, ran only on the Conservative line | FEC and Clerk; the 2008 CES election file puts Donohue in the Republican slot | exclude (wrong party label, rule 16, as FL-23 2014). Error −22.5, n=17 |
| DC 2018 delegate: Rimensnyder (R, 4.2%) not offered | FEC and Clerk | keep (below my 5% screen). Error +1.8, n=72 |
| TX-25 2006: Rostig | Texas SoS canvass (elchist128) and Clerk: REP, 42,975; FEC: LBT | fix our returns (`party_simplified` OTHER to REP), not a CES error |

With the three added, 39 races (38 House districts). House mean absolute error, CES weights: 7.314 to 7.230 (4,277 to 4,239).

**Open questions for JD**
- **Minor-party and independent candidates** (my list left these out): 73 scored contests from 2008 on lack a printed-party candidate with 8% or more; in 38 that candidate finished first or second. Mean absolute error of the 38 is 8.3. Two are already in the 39 (AZ-7 2012, IN-1 2016). Includes MA-1, MA-2 and NC-6 2024 (+18.5 to +19.9) and ND 2018 SoS, where the winner (Jaeger, 47.3%) was not offered (+25.7; `accuracy_utilities.R` l.1463 already scores Boschee by hand). 2006 is not counted: respondents could answer "third party".
- **Open-ballot races** (Louisiana; Texas 2006): 15 scored contests lack a D or R with 5% or more, which is the same test as the 17. 7 are 2006 party-only items; the other 8 (LA-1 and LA-2 2012, LA-5 and LA-6 2014, LA Senate 2016 and 2020, LA-3 and LA-4 2020) have a mean absolute error of 6.4.
- **Not scored or already handled:** ND, NY and KY wrong-state lists; AK Governor 2014; Begich and Petsonk blank parties (`analysisHQ.Rmd` l.789–803); OK Governor 2014.
- **Write-in flags** on OR-3 and PA-15 2006, MI-2 2012 and MI-4 2016 come from FEC labels such as "W(D)/D", a write-in primary winner; the web check settles whether the names were printed in November.

## 6. Blind web ballot check (Dec 2; `../web_ballot_check/results/`)
JD ran `web_ballot_check_prompt.md` on 76 contests (the 41 reviewed and 35 comparison races, unlabelled). Results:
- **All 36 confirmed.** In each, the printed ballot is what we said: the omitted candidate was printed (17 of 17, including the write-in primary winners Broussard, Dertinger, Conners, German, Garcia and Wirth, all printed in November); the party had nobody printed (9 of 9); the printed nominee was not the person the CES named (10 of 10). Confidence high for 26, medium for 10 (no state ballot found for OH-3, NY-22, KY-6, OH-18, PA-11, PA-15 and OH-11 2010; official returns and nominee lists agree).
- **All 35 comparison races match our returns and the CES list.** The few apparent differences are running mates and name suffixes.
- **Reviewed "no" races:** CT Senate, FL-16 2006 (Foley printed), OR-1 2008 (no Republican; Haugen Independent) and FL-17 2018 (Freeman printed after her death) confirm the "no" decisions. **MD-1 2012:** Rosen (D) withdrew Sept 10 but stayed printed; LaFerla was a write-in. The CES listed LaFerla, not the printed Rosen: the same as the withdrawn-but-printed races we exclude (GA-14 2020). JD chose to leave MD-1 in on Nov 30.

## 7. MD-1 2012 now excluded (Dec 2)
JD reversed the Nov 30 decision after the web check: MD-1 2012 is the same case as GA-14 2020 (the printed Democrat, Rosen, withdrew after the replacement deadline and stayed on the ballot; the CES left her off). The CES listed LaFerla (D), a party-endorsed write-in, but Rosen got 27.7% of the vote to LaFerla's 4.4%. Error 0.0, n=93; the decision rests on the ballot, not the error. The list is now 40 races (39 US House districts and NM 2006 Governor), in `proposed_exclusions.csv` (was `proposed_exclusions_39.csv`). Also Dec 2, JD: exclude ND 2018 SoS (the winner, Jaeger, I, 47.3%, was not offered; the pipeline scored Boschee by override) and fix TX-25 2006. The list is now 41 contests (39 US House, NM 2006 Governor, ND 2018 SoS).

**TX-25 2006 fixed (worktree, uncommitted):** `US_House_Returns_2006_2022.xlsx` row 1241, Rostig: K `party_detailed` LBT to REP, O `party_simplified` OTHER to REP (Texas SoS canvass elchist128 and Clerk: Republican, 42,975). No other cell changed (12,744 rows x 20 columns compared). Backup `_backup_2026-12-02/`. `cand_num` left blank: it is used only for Governor and President.

**Not yet decided: how to apply.** See the plan in section 8.

## 8. Plan for applying the exclusions (proposed Dec 2, not applied)
- **Record:** one tracked file, `data/misc./ces_ballot_mismatch_exclusions.csv`, one row per contest: year, state, office, district (blank for statewide), type, what the CES listed, what was on the ballot, sources, decision date. It holds the 41 plus FL-23 2014 (now hard-coded in `accuracy_utilities.R`) and, if JD agrees, AK 2014 Governor (now in the skip file). Not `skip_conditions_final.xlsx`: it has no district column, so a House row would drop the whole state, and its rows are about the returns, not the CES list.
- **Code:** analysisHQ reads the file; one helper drops each contest from both the CES respondents and the returns, at the two places FL-23 is dropped now (`accuracy_utilities.R` about l.143 and l.504). Remove the ND 2018 SoS entry from `candidate_benchmark_overrides` (10 overrides become 9; manuscript l.768 and l.838 say 10). Respondents stay in every other estimate.
- **Re-run:** analysisHQ, figuresHQ, sensitivity (drop now-moot `suppC_list_mismatch` flags in `build_flags.py`, such as HI-2).
- **Supplement C:** a table generated from the CSV by figuresHQ, plus a paragraph defining the four types and reporting the test (left-out races: 29.5% chose other, did not vote in this race or not sure, vs 4.5% in races with a complete list). Rewrite the HI-2 paragraph (l.359) and the FL-23 sentence (section G, l.758) to point to the table. Say which near-cases were kept and why (minor-party candidates not offered, open-ballot LA/TX races, DC 2018).
- **Main text:** one or two sentences in Measuring Error with the count and the test result, drafted by a Sonnet subagent.
