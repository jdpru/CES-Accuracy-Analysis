import sys, csv, pandas as pd
out = sys.argv[1]; hits = pd.read_csv(sys.argv[2])
SA = 'p1_8_party_turnout'
V = []
def add(ref, verdict, corr, ev, notes=''): V.append(dict(source_agent=SA, hit_ref=ref, verdict=verdict, corrected_values=corr, evidence=ev, notes=notes))
g1 = {'Alabama':(3,'+0.217%','0.126'),'Mississippi':(27,'+1.791%','0.988'),'Missouri':(28,'+0.156%','0.099'),'Oklahoma':(39,'+0.564%','0.295'),'Pennsylvania':(41,'+0.230%','0.164'),'Tennessee':(45,'+0.524%','0.297'),'Texas':(46,'+0.099%','0.055')}
for i in range(7):
    st = hits.loc[i,'state']; r,p,d = g1[st]
    add(f'hits.csv data row {i+1} (G1 {st})','CONFIRMED','',
        f'Recomputed: VEP_including_ineligible_felons.xlsx Statewide!AE{r} is a multiple of 1,000 and equals the cited value; FEC TOTAL VOTES (US_president_state_fec.xlsx) and MEDSL candidatevotes sum (non-vote rows dropped) match the cited figures; UF vs FEC {p}; rate difference {d} pt with Statewide!AF{r} as denominator. Exactly these 7 states are multiples of 1,000 in 2024. Script: scripts/p2_verify_party_turnout/g1c.py; output out/p2_verify_party_turnout/g1_recomputed.csv.',
        'The range 0.10% (TX) to 1.79% (MS) and the rate impacts of 0.055 to 0.988 pts are confirmed.' if i==0 else '')
add('hits.csv data row 8 (G1 grey banding / no flag column)','CONFIRMED','',
    'openpyxl fills in Statewide M3:AF53 are solid theme 3, tint 0.9, only in columns M,N,Q,R,U,V,Y,Z,AC,AD (51 cells each = 510), so they band the 2006/2010/2014/2018/2022 column pairs; AE:AF have no fill. Felon Add-Back col P "Note" is empty for all 510 rows. Sources & Notes says numerators are TBC or VFHO "(grey)" for 2006-2022, and the 2024 note covers only the denominator.','')
add('hits.csv data row 9 (G1 2006-2022 precedent)','CONFIRMED','',
    'Multiples of 1,000: 2016 TX 8,975,000; 2018 KS, OK, TX, WI; 2020 AL, IL, MS, OK, TN, TX, WI. None in 2006-2014 or 2022. Multiples of 100: 2012 NH 718,700; 2020 AK 361,400; 2022 MI 4,500,400, MS 709,100. Numerator equals the President_Returns_2008_2020.xlsx candidatevotes sum: 2008 CT HI MA TX; 2012 AL HI ME MA MS MO OK PA RI TX WV WY; 2016 DC HI ME MS OK VT WI WY; 2020 HI IA ME MA VT WY. 2016 and 2020 rounded values are +0.06% to +0.86% above presidential votes. analysisHQ.Rmd:159-160 only reads the National and Statewide rate sheets.',
    'Nuance: for HI, ME, MA, VT, WY, DC and IA the equality holds only if the blank/over/void rows in the President file are counted, so those numerators are presidential ballots, not candidate votes. Restricted to candidate votes, the matches are 2008 CT TX; 2012 AL MS MO OK PA RI TX WV; 2016 MS OK WI; 2020 none. The 2012 claim (AL, MS, MO, OK, PA, TX) holds either way. Per Sources & Notes these are UF VOTE_FOR_HIGHEST_OFFICE values, so the file follows UF rather than making its own choice.')
