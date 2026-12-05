# Who was printed on the November ballot?

**76 regular general-election contests, 2006–2024.** Each contest ID and its historical district come from the supplied CSV. Primary-only bids are not November write-ins.

| Coverage | Result |
|---|---:|
| Contest summaries | 76 |
| Candidate / ticket records | 300 |
| Contests with a state or county ballot, general candidate list, or equivalent official November ballot roster | 63/76 |
| Contests with unresolved candidate print status | 1/76 |
| Agreement on comparable fields before reconciliation | 50/76 (65.8%) |

## How to use the files

- **ballot_candidates.csv:** one row per person or joint governor/lieutenant-governor ticket per contest. To obtain the positive printed roster, select printed_on_ballot=yes. Rows with no and write_in=no include credited substitutes and documented non-November candidates. A not_found vote is never a zero. For C30 and C65 the numerical credit appears **only** under the substitute; the corresponding printed-name row explains the transfer.
- **Fusion:** one person, one row, with literal party lines separated by a vertical bar. votes is the sum **across that candidate’s lines**; source_detail gives each party’s individual tally. An endorsement without a ballot line is not counted.
- **Write-ins:** write_in=yes is specific to November. Because no party line was printed for a write-in, party_as_printed is not_found. Any reported affiliation appears in source_detail and the summary. For Alabama, county-only counts are documented in source_detail; votes remains not_found when the return gives no districtwide individual tally. The candidate CSV contains named people only. Unnamed write-in buckets are shown with their actual totals in contest_summary.csv, separately from named write-ins. Do not count blanks, voids, overvotes or undervotes as votes for a candidate. Where a return lacks a write-in entry, that is not proof nobody wrote in a name.
- **contest_summary.csv:** D and R fields identify actual November names, not the national or state party’s endorsed substitute. “none” refers to the cited slate for that party. A partial result is marked not_found. confidence_reason explains non-high ratings. A high rating refers to the November roster and totals, not a guarantee against undocumented campaign suspensions or unreported write-ins.
- **failed_urls.csv** logs known retrieval failures, including failed routes to documents later obtained another way. It does not treat a genuinely absent office on a valid list as a broken URL.

## Method and independence

First-pass researchers read state or local election records, county samples, certified slates and state election archives. Vote figures were cross-checked against the FEC’s biennial *Federal Elections* district tables, including the primary, runoff and general columns separately. Where a source was a results book alone, it was **not** treated as a specimen ballot. A pre-election Clerk nominee list is distinct from Clerk election statistics and is useful corroboration; it is not a state-certified slate, and can itself misidentify a write-in. Unverified literal party labels are not reconstructed from vote totals. State ballot sources are partial or unavailable for: **C03, C05, C07, C09, C13, C18, C25, C28, C31, C33, C37, C39, C41**. Unresolved print-status contests: **C05**.

Blind workers did not see the first-pass answers. For all 73 federal contests a separate worker read the Clerk’s published November vote tables, followed by independent primary checks (academic *America Votes*-derived datasets, official state returns or other identified sources). A separate worker checked the three gubernatorial tickets and canvasses, and a supplemental candidate-page pass covered 15 federal IDs. The 2024 California supplemental page was a May special and was rejected. For the governors, underlying signed state totals may be shared by different publications; this is independent inspection, not 76 independent certifications.

**Agreement definition:** a contest scores “no” for a material initial conflict in an identified candidate, actual party line, printed vs. write-in status, reported candidate or residual vote count, or primary slate/tally; one disagreement is sufficient. We retained detectable omissions of named candidates, including primary write-ins, and corrections to a blind transcription. “yes” means no such conflict detected in the comparable fields, **not** that the Clerk proves literal ballot typography, or that an unreported field was independently verified. Punctuation, middle initials, casing and the Clerk’s generic “Democrat” versus “Democratic” are not contradictions of identity. A missing numerical value in an unopposed-only academic record is not equated to zero. The documents seldom permit a second verification of every withdrawal date and reason. No all-fields agreement rate is claimed.

## Initial disagreements and resolutions

- **C51:** The blind primary series has 47,524 for Gary Palmer and 27,329 for Paul DeMarco in the July 15 runoff. The FEC official figures, Alabama District 6 runoff column, give 47,525 and 27,333; use those. The blind Clerk general-election write-in aggregate of 213 agrees with the state. The subsequent county-appendix breakdown is additional evidence, not a different district total.
- **C04:** The blind academic primary file gives Juanita Millender-McDonald 280,480. California’s amended official primary statement and the FEC both give 28,480.
- **C07:** The raw Clerk table gives Costello 157,284 and an unnamed write-in, 7. The Illinois official vote book gives 157,802 and identifies W. K. Siglar (W-I), 7.
- **C08:** The blind academic primary file omits Bruce Broussard’s Republican write-in nomination (353). Retain the FEC May count and the regular Republican November line on the county ballot.
- **C09:** The raw Clerk omits John M. Joy. Connecticut’s printed Statement of Vote records Joy 3 and Carl E. Vassar 80, both write-ins; the newer state database displays zero for each.
- **C10:** The academic primary file omits Republican write-in F. Vernuccio (842). The FEC August primary returns and state November list distinguish that bid from the November field.
- **C13:** The Clerk combines 73,962 blank/scattering ballots; the original New York canvass has 71,622 BVS. Neither is a count of named candidates or exclusively write-ins. State canvass controls; the three Hinchey line votes agree.
- **C15:** The raw Clerk omits Christine O’Donnell. Delaware’s separate official return including write-ins gives her 11,127. The county sample prints three other names.
- **C16:** The Clerk calls Peter Kuhnert Constitution without a write-in qualifier. Maryland’s filing list and return explicitly mark him Write-In: 635. No printed Constitution line.
- **C24:** The Clerk marks Jason M. Blair a Libertarian November write-in. The Arizona November full candidate list does not mark him write-in. The FEC distinguishes W(LBT)/LBT across stages: 19 as a primary write-in, 51,285 as a printed November candidate.
- **C30:** The Clerk result credits Joe Negron; it is not the ballot name. The court ruling and Clerk nominee-list footnote establish Mark Foley stayed printed. One credit of 111,415 to Negron.
- **C32:** The initial blind academic primary extract omitted John C. Barker. California’s official summary records 183 Republican primary write-ins for him. He was not a November candidate.
- **C37:** The independent academic series lists Dertinger as unopposed in the Democratic primary. The FEC records write-ins for Dertinger (4,513), Dent (1,098) and scattering (201). The general nominee list supports Dertinger as a printed Democrat.
- **C40:** The blind academic extract contains no Democratic primary candidate and no numerical result for Shuster. FEC reports 56,828 for Shuster. Blair County confirms Conners as a Democratic primary write-in (733 there only), not a November write-in. Districtwide primary write-in count not_found.
- **C41:** Academic primary tabulation has Fudge 46,428, Reilly 5,235, Powell 2,696 and no Republican. The certified-results compilation reports 47,773, 5,385, 2,783 and Pekarek 237. Use the final totals; Pekarek was a primary write-in.
- **C44:** The initial academic primary extract had Robert A. Flutie 4,263 and no count for Waxman. California’s official summary gives Flutie 4,264 and Waxman 55,952.
- **C59:** The raw Clerk lists no write-in total; FEC reports 388 scattered votes. Keep the FEC residual separately, not as a named candidate.
- **C60:** The supplementary independent table classified 108,978 blank ballots as write-ins. New York separates blank (108,978), void (8) and scattering (2,055). Only scattering is included in the write-in field.
- **C62:** The raw Clerk lists Boyle alone with no write-in total. FEC reports 237 scattered. The Philadelphia ballot prints Boyle only, with a write-in space.
- **C63:** Supplementary independent candidate page carried Joe DeVivo as a possible November write-in, no tally. Arizona’s November list and canvass identify Hayden Keener III (Republican write-in), 75. DeVivo received 640 in the Democratic primary, not 75 in November.
- **C65:** The raw Clerk lists the credited Democrat, Allen L. Ellison. The ballot name remained April Freeman. One credit of 117,194 to Ellison.
- **C66:** The supplemental independent extraction marked 71,111 blanks as write-ins. The state distinguishes blanks from All Others (5,727). Only the latter goes in write_ins.
- **C72:** The first blind primary transcription used different counts for eight Republican challengers. The FEC’s June table and corrected second pass give Cowan 22,862; Barge 9,619; Fuller 7,433; Hembree 6,988; Cooke 6,699; Laughridge 6,220; Bullock 3,883; Gunther 1,220. The August runoff is separate.
- **C74:** The supplemental independent extraction classified 13,669 blanks as write-ins. New York’s canvass separates blank, void and scattering; scattering is 205. Bowman had two printed lines.
- **C75:** The supplementary reader included a Working Families endorsement in Sue Altman’s label. The official New Jersey candidate list and district return show one Democratic line only; no second vote line.
- **C76:** The supplementary reader extracted May 21 special-election totals (50,643 and 32,952), not the full-term November vote. State separately certifies the two contests. Use 187,862 Fong and 100,926 Boudreaux for November.

## Not found and coverage limits

No claim of universal completeness is made for named votes inside residual write-in buckets. Unless the cited source gives a voter-level or certified write-in breakdown, those individual names are **not_found**. A write-in line provided on a specimen is not itself a candidate. For contests without an affirmative documented change, the change field is not_found, not a claim that no one ever withdrew. “Uncontested; no tally reported” is not a claim of zero votes. For candidate lists, a label is transcribed from the best available official slate; it is not proof of typography on every local ballot. Where only a federal list and returns identify the affiliation, the party summary can be known even when the exact printed label is not_found. Exact ballot font, capitalization, and order can differ among local ballot styles. Names are shown in reading order rather than surname-first indexing; ticket names share one joint vote total.

- **C01:** documented post-filing change (not evidence of absence).
- **C02:** documented post-filing change (not evidence of absence).
- **C03:** complete state/county sample ballot or certified slate; separate write-in return or names.
- **C04:** documented post-filing change (not evidence of absence).
- **C05:** complete state/county sample ballot or certified slate; printed status / literal party for Walt E. Brown and Wesley C Nelson; names behind residual write-ins: 944; documented post-filing change (not evidence of absence); full-ticket specimen and Brown/Nelson ballot typography.
- **C06:** separate write-in return or names; documented post-filing change (not evidence of absence).
- **C07:** complete state/county sample ballot or certified slate; documented post-filing change (not evidence of absence).
- **C08:** names behind residual write-ins: 698; documented post-filing change (not evidence of absence).
- **C09:** complete state/county sample ballot or certified slate.
- **C10:** documented post-filing change (not evidence of absence).
- **C11:** documented post-filing change (not evidence of absence).
- **C12:** names behind residual write-ins: 3147.
- **C13:** complete state/county sample ballot or certified slate; separate write-in return or names; documented post-filing change (not evidence of absence).
- **C14:** separate write-in return or names; documented post-filing change (not evidence of absence).
- **C16:** names behind residual write-ins: 1110; documented post-filing change (not evidence of absence).
- **C17:** names behind residual write-ins: 2889.
- **C18:** complete state/county sample ballot or certified slate; names behind residual write-ins: 170; documented post-filing change (not evidence of absence).
- **C20:** names behind residual write-ins: 151.
- **C21:** names behind residual write-ins: 267.
- **C22:** documented post-filing change (not evidence of absence).
- **C23:** separate write-in return or names; documented post-filing change (not evidence of absence).
- **C24:** separate write-in return or names; documented post-filing change (not evidence of absence).
- **C25:** complete state/county sample ballot or certified slate; separate write-in return or names; documented post-filing change (not evidence of absence).
- **C26:** separate write-in return or names; documented post-filing change (not evidence of absence).
- **C27:** names behind residual write-ins: 1214.
- **C28:** complete state/county sample ballot or certified slate; separate write-in return or names.
- **C29:** separate write-in return or names; documented post-filing change (not evidence of absence).
- **C30:** separate write-in return or names; separate vote credit for printed proxy (transferred, not independently tabulated).
- **C31:** complete state/county sample ballot or certified slate; separate write-in return or names.
- **C32:** documented post-filing change (not evidence of absence).
- **C33:** complete state/county sample ballot or certified slate; names behind residual write-ins: 40; documented post-filing change (not evidence of absence).
- **C34:** names behind residual write-ins: 229.
- **C35:** names behind residual write-ins: 1294; documented post-filing change (not evidence of absence).
- **C36:** separate write-in return or names; documented post-filing change (not evidence of absence).
- **C37:** complete state/county sample ballot or certified slate; names behind residual write-ins: 32.
- **C38:** names behind residual write-ins: 4110.
- **C39:** complete state/county sample ballot or certified slate; documented post-filing change (not evidence of absence).
- **C40:** separate write-in return or names; primary total or process as marked in summary.
- **C41:** complete state/county sample ballot or certified slate; separate write-in return or names; documented post-filing change (not evidence of absence).
- **C42:** names behind residual write-ins: 2709.
- **C43:** separate write-in return or names; documented post-filing change (not evidence of absence).
- **C44:** documented post-filing change (not evidence of absence).
- **C45:** separate write-in return or names; documented post-filing change (not evidence of absence).
- **C46:** separate write-in return or names; documented post-filing change (not evidence of absence).
- **C47:** separate write-in return or names; documented post-filing change (not evidence of absence).
- **C48:** separate write-in return or names; documented post-filing change (not evidence of absence).
- **C49:** names behind residual write-ins: 2932.
- **C50:** separate write-in return or names; documented post-filing change (not evidence of absence).
- **C51:** names behind residual write-ins: 213.
- **C52:** separate write-in return or names; documented post-filing change (not evidence of absence).
- **C53:** separate write-in return or names; documented post-filing change (not evidence of absence).
- **C54:** separate write-in return or names; documented post-filing change (not evidence of absence).
- **C55:** separate write-in return or names; documented post-filing change (not evidence of absence).
- **C56:** separate write-in return or names.
- **C57:** separate write-in return or names.
- **C58:** documented post-filing change (not evidence of absence).
- **C59:** names behind residual write-ins: 388; documented post-filing change (not evidence of absence).
- **C60:** names behind residual write-ins: 2055.
- **C61:** separate write-in return or names; documented post-filing change (not evidence of absence).
- **C62:** names behind residual write-ins: 237.
- **C63:** documented post-filing change (not evidence of absence).
- **C64:** separate write-in return or names; documented post-filing change (not evidence of absence).
- **C65:** separate write-in return or names; separate vote credit for printed proxy (transferred, not independently tabulated).
- **C66:** names behind residual write-ins: 5727.
- **C67:** separate write-in return or names.
- **C68:** names behind residual write-ins: 99; documented post-filing change (not evidence of absence).
- **C69:** names behind residual write-ins: 739; documented post-filing change (not evidence of absence).
- **C70:** separate write-in return or names; documented post-filing change (not evidence of absence).
- **C71:** documented post-filing change (not evidence of absence).
- **C72:** separate write-in return or names.
- **C73:** documented post-filing change (not evidence of absence).
- **C74:** names behind residual write-ins: 205.
- **C75:** separate write-in return or names; documented post-filing change (not evidence of absence).
- **C76:** separate write-in return or names.

## Evidence by contest

The links below distinguish print evidence, November counts and primary/nomination evidence. News, candidate-page archives and encyclopedias are secondary evidence, used principally to date changes; they do not supersede an official ballot.

### C01 | 2006 Arizona, Governor

- **Ballot / filing evidence:** <https://apps.azsos.gov/election/2006/general/fulllisting.htm>. Arizona SOS 2006 general election Full Listing, September 29, governor. Lists three regular candidates and three marked write-ins. No specimen ballot needed to distinguish them. Wright is WRIGHT, BRIAN "MR WRIGHT" in pre-election listing, Brian Wright in canvass.
- **November counts:** <https://apps.azsos.gov/election/2006/General/Canvass2006GE.pdf>. See contest/district total, not an individual county subtotal.
- **Primary:** <https://apps.azsos.gov/election/2006/Primary/Canvass2006PE.pdf>. 
- **Blind check:** <https://elections.maricopa.gov/asset/jcr:56da8528-5fe8-4829-b6d0-d108efa88d6d/11-07-2006%20Final%20Summary%20Report.pdf>.
- **Supporting documents:** <https://apps.azsos.gov/election/2006/Primary/Canvass2006PE.pdf>; <https://apps.azsos.gov/results/2006/general/GEN-2000.htm>; <https://apps.azsos.gov/results/2006/primary/REP-2000.htm>; <https://apps.azsos.gov/results/2006/Primary/DEM-2000.htm>.

