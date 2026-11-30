# Attorney General and Secretary of State verification, 2006–2022

## Status and scope

Prepared November 30, 2026. All **1,025 input rows and 357 input contests** are accounted for, including the two skipped contests. The comparison file has **363 contests**: the 357 supplied plus **six missing territorial elections**. There are **280 matches**, **78 other fully resolved contests**, and **five partially unresolved contests** classified `not_found`. These categories are disjoint; the detailed flags below may overlap.

This is not a claim that every requested individual vote total was recoverable. The five gaps are precisely described below, with attempted URLs. Verified major-party lines are retained for those contests, but incomplete contest-level official counts, totals and winner shares are blank. A named write-in whose final statewide number is unknown is described in comparison/write-in notes rather than assigned a guessed numeric result row.

- Official candidate/party lines: **1028**.
- Write-in and comparison records: **363 each**.
- Coverage records: **954** (50 states, D.C., Guam and Northern Mariana Islands × nine even years × two offices).
- No missing in-scope 50-state election was found. No input contest was found to be a wholly nonexistent November election.
- Oklahoma 2014 AG was unopposed and elected without appearing on a November ballot. It is explained in coverage, not invented as a zero-vote contest.

## Files

1. `ag_sos_official_results.csv`: one numeric row per verified official candidate/party line, with combined candidate total, exact printed party label, source and locator.
2. `ag_sos_writeins.csv`: named certified, explicitly other/scattering, and aggregate write-in figures, only where supported.
3. `ag_sos_comparison.csv`: every supplied and missing contest, classifications and candidate-level differences.
4. `ag_sos_coverage.csv`: full jurisdiction/year/office matrix and evidence of how the office is selected.
5. `ag_sos_dual_nominees.csv`: fusion lines and joint nominations, including single combined ballot positions. No party split is invented when the document publishes only a combined column.
6. `failed_urls.csv`: failed, blocked, stale or unsuitable retrieval routes. A failed URL may also appear on a verified result where a later browser/archived retrieval succeeded.
7. `second_read_audit.csv`: additional audit deliverable preserving the first comparison, source, disagreement and final reconciliation.
8. This README.

All CSVs are UTF-8, comma-delimited, with standard double-quote escaping. Empty cells mean unknown, unavailable, inapplicable, or not printed as explained in the notes; they never mean zero.

## Method and source rules

Workers researched state by state. The numerical sources are official canvasses, statements of vote, state election-board/Secretary of State results, signed declarations reproduced in official legislative journals, or archived copies of those records. Search engines and nonofficial pages were discovery aids only, never vote-number sources. Guam Election Commission documents on its officially linked Google Drive are official publications. Browser rendering, raw official files and archived documents were used where direct downloads failed.

Election-night totals and placeholder dashboards were not accepted as certified returns. Signed declarations or amended/recounted returns supersede conflicting summaries where the documentary hierarchy is established. Complete official county/precinct breakdowns were aggregated only where source coverage was established; a blank is not assumed to be zero. In particular, incomplete Pennsylvania precinct exports were rejected in favor of official statewide summary results. Delaware 2010's incomplete write-in schedule was not promoted to a statewide total.

Candidate matching uses identity, surname and votes, allowing abbreviations and obvious typographic variants. Party wording/abbreviations do not create a discrepancy. A distinct ballot party does: for example, New Independent Party Iowa is not simply unaffiliated Independent; New York WEP is not “We the People.” Names and party labels are taken from the cited official record. Where the vote document has no party column, `party_as_printed` is blank; separately inspected official ballot/listing evidence supports the affiliation comparison, as noted. A write-in status is not a political party.

Recount flags are applied to Arizona 2022 AG and Guam 2022 AG. Amended returns that do not establish a recount are not called recounts, including New York 2010 and Ohio 2018. November special elections are marked for Ohio 2008 AG, Utah 2014 AG, New Mexico 2016 SoS, Louisiana 2018 SoS and Washington 2022 SoS.

Georgia uses November general returns, not December runoffs. Louisiana 2018 uses the November open-primary special election, with the December runoff excluded. D.C. and the two territories are retained because the input includes them; territorial additions are identified separately from the states.

