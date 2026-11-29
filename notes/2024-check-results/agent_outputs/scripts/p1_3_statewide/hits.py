import sys, csv
OUT=sys.argv[1]
C='ces24.parquet'; SH='out/p1_3_statewide/ces_item_shares.csv'; M='out/p1_3_statewide/ces_returns_matches.csv'
H=[]
def h(check,state,office,cands,ev,sev,rule='',dec='',act='',district='statewide'):
    H.append(dict(check_id=check,year=2024,state=state,office=office,district=district,candidates=cands,evidence=ev,severity=sev,rule_applied=rule,decision_needed=dec,proposed_action=act))
# ---- E15 / rule 8
h('E15','MAINE','US Senate','Angus King (I) winner; Demi Kouzounas (R) benchmark',
  "Returns US_Senate_Returns_2024.xlsx rows 33-36: KING, ANGUS S., JR. IND 427,570 (52.07%, OTHER), KOUZOUNAS, DEMI R 284,434 (34.64%), COSTELLO, DAVID ALLEN D 88,875 (10.82%), CHERRY IND 20,193; party-level OTHER = 54.53%. CES CC24_411 ME (n=237 valid citizens): King 58.41%, Kouzounas 35.17%, Costello 5.23%, Other 1.19%. Override name after fix_suffix_position+format_reverse = 'DEMI KOUZOUNAS'; matches CES 'Demitroula Kouzounas' (Republican-only pool, Jaro 0.1833).",
  'blocker','rule 8 (2012/2018 ME precedent)','',
  'candidate_benchmark_overrides: 2024, "MAINE", "US Senate", "statewide", "DEMI KOUZOUNAS"; modal_exceptions: 2024, "MAINE", "U.S. Senate", "Republican"')
h('E15','VERMONT','US Senate','Bernie Sanders (I) winner; Gerald Malloy (R) benchmark',
  "Returns US_Senate_Returns_2024.xlsx rows 120-126: SANDERS, BERNIE IND 229,429 (63.16%, OTHER), MALLOY, GERALD R 116,512 (32.07%); no Democrat; party-level OTHER 67.93%. CES CC24_411 VT (n=103): Sanders 63.57%, Malloy 35.81%, Other 0.62%. Override name 'GERALD MALLOY' = exact case-insensitive match to CES 'Gerald Malloy'.",
  'blocker','rule 8 (2012/2018 VT precedent)','',
  'candidate_benchmark_overrides: 2024, "VERMONT", "US Senate", "statewide", "GERALD MALLOY"; modal_exceptions: 2024, "VERMONT", "U.S. Senate", "Republican"')
h('E15','NEBRASKA','US Senate','Deb Fischer (R) winner; Dan Osborn (I); no Democrat',
  "Regular race (special=False, concurrent_special=True) US_Senate_Returns_2024.xlsx rows 68-70: FISCHER, DEB R 499,124 (53.19%), OSBORN, DAN IND 436,493 (46.52%), SCATTERED 2,719. Top candidate is REP, so the default rule already picks Fischer; party-level modal = REP (53.19 vs OTHER 46.81). CES CC24_411 NE (n=262): Fischer 53.37%, Osborn (Independent) 46.34%, Other 0.28%. No CES Democratic option and no Democrat on the ballot: Democrat category is 0 on both sides.",
  'fyi','rule 8 (no override needed: winner is the R nominee); catalog E15 says describe','',
  'none (disclose: no D candidate; Osborn = Other at party level). No override or modal_exceptions row.')
h('E15','UTAH','Governor','Spencer Cox (R) winner; Phil Lyman write-in (13.57%) not offered',
  "Governor_Returns_2024.xlsx rows 29-35: Cox R 781,431 (52.89%), King D 420,514 (28.46%), Lyman write-in INDEPENDENT 200,551 (13.57%, OTHER, cand_num NaN). CES GovCand1-3Name_post UT = Brian King (Democratic), Spencer Cox (Republican), slot 3 blank for all 421 post respondents; CES never showed Lyman, so no CES party label exists for him. CC24_413 UT (n=349): Cox 59.39%, King 31.01%, Other 9.61% (40 resp.; 28 of the 40 CC24_413_t texts name Lyman, 1 more 'phil lyon').",
  'fyi','rule 8 (no override: winner is the R nominee); rule 11 (no CES label to apply)','',
  'none: keep Lyman party_simplified OTHER (party_detailed INDEPENDENT, writein TRUE), cand_num NaN. No override or modal_exceptions row. Disclose that the CES omitted a 13.6% write-in.')