add('hits.csv data row 10 (PA MEDSL write-ins)','CONFIRMED','Additional MEDSL-minus-FEC gaps: DE +1, NY +105, WV +2.',
    'MEDSL PA has 4 rows (Harris 3,423,042; Trump 3,543,308; Oliver 33,318; Stein 34,538), summing to 7,034,206. FEC row 40 has WRITE-INS (SCATTERED) 24,526, and TOTAL 7,058,732. Other MEDSL shortfalls: AZ -842, RI -300, MT -27.',
    'The hit lists shortfalls only. MEDSL also exceeds FEC slightly in DE, NY (Stein 46,703 vs 46,698, plus named write-ins) and WV. None of these affects G1.')
add('hits.csv data row 11 (G2)','CONFIRMED','',
    'Felon Add-Back 2024 (51 rows): max |VAP x (1-NC) - (VEP+felons)| = 0.0050% (Maryland +223.4); largest absolute gap is TX -1,011.7 (-0.0049%); every gap <= VAP x 0.00005; national sum -1,106.8 (-0.00046%). Felons subtracted = total felons in every row; Check col = 0; total = prison+probation+parole in all 51. 2022 max 0.0001% (AK -0.7); 2010 max 0.057% (KS); 2020 max 0.054% (DC).',
    'The hits row (MD 0.0050%) and summary (TX -1,012) name different "largest" gaps: MD is largest in percent, TX largest in absolute terms. Both are correct.')
add('hits.csv data row 12 (E6 BLOCKER VT-AL Coester)','PARTLY',
    'fusion_ticket = TRUE (not FALSE). The mechanism is the returns-side party_simplified mapping, not clean_party_names. The impact (VT REP House share 0 vs 29.79%) is confirmed if the row is coded OTHER.',
    'MEDSL House tab line 33696 (header = line 1): MARK COESTER, party "REPUBLICAN, LIBERTARIAN", 104,451, totalvotes 372,885, fusion_ticket TRUE. It is a single combined row; there are no separate R and L lines. Candidate votes excluding BLANK VOTES 21,982 and OVER VOTES 287 are 350,616, and 104,451/350,616 = 29.79%. The VT official canvass (text/returns/statewide/VT/VT_ag_state_sos.txt:44-50) gives the same votes. CES: HouseCand2Name_post "Mark Coester" and HouseCand2Party_post "Republican" for all 115 rows with tookpost==2 & inputstate_post==50. 2022 rows US_Senate xlsx:1812 (IND/OTHER) and StateLeg xlsx:99602 (Independent) are confirmed.',
    'clean_party_names (analysisHQ.Rmd:942-967) recodes only CES *_PARTY_rc columns, so the CES side would be "Republican", which is correct. The returns side reads party_simplified from the pipeline-format House file: calculate_state_level_party_proportions (election_return_utilities.R:2-56) builds house_prop_table (Rmd:1006), and candidate_level_proportions (Rmd:1236) does the same. MEDSL House has no party_simplified, so the 2024 builder has to map `party`. An exact-match map (DEMOCRAT->DEM, REPUBLICAN->REP, else OTHER) puts Coester in OTHER. The REP share is then 0 against a CES Republican share of about 30%, which is a wrong number, so blocker severity stands. The 2006-2022 House file hand-mapped variant labels (DFL, DNL, ADDITIONAL(R), WRITE-IN (R)) to the major parties, but "REPUBLICAN, LIBERTARIAN" has no precedent. Proposed fix is unchanged: REP under rules 9 and 11, keeping party_detailed.')