## Totals, denominators and write-ins

- `our_candidate_count` counts input rows, including separate fusion lines and any aggregate write-in rows the input treated as candidates. It is not a deduplicated identity count.
- `our_total_votes` sums numeric input cells only. If input votes are blank, the note explicitly calls this a known-vote subtotal. A missing contest has zero input rows and a blank vote total, not a manufactured zero-vote result.
- `our_winner_share_pct` is the largest original input row divided by the numeric input-row sum. This reproduces the row-based benchmark, rather than silently fixing fusion first.
- `official_candidate_count` counts distinct named candidates. `official_candidate_total_votes` adds each combined candidate total once. Named certified write-in candidates, when their totals are established, remain separate candidates; their votes are never added to another candidate.
- `official_winner_share_pct` uses the largest combined candidate total divided by that named-candidate total. Generic write-in/scattering aggregates, undervotes, overvotes and Nevada's “None of These Candidates” option are excluded. Nevada's noncandidate option totals are preserved in notes.
- Differences are **official minus ours**. The difference is unknown if either required number is blank.
- Multi-party line sums are explicit in the fusion records. New York 2014's CON + SCC and IND + WEP are combined columns in the source and remain combined. Vermont joint nominations with one published total remain one numeric line.
- A generic “Write-In,” “Write-Ins,” or unassigned total is not evidence of a certified/uncertified split. Such figures appear only in `total_writein_votes`; component cells are blank and `published=partial`. Explicit “All Others,” “Misc.” or “Scattering” lines may populate `uncertified_or_scatter_votes`.
- No unnamed remainder is manufactured by subtracting named write-ins from an overall total. Minnesota's named totals and overall write-in totals are retained, but the unprinted remainder is blank.
- `published=no` means no separate write-in figure was found in the inspected official office table, not a claim that nobody cast a write-in. `partial` also covers combined categories, incomplete attribution and conflicting publications. `yes` means the reported named/other line figures were published distinctly; blank unprinted components are still not zero.
- Do not add the write-in file to the official-results file indiscriminately: named write-ins occur in both for documentation, and overall write-in totals can include the named votes.

## Missing contests

- Guam 2006 Attorney General.
- Guam 2010 Attorney General.
- Guam 2014 Attorney General.
- Guam 2018 Attorney General.
- Northern Mariana Islands 2014 Attorney General.
- Northern Mariana Islands 2018 Attorney General.

## Important corrections and version issues

- Illinois 2014 input reversed both apparent winners. Official AG: Lisa Madigan **2,142,558**, Paul M. Schimpf **1,360,763**, Ben Koyl **99,903**. Official SoS: Jesse White **2,374,849**, Michael Webster **1,134,452**, Christopher Michel **104,498**, plus two named write-ins (**804** and **5**).
- Maryland 2010 and 2014 AG input copied the Election Day column rather than the final all-methods total, omitting early and absentee/provisional votes.
- Kansas 2010 SoS Derek Langseth is **13,896**, not **139,896**. Kansas 2018's archived November 30 PDF matches the input, but the current official-index-linked PDF at the same path prints revised totals. Both versions were inspected; no cause of the revision is invented.
- Arkansas 2018/2022 signed Secretary of State declarations in official legislative journals differ from the migrated results vendor. The signed declarations are used.
- North Carolina 2016 uses the board-adopted December 9 amended canvass. Ohio 2018 uses the amended statewide return, including a named write-in omitted from the input.
- Louisiana 2018's nine-candidate November contest includes Kyle Ardoin and Gwen Collins-Greenup, both missing from the skipped input contest.
- Connecticut 2006's original statement records four write-ins for John M. Joy, although the historical database displayed zero. The original is used.
- Guam 2006's original certified summary publishes **2,523** aggregate write-ins, recovered during the second read.
- Washington 2022's **129,933** is an aggregate, not Brad Klippert's statewide total. Yakima's certified report separates his votes from undeclared votes that the state combines; no statewide named allocation is invented.
- The two skipped contests were checked: Louisiana 2018 has omissions; North Dakota 2022 SoS matches.

## Independent second read and agreement