# ---- B3
h('B3','OREGON','Secretary of State','Liam Keel (No party affiliation) listed by CES',
  "CES SecCand3Name='Liam Keel', SecCand3Party='No party affiliation' for all 879 OR post respondents; CC24_414b code 3 chosen by 17 valid citizen respondents (weighted 1.25%; Other 2.06%). Returns OR_sos_state_sos.pdf p.2 (text lines 78-81): Linthicum R 897,704, Paravicini PG 76,170 (3.43%), Read D 1,166,447, Miscellaneous 2,011. No Keel in any 2024 statewide returns file. Paravicini (on ballot) was not offered.",
  'fyi','rule 15 (off-ballot extra candidate: keep those respondents in the denominator like Other)','',
  'none (disclose); benchmark Tobias Read unaffected (exact match). Optional: ask CES why Keel replaced Paravicini.')
h('B3','MULTIPLE','President','Robert F. Kennedy, Jr. (CC24_410 code 3, fixed list in all states)',
  "Not a returns row (US_president_state_medsl.csv 2024) in 20 states. Valid citizen respondents choosing him there (weighted %): AZ 2 (0.02), FL 11 (0.10), GA 1 (0.00), ME 1 (0.10), MO 1 (0.00; MO_statewide_state_sos.pdf p.1 lists no Kennedy), NH 1 (0.69), NY 2 (0.03), OH 3 (0.04), PA 7 (0.15), SC 1 (0.05), TX 6 (0.02), UT 1 (0.11), VA 2 (0.02); 0 in HI, MA, NE, NV, NC, ND, WY. Total 39. He is a returns row (still on the ballot) in the other 31 states incl. DC.",
  'fyi','rule 15 (off-ballot extra: keep in denominator like Other)','',
  'none (disclose). Harris/Trump benchmarks unaffected.')
h('B3','MULTIPLE','President','Cornel West (CC24_410 code 5)',
  "No returns row in 25 states: AL 1, AZ 1, AR 0, CA 10, DC 0, FL 2, GA 3, HI 1, ID 0, IA 0, KS 1, MS 0, MO 2, MT 0, NV 1, NH 0, NJ 1, NM 0, ND 0, OK 1, PA 3, RI 0, SD 0, TN 1, WY 0 (28 respondents). Write-in-only rows (not on ballot) in CT, DE, IL, IN, KY, MD, MA, NY, OH, TX, WV (31 respondents).",
  'fyi','rule 15','','none (disclose).')
h('B3','MULTIPLE','President','Jill Stein (CC24_410 code 4)',
  "No returns row in 11 states: DC 1, IN 1, IA 0, KS 1, NV 0, ND 0, OH 13, OK 0, SD 0, VT 1, WY 0 (17 respondents). Write-in-only rows in DE (1), IL (13), NY (20).",
  'fyi','rule 15','','none (disclose).')
h('B3','MULTIPLE','President','Chase Oliver (CC24_410 code 6)',
  "No returns row in DC (0 respondents) and TN (4). Write-in-only rows in IL (8) and NY (5).",
  'fyi','rule 15','','none (disclose).')
# ---- B4
h('B4','UTAH','Governor','Phil Lyman (write-in, 13.57%, 3rd)',"Governor_Returns_2024.xlsx row 31; not in CES GovCand*_post (slot 3 blank). Winner (Cox) and runner-up (King) offered.",'fyi','rule 14 (keep, disclose)','','none (disclose)')
h('B4','UTAH','US Senate','Carlton E. Bowen (IAP, 5.74%, 3rd)',"US_Senate_Returns_2024.xlsx row 118 (83,972 votes); CES SenCand*_post UT lists only Gleich (D) and Curtis (R); CES Other 6.80% vs Bowen 5.74%.",'fyi','rule 14','','none (disclose)')
h('B4','UTAH','Attorney General','Michelle Quist (United Utah Party, 7.16%, 3rd)',"UT_ag_state_sos.pdf p.10: Brown REP 838,445, Bautista DEM 401,234, Quist UUP 103,831, McCullough LIB 55,932, Hepworth UNA 50,053 (total 1,449,495). CES AttCand* UT = Bautista, Brown only; CES Other 8.10% vs not-offered 14.48%.",'fyi','rule 14','','none (disclose)')
# ---- B2 gaps
B2=[('UTAH','Governor','CES non-D/R 9.61% vs returns 18.65% (gap -9.04); Lyman write-in not offered (see E15/B4). Other not modal.'),
    ('UTAH','Attorney General','CES non-D/R 8.10% vs returns 14.48% (gap -6.38); Quist/McCullough/Hepworth not offered.'),
    ('WEST VIRGINIA','Governor','CES non-D/R 0.57% (Kolenich 0.42 + Other 0.15; n=300) vs returns 6.43% (Kolenich 2.87, Wilson CON 2.27, Linko-Looper Mountain 1.30); gap -5.86. Wilson and Linko-Looper not offered.'),
    ('VERMONT','Attorney General','CES non-D/R 11.06% (Gustafson 6.69 + Other 4.37; n=94) vs returns 5.08%; gap +5.97. Small n.'),
    ('MAINE','US Senate','CES non-D/R 59.60% (King 58.41 + Other 1.19) vs returns 54.53%; gap +5.07 (driven by King share, n=237).'),
    ('ALASKA','President','CES non-D/R 10.16% vs returns 4.05%; gap +6.11; n=92.'),
    ('RHODE ISLAND','President','CES non-D/R 9.47% vs returns 2.64%; gap +6.83; n=163.')]