Libertarian primary: Barry J. Hess, II 3,063. Arizona elects governor without a lieutenant governor running mate. State total 1,533,645. Janet Napolitano was uncontested in the Democratic primary.

### C02 | 2006 Hawaii, US House 2

- **Ballot / filing evidence:** <https://web.archive.org/web/20061102002009id_/http://www.hawaii.gov/elections/candidates/generalcandidates2006-certified.pdf>. Hawaii Office of Elections, General Election 2006 Certified Candidates, October 11, p. 1, District 2: (D) HIRONO, Mazie K.; (R) HOGUE, Bob; subtotal 2.
- **November counts:** <https://files.hawaii.gov/elections/files/results/2006/general/histatewide.pdf>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1656/results06.xls>, 2006 US House & Senate Results, rows 933–949.
- **Primary:** <https://www.fec.gov/documents/1656/results06.xls>. Published contest header and notes: <https://www.fec.gov/documents/1641/federalelections2006.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2006election/#page=14>. Primary: <https://doi.org/10.7910/DVN/26448>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://archives.starbulletin.com/2006/10/29/special/story03.html>; <https://files.hawaii.gov/elections/files/results/2006/primary/histatewide.pdf>.

Statewide Final Summary p. 1, all 196 precincts; 3,703 blank and 24 overvotes excluded from 175,150 valid candidate votes. No write-in category. The 101 primary votes for nonpartisan Robert K. Wilcox, IV did not qualify him for the general; his name is absent from the state final report.

### C03 | 2006 Ohio, US House 3

- **Ballot / filing evidence:** <https://clerk.house.gov/member_info/electionInfo/2006/nominees_110th.pdf#page=23>. House Clerk, November nominee list compiled from official sources, PDF page 23. District 3 lists Michael R. Turner, Republican, and Richard Chema, Democrat. Both appear as regular candidates in the Clinton County official tabulation. This is a national candidate list, not a state certification or specimen; exact typography not independently shown. Not counted as a complete state/county ballot or certification.
- **November counts:** <https://clerk.house.gov/member_info/electionInfo/2006/2006Stat.htm>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1656/results06.xls>, 2006 US House & Senate Results, rows 2504–2511.
- **Primary:** <https://www.fec.gov/documents/1656/results06.xls>. Published contest header and notes: <https://www.fec.gov/documents/1641/federalelections2006.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2006election/#page=37>. Primary: <https://doi.org/10.7910/DVN/26448>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://web.archive.org/web/20250619001424/https://www.ohiosos.gov/elections/election-results-and-data/2006-elections-results/democratic-representative-to-congress---3rd-district-september-15-2006/>; <https://www.thegreenpapers.com/G06/OH.phtml>; <https://www.fec.gov/resources/cms-content/documents/federalelections2006.pdf>; <https://www.gongwer-oh.com/126/06ballot.pdf>; <https://www.boe.ohio.gov/clinton/c/elecres/20061107.htm>; <https://www.latimes.com/archives/la-xpm-2006-aug-15-na-briefs15.5-story.html>.

The replacement is reported as Richard Chema by FEC/House Clerk. General ballot style unavailable; the replacement was a special-primary nominee, not a write-in. Statewide November 2006 template, p. 1, leaves the congressional district and candidate blank. It cannot certify either local name.

### C04 | 2006 California, US House 37

- **Ballot / filing evidence:** <https://elections.cdn.sos.ca.gov/statewide-elections/2006-general/official_cert_list.pdf>. California Secretary of State, Official Certified List of Candidates, November 2006 general election; PDF page 39, United States Representative District 37.
- **November counts:** <https://elections.cdn.sos.ca.gov/sov/2006-general/complete_sov.pdf>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1656/results06.xls>, 2006 US House & Senate Results, rows 451–456.
- **Primary:** <https://www.fec.gov/documents/1656/results06.xls>. Published contest header and notes: <https://www.fec.gov/documents/1641/federalelections2006.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2006election/#page=7>. Primary: <https://elections.cdn.sos.ca.gov/sov/2006-primary/2006_sov.pdf>. Full state primary summary, including minor parties. No Republican district 37 listed.
- **Supporting documents:** <https://elections.cdn.sos.ca.gov/sov/2006-primary/p29summpages.pdf>; <https://elections.cdn.sos.ca.gov/statewide-elections/2006-general/official_cert_list_writeins_nov06_amended.pdf>; <https://elections.cdn.sos.ca.gov/sov/2006-primary/amendment_pages_080706.pdf>.

No Republican candidate in the June primary summary, on the November certified list, or in the district’s November canvass; the sole listed non-Democrat was Libertarian Herb Peters. The amended state-certified general write-in list has no entry for this district.

**Reconciliation:** The blind academic primary file gives Juanita Millender-McDonald 280,480. California’s amended official primary statement and the FEC both give 28,480.

### C05 | 2006 Minnesota, Governor

- **Ballot / filing evidence:** <https://www.lrl.mn.gov/docs/2006/mandated/060577.pdf>. Partial pre-election ballot roster, NOT a specimen: Minnesota Campaign Finance Board says p. 2 it covers candidates whose names “will appear on the 2006 general election ballot.” PDF pp. 3–4 name five gubernatorial committee principals: Hatch, Pentel, Davis, Pawlenty, Hutchinson. Report omits Brown, and does not show running mates; use SOS returns for ticket spellings, not committee names. September 24 state candidate-filing archive includes all six canvassed ticket names and party labels (including WALT E. BROWN AND WESLEY C NELSON, Quit Raising Taxes; LESLIE DAVIS AND GREGORY K. SODERBERG, American Party), but it also includes defeated primary candidates, so it is NOT the final certified ballot. Literal running-mate typography not verified in a complete specimen. Not counted as a complete state/county ballot or certification.
- **November counts:** <https://www.sos.mn.gov/elections-voting/election-results/2006/2006-general-election-results>. See contest/district total, not an individual county subtotal.
- **Primary:** <https://www.sos.mn.gov/elections-voting/election-results/2006/2006-primary-election-results>. 
- **Blind check:** <https://www.lrl.mn.gov/archive/sessions/electionresults/2006-11-07-g-man.pdf>.
- **Supporting documents:** <https://www.sos.mn.gov/elections-voting/election-results/2006/2006-primary-election-results>; <https://mn.electionarchives.lib.umn.edu/election/2320061099920600/>; <https://web.archive.org/web/20060924050253id_/http://candidates.sos.state.mn.us/CandidateFilingSearchResults.asp?x=555>; <https://electionresults.sos.mn.gov/Results/Index?ersElectionId=55&officeInElectionId=1706&scenario=Governor>; <https://www.lrl.mn.gov/archive/sessions/electionresults/2006-11-07-g-man.pdf#page=7>; <https://www.revisor.mn.gov/statutes/2006/cite/204D.13>; <https://www.revisor.mn.gov/statutes/2006/cite/204D.16>; <https://duluthmn.gov/city-clerk/elections-voter-services/election-results/2006>.

Independence primary: Peter Hutchinson and Maureen Reed 7,725; Pam Ellison and Kari Johnson 3,964. General write-ins total 949: 944 residual plus three named tickets (1 + 2 + 2). Minnesota Legislative Manual pp. 462–463 separates six named party tickets, including Brown/Nelson (QRT), from the three named WI tickets. AP is American Party in SOS candidate filings and detailed results; the SOS summary shortens it to American. The manual is a retrospective tabulation, not a ballot. The 2006 publication statute (§204D.16) set the newspaper window at Oct. 23–Nov. 5. The Otter Tail notice names offices only; the McLeod voter guide likewise names the two offices but not their nominees. The Ortonville Independent archive at MNHS requires on-site access. Duluth’s November 8 machine report separately registers 135 Brown/Nelson votes (QRT) and 21 write-ins; this corroborates the ticket was not a write-in but does not show the printed ballot. Complete general-only ballot or roster not_found. Party slates were joint governor/lieutenant-governor tickets. A campaign-finance roster is partial, not a general-only list of all six tickets.

### C06 | 2006 Texas, US House 12

- **Ballot / filing evidence:** <https://web.archive.org/web/20061111191458id_/http://www.tarrantcounty.com/evote/lib/evote/2006/1172006/generic_sample.pdf>. Tarrant County November 7, 2006 generic sample ballot, U.S. Representative District 12: Kay Granger (REP), John R. Morris (DEM), Gardner Osborne (LIB).
- **November counts:** <https://clerk.house.gov/member_info/electionInfo/2006election.pdf>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1656/results06.xls>, 2006 US House & Senate Results, rows 3171–3176.
- **Primary:** <https://www.fec.gov/documents/1656/results06.xls>. Published contest header and notes: <https://www.fec.gov/documents/1641/federalelections2006.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2006election/#page=45>. Primary: <https://doi.org/10.7910/DVN/26448>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://www.tarrantcountytx.gov/content/dam/main/elections/archive/2006/1172006/Results/web_pct_contest_04.pdf>.

### C07 | 2006 Illinois, US House 12

- **Ballot / filing evidence:** <https://clerk.house.gov/member_info/electionInfo/2006/nominees_110th.pdf#page=10>. House Clerk, November nominee list compiled from official sources, PDF page 10. District 12 lists Jerry F. Costello only. The Illinois official vote book explicitly distinguishes Costello’s DEM line from seven W-I votes for W. K. Siglar. This is a national candidate list, not a state certification or specimen; exact typography not independently shown. Not counted as a complete state/county ballot or certification.
- **November counts:** <https://archive.org/details/officialvote2006illi/page/n42/mode/1up>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1656/results06.xls>, 2006 US House & Senate Results, rows 1057–1061.
- **Primary:** <https://www.fec.gov/documents/1656/results06.xls>. Published contest header and notes: <https://www.fec.gov/documents/1641/federalelections2006.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2006election/#page=15>. Primary: <https://doi.org/10.7910/DVN/26448>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://jacksoncounty-il.gov/DocumentCenter/View/292/General-Election-November-7-2006-PDF>; <https://www.thegreenpapers.com/G06/IL.phtml>; <https://web.archive.org/web/20061106161047/http://www.thegreenpapers.com:80/G06/IL.phtml>.

Illinois State Board of Elections, Official Vote, Twelfth Congressional District: Costello 157,802; W. K. Siglar 7, marked W-I. Uncontested means no other printed candidate, not zero opposition votes. The state general candidate list search opens, but its printable active list could not be retrieved. State volume printed p. 37 (PDF p. 43), all seven W-I votes in Madison County. Independent Green Papers Nov. 6 pre-election snapshot names only Costello and calls race uncontested. This supports probable ballot status, not direct inspection.

**Reconciliation:** The raw Clerk table gives Costello 157,284 and an unnamed write-in, 7. The Illinois official vote book gives 157,802 and identifies W. K. Siglar (W-I), 7.

### C08 | 2006 Oregon, US House 3

- **Ballot / filing evidence:** <https://multco.access.preservica.com/download/file/IO_9bb049b2-a623-4078-8ba2-dfe03dbfa991>. Multnomah County digital archives original sample ballot, 2006-11-07 Sample Ballot Candidates, PDF p. 1, 543 Spl:01. “United States Representative in Congress, 3rd District”: Earl Blumenauer, Democrat; David Brownlow, Constitution; Bruce Broussard, Republican; then blank Write-in line.
- **November counts:** <https://records.sos.state.or.us/ORSOSWebDrawer/Record/6873552/File/document>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1656/results06.xls>, 2006 US House & Senate Results, rows 2698–2707.
- **Primary:** <https://www.fec.gov/documents/1656/results06.xls>. Published contest header and notes: <https://www.fec.gov/documents/1641/federalelections2006.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2006election/#page=39>. Primary: <https://doi.org/10.7910/DVN/26448>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://records.sos.state.or.us/ORSOSWebDrawer/Record/6873566/File/document>; <https://www.clackamas.us/elections/results/results20061107.html>.

State abstracts list a separate Misc. column; county returns explicitly identify this as write-in.

**Reconciliation:** The blind academic primary file omits Bruce Broussard’s Republican write-in nomination (353). Retain the FEC May count and the regular Republican November line on the county ballot.

### C09 | 2006 Connecticut, US Senate

- **Ballot / filing evidence:** <https://clerk.house.gov/member_info/electionInfo/2006/nominees_110th.html>. House Clerk pre-election nominees, CT Senate, names five printed candidates; Secretary’s Statement of Vote p. 18 (PDF 19) explicitly identifies Joy and Vassar as registered write-ins. A state pre-election certification or ballot image was not recovered; federal pre-election nominees and state canvass agree on names and printed party lines. Town of Deep River moderator results (p. 1) and the Nov. 7 Hartford Courant guide independently list these same printed names and parties. CT’s Nov. 3 preliminary filing cover survives but does not contain the names. The Aug. 24 Courant explicitly reports the five projected ballot lines in order; Sept. 13 CT News Junkie reports the Secretary’s certification of Lieberman’s petition. Not counted as a complete state/county ballot or certification.
- **November counts:** <https://portal.ct.gov/-/media/sots/electionservices/statementofvote_pdfs/2006sovpdf.pdf>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1656/results06.xls>, 2006 US House & Senate Results, rows 643–651.
- **Primary:** <https://www.fec.gov/documents/1656/results06.xls>. Published contest header and notes: <https://www.fec.gov/documents/1641/federalelections2006.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2006election/#page=11>. Primary: <https://electionhistory.ct.gov/contest/7372>. Contested Democratic primary.
- **Supporting documents:** <https://electionhistory.ct.gov/contest/7176>; <https://portal.ct.gov/-/media/sots/electionservices/electionresults/2006_nov_election/listofprim06pdf.pdf>; <https://portal.ct.gov/sots/election-services/election-results/2006-primary-and-election-information?archived=true>; <https://www.deepriverct.us/DocumentCenter/View/3228/State-Election-Results-11-07-2006>; <https://www.courant.com/2006/11/07/today-voters-decide>; <https://portal.ct.gov/-/media/sots/electionservices/electionresults/2006_nov_election/cvrpage0518pdf.pdf>; <https://www.courant.com/2006/08/24/joe-down-low-on-ballot>; <https://ctnewsjunkie.com/2006/09/13/voting_machine_test_towns_joe_certified_for_ballot>.

Controlling state Statement of Vote separately reports 80 for Vassar and 3 for Joy. State online database erroneously shows 0 for each.

**Reconciliation:** The raw Clerk omits John M. Joy. Connecticut’s printed Statement of Vote records Joy 3 and Carl E. Vassar 80, both write-ins; the newer state database displays zero for each.

### C10 | 2006 Michigan, US House 15

- **Ballot / filing evidence:** <https://web.archive.org/web/20061115050718id_/http://miboecfr.nictusa.com:80/election/candlist/06GEN/06GEN_CL.HTM>. Michigan Department of State, 2006 General Election Candidate Listing, 15TH DISTRICT REPRESENTATIVE IN CONGRESS. Four names, no Republican. DEM filed petitions; GRN, UST and LIB filed by convention.
- **November counts:** <https://clerk.house.gov/member_info/electionInfo/2006/2006Stat.htm>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1656/results06.xls>, 2006 US House & Senate Results, rows 1691–1699.
- **Primary:** <https://www.fec.gov/documents/1656/results06.xls>. Published contest header and notes: <https://www.fec.gov/documents/1641/federalelections2006.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2006election/#page=23>. Primary: <https://doi.org/10.7910/DVN/26448>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.