add('hits.csv data row 13 (E6 UT Lyman)','CONFIRMED','The 420 King/Cox plus 1 blank pattern is in the pre-wave GovCand*Name/Party. In GovCand*Name_post/_Party_post, all 421 rows show King (Democratic) and Cox (Republican).',
    'ces24.parquet: tookpost==2 & inputstate_post==49, n=421; GovCand3Name_post and GovCand3Party_post blank for all 421. Across all 507 rows with inputstate==49 (both waves), GovCand3Name and GovCand3Name_post are never filled (84 have -1 in _post, meaning not post-wave). CC24_413: 1=157, 2=152, 4=40, 5=11, 7=7, NA=54 (48 after dropping immstat==2). Weighted Other share among codes 1/2/4 = 9.61%. CC24_413_t: PHIL LYMAN 22, LYMAN 5, BILL LYMAN 1, PHIL LYON 1. Governor_Returns_2024.xlsx row 31: Lyman INDEPENDENT, writein TRUE, 200,551. Non-Cox/King share = 275,512/1,477,457 = 18.65%. Prior REP rows StateLeg 96313, 96520 and 96680 are confirmed.',
    'Lyman was offered to no UT respondent in either wave.')
add('hits.csv data row 14 (E6 DECISION party_source)','CONFIRMED','',
    'MEDSL House header: year..candidate,party,writein,mode,candidatevotes,totalvotes,unofficial,version,fusion_ticket. Governor_Returns_2024.xlsx has 17 columns (source only); US_Senate_Returns_2024.xlsx has 16 columns. US_House_Returns_2006_2022.xlsx has a sparse free-text notes column but no party_source.','The decision for JD stands.')
add('hits.csv data row 15 (E6 governor manual rows)','CONFIRMED','',
    'Governor_Returns_2024.xlsx (Excel rows): 7 Stried INDEPENDENT, writein TRUE, 52; 26 Piepkorn DEMOCRAT/DEM; 31 Lyman INDEPENDENT, writein TRUE; 34 Tomeny INDEPENDENT; 37 Charlestin DEMOCRAT/DEM; 42-43 Ferguson DEM, Reichert REP.',
    'The ballot labels (UNA, DEM/PROG, Dem-NPL, "Prefers") were not re-checked against the source canvasses. They rest on governor-2024-returns.md.')
fy = {16:'MEDSL tab 32496 AZ-6 POZZOLO INDEPENDENT, writein TRUE, 91; House xlsx 11503 2022 AZ-7 REPUBLICAN/REP',
      17:'tab 32746 FL-24 SPICER party NA, writein TRUE, 22; House xlsx 10340 2020 FL-24 R/REP 59,084',
      18:'tab 32828 IL-7 KOPPIE REPUBLICAN 44,598; House xlsx 11779 2022 IL-7 NO PARTY, writein TRUE, OTHER',
      19:'tab 32845 IL-13 LOYD REPUBLICAN 137,917; House xlsx 11781 2022 IL-7 NO PARTY, writein TRUE, OTHER',
      20:'tab 32838 IL-10 SEVERINO NA, writein TRUE, 238; House xlsx 11786 2022 IL-10 REPUBLICAN/REP',
      21:'Senate csv 3828 IN MCCRAY DEMOCRATIC/DEMOCRAT; Pres xlsx 1189 2020 IN MCCRAY NO PARTY, writein TRUE, OTHER',
      22:'tab 32929 LA-2 GRAHAM REPUBLICAN 39,174; House xlsx 9103 2018 LA-6 IND/OTHER',
      23:'tab 32939 LA-5 MENDOZA REPUBLICAN 35,833; Senate xlsx 1526 2020 IND/OTHER; 1719 2022 D/DEM',
      24:'tab 32977 MD-7 COLLIER REPUBLICAN 49,799; StateLeg 37420 2018 MD SS6 Unaffiliated',
      25:'tab 32976 MD-7 OWENS-BEY LIBERTARIAN 6,840; StateLeg 37298 2018 MD SH45 Republican',
      26:'tab 33135/33136/33138 Blood D, Flood R, Vargas D; StateLeg 52836/52825/52858 2020 NE Nonpartisan',
      27:'Senate csv 3870 NE special LOVE DEMOCRAT; Senate xlsx 1563 2020 LOVE W, writein, OTHER',
      28:'tab 33222 NM-1 JONES REPUBLICAN 149,546; House xlsx 10807 2020 NM-2 W/OTHER 117',
      29:'tab 33278 CONSERVATIVE 8,606 + 33279 REPUBLICAN 51,458 (NY-9 RAITPORT); House xlsx 12030 2022 CONSERVATIVE/OTHER',
      30:'tab 33455 OH-14 KENDERES DEMOCRAT 140,431; House xlsx 12612 2022 OH-7 NO PARTY, writein, OTHER',
      31:'tab 33506 PA-5 ALFEIA GOODWIN REPUBLICAN 142,355; StateLeg 84303 2022 PA SH163 "Alfe Goodwin" Libertarian',
      32:'tab 33659 TX-30 JEFFERSON LIBERTARIAN 35,175; House xlsx 12211 2022 TX-1 DEMOCRAT/DEM',
      33:'tab 33606 TX-5 TORRES DEMOCRAT 107,712; House xlsx 12223 2022 TX-5 NO PARTY, writein, OTHER',
      34:'Gov 2024 row 38 Hoyt INDEPENDENT/OTHER; StateLeg 98669 2018 VT SH2 Kevin Hoyt Republican',
      35:'Gov 2024 row 48 Wilson CONSTITUTION/OTHER; StateLeg 105188 2018 WV SH60 Republican',
      36:'Senate csv 3922 VT MATT HILL LIBERTARIAN; StateLeg 98772 2018 VT SH2 Matthew Hill Democratic',
      37:'Senate csv 3939 WI PHIL ANDERSON INDEPENDENT/OTHER; StateLeg 107278 2020 WI SH47 Phillip Anderson Republican'}
