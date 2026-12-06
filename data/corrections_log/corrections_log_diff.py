"""Cell-level diff of one benchmark input file between two commits.

Usage (from any folder; the repository is found from this script's location):
    python data/corrections_log/corrections_log_diff.py <file> <commit> <parent> [out_dir]

<file> is the path from the repository root, e.g. "data/misc./skip_conditions_final.xlsx".
<commit> may be WORKTREE to compare the uncommitted file with <parent>.
Writes <out_dir>/<commit>__<file name>.csv (out_dir defaults to the current folder).
The rows are then given date, commit message, state, year and basis and appended to
benchmark_corrections_log.csv (see README.md in this folder).
"""
import pandas as pd, subprocess, os, io, sys, numpy as np
OUT_DIR=os.path.abspath(sys.argv[4]) if len(sys.argv)>4 else os.getcwd()
REPO=subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True,
                    cwd=os.path.dirname(os.path.abspath(__file__)),check=True).stdout.strip()
os.chdir(REPO)
MIT=[['year','state','office','district','stage','special','candidate','party_detailed'],['year','state','office','district','stage','special','candidate'],['year','state','office','district','stage','special','candidatevotes']]
SLEG=[['state','election_date','office_district','candidate','party_original'],['state','election_date','office_district','candidate'],['state','office','district','candidate','votes'],['state','election_date','office','district','candidate'],['state','election_date','office_district','votes']]
FILES={
 "data/Benchmarks/Election Returns/State_Legislative_and_Constitutional_Offices_2006_2023.xlsx":SLEG,
 "data/Benchmarks/Election Returns/State_Legislative_and_Constitutional_Offices_2024.xlsx":SLEG,
 "data/Benchmarks/Election Returns/Governor_Returns_2024.xlsx":MIT,
 "data/Benchmarks/Election Returns/President_Returns_2024.xlsx":MIT,
 "data/Benchmarks/Election Returns/US_House_Returns_2024.xlsx":MIT,
 "data/Benchmarks/Election Returns/US_Senate_Returns_2024.xlsx":MIT,
 "data/misc./ces_ballot_list_errors.csv":[['year','state','office','district','winner'],['year','state','office','district']],
 "data/Benchmarks/Election Returns/Governor_Returns_2006_2022.xlsx":MIT,
 "data/Benchmarks/Election Returns/President_Returns_2008_2020.xlsx":MIT,
 "data/Benchmarks/Election Returns/US_House_Returns_2006_2022.xlsx":MIT,
 "data/Benchmarks/Election Returns/US_Senate_Returns_2006_2022.xlsx":MIT,
 "data/misc./CES_Reported_Errors.xlsx":[['Year','Race']],
 "data/misc./skip_conditions_final.xlsx":[['State','Year','Race','Skip?'],['State','Year','Race']],
 "data/misc./cross_nominee_party.xlsx":[['state','year','candidate','assigned_party'],['state','year','candidate']],
 "data/misc./mixed_in_special_election_candidates.xlsx":[['state','year','office_district','candidate','votes'],['state','year','office_district','candidate']],
}
def norm(v):
    if isinstance(v,(bool,np.bool_)): return '1' if v else '0'
    if v is None or (isinstance(v,float) and np.isnan(v)): return ''
    if isinstance(v,(float,np.floating)) and float(v).is_integer(): return str(int(v))
    if isinstance(v,pd.Timestamp): return v.strftime('%Y-%m-%d')
    return str(v).strip()
def load(f,rev):
    if rev=='WORKTREE': b=open(f,'rb').read()
    else:
        r=subprocess.run(['git','show',f'{rev}:{f}'],capture_output=True)
        if r.returncode: return None
        b=r.stdout
    if f.endswith('.csv'): d=pd.read_csv(io.BytesIO(b),dtype=str,keep_default_na=False)
    else:
        x=pd.read_excel(io.BytesIO(b),sheet_name=None); d=pd.concat(x.values(),ignore_index=True) if len(x)>1 else list(x.values())[0]
    return d.apply(lambda c:c.map(norm)) if hasattr(d,'map') else d.applymap(norm)
def diff(o,n,keysets):
    cols=[c for c in n.columns if c in o.columns]
    oi=set(range(len(o))); ni=set(range(len(n))); pairs=[]
    # exact-row pass
    for ks in [cols]+keysets:
        ks=[k for k in ks if k in o.columns and k in n.columns]
        if not oi or not ni: break
        O=o.loc[sorted(oi),ks].copy(); N=n.loc[sorted(ni),ks].copy()
        O['_k']=O.groupby(ks).cumcount(); N['_k']=N.groupby(ks).cumcount()
        m=O.reset_index().merge(N.reset_index(),on=ks+['_k'],suffixes=('_o','_n'))
        for a,b in zip(m.index_o,m.index_n): pairs.append((a,b)); oi.discard(a); ni.discard(b)
    out=[]
    for a,b in pairs:
        for c in cols:
            if o.at[a,c]!=n.at[b,c]: out.append(('changed',a,b,c,o.at[a,c],n.at[b,c]))
    for a in sorted(oi): out.append(('row deleted',a,None,'','',''))
    for b in sorted(ni): out.append(('row added',None,b,'','',''))
    return out
def desc(r):
    keys=['state','State','year','Year','election_date','office','Race','office_district','district','candidate','party_original','party_detailed','votes','candidatevotes']
    return '; '.join(f"{k}={r[k]}" for k in keys if k in r and r[k]!='')
def src(r):
    for k in ['source_url','source','notes','Reason']:
        if k in r and r[k]: return r[k]
    return ''
if len(sys.argv)<4: sys.exit(__doc__)
f=sys.argv[1]; rev=sys.argv[2]; parent=sys.argv[3]
if f not in FILES: sys.exit(f'{f} is not in FILES; add its row-matching keys first.')
o=load(f,parent); n=load(f,rev)
rows=[]
if o is None: rows.append(dict(file=f,change='file added',row=''))
else:
    for t,a,b,c,ov,nv in diff(o,n,FILES[f]):
        r=n.loc[b] if b is not None else o.loc[a]
        rows.append(dict(file=f,change=t,row=desc(r),column=c,old_value=ov,new_value=nv,old_row_full=' | '.join(o.loc[a]) if (t=='row deleted') else '',new_row_full=' | '.join(n.loc[b]) if t=='row added' else '',source_or_note=src(r)))
out=pd.DataFrame(rows); out.insert(0,'rev',rev)
out.to_csv(os.path.join(OUT_DIR,f"{rev}__{os.path.basename(f)}.csv"),index=False); print(rev,os.path.basename(f),len(out))
