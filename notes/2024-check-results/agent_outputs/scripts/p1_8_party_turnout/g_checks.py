import sys, re, openpyxl, pandas as pd, numpy as np, json
vepf, medsl, fec, presprior, outdir = sys.argv[1:6]
wb=openpyxl.load_workbook(vepf); wbv=openpyxl.load_workbook(vepf,data_only=True)
ws=wb['Statewide']; wsv=wbv['Statewide']
years=list(range(2006,2026,2))
rows=[]
for r in range(3,54):
    st=ws.cell(r,1).value
    for i,y in enumerate(years):
        tc=13+2*i
        rows.append(dict(state=st,year=y,row=r,tbc=ws.cell(r,tc).value,den=ws.cell(r,tc+1).value,
                         tbc_cell=ws.cell(r,tc).coordinate,rate_cached=wsv.cell(r,2+i).value))
sw=pd.DataFrame(rows)
sw['round1000']=sw.tbc%1000==0
sw['round100']=sw.tbc%100==0
print('round-to-1000 counts by year:'); print(sw.groupby('year').round1000.sum().to_dict())
print('round-to-100 counts by year:'); print(sw.groupby('year').round100.sum().to_dict())
for y in years:
    d=sw[(sw.year==y)&sw.round100]
    print(y, [(a,b) for a,b in zip(d.state,d.tbc)])
# cached rate check
sw['rate_calc']=sw.tbc/sw.den
print('max |cached-calc| rate:', (sw.rate_cached-sw.rate_calc).abs().max())
# national
wn=wbv['National']
nat={wn.cell(r,1).value:(wn.cell(r,2).value,wn.cell(r,3).value,wn.cell(r,4).value) for r in range(2,12)}
for y in years:
    d=sw[sw.year==y]; calc=d.tbc.sum()/d.den.sum()
    print('NAT',y,'cached',nat[y][0],'sum-of-states',calc,'tbc_sum',d.tbc.sum(),'den_sum',d.den.sum())
# Felon add-back sheet
fab=pd.DataFrame(list(wb['Felon Add-Back'].iter_rows(min_row=2,values_only=True)),
    columns=['Year','State','VEP','Prison','Prob','Parole','Felons','FelSub','I','J','K','VAP','NC','N','O','Note'])
fab['vepf']=fab.VEP+fab.FelSub.where(fab.FelSub.apply(lambda v: not isinstance(v,str)), fab.Felons)
fab['vap_cit']=fab.VAP*(1-fab.NC)
fab['gap']=fab.vap_cit-(fab.VEP+fab.Felons)
fab['gap_pct']=100*fab.gap/(fab.VEP+fab.Felons)
# compare with Statewide den
m=fab.merge(sw[['state','year','den']],left_on=['State','Year'],right_on=['state','year'])
m['check']=(m.VEP+m.Felons).round()-m.den
print('Statewide den vs VEP+felons nonzero:', (m.check!=0).sum())
print('FelSub formula values:', fab.FelSub.astype(str).str[:3].value_counts().to_dict())
print('Felons != Prison+Prob+Parole (2024):'); f24=fab[fab.Year==2024]
print(f24[(f24.Prison+f24.Prob+f24.Parole)!=f24.Felons][['State','Prison','Prob','Parole','Felons']].to_string())
for y in years:
    d=fab[fab.Year==y]
    print('G2',y,'n>0.1%:',(d.gap_pct.abs()>0.1).sum(),'n>0.01%:',(d.gap_pct.abs()>0.01).sum(),'max|gap%|',round(d.gap_pct.abs().max(),4),'max|gap|',round(d.gap.abs().max(),1))