F. Vernuccio received 842 Republican primary write-ins in the FEC report but is absent from the Michigan general candidate list. Mario Fundarski was a different person and received one November write-in.

**Reconciliation:** The academic primary file omits Republican write-in F. Vernuccio (842). The FEC August primary returns and state November list distinguish that bid from the November field.

### C11 | 2006 South Dakota, US House 1

- **Ballot / filing evidence:** <https://sdsos.gov/elections-voting/assets/Archive/2002-2011Assets/2006%20General%20Election%20Candidate%20List.pdf>. South Dakota SOS 2006 General Election Candidate List, p. 7, U.S. Representative.
- **November counts:** <https://sdsos.gov/elections-voting/election-resources/election-history/2006/2006_general_election_official_returns_us_house_of_representatives.aspx>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1656/results06.xls>, 2006 US House & Senate Results, rows 2964–2967.
- **Primary:** <https://www.fec.gov/documents/1656/results06.xls>. Published contest header and notes: <https://www.fec.gov/documents/1641/federalelections2006.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2006election/#page=42>. Primary: <https://doi.org/10.7910/DVN/26448>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.

State official returns total 333,562; no write-in row. At-large seat.

### C12 | 2006 Maryland, US House 7

Withdrawal reason not_found where noted in contest_summary.csv.

- **Ballot / filing evidence:** <https://elections.maryland.gov/elections/archive/2006/candidates/general/Representative_in_Congress.html>. District 07: only Elijah Cummings, Regular.
- **November counts:** <https://elections.maryland.gov/elections/archive/2006/results/general/office_Representative_in_Congress.html>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1656/results06.xls>, 2006 US House & Senate Results, rows 1469–1472.
- **Primary:** <https://www.fec.gov/documents/1656/results06.xls>. Published contest header and notes: <https://www.fec.gov/documents/1641/federalelections2006.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2006election/#page=20>. Primary: <https://doi.org/10.7910/DVN/26448>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://elections.maryland.gov/elections/archive/2006/candidates/general/state_general_candidate_list.pdf>.

### C13 | 2006 New York, US House 22

- **Ballot / filing evidence:** <https://clerk.house.gov/member_info/electionInfo/2006/nominees_110th.html>. Pre-election U.S. House Clerk nominee list (compiled from official sources): NY 22 lists only Hinchey, Democrat, Independence, Working Families. A state pre-election certification or ballot image was not recovered; federal pre-election nominees and state canvass agree on names and printed party lines. Ulster County Board of Elections official tally, printed pp. 36 onward, shows Hinchey under DEM, IND, WKF in separate columns; the Nov. 7 Cornell Daily Sun independently describes him as unopposed. Tompkins County BOE’s contemporaneous two-page official NY-22 return independently names Maurice D. Hinchey in full on Democratic, Independence and Working Families. The county’s surviving sample voting-machine sheet 4 is explicitly District 24, not evidence for District 22. Not counted as a complete state/county ballot or certification.
- **November counts:** <https://results.elections.ny.gov/document/167?page=6>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1656/results06.xls>, 2006 US House & Senate Results, rows 2355–2358.
- **Primary:** <https://www.fec.gov/documents/1656/results06.xls>. Published contest header and notes: <https://www.fec.gov/documents/1641/federalelections2006.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2006election/#page=33>. Primary: <https://doi.org/10.7910/DVN/26448>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://clerk.house.gov/member_info/electionInfo/2006/2006Stat.htm>; <https://results.elections.ny.gov/document/167>; <https://ny.elstats2.civera.com/eng/files/serve/167>; <https://elections.ulstercountyny.gov/election-results/files/2006-11-07-General-Results.pdf#page=36>; <https://www.cornellsun.com/article/2006/11/democrats-psych-up-voters-for-election>; <https://web.archive.org/web/20071019143827id_/http://www.co.tompkins.ny.us/boe/2006/General/Congress%2022nd%20District.pdf>.

Original state canvass: BVS (blank/void/scattering) 71,622; not a separate count of write-ins. Total recorded 193,305. Combined Hinchey 121,683. The Clerk instead reports 73,962 combined non-candidate ballots.

**Reconciliation:** The Clerk combines 73,962 blank/scattering ballots; the original New York canvass has 71,622 BVS. Neither is a count of named candidates or exclusively write-ins. State canvass controls; the three Hinchey line votes agree.

### C14 | 2006 Washington, US House 4

- **Ballot / filing evidence:** <https://douglascountywa.gov/DocumentCenter/View/1790/2006-General-Sample-Ballot?bidId=>. Douglas County Auditor, November 7, 2006 general sample ballot, page 1, center column bottom. RICHARD WRIGHT D and DOC HASTINGS R, plus a blank write-in line. The printed legend expands D to Democratic Party and R to Republican Party.
- **November counts:** <https://lawfilesext.leg.wa.gov/law/Journals/2007/HJ_2007_001.htm>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1656/results06.xls>, 2006 US House & Senate Results, rows 3522–3528.
- **Primary:** <https://www.fec.gov/documents/1656/results06.xls>. Published contest header and notes: <https://www.fec.gov/documents/1641/federalelections2006.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2006election/#page=49>. Primary: <https://doi.org/10.7910/DVN/26448>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://www.sos.wa.gov/sites/default/files/2022-05/Voters%27%2520Pamphlet%25202006.pdf>.

Secretary of State certified canvass in Washington House Journal uses Democrat and Republican and gives statewide district totals, not county-only counts.

### C15 | 2006 Delaware, US Senate

- **Ballot / filing evidence:** <https://web.archive.org/web/20061025112613id_/http://www.state.de.us/doe_ncc/2006G/2006_sample/gen-001.pdf>. Official machine ballot, Wilmington Music School precinct 01-01, Representative District 01, Nov 7 2006, ballot style 001. The United States Senator row has Thomas R. Carper under Democratic Party, Jan Ting under Republican Party, William E. Morris under Libertarian Party and an unnamed Write In option. Green and Independent Party cells are empty; Christine O'Donnell is not printed.
- **November counts:** <https://elections.delaware.gov/elections/resultsarchive/elect06/elect06_general/html/elect06_general_office_write-in.html>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1656/results06.xls>, 2006 US House & Senate Results, rows 675–681.
- **Primary:** <https://www.fec.gov/documents/1656/results06.xls>. Published contest header and notes: <https://www.fec.gov/documents/1641/federalelections2006.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2006election/#page=11>. Primary: <https://elections.delaware.gov/elections/resultsarchive/elect06/elect06_primary/elect06_primary_office.html>. Official statewide returns for contested Republican primary.
- **Supporting documents:** <https://web.archive.org/web/20061030155716/http://www.state.de.us/doe_ncc/Candidates/2006/2006_ge_candidates.shtml>; <https://elections.delaware.gov/elections/resultsarchive/elect06/elect06_general/html/elect06_general_office.html>; <https://elections.delaware.gov/elections/resultsarchive/elect06/elect06_primary/elect06_primary_edrd.html>; <https://web.archive.org/web/20061106083941/http://www.state.de.us/doe_ncc/2006G/general_2006.shtml>; <https://legis.delaware.gov/BillDetail/18074>.

Delaware's state returns with write-ins report 254,099 votes and explicitly label O'Donnell WRITE-IN. The companion office/party table has just Carper, Ting, Morris. No party ballot line for O'Donnell; she lost the Republican primary.

**Reconciliation:** The raw Clerk omits Christine O’Donnell. Delaware’s separate official return including write-ins gives her 11,127. The county sample prints three other names.

### C16 | 2006 Maryland, US House 5

- **Ballot / filing evidence:** <https://elections.maryland.gov/elections/archive/2006/candidates/general/Representative_in_Congress.html>. District 05: Hoyer Regular; Warner Party Designated; Kuhnert Write-In.
- **November counts:** <https://elections.maryland.gov/elections/archive/2006/results/general/office_Representative_in_Congress.html>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1656/results06.xls>, 2006 US House & Senate Results, rows 1454–1459.
- **Primary:** <https://www.fec.gov/documents/1656/results06.xls>. Published contest header and notes: <https://www.fec.gov/documents/1641/federalelections2006.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2006election/#page=20>. Primary: <https://doi.org/10.7910/DVN/26448>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://elections.maryland.gov/elections/archive/2006/candidates/general/state_general_candidate_list.pdf>.

**Reconciliation:** The Clerk calls Peter Kuhnert Constitution without a write-in qualifier. Maryland’s filing list and return explicitly mark him Write-In: 635. No printed Constitution line.

### C17 | 2006 Massachusetts, US House 7

- **Ballot / filing evidence:** <https://www.sec.state.ma.us/divisions/elections/research-and-statistics/candidates2006.htm>. Secretary of the Commonwealth, 2006 State Election Candidates, Representative in Congress, Seventh District: Edward J. Markey, Malden, Democratic is the only candidate listed. This is a general election candidate list, not the separate primary list lower on the page.
- **November counts:** <https://web.archive.org/web/20210306115809/https://electionstats.state.ma.us/elections/view/103212/>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1656/results06.xls>, 2006 US House & Senate Results, rows 1538–1544.
- **Primary:** <https://www.fec.gov/documents/1656/results06.xls>. Published contest header and notes: <https://www.fec.gov/documents/1641/federalelections2006.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2006election/#page=21>. Primary: <https://doi.org/10.7910/DVN/26448>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://electionstats.state.ma.us/elections/view/103212>; <https://clerk.house.gov/member_info/electionInfo/2006election.pdf>.

51,339 blanks are separate; there were 174,791 nonblank votes.

### C18 | 2006 Minnesota, US House 7

- **Ballot / filing evidence:** <https://clerk.house.gov/member_info/electionInfo/2006/nominees_110th.pdf#page=16>. House Clerk, November nominee list compiled from official sources, PDF page 16. The November CD7 pre-election list identifies Michael J. Barrett, Collin C. Peterson and Ken Lucier. Minnesota’s filing archive corroborates all three and the canvass separately identifies WRITE-IN. This is a national candidate list, not a state certification or specimen; exact typography not independently shown. Not counted as a complete state/county ballot or certification.
- **November counts:** <https://electionresults.sos.mn.gov/Results/Index?districtId=562&ersElectionId=55&scenario=USRepresentative>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1656/results06.xls>, 2006 US House & Senate Results, rows 1769–1776.
- **Primary:** <https://www.fec.gov/documents/1656/results06.xls>. Published contest header and notes: <https://www.fec.gov/documents/1641/federalelections2006.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2006election/#page=24>. Primary: <https://doi.org/10.7910/DVN/26448>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://mn.electionarchives.lib.umn.edu/election/232006109991207/>; <https://www.mprnews.org/story/2006/10/06/7thdistrict>; <https://web.archive.org/web/20060924050253id_/http://candidates.sos.state.mn.us/CandidateFilingSearchResults.asp?x=555>; <https://www.lrl.mn.gov/archive/sessions/electionresults/2006-11-07-g-man.pdf#page=4>; <https://www.revisor.mn.gov/statutes/2006/cite/204D.13>; <https://www.revisor.mn.gov/statutes/2006/cite/204D.16>.

Secretary of State results match State Canvassing Board Nov. 21 p. 18 as transcribed by University of Minnesota. 170 scattering, not an individual. Minnesota Legislative Manual, p. 459, corroborates the three named candidates; this is a results table, not a specimen. The 2006 publication statute (§204D.16) set the newspaper window at Oct. 23–Nov. 5. The Otter Tail notice names offices only; the McLeod voter guide likewise names the two offices but not their nominees. The Ortonville Independent archive at MNHS requires on-site access.

### C19 | 2006 New Mexico, Governor

- **Ballot / filing evidence:** <http://www.unm.edu/~atkeson/assets/new_mexico_report_revised_oct09.pdf#page=114>. Bernalillo County OFFICIAL GENERAL ELECTION BALLOT, November 7, 2006, reproduced in the UNM/Caltech post-election audit with the county clerk, Appendix I, printed p. 113 (PDF page 114). Left column below U.S. Representative: Bill Richardson and Diane D. Denish, Democratic Party; John Dendahl and Sue Wilson Beffort, Republican Party. No governor write-in line.
- **November counts:** <https://klvg4oyd4j.execute-api.us-west-2.amazonaws.com/prod/PublicFiles/ee3072ab0d43456cb15a51f7d82c77a2/fff0dd89-c9d8-4f69-9a09-c4b554623baf/StatewideGen06.pdf>. See contest/district total, not an individual county subtotal.
- **Primary:** <https://klvg4oyd4j.execute-api.us-west-2.amazonaws.com/prod/PublicFiles/ee3072ab0d43456cb15a51f7d82c77a2/c6278ef2-a5a6-4517-9d5d-01d9eabcdbbf/StatewidePrim06.pdf>. 
- **Blind check:** <https://klvg4oyd4j.execute-api.us-west-2.amazonaws.com/prod/PublicFiles/ee3072ab0d43456cb15a51f7d82c77a2/6be1d142-2f3c-4603-8abf-1fd3933c114d/Cibola.pdf>.
- **Supporting documents:** <https://klvg4oyd4j.execute-api.us-west-2.amazonaws.com/prod/PublicFiles/ee3072ab0d43456cb15a51f7d82c77a2/c6278ef2-a5a6-4517-9d5d-01d9eabcdbbf/StatewidePrim06.pdf>; <https://www.steveterrellmusic.com/2006/06>; <https://www.latimes.com/archives/la-xpm-2006-jun-18-na-briefs18.3-story.html>; <https://en.wikipedia.org/wiki/2006_New_Mexico_gubernatorial_election>; <https://www.sos.nm.gov/sos-archive/election-results-archive/2006-election-results/>; <https://www.unm.edu/~atkeson/assets/new_mexico_report_revised_oct09.pdf#page=114>.

State general canvass p. 1: 559,170 total votes; no governor write-in line reported.

### C20 | 2006 South Carolina, US House 2

- **Ballot / filing evidence:** <https://web.archive.org/web/20061031022053/http://www.scvotes.org/candidates/2006/08/15/2006_u_s_house_of_representatives_candidates>. South Carolina State Election Commission, 2006 General Election Ballot Candidates > U.S. House of Representatives, archived Oct. 31, 2006. District 2: Joe Wilson, Republican; Michael Ray Ellisor, Democrat.
- **November counts:** <https://scvotes.gov/wp-content/uploads/2022/08/Election_Report_2006.pdf#page=53>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1656/results06.xls>, 2006 US House & Senate Results, rows 2935–2940.
- **Primary:** <https://www.fec.gov/documents/1656/results06.xls>. Published contest header and notes: <https://www.fec.gov/documents/1641/federalelections2006.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2006election/#page=41>. Primary: <https://doi.org/10.7910/DVN/26448>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://scvotes.gov/wp-content/uploads/2022/08/DemocratbyMulti-County.pdf#page=2>.

South Carolina State Election Commission, Election Report 2005-2006, November General Election Official Results, US House of Representatives District 2. W/I Nonpartisan is one aggregate, not an identified candidate.

### C21 | 2006 Vermont, US Senate

- **Ballot / filing evidence:** <https://electionarchive.vermont.gov/document/917?page=342>. Vermont Secretary of State, Primary and General Elections 2006, list p. 336 (PDF 342). Key (P) means primary only; Sanders is Independent, Tarrant Republican, Ericson Independent, Hill Vermont Green, Moss Anti-Bushist Candidate, Diamondstone Liberty Union.
- **November counts:** <https://electionarchive.vermont.gov/contest/75469>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1656/results06.xls>, 2006 US House & Senate Results, rows 3368–3389.
- **Primary:** <https://www.fec.gov/documents/1656/results06.xls>. Published contest header and notes: <https://www.fec.gov/documents/1641/federalelections2006.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2006election/#page=47>. Primary: <https://electionarchive.vermont.gov/contest/75488>. Democratic primary; Sanders winner. Official November record: https://electionarchive.vermont.gov/contest/75469. Hill and Moss also ran under different November labels.
- **Supporting documents:** <https://vt2.elstats2.civera.com/eng/files/serve/917>.

