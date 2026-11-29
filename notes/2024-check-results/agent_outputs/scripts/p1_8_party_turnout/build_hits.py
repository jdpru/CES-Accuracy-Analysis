import sys, pandas as pd, csv
out=sys.argv[1]; fec=sys.argv[2]
t=pd.read_csv(f'{out}/turnout_2024_vs_pres.csv')
f=pd.read_excel(fec,header=None); fecrow={s:i+1 for i,s in enumerate(f[0]) if isinstance(s,str)}
H=[]
def add(**k): H.append(k)
VEP='VEP_including_ineligible_felons.xlsx'
for _,r in t[t.round1000].iterrows():
    add(check_id='G1',year=2024,state=r.state,office='Turnout (VEP incl. felons)',district='statewide',candidates='',
        evidence=(f"{VEP} Statewide!{r.tbc_cell} = {int(r.tbc):,} (multiple of 1,000; UF v0.4 TOTAL_BALLOTS_COUNTED estimate; no flag/note column). "
                  f"2024 President candidate votes incl. write-ins (rule 7): FEC {int(r.pres_fec):,} (US_president_state_fec.xlsx row {fecrow.get(r.po)}, TOTAL VOTES), "
                  f"MEDSL {int(r.pres_medsl):,} (US_president_state_medsl.csv, sum of candidatevotes, non-vote rows dropped). "
                  f"UF vs FEC {r.tbc_vs_fec_pct:+.3f}% ({int(r.tbc_minus_fec):+,}); UF vs MEDSL {r.tbc_vs_medsl_pct:+.3f}%. "
                  f"Rate UF {r.rate_uf:.4f} vs FEC-based {r.rate_fec:.4f} ({r.rate_diff_pts:+.3f} pts); denominator Statewide!AF = {int(r.den):,}."),
        severity='decision',rule_applied='rule 7 (candidate votes incl. write-ins used for the comparison figure)',
        decision_needed=("Keep UF's rounded estimate (as 2016-2022 rows did for UF estimates, e.g. 2020 AL 2,325,000) or replace with 2024 presidential votes "
                         "(highest-office fallback, as 2012 rows did for AL/MS/MO/OK/PA/TX), or keep and footnote?"),
        proposed_action=(f"If replace: set Statewide!{r.tbc_cell} = {int(r.pres_fec):,} (FEC; equals MEDSL except PA) and add a Sources & Notes line naming the 7 states; "
                         "if keep: footnote the 7 estimates in the turnout table note."))
add(check_id='G1',year=2024,state='ALL',office='Turnout (VEP incl. felons)',district='statewide',candidates='',
    evidence=(f"{VEP} Statewide!A1 says highest-office values are 'indicated in grey', but the only fills in M3:AF53 are solid theme-3 tint 0.9 on all 51 rows of the 2006/2010/2014/2018/2022 column pairs (510 cells) = alternating-year banding; "
              "2024 columns AE:AF have no fill. No note/flag column on Statewide or Felon Add-Back (col P 'Note' is empty for all 510 rows). Sources & Notes row 'Numerators are unchanged...' covers 2006-2022 only; the 2024 note covers only the denominator."),
    severity='fyi',rule_applied='',decision_needed='',
    proposed_action="Add a numerator_source column per state-year (TBC / TBC_estimate / VFHO / replaced_with_president) to Felon Add-Back or a new sheet; fix the 'grey' wording in A1.")
