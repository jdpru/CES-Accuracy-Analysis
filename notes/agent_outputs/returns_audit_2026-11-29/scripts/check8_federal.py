"""Check 8: federal files - duplicates within contest, non-vote rows, write-in duplication, sums vs totalvotes."""
import sys; sys.path.insert(0,'/home/claude/audit_dupes/scripts')
from common import *
NV=re.compile(r"\bblank\b|under ?votes?|over ?votes?|spoil|\bvoid\b|none of th|over/under|exhaust|reject|^total|total votes|ballots cast|times (counted|cast)|registered|turnout|precinct|invalid|\bnull\b|^empty|no candidate|no vote|^nota$|scatter|write|^others?$|miscellaneous|w/i",re.I)
res=[]
for k in ['house','senate','gov','pres','house24','senate24','gov24','pres24']:
    d=load(k).copy(); d['cand']=d.candidate.astype(str); d['nn']=d.cand.map(normname)
    d['dist']=d.district.astype(str)
    ckey=['year','state','dist','stage','special'] if 'stage' in d else ['year','state','dist']
    d['po']=d.party_detailed.astype(str)
    # exact dups
    ex=d[d.duplicated(ckey+['cand','po','candidatevotes'],keep=False)]
    # same candidate same party twice in a contest
    sp=d[d.duplicated(ckey+['nn','po'],keep=False)&(d.nn!='')]
    # identical votes for two different lines of same candidate (fusion with identical votes)
    fi=d[d.duplicated(ckey+['nn','candidatevotes'],keep=False)&(d.nn!='')&~d.index.isin(ex.index)]
    nv=d[d.cand.str.contains(NV)|d.po.str.contains(NV)]
    # generic write-in alongside named write-ins in same contest
    wi=d[d.writein.eq(True)] if 'writein' in d else d.iloc[0:0]
    gen=d[d.cand.str.fullmatch(r'(?i)\s*(write[- ]?ins?|scattering|all others|others?|miscellaneous|w/i|write-in votes|blank)\s*\.?')]
    gc=set(map(tuple,gen[ckey].values))
    namedwi=wi[~wi.index.isin(gen.index)]
    nwc=namedwi[[tuple(x) in gc for x in namedwi[ckey].values]]
    # contest sum vs totalvotes
    g=d.groupby(ckey,dropna=False).agg(s=('candidatevotes','sum'),t=('totalvotes','max'),tn=('totalvotes','nunique'),n=('cand','count')).reset_index()
    over=g[(g.s>g.t*1.001)&(g.t>0)]
    under=g[(g.s<g.t*0.97)&(g.t>0)]
    # a row equal to sum of the rest in contest
    d['cs']=d.groupby(ckey,dropna=False).candidatevotes.transform('sum'); d['cn']=d.groupby(ckey,dropna=False).candidatevotes.transform('count')
    agg=d[(d.cn>=3)&(d.candidatevotes>0)&np.isclose(d.candidatevotes*2,d.cs)]
    # same candidate identical votes in two different contests/years
    x=d[d.candidatevotes>=100]
    cc=x[x.duplicated(['state','nn','candidatevotes'],keep=False)&~x.duplicated(ckey+['nn','candidatevotes'],keep=False)]
    for nm,df in [('exact_dup',ex),('same_cand_same_party',sp),('fusion_identical_votes',fi),('nonvote_or_generic_wi',nv),('named_wi_with_generic',nwc),('row_eq_sum_rest',agg),('same_cand_votes_diff_contest',cc)]:
        df.to_csv(f'/home/claude/audit_dupes/out/fed_{k}_{nm}.csv',index=False); res.append((k,nm,len(df)))
    over.to_csv(f'/home/claude/audit_dupes/out/fed_{k}_sum_gt_total.csv',index=False); res.append((k,'sum_gt_totalvotes',len(over)))
    under.to_csv(f'/home/claude/audit_dupes/out/fed_{k}_sum_lt_total97.csv',index=False); res.append((k,'sum_lt_97pct_totalvotes',len(under)))
r=pd.DataFrame(res,columns=['file','check','hits']); r.to_csv('/home/claude/audit_dupes/out/fed_summary.csv',index=False)
print(r.pivot(index='check',columns='file',values='hits').to_string())
