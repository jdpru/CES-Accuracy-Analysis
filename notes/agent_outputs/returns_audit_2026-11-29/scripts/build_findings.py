"""Assemble findings.csv from the check outputs, computing share effects on the current file (analysis rows)."""
import sys; sys.path.insert(0,'/home/claude/audit_dupes/scripts')
from effects import *
from effects import _D
F='State_Legislative_and_Constitutional_Offices_2006_2023.xlsx'
rows=[]; n=[0]
def add(sev,state,year,office,district,xr,votes,eff,desc,fix,ev,file=F):
    n[0]+=1
    rows.append(dict(id=f'F{n[0]:02d}',severity=sev,file=file,state=state,year=year,office=office,district=district,rows=xr,votes_affected=votes,share_effect=eff,used_in_paper=used(state,year,office),description=desc,suggested_fix=fix,evidence=ev))
# ---- 1. write-in double counts
add('confirmed','Ohio',2020,'State House','All districts (added write-in row)','78588 (added row); components 78429;78468;78476;78484;78510;78512;78526;78525;78529;78528;78533;78534;78549;78551;78553;78557;78574;78585',31901,
    'remove added row: '+effect('Ohio',2020,'State House',remove=[78588]),
    'The added "Write-in and scattering votes" row (31,901) equals the published write-in total, but all 18 write-in candidates that make up that total (Stanley, Mastin, Hamilton, Stein, Lewis, Gee, Clark, Conrad, Leist, McCaulay, Johnson, McClenen, Breneman, Wobler, Harshfield, Greek, Saunders, Bruckman) are already in the file as ordinary rows (party Independent/Nonpartisan, Democrat, Republican, Libertarian) without a write-in label; the plan counted existing=0. The same 31,901 votes are counted twice.',
    'Set the added row to 0 (or delete it) or relabel the 18 rows as write-ins and keep add = 0. Decide separately whether write-in candidates coded D/R (Conrad R 4,046; McCaulay, Johnson, McClenen, Harshfield, Greek D) should count for their party.',
    'Round 2 verified_district_details lists each "(WI)*" component with exact votes; each matches a file row by surname+votes (out/sl_4b_unlabelled_matches.csv). Klarner codes the same 18 as write-ins (partyz w) summing to 31,901, and our chamber total exceeds Klarner by 31,801 (out/sl_5_klarner_chamber.csv).')
add('confirmed','Ohio',2020,'State Senate','All districts (added write-in row)','78624 (added row); components 78619;78610',1950,
    'remove added row: '+effect('Ohio',2020,'State Senate',remove=[78624]),
    'Added write-in row 1,950 = Kent Keller 1,126 + Robert Taylor 824, both already in the file as Independent/Nonpartisan rows; plan existing=0.',
    'Set added row to 0 or relabel the two rows as write-ins.','R1/R2 components Keller (WI)*, Taylor (WI)*; Klarner write-in codes match (out/sl_4d_by_chamber.csv).')
add('confirmed','Illinois',2020,'State House','All districts (added write-in row)','23905 (added row); component 23769',243,
    'remove added row: '+effect('Illinois',2020,'State House',remove=[23905]),
    'Published write-in total 262 includes Paris Walker Thomas 243, who is already a file row (23769, Independent/Nonpartisan). Plan counted only 19 as existing, so the added 243 duplicates her votes.',
    'Set added row to 0 (existing should be 262).','R1 district_details component PARIS WALKER THOMAS 243 = row 23769.')
add('confirmed','Illinois',2022,'State House','All districts (added write-in row)','24153 (added row); component 24010',37,
    'remove added row: '+effect('Illinois',2022,'State House',remove=[24153]),
    'Published write-in total 37 = Paris Walker-Thomas 37, already row 24010. Added row duplicates it.','Set added row to 0.','R1 component PARIS WALKER THOMAS 37 = row 24010.')