The first pass was frozen before the main cross-worker review. Every baseline non-match, including unresolved contests and all six missing contests, was assigned to a different worker. A reproducible random sample of the matches was also reread from original official source material, not merely copied from the first worker's output. Parent independent reads supplemented the cross-worker work.

The final pool has **280 matches**, of which **28 (10%)** were randomly selected. Sampling used SHA-256 of `seed|state|year|office`, sorted ascending, taking the lowest ceiling(10% × match count). Seed: `d04a9973870a4e39e55ef1a4efe793ce45b1ed5a63a4560b`. The pool was checked again after source recovery; the same 28 selected keys remain the final sample. The audit CSV identifies each.

There are **113 required baseline review records** plus **two supplemental parent rereads**. Initial full-record agreement was **95/112 (84.82%)** among assessable comparisons, with **17 disagreements** and **1 unassessable named-attribution case**. This conservative measure includes source recovery from not_found, exact party-label/spelling differences and write-in category mistakes, not just candidate vote totals. It is not an error rate for the input dataset. Source recoveries are counted as initial changes rather than retroactively claiming agreement.

Disagreements were reread and reconciled, with unresolved conflicts left explicit. Further no-inference QA corrected generic write-in categorization across similar records, and rejected Delaware 2010's 200 reported-entry subtotal as a statewide total. The audit preserves the initial comparison plus final resolution; an initial agreement does not override a later documented source limitation.

In the final candidate CSV, `second_read_agrees=yes` refers to the retained numeric line after reconciliation, not a claim that every field in the initial pass agreed. `not_checked` identifies unsampled match lines. Verified major-party lines in partially unresolved contests can have yes while the unprinted write-in allocation remains unknown.

## Partially unresolved contests

### Arizona 2022 Attorney General

Both major-party input totals equal the final recount: Kris Mayes 1,254,809; Abraham Hamadeh 1,254,529. Final individual write-in total for Samantha Severson is not published in the recount; her input vote cell is blank. Michael Kielsky is absent from the pre-recount candidate listing, but no final individual write-in allocations are inferred.

Partial not_found concerns final named write-in allocation only; two major-party final totals verified. Independent second read rejected mixing December 5 named write-ins with December 29 recount totals. Parent reread official recount PDF p.2 and confirmed 3,052 unassigned. Historical Severson source: https://apps.azsos.gov/election/2022/General/canvass/2022dec05_general_election_canvass_web.pdf

URLs tried:
- https://azsos.gov/sites/default/files/2022_GE_Statewide_Recount_Results_for_Website.pdf
- https://apps.azsos.gov/election/2022/2022_ge_statewide_recount_results_for_website.pdf
- https://apps.azsos.gov/election/2022/General/canvass/2022dec05_general_election_canvass_web.pdf
- https://apps.azsos.gov/election/2022/2022_order_re_recount_results.pdf

### Arkansas 2010 Attorney General

Unresolved attribution of 3,216 write-ins; no extra_in_ours finding.

Official archive workbook totals aggregated over all reported precinct rows. Workbook calls third line Write-In without a name. Input names Marc Rosson; absence of a name in this workbook is not evidence he was not eligible. The General Assembly’s 2011 House Journal PDF p. 166 (printed 80) declares the same totals: https://www.arkleg.state.ar.us/Home/FTPDocument?path=%2FAssembly%2F2011%2F2011R%2FHouse+Journal%2FHouse+Journal.pdf. Both the declaration and workbook publish only the generic Write-In total, not a candidate breakdown.

URLs tried:
- https://ballotpedia.org/Arkansas_Attorney_General_election,_2010
- https://www.sos.arkansas.gov/uploads/elections/2010_General_Election_Results_-_Fed%2C_State_-_by_Polling_Location.xlsx
- https://www.sos.arkansas.gov/elections/research/election-results
- https://www.sos.arkansas.gov/elections/research/historical-report-of-the-secretary-of-state/
- https://www.arkleg.state.ar.us/Home/FTPDocument?path=%2FAssembly%2F2011%2F2011R%2FHouse+Journal%2FHouse+Journal.pdf
- https://web.archive.org/web/20110110150117/http://www.votenaturally.org/electionresults/index.php?ac:show:contest_statewide=1&elecid=231&contestid=6