### C22 | 2006 California, US House 8

- **Ballot / filing evidence:** <https://elections.cdn.sos.ca.gov/statewide-elections/2006-general/official_cert_list.pdf>. California Secretary of State, Official Certified List of Candidates, November 2006 general election; PDF page 21, United States Representative District 8.
- **November counts:** <https://elections.cdn.sos.ca.gov/sov/2006-general/complete_sov.pdf>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1656/results06.xls>, 2006 US House & Senate Results, rows 239–248.
- **Primary:** <https://www.fec.gov/documents/1656/results06.xls>. Published contest header and notes: <https://www.fec.gov/documents/1641/federalelections2006.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2006election/#page=5>. Primary: <https://elections.cdn.sos.ca.gov/sov/2006-primary/2006_sov.pdf>. Full state primary summary.
- **Supporting documents:** <https://elections.cdn.sos.ca.gov/sov/2006-primary/p29summpages.pdf>; <https://elections.cdn.sos.ca.gov/statewide-elections/2006-general/official_cert_list_writeins_nov06_amended.pdf>.

The amended state-certified general write-in list has no entry for this district.

### C23 | 2006 Washington, US House 2

- **Ballot / filing evidence:** <https://media-002-us.cdn.govstack.com/skagitcountywa-002-us/media/3teie22i/2006-11-07-sample-ballot.pdf>. Skagit County, November 7, 2006 general sample ballot, page 1, U.S. Representative District #2: Rick Larsen DEM; Doug Roulstone REP; a blank Write-in option.
- **November counts:** <https://lawfilesext.leg.wa.gov/law/Journals/2007/HJ_2007_001.htm>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1656/results06.xls>, 2006 US House & Senate Results, rows 3510–3515.
- **Primary:** <https://www.fec.gov/documents/1656/results06.xls>. Published contest header and notes: <https://www.fec.gov/documents/1641/federalelections2006.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2006election/#page=49>. Primary: <https://doi.org/10.7910/DVN/26448>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://www.sos.wa.gov/sites/default/files/2022-05/Voters%27%2520Pamphlet%25202006.pdf>.

Washington Secretary of State certified canvass in House Journal expands parties to Democrat and Republican.

### C24 | 2006 Arizona, US House 6

- **Ballot / filing evidence:** <https://apps.azsos.gov/election/2006/general/fulllisting.htm>. Arizona SOS General Election Full Listing, Sept. 29, CD6: BLAIR, JASON M. (Libertarian); FLAKE, JEFF (Republican); no Democratic or write-in listing.
- **November counts:** <https://apps.azsos.gov/election/2006/General/Canvass2006GE.pdf>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1656/results06.xls>, 2006 US House & Senate Results, rows 108–112.
- **Primary:** <https://www.fec.gov/documents/1656/results06.xls>. Published contest header and notes: <https://www.fec.gov/documents/1641/federalelections2006.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2006election/#page=4>. Primary: <https://doi.org/10.7910/DVN/26448>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.

**Reconciliation:** The Clerk marks Jason M. Blair a Libertarian November write-in. The Arizona November full candidate list does not mark him write-in. The FEC distinguishes W(LBT)/LBT across stages: 19 as a primary write-in, 51,285 as a printed November candidate.

### C25 | 2006 Connecticut, US House 2

- **Ballot / filing evidence:** <https://clerk.house.gov/member_info/electionInfo/2006/nominees_110th.html>. House Clerk pre-election nominee list Connecticut CD2: Simmons Republican, Courtney Democrat. State Statement of Vote pp. 20–22 shows same two columns. A state pre-election certification or ballot image was not recovered; federal pre-election nominees and state canvass agree on names and printed party lines. Town of Deep River moderator results (p. 1) and the Nov. 7 Hartford Courant guide independently list these same printed names and parties. CT’s Nov. 3 preliminary filing cover survives but does not contain the names. Not counted as a complete state/county ballot or certification.
- **November counts:** <https://portal.ct.gov/-/media/sots/electionservices/statementofvote_pdfs/2006sovpdf.pdf>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1656/results06.xls>, 2006 US House & Senate Results, rows 658–660.
- **Primary:** <https://www.fec.gov/documents/1656/results06.xls>. Published contest header and notes: <https://www.fec.gov/documents/1641/federalelections2006.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2006election/#page=11>. Primary: <https://portal.ct.gov/-/media/sots/electionservices/electionresults/2006_nov_election/listofprim06pdf.pdf>. State complete August 8 primary list only shows District 1 for Congress: no District 2 contested primary.
- **Supporting documents:** <https://electionhistory.ct.gov/contest/7178>; <https://portal.ct.gov/sots/election-services/election-results/2006-primary-and-election-information?archived=true>; <https://www.deepriverct.us/DocumentCenter/View/3228/State-Election-Results-11-07-2006>; <https://www.courant.com/2006/11/07/today-voters-decide>; <https://portal.ct.gov/-/media/sots/electionservices/electionresults/2006_nov_election/cvrpage0518pdf.pdf>.

### C26 | 2006 Louisiana, US House 6

- **Ballot / filing evidence:** <https://voterportal.sos.la.gov/CandidateInquiry/StatewideCandidate/CandidateList?electionId=118&officeIds=32443>. Louisiana SOS Candidate Inquiry for U.S. Representative, 6th Congressional District: Richard H. Baker (Republican) and Richard M. Fontanesi (Libertarian), both filed Aug. 9, 2006. Official qualification roster, not ballot facsimile.
- **November counts:** <https://clerk.house.gov/member_info/electionInfo/2006election.pdf>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1656/results06.xls>, 2006 US House & Senate Results, rows 1346–1348.
- **Primary:** <https://www.fec.gov/documents/1656/results06.xls>. Published contest header and notes: <https://www.fec.gov/documents/1641/federalelections2006.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2006election/#page=19>. Primary: <https://history.house.gov/Institution/Election-Statistics/2006election/#page=19>. Louisiana November all-candidate election; the top candidate received a majority. No preceding D/R primary should be inferred.

November 7 nonpartisan blanket/open primary elected Baker outright with 82.81%; no December runoff.

### C27 | 2006 Maryland, US House 4

- **Ballot / filing evidence:** <https://elections.maryland.gov/elections/archive/2006/candidates/general/Representative_in_Congress.html>. District 04: Starkman Central Committee Nominee; Wynn Regular.
- **November counts:** <https://elections.maryland.gov/elections/archive/2006/results/general/office_Representative_in_Congress.html>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1656/results06.xls>, 2006 US House & Senate Results, rows 1446–1453.
- **Primary:** <https://www.fec.gov/documents/1656/results06.xls>. Published contest header and notes: <https://www.fec.gov/documents/1641/federalelections2006.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2006election/#page=20>. Primary: <https://doi.org/10.7910/DVN/26448>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://elections.maryland.gov/elections/archive/2006/results/primary/office_Representative_in_Congress.html>; <https://elections.maryland.gov/elections/archive/2006/candidates/general/state_general_candidate_list.pdf>.

### C28 | 2006 Kentucky, US House 6

Withdrawal reason not_found where noted in contest_summary.csv.

- **Ballot / filing evidence:** <https://clerk.house.gov/member_info/electionInfo/2006/nominees_110th.pdf#page=12>. U.S. House Clerk Karen L. Haas: List of Nominees, compiled from official sources October 31, 2006 for November 7, before any general votes. Kentucky CD6 lists only Ben Chandler, Democrat, and Paul Ard, Libertarian. Neither is designated write-in (the list explicitly flags write-ins elsewhere). This is an official pre-election nominee list, not a state certification or a county ballot image. Not counted as a complete state/county ballot or certification.
- **November counts:** <https://elect.ky.gov/SiteCollectionDocuments/Election%20Results/2000-2009/2006/General%20Election/STATEwidebyoffice.txt>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1656/results06.xls>, 2006 US House & Senate Results, rows 1307–1310.
- **Primary:** <https://www.fec.gov/documents/1656/results06.xls>. Published contest header and notes: <https://www.fec.gov/documents/1641/federalelections2006.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2006election/#page=18>. Primary: <https://doi.org/10.7910/DVN/26448>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://docquery.fec.gov/pdf/110/26039121110/26039121110.pdf#page=13>; <https://bgdailynews.com/2006/05/17/veteran-weaver-wins-primary-to-face-lewis-for-congress>; <https://www.fec.gov/resources/cms-content/documents/federalelections2006.pdf>.

Kentucky statewide canvass codes them D and L. No local 2006 specimen was verified. No basis in the original withdrawal form to attribute a medical, financial, family or political reason.

### C29 | 2006 Indiana, US House 3

- **Ballot / filing evidence:** <https://www.in.gov/sos/elections/files/AbbreviatedGeneralCandidateList.pdf>. Indiana Nov. 7 General Election list, updated Oct. 26, 2006, page 1: District 3 Thomas Hayhurst, Democratic; Mark Edward Souder, Republican. W/I cases are identified separately in this list.
- **November counts:** <https://indianavoters.in.gov/ENRHistorical/ElectionResults?year=2006>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1656/results06.xls>, 2006 US House & Senate Results, rows 1130–1138.
- **Primary:** <https://www.fec.gov/documents/1656/results06.xls>. Published contest header and notes: <https://www.fec.gov/documents/1641/federalelections2006.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2006election/#page=16>. Primary: <https://doi.org/10.7910/DVN/26448>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://www.allencounty.in.gov/DocumentCenter/View/9360/2006-General-Election-Summary-Report-PDF>; <https://indianavoters.in.gov/ENRHistorical/ElectionResults?year=2006>.

Allen County summary lists Mark Edward Souder and Thomas Hayhurst; a result summary is not a sample ballot.

### C30 | 2006 Florida, US House 16

- **Ballot / filing evidence:** <https://hendryelections.gov/Documents/Election%20Information/Election%20Results/2006/2006%20General%20Sample%20Ballot.pdf?t=202601081008520>. Hendry County November 7 official sample ballot, U.S. Representative District 16: Mark Foley REP, Tim Mahoney DEM, Emmie Ross NPA, and a blank write-in. The court opinion describes transfer of the Foley votes to Negron.
- **November counts:** <https://clerk.house.gov/member_info/electionInfo/2006election.pdf>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1656/results06.xls>, 2006 US House & Senate Results, rows 792–796.
- **Primary:** <https://www.fec.gov/documents/1656/results06.xls>. Published contest header and notes: <https://www.fec.gov/documents/1641/federalelections2006.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2006election/#page=12>. Primary: <https://doi.org/10.7910/DVN/26448>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://case-law.vlex.com/vid/cobb-v-thurman-no-893481710>; <https://www.npr.org/2006/10/05/6189173/timeline-the-fall-of-rep-mark-foley>.

Mark Foley’s ballot line drew 111,415; state credited those votes to Joe Negron.

**Reconciliation:** The Clerk result credits Joe Negron; it is not the ballot name. The court ruling and Clerk nominee-list footnote establish Mark Foley stayed printed. One credit of 111,415 to Negron.

### C31 | 2006 Ohio, US House 18

- **Ballot / filing evidence:** <https://clerk.house.gov/member_info/electionInfo/2006/nominees_110th.pdf#page=23>. House Clerk, November nominee list compiled from official sources, PDF page 23. District 18 lists Joy Padgett, Republican, and Zack T. Space, Democrat; the primary winner Ney does not appear as the November nominee. This is a national candidate list, not a state certification or specimen; exact typography not independently shown. Not counted as a complete state/county ballot or certification.
- **November counts:** <https://clerk.house.gov/member_info/electionInfo/2006/2006Stat.htm>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1656/results06.xls>, 2006 US House & Senate Results, rows 2616–2625.
- **Primary:** <https://www.fec.gov/documents/1656/results06.xls>. Published contest header and notes: <https://www.fec.gov/documents/1641/federalelections2006.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2006election/#page=37>. Primary: <https://doi.org/10.7910/DVN/26448>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://web.archive.org/web/20220705220700/https://www.ohiosos.gov/elections/election-results-and-data/2006-elections-results/republican-representative-to-congress---18th-district-september-14-2006/>; <https://www.thegreenpapers.com/G06/OH.phtml>; <https://www.fec.gov/resources/cms-content/documents/federalelections2006.pdf>; <https://www.pbs.org/newshour/politics/politics-july-dec06-ney_09-15>; <https://www.boe.ohio.gov/muskingum/c/elecres/20060914results.pdf>; <https://www.gongwer-oh.com/126/06ballot.pdf>; <https://www.boe.ohio.gov/athens/c/elecres/20061107.pdf>; <https://www.pbs.org/newshour/politics/politics-july-dec06-ney_08-07>.

undefined Statewide November 2006 template, p. 1, leaves the congressional district and candidate blank. It cannot certify either local name.

### C32 | 2006 California, US House 45

- **Ballot / filing evidence:** <https://elections.cdn.sos.ca.gov/statewide-elections/2006-general/official_cert_list.pdf>. California Secretary of State, Official Certified List of Candidates, November 2006 general election; PDF page 43, United States Representative District 45.
- **November counts:** <https://elections.cdn.sos.ca.gov/sov/2006-general/complete_sov.pdf>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1656/results06.xls>, 2006 US House & Senate Results, rows 500–506.
- **Primary:** <https://www.fec.gov/documents/1656/results06.xls>. Published contest header and notes: <https://www.fec.gov/documents/1641/federalelections2006.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2006election/#page=7>. Primary: <https://elections.cdn.sos.ca.gov/sov/2006-primary/2006_sov.pdf>. Full state primary summary; John C. Barker was a primary write-in.
- **Supporting documents:** <https://elections.cdn.sos.ca.gov/sov/2006-primary/p29summpages.pdf>; <https://elections.cdn.sos.ca.gov/statewide-elections/2006-general/official_cert_list_writeins_nov06_amended.pdf>.

Republican John C. Barker (183 votes) was a primary write-in, not a November candidate; Mary Bono won that nomination and was printed. The amended state-certified general write-in list has no entry for this district.

**Reconciliation:** The initial blind academic primary extract omitted John C. Barker. California’s official summary records 183 Republican primary write-ins for him. He was not a November candidate.

### C33 | 2006 Pennsylvania, US House 11

- **Ballot / filing evidence:** <https://clerk.house.gov/member_info/electionInfo/2006/nominees_110th.html>. U.S. House Clerk pre-election nominees, Pennsylvania CD11: Leonardi Republican and Kanjorski Democrat. A separate state-certified pre-election list or sample ballot was not recovered; use this federal pre-election list as corroboration, not as a state certification. State precinct records explicitly place each candidate at ballot position 1 under the respective party rank and the generic write-in at position 99, in 411 records per candidate. This is official position metadata, not a specimen. Not counted as a complete state/county ballot or certification.
- **November counts:** <https://www.electionreturns.pa.gov/api/ElectionReturn/GetOfficeData?officeId=11&methodName=GetOfficeDetails&electionid=15&electiontype=G&isactive=0>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1656/results06.xls>, 2006 US House & Senate Results, rows 2812–2819.
- **Primary:** <https://www.fec.gov/documents/1656/results06.xls>. Published contest header and notes: <https://www.fec.gov/documents/1641/federalelections2006.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2006election/#page=40>. Primary: <https://doi.org/10.7910/DVN/26448>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://www.pa.gov/content/dam/copapwp-pagov/en/dos/resources/voting-and-elections/bulk-data/ElectionReturns_2006_General_PrecinctReturns.txt>; <https://clerk.house.gov/member_info/electionInfo/2006/2006Stat.htm>; <https://www.pa.gov/content/dam/copapwp-pagov/en/dos/resources/voting-and-elections/bulk-data/ElectionReturns_2006_General_ReadMe.txt>; <https://www.luzernecounty.org/DocumentCenter/View/2516>; <https://www.pavoterservices.pa.gov/ElectionInfo/electioninfo.aspx>; <https://www.pa.gov/content/dam/copapwp-pagov/en/dos/resources/voting-and-elections/bulk-data/ElectionReturns_2006_Primary_PrecinctReturns.txt>; <https://www.pa.gov/content/dam/copapwp-pagov/en/dos/resources/voting-and-elections/bulk-data/ElectionReturns_2006_Primary_ReadMe.txt>; <https://clerk.house.gov/member_info/electionInfo/2006/nominees_110th.html>.

