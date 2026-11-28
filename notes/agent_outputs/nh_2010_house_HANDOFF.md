# Agent handoff: interpretation and unresolved issues

## Scope and preservation
This task requested official NH House returns for 2010-11-02, all ten counties, plus a row audit. The original input is preserved under input/. Treat data/ files as newly generated research outputs, not as edits to the original. No government office was contacted, and no unpublished records were obtained. This package contains the results of the completed extraction, not a reproducible automatic OCR pipeline.

## Dataset conventions
- State is New Hampshire, election_date is 2010-11-02, office is State House.
- office_district uses SR-<UPPERCASE COUNTY> County District No. <N>.
- Candidate names retain official published full-name forms, including nicknames, initials and unusual capitalization such as bil Bonnice. They are not expanded to inferred legal names. Source spelling conflicts are recorded, not silently erased.
- Nomination codes are expanded: d=Democratic; r=Republican; d&r=Democratic, Republican; lib=Libertarian; ind/i=Independent; und=Undeclared; ind mod=Independent Moderate. Original codes remain in note. Dual-nomination order is preserved.
- registered_party is populated only for the two dual nominees. It represents documented Democratic party/caucus affiliation, not a verified voter-registration record. Blank elsewhere means not independently researched, not independent/unaffiliated.
- The two dual affiliation sources are https://ballotpedia.org/Gary_Coulombe and https://ballotpedia.org/Janet_Wall (2010 election/history sections). These are supplemental secondary sources, not official vote sources. Their webpages are linked but not archived as files in this package.
- source_url may contain several URLs separated by ' | '. Parse that delimiter explicitly if normalizing provenance. source_page identifies each source, including printed and excerpt PDF page numbers.
- All 750 ballot candidates were reconciled to the ten county PDFs for candidate identity and votes. Full names and seats were extracted from the Manual and visually checked. OCR/embedded-text ordering in the county PDFs can swap adjacent totals; aligned layout extraction and source checks were used, not raw text sequence alone.

## Recount hierarchy
The Manual, printed p362, explicitly defines its first column as the original official return, second as recount, third as Ballot Law Commission. Twenty-one House districts were recounted (the twenty-second request was Senate 20). Use selected_final in the recount audit.

BLC figures differ from the recount in Strafford 2: Sprague 2078 -> 2077; Berube 2018 -> 2017; Rollo 1770 -> 1769; Ward 1724 -> 1723. The dataset uses BLC final totals.

Blank ballot_law_commission cells in the supplemental recount CSV do NOT establish that no BLC proceeding occurred. That column records numerical BLC figures parsed from the county-return tables. The Manual also prints unchanged BLC totals for Cheshire 4, Grafton 6 and Strafford 6. Their selected totals are consistent with the Manual's final values. Hillsborough 21's appeal was dismissed.

Grafton 6 changed winners: Brosseau 1283 initial -> 1292 final; Aguiar 1287 -> 1289; Schwaegler 1286 -> 1287. The initial winner ordering is not final.

## Official-source conflicts
- Charles R. Bernier, Hillsborough 17: SOS 2152; Manual p324 2151. Selected SOS 2152, also the sum 848+513+791. This is a source-preference resolution, not a separately obtained official erratum.
- Gina Hutchinson and Barbara A. McCarthy, Rockingham 5: county table d; Manual p329 r. Selected Democratic from the preferred county source.
- Owen Corey-Hatch: county surname Corey-Hatch; Manual Carey-Hatch. Selected SOS surname, Manual given name.
- Barbara Barrette: county surname Barrette; Manual Barrett. Selected SOS surname, Manual given name.
- Stephen B. Stepanek: county abbreviation Stephanek; Manual full-name spelling Stepanek. Retained Manual full-name spelling and disclosed the variant. The input's Stephanek was accepted as the same candidate using the official county variant.

See data/nh_2010_house_source_differences.csv. All published candidate-vote totals otherwise reconciled after source-text extraction corrections. Frank Ferraro's final official total is 4830, not the input's 4929 (initial official return 4820).