add(check_id='G1',year='2006-2022',state='multiple',office='Turnout (VEP incl. felons)',district='statewide',candidates='',
    evidence=("Rounded (multiple of 1,000) numerators kept as published in earlier years: 2016 TX 8,975,000; 2018 KS 1,060,000, OK 1,190,000, TX 8,375,000, WI 2,675,000; "
              "2020 AL 2,325,000, IL 6,050,000, MS 1,325,000, OK 1,565,000, TN 3,065,000, TX 11,350,000, WI 3,310,000 (0.07-0.86% above 2020 presidential votes in President_Returns_2008_2020.xlsx). Multiples of 100: 2012 NH 718,700; 2020 AK 361,400; 2022 MI 4,500,400, MS 709,100. "
              "Numerator exactly = presidential candidate votes (highest-office fallback): 2008 CT HI MA TX; 2012 AL HI ME MA MS MO OK PA RI TX WV WY; 2016 DC HI ME MS OK VT WI WY; 2020 HI IA ME MA VT WY. "
              "analysisHQ.Rmd:157-168 and accuracy_utilities.R:927-937 only read the precomputed Rate (National!B) and Statewide!B:K; no numerator-selection code exists in the pipeline. Statewide!K (rates) cached values equal AE/AF to 6e-16."),
    severity='fyi',rule_applied='',decision_needed='Context for the G1 decision: the file followed UF TOTAL_BALLOTS_COUNTED whenever populated, even when UF estimated it; highest-office votes only where UF left it blank.',
    proposed_action='none (disclose whichever choice is made in the turnout table note)')
pa=t[t.po=='PA'].iloc[0]
add(check_id='G1',year=2024,state='Pennsylvania',office='US President',district='statewide',candidates='write-ins (scattered)',
    evidence=(f"MEDSL US_president_state_medsl.csv PA rows (Harris 3,423,042; Trump 3,543,308; Oliver 33,318; Stein 34,538) sum {int(pa.pres_medsl):,}; FEC row {fecrow['PA']} adds WRITE-INS (SCATTERED) 24,526 -> {int(pa.pres_fec):,} (-0.347%). "
              "Smaller MEDSL shortfalls vs FEC: AZ -842 (Ayyadurai 77, De la Cruz 689, Skousen 53, write-ins 23 missing), RI -300 (Wells 59 vs 359), MT -27 (Ayyadurai 21, write-ins 6)."),
    severity='fyi',rule_applied='rule 7 (write-ins and scattering count)',decision_needed='',
    proposed_action='Use FEC (or the PA DOS certified total) for PA president totals and for any G1 replacement; flag to the E7/E18 returns check.')
f2=pd.read_csv(f'{out}/felon_addback_recomputed.csv')
d=f2[f2.Year==2024]; worst=d.loc[d.gap_pct.abs().idxmax()]
add(check_id='G2',year=2024,state='ALL (51) + national',office='Turnout denominator',district='statewide',candidates='',
    evidence=(f"Felon Add-Back rows 461-511: VAP x (1 - %non-citizen) vs VEP + Total Ineligible Felon. All 51 within 0.1% (max |gap| {abs(worst.gap_pct):.4f}%, {worst.State} {worst.gap:,.0f}); "
              "every |gap| <= VAP x 0.00005 (the rounding of %non-citizen to 0.01 pt). National: sum VAP x (1-NC) - sum(VEP+felons) = -1,107 (-0.0005%). "
              "2022 rows 409-459: max |gap| 0.0001% (1.1 persons). 2010/2020: max 0.057%/0.054% (documented in Sources & Notes). Statewide!AF = ROUND(VEP+felons) for all 51 (Check col K = 0). "
              "2024 felon total = prison + probation + parole in every state; full total added back (col H = G), same method as 2022."),
    severity='fyi',rule_applied='',decision_needed='',proposed_action='none (disclose)')
# ---------------- E6 ----------------
G24='Governor_Returns_2024.xlsx'
add(check_id='E6',year=2024,state='VERMONT',office='US HOUSE',district='0 (AL)',candidates='Mark Coester',
    evidence=("US_house_us_district_medsl.tab:33696 party='REPUBLICAN, LIBERTARIAN' (one combined row, 104,451 votes, fusion_ticket FALSE). clean_party_names (only exact 'Republican' is REP) and a MEDSL-style mapping both make him OTHER, so VT-AL REP share = 0 instead of 29.8% of candidate votes (104,451/350,616; MEDSL totalvotes 372,885 includes BLANK VOTES 21,982 and OVER VOTES 287). "
              "2022: US_Senate_Returns_2006_2022.xlsx:1812 COESTER, MARK IND -> OTHER; State_Legislative_and_Constitutional_Offices_2006_2023.xlsx:99602 2022 VT State Senate Independent -> OTHER. CES 2024 shows 'Mark Coester (Republican)' as HouseCand2 for all 115 VT post-wave respondents (ces24.parquet tookpost==2, HouseCand2Party_post)."),
    severity='blocker',rule_applied='rule 9 (fusion into major-party line), rule 11 (CES label Republican)',decision_needed='',
    proposed_action="Returns fix when building the 2024 House file: party_detailed 'REPUBLICAN, LIBERTARIAN' (keep), party_simplified REP, party_source manual (note: combined R/L ballot label; CES label Republican).")