# ---- 2. off-cycle specials
oc=[('California',2020,'State Senate','SD28',[7076,7077],'2019-sd28 special general canvass (May 12, 2020)'),
    ('Florida',2018,'State Senate','SD31',[15705,15706],'Specials.asp?ElectionDate=4/10/2018'),
    ('Oklahoma',2018,'State Senate','SD27',[79858,79859],'ok.gov 20180213_seb.pdf (Feb 13, 2018 special)'),
    ('Pennsylvania',2020,'State Senate','SD48',[84654,84655],'electionreturns.pa.gov Special ElectionID=78'),
    ('Pennsylvania',2022,'State Senate','SD5',[85104,85105,85106],'electionreturns.pa.gov Special ElectionID=95'),
    ('Texas',2018,'State Senate','SD19 and SD6',[94816,94817,94818,94819,94820,94821,94822,94823,94843,94844,94845,94846],'SD19 = Jul 31 2018 special (Flores/Gallego/Gutierrez etc.); SD6 = Dec 11 2018 special (source URL is a reformaustin article on the special); Klarner has neither in the Nov general'),
    ('Wisconsin',2018,'State Senate','SD10',[107780,107781,107782],'elections.wi.gov "Senate 10 Special Election" (Jan 16, 2018); SD10 not on Nov 2018 ballot')]
for s,y,o,dd,xr,ev in oc:
    v=float(_D[_D.xrow.isin(xr)].votes.sum())
    add('confirmed',s,y,o,dd,';'.join(map(str,xr)),v,'remove: '+effect(s,y,o,remove=xr),
        f'Off-cycle special election counted as part of the November general: source_url points to a special election held on another date; rows carry special_election False/NaN and are not in mixed_in_special_election_candidates.xlsx, so the analysis keeps them.',
        'Add these candidates to mixed_in_special_election_candidates.xlsx (or delete the rows); set special_election = TRUE.',ev)
for s,y,o,dd,xr,ev in [('Missouri',2018,'State Senate','SD17',[49873,49874],'Arthur 14,675 v Corlew 9,923 (24,598 total, about a third of a normal MO Senate general); source eid=750004444 is not the Nov 2018 general results id; Klarner has no Nov 2018 SD17 general'),
                       ('Tennessee',2018,'State Senate','SD14',[92231,92232],'Reeves 13,140 v Jordan 5,180 (18,320 total); source "TN Senate 14 Totals.pdf" (special-election certificate style); Klarner has no Nov 2018 SD14 general')]:
    v=float(_D[_D.xrow.isin(xr)].votes.sum())
    add('likely',s,y,o,dd,';'.join(map(str,xr)),v,'remove: '+effect(s,y,o,remove=xr),
        'Appears to be an earlier 2018 special election dated as the November general (low turnout, special-style source).',
        'Check the official SOS page for the election date of this contest; if it is the special, add to the mixed-in list.',ev)
# ---- 3. cross-chamber copies
add('confirmed','Colorado',2010,'State House','HD8/HD9','7887 (Brophy in HD9); 7885 (Miklosi labelled HD8); McCann missing',34632+19897,
    'remove Brophy, add McCann D 19,897: '+effect('Colorado',2010,'State House',remove=[7887],add={'D':19897}),
    'Greg Brophy (State Senate SD1, 34,632, row 7889) is also in the House file as HD9 with identical votes. HD8/HD9 are scrambled: Joe Miklosi (HD9 D, 14,205) is labelled HD8 and Beth McCann (HD8 D, 19,897) is missing. Net: R +34,632 that belongs to the Senate; D -19,897.',
    'Delete row 7887; relabel 7885 to HD9; add McCann (D) HD8 with the official vote (Klarner 19,897).','Identical name+votes to Senate row 7889; Klarner HD8 = McCann 19,897 v O\'Sullivan 3,329; HD9 = Miklosi 14,205 v Lane 8,888.')
add('confirmed','Idaho',2008,'State House','LD33 Seat A','20506;20507',9456+5136,
    'replace with Klarner Shively D 7,195 / Thompson R 7,465: '+effect('Idaho',2008,'State House',remove=[20506,20507],add={'D':7195,'R':7465}),
    'House LD33 Seat A holds the State Senate LD33 candidates Bart Davis (R 9,456) and Neil Williams (D 5,136) with identical votes to Senate rows 20621/20622; the actual House 33A contest (Shively D v Thompson R) is missing.',
    'Replace rows 20506/20507 with the official House 33A returns.','Identical name+votes to Senate rows; Klarner 33-A = Shively 7,195, Thompson 7,465.')
