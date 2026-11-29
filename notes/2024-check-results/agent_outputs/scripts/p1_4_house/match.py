"""Build the district-level CES <-> returns match tables for House 2024.
Usage: python -I match.py <ces24.parquet> <medsl_house.tab> <outdir>
Writes: ces_districts.csv, returns_agg.csv, name_matches.csv, returns_cov.csv, d1_jaro.csv"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pandas as pd, numpy as np
from common import *

ces_p, ret_p, out = sys.argv[1:4]
d = load_ces(ces_p)
s = analysis_sample(d)
r = load_returns(ret_p)
agg = aggregate_returns(r)
agg.to_csv(os.path.join(out, 'returns_agg.csv'), index=False)
persons = agg[agg.kind == 'person'].copy()

# ---------------- CES district lists ----------------
rows = []
for (st, cd), g in s.groupby(['state', 'cd']):
    w = g.commonpostweight
    v = g.CC24_412
    valid = v.isin([1, 2, 3, 4, 5, 10])
    for i in range(1, 6):
        names = g[f'HouseCand{i}Name_post'].dropna()
        parties = g[f'HouseCand{i}Party_post']
        filled = g[f'HouseCand{i}Name_post'].notna()
        if not filled.any():
            continue
        vc = names.value_counts()
        name = vc.index[0]
        pv = g.loc[filled, f'HouseCand{i}Party_post'].fillna('<blank>').value_counts()
        chosen = (v == i)
        rows.append(dict(state=st, cd=cd, slot=i, ces_name=name, n_name_variants=len(vc),
                         ces_party=pv.index[0], party_variants='|'.join(f'{k}:{n}' for k, n in pv.items()),
                         n_party_blank=int((filled & parties.isna()).sum()),
                         n_filled=int(filled.sum()), n_resp=len(g),
                         n_chose=int(chosen.sum()), w_share=float(w[chosen].sum() / w[valid].sum()) if valid.any() else np.nan,
                         pre_name=g[f'HouseCand{i}Name'].dropna().value_counts().index[0] if g[f'HouseCand{i}Name'].notna().any() else None))
ces = pd.DataFrame(rows)
# district summary
ds = []
for (st, cd), g in s.groupby(['state', 'cd']):
    w = g.commonpostweight; v = g.CC24_412
    valid = v.isin([1, 2, 3, 4, 5, 10])
    shares = {k: float(w[v == k].sum() / w[valid].sum()) if valid.any() else np.nan for k in [1, 2, 3, 4, 5, 10]}
    counts = {k: int((v == k).sum()) for k in [1, 2, 3, 4, 5, 10, 11, 13]}
    ds.append(dict(state=st, cd=cd, n_resp=len(g), n_valid=int(valid.sum()), n_na=int(v.isna().sum()),
                   **{f'n_{k}': c for k, c in counts.items()}, **{f'w_{k}': x for k, x in shares.items()}))
ds = pd.DataFrame(ds)
ds.to_csv(os.path.join(out, 'ces_district_summary.csv'), index=False)

# ---------------- matching ----------------
def match_in(name, pool):
    """pool: DataFrame of returns persons (one district). Returns (candidate, method) or (None, None)."""
    low = name.lower()
    for c in pool.candidate:
        if c.lower() == low:
            return c, 'exact'
    nk = norm_key(name)
    for c in pool.candidate:
        if norm_key(c) == nk:
            return c, 'normalized'
    lt, ft = last_token(name), first_token(name)
    toks = set(norm_tokens(name))
    cands = []
    for c in pool.candidate:
        ct = norm_tokens(c)
        if not ct:
            continue
        if lt in ct and (ft in ct or any(t[0] == ft[0] for t in ct[:-1])):
            cands.append((c, 'last+first'))
    if len(cands) == 1:
        return cands[0]
    lastonly = [c for c in pool.candidate if lt and lt in norm_tokens(c)]
    if len(lastonly) == 1:
        return lastonly[0], 'last-only'
    sub = [c for c in pool.candidate if toks and (toks <= set(norm_tokens(c)) or set(norm_tokens(c)) <= toks)]
    if len(sub) == 1:
        return sub[0], 'token-subset'
    # spelling variant of the last name, same first name / initial
    fz = []
    for c in pool.candidate:
        ct = norm_tokens(c)
        if not ct or not lt:
            continue
        if any(jw_dist(lt, t) <= 0.15 for t in ct) and (ft in ct or any(t[0] == ft[0] for t in ct)):
            fz.append(c)
    if len(fz) == 1:
        return fz[0], 'fuzzy-last'
    return None, None

pers_by = {k: g for k, g in persons.groupby(['state', 'cd'])}
mrows = []
for _, x in ces.iterrows():
    pool = pers_by.get((x.state, x.cd), persons.iloc[0:0])
    c, how = match_in(x.ces_name, pool)
    rec = x.to_dict()
    rec.update(ret_candidate=c, method=how)
    if c is not None:
        pr = pool[pool.candidate == c].iloc[0]
        rec.update(ret_party=pr.party, ret_ps=pr.party_simplified, ret_votes=pr.votes, ret_share=pr.share,
                   ret_rank=pr['rank'], ret_rows=pr.rows)
    else:
        # search everywhere else
        elsewhere = []
        for (st2, cd2), p2 in pers_by.items():
            if (st2, cd2) == (x.state, x.cd):
                continue
            c2, how2 = match_in(x.ces_name, p2)
            if c2 is not None and how2 in ('exact', 'normalized', 'last+first'):
                pr = p2[p2.candidate == c2].iloc[0]
                elsewhere.append(f'{st2}-{cd2}:{c2}({how2},{pr.party},share={pr.share:.3f},rows={pr.rows})')
        rec.update(elsewhere='; '.join(elsewhere))
    mrows.append(rec)
m = pd.DataFrame(mrows)
m.to_csv(os.path.join(out, 'name_matches.csv'), index=False)

# returns coverage: which returns persons are offered
cov = []
for (st, cd), p in pers_by.items():
    offered = set(m[(m.state == st) & (m.cd == cd)].ret_candidate.dropna())
    in_ces = ((ds.state == st) & (ds.cd == cd)).any()
    for _, pr in p.iterrows():
        cov.append(dict(state=st, cd=cd, candidate=pr.candidate, party=pr.party, ps=pr.party_simplified,
                        votes=pr.votes, total=pr.total, share=pr.share, rank=pr['rank'], rows=pr.rows,
                        writein=pr.writein, offered=pr.candidate in offered, ces_district=in_ces))
cov = pd.DataFrame(cov)
cov.to_csv(os.path.join(out, 'returns_cov.csv'), index=False)

# ---------------- D1: replicate match_candidate_fuzzy for every returns person >=5% ----------------
CODE_PARTY = {}
drows = []
for (st, cd), g in s.groupby(['state', 'cd']):
    p = pers_by.get((st, cd))
    if p is None:
        continue
    # HOUSE_CANDIDATE_rc: the chosen slot's name (Other -> 'Other'); party col: chosen slot's party
    chosen_names, chosen_party = [], []
    for _, row in g.iterrows():
        v = row.CC24_412
        if v in (1, 2, 3, 4, 5):
            chosen_names.append(row[f'HouseCand{int(v)}Name_post'])
            chosen_party.append(clean_party_names(row[f'HouseCand{int(v)}Party_post']))
        elif v == 10:
            chosen_names.append('Other'); chosen_party.append('Other')
    ch = pd.DataFrame(dict(n=chosen_names, p=chosen_party)).dropna(subset=['n'])
    ces_vals = list(dict.fromkeys(ch.n))
    offered = m[(m.state == st) & (m.cd == cd)]
    for _, pr in p[p.share >= 0.05].iterrows():
        true = pr.candidate
        target = {'DEM': 'Democrat', 'REP': 'Republican'}.get(pr.party_simplified)
        exact = [c for c in ces_vals if c.lower() == true.lower()]
        if exact:
            mc, sc, poolkind = exact[0], 0.0, 'exact'
        else:
            pool = ces_vals
            poolkind = 'all'
            if target:
                sp = list(dict.fromkeys(ch[ch.p == target].n))
                if sp:
                    pool = [c for c in ces_vals if c in sp]; poolkind = 'party'
            if not pool:
                mc, sc = None, np.nan
            else:
                scores = [jw_dist(true.lower(), c.lower()) for c in pool]
                k = int(np.argmin(scores)); mc, sc = pool[k], scores[k]
        # what our normalized matcher says the CES name for this returns candidate is
        ours = offered[offered.ret_candidate == true].ces_name.tolist()
        ours = ours[0] if ours else None
        lt_ok = (mc is not None and mc != 'Other' and last_token(mc) in norm_tokens(true))
        drows.append(dict(state=st, cd=cd, ret_candidate=true, ret_party=pr.party, ret_share=pr.share,
                          ret_rank=pr['rank'], jaro_match=mc, jaro_dist=sc, pool=poolkind,
                          pool_values='|'.join(ces_vals), normalized_match=ours,
                          last_token_in_returns=lt_ok, agrees=(mc == ours)))
d1 = pd.DataFrame(drows)
d1.to_csv(os.path.join(out, 'd1_jaro.csv'), index=False)
print('ces slots', len(ces), 'districts', ces.groupby(['state', 'cd']).ngroups)
print(m.method.value_counts(dropna=False))
print('unmatched:', m.ret_candidate.isna().sum())
print(d1.pool.value_counts(), (d1.jaro_dist > 0).sum(), 'non-exact; disagree', (~d1.agrees).sum())
