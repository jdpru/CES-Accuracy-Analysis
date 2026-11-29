import sys, pandas as pd, numpy as np
S=sys.argv[1]; OUT=f'{S}/out/p1_3_statewide'
R=pd.read_csv(f'{OUT}/returns_statewide_2024.csv')
SH=pd.read_csv(f'{OUT}/ces_item_shares.csv',keep_default_na=False)
M=pd.read_csv(f'{OUT}/ces_returns_matches.csv')
rows=[]
for (off,st),sh in SH[SH.office!='US Senate 2nd race'].groupby(['office','state']):
    rr=R[(R.office==off)&(R.state==st)]
    if not len(rr): continue
    mm=M[(M.office==off)&(M.state==st)]
    offered=set(mm[mm.lastname_in_returns|(mm.how=='exact')].returns_candidate)
    ces_minor=sh[sh.party_bucket=='Other'].wshare.sum()
    ces_otheropt=sh[sh.ces_name=='Other'].wshare.sum()
    ret_minor=rr[~rr.party_simplified.isin(['DEM','REP'])].pct.sum()
    ret_notoffered=rr[~rr.candidate.isin(offered)].pct.sum()
    modal=sh.sort_values('wshare',ascending=False).iloc[0]
    rows.append(dict(office=off,state=st,n_valid=int(sh.n_valid.iloc[0]),ces_nonDR=round(ces_minor,2),ret_nonDR=round(ret_minor,2),gap_nonDR=round(ces_minor-ret_minor,2),
        ces_other_option=round(ces_otheropt,2),n_other_option=int(sh[sh.ces_name=='Other'].n.sum()),ret_not_offered=round(ret_notoffered,2),gap_other_vs_notoffered=round(ces_otheropt-ret_notoffered,2),
        ces_modal=modal.ces_name,ces_modal_share=round(modal.wshare,2)))
B=pd.DataFrame(rows); B.to_csv(f'{OUT}/b2_other_share.csv',index=False)
pd.set_option('display.width',250); pd.set_option('display.max_rows',200)
print(B[(B.gap_nonDR.abs()>5)|(B.gap_other_vs_notoffered.abs()>5)|(B.ces_modal=='Other')].to_string())
print(B[B.office!='President'].to_string())
print(B[B.office=='President'].describe().to_string())