# ---- 4. same-day concurrent specials (decision)
e=pd.read_csv('/home/claude/audit_dupes/out/sl_7b_special_share_effects.csv'); o=pd.read_csv('/home/claude/audit_dupes/out/sl_7b_special_contests.csv')
offc={('California',2020),('Florida',2018),('Oklahoma',2018),('Pennsylvania',2020),('Pennsylvania',2022),('Texas',2018),('Wisconsin',2018)}
for r in e[e.used==True].itertuples():
    if (r.state,r.year) in offc and r.office=='State Senate': continue
    if r.spec_votes==0: continue
    oo=o[(o.state==r.state)&(o.year==r.year)&(o.office==r.office)]
    flagged=r.state in ('Ohio','Oklahoma','Tennessee','Hawaii') and r.year in (2012,2014)
    add('likely',r.state,int(r.year),r.office,'; '.join(oo.office_district.astype(str)),';'.join(oo.rows.astype(str)),r.spec_votes,
        'remove: '+effect(r.state,int(r.year),r.office,remove=[int(x) for x in ';'.join(oo.rows.astype(str)).split(';')]),
        ('Rows flagged special_election=TRUE are counted because the code never filters on special_election. ' if flagged else '')+
        f'Same-day special (unexpired-term) contest(s) counted in the chamber total: {r.pct_of_chamber:.2f}% of the chamber vote. Klarner files them as special elections (etype gs/s); our file does not flag most of them and they are not on the mixed-in list. This is inconsistent with the documented rule of excluding special general elections, unless the rule is meant to cover off-cycle specials only.',
        'Decide the rule (JD): either add all same-day specials to the mixed-in list or document that same-day unexpired-term contests are kept. Then flag them consistently.',
        'Klarner etype gs/s match by surname+votes or special_election=TRUE / "UNEXPIRED"/"Vacancy" label (out/sl_7b_special_contests.csv).')
# ---- 5. vote entry errors that add votes
add('likely','South Carolina',2014,'State House','HD122-HD124','88094;88095;88096',45049,
    'set to Klarner (Bowers 8,602; Bradley 9,744; Erickson 7,340): '+effect('South Carolina',2014,'State House',set_votes={88094:8602,88095:9744,88096:7340}),
    'Votes shifted one row: HD122 Bowers has Bradley\'s 9,744, HD123 Bradley has Erickson\'s 7,340, and HD124 Erickson has 45,049, far above any SC House district (total_votes 45,457). Adds about 36,400 votes, mostly R.',
    'Re-key HD122-124 from the official SC 2014 results.','Klarner: Bowers 8,602, Bradley 9,744, Erickson 7,340; 45,049 is implausible for one SC House seat.')
add('confirmed','South Dakota',2006,'State House','HD27','89206',1000,
    'set Williams to 2,043: '+effect('South Dakota',2006,'State House',set_votes={89206:2043}),
    'Gene Williams (D) 3,043; the row\'s own total_votes (8,785) and Klarner (2,043) both imply 2,043. A digit error of +1,000.','Set votes to 2,043 after checking the SD SOS PDF.','Sum of contest rows 9,785 vs total_votes 8,785 (out/sl_2g_contest_sum_gt_total.csv).')
add('likely','Arizona',2018,'State House','LD27','3538',1000,'set Bolding to 28,360: '+effect('Arizona',2018,'State House',set_votes={3538:28360}),
    'Reginald Bolding 29,360 vs Klarner 28,360 (exact 1,000 difference).','Check the AZ SOS canvass.','Klarner district comparison.')
add('likely','North Carolina',2022,'State Senate','SD14','75073',360,'set to 18,378: '+effect('North Carolina',2022,'State Senate',set_votes={75073:18378}),
    'Chris Baker (R) 18,738 equals Amber Baker\'s HD72 votes (row 75013); Klarner has 18,378. Likely a copy or transposition.','Check NCSBE 2022 results for SD14.','out/sl_5d_matches_other_chamber.csv')