for k,e in fy.items():
    nm = hits.loc[k-1,'candidates']
    add(f'hits.csv data row {k} (E6 fyi {nm})','CONFIRMED','', e + ' (all re-read from the raw files; prior-file row numbers are Excel rows with header = 1; MEDSL line numbers include the header).',
        'Identity is not verified (name collision possible), as the hit says.' if k in (34,36,37,31) else '')
add('summary.txt: US_Senate_Returns_2024.xlsx agrees with MEDSL on all 117 candidates','CONFIRMED','Party agreement is confirmed. Votes differ in NY only: Gillibrand 4,711,298 vs MEDSL 4,711,669 (-371); Sapraicone 3,246,114 vs 3,246,690 (-576); Sare 39,413 vs 39,421 (-8); scattered 13,492 vs 13,490 (+2).',
    'The pre-built file has 143 rows; excluding the 22 SCATTERED rows and collapsing NY D+WF and R+CRV lines gives 117 candidate units. After mapping MEDSL party_simplified (DEMOCRAT->DEM, REPUBLICAN->REP, else OTHER), every unit agrees. MEDSL NY rows are combined labels ("DEMOCRATIC/WORKING FAMILIES", "REPUBLICAN/CONSERVATIVE"); the pre-built file has separate D/WF and R/CRV lines that collapse_fusion_lines merges. All non-NY candidate votes are identical; MEDSL names write-in totals OTHER, the pre-built file SCATTERED.',
    'The NY vote gaps (< 0.02%) are logged as a new hit.')
