import pandas as pd, sys
pd.set_option('display.width',300); pd.set_option('display.max_rows',500); pd.set_option('display.max_columns',50); pd.set_option('display.max_colwidth',40)
R=sys.argv[1]
for new,old in [('/Users/jdpruett/Downloads/Governor_Returns_2024.xlsx','Governor_Returns_2006_2022.xlsx'),('/Users/jdpruett/Downloads/US_Senate_Returns_2024.xlsx','US_Senate_Returns_2006_2022.xlsx')]:
    n=pd.read_excel(new); o=pd.read_excel(R+old)
    print('=====',new,n.shape)
    print('cols equal order:', list(n.columns)==list(o.columns), set(n.columns)^set(o.columns))
    dt=pd.DataFrame({'new':n.dtypes.astype(str),'old':o.dtypes.astype(str)}); print(dt[dt.new!=dt.old])
    for c in ['year','office','district','stage','special','writein','concurrent_special','Incumbent','party_simplified','cand_num']:
        if c in n: print(c, n[c].map(lambda v:(type(v).__name__,v)).value_counts(dropna=False).to_dict())
    print('state_abs/state_fips check:')
    m=o[['state','state_abs','state_fips']].drop_duplicates()
    chk=n[['state','state_abs','state_fips']].drop_duplicates().merge(m,on='state',how='left',suffixes=('','_old'))
    print(chk[(chk.state_abs!=chk.state_abs_old)|(chk.state_fips!=chk.state_fips_old)])
    keys=['state','special']
    g=n.groupby(keys)
    for k,x in g:
        s=x.candidatevotes.sum(); tv=x.totalvotes.unique()
        if len(tv)!=1 or tv[0]!=s: print('SUM!=TOT',k,s,tv)
    print(n.isna().sum()[n.isna().sum()>0])
    print(n.drop(columns=['source']).to_string())