# ---- 6. missing votes (not duplicates, but share-affecting)
add('likely','Ohio',2008,'State House','HD77, HD78','77110;77111',64943,'set to Klarner (Zehringer 45,695; Adams 44,838): '+effect('Ohio',2008,'State House',set_votes={77110:45695,77111:44838}),
    'James Zehringer 13,024 and John Adams 12,566 are about a quarter of a normal Ohio House district total (Klarner 45,695 and 44,838); probably only one county\'s returns.','Re-key from the Ohio SOS 2008 House totals.','out/sl_5c_district_match.csv')
add('likely','New York',2020,'State House','AD9, 64, 98, 110, 115, 116, 119, 124, 139','see out/sl_5c_district_match.csv',182515,'chamber total is 2.37% below Klarner; D -1.44%, R -0.90% of chamber',
    'Several Assembly districts are missing major candidates or lines (for example, AD115 has 1,357 votes vs Klarner 43,090; AD64 11,463 vs 52,327).','Re-key these districts from the NYS BOE certified results.','Klarner district comparison.')
add('likely','Minnesota',2006,'State Senate','SD34','(missing)',36342,'chamber total 1.70% below Klarner','Senate District 34 is absent from the file (Klarner 36,342 votes, 2 candidates).','Add SD34 from the MN SOS.','Klarner district comparison.')
add('likely','Kansas',2016,'State Senate','SD13','(missing)',28028,'chamber total 2.45% below Klarner','Senate District 13 is absent (Klarner 28,028 votes, 2 candidates).','Add SD13 from the KS SOS.','Klarner district comparison.')
add('likely','Iowa',2008,'State House','HD15, 63, 74, 77, 93','see out/sl_5c_district_match.csv',23288,'chamber total 1.66% below Klarner','One of two candidates is missing in five districts.','Add the missing candidates.','Klarner district comparison.')
add('likely','Missouri',2014,'State House','HD47, 51, 149, 163','see out/sl_5c_district_match.csv',19022,'chamber total 1.45% below Klarner','HD163 is missing and three districts lack a candidate.','Add the missing rows.','Klarner district comparison.')
# ---- 7. D/R label swaps
sw=[('Illinois',2012,'State House','HD97, HD98, HD104',{22993:'R',22994:'D',22728:'R',22729:'D'},'Tom Cross (House Republican Leader) coded D; Natalie Manley coded R; Chad Hays coded D and Michael Langendorf R.'),
    ('Kentucky',2010,'State House','HD72',{31096:'D',31097:'R'},'Sannie Overly coded R, Stephen West coded D.'),
    ('Utah',2008,'State House','HD34',{95871:'D',95872:'R'},'Kory Holdaway coded D, Kathie Davies coded R.'),
    ('Utah',2010,'State House','HD33',{96081:'R',96082:'D'},'Huntinghouse/Hendrickson parties reversed versus Klarner.'),
    ('Iowa',2016,'State House','HD47',{27506:'R',27507:'D'},'Chip Baltimore coded D, Deb Duncan coded R.'),
    ('Maine',2006,'State Senate','SS35',{33110:'D',33111:'R'},'Cathy Martin / John L. Martin: parties (or votes) reversed versus Klarner.')]
for s,y,o,dd,fl,desc in sw:
    x=chamber(s,y,o); rem=list(fl); addv={}
    for r,p in fl.items():
        v=float(x.loc[x.xrow==r,'votes'].iloc[0]); addv[p]=addv.get(p,0)+v
    add('likely',s,y,o,dd,';'.join(map(str,fl)),sum(float(x.loc[x.xrow==r,'votes'].iloc[0]) for r in fl),'swap parties: '+effect(s,y,o,remove=rem,add=addv),
        'D/R labels reversed within the contest versus Klarner. '+desc,'Check the official returns and correct party_original/party_simplified.','out/sl_9_party_mismatch_rows.csv')