add('summary.txt: G2 every state and national within 0.1%','CONFIRMED','', 'See the data row 11 verdict: max 0.0050%; national -0.00046%.','')
pd.DataFrame(V).to_csv(f'{out}/verdicts.csv', index=False, quoting=csv.QUOTE_MINIMAL)
N = []
cols = ['check_id','year','state','office','district','candidates','evidence','severity','rule_applied','decision_needed','proposed_action']
N.append(dict(check_id='E6', year=2024, state='MINNESOTA; NORTH DAKOTA', office='US HOUSE', district='MN 1,3,6,7,8; ND 0',
  candidates='Rachel Bohman, Kelly Morrison, Jeanne Hendricks, A J "John" Peters, Jen Schultz (MN); Trygve Hammer (ND)',
  evidence='These are the only 2024 MEDSL House rows besides Coester whose party contains DEMOCRAT or REPUBLICAN without being exactly that string (US_house_us_district_medsl.tab lines 33068 Bohman DEMOCRATIC-FARMER-LABOR 156,375; 33074 Morrison DFL 240,209; 33083 Hendricks DFL 155,836; 33086 Peters DFL 114,979; 33089 Schultz DFL 176,724; 33420 Hammer DEMOCRATIC-NONPARTISAN LEAGUE 109,231). MEDSL is inconsistent within MN: CD2 Craig, CD4 McCollum and CD5 Omar are labeled DEMOCRAT. CES HouseCand1Party_post = "Democratic" for all 892 MN and 102 ND post-wave respondents. Precedent: US_House_Returns_2006_2022.xlsx maps DEMOCRATIC-FARMER-LABOR->DEM (4 rows) and DNL->DEM (8). The only other multi-party 2024 label is OR-3 David W. Walker "PROGRESSIVE, INDEPENDENT" (10,245), which is OTHER either way.',
  severity='fyi', rule_applied='rule 11 (CES label Democratic)', decision_needed='',
  proposed_action='When building the 2024 House file, map DFL and Dem-NPL to party_simplified DEM (keep party_detailed). Add an assertion that every 2024 label matching DEMOCRAT or REPUBLICAN maps to DEM or REP, or is listed by hand. Under an exact-match map these 6 rows become OTHER: ND DEM share 0 instead of 30.36% (109,231/359,787 candidate votes incl. 1,455 write-ins), and MN DEM share understated by 844,123 votes. That is the same blocker mechanism as Coester.'))
N.append(dict(check_id='E6', year=2024, state='NEW YORK', office='US SENATE', district='statewide',
  candidates='Kirsten Gillibrand; Michael Sapraicone; Diane Sare; scattered',
  evidence='/Users/jdpruett/Downloads/US_Senate_Returns_2024.xlsx rows 86-91 (source: NY BOE certified 12/09/2024): Gillibrand D 4,318,903 + WF 392,395 = 4,711,298; Sapraicone R 2,917,044 + CRV 329,070 = 3,246,114; Sare 39,413; scattered 13,492. MEDSL US_senate_us_state_medsl.csv lines 3884-3887: 4,711,669; 3,246,690; 39,421; OTHER 13,490. Every other state is identical. Party coding agrees.',
  severity='fyi', rule_applied='rule 7', decision_needed='',
  proposed_action='None needed for party coding. Keep the pre-built file (official certified source, separate fusion lines). Note the source choice. Shares move by < 0.01 pt.'))
N.append(dict(check_id='E6', year=2024, state='NEW YORK', office='US HOUSE', district='5',
  candidates='row with candidate "CONSERVATIVE", party "COMMON SENSE"',
  evidence='US_house_us_district_medsl.tab line 33256: candidate CONSERVATIVE, party COMMON SENSE, 5,840 votes, fusion_ticket TRUE. The same district has Meeks DEMOCRAT 168,425, King REPUBLICAN 56,689, BLANK 12,060 and SCATTERING 782. The candidate and party fields look shifted, so the line is an unattributed fusion-line total, like the CT "WORKING FAMILIES"/"INDEPENDENT" candidate rows p1_8 noted (lines 32663, 32668, 32680). Not verified against the NY BOE canvass.',
  severity='decision', rule_applied='', decision_needed='Which candidate does the NY-5 Conservative/Common Sense line belong to? If it is King (R), REP share is understated by 5,840/219,676 = 2.7 pts at district level when coded OTHER.',
  proposed_action='Resolve from the NY BOE certified PDF and attribute the votes to the right candidate (rule 9). Hand to the E2/E7 owner along with the CT rows.'))
pd.DataFrame(N)[cols].to_csv(f'{out}/new_hits.csv', index=False)
print(pd.DataFrame(V).verdict.value_counts())