### Delaware 2010 Attorney General

David Graham is a declared write-in candidate missing from the input. His statewide total is not explicitly published. Reported district entries sum to 200, but RD19 is blank and is not treated as zero; official statewide total and difference are unknown. Biden 203,931 and Campbell 54,503 match.

Partial not_found concerns missing statewide named-write-in total only. First and second readers initially summed the reported entries; final no-inference review rejected that sum as a complete statewide total because RD19 is blank.

URLs tried:
- https://elections.delaware.gov/elections/election_archive.shtml
- https://elections.delaware.gov/elections/resultsarchive/elect10/elect10_General/data/election.txt
- https://elections.delaware.gov/elections/resultsarchive/elect10/elect10_General/data/2010%20Write%20In%20Votes%20Declared%20Candidates.pdf

### Idaho 2022 Secretary of State

Major-party totals match: Phil McGrane 418,945; Shawn Keenan 159,189. Garth Gaylord: ours 2,753; original official statewide and Bingham county abstracts imply 2,778; dedicated state named-write-in publication reports 2,753. No signed amendment resolving the source conflict was found; final individual total and difference remain unresolved.

Partial not_found: conflicting official named write-in publications. Statewide - County.xlsx Lt Gov & SoS row53=2,778, Bingham row14=40; dedicated Write-In Totals table grand total=2,753, Bingham=15. An indexed agency post is dated December 1, 2022, but no original timestamp or signed recertification was recovered. Do not infer 25 scattering votes. Dedicated report: https://voteidaho.gov/election-results/2022-election-stats/

URLs tried:
- https://www.livevoterturnout.com/ENR/idaho/124/1/en/Index_124.html
- https://sos.idaho.gov/elections-division/2022-write-in-results/
- https://canvass.sos.idaho.gov/eng/contests/search/date:2022-11-08/show_granularity_dt_id:3/.pdf
- https://archive.sos.idaho.gov/elections/data/results/2022/2022_General_Canvass.zip
- https://voteidaho.gov/election-results/2022-election-stats/

### Washington 2022 Secretary of State

The statewide canvass reports 129,933 WRITE-IN votes and does not allocate that total to Brad Klippert. His individual total is unverified; no conclusion that he was not a write-in candidate.

Unexpired term. Official statewide table lists WRITE-IN, not a named candidate. Individual allocation is not published here. Evidence: Washington2022Se.src The official report does not split declared and undeclared write-ins. Do not assign the aggregate to Klippert. Independent recovery found Yakima certified county report p.5 separates Brad Klippert 3,259, Brian Travis 0, and undeclared 557; state county table combines these as WRITE-IN 3,816. Therefore statewide WRITE-IN 129,933 must not be attributed to Klippert. Exact statewide named total not recovered. County source https://www.yakimacounty.us/DocumentCenter/View/32947/-.html

URLs tried:
- https://results.vote.wa.gov/results/20221108/stateexecutive-all.html
- https://www.sos.wa.gov/sites/default/files/2023-05/official%20canvass%20of%20the%20returns%20g2022_%20certification%2012%2007%202022.pdf
- https://www.yakimacounty.us/DocumentCenter/View/32947/-.html
- https://results.vote.wa.gov/results/20221108/secretary-of-state_bycounty.html
- https://app.leg.wa.gov/RCW/default.aspx?cite=29A.60.021
- https://www.sos.wa.gov/elections/data-research/election-results-and-voters-pamphlets/2022-general-election
- https://web.archive.org/web/20221223102910id_/https://www.sos.wa.gov/elections/research/2022-general-election.aspx
- https://results.vote.wa.gov/results/20221108/export/20221108_StateExecutive.csv
- https://results.vote.wa.gov/results/20221108/export/20221108_AllCounties.csv
- https://www.sos.wa.gov/sites/default/files/2023-05/2022gen_precinct_results_gis-ready.zip
- https://kingcounty.gov/en/dept/elections/results/2022/november-general
- https://aqua.kingcounty.gov/elections/2022/nov-general/results.pdf

## Classification counts (overlapping)