# ---- 8. explained / not errors (kept short)
add('explained','Idaho',2014,'State House','LD2','21051;21052',21107,'none on file totals; notes/our_statewide_legislative_shares.csv R is 21,107 lower than the file',
    'Two corrected rows (Redman, Barbieri) have blank office_district. Not a duplicate; but the shares CSV (used_in_paper table) does not match the current file for this chamber-year.','Fill office_district (Position A/B, LD2) and regenerate the shares CSV.','Backup has the same two candidates once each.')
add('explained','New Hampshire',2022,'Both','all','-',0,'none','Klarner NH 2022 totals are about 1.5x (House) and 2x (Senate) ours; Klarner error, our totals are plausible.','None.','out/sl_5_klarner_chamber.csv')
add('explained','Multiple',None,'State House/Senate','-','see out/sl_6_new_rows_without_notes.csv',0,'none',
    '1,675 rows changed this week have no notes value (MO 2006-2010 House: corrupted labels such as "State Republican Partyresentative" and wrong party_original fixed; MI 2016, OH 2010, IN 2006 replacements). The chamber totals now match Klarner, so the changes look right, but they are undocumented.','Add notes or log entries for these rows.','out/sl_6_before_after_chamber.csv')
df=pd.DataFrame(rows); df.to_csv('/home/claude/audit_dupes/findings.csv',index=False)
print(df[['id','severity','state','year','office','district','votes_affected','used_in_paper','share_effect']].to_string())
# ---- refine missing-vote effects using Klarner district rows (fusion-coded) for the listed districts
from klarner import klarner
K=klarner().copy()
gk=K.groupby(['state','year','office','ddez','candid']).partyz
ad_=gk.transform(lambda s:(s=='d').any()); ar_=gk.transform(lambda s:(s=='r').any())
K['PP']='O'; K.loc[ar_,'PP']='R'; K.loc[ad_,'PP']='D'
K=K[K.partyz!='w']
def miss_effect(s,y,o,dists):
    x=chamber(s,y,o); x=x[~x.wi]
    ours=x[x.district.isin(dists)].groupby('PP').votes.sum()
    kl=K[(K.state==s)&(K.year==y)&(K.office==o)&K.dno.isin(dists)].groupby('PP').vote.sum()
    addv={p:float(kl.get(p,0)-ours.get(p,0)) for p in 'DRO'}
    return 'replace listed districts with Klarner: '+effect(s,y,o,add=addv)
upd={'F59':('New York',2020,'State House',[9,64,98,110,115,116,119,124,139]),'F60':('Minnesota',2006,'State Senate',[34]),
     'F61':('Kansas',2016,'State Senate',[13]),'F62':('Iowa',2008,'State House',[15,63,74,77,93]),'F63':('Missouri',2014,'State House',[47,51,149,163])}
for fid,(s,y,o,ds) in upd.items():
    df.loc[df.id==fid,'share_effect']=miss_effect(s,y,o,ds)
# WV 2016 Senate SD3 concurrent special (Klarner gs split by county, so the exact-vote match missed it)
xr=[105597,105598]
extra=dict(id='F73',severity='likely',file=F,state='West Virginia',year=2016,office='State Senate',district='SD3 (second contest)',rows='105597;105598',votes_affected=42159.0,
  share_effect='remove: '+effect('West Virginia',2016,'State Senate',remove=xr),used_in_paper=used('West Virginia',2016,'State Senate'),
  description='Two SD3 contests counted (Boley v VanZile regular; Smith v Azinger = 42,159, which equals Klarner\'s special-election total for WV Senate 2016). Inserted this week by the Klarner verification. Same issue as F16-F53 (same-day special kept), and here the same voters cast two Senate votes.',
  suggested_fix='Apply the same-day-special rule decided for F16-F53.',evidence='Klarner etype gs total 42,159 for WV Senate 2016; backup lacked these rows.')
df=pd.concat([df,pd.DataFrame([extra])],ignore_index=True)
df.to_csv('/home/claude/audit_dupes/findings.csv',index=False)
print(df[df.id.isin(list(upd)+['F73'])][['id','share_effect']].to_string())
