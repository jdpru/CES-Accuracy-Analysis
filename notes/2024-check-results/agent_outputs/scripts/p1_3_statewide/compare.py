"""Match CES statewide candidate lists to 2024 returns: B1-B6, D1, D4 tables."""
import sys, re, pandas as pd, numpy as np
S=sys.argv[1]; OUT=f'{S}/out/p1_3_statewide'
R=pd.read_csv(f'{OUT}/returns_statewide_2024.csv')
SH=pd.read_csv(f'{OUT}/ces_item_shares.csv',keep_default_na=False)
NS=pd.read_csv(f'{OUT}/ces_namesets_post.csv',keep_default_na=False)
RC=pd.read_csv(f'{OUT}/ces_item_response_counts.csv')
def jaro(s1,s2):
    if s1==s2: return 1.0
    l1,l2=len(s1),len(s2)
    if l1==0 or l2==0: return 0.0
    md=max(l1,l2)//2-1
    if md<0: md=0
    m1=[False]*l1; m2=[False]*l2; m=0
    for i,c in enumerate(s1):
        lo=max(0,i-md); hi=min(i+md+1,l2)
        for j in range(lo,hi):
            if not m2[j] and s2[j]==c: m1[i]=m2[j]=True; m+=1; break
    if m==0: return 0.0
    t=0; k=0
    for i in range(l1):
        if m1[i]:
            while not m2[k]: k+=1
            if s1[i]!=s2[k]: t+=1
            k+=1
    t/=2
    return (m/l1+m/l2+(m-t)/m)/3
def jd(a,b): return 1-jaro(a.lower(),b.lower())
SUF={'JR','JR.','SR','SR.','II','III','IV'}
def lastname(n):
    toks=[t for t in re.split(r'\s+',n.strip()) if t.strip(',').upper() not in SUF]
    return toks[-1].strip(',') if toks else ''
def bucket(ps): return {'DEM':'Democrat','REP':'Republican'}.get(ps,'Other')
OFF_R={'US Senate':'US Senate','Governor':'Governor','Attorney General':'Attorney General','Secretary of State':'Secretary of State','President':'President'}
match_rows=[]; contest_rows=[]
PRES_NAMES=[('Kamala Harris','Democratic'),('Donald Trump','Republican'),('Robert F. Kennedy, Jr.','Independent'),('Jill Stein','Green'),('Cornel West','Independent'),('Chase Oliver','Libertarian')]
for off in ['President','US Senate','Governor','Attorney General','Secretary of State']:
    states=sorted(set(R[R.office==off].state)|set(SH[SH.office==off].state)|set(NS[(NS.office==off)].state))
    for st in states:
        rr=R[(R.office==off)&(R.state==st)].sort_values('votes',ascending=False)
        if off=='President': ces=PRES_NAMES
        else:
            ns=NS[(NS.office==off)&(NS.state==st)].sort_values('n_resp',ascending=False)
            ces=[]
            if len(ns):
                top=ns.iloc[0]
                for i in (1,2,3):
                    nm=top.get(f'slot{i}_name',''); pt=top.get(f'slot{i}_party','')
                    if nm not in ('','__NA__','-1'): ces.append((nm,pt))
        sh=SH[(SH.office==off)&(SH.state==st)]
        rc=RC[(RC.office==off)&(RC.state==st)]
        n_any=int(rc.n_any_answer.iloc[0]) if len(rc) else 0
        contest_rows.append(dict(office=off,state=st,returns_up=len(rr)>0,ces_listed=len(ces),n_any_answer=n_any,
            ces_names='; '.join(f'{a} ({b})' for a,b in ces),
            returns_top='; '.join(f"{c} [{p}] {v:.2f}%" for c,p,v in zip(rr.candidate.head(4),rr.party_simplified.head(4),rr.pct.head(4)))))
        if not len(rr) or not ces: continue
        used=set()
        for slot,(nm,pt) in enumerate(ces,1):
            cb={'Democratic':'Democrat','Republican':'Republican'}.get(pt,'Other') if off=='President' else ('Democrat' if 'Democratic' in pt else ('Republican' if pt=='Republican' else 'Other'))
            exact=rr[rr.candidate.str.lower()==nm.lower()]
            lnp=lastname(nm).upper()
            lnrows=rr[rr.candidate.str.upper().str.contains(r'\b'+lnp+r'\b',regex=True)] if off=='President' else rr.iloc[0:0]
            if len(exact):
                b=exact.iloc[0]; d=0.0; how='exact'
            elif len(lnrows):
                b=lnrows.sort_values('votes',ascending=False).iloc[0]; d=jd(nm,str(b.candidate)); how='lastname'
            else:
                pool=rr
                if off!='President' and cb in ('Democrat','Republican'):
                    pp=rr[rr.party_simplified.map(bucket)==cb]
                    if len(pp): pool=pp
                dd=pool.candidate.map(lambda x: jd(nm,str(x)))
                b=pool.loc[dd.idxmin()]; d=float(dd.min()); how='jaro'
            ln=lastname(nm)
            ln_ok=ln.upper() in str(b.candidate).upper()
            s_=sh[sh.code==slot]
            match_rows.append(dict(office=off,state=st,slot=slot,ces_name=nm,ces_party=pt,ces_bucket=cb,returns_candidate=b.candidate,returns_raw=b.cand_raw,returns_party_detailed=b.party_detailed,returns_party=b.party_simplified,
                returns_pct=round(b.pct,3),returns_writein=b.writein,cand_num=b.cand_num,how=how,jaro_dist=round(d,4),lastname=ln,lastname_in_returns=ln_ok,
                n_choose=int(s_.n.sum()) if len(s_) else 0,wshare=round(float(s_.wshare.sum()),3) if len(s_) else 0.0,src=b.src))
pd.DataFrame(match_rows).to_csv(f'{OUT}/ces_returns_matches.csv',index=False)
pd.DataFrame(contest_rows).to_csv(f'{OUT}/contest_coverage.csv',index=False)