d=fab[fab.Year==2024]
natg=(d.vap_cit.sum()-(d.VEP+d.Felons).sum()); print('G2 2024 national gap',natg, 100*natg/(d.VEP+d.Felons).sum())
d=fab[fab.Year==2022]
natg=(d.vap_cit.sum()-(d.VEP+d.Felons).sum()); print('G2 2022 national gap',natg, 100*natg/(d.VEP+d.Felons).sum())
print(fab[fab.Year==2024].sort_values('gap_pct')[['State','VEP','Felons','VAP','NC','vap_cit','gap','gap_pct']].to_string())
print(fab[fab.Year==2022].sort_values('gap_pct').head(5)[['State','VEP','Felons','VAP','NC','gap','gap_pct']].to_string())
print(fab[fab.Year==2022].sort_values('gap_pct').tail(5)[['State','VEP','Felons','VAP','NC','gap','gap_pct']].to_string())
# NC precision
print('NC decimals by year:', fab.groupby('Year').NC.apply(lambda s: max(len(repr(float(v)).split('.')[1]) for v in s)).to_dict())
fab.to_csv(f'{outdir}/felon_addback_recomputed.csv',index=False)
# presidential 2024
p=pd.read_csv(medsl); p=p[p.year==2024].copy()
nonvote=p.candidate.str.contains(r'OVERVOTE|UNDERVOTE|^VOID$|SPOILED|BLANK|EXHAUST',regex=True,na=False)
print('MEDSL non-vote rows dropped:', p[nonvote][['state_po','candidate','candidatevotes']].values.tolist())
pm=p[~nonvote].groupby('state').candidatevotes.sum()
pm_all=p.groupby('state').totalvotes.first()
f=pd.read_excel(fec,header=None)
hdr=list(f.iloc[0]); f=f.iloc[1:]; f.columns=hdr
f=f[f.STATE.astype(str).str.fullmatch(r'[A-Z]{2}')]
candcols=hdr[4:30]
f['cand_sum']=f[candcols].apply(pd.to_numeric,errors='coerce').sum(axis=1)
f['TOTAL VOTES']=pd.to_numeric(f['TOTAL VOTES'])
print('FEC total != cand_sum:', f[f.cand_sum!=f['TOTAL VOTES']][['STATE','cand_sum','TOTAL VOTES']].values.tolist())
print('FEC rows', len(f), 'national row?', [s for s in f.STATE if s in ('US','TOTAL')])
abbr=p.groupby('state').state_po.first()
name2po={k.title():v for k,v in abbr.items()}
sw24=sw[sw.year==2024].copy()
sw24['po']=sw24.state.map(lambda s: 'DC' if s=='District of Columbia' else name2po.get(s))
po2medsl=dict(zip(abbr.values,pm.reindex(abbr.index).values))
po2medsltot=dict(zip(abbr.values,pm_all.reindex(abbr.index).values))
fecd=dict(zip(f.STATE,f['TOTAL VOTES']))
sw24['pres_medsl']=sw24.po.map(po2medsl); sw24['pres_medsl_totalvotes_col']=sw24.po.map(po2medsltot)
sw24['pres_fec']=sw24.po.map(fecd)
sw24['medsl_vs_fec_pct']=100*(sw24.pres_medsl-sw24.pres_fec)/sw24.pres_fec
sw24['tbc_minus_fec']=sw24.tbc-sw24.pres_fec
sw24['tbc_vs_fec_pct']=100*(sw24.tbc-sw24.pres_fec)/sw24.pres_fec
sw24['tbc_vs_medsl_pct']=100*(sw24.tbc-sw24.pres_medsl)/sw24.pres_medsl
sw24['rate_uf']=sw24.tbc/sw24.den
sw24['rate_fec']=sw24.pres_fec/sw24.den
sw24['rate_diff_pts']=100*(sw24.rate_uf-sw24.rate_fec)
sw24.to_csv(f'{outdir}/turnout_2024_vs_pres.csv',index=False)
pd.set_option('display.width',250)
print(sw24[['state','po','tbc','tbc_cell','round1000','pres_medsl','pres_medsl_totalvotes_col','pres_fec','medsl_vs_fec_pct','tbc_minus_fec','tbc_vs_fec_pct','rate_diff_pts']].to_string())
print('national sums: tbc',sw24.tbc.sum(),'fec',sw24.pres_fec.sum(),'medsl',sw24.pres_medsl.sum())
# prior years: numerator vs presidential totals
pp=pd.read_excel(presprior)
pt=pp.groupby(['year','state']).candidatevotes.sum().reset_index()
pt['state']=pt.state.str.title().str.replace('Of Columbia','of Columbia')
mm=sw.merge(pt,on=['year','state'])
mm['diff']=mm.tbc-mm.candidatevotes
mm['pct']=100*mm['diff']/mm.candidatevotes
for y in (2008,2012,2016,2020):
    d=mm[mm.year==y]
    print('PRIOR',y,'n eq pres',(d['diff']==0).sum(),'n |pct|<0.05',(d.pct.abs()<0.05).sum(),'n tbc<pres',(d['diff']<0).sum(), d[d['diff']<0][['state','tbc','candidatevotes','pct']].values.tolist())
    print('   round1000 states', d[d.round1000][['state','tbc','candidatevotes','pct']].round(3).values.tolist())
mm.to_csv(f'{outdir}/prior_numerator_vs_pres.csv',index=False)