for st,off,ev in B2:
    h('B2',st,off,'',ev+' Source: out/p1_3_statewide/b2_other_share.csv (CES: commonpostweight, tookpost==2, immstat!=2, not sure/did not vote excluded).','fyi','rule 14 (real contest; Other not modal, names correct)','','none (disclose)')
h('B2','NEW YORK','US Senate','Gillibrand (D/WF), Sapraicone (R/CRV)',"Raw-row gap -9.16 pts is a returns artifact: US_Senate_Returns_2024.xlsx rows 88 (GILLIBRAND WF 392,395) and 89 (SAPRAICONE CRV 329,070) are fusion lines coded OTHER. After rule-9 collapse the minor share is 0.66% vs CES 0.51% (gap -0.15). Same for CT (MURPHY WF row 12, 47,049).",
  'fyi','rule 9','','none for the CES; confirm the Senate fusion aggregation (de78291) handles 2024 NY/CT lines (returns agent)')
# ---- B1 / placeholder strings
h('B1','OHIO','US Senate; Governor; US House','1 respondent with "__NA__" candidate strings',
  "ces24.parquet row index 7021 (caseid 1870928502, tookpost=2, inputstate=inputstate_post=39, commonpostweight 0.00011): SenCand1-3Name/Party_post, GovCand1-3*_post and HouseCand1Name_post all = '__NA__'; pre-wave SenCand1Name='Sherrod Brown'. CC24_411 and CC24_412 not asked (NaN). All other 2,134 OH post respondents have Brown/Moreno. Separately, SenCand1-2Name2/Party2_post = '__NA__' for all 49,132 non-NE post respondents and all post-name variables = '-1' for the 10,568 non-post respondents.",
  'fyi','rule 4 (respondent not asked; drops out)','',
  "On load, recode '__NA__' and '-1' in all *Cand*Name/Party(_post) strings to NA before recode_party_and_candidate_votes (otherwise '__NA__' is a candidate/party string). No skip row needed.")
# ---- B11
h('B11','NEBRASKA','US Senate','CC24_411 = Osborn (I) vs Fischer (R); CC24_411b = Love Jr. (D) vs Ricketts (R)',
  "SenCand1Name_post='Dan Osborn' (Independent), SenCand2Name_post='Deb Fischer' (Republican) for all 300 NE post respondents = regular race (returns rows 68-70, special=False). SenCand1Name2_post='Preston Love Jr.' (Democratic), SenCand2Name2_post='Pete Ricketts' (Republican) = special (rows 71-72, special=True). CC24_411 NE codes: 1:143, 2:118, 5:1, 6:2, 8:1. CC24_411b: 266 answers, all from NE (codes 1:126, 2:131, 7:2, 8:4, 10:3); 0 second-race answers from any other state.",
  'fyi','rule 3 and rule 12 (drop the special and CC24_411b)','','none: CC24_411 is the regular race, as the pipeline assumes; drop CC24_411b (SENATOR2).')
h('B11','CALIFORNIA','US Senate','Adam Schiff (D) vs Steve Garvey (R)',
  "CA has no second-race item: SenCand1Name2_post='__NA__' and CC24_411b NaN for all 3,875 CA post respondents. CC24_411 CA = Schiff/Garvey. Returns: regular (rows 6-7, special=False) and special (rows 8-9, special=True) both Schiff/Garvey; AHQ drops concurrent_special & special, keeping the regular race (Schiff 58.87%).",
  'fyi','rule 12','','none (disclose that CA respondents answered one item for two same-candidate races).')