- match: 280
- candidate_missing_in_ours: 22
- not_found: 5
- extra_in_ours: 26
- votes_differ: 22
- fusion_lines_not_combined: 8
- party_differs: 7

## Sources by jurisdiction

The following is a navigation index, not a replacement for exact per-line citations. All source URLs and document/section locators used for a numeric result are in the official-results CSV. Coverage notes cite statutes, archives and election schedules, including no-election years. Office-selection blanks indicate that there is no separate office, not missing research.

- **Alabama**: 10 reviewed contest(s). [Official source 1](https://www.sos.alabama.gov/sites/default/files/voter-pdfs/2006/statecert-2006-general-election-11-29-2006-complete.pdf); [Official source 2](https://www.sos.alabama.gov/sites/default/files/election-data/2022-11/Final%20Canvass%20of%20Results%20%28canvassed%20by%20state%20canvassing%20board%2011-28-2022%29.pdf). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Alaska**: No in-scope statewide November popular election. [Official source 1](https://akleg.gov/docs/pdf/handbook.pdf); [Official source 2](https://ltgov.alaska.gov/information/alaskas-constitution). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Arizona**: 10 reviewed contest(s). [Official source 1](https://apps.azsos.gov/election/2006/General/Canvass2006GE.pdf); [Official source 2](https://apps.azsos.gov/election/2022/General/canvass/2022dec05_general_election_canvass_web.pdf). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Arkansas**: 10 reviewed contest(s). [Official source 1](https://www.sos.arkansas.gov/uploads/elections/2006_PP__GE_Election_Results.pdf); [Official source 2](https://arkleg.state.ar.us/Home/FTPDocument?path=%2Fassembly%2F2023%2F2023R%2FDocuments%2F2023R+House+Journal.pdf). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **California**: 10 reviewed contest(s). [Official source 1](https://elections.cdn.sos.ca.gov/sov/2006-general/sum_amended.pdf); [Official source 2](https://elections.cdn.sos.ca.gov/sov/2022-general/sov/06-summary.pdf). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Colorado**: 10 reviewed contest(s). [Official source 1](https://historicalelectiondata.coloradosos.gov/document/96?page=102); [Official source 2](https://coloradosos.gov/pubs/elections/Results/Abstract/2022/general/secretary.html). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Connecticut**: 10 reviewed contest(s). [Official source 1](https://portal.ct.gov/-/media/sots/electionservices/statementofvote_pdfs/2006sovpdf.pdf); [Official source 2](https://portal.ct.gov/-/media/SOTS/ElectionServices/StatementOfVote_PDFs/SOV_2022.pdf). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Delaware**: 5 reviewed contest(s). [Official source 1](https://elections.delaware.gov/elections/resultsarchive/elect06/2006%20Result%20Book.pdf); [Official source 2](https://elections.delaware.gov/reports/GE2022.html). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **District of Columbia**: 3 reviewed contest(s). [Official source 1](https://electionresults.dcboe.org/Downloads/Reports/November_4_2014_General_Election_Certified_Results.xml); [Official source 2](https://electionresults.dcboe.org/Downloads/Reports/November_8_2022_General_Election_Certified_Results.xml). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Florida**: 5 reviewed contest(s). [Official source 1](https://results.elections.myflorida.com/SummaryRpt.asp?ElectionDate=11/7/2006&Race=CAB); [Official source 2](https://results.elections.myflorida.com/SummaryRpt.asp?ElectionDate=11/8/2022&Race=CAB). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Georgia**: 10 reviewed contest(s). [Official source 1](https://sos.ga.gov/sites/default/files/2022-01/november_2006_generalelection_totals.pdf); [Official source 2](https://sos.ga.gov/sites/default/files/2022-11/Certification%20of%20Write-In%20Candidates_November%208%20General%20Election.pdf). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Guam**: 5 reviewed contest(s). [Official source 1](https://web.archive.org/web/20120209044649id_/http://www.guamelection.org/docs/general06_CertifiedResults.pdf); [Official source 2](https://drive.usercontent.google.com/download?id=1U1ed50wyRgkGds6CpnHlyqhAok3mAlcQ&export=download&confirm=t). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Hawaii**: No in-scope statewide November popular election. [Official source 1](https://ag.hawaii.gov/wp-content/uploads/2021/02/General-Office-Manual-Chapter-II-12-16-Organization-of-AG-Office.pdf); [Official source 2](https://data.capitol.hawaii.gov/hrscurrent/Vol01_Ch0001-0042F/HRS0026/HRS_0026-0001.htm). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Idaho**: 10 reviewed contest(s). [Official source 1](https://archive.sos.idaho.gov/ELECT/results/2006/general/tot_stwd.htm); [Official source 2](https://canvass.sos.idaho.gov/eng/contests/search/date:2022-11-08/show_granularity_dt_id:3/.pdf). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Illinois**: 10 reviewed contest(s). [Official source 1](https://www.elections.il.gov/Downloads/ElectionOperations/VoteTotals/Archived/2006/GE%202006.pdf); [Official source 2](https://elections.il.gov/Downloads/ElectionOperations/VoteTotals/2022GEOfficialVote.pdf). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Indiana**: 9 reviewed contest(s). [Official source 1](https://indianavoters.in.gov/ENRHistorical/ElectionResults?year=2006); [Official source 2](https://indianavoters.in.gov/ENRHistorical/ElectionResults?year=2022). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Iowa**: 10 reviewed contest(s). [Official source 1](https://web.archive.org/web/20161222091020id_/https://sos.iowa.gov/elections/pdf/GenOffResults.pdf); [Official source 2](https://web.archive.org/web/20230906033317id_/https://sos.iowa.gov/elections/pdf/2022/general/canvsummary.pdf). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Kansas**: 10 reviewed contest(s). [Official source 1](https://sos.ks.gov/elections/06elec/2006GeneralElectionOfficialResults.pdf); [Official source 2](https://sos.ks.gov/elections/22elec/2022-General-Official-Vote-Totals.pdf). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Kentucky**: No in-scope statewide November popular election. [Official source 1](https://elect.ky.gov/SiteCollectionDocuments/Election%20Results/2000-2009/2006/General%20Election/STATEwidebyoffice.txt); [Official source 2](https://elect.ky.gov/results/2020-2029/Documents/1.17.2023%20Certified%20General%20Election%20Results.pdf). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Louisiana**: 1 reviewed contest(s). [Official source 1](https://voterportal.sos.la.gov/static/2018-11-06/resultsRace/Statewide). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Maine**: No in-scope statewide November popular election. [Official source 1](https://legislature.maine.gov/ros/LawsOfMaine/App/views/constitution.html). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Maryland**: 5 reviewed contest(s). [Official source 1](https://elections.maryland.gov/elections/archive/2006/results/general/office_Attorney_General.html); [Official source 2](https://elections.maryland.gov/elections/archive/2022/general_results/gen_results_2022_3.html). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Massachusetts**: 10 reviewed contest(s). [Official source 1](https://electionstats.state.ma.us/elections/view/103143/); [Official source 2](https://electionstats.state.ma.us/elections/view/154341/). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Michigan**: 10 reviewed contest(s). [Official source 1](https://mvic.sos.state.mi.us/votehistory/Index?type=C&electionDate=11-7-2006); [Official source 2](https://mvic.sos.state.mi.us/votehistory/Index?type=C&electionDate=11-8-2022). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Minnesota**: 10 reviewed contest(s). [Official source 1](https://www.lrl.mn.gov/archive/sessions/electionresults/2006-11-07-g-man.pdf); [Official source 2](https://web.archive.org/web/20250422214813/https://officialdocuments.sos.mn.gov/Files/GetDocument/133584). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Mississippi**: No in-scope statewide November popular election. [Official source 1](https://www.sos.ms.gov/sites/default/files/elections/MSCODE_Elections.pdf); [Official source 2](https://www.sos.ms.gov/Content/documents/Elections/2022%20General%20Election%20Sample%20Ballot.pdf). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Missouri**: 8 reviewed contest(s). [Official source 1](https://www.sos.mo.gov/CMSImages/ElectionResultsStatistics/AllRacesGeneralNovember2008.pdf); [Official source 2](https://www.sos.mo.gov/CMSImages/ElectionResultsStatistics/ActualResults-November32020.pdf). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Montana**: 8 reviewed contest(s). [Official source 1](https://sosmt.gov/wp-content/uploads/attachments/2008_State_General.pdf); [Official source 2](https://sosmt.gov/wp-content/uploads/State_Canvass_Report.pdf). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Nebraska**: 10 reviewed contest(s). [Official source 1](https://sos.nebraska.gov/sites/default/files/doc/2006%20General.pdf); [Official source 2](https://sos.nebraska.gov/sites/sos.nebraska.gov/files/doc/elections/2022/2022%20General%20Canvass%20Book.pdf). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Nevada**: 10 reviewed contest(s). [Official source 1](https://www.leg.state.nv.us/Division/Research/Documents/Political-History-of-Nevada-2018-UPDATE.pdf); [Official source 2](https://web.archive.org/web/20230101155253id_/https://www.nvsos.gov/sos/home/showpublisheddocument/11241/638059319239170000). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **New Hampshire**: No in-scope statewide November popular election. [Official source 1](https://mm.nh.gov/files/uploads/sos/docs/nh-constitution.pdf); [Official source 2](https://www.nh.gov/glance/state-constitution/secretary-treasurer-etc). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **New Jersey**: No in-scope statewide November popular election. [Official source 1](https://www.njleg.state.nj.us/constitution). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **New Mexico**: 11 reviewed contest(s). [Official source 1](https://api.realfile.rtsclients.com/PublicFiles/ee3072ab0d43456cb15a51f7d82c77a2/fff0dd89-c9d8-4f69-9a09-c4b554623baf/StatewideGen06.pdf); [Official source 2](https://electionresults.sos.nm.gov/ResultsSW.aspx?type=SW&map=CTY&eid=2838). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **New York**: 5 reviewed contest(s). [Official source 1](https://web.archive.org/web/20200218183343id_/https://www.elections.ny.gov/NYSBOE/elections/2006/general/2006_ag.pdf); [Official source 2](https://ny.elstats2.civera.com/eng/files/serve/70). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **North Carolina**: 8 reviewed contest(s). [Official source 1](https://s3.amazonaws.com/dl.ncsbe.gov/ENRS/2008_11_04/results_pct_20081104.zip); [Official source 2](https://s3.amazonaws.com/dl.ncsbe.gov/State_Board_Meeting_Docs/2020-11-24/Canvass/State%20Composite%20Abstract%20Report%20-%20Contest.pdf). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **North Dakota**: 10 reviewed contest(s). [Official source 1](https://results.sos.nd.gov/ResultsSW.aspx?text=All&type=SW&map=CTY&eid=25); [Official source 2](https://results.sos.nd.gov/ResultsSW.aspx?text=All&type=SW&map=CTY&eid=vxUYQ0lrpP4.). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Northern Mariana Islands**: 3 reviewed contest(s). [Official source 1](https://www.votecnmi.gov.mp/election-results-archive/2014-election-results); [Official source 2](https://www.votecnmi.gov.mp/election-results-archive/2022-election-results). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Ohio**: 11 reviewed contest(s). [Official source 1](https://web.archive.org/web/20190701id_/https://www.sos.state.oh.us/elections/election-results-and-data/2006-elections-results/attorney-general-november-7-2006/); [Official source 2](https://assets.ctfassets.net/q3i90m1u8zsl/7h83bZYHUkeRIIQb4CwZO4/c5e77be8ad01106bc6f4a7e43a5d7cbc/11-8-22-sos-official-canvass-document-signed.pdf). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Oklahoma**: 4 reviewed contest(s). [Official source 1](https://oklahoma.gov/elections/elections-results/election-results/2006-election-results/06gen.html); [Official source 2](https://results.okelections.gov/OKER/?elecDate=20221108). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Oregon**: 8 reviewed contest(s). [Official source 1](https://records.sos.state.or.us/ORSOSCMSearch/Search/DocumentStream.ashx?uri=6873598); [Official source 2](https://records.sos.state.or.us/ORSOSCMSearch/Search/DocumentStream.ashx?uri=13735450). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Pennsylvania**: 4 reviewed contest(s). [Official source 1](https://www.electionreturns.pa.gov/api/ElectionReturn/GET?methodName=GetSummaryData&electionid=17&electiontype=G&isactive=0); [Official source 2](https://www.electionreturns.pa.gov/api/ElectionReturn/GET?methodName=GetSummaryData&electionid=83&electiontype=G&isactive=0). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Rhode Island**: 10 reviewed contest(s). [Official source 1](https://web.archive.org/web/20230219214822id_/https://elections.ri.gov/elections/results/2006/generalelection/topticket.php); [Official source 2](https://www.ri.gov/election/results/2022/general_election/). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **South Carolina**: 10 reviewed contest(s). [Official source 1](https://scvotes.gov/wp-content/uploads/2022/08/Election_Report_2006.pdf); [Official source 2](https://www.enr-scvotes.org/SC/115412/313728/reports/detailxml.zip). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **South Dakota**: 10 reviewed contest(s). [Official source 1](https://sdsos.gov/elections-voting/election-resources/election-history/2006/2006_general_election_official_returns_attorney_general.aspx); [Official source 2](https://sdsos.gov/elections-voting/assets/Archive/2022%20Assets/2022Generalcanvassreport.pdf). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Tennessee**: No in-scope statewide November popular election. [Official source 1](https://www.tncourts.gov/sites/default/files/docs/2022_-_tn_ag_duties_and_responsibilities_final.pdf); [Official source 2](https://sos.tn.gov/about-the-office). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Texas**: 5 reviewed contest(s). [Official source 1](https://elections.sos.state.tx.us/elchist127_state.htm); [Official source 2](https://results.texas-election.com/static/data/Reports/47009/OfficialCanvassReport.pdf?v=1738970433175). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Utah**: 5 reviewed contest(s). [Official source 1](https://vote.utah.gov/wp-content/uploads/2023/09/2008Gen.xls); [Official source 2](https://vote.utah.gov/wp-content/uploads/2021/02/2020-General-Election-Statewide-Canvass.xlsx). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Vermont**: 18 reviewed contest(s). [Official source 1](https://electionarchive.vermont.gov/contest/75462); [Official source 2](https://electionarchive.vermont.gov/contest/157891). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Virginia**: No in-scope statewide November popular election. [Official source 1](https://law.lis.virginia.gov/vacodefull/title24.2/chapter2/article3/); [Official source 2](https://law.lis.virginia.gov/vacode/2.2-400/). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Washington**: 9 reviewed contest(s). [Official source 1](https://results.vote.wa.gov/results/20081104/stateexecutive-all.html); [Official source 2](https://results.vote.wa.gov/results/20221108/stateexecutive-all.html). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **West Virginia**: 8 reviewed contest(s). [Official source 1](https://apps.sos.wv.gov/elections/results/results.aspx?year=2008&eid=4&type=OFFICIAL&county=Statewide); [Official source 2](https://results.enr.clarityelections.com/WV/106210/). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Wisconsin**: 10 reviewed contest(s). [Official source 1](https://whs.access.preservica.com/download/file/IO_132e1370-c453-41b9-a684-59f1278b20b7); [Official source 2](https://elections.wi.gov/sites/default/files/documents/Statewide%20Summary%20Results_1.pdf). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.
- **Wyoming**: 5 reviewed contest(s). [Official source 1](https://sos.wyo.gov/Elections/Docs/2006/06Results/06General/SW_Candidates_Summary.pdf); [Official source 2](https://sos.wyo.gov/Elections/Docs/2022/Results/General/2022_General_Statewide_Candidates_Summary.pdf). Exact contest sources and page locators are in the result CSV; selection-method and no-election sources are in coverage notes.

## Validation

All 357 input keys occur exactly once in comparison. The six added contests have no input rows. Each held-November coverage row has a corresponding comparison row. Coverage has 954 unique jurisdiction/year/office keys with explicit yes/no held status. Every retained official numeric line has a source and page/section locator. Fusion line sums equal their candidate total; candidate totals are counted once in official denominators. All final non-matches and all 28 sampled matches have an audit record. The ZIP contains the six requested CSVs, README and additional second-read audit CSV.
