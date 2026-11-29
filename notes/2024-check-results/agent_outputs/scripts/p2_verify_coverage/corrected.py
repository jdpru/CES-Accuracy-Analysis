import sys, pandas as pd
S=sys.argv[1]
d=pd.read_csv(f'{S}/out/p1_5_coverage/skip_rows_2024_draft.csv')
ny=(d.State=='NEW YORK')&d.Race.str.startswith('ST_REP')
vt=(d.State=='VERMONT')
d.loc[ny,'tier']='required'
d.loc[ny,'note']=('Rule 10 + precedent: 2 D/R cross-filed Assembly candidates (Yeger AD41 DEM/REP/CON 37,348; Williams AD59 DEM/REP/CON 41,030; '
                  'text/returns/legislature/NY/NY_legislature_district_sboe.txt:2499-2501, 2773-2775) = 1.08% of Assembly vote (p1_7 rule10_test.csv); '
                  'NY Assembly was skipped in every year with a D+R candidate (2006, 2008, 2012, 2014, 2016) and kept only when none existed (2010, 2018-2022)')
d.loc[vt&d.Race.str.startswith('ST_REP'),'tier']='required'
d.loc[vt&d.Race.str.startswith('ST_REP'),'note']=('Rule 10: 10 Republican/Democratic House candidates, 30,014 of 454,994 votes = 6.60% (write-ins in denominator); '
    'D share 63.6 if counted D vs 57.0 if R (move 6.6 pts; modal party D either way). Recomputed from legislature/VT/house/*.csv district-total rows')
d.loc[vt&d.Race.str.startswith('ST_SENATOR'),'tier']='required'
d.loc[vt&d.Race.str.startswith('ST_SENATOR'),'note']=('Rule 10: 3 Republican/Democratic Senate candidates (Brock, Norris in Franklin; Westman in Lamoille), 39,892 of 662,047 votes = 6.03%; '
    'D share 60.8 if D vs 54.8 if R (move 6.0 pts; modal party D either way). Recomputed from legislature/VT/senate/*.csv')
hl=d.loc[d.Race=='SECSTATE_CANDIDATE_rc','highlighting'].iloc[0]; hlp=d.loc[d.Race=='SECSTATE_PARTY_rc','highlighting'].iloc[0]
add=pd.DataFrame([
 dict(State='NEW YORK',Year=2024,Race='SECSTATE_CANDIDATE_rc',**{'Skip?':True},Reason='Not elected position',highlighting=hl,tier='optional (0 responses)',ces24_substantive_n=0,note='precedent NY 2006-2016 and 2022 (xlrows 566-581); NY SoS is appointed; CES asked nothing (CC24_414b 0 in NY)'),
 dict(State='NEW YORK',Year=2024,Race='SECSTATE_PARTY_rc',**{'Skip?':True},Reason='Not elected position',highlighting=hlp,tier='optional (0 responses)',ces24_substantive_n=0,note='precedent NY 2006-2016 and 2022 (xlrows 566-581); NY SoS is appointed; CES asked nothing (CC24_414b 0 in NY)'),
])
d=pd.concat([d,add],ignore_index=True)
d['pipeline_needs_row']=d.ces24_substantive_n.gt(0)
d.to_csv(f'{S}/out/p2_verify_coverage/skip_rows_2024_corrected.csv',index=False)
print(d.groupby(['tier','pipeline_needs_row']).size())