# ---- D1
h('D1','AZ','US Senate','Eduardo Heredia-Quintana (CES) vs QUINTANA, EDUARDO (returns)',
  "CES SenCand3Name_post='Eduardo Heredia-Quintana' (Green); returns US_Senate_Returns_2024.xlsx row 4 'QUINTANA, EDUARDO' GRE 75,868 (2.27%); reversed 'EDUARDO QUINTANA'; Jaro 0.1944. CES last-name token 'Heredia-Quintana' is not in the returns name, but this is the same person. Not a benchmark candidate.",
  'fyi','rule 19 (manual review)','','none (correct match); optional crosswalk entry if the Green candidate is ever matched')
H[-1]['state']='ARIZONA'
h('D1','OREGON','Secretary of State','Liam Keel -> Miscellaneous (Jaro 0.3708)',"Best Jaro match for CES 'Liam Keel' is the write-in row 'Miscellaneous'; last-name token absent. No real match (see B3).",'fyi','rule 19','','none; never use this match')
h('D1','MULTIPLE','President; US Senate; Governor; AG; SoS','134 non-exact CES<->returns matches',
  "out/p1_3_statewide/d1_nonexact_matches.csv (sorted by Jaro distance). President: 'Kamala Harris'~'KAMALA D. HARRIS' (0.0625) and 'Donald Trump'~'DONALD J. TRUMP' (0.0667) in all 51 states. Other offices: 32 non-exact pairs (party-restricted for D/R), max 0.3105 (MO AG 'Elad Gross'~'Elad Jonathan Gross'); pairs a reviewer should look at first: NY 'Mike Sapraicone' 0.2405 (loser), DE Gov 'Michael Ramone'~'Mike Ramone' 0.1922 (loser), ME 'Demitroula Kouzounas'~'DEMI KOUZOUNAS' 0.1833 (override target), PA 'David McCormick'~'DAVE MCCORMICK' 0.0683, UT Gov 'Spencer Cox'~'Spencer J. Cox' 0.0714, MS 'Roger Wicker' 0.0667, WV AG 'John B. McCuskey'~'John \"JB\" McCuskey' 0.0764. All reviewed: correct person; only the two rows above fail the last-name check. Python Jaro and R stringdist(method='jw') agree to 5e-5; the name reversal matches humaniformat::format_reverse on every pair.",
  'fyi','rule 19','','none (all correct); no crosswalk entries needed')
# ---- D4
for st,nm,raw,row in [('INDIANA','Donald Rainwater','Rainwater, Donald',6),('MISSOURI','Bill Slantz','Slantz, Bill',10),('MONTANA','Kaiser Leib','Leib, Kaiser',15),('NORTH CAROLINA','Mike Ross','Ross, Mike',22),('NORTH DAKOTA','Michael Coachman','Coachman, Michael',27),('WEST VIRGINIA','Erika Kolenich','Kolenich, Erika Klie',47)]:
    h('D4',st,'Governor',f'{nm} (CES GovCand3)',
      f"CES GovCand3Name_post='{nm}' for every post respondent in {st}; Governor_Returns_2024.xlsx row {row} '{raw}' has cand_num NaN. The 2006-2022 file sets cand_num 3 for CES-listed third candidates (25 rows, e.g. 2022 Blake AL, 2018 Powell OK). Slots 1/2 = cand_num 1/2 (DEM/REP) match by name in all 11 states.",
      'fyi','D4 convention (governor-2024-returns.md open item)','',
      f"returns fix: Governor_Returns_2024.xlsx row {row} cand_num = 3 (no change to the top-candidate number; with NaN the row pools into 'Other Candidates')")
h('D4','UTAH','Governor','No CES third candidate',"CES GovCand3Name_post blank for all 421 UT post respondents; Lyman (row 31) and all other UT minor rows keep cand_num NaN. Answers the governor file's open cand_num 3/4 question for UT. No 2024 governor needs cand_num 4.",'fyi','D4 convention','','none')
with open(f'{OUT}/hits.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['check_id','year','state','office','district','candidates','evidence','severity','rule_applied','decision_needed','proposed_action']); w.writeheader(); w.writerows(H)
import collections; print(collections.Counter((x['check_id'],x['severity']) for x in H)); print(len(H))
