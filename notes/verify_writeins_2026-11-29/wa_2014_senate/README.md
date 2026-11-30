# Washington 2014 State Senator write-ins

## Part 1 result

**5,269 published write-in votes/marks: lower bound. 24 of 25 districts complete.**

**Scope inclusions:** this total includes **109 explicitly rejected write-in marks in Benton LD8** and **172 write-in votes in Pierce LD28's unexpired-term contest**. Both are separately identified in the county data. This requested all-published, all25-district total is not directly comparable to a regular-election-only benchmark that excludes rejected marks. No other benchmark dataset was modified.

All 38 county–district combinations across 17 counties were examined and independently reread. There are 37 numeric write-in figures and one `not_printed` entry. No requested county document remains `not_found`.

**Remaining gap: LD7, Stevens County.** Its final state-hosted county report, XML/precinct export, and county-supplied precinct workbook do not print a write-in option or count. Its current and archived county election indexes direct readers to the state results. This is `not_printed`, not zero. LD7's known subtotal is **464**, from Ferry33 + Okanogan99 + Pend Oreille56 + Spokane276; it is a lower bound until an official Stevens write-in figure is published or located.

All **48 statewide ballot-listed candidate totals** equal the sums of the **74 county candidate lines** collected from the cited sources. Every difference is zero. This verifies county coverage for the candidate totals; it does not establish a missing write-in count.

## Handoff files

Required files:

- `wa_writeins_by_county.csv`: exact requested 12-column schema, 38 rows. House-only `position` is blank.
- `wa_writeins_by_chamber.csv`: exact requested schema, one 2014 State Senator row.
- `README.md`: this method, source map, limitations and scope.
- `failed_urls.csv`: access failures, unsuitable/preliminary sources and retrieval limitations, with resolutions where available.

Additional audit-ready files:

- `wa_writeins_by_district.csv`: all 25 requested district sums, constituent counties and completeness status.
- `wa_candidate_reconciliation.csv`: all 48 statewide candidate-sum comparisons.
- `wa_county_candidate_lines.csv`: the 74 source-backed named-candidate components used in those comparisons.
- `wa_writein_components.csv`: disaggregated write-in categories where the county publishes them separately. It is explanatory detail, **not extra votes to add to the county CSV**.
- `audit_manifest.csv`: file sizes and SHA-256 hashes.
- `audit_trace/`: original documents/workbooks, relevant original PDF pages, source extracts, independent readings/comparisons, the statewide coverage frame, and assembly/validation files.

Use the final root-level CSVs, not first-reader working fragments inside `audit_trace/`. Working files include earlier unresolved-source states and independent duplicate readings. The ZIP contains these files and the evidence for another agent to continue or audit.

## Scope: what the total means

The request asks for every officially published write-in count, certified or not, excluding blank ballots, undervotes and overvotes. The total therefore retains separately reported generic, named, unresolved, uncertified and rejected write-in categories **when they are disjoint**. This all-published-count interpretation was disclosed during collection. It does not describe every included mark as a valid certified vote for a candidate.

Material distinctions:

- **Benton LD8:** `Write-In` is explicitly0; `Rejected Write-Ins` is109. The county row is109 under the all-published scope. This does not imply109 valid candidate votes. Both source components are retained so a downstream analysis can exclude the rejected category if its definition requires that.
- **Grant LD13:** `Unresolved Write-Ins`111 plus explicit `Rejected Write-Ins`0.
- **Ferry LD7:** 33 are labeled `Uncertified` (candidate type W).
- **Okanogan LD7:**99 = `Misc`55 (W) + named write-in Michael Mazzetti2 (W) + generic `Write-Ins`42 (U). These are disjoint; the count is supported by each precinct's full ballot identity. The generic42 does not already include the other57.
- Other county reports commonly print a single write-in aggregate without this classification. Do not assume those aggregates have the same validity/disposition definition as Benton’s separate categories.
- All25 districts listed in the request are included, including Pierce LD28's November unexpired-term election. It is not dropped merely because it was a special election on the general-election ballot.

No write-in value was inferred from ballots minus candidate totals. Ballot identities are cross-checks only. A missing or blank number was never changed to zero.

## Official source hierarchy and coverage

1. The official SoS statewide file is `https://results.vote.wa.gov/results/20141104/export/20141104_Legislative.csv`. Its48 Senate candidate rows match the requested25 districts. The official `20141104_AllCounties.csv` establishes38 county–district combinations; the county candidate sums reproduce all48 statewide totals.
2. These public exports, including the investigated Pierce CSV/XML and the all-state precinct export, do not supply the Senate write-in aggregates. No missing line in those exports was automatically treated as absence in every other county publication.
3. County final/certified summaries and precinct canvasses were used where available. The official SoS archival dataset at `https://www.sos.wa.gov/sites/default/files/2023-05/2014-general-data.zip` contains county-supplied precinct files with categories omitted from the public web exports. Its inner archive is `Precinct_Results/2014Gen by-precinct data (by county).zip`. Original archive provenance, checksums and file indexes are preserved in `audit_trace/shared_sources/`.
4. Live official sources were preferred. Archived copies of official originals were used when live legacy paths failed, notably Pierce County. Secondary search results were discovery leads, never sources for final counts.
5. Precinct files were grouped by the exact Senate contest and distinct precinct/split unit. Only the all-mode `total_votes` column was summed. Vote-mode subtotals, repeated total rows, repeated ballots, and generic/named overlaps were not added again.