PA historical precinct file does not sum to the certified federal totals. Use districtwide canvass or final federal publication for counts, not precinct-file sums.

### C34 | 2006 Maryland, US House 3

- **Ballot / filing evidence:** <https://elections.maryland.gov/elections/archive/2006/candidates/general/Representative_in_Congress.html>. District 03: White and Sarbanes Regular; Charles Curtis McPeek Party Designated.
- **November counts:** <https://elections.maryland.gov/elections/archive/2006/results/general/office_Representative_in_Congress.html>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1656/results06.xls>, 2006 US House & Senate Results, rows 1425–1445.
- **Primary:** <https://www.fec.gov/documents/1656/results06.xls>. Published contest header and notes: <https://www.fec.gov/documents/1641/federalelections2006.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2006election/#page=20>. Primary: <https://doi.org/10.7910/DVN/26448>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://elections.maryland.gov/elections/archive/2006/candidates/general/state_general_candidate_list.pdf>.

### C35 | 2006 Alabama, US House 7

The printed Artur Davis line (133,870) and the one Jefferson County write-in naming Davis are separate components of the published return. The latter is inside the 1,294. All 64 named/partly legible labels are recorded; their individual districtwide write-in totals are not_found.

- **Ballot / filing evidence:** <https://www.sos.alabama.gov/sites/default/files/voter-pdfs/2006/statecert-democraticparty-2006-08-31.pdf>. Alabama Secretary of State certification to probate judges for preparation of ballots. PDF p. 2 lists 7TH CONGRESSIONAL DISTRICT, Artur Davis, ALABAMA DEMOCRATIC PARTY. No physical sample inspected.
- **November counts:** <https://www.sos.alabama.gov/sites/default/files/voter-pdfs/2006/statecert-2006-general-election-11-29-2006-without-write-in-appendix.pdf>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1656/results06.xls>, 2006 US House & Senate Results, rows 27–31.
- **Primary:** <https://www.fec.gov/documents/1656/results06.xls>. Published contest header and notes: <https://www.fec.gov/documents/1641/federalelections2006.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2006election/#page=3>. Primary: <https://doi.org/10.7910/DVN/26448>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://clerk.house.gov/member_info/electionInfo/2006election.pdf>; <https://www.sos.alabama.gov/sites/default/files/voter-pdfs/2006/statecert-2006-general-election-11-29-2006-write-ins-only.pdf>.

State certified 1,294 District 7 write-ins. Review of all 274 county appendix pages located 90 named/partly named votes and six explicitly illegible votes; 1,198 not itemized. Appendix counts are not certified districtwide candidate totals.

### C36 | 2006 Mississippi, US House 4

- **Ballot / filing evidence:** <https://web.archive.org/web/20060927195657id_/http://www.sos.state.ms.us/elections/2006/Sample%20Ballot.pdf>. Mississippi SOS amended official sample ballot, dated Sept. 21, 2006, p. 1 lower right: Fourth Congressional District lists (Republican) Randy McDonnell; (Democrat) Gene Taylor; blank dotted line.
- **November counts:** <https://clerk.house.gov/member_info/electionInfo/2006election.pdf>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1656/results06.xls>, 2006 US House & Senate Results, rows 1809–1813.
- **Primary:** <https://www.fec.gov/documents/1656/results06.xls>. Published contest header and notes: <https://www.fec.gov/documents/1641/federalelections2006.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2006election/#page=25>. Primary: <https://doi.org/10.7910/DVN/26448>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://web.archive.org/web/20060513144408id_/http://www.sos.state.ms.us/elections/2006/2006%20Congressional%20Candidates.pdf>.

### C37 | 2006 Pennsylvania, US House 15

- **Ballot / filing evidence:** <https://clerk.house.gov/member_info/electionInfo/2006/nominees_110th.html>. House Clerk pre-election nominees, Pennsylvania CD15: Dent Republican, Dertinger Democrat and Browne Green. A separate state-certified pre-election list or sample ballot was not recovered; use this federal pre-election list as corroboration, not as a state certification. State precinct records explicitly place each candidate at ballot position 1 under the respective party rank and the generic write-in at position 99, in 329 records per candidate. This is official position metadata, not a specimen. Not counted as a complete state/county ballot or certification.
- **November counts:** <https://www.electionreturns.pa.gov/api/ElectionReturn/GetOfficeData?officeId=11&methodName=GetOfficeDetails&electionid=15&electiontype=G&isactive=0>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1656/results06.xls>, 2006 US House & Senate Results, rows 2842–2850.
- **Primary:** <https://www.fec.gov/documents/1656/results06.xls>. Published contest header and notes: <https://www.fec.gov/documents/1641/federalelections2006.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2006election/#page=40>. Primary: <https://doi.org/10.7910/DVN/26448>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://www.pa.gov/content/dam/copapwp-pagov/en/dos/resources/voting-and-elections/bulk-data/ElectionReturns_2006_General_PrecinctReturns.txt>; <https://www.thegreenpapers.com/G06/PA.phtml>; <https://clerk.house.gov/member_info/electionInfo/2006/2006Stat.htm>; <https://www.pa.gov/content/dam/copapwp-pagov/en/dos/resources/voting-and-elections/bulk-data/ElectionReturns_2006_General_ReadMe.txt>; <https://www.berkspa.gov/getmedia/12ba093a-d57e-4905-a7db-c14283be298f/resultsprecinct2006.pdf>; <https://www.mcall.com/2006/11/03/dertinger-remains-the-underdog-in-15th-district-democrat-fces-uphill-battle-against-dent-in-congressional-race>; <https://www.pavoterservices.pa.gov/ElectionInfo/electioninfo.aspx>; <https://www.pa.gov/content/dam/copapwp-pagov/en/dos/resources/voting-and-elections/bulk-data/ElectionReturns_2006_Primary_PrecinctReturns.txt>; <https://www.pa.gov/content/dam/copapwp-pagov/en/dos/resources/voting-and-elections/bulk-data/ElectionReturns_2006_Primary_ReadMe.txt>; <https://clerk.house.gov/member_info/electionInfo/2006/nominees_110th.html>.

**Reconciliation:** The independent academic series lists Dertinger as unopposed in the Democratic primary. The FEC records write-ins for Dertinger (4,513), Dent (1,098) and scattering (201). The general nominee list supports Dertinger as a printed Democrat.

### C38 | 2008 Oregon, US House 1

- **Ballot / filing evidence:** <https://multco.access.preservica.com/download/file/IO_9ef86ec8-390f-46d4-a1e5-d13b7e8917c6>. Official Multnomah County 2008 General Election Sample Ballot, pp. 1–2. “Representative in Congress, 1st District”: Joel Haugen, Independent; Chris Henry, Pacific Green; Scott Semrau, Constitution; David Wu, Democrat; H Joe Tabor, Libertarian; blank Write-in line. No Republican-labelled candidate.
- **November counts:** <https://records.sos.state.or.us/ORSOSCMSearch/Search/RecordViewer.aspx?uri=6873598>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1659/2008congresults.xls>, 2008 House and Senate Results, rows 2811–2824.
- **Primary:** <https://www.fec.gov/documents/1659/2008congresults.xls>. Published contest header and notes: <https://www.fec.gov/documents/1665/federalelections2008.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2008election/#page=55>. Primary: <https://doi.org/10.7910/DVN/26448>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://records.sos.state.or.us/ORSOSWebDrawer/Record/6873612/File/document>; <https://www.fec.gov/files/legal/aos/2008-12/1000193.pdf>; <https://multco.us/info/november-4-2008-abstracts>; <https://bendbulletin.com/2008/08/30/gop-candidate-who-backs-obama-drops-republican-label-on-ballot>; <https://www.fec.gov/files/legal/aos/2008-12/997975.pdf>; <https://bendbulletin.com/2008/08/30/gop-candidate-who-backs-obama-drops-republican-label-on-ballot/>.

### C39 | 2008 Illinois, US House 12

- **Ballot / filing evidence:** <https://clerk.house.gov/member_info/electionInfo/2008/nominees_111th.pdf#page=12>. House Clerk, November nominee list compiled from official sources, PDF page 12. District 12 lists Jerry F. Costello, Timmy Jay Richardson, Jr., and Rodger W. Jennings. The Illinois official vote book separately identifies Harold Wiegand as W-I. This is a national candidate list, not a state certification or specimen; exact typography not independently shown. Not counted as a complete state/county ballot or certification.
- **November counts:** <https://archive.org/details/stateofillinoiso03illi/page/n33/mode/1up>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1659/2008congresults.xls>, 2008 House and Senate Results, rows 1042–1049.
- **Primary:** <https://www.fec.gov/documents/1659/2008congresults.xls>. Published contest header and notes: <https://www.fec.gov/documents/1665/federalelections2008.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2008election/#page=22>. Primary: <https://doi.org/10.7910/DVN/26448>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://electionhistory.madisoncountyil.gov/eng/contests/view/5649>; <https://www.thegreenpapers.com/G08/IL.phtml>; <https://web.archive.org/web/20081017041234/http://www.thegreenpapers.com:80/G08/IL.phtml>; <https://www.stclaircountyil.gov/WebDocuments/Departments/CountyClerk/previousResults/2008%20General%20Election%20Abstract.pdf>.

Illinois State Board of Elections official vote lists three partisan lines and Harold Wiegand (W-I, 1). The state general candidate list search opens, but its printable active list could not be retrieved. State volume printed p. 28 (PDF p. 34) labels Wiegand W-I (one vote, St. Clair). Oct. 17 Green Papers lists three nominees and explicitly reports synchronizing Oct. 3 with the State Board’s candidate list; contemporaneous corroboration, not a specimen.

### C40 | 2010 Pennsylvania, US House 9

Fulton County’s official Democratic primary canvass (PDF p. 18) reports 218 votes for Conners; the Blair County canvass reports 733. Neither is a certified districtwide tally.

- **Ballot / filing evidence:** <https://www.co.fulton.pa.us/files/elections/sample-ballots/2010b/ayr.pdf>. Fulton County official sample ballot, Ayr Township, PDF p. 1, Representative in Congress, 9th District: TOM CONNERS, DEMOCRATIC; BILL SHUSTER, REPUBLICAN; Write-in.
- **November counts:** <https://www.electionreturns.pa.gov/api/ElectionReturn/GetOfficeData?officeId=11&methodName=GetOfficeDetails&electionid=19&electiontype=G&isactive=0>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1677/results10.xls>, 2010 US House & Senate Results, rows 4150–4153.
- **Primary:** <https://www.fec.gov/documents/1677/results10.xls>. Published contest header and notes: <https://www.fec.gov/documents/1674/federalelections2010.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2010election/#page=44>. Primary: <https://doi.org/10.7910/DVN/26448>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://www.blaircountypa.gov/getmedia/466041fb-74da-4bf0-882c-e8441dd898a7/dem-cumulative.pdf#page=4>; <https://www.thegreenpapers.com/G10/PA>; <https://www.pa.gov/content/dam/copapwp-pagov/en/dos/resources/voting-and-elections/bulk-data/ElectionReturns_2010_General_PrecinctReturns.txt>; <https://clerk.house.gov/member_info/electionInfo/2010election.pdf>; <https://www.co.fulton.pa.us/files/elections/sample-ballots/2010b/ayr.pdf>; <https://www.pa.gov/content/dam/copapwp-pagov/en/dos/resources/voting-and-elections/bulk-data/ElectionReturns_2010_General_ReadMe.txt>; <https://www.co.fulton.pa.us/files/elections/sample-ballots/2010a/dem-ayr.pdf>; <https://www.co.fulton.pa.us/files/elections/sample-ballots/2010a/rep-ayr.pdf>; <https://www.co.fulton.pa.us/files/elections/results/2010%20General%20Primary%20-%20Democratic%20-%20Official%20Results.pdf>; <https://www.pa.gov/content/dam/copapwp-pagov/en/dos/resources/voting-and-elections/bulk-data/ElectionReturns_2010_Primary_PrecinctReturns.txt>; <https://clerk.house.gov/member_info/electionInfo/2010/nominees_112th.pdf>.

Blair County official Democratic primary report, page 4, explicitly labels Conners (W): 733 votes in that county only; districtwide write-in count not verified. Pennsylvania precinct file and national canvass may differ; do not substitute the county total for the district.

**Reconciliation:** The blind academic extract contains no Democratic primary candidate and no numerical result for Shuster. FEC reports 56,828 for Shuster. Blair County confirms Conners as a Democratic primary write-in (733 there only), not a November write-in. Districtwide primary write-in count not_found.

### C41 | 2010 Ohio, US House 11

- **Ballot / filing evidence:** <https://clerk.house.gov/member_info/electionInfo/2010/nominees_112th.pdf#page=28>. House Clerk, November nominee list compiled from official sources, PDF page 28. District 11 lists Marcia L. Fudge, Democrat, and Thomas Pekarek, Republican. Compare the contemporary district ballot listing and county return; Pekarek was a write-in at the primary stage. This is a national candidate list, not a state certification or specimen; exact typography not independently shown. Not counted as a complete state/county ballot or certification.
- **November counts:** <https://www.boe.cuyahogacounty.gov/docs/default-source/boe/elections/2010-11-2-general-election-results.pdf?sfvrsn=45248f_1>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1677/results10.xls>, 2010 US House & Senate Results, rows 3824–3830.
- **Primary:** <https://www.fec.gov/documents/1677/results10.xls>. Published contest header and notes: <https://www.fec.gov/documents/1674/federalelections2010.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2010election/#page=41>. Primary: <https://doi.org/10.7910/DVN/26448>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://www.news-herald.com/2010/08/06/more-candidates-issues-make-nov-2-ballots>; <https://www.news-herald.com/2010/11/02/a-glance-at-todays-ballot>; <https://www.boe.cuyahogacounty.gov/docs/default-source/boe/elections/2010-05-04-primary-election-results.pdf?sfvrsn=a45e3a3_1>; <https://www.fec.gov/documents/1674/federalelections2010.pdf>; <https://www.ohiosos.gov/elections/election-results-and-data/2010-elections-results>.

May Republican primary canvass shows the only line as WRITE-IN (877 ballot marks); FEC records 237 official valid votes for Pekarek. November coverage includes both Fudge and Pekarek as ballot candidates; final canvass names both.

**Reconciliation:** Academic primary tabulation has Fudge 46,428, Reilly 5,235, Powell 2,696 and no Republican. The certified-results compilation reports 47,773, 5,385, 2,783 and Pekarek 237. Use the final totals; Pekarek was a primary write-in.

### C42 | 2010 Virginia, US House 6

- **Ballot / filing evidence:** <https://web.archive.org/web/20110629195351/http://www.sbe.virginia.gov/cms/Cidate_Information/Cidate_Lists/CidatesList-Results.asp?ED=11%2F2%2F2010&ET=General&LOC=ALL&OFF=Member+House+of+Representatives&PTY=>. Virginia State Board of Elections Candidates Information, Tuesday, November 02, 2010 General Elections. Member House of Representatives, 6th District lists Robert W. ''Bob'' Goodlatte (R), Stuart M. Bain (L), Jeffrey W. Vanke (I). State candidate list rather than ballot facsimile.
- **November counts:** <https://historical.elections.virginia.gov/contest/27366>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1677/results10.xls>, 2010 US House & Senate Results, rows 4916–4920.
- **Primary:** <https://www.fec.gov/documents/1677/results10.xls>. Published contest header and notes: <https://www.fec.gov/documents/1674/federalelections2010.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2010election/#page=53>. Primary: <https://en.wikipedia.org/wiki/2010_United_States_House_of_Representatives_elections_in_Virginia#District_6>. Secondary source explicitly says no primary opposition for Goodlatte; not a primary ballot specimen.

