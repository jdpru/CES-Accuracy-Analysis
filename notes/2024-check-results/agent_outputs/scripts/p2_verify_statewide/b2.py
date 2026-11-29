import sys,json,pandas as pd
S=sys.argv[1]
d=pd.read_parquet(f'{S}/out/ces24.parquet', columns=['tookpost','inputstate_post','immstat','commonpostweight','CC24_410','CC24_411','CC24_413','CC24_414a'])
p=d[(d.tookpost==2)&(d.immstat!=2)]
def ces(st,item,valid,dr):
    q=p[(p.inputstate_post==st)&p[item].isin(valid)]
    w=q.commonpostweight
    return round(100*w[~q[item].isin(dr)].sum()/w.sum(),2), len(q)
print('UT AG', ces(49,'CC24_414a',[1,2,3,4],[1,2]))
print('WV Gov', ces(54,'CC24_413',[1,2,3,4],[1,2]))
print('VT AG', ces(50,'CC24_414a',[1,2,3,4],[1,2]))
print('AK Pres', ces(2,'CC24_410',[1,2,3,4,5,6,8],[1,2]))
print('RI Pres', ces(44,'CC24_410',[1,2,3,4,5,6,8],[1,2]))
print('NY Sen', ces(36,'CC24_411',[1,2,3,5],[1,2]))
m=pd.read_csv(f'{S}/raw/2024_returns/federal/US_president_state_medsl.csv', low_memory=False); m=m[m.year==2024]
bad=m.candidate.astype(str).str.upper().isin(['UNDERVOTES','OVERVOTES','VOID','SPOILED','BLANK','BLANK VOTES'])
for st in ['AK','RI']:
    x=m[(m.state_po==st)&~bad]
    dr=x[x.party_simplified.isin(['DEMOCRAT','REPUBLICAN'])].candidatevotes.sum()
    print(st,'returns nonDR', round(100*(1-dr/x.candidatevotes.sum()),2), x.candidate.tolist()[:12])
# returns UT AG, VT AG, WV gov
print('UT AG ret', round(100*(103831+55932+50053)/1449495,2))
print('VT AG ret', round(100*(17159+490)/(200711+128798+17159+490),2))
print('WV gov ret', round(100*(21228+16828+9596+10)/740938,2))
