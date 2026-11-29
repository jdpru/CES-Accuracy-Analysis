# Maryland November general elections: 2010 and 2014

**Our file is Election Day only for all 639 ballot candidates. Klarner matches every final candidate vote count; its raw chamber totals also include write-ins.** Across these four chamber-years, the missing early, absentee and provisional votes total 2,168,110 candidate marks. These are not unique voters.

| Year | Office | Contests | Ballot candidates | Official D | Official R | Official Other | D+R joint nomination | Official named total | Write-ins (excluded) |
|---|---|---|---|---|---|---|---|---|---|
| 2010 | State House | 65 | 252 | 2,387,895 | 1,417,361 | 15,646 | 0 | 3,820,902 | 7,930 |
| 2010 | State Senate | 47 | 75 | 1,033,758 | 673,150 | 0 | 0 | 1,706,908 | 16,168 |
| 2014 | State House | 67 | 234 | 2,084,596 | 1,420,194 | 12,404 | 0 | 3,517,194 | 13,108 |
| 2014 | State Senate | 47 | 78 | 947,240 | 655,037 | 2,285 | 0 | 1,604,562 | 10,161 |

## Vote-type test

| Year | Office | Ours = Election Day | Early omitted | Absentee omitted | Provisional omitted | Total omitted |
|---|---|---|---|---|---|---|
| 2010 | State House | 3,117,475 | 470,331 | 178,093 | 55,003 | 703,427 |
| 2010 | State Senate | 1,401,669 | 202,254 | 76,787 | 26,198 | 305,239 |
| 2014 | State House | 2,715,260 | 649,038 | 106,283 | 46,613 | 801,934 |
| 2014 | State Senate | 1,247,052 | 286,614 | 47,220 | 23,676 | 357,510 |

For each candidate, the all-method state return equals Election Day + early voting + the state's combined absentee/provisional figure. Independently, the 24 Maryland jurisdictions’ county canvass CSVs in each year sum to the same total and split the combined figure exactly: all first and second absentee counts, plus the third absentee count where reported in 2010, and the separate provisional count. The county data reproduce **all 888 state result lines**, including write-ins. For example, in 2010 House 1A, James R. “Smokey” Stanton had 2,740 Election Day, 358 early, 219 absentee, and 16 provisional: 3,333 final. Ours reports 2,740; Klarner reports 3,333.

The state legislative district download is itself a trap: for these four chambers its legislative-district columns sum to **Election Day only**, for every line. The state’s using-election-data instructions explain why pre-2020 precinct-level files cannot provide the other votes. We verified the numerical equality to our dataset; the audit does **not** establish which upstream file or process our compiler used.

## Districts, parties and reconciliation

House seats were grouped into 65 actual contests in 2010 and 67 in 2014, not 47. Each elected 141 delegates. The Senate elected 47 members from 47 districts each year. The state index was compared against every extracted contest identifier. Original alphanumeric subdistricts are retained. County-residency conditions are not extra seats or separate elections. Every ballot candidate is counted once, including losing candidates and all candidates in multi-member races. No seat divisor was applied.

Named totals exclude every state-flagged write-in, including identified people. D and R use the official Democratic and Republican labels. Other includes only ballot candidates outside those parties. D+R is an exclusive dual-nomination bucket, **not** the sum of D and R; no dual nominees were listed. Independent checks of both parties’ state primary winner files found zero Democratic/Republican co-winners in the same contest and no major-party general-election candidate matching an opposite-party primary winner. See **maryland_nominations.csv** for the exact-name checks and exceptions. No individual nomination petitions or paper ballots were inspected. No write-in vote is assigned to Other. Per-contest write-in counts include named write-ins plus Other Write-Ins; district detail distinguishes them. Our file omits all write-ins. Klarner’s candidate records plus its write-in/scattering entries reproduce the final all-line figure for each of the 188 parent-district comparisons. Its published chamber percentages therefore need not equal named-candidate percentages even when candidate counts match exactly.

Source-label exceptions: Our 2010 House 4A row calls Scott L. Guenthner “Unity”; Maryland says “Unaffiliated”. Our 2014 unaffiliated ballot candidates use “Independent Not Affiliated”. The official label is retained throughout. Klarner labels the 2010 House 11 vote count of 13,647 “smith, stephanie j”; the official Republican candidate is **Steven J. Smith**. Klarner also renders the surname of Senate 3’s Ronald N. Young as “nelsonyoung” in both years. Both input names and original party labels accompany every candidate row so nickname, suffix and other string variations remain verifiable. Three HTML name fields display “Pe?a”; the state’s Latin-1 CSV confirms Peña for Maria Peña-Faustino and Joseline Peña-Melnyk.

**Verdicts apply to the entire official contest.** Maryland has 225 `klarner_correct` contests and one `both_wrong` contest (2010 House 11: our vote counts omit methods and Klarner identifies a different given name). Ordinary spelling, nickname and surname-rendering variants are disclosed without treating them as proof of a different person. All 639 Klarner numeric vote counts match.

## Files

- **maryland_candidates.csv**: 639 ballot-candidate records with the required columns, individual vote methods and input identities. The district-level **write_in_scattering_votes** is populated only on the first candidate row of each contest to prevent overcounting. Blank elsewhere means “already recorded for this district”, not unknown. For independent use, take it from the district file instead.
- **maryland_districts.csv**: one row per official district/subdistrict, actual vote rule, named-vote totals, a single write-in total, and the official write-in breakdown.
- **maryland_parent_reconciliation.csv**: 188 numbered parent-district comparisons, including the list of official subdistricts feeding each original input row.
- **maryland_statewide.csv**: four statewide reconciliations with candidate, party and vote-method sums; **maryland_statewide_party_groups.csv** gives exclusive D/R/Other/D+R totals and named-only percentages for each series; **maryland_statewide_exact_parties.csv** preserves the detailed party totals.
- **maryland_sources.csv**: all 69 successfully downloaded source URLs, role, status and SHA-256 of downloaded evidence. **maryland_failed_urls.csv** records a single HTTP 403 for supplementary court background; no results or nomination source failed.
- **evidence/** contains original downloads and the validation script. To re-run from this folder on Node 22+, use `node evidence/audit.cjs` with the original inputs in `../../attachments/`.

## Coverage and limits

No requested chamber, district, candidate or input candidate vote was left unchecked. Sources are the Maryland State Board of Elections’ archived **Official** general-election returns, not election-night figures or media calls. The 2010 board minutes, p. 1, confirm statewide-office certification on December 1, 2010. The 2014 official chamber tables are stamped December 2, 2014. The December 11 board minutes describe the election as complete; the opening Senate journal confirms certificates for all 47. December 2 is the web update date, not a claim about the signing time. No separate signed district-by-district certification or recount-amendment register was located; no superseding official legislative result was identified. The published official totals agree with the full set of county canvass returns. This is not an independent review of paper ballots, court dockets or individual recount petitions. No precinct returns, other offices or other years were audited. Primary winner flags were used solely to check joint nominations, not to audit primary counts.

The only county canvass nulls in the legislative rows inspected occur for the 2014 Senate 37 **write-in** Taren James Nance in three jurisdictions. Their unreported cells made no contribution to the state totals; the other county's 2 early, 1 Election Day and 1 provisional account for all 4 state votes. No numeric value was imputed for any ballot candidate.