add(check_id='E6',year=2024,state='UTAH',office='GOVERNOR',district='statewide',candidates='Phil Lyman',
    evidence=(f"{G24}:31 Lyman, Phil party_detailed INDEPENDENT, writein TRUE, 200,551 votes (13.6%), party_simplified OTHER. Prior: REP in UT State House 2018 D73, 2020 D73, 2022 D69 (State_Legislative_and_Constitutional_Offices_2006_2023.xlsx rows 96313, 96520, 96680). "
              "CES 2024 (ces24.parquet, inputstate_post==49 & tookpost==2, n=421): GovCand1 'Brian King (Democratic)', GovCand2 'Spencer Cox (Republican)' for 420 (1 row blank), GovCand3 blank for all 421, so the CES showed no Lyman label. CC24_413: 1=157, 2=152, Other(4)=40, 5=11, 7=7, NA=54 (NA=48 after dropping immstat==2 noncitizens, rule 1; other codes unchanged); weighted (commonpostweight, citizens) Other share among codes 1/2/4 = 9.6% vs official non-Cox/King share 18.6%; CC24_413_t has 'PHIL LYMAN' 22, 'LYMAN' 5, plus 'BILL LYMAN'/'PHIL LYON' 1 each. "
              "INDEPENDENT is a hand fill (write-ins carry no ballot label; governor-2024-returns.md)."),
    severity='fyi',rule_applied='rule 11 (no CES label exists: he was not offered; his voters are in CES "Other"), rule 6 (benchmark is top vote-getter Cox, who was offered; no override)',decision_needed='',
    proposed_action="Keep party_simplified OTHER; set party_source manual with note 'write-in, no ballot label, not offered by CES'; cand_num stays NaN. No override or modal-exception row.")
add(check_id='E6',year=2024,state='ALL',office='House, Senate, President, Governor',district='',candidates='',
    evidence=("No 2024 file has a party_source column or any field separating manual party fills from source labels: MEDSL House columns end ...party, writein, mode, candidatevotes, totalvotes, unofficial, version, fusion_ticket; MEDSL Senate/President have party_detailed + party_simplified (MEDSL-coded) only; "
              f"{G24} and US_Senate_Returns_2024.xlsx have the 2006-2022 17/16 columns (source = URL only). Prior files also lack it (Governor/House notes column is sparse free text)."),
    severity='decision',rule_applied='',decision_needed='Adopt the party_source column (catalog E6) for 2024, and backfill for the hand-coded 2006-2022 rows (Supp. C)?',
    proposed_action=("Add party_source in {returns, manual} plus party_source_note to every 2024 returns file. returns = party_simplified derived mechanically from the source ballot label; "
                     "manual = any hand fill or override (write-in with no label, rule 9 fusion collapse of a combined label, rule 11 CES-label recode, D/R-endorsed independent). Pipeline: stopifnot(party_source %in% c('returns','manual')) and list manual rows in Supp. C."))