Independent (I), not Independent Green (IG), is the published designation for Vanke. No Democratic name in the state list.

### C43 | 2010 Kentucky, US House 1

- **Ballot / filing evidence:** <https://www.columbiamagazine.com/photoarchive.php?photo_id=37683>. Adair County all-precincts official ballot facsimile from County Court Clerk Sheila Blair, photo dated Nov. 1, for Nov. 2, 2010, first column. Two names and blank write-in.
- **November counts:** <https://elect.ky.gov/SiteCollectionDocuments/Election%20Results/2010-2019/2010/off2010gen.pdf>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1677/results10.xls>, 2010 US House & Senate Results, rows 1987–1989.
- **Primary:** <https://www.fec.gov/documents/1677/results10.xls>. Published contest header and notes: <https://www.fec.gov/documents/1674/federalelections2010.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2010election/#page=22>. Primary: <https://doi.org/10.7910/DVN/26448>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://www.columbiamagazine.com/photos/37683.jpg>; <https://www.columbiamagazine.com/photoarchive.php?photo_id=37683>.

### C44 | 2010 California, US House 30

- **Ballot / filing evidence:** <https://elections.cdn.sos.ca.gov/statewide-elections/2010-general/certified-list.pdf>. California Secretary of State, Official Certified List of Candidates, November 2010 general election; PDF page 40, United States Representative District 30.
- **November counts:** <https://elections.cdn.sos.ca.gov/sov/2010-general/complete-sov.pdf>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1677/results10.xls>, 2010 US House & Senate Results, rows 614–626.
- **Primary:** <https://www.fec.gov/documents/1677/results10.xls>. Published contest header and notes: <https://www.fec.gov/documents/1674/federalelections2010.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2010election/#page=8>. Primary: <https://elections.cdn.sos.ca.gov/sov/2010-primary/pdf/2010-complete-sov.pdf>. Complete state primary summary; superior to academic D/R-only comparison.
- **Supporting documents:** <https://elections.cdn.sos.ca.gov/sov/2010-primary/pdf/20-35-sov-summary-primary.pdf>; <https://elections.cdn.sos.ca.gov/statewide-elections/2010-general/write-in-certified-list.pdf>.

Wilkerson defeated David Benning 10,270 to 10,231 in the Republican primary; no District 30 in the October 26 certified general write-in list, which jumps from District 22 to 31 on pages 5-6.

**Reconciliation:** The initial academic primary extract had Robert A. Flutie 4,263 and no count for Waxman. California’s official summary gives Flutie 4,264 and Waxman 55,952.

### C45 | 2012 Georgia, US House 8

- **Ballot / filing evidence:** <https://web.archive.org/web/20121125203232id_/http://qual.sos.state.ga.us/QualifyingSearchResults.asp?RaceID=1>. Georgia SOS: “Candidates on the November 6, 2012 General Election Ballot,” archived Nov. 25, 2012. U.S. Representative, District 8 lists only Austin Scott (Incumbent); Party: Republican.
- **November counts:** <https://results.sos.ga.gov/results/public/Georgia/elections/2012NovGen>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1682/2012congresults.xls>, 2012 US House & Senate Results, rows 1070–1072.
- **Primary:** <https://www.fec.gov/documents/1682/2012congresults.xls>. Published contest header and notes: <https://www.fec.gov/documents/1689/federalelections2012.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2012election/#page=18>. Primary: <https://doi.org/10.7910/DVN/CXVMSY>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://ballotpedia.org/Georgia%27s_8th_Congressional_District_elections,_2012>.

### C46 | 2012 Michigan, US House 2

- **Ballot / filing evidence:** <https://web.archive.org/web/20121108090808id_/http://miboecfr.nictusa.com:80/election/candlist/12GEN/12GEN_CL.HTM>. Michigan SOS 2012 General Election Candidate Listing, district 2. German has method Advanced Write-In and a DEM general nomination. Kent County calls the same candidacy Primary Nomination; not a general write-in. Party codes from the listing.
- **November counts:** <https://mvic.sos.state.mi.us/votehistory/Index?type=C&electionDate=11-6-2012>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1682/2012congresults.xls>, 2012 US House & Senate Results, rows 1958–1965.
- **Primary:** <https://www.fec.gov/documents/1682/2012congresults.xls>. Published contest header and notes: <https://www.fec.gov/documents/1689/federalelections2012.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2012election/#page=32>. Primary: <https://doi.org/10.7910/DVN/CXVMSY>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://www.kentcountymi.gov/DocumentCenter/View/475/CandidatesProposals-PDF>; <https://www.masoncountypress.com/wp-content/uploads/2012/10/110612-Candidate.pdf>.

### C47 | 2012 Texas, US House 31

- **Ballot / filing evidence:** <https://web.archive.org/web/20121101232206id_/http://www.sos.state.tx.us/elections/candidates/general/2012gensbs.shtml>. Texas Secretary of State, 2012 November General Election Candidates, side-by-side statewide listing archived November 1. U.S. Representative District 31 lists John R. Carter, Stephen M. Wyman and Ethan Garofolo in their respective party columns.
- **November counts:** <https://elections.sos.state.tx.us/elchist164_state.htm>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1682/2012congresults.xls>, 2012 US House & Senate Results, rows 4314–4320.
- **Primary:** <https://www.fec.gov/documents/1682/2012congresults.xls>. Published contest header and notes: <https://www.fec.gov/documents/1689/federalelections2012.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2012election/#page=60>. Primary: <https://doi.org/10.7910/DVN/CXVMSY>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.

### C48 | 2012 Arizona, US House 7

- **Ballot / filing evidence:** <https://apps.azsos.gov/election/2012/General/fulllisting.htm>. Arizona SOS 2012 General Election Full Listing, September 28: CD7 PASTOR, ED (Democratic) and COBB, JOE (Libertarian), no Republican or write-in.
- **November counts:** <https://apps.azsos.gov/election/2012/General/Canvass2012GE.pdf>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1682/2012congresults.xls>, 2012 US House & Senate Results, rows 150–157.
- **Primary:** <https://www.fec.gov/documents/1682/2012congresults.xls>. Published contest header and notes: <https://www.fec.gov/documents/1689/federalelections2012.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2012election/#page=4>. Primary: <https://doi.org/10.7910/DVN/CXVMSY>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://www.presidency.ucsb.edu/sites/default/files/election-maps/2012/az.pdf>.

Scott Fistler was a Republican primary write-in, not a listed general-election candidate.

### C49 | 2012 Maryland, US House 1

- **Ballot / filing evidence:** <https://elections.maryland.gov/elections/archive/2012/general_ballot_proofs/15.pdf>. State of Maryland, Kent County official ballot proof, Nov. 6, 2012, p. 1: Wendy Rosen, Democratic; Andy Harris, Republican; Muir Wayne Boda, Libertarian; generic Write-in. None of the registered write-ins was printed by name. Filing list distinguishes all three write-ins and Marc Cohen’s failed petition.
- **November counts:** <https://elections.maryland.gov/elections/archive/2012/results/general/gen_results_2012_4_008X.html>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1682/2012congresults.xls>, 2012 US House & Senate Results, rows 1687–1697.
- **Primary:** <https://www.fec.gov/documents/1682/2012congresults.xls>. Published contest header and notes: <https://www.fec.gov/documents/1689/federalelections2012.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2012election/#page=29>. Primary: <https://doi.org/10.7910/DVN/CXVMSY>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://www.msa.maryland.gov/msa/mdmanual/42electg/html/2012/2012usrep.html>; <https://elections.maryland.gov/elections/archive/2012/general_candidates/gen_listings_2012_4_008X.html>; <https://www.myeasternshoremd.com/news/state_regional/article_543b630c-fb77-11e1-b0c0-0019bb2963f4.html>; <https://www.stardem.com/news/election_2012/article_7d101b9c-1ea9-11e2-9e81-0019bb2963f4.html>.

### C50 | 2014 Texas, US House 16

- **Ballot / filing evidence:** <https://ep-county-elections-production.s3.amazonaws.com/documents/files/000/000/569/original/SAMPLE_BALLOT_GENERAL_ELECTION.pdf?1450312141>. El Paso County, Nov. 4, 2014, general election sample ballot p. 1A, District 16: COREY ROEN (REP; 17), BETO O'ROURKE (DEM; 18), JAIME O. PEREZ (LIB; 19). No write-in field for this contest.
- **November counts:** <https://www.fec.gov/documents/1705/results14.xls>. 2014 US House Results by State, rows 3135–3140
- **Primary:** <https://www.fec.gov/documents/1705/results14.xls>. Published contest header and notes: <https://www.fec.gov/documents/1699/federalelections2014.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2014election/#page=47>. Primary: <https://doi.org/10.7910/DVN/CXVMSY>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://epcountyvotes.com/election-archives>.

### C51 | 2014 Alabama, US House 6

**Reconciliation:** The blind primary series has 47,524 for Gary Palmer and 27,329 for Paul DeMarco in the July 15 runoff. The FEC official figures, Alabama District 6 runoff column, give 47,525 and 27,333; use those. The blind Clerk general-election write-in aggregate of 213 agrees with the state. The subsequent county-appendix breakdown is additional evidence, not a different district total.

County write-in totals: Bibb 6; Blount 11; Chilton 4; Coosa 3; Jefferson 124; Shelby 65. These total 213. The candidate CSV records verified appendix counts by named recipient in source_detail, not as districtwide candidate totals. 191 remain unallocated in this transcription. Official returns: <https://www.sos.alabama.gov/sites/default/files/voter-pdfs/2014/2014GeneralResults-WriteInOnly.pdf>; <https://www.sos.alabama.gov/sites/default/files/voter-pdfs/2014/2014GeneralResults-WithoutWriteIn.pdf#page=14>; <https://www.sos.alabama.gov/sites/default/files/voter-pdfs/2014/2014GeneralResults-WithoutWriteIn.pdf#page=15>.

- **Ballot / filing evidence:** <https://www.sos.alabama.gov/sites/default/files/voter-pdfs/2014-sample-ballots/Shelby-2014-Sample.pdf>. Alabama SOS, Shelby County official sample ballot, 6th Congressional District: MARK LESTER, Democrat; GARY PALMER, Republican; blank Write-in.
- **November counts:** <https://www.fec.gov/documents/1705/results14.xls>. 2014 US House Results by State, rows 30–41
- **Primary:** <https://www.fec.gov/documents/1705/results14.xls>. Published contest header and notes: <https://www.fec.gov/documents/1699/federalelections2014.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2014election/#page=3>. Primary: <https://doi.org/10.7910/DVN/CXVMSY>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://www.apr.org/politics-government/2014-08-07/democratic-nominee-leaving-ala-6th-district-race>; <https://www.alreporter.com/2014/08/18/lester-will-be-democratic-candidate-in-the-sixth-congressional-district>; <https://ballotpedia.org/Avery_Vise>; <https://www.sos.alabama.gov/sites/default/files/voter-pdfs/2014/2014GeneralResults-WriteInOnly.pdf>.

Palmer won the July 15 Republican primary runoff. The state write-in appendix includes county-level precinct canvass sheets, some handwritten; statewide aggregate 213, individual counts not exhaustively reconciled.

### C52 | 2014 Washington, US House 4

- **Ballot / filing evidence:** <https://www.douglascountywa.gov/DocumentCenter/View/1432/2014GenSampleballot?bidId=>. Douglas County, November 4, 2014 sample/provisional general ballot, page 1, Congressional District 4 U.S. Representative: Clint Didier, Dan Newhouse, each (Prefers Republican Party), and Write-in.
- **November counts:** <https://results.vote.wa.gov/results/20141104/congressional-district-4-us-representative.html>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1705/results14.xls>, 2014 US House Results by State, rows 3507–3519.
- **Primary:** <https://www.fec.gov/documents/1705/results14.xls>. Published contest header and notes: <https://www.fec.gov/documents/1699/federalelections2014.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2014election/#page=51>. Primary: <https://ballotpedia.org/Washington%27s_4th_Congressional_District_elections,_2014>. August 5 top-two slate. Didier and Newhouse both advanced.
- **Supporting documents:** <https://www.sos.wa.gov/sites/default/files/2022-05/Voters%2520Pamphlet%25202014.pdf>; <https://results.vote.wa.gov/results/20140805/congressional-district-4-us-representative.html>.

Two Republican-preferring candidates advanced; no Democrat on November ballot. State result explicitly excludes write-ins from its two-name total. The state’s August 5 final primary totals were Didier 33,965 and Newhouse 27,326, not the smaller unofficial election-night counts sometimes reproduced.

### C53 | 2014 California, US House 34

- **Ballot / filing evidence:** <https://elections.cdn.sos.ca.gov/statewide-elections/2014-general/general-certified-list.pdf>. California Secretary of State, Official Certified List of Candidates, November 2014 general election; PDF page 24, United States Representative District 34.
- **November counts:** <https://elections.cdn.sos.ca.gov/sov/2014-general/pdf/06-summary.pdf>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1705/results14.xls>, 2014 US House Results by State, rows 361–365.
- **Primary:** <https://www.fec.gov/documents/1705/results14.xls>. Published contest header and notes: <https://www.fec.gov/documents/1699/federalelections2014.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2014election/#page=8>. Primary: <https://elections.cdn.sos.ca.gov/sov/2014-primary/pdf/2014-complete-sov.pdf>. Official top-two primary; Jonathan Turner Smith was a primary write-in.
- **Supporting documents:** <https://elections.cdn.sos.ca.gov/sov/2014-primary/pdf/63-congress.pdf>; <https://www.sos.ca.gov/elections/primary-elections-california>.

Top two were both Democrats (Becerra and Edwards); Howard Johnson was Peace and Freedom, Jonathan Turner Smith an NPP primary write-in. Neither made the November list.

### C54 | 2014 Nevada, US House 1

- **Ballot / filing evidence:** <https://elections.clarkcountynv.gov/voterrequests/sampleballot/14G/EngPDFs/100.pdf>. Clark County General Election Ballot, November 4, 2014, style 100, PDF p. 1 (printed p. 4). REPRESENTATIVE IN CONGRESS, DISTRICT 1: Bakari, Kamau | IAP; Charles, Richard “Ricardo Carlos” | LIB; Teijeiro, Annette | REP; Titus, Dina | DEM. No write-in or None of These Candidates option for this office. Independently checked style 150, same field and labels.
- **November counts:** <https://www.nvsos.gov/soselectionpages/results/2014StatewideGeneral/Clark.aspx>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1705/results14.xls>, 2014 US House Results by State, rows 1834–1842.
- **Primary:** <https://www.fec.gov/documents/1705/results14.xls>. Published contest header and notes: <https://www.fec.gov/documents/1699/federalelections2014.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2014election/#page=28>. Primary: <https://doi.org/10.7910/DVN/CXVMSY>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://www.nvsos.gov/soselectionpages/results/2014StatewideGeneral/ElectionSummary.aspx>; <https://ivoterguide.com/race/2144/election/307>; <https://www.clarkcountynv.gov/government/elections/ballot-organization-and-rules>; <https://clerk.house.gov/member_info/electionInfo/2014/114-nominations.pdf>; <https://elections.clarkcountynv.gov/voterrequests/sampleballot/14G/EngPDFs/150.pdf>.

State official district results, 307 of 307 precincts, 80,299 votes. None of These Candidates appears for statewide races, not CD1. Nevada law prohibited candidate write-ins (NRS 293.270).

### C55 | 2014 California, US House 23

- **Ballot / filing evidence:** <https://elections.cdn.sos.ca.gov/statewide-elections/2014-general/general-certified-list.pdf>. California Secretary of State, Official Certified List of Candidates, November 2014 general election; PDF page 19, United States Representative District 23.
- **November counts:** <https://elections.cdn.sos.ca.gov/sov/2014-general/pdf/06-summary.pdf>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1705/results14.xls>, 2014 US House Results by State, rows 281–286.
- **Primary:** <https://www.fec.gov/documents/1705/results14.xls>. Published contest header and notes: <https://www.fec.gov/documents/1699/federalelections2014.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2014election/#page=7>. Primary: <https://elections.cdn.sos.ca.gov/sov/2014-primary/pdf/2014-complete-sov.pdf>. Official top-two primary. All but McCarthy were primary write-ins. Garcia advanced to a certified November printed line.
- **Supporting documents:** <https://elections.cdn.sos.ca.gov/sov/2014-primary/pdf/63-congress.pdf>; <https://www.sos.ca.gov/elections/primary-elections-california>.