## Comparison semantics
Match means candidate identity, normalized nomination, votes, and district agree. It does not mean the source contains the same short name or party-label spelling. Row numbers are one-based data rows, excluding the header, and preserve input order.

The sole party mismatch is James P. Gray: input Independent/Not affiliated; official und (Undeclared). This is an original-label distinction, not a claim that the input assigns him to D or R. Sam Chouinard's Independent/Not affiliated label was normalized to Independent.

Three names contain a stray party token: Tilton,d; Lerch,d; Hutchinson,d. They are flagged even though identity resolves.

Wrong district assignments: Michael O'Brien, Sr. belongs to Hillsborough 26, not 27. Three input Strafford-6 rows belong to official Strafford 5; five input Strafford-7 rows belong to official Strafford 6; nine input Strafford-8 rows belong to official Strafford 7. Official Strafford 5 combines the input's District 5 and part of District 6; there is no official Strafford 8 in 2010.

The 53-row missing-candidates CSV excludes people found elsewhere in the input under a wrong district. For a strict district-candidate tuple audit, consider these 53 omissions plus the 18 misassigned rows. Those 18 are not nonexistent candidates.

## Scattering and write-in limits
There are 73 numerical district scattering results, subtotal 1692. Thirty districts lack published numerical scattering totals. Eight have an entirely blank Scatter column: Cheshire 1; Coos 3; Grafton 2,3; Rockingham 2,5,10; Sullivan 1. Twenty-two omit a scattering column: the 21 recounted House districts plus Hillsborough 6. Do not recode either missingness category to zero without additional evidence.

If a district's total scattering cell is blank but locality figures are present, the CSV sums the published locality amounts and identifies this method. Blank locality cells contribute no printed amount. This is transparent aggregation of published figures, not independent certification that blank local cells equal zero.

named_writein_votes=0 means no named write-in candidate was separately listed in the inspected sources. It does not mean zero anonymous write-ins. known_writein_subtotal is an observed subtotal. complete_writein_total is left blank when scattering is unavailable. Even nonblank totals reflect only what the published source reports.

Dokmo's 2012 write-in votes in Hillsborough 6 do not make that district's scattering total known. DiFruscia's 773 votes in Rockingham 4 are separate from its 89 scattering votes, so that district has 862 reported write-in/scattering votes. Never double-count these in both the ballot CSV and write-in CSV.

## What remains to do for a fully complete academic dataset
Obtain missing numerical scattering totals, ideally final certified returns or recount worksheets, from NH SOS/State Archives. The exact district list is machine-readable in the scattering CSV where scattering_votes is blank. Ask specifically for anonymous/scattering votes separate from named write-ins. Do not substitute NHPR/ElectionStats zeros without inspecting supporting official documents.

For stronger own-party documentation, retrieve contemporaneous official 2011 caucus/legislative roster evidence for Coulombe and Wall, or public registration evidence if that specific concept is required. The current own-party classification is supported by historical secondary biographies, not a registration inspection.

The no-floterial classification pertains to the actual 2010 election district plan. The Manual lists county districts with their non-overlapping municipal/ward coverage and seats. No primary redistricting judgment or statutory plan is included in this package; obtain one if the paper needs a separate legal citation for district architecture.

## Retrieval failures and recovery
The ten current SOS PDF endpoints returned 404. Archived official PDFs worked via browser-context fetch. Direct fetch/curl/webfetch to Archive.org could fail with connection refused even where the browser succeeded. The current SOS homepage returned webfetch 403 but loaded in the browser. The UNH direct Manual PDF was Cloudflare-blocked; the NHPR/ElectionStats mirror supplied the included official publication. The earlier Hillsborough archive capture failed; the later capture in the manifest worked. Exact URLs and recovery notes are in failed_urls.csv.

## Validation boundaries
The included Node script validates CSV counts, sums, identities, comparison results, missingness, source-file presence and hashes. It does not rerun OCR or establish official certification. The source PDFs permit independent review. The research did not inspect or validate the user's 2008 dataset; the reported 2008 figures are context only.