### County source and independent-review dossiers

- **King:** official final PDF `https://your.kingcounty.gov/elections/2014/nov-general/results/results.pdf`, pages7–13 and16–20; independently checked against county precinct data. First read `audit_trace/king/`; second read `audit_trace/review_king/`.
- **Pierce:** final county summary `https://www.piercecountywa.gov/DocumentCenter/View/32960/summary`, pages2–3, recovered from an archived official original. **Kitsap:** official `https://kitsap.gov/auditor/Pages/Cum1114.html`, Senate anchors c-68/c-71. **Mason:** county workbook in the SoS archival dataset. **Thurston:** certified county summary, PDF4/printed EL45 page002. First reads `audit_trace/sound/`; independent source rereads `audit_trace/parent_review/`.
- **Snohomish:** county official summary, pages4–7. **Whatcom:** county precinct canvass, page32. First reads `audit_trace/north/`; second reads `audit_trace/review_north/`.
- **Benton, Grant, Kittitas, Lincoln, Yakima:** original county workbooks in the official SoS archival dataset, with additional final county/source corroboration. First reads `audit_trace/central/`; independently parsed original workbooks and checks `audit_trace/review_central/`.
- **Ferry and Okanogan:** county workbooks in the official archival dataset. **Pend Oreille:** official county grand-total/precinct PDFs. **Spokane:** certified migrated county portal `https://cp.spokanecounty.org/elections/Results.aspx?ElectionCD=G114` and its district precinct tables; election/certification dates checked. **Stevens:** state-hosted final county report and original county workbook, no write-in line. First reads `audit_trace/northeast/`; second reads `audit_trace/review_northeast/`.

Each final county row carries its exact URL and page, HTML anchor, workbook sheet/cell range, or precinct grouping locator. Dossier notes include supplementary sources and retrieval histories.

## Total-field and arithmetic semantics

`county_contest_total_if_printed` contains a printed write-in-inclusive contest total when the source supplies one. It stays blank when only individual choice totals or ballots cast are printed. A computed sum is not mislabeled as printed. Named-only SoS subtotals explicitly excluding write-ins are separate controls, not inclusive totals.

`candidates_sum_check` records candidate totals plus the published write-ins, the applicable printed total or ballot-minus-exclusions identity, and any difference. Blanks/undervotes/overvotes remain outside the write-in field. Ballot-derived totals are explicitly labeled derived. No unexplained arithmetic differences remain in the checks performed.

Examples:

- Pierce LD28:20,945 +17,503 +172 =38,620, the printed valid-contest total. Under1,113 and over14 are separate and excluded.
- Mason LD35:9,366 +9,923 +297 =19,586. The workbook does not print a single inclusive county total; the cross-check is20,903 ballots −1,310 under −7 over =19,586. All39 precinct identities also reconcile.
- Whatcom LD42:30,209 +21,244 +149 =51,602. The printed52,843 is ballots cast, not a valid-vote total, so it is not entered as the inclusive contest total.
- Benton LD8:30,552 +10,649 +109 published rejected marks =41,310;43,207 ballots −1,891 under −6 over =41,310. The two named candidates alone total41,201; these meanings are not conflated.

The chamber total sums only numeric county write-in fields. `not_printed`/`not_found` rows are not converted to zero. A district is complete only when every county has a source-backed numeric write-in figure. The overall sum is a lower bound if any district is incomplete.

## Independent rereading and resolved source issues

Every county figure, including the Stevens nonpublication status, was independently reread from an original source. Reviewers saved separate transcriptions before comparing with the first-reader fragment. Spreadsheet work involved independently inspecting headers, choice types, precinct keys and total columns; scanned tables were visually inspected. The parent independently reread all nine Pierce/Kitsap/Mason/Thurston rows rather than using the first reader's extracted totals as evidence.

All final 38 records agree on the reported write-in figure/status. All 12 explicitly printed write-in-inclusive county totals reconcile exactly; no derived total was substituted for a printed one. All source-backed ballot-listed candidate values agree as well. Source discovery and review were not a completely blinded experiment; reviewers could share source locations and investigation leads.

Named-only SoS totals for Ferry, Okanogan and Stevens were retained as separate controls and removed from the inclusive-total field for consistency. Both readers agreed on this field-scope correction; no source count changed.

The main resolved issue was Spokane: early archived pages printed preliminary write-in counts but candidate totals did not match the final statewide figures. Those pages were rejected. The migrated county portal supplied official certified November25 results, independently reread as71 for LD6 and276 for LD7. They replaced the earlier staging `not_printed` entries. Stevens remains `not_printed` after checking both contemporary/archived index links and the original final workbook; neither its ballot identities nor missing options justify inventing zero.

## Optional Part 2

Not attempted in this delivery, to report required Part1 first: State Representative2006,2008,2010,2012,2018 (both positions), and State Senator2006,2008,2010. No placeholder totals or implied zeroes are supplied for those chamber-years.