June 3 primary: Raul Garcia (Democratic) was a qualified write-in, 313 votes, and the runner-up to Kevin Mc Carthy, 58,334. Garcia appeared as a printed November candidate, not a November write-in. State certified list and Statement of Vote use Mc Carthy with a space.

### C56 | 2014 Louisiana, US House 4

Withdrawal reason not_found where noted in contest_summary.csv.

- **Ballot / filing evidence:** <https://voterportal.sos.la.gov/CandidateInquiry/StatewideCandidate/CandidateList?electionId=272&officeIds=47642>. Louisiana SOS Candidate Inquiry for U.S. Representative, 4th Congressional District: Justin Ansley (Democrat, filed Aug. 22, flagged Withdrew), John Fleming (Republican), Randall Lord (Libertarian). Qualification roster, not a physical ballot.
- **November counts:** <https://voterportal.sos.la.gov/static/2014-11-04/resultsRace/Congressional>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1705/results14.xls>, 2014 US House Results by State, rows 1232–1234.
- **Primary:** <https://www.fec.gov/documents/1705/results14.xls>. Published contest header and notes: <https://www.fec.gov/documents/1699/federalelections2014.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2014election/#page=20>. Primary: <https://history.house.gov/Institution/Election-Statistics/2014election/#page=20>. Louisiana November all-candidate election; the top candidate received a majority. No preceding D/R primary should be inferred.
- **Supporting documents:** <https://ballotpedia.org/Justin_Ansley>.

November 4 open/majority primary elected Fleming outright (73.43%); no December congressional runoff here.

### C57 | 2014 North Carolina, US House 13

- **Ballot / filing evidence:** <https://www.wakeforestnc.gov/sites/default/files/uploads/communications/2014/nov4_2014_sample_ballot.pdf>. Wake County official general election ballot, Nov. 4, 2014, style 095, first side. US House of Representatives District 13: George Holding (Republican); Brenda Cleary (Democrat). No write-in line for this contest, unlike the US Senate contest immediately above.
- **November counts:** <https://er.ncsbe.gov/?contest=0&county_id=0&election_dt=11%2F04%2F2014&office=FED>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1705/results14.xls>, 2014 US House Results by State, rows 2408–2413.
- **Primary:** <https://www.fec.gov/documents/1705/results14.xls>. Published contest header and notes: <https://www.fec.gov/documents/1699/federalelections2014.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2014election/#page=38>. Primary: <https://doi.org/10.7910/DVN/CXVMSY>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://www.ncsbe.gov/results-data/candidate-lists>.

### C58 | 2014 Ohio, US House 13

- **Ballot / filing evidence:** <https://www.boe.ohio.gov/summit/c/election/20141104/CANLISTNOV.pdf>. Summit County Board of Elections, Nov. 4 candidate list (Aug. 27, subject to withdrawal), p. 1: Tim Ryan (D), Thomas Pekarek (R), David Allen Pastorius (Write-In) (R). The 45-day federal absentee notice separately lists the two named candidates.
- **November counts:** <https://www.fec.gov/resources/cms-content/documents/federalelections2014.pdf>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1705/results14.xls>, 2014 US House Results by State, rows 2531–2537.
- **Primary:** <https://www.fec.gov/documents/1705/results14.xls>. Published contest header and notes: <https://www.fec.gov/documents/1699/federalelections2014.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2014election/#page=40>. Primary: <https://doi.org/10.7910/DVN/CXVMSY>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://www.boe.ohio.gov/summit/c/election/20141104/45DayNov.pdf>; <https://www.portagecounty-oh.gov/sites/g/files/vyhlif3706/f/uploads/valid_write-in_votes_cast_-_official_canvass.pdf>.

Portage County’s May 6 official valid write-in canvass expressly identifies Pekarek as a Republican primary write-in (51 Portage County votes); FEC districtwide count 351. Pastorius listed with Republican affiliation on county document but no printed November name or party line.

### C59 | 2016 Pennsylvania, US House 5

- **Ballot / filing evidence:** <http://www.co.centre.pa.us/centreco/elections/sample/2016g/2016%20general%20election%20State%20College%20South%202%2020.pdf>. Centre County State College South 2 official sample ballot, back, REP IN CONGRESS 5th: Kerith Strano Taylor DEMOCRATIC, Glenn GT Thompson REPUBLICAN, Write-in.
- **November counts:** <https://www.electionreturns.pa.gov/api/ElectionReturn/GetOfficeData?officeId=11&methodName=GetOfficeDetails&electionid=54&electiontype=G&isactive=0>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1890/federalelections2016.xlsx>, 2016 US House Results by State, rows 3062–3070.
- **Primary:** <https://www.fec.gov/documents/1890/federalelections2016.xlsx>. Published contest header and notes: <https://www.fec.gov/documents/1889/federalelections2016.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2016election/#page=65>. Primary: <https://doi.org/10.7910/DVN/CXVMSY>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee. Supplemental candidate-page check: <https://www.thegreenpapers.com/G16/PA>.
- **Supporting documents:** <https://www.pa.gov/content/dam/copapwp-pagov/en/dos/resources/voting-and-elections/bulk-data/ElectionReturns_2016_General_PrecinctReturns.txt>; <https://clerk.house.gov/member_info/electionInfo/2016/115-nominations.pdf>; <https://www.electionreturns.pa.gov/General/SummaryResults?ElectionID=54&ElectionType=G&IsActive=0>.

**Reconciliation:** The raw Clerk lists no write-in total; FEC reports 388 scattered votes. Keep the FEC residual separately, not as a named candidate.

### C60 | 2016 New York, US House 17

- **Ballot / filing evidence:** <https://elections.ny.gov/system/files/documents/2023/12/2016amendedfederalcertificationfornov82016genelection.pdf>. NY State Board amended federal certification, Oct. 3, 2016, numbered page 15: Lowey alone, Democratic, Working Families, Women’s Equality.
- **November counts:** <https://results.elections.ny.gov/document/116?page=16>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1890/federalelections2016.xlsx>, 2016 US House Results by State, rows 2491–2496.
- **Primary:** <https://www.fec.gov/documents/1890/federalelections2016.xlsx>. Published contest header and notes: <https://www.fec.gov/documents/1889/federalelections2016.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2016election/#page=54>. Primary: <https://doi.org/10.7910/DVN/CXVMSY>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee. Supplemental candidate-page check: <https://www.thegreenpapers.com/G16/NY>.
- **Supporting documents:** <https://ny.elstats2.civera.com/eng/files/serve/116>; <https://ballotpedia.org/New_York's_17th_Congressional_District_election,_2016>; <https://clerk.house.gov/member_info/electionInfo/2016/115-nominations.pdf>.

Original canvass p. 16 calls third line WEP; modern state CSV erroneously expands it as We the People. 108,978 blank and 8 void are not votes for candidates. Combined Lowey 214,530.

**Reconciliation:** The supplementary independent table classified 108,978 blank ballots as write-ins. New York separates blank (108,978), void (8) and scattering (2,055). Only scattering is included in the write-in field.

### C61 | 2016 Michigan, US House 4

- **Ballot / filing evidence:** <https://www.isabellacounty.org/images/stories/pdf/clerk/election/Isabella%20November%208%202016%20General%20Election%20Ballots/Rolland%20Township.pdf>. Isabella County, Rolland Township official ballot, November 8, 2016. All six names and parties are printed, including Debra Wirth (Democratic).
- **November counts:** <https://mvic.sos.state.mi.us/votehistory/Index?type=C&electionDate=11-8-2016>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1890/federalelections2016.xlsx>, 2016 US House Results by State, rows 1711–1720.
- **Primary:** <https://www.fec.gov/documents/1890/federalelections2016.xlsx>. Published contest header and notes: <https://www.fec.gov/documents/1889/federalelections2016.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2016election/#page=34>. Primary: <https://doi.org/10.7910/DVN/CXVMSY>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee. Supplemental candidate-page check: <https://www.thegreenpapers.com/G16/MI>.

Wirth won the nomination by primary write-in; the general ballot literally prints Debra Wirth. Do not code as a November write-in.

### C62 | 2016 Pennsylvania, US House 13

- **Ballot / filing evidence:** <https://vote.phila.gov/files/ballot_paper/27c2b895-cdfa-31db-e6db-57fe9c890a39.pdf>. Philadelphia official sample ballot, 13th district, shows Brendan F Boyle [106] only plus write-in.
- **November counts:** <https://www.electionreturns.pa.gov/api/ElectionReturn/GetOfficeData?officeId=11&methodName=GetOfficeDetails&electionid=54&electiontype=G&isactive=0>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1890/federalelections2016.xlsx>, 2016 US House Results by State, rows 3141–3148.
- **Primary:** <https://www.fec.gov/documents/1890/federalelections2016.xlsx>. Published contest header and notes: <https://www.fec.gov/documents/1889/federalelections2016.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2016election/#page=65>. Primary: <https://doi.org/10.7910/DVN/CXVMSY>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee. Supplemental candidate-page check: <https://www.thegreenpapers.com/G16/PA>.
- **Supporting documents:** <https://www.pa.gov/content/dam/copapwp-pagov/en/dos/resources/voting-and-elections/bulk-data/ElectionReturns_2016_General_PrecinctReturns.txt>; <https://vote.phila.gov/archive/en/voters/candidates-for-office/item/456-2016-general-election-candidates.html>; <https://www.pa.gov/content/dam/copapwp-pagov/en/dos/programs/voting-and-elections/running-for-office/2016/2016%20Petition%20Objection%20Cases(2).pdf>; <https://ballotpedia.org/Armond_James>; <https://clerk.house.gov/member_info/electionInfo/2016/115-nominations.pdf>; <https://www.electionreturns.pa.gov/General/SummaryResults?ElectionID=54&ElectionType=G&IsActive=0>.

**Reconciliation:** The raw Clerk lists Boyle alone with no write-in total. FEC reports 237 scattered. The Philadelphia ballot prints Boyle only, with a write-in space.

### C63 | 2016 Arizona, US House 8

- **Ballot / filing evidence:** <https://apps.azsos.gov/election/2016/general/home.htm>. Arizona SOS General Election candidate list: Franks, Trent (REP); Salazar, Mark (GRN); Keener, Hayden, III (REP), the only listed write-in. Keener nomination paper specifies exact notice name.
- **November counts:** <https://apps.azsos.gov/election/2016/General/Official%20Signed%20State%20Canvass.pdf>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/1890/federalelections2016.xlsx>, 2016 US House Results by State, rows 159–167.
- **Primary:** <https://www.fec.gov/documents/1890/federalelections2016.xlsx>. Published contest header and notes: <https://www.fec.gov/documents/1889/federalelections2016.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2016election/#page=5>. Primary: <https://doi.org/10.7910/DVN/CXVMSY>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee. Supplemental candidate-page check: <https://www.thegreenpapers.com/G16/AZ>.
- **Supporting documents:** <https://apps.azsos.gov/election/2016/General/document/nomination/Keener_Nomination_Paper.pdf>; <https://elections.maricopa.gov/asset/jcr:10809ecd-d4cc-41b4-a57e-23ac76386d5d/08-30-2016%20Final%20Write-In%20Report%20Summary%20AUG%202016.pdf>.

Joe DeVivo received 640 Democratic primary write-in votes, but does not appear in the state general list or canvass; do not allocate the 75 to him. Mark Salazar qualified via the Green primary write-in route.

**Reconciliation:** Supplementary independent candidate page carried Joe DeVivo as a possible November write-in, no tally. Arizona’s November list and canvass identify Hayden Keener III (Republican write-in), 75. DeVivo received 640 in the Democratic primary, not 75 in November.

### C64 | 2018 California, US House 6

- **Ballot / filing evidence:** <https://elections.cdn.sos.ca.gov/statewide-elections/2018-general/cert-list-candidates.pdf>. California Secretary of State, Official Certified List of Candidates, November 2018 general election; PDF page 7, United States Representative District 6.
- **November counts:** <https://elections.cdn.sos.ca.gov/sov/2018-general/sov/48-congress.pdf>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/2706/federalelections2018.xlsx>, 2018 US House Results by State, rows 227–230.
- **Primary:** <https://www.fec.gov/documents/2706/federalelections2018.xlsx>. Published contest header and notes: <https://www.fec.gov/documents/2705/federalelections2018.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2018election/#page=6>. Primary: <https://elections.cdn.sos.ca.gov/sov/2018-primary/sov/2018-complete-sov.pdf>. Official top-two primary; Ralph Nwobi is marked W/I. Supplemental candidate-page check: <https://www.thegreenpapers.com/G18/CA>.
- **Supporting documents:** <https://elections.cdn.sos.ca.gov/sov/2018-primary/sov/2018-complete-sov.pdf>; <https://www.sos.ca.gov/elections/primary-elections-california>.

June 5 primary: Democratic write-in Ralph Nwobi received 9 votes and did not advance; the two Democrats printed for November were Matsui and Jefferson.

### C65 | 2018 Florida, US House 17

Literal specimen labels for Freeman and Steube: not_found. Party columns in the summary identify their established affiliations.

- **Ballot / filing evidence:** <https://dos.elections.myflorida.com/candidates/CanList.asp?elecid=20181106-GEN>. Florida Division of Elections 2018 general candidate listing, District 17 (candidate statuses, not an image of the printed ballot). The Sun, November 4, 2018, p. 5, explicitly confirms that the deceased Freeman remained printed and Ellison would receive the votes; newspaper link under supporting documents.
- **November counts:** <https://www.fec.gov/documents/2705/federalelections2018.pdf>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/2706/federalelections2018.xlsx>, 2018 US House Results by State, rows 821–829.
- **Primary:** <https://www.fec.gov/documents/2706/federalelections2018.xlsx>. Published contest header and notes: <https://www.fec.gov/documents/2705/federalelections2018.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2018election/#page=12>. Primary: <https://doi.org/10.7910/DVN/CXVMSY>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee. Supplemental candidate-page check: <https://www.thegreenpapers.com/G18/FL>.
- **Supporting documents:** <https://dos.elections.myflorida.com/candidates/CanDetail.asp?account=69497>; <https://dos.elections.myflorida.com/candidates/CanList.asp?elecid=20181106-GEN>; <https://floridapolitics.com/archives/276347-allen-ellison-will-replace-april-freeman-in-cd17-race>; <https://ufdcimages.uflib.ufl.edu/AA/00/01/66/16/01986/11-04-2018.pdf>.

April Freeman’s ballot line drew 117,194; state credited those votes to Allen Ellison.

**Reconciliation:** The raw Clerk lists the credited Democrat, Allen L. Ellison. The ballot name remained April Freeman. One credit of 117,194 to Ellison.

### C66 | 2018 Massachusetts, US House 4

- **Ballot / filing evidence:** <https://freetownma.gov/DocumentCenter/View/544/Nov-6-2018-State-Election-PDF>. Town of Freetown, Commonwealth of Massachusetts, Nov. 6, 2018 state election sample ballot, precincts 1 and 2, PDF page 1. Representative in Congress, Fourth District: one named choice, Joseph P. Kennedy, III (Democratic), plus a blank write-in space.
- **November counts:** <https://electionstats.state.ma.us/elections/view/131568>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/2706/federalelections2018.xlsx>, 2018 US House Results by State, rows 1743–1748.
- **Primary:** <https://www.fec.gov/documents/2706/federalelections2018.xlsx>. Published contest header and notes: <https://www.fec.gov/documents/2705/federalelections2018.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2018election/#page=23>. Primary: <https://doi.org/10.7910/DVN/CXVMSY>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee. Supplemental candidate-page check: <https://www.thegreenpapers.com/G18/MA>.
- **Supporting documents:** <https://electionstats.state.ma.us/elections/view/132015>.

