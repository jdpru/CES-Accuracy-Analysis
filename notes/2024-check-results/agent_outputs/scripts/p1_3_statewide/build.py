"""Build CES item summaries and returns tables for statewide offices (p1_3_statewide)."""
import sys, json, re
import pandas as pd, numpy as np
S=sys.argv[1]; OUT=f'{S}/out/p1_3_statewide'
df=pd.read_parquet(f'{S}/out/ces24.parquet')
m=json.load(open(f'{S}/out/ces24_meta.json'))
st=m['value_labels']['inputstate_post']
df['STATE']=df.inputstate_post.map(lambda x: st.get(str(int(x))).upper() if pd.notna(x) and str(int(x)) in st else None)
post=df[df.tookpost==2].copy()
print('post N',len(post),'noncit',(post.immstat==2).sum())
post['keep']=post.immstat!=2   # rule 1
def S_(c): return post[c].astype(object).fillna('').astype(str)
ITEMS={
 'President':dict(var='CC24_410',slots=None,other=[8],miss=[9,98,99]),
 'US Senate':dict(var='CC24_411',slots=[('SenCand1Name_post','SenCand1Party_post'),('SenCand2Name_post','SenCand2Party_post'),('SenCand3Name_post','SenCand3Party_post')],other=[5],miss=[6,7,8,98,99]),
 'US Senate 2nd race':dict(var='CC24_411b',slots=[('SenCand1Name2_post','SenCand1Party2_post'),('SenCand2Name2_post','SenCand2Party2_post')],other=[7],miss=[8,9,10,98,99]),
 'Governor':dict(var='CC24_413',slots=[('GovCand1Name_post','GovCand1Party_post'),('GovCand2Name_post','GovCand2Party_post'),('GovCand3Name_post','GovCand3Party_post')],other=[4],miss=[5,6,7,98,99]),
 'Attorney General':dict(var='CC24_414a',slots=[('AttCand1Name','AttCand1Party'),('AttCand2Name','AttCand2Party'),('AttCand3Name','AttCand3Party')],other=[4],miss=[5,8,9]),
 'Secretary of State':dict(var='CC24_414b',slots=[('SecCand1Name','SecCand1Party'),('SecCand2Name','SecCand2Party'),('SecCand3Name','SecCand3Party')],other=[4],miss=[5,8,9]),
}
PRES={1:('Kamala Harris','Democratic'),2:('Donald Trump','Republican'),3:('Robert F. Kennedy, Jr.','Independent'),4:('Jill Stein','Green'),5:('Cornel West','Independent'),6:('Chase Oliver','Libertarian')}
def cpn(p):  # clean_party_names (AHQ ~L955)
    if p is None or p=='' : return None
    if p=='Democrat': return 'Democrat'
    if p=='Republican': return 'Republican'
    if p=='Democratic-Republican': return 'Other'
    if 'Democratic' in p: return 'Democrat'
    return 'Other'
sets=[]; shares=[]; resp=[]
for off,it in ITEMS.items():
    v=it['var']
    for state,g in post.groupby('STATE'):
        if it['slots']:
            names=[tuple(S_(n).loc[g.index]) for n,_ in it['slots']]
            parties=[tuple(S_(p).loc[g.index]) for _,p in it['slots']]
            tup=pd.Series(list(zip(*[x for pair in zip(names,parties) for x in pair])),index=g.index)
            vc=tup.value_counts()
            for t,n in vc.items():
                sets.append(dict(office=off,state=state,n_resp=n,n_variants=len(vc),**{f'slot{i+1}_name':t[2*i] for i in range(len(it['slots']))},**{f'slot{i+1}_party':t[2*i+1] for i in range(len(it['slots']))}))
            # modal set used for labels
            modal=vc.index[0]
            labels={i+1:(modal[2*i],modal[2*i+1]) for i in range(len(it['slots']))}
        else:
            labels=PRES
        code=g[v]
        sub=g[g.keep]
        w=sub.commonpostweight
        c=sub[v]
        valid=c.notna()&~c.isin(it['miss'])
        tot_w=w[valid].sum(); n_valid=int(valid.sum())
        n_any=int(code.notna().sum())
        for k in sorted(c[valid].unique()):
            k=int(k)
            if k in labels: nm,pt=labels[k]
            elif k in it['other']: nm,pt='Other',''
            else: nm,pt=f'code{k}',''
            sel=valid&(c==k)
            shares.append(dict(office=off,state=state,code=k,ces_name=nm,ces_party=pt,party_bucket=('Other' if nm=='Other' else (cpn(pt) if it['slots'] else {'Democratic':'Democrat','Republican':'Republican'}.get(pt,'Other'))),
                n=int(sel.sum()),wshare=float(w[sel].sum()/tot_w*100) if tot_w>0 else np.nan,n_valid=n_valid,n_any_answer=n_any))
        resp.append(dict(office=off,state=state,n_post=len(g),n_any_answer=n_any,n_valid_citizen=n_valid,
            n_codes_slot_blank=int(sum(((code==k)&(S_(it['slots'][k-1][0]).loc[g.index].isin(['','__NA__','-1']))).sum() for k in range(1,len(it['slots'])+1)) if it['slots'] else 0)))
pd.DataFrame(sets).to_csv(f'{OUT}/ces_namesets_post.csv',index=False)
pd.DataFrame(shares).to_csv(f'{OUT}/ces_item_shares.csv',index=False)
pd.DataFrame(resp).to_csv(f'{OUT}/ces_item_response_counts.csv',index=False)

# pre vs post name sets (Senate, Gov) among post respondents
pp=[]
for off,pairs in {'US Senate':[('SenCand1Name','SenCand1Name_post'),('SenCand2Name','SenCand2Name_post'),('SenCand3Name','SenCand3Name_post'),('SenCand1Party','SenCand1Party_post'),('SenCand2Party','SenCand2Party_post'),('SenCand3Party','SenCand3Party_post')],
                  'US Senate 2nd race':[('SenCand1Name2','SenCand1Name2_post'),('SenCand2Name2','SenCand2Name2_post')],
                  'Governor':[('GovCand1Name','GovCand1Name_post'),('GovCand2Name','GovCand2Name_post'),('GovCand3Name','GovCand3Name_post'),('GovCand1Party','GovCand1Party_post'),('GovCand2Party','GovCand2Party_post'),('GovCand3Party','GovCand3Party_post')]}.items():
    for a,b in pairs:
        A=S_(a).replace({'__NA__':''}); B=S_(b).replace({'__NA__':''})
        d=post[A!=B]
        for (stt,av,bv),n in pd.DataFrame({'s':d.STATE,'a':A[d.index],'b':B[d.index]}).value_counts().items():
            pp.append(dict(office=off,pre_var=a,post_var=b,state_post=stt,pre=av,post=bv,n=n,
                state_pre=None))
ppd=pd.DataFrame(pp); ppd.to_csv(f'{OUT}/pre_post_name_diffs.csv',index=False)
print(ppd.groupby(['office','pre_var']).n.sum())
# party strings (B7)
cols=[c for c in df.columns if re.match(r'(Sen|Gov|Att|Sec)Cand\dParty',c)]
rows=[]
for c in cols:
    s=df[c].astype(object).fillna('<null>')
    for val,n in s.value_counts().items():
        rows.append(dict(var=c,value=repr(val),n_all=n,n_post=int((post[c].astype(object).fillna('<null>')==val).sum()),bucket=cpn(val) if val not in ('','<null>','-1','__NA__') else 'NA/blank'))
pd.DataFrame(rows).to_csv(f'{OUT}/party_strings.csv',index=False)