add(check_id='E6',year=2024,state='multiple',office='GOVERNOR',district='statewide',candidates='Lyman (UT), Stried (IN), Tomeny (UT), Charlestin (VT), Piepkorn (ND), WA candidates, Write-Ins rows',
    evidence=(f"{G24}: rows whose party is not a verbatim ballot label: row 31 Lyman INDEPENDENT (write-in); row 7 Stried INDEPENDENT (write-in, 52 votes); row 34 Tomeny INDEPENDENT (ballot UNA, per governor-2024-returns.md); row 37 Charlestin DEMOCRAT (ballot DEM/PROG fusion); "
              "row 26 Piepkorn DEMOCRAT (ballot Democratic-NPL); rows 42-43 Ferguson/Reichert (WA 'Prefers X Party'); Write-Ins rows SCATTERED. Mappings are consistent with 2020 practice (Zuckerman VT 2020 DEMOCRAT; ND Dem-NPL DEMOCRAT) but are recorded only in notes/governor-2024-returns.md, not in the file."),
    severity='fyi',rule_applied='rule 9 (Charlestin fusion), rule 11',decision_needed='',
    proposed_action='When party_source is added: mark these rows manual with the mapping in party_source_note; no change to party_simplified.')
gen=[
 ('ARIZONA','US HOUSE','6 (2024) / 7 (2022)','Luis Pozzolo','US_house_us_district_medsl.tab:32496 INDEPENDENT -> OTHER (91 votes; write-in-sized). US_House_Returns_2006_2022.xlsx:11503 2022 AZ-7 REPUBLICAN -> REP.'),
 ('FLORIDA','US HOUSE','24','Lavern Spicer','US_house_us_district_medsl.tab:32746 party blank, writein TRUE, 22 votes -> OTHER. US_House_Returns_2006_2022.xlsx:10340 2020 FL-24 R -> REP.'),
 ('ILLINOIS','US HOUSE','7','Chad Koppie','US_house_us_district_medsl.tab:32828 REPUBLICAN (44,598). US_House_Returns_2006_2022.xlsx:11779 2022 IL-7 NO PARTY -> OTHER.'),
 ('ILLINOIS','US HOUSE','13 (2024) / 7 (2022)','Joshua Loyd','US_house_us_district_medsl.tab:32845 REPUBLICAN (137,917). US_House_Returns_2006_2022.xlsx:11781 2022 IL-7 NO PARTY -> OTHER.'),
 ('ILLINOIS','US HOUSE','10','Joseph Severino','US_house_us_district_medsl.tab:32838 party blank, writein TRUE, 238 votes -> OTHER. US_House_Returns_2006_2022.xlsx:11786 2022 IL-10 REPUBLICAN -> REP.'),
 ('INDIANA','US SENATE','statewide','Valerie McCray','US_senate_us_state_medsl.csv:3828 DEMOCRATIC -> DEM. President_Returns_2008_2020.xlsx:1189 2020 IN President MCCRAY, VALERIE NO PARTY -> OTHER (cross-office).'),
 ('LOUISIANA','US HOUSE','2 (2024) / 6 (2018)','Devin Lance Graham','US_house_us_district_medsl.tab:32929 REPUBLICAN (39,174). US_House_Returns_2006_2022.xlsx:9103 2018 LA-6 IND -> OTHER. LA November open primary: label as filed.'),
 ('LOUISIANA','US HOUSE','5','M. V. "Vinny" Mendoza','US_house_us_district_medsl.tab:32939 REPUBLICAN (35,833). US_Senate_Returns_2006_2022.xlsx:1526 2020 Senate IND -> OTHER; :1719 2022 Senate D -> DEM. Three labels in three cycles (LA open primary).'),
 ('MARYLAND','US HOUSE','7','Scott M. Collier','US_house_us_district_medsl.tab:32977 REPUBLICAN. State_Legislative...xlsx:37420 2018 MD State Senate 6 Unaffiliated -> OTHER.'),
 ('MARYLAND','US HOUSE','7','Ronald M. Owens-Bey','US_house_us_district_medsl.tab:32976 LIBERTARIAN -> OTHER. State_Legislative...xlsx:37298 2018 MD State House 45 Republican -> REP.'),
 ('NEBRASKA','US HOUSE','1, 1, 2','Carol Blood, Mike Flood, Tony Vargas','US_house_us_district_medsl.tab:33135/33136/33138 DEMOCRAT/REPUBLICAN/DEMOCRAT. State_Legislative...xlsx:52836/52825/52858 2020 NE (unicameral) Nonpartisan -> OTHER. Structural: NE legislature ballots carry no party (catalog B9; rule 10 last sentence).'),
 ('NEBRASKA','US SENATE (special)','statewide','Preston Love Jr.','US_senate_us_state_medsl.csv:3870 2024 special DEMOCRAT. US_Senate_Returns_2006_2022.xlsx:1563 2020 Senate write-in W -> OTHER. The 2024 special is dropped under rule 12 anyway.'),
 ('NEW MEXICO','US HOUSE','1 (2024) / 2 (2020)','Steve Jones','US_house_us_district_medsl.tab:33222 REPUBLICAN (149,546). US_House_Returns_2006_2022.xlsx:10807 2020 NM-2 write-in W -> OTHER.'),
 ('NEW YORK','US HOUSE','9','Menachem M. Raitport','US_house_us_district_medsl.tab:33278-33279 REPUBLICAN + CONSERVATIVE lines (collapse to REP, rule 9). US_House_Returns_2006_2022.xlsx:12030 2022 NY-9 CONSERVATIVE line only -> OTHER.'),
 ('OHIO','US HOUSE','14 (2024) / 7 (2022)','Brian Kenderes','US_house_us_district_medsl.tab:33455 DEMOCRAT (140,431). US_House_Returns_2006_2022.xlsx:12612 2022 OH-7 NO PARTY -> OTHER.'),
 ('PENNSYLVANIA','US HOUSE','5','Alfeia Goodwin','US_house_us_district_medsl.tab:33506 REPUBLICAN. State_Legislative...xlsx:84303 2022 PA State House 163 "Alfe Goodwin" Libertarian -> OTHER (first-name prefix match; probably same person).'),
 ('TEXAS','US HOUSE','30 (2024) / 1 (2022)','Jrmar "JJ" Jefferson','US_house_us_district_medsl.tab:33659 LIBERTARIAN -> OTHER. US_House_Returns_2006_2022.xlsx:12211 2022 TX-1 DEMOCRAT -> DEM.'),
 ('TEXAS','US HOUSE','5','Ruth "Truth" Torres','US_house_us_district_medsl.tab:33606 DEMOCRAT. US_House_Returns_2006_2022.xlsx:12223 2022 TX-5 NO PARTY -> OTHER.'),
 ('VERMONT','GOVERNOR','statewide','Kevin Hoyt',f'{G24}:38 INDEPENDENT -> OTHER; 2020 and 2022 VT Governor also INDEPENDENT/OTHER (consistent). State_Legislative...xlsx:98669 2018 VT State House 2 "Kevin Hoyt" Republican -> REP (identity not verified).'),
 ('WEST VIRGINIA','GOVERNOR','statewide','S. Marshall Wilson',f'{G24}:48 CONSTITUTION -> OTHER. State_Legislative...xlsx:105188 2018 WV House of Delegates 60 Republican -> REP.'),
 ('VERMONT','US SENATE','statewide','Matt Hill','US_senate_us_state_medsl.csv:3922 LIBERTARIAN -> OTHER. State_Legislative...xlsx:98772 2018 VT State House 2 "Matthew Hill" Democratic -> DEM. Same person not verified (name collision possible).'),
 ('WISCONSIN','US SENATE','statewide','Phil Anderson','US_senate_us_state_medsl.csv:3939 INDEPENDENT -> OTHER. State_Legislative...xlsx:107278 2020 WI State Assembly 47 "Phillip Anderson" Republican -> REP. Same person not verified (name collision possible).'),
]
for st,off,dist,c,ev in gen:
    add(check_id='E6',year=2024,state=st,office=off,district=dist,candidates=c,evidence=ev+' Both years match their source ballot labels (a real label change, not a coding error).',
        severity='fyi',rule_applied='rule 11 (code by the label shown on the 2024 CES/ballot; leave party_detailed)',decision_needed='',proposed_action='none (disclose)')
cols=['check_id','year','state','office','district','candidates','evidence','severity','rule_applied','decision_needed','proposed_action']
pd.DataFrame(H)[cols].to_csv(f'{out}/hits.csv',index=False,quoting=csv.QUOTE_MINIMAL)
print(pd.DataFrame(H).groupby(['check_id','severity']).size())