Massachusetts separately records 71,111 blanks; these are not candidate or write-in votes.

**Reconciliation:** The supplemental independent extraction marked 71,111 blanks as write-ins. The state distinguishes blanks from All Others (5,727). Only the latter goes in write_ins.

### C67 | 2018 California, US House 44

- **Ballot / filing evidence:** <https://elections.cdn.sos.ca.gov/statewide-elections/2018-general/cert-list-candidates.pdf>. California Secretary of State, Official Certified List of Candidates, November 2018 general election; PDF page 16, United States Representative District 44.
- **November counts:** <https://elections.cdn.sos.ca.gov/sov/2018-general/sov/48-congress.pdf>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/2706/federalelections2018.xlsx>, 2018 US House Results by State, rows 462–466.
- **Primary:** <https://www.fec.gov/documents/2706/federalelections2018.xlsx>. Published contest header and notes: <https://www.fec.gov/documents/2705/federalelections2018.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2018election/#page=8>. Primary: <https://elections.cdn.sos.ca.gov/sov/2018-primary/sov/2018-complete-sov.pdf>. Official top-two primary. Supplemental candidate-page check: <https://www.thegreenpapers.com/G18/CA>.
- **Supporting documents:** <https://lasentinel.net/compton-mayor-aja-brown-withdraws-from-congressional-run.html>; <https://lbpost.com/news/politics/actress-stacey-dash-drops-out-of-congressional-race-for-44th-district>; <https://barragan.house.gov/2021/03/22/this-is-the-current-and-future-congresswoman-for-carson-compton-and-what-she-stands-for-2>; <https://elections.cdn.sos.ca.gov/sov/2018-primary/sov/2018-complete-sov.pdf>; <https://www.sos.ca.gov/elections/primary-elections-california>.

### C68 | 2018 Wisconsin, US House 8

- **Ballot / filing evidence:** <https://www.browncountywi.gov/i/f/files/County-Clerk/Elections/Sample%20Ballots/2018/NOVEMBER/20181106%20Sample%20Ballots.pdf>. Brown County, Nov. 6, 2018 sample ballots, Representative in Congress District 8: named lines followed by blank write-in.
- **November counts:** <https://elections.wi.gov/sites/default/files/legacy/County%2520by%2520County%2520Report-2018%2520Gen%2520Election-Congress_0.pdf>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/2706/federalelections2018.xlsx>, 2018 US House Results by State, rows 4656–4669.
- **Primary:** <https://www.fec.gov/documents/2706/federalelections2018.xlsx>. Published contest header and notes: <https://www.fec.gov/documents/2705/federalelections2018.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2018election/#page=56>. Primary: <https://doi.org/10.7910/DVN/CXVMSY>. Pettigrew-Owen-Wanless (1956-2010) or Miller-Camberg (2012-2018), America Votes series. Major-party primary records only. No November ballot or minor-party filing inference. Names as coded; numeric 1/0 placeholders not interpreted as actual votes. Dataset may omit write-in bids or unopposed and non-ballot nominations; winner is its coding, not an adjudicated November nominee.
- **Supporting documents:** <https://elections.wi.gov/election-result/2018-fall-general-election-results>.

Scattering 99 is a districtwide aggregate, not a named candidate.

### C69 | 2020 Maryland, US House 4

- **Ballot / filing evidence:** <https://elections.maryland.gov/elections/archive/2020/general_candidates/gen_cand_lists_2020_4_00804.html>. Official general candidate list, District 4: George E. McDermott and Anthony G. Brown.
- **November counts:** <https://elections.maryland.gov/elections/archive/2020/results/general/gen_results_2020_4_00804.html>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/4228/federalelections2020.xlsx>, 13. US House Results by State, rows 1451–1460.
- **Primary:** <https://www.fec.gov/documents/4228/federalelections2020.xlsx>. Published contest header and notes: <https://www.fec.gov/documents/4227/federalelections2020.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2020election/#page=34>. Primary: <https://elections.maryland.gov/elections/archive/2020/results/primary/gen_results_2020_3_00804.html>. State primary results. Supplemental candidate-page check: <https://www.thegreenpapers.com/G20/MD>.

### C70 | 2020 Mississippi, US House 4

- **Ballot / filing evidence:** <https://www.sos.ms.gov/content/documents/elections/FINAL%202020%20Sample%20GE%20Ballot%20with%20Flag.pdf>. Official Mississippi statewide sample ballot, p. 2, 4th Congressional District: Steven M. Palazzo Republican, then an unnamed Write-in line.
- **November counts:** <https://sos.ms.gov/elections/electionresults/2020General/Statewide%20Certified%20Results/United%20States%20House%20of%20Representatives,%20District%204.pdf>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/4228/federalelections2020.xlsx>, 13. US House Results by State, rows 1850–1855.
- **Primary:** <https://www.fec.gov/documents/4228/federalelections2020.xlsx>. Published contest header and notes: <https://www.fec.gov/documents/4227/federalelections2020.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2020election/#page=43>. Primary: <https://ballotpedia.org/Mississippi%27s_4th_Congressional_District_election,_2020>. Republican primary held; Democratic primary canceled.

### C71 | 2020 Florida, US House 2

- **Ballot / filing evidence:** <https://bay-soe.s3.amazonaws.com/uploads/2025/06/19100028/210-H5.pdf>. Bay County SOE Nov. 3, 2020 official sample p. 1: Representative in Congress District 2, Neal Dunn REP and blank Write in. Florida DOE identifies the qualified write-in as Kim O'Connor; her name is not printed.
- **November counts:** <https://www.fec.gov/documents/4228/federalelections2020.xlsx>. 13. US House Results by State, rows 608–610
- **Primary:** <https://www.fec.gov/documents/4228/federalelections2020.xlsx>. Published contest header and notes: <https://www.fec.gov/documents/4227/federalelections2020.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2020election/#page=18>. Primary: <https://ballotpedia.org/Florida%27s_2nd_Congressional_District_election,_2020>. Both party primaries canceled; Dunn advanced without a primary ballot; O’Connor November write-in was described as No Party Affiliation. Supplemental candidate-page check: <https://www.thegreenpapers.com/G20/FL>.
- **Supporting documents:** <https://dos.elections.myflorida.com/candidates/CanList.asp?elecid=20201103-GEN>.

### C72 | 2020 Georgia, US House 14

- **Ballot / filing evidence:** <https://bloximages.newyork1.vip.townnews.com/northwestgeorgianews.com/content/tncms/assets/v3/editorial/4/a6/4a6d7d28-0727-11eb-ae6f-dfecad9b9e52/5f7b48d1d9fb9.image.jpg>. Catoosa County sample ballot image, Nov. 3, 2020, 302-Lake View precinct (first page, right column): Marjorie Taylor Greene, Republican; Kevin Van Ausdal, Democrat; Write-in. The separate special-election heading next to it is the U.S. Senate contest.
- **November counts:** <https://app.enhancedvoting.com/results/public/Georgia/elections/2020NovGen/ballot-items/01000000-f6f4-3a08-b14c-08dd13aea933>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/4228/federalelections2020.xlsx>, 13. US House Results by State, rows 904–916.
- **Primary:** <https://www.fec.gov/documents/4228/federalelections2020.xlsx>. Published contest header and notes: <https://www.fec.gov/documents/4227/federalelections2020.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2020election/#page=22>. Primary: <https://ballotpedia.org/Georgia%27s_14th_Congressional_District_election,_2020>. Democratic primary unopposed. Republican primary runoff: Marjorie Taylor Greene 43,813; John Cowan 32,982. Van Ausdal suspended campaign but remained on November ballot. June counts re-extracted directly from the Ballotpedia race table (state ZIP returned HTTP 403); state archive lead: https://sos.ga.gov/page/historical-elections-results . Do not treat secondary result as independently state-certified.
- **Supporting documents:** <https://www.northwestgeorgianews.com/catoosa_walker_news/catoosa-county-sample-ballot-for-nov-3-election/collection_f0400afa-0726-11eb-9b57-9b68cd0139c2.html>; <https://newschannel9.com/news/election/georgia-candidate-removes-himself-from-the-race-due-to-divorce>; <https://ballotpedia.org/Georgia%27s_14th_Congressional_District_election,_2020>; <https://daltoncitizen.com/2020/11/02/decision-day-presidential-election-is-tuesday-2-u-s-senate-races-also-on-the-ballot>.

Greene beat John Cowan in the August 11 Republican primary runoff. The November race was for a regular full term, despite incumbent Tom Graves resigning before it.

**Reconciliation:** The first blind primary transcription used different counts for eight Republican challengers. The FEC’s June table and corrected second pass give Cowan 22,862; Barge 9,619; Fuller 7,433; Hembree 6,988; Cooke 6,699; Laughridge 6,220; Bullock 3,883; Gunther 1,220. The August runoff is separate.

### C73 | 2022 Missouri, US House 7

- **Ballot / filing evidence:** <https://vote.greenecountymo.gov/wp-content/uploads/2022/09/Nov8-2022-sample-ballots.pdf>. Greene County official election ballot, November 8, 2022, For U.S. Representative District 7: three named lines and a blank Write-in.
- **November counts:** <https://www.sos.mo.gov/CMSImages/ElectionResultsStatistics/2022GeneralElection.pdf>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/5676/federalelections2022.xlsx>, 8. US House Results by State, rows 2184–2200.
- **Primary:** <https://www.fec.gov/documents/5676/federalelections2022.xlsx>. Published contest header and notes: <https://www.fec.gov/documents/5675/federalelections2022.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2022election/#page=28>. Primary: <https://ballotpedia.org/Missouri%27s_7th_Congressional_District_election,_2022>. Three contested/uncontested party primary slates. Supplemental candidate-page check: <https://www.thegreenpapers.com/G22/MO>.

### C74 | 2022 New York, US House 16

- **Ballot / filing evidence:** <https://elections.ny.gov/amended-certification-november-8-2022-general-election>. NYS Board amended certification dated Sept. 15, p. 31: Bowman Democratic and Working Families; Flisser Republican, no Conservative candidate.
- **November counts:** <https://results.elections.ny.gov/contest/20>. See contest/district total, not an individual county subtotal. Federal cross-check: <https://www.fec.gov/documents/5676/federalelections2022.xlsx>, 8. US House Results by State, rows 2711–2722.
- **Primary:** <https://www.fec.gov/documents/5676/federalelections2022.xlsx>. Published contest header and notes: <https://www.fec.gov/documents/5675/federalelections2022.pdf>.
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2022election/#page=35>. Primary: <https://ballotpedia.org/New_York%27s_16th_Congressional_District_election,_2022>. John Ciampoli advanced without a Republican primary ballot, then withdrew/disqualified; Flisser is the November Republican. Bowman advanced without a WFP primary ballot. Democratic primary was contested. Supplemental candidate-page check: <https://www.thegreenpapers.com/G22/NY>.
- **Supporting documents:** <https://www.fec.gov/resources/cms-content/documents/federalelections2022.pdf>; <https://ny.elstats.civera.com/api/download_contest/20_table.csv?split_party=true>; <https://clerk.house.gov/member_info/electionInfo/2022/118-nominations.pdf>.

Bowman combined 133,567; 13,669 blank, 0 void excluded.

**Reconciliation:** The supplemental independent extraction classified 13,669 blanks as write-ins. New York’s canvass separates blank, void and scattering; scattering is 205. Bowman had two printed lines.

### C75 | 2024 New Jersey, US House 7

- **Ballot / filing evidence:** <https://www.nj.gov/state/elections/assets/pdf/election-results/2024/2024-official-general-candidates-us-house.pdf>. Official List dated 08/30/2024 pp. 8–9; all four named on each county slate.
- **November counts:** <https://www.nj.gov/state/elections/assets/pdf/election-results/2024/2024-official-general-results-us-house.pdf>. See contest/district total, not an individual county subtotal.
- **Primary:** <https://www.nj.gov/state/elections/assets/pdf/election-results/2024/2024-official-primary-results-us-house.pdf>. 
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2024election/#page=46>. Primary: <https://ballotpedia.org/New_Jersey%27s_7th_Congressional_District_election,_2024>. Major-party primary slates. Supplemental candidate-page check: <https://www.thegreenpapers.com/G24/NJ>.
- **Supporting documents:** <https://www.nj.gov/state/elections/assets/pdf/election-results/2024/2024-official-primary-results-us-house.pdf>.

December 5 official results pp. 9–10 total 431,398; no write-in total displayed.

**Reconciliation:** The supplementary reader included a Working Families endorsement in Sue Altman’s label. The official New Jersey candidate list and district return show one Democratic line only; no second vote line.

### C76 | 2024 California, US House 20

- **Ballot / filing evidence:** <https://elections.cdn.sos.ca.gov/statewide-elections/2024-general/cert-list-candidates.pdf>. California Secretary of State, Official Certified List of Candidates, November 2024 general election; PDF page 6, United States Representative District 20. Fresno County November 5 ballot translation guide, PDF page 5, confirms VINCE FONG and MIKE BOUDREAUX both with literal “Party Preference: Republican”.
- **November counts:** <https://elections.cdn.sos.ca.gov/sov/2024-general/sov/25-us-rep-congress.pdf>. See contest/district total, not an individual county subtotal.
- **Primary:** <https://elections.cdn.sos.ca.gov/sov/2024-primary/sov/08-sov-summary-updated.pdf>. 
- **Blind check:** <https://history.house.gov/Institution/Election-Statistics/2024election/#page=9>. Primary: <https://elections.cdn.sos.ca.gov/sov/2024-primary/sov/complete-sov-updated.pdf>. Regular March 5 top-two primary, NOT March 19 special primary. Cardoza primary write-in. Boudreaux stopped campaigning but remained printed: https://ballotpedia.org/Mike_Boudreaux Supplemental candidate-page check: <https://www.thegreenpapers.com/G24/CA>.
- **Supporting documents:** <https://bakersfieldnow.com/news/local/sheriff-mike-boudreaux-ends-congressional-run-endorses-vince-fong-for-ca-20th-californias-20th-district-house-of-representatives-kern-county-tulare-county>; <https://www.sos.ca.gov/elections/prior-elections/special-elections/2024-cd20/general-official-canvass>; <https://elections.cdn.sos.ca.gov/sov/2024-primary/sov/08-sov-summary-updated.pdf>; <https://bakersfieldnow.com/news/elections/congressional-candidate-david-giglio-suspends-campaign-endorses-sheriff-mike-boudreaux-20th-congressional-district-kern-county-california>; <https://elections.cdn.sos.ca.gov/statewide-elections/2024-primary/cert-list-candidates.pdf>; <https://rv-times.com/2024/02/21/donald-trump-endorses-vince-fong-to-replace-kevin-mccarthy-will-it-affect-california-race>; <https://www.sos.ca.gov/administration/news-releases-and-advisories/2024-news-releases-and-advisories/california-secretary-state-responds-decision-fong-congressional-candidacy-case>; <https://www.fresnocountyca.gov/files/sharedassets/county/v/1/county-clerk-registrar-of-voters/1_election-pages/2024_11-nov-general/important-information-tab/ballot-translation-guides/fresno-nov24-presidential_ge_tg_hmn.pdf>; <https://courts.ca.gov/opinions/archive/C100304.PDF>; <https://www.sos.ca.gov/elections/primary-elections-california>.

The April 9 Court of Appeal ruling upheld Vince Fong’s access to the March 5 congressional ballot despite a separate Assembly filing. His November election to a full House term is distinct from the May 21 vacancy election. May 21 special: Vince Fong 50,643; Mike Boudreaux 32,952. Not on the November ballot. November was the full-term election.

**Reconciliation:** The supplementary reader extracted May 21 special-election totals (50,643 and 32,952), not the full-term November vote. State separately certifies the two contests. Use 187,862 Fong and 100,926 Boudreaux for November.
