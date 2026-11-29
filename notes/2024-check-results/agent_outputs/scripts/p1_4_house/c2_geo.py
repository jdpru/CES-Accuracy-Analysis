"""C2 (CD encoding) and C1 part 1 (cdid118 vs cdid119) for House 2024.
Usage: python -I c2_geo.py <ces24.parquet> <medsl_house.tab> <outdir>"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pandas as pd, numpy as np
from common import *

ces_p, ret_p, out = sys.argv[1:4]
d = load_ces(ces_p)
r = load_returns(ret_p)
hits = []
def hit(**k):
    base = dict(check_id='', year=2024, state='', office='US House', district='', candidates='',
                evidence='', severity='fyi', rule_applied='', decision_needed='', proposed_action='')
    base.update(k); hits.append(base)

lines = []
P = lambda *a: lines.append(' '.join(str(x) for x in a))

# ---- C2 CES side
post = d[d.tookpost == 2]
P('N total', len(d), 'tookpost==2', len(post), 'tookpost==1', (d.tookpost == 1).sum())
for var, base in [('cdid119_post', post), ('cdid118_post', post), ('cdid119', d), ('cdid118', d)]:
    stvar = 'inputstate_post' if var.endswith('_post') else 'inputstate'
    x = base[[stvar, var]].copy()
    x['state'] = x[stvar].map(FIPS)
    P(f'--- {var} (base n={len(x)}; state from {stvar}) NA={x[var].isna().sum()} '
      f'({x[var].isna().mean():.4%}); unmapped state={x.state.isna().sum()}')
    vals = x[var].dropna()
    nonint = vals[vals != np.floor(vals)]
    neg = vals[vals < 0]
    P('  non-integer', len(nonint), 'negative', len(neg), 'distinct', sorted(vals.unique().astype(int).tolist())[:3], '...', vals.max())
    if len(nonint) or len(neg):
        hit(check_id='C2', evidence=f'{var}: {len(nonint)} non-integer, {len(neg)} negative values', severity='blocker',
            rule_applied='rule 4', proposed_action='normalize_cd sets negatives to NA; check')
    for st, g in x.groupby('state'):
        v = g[var]
        na = v.isna().mean()
        dv = sorted(v.dropna().astype(int).unique().tolist())
        seats = SEATS[st]
        over = [c for c in dv if c > seats]
        atlarge_bad = seats == 1 and any(c not in (0, 1) for c in dv)
        if over or atlarge_bad or na > 0.01:
            hit(check_id='C2', state=st, district=';'.join(map(str, dv)),
                evidence=f'ces24.parquet {var}: distinct={dv}, seats={seats}, NA share={na:.2%} of n={len(v)} ({base is post and "tookpost==2" or "all"})',
                severity='blocker' if (over or atlarge_bad) else 'fyi', rule_applied='rule 4',
                proposed_action='investigate CD codes' if (over or atlarge_bad) else 'none (disclose)')
        if seats == 1:
            P(f'  at-large {st}: codes {dv}')
        missing_cds = [c for c in range(1, seats + 1) if c not in dv]
        if missing_cds and seats > 1:
            P(f'  {st}: CDs with no CES respondents ({var}): {missing_cds}')

# ---- C2 returns side
P('--- returns district codes (MEDSL, 2024 GEN)')
for st, g in r.groupby('state'):
    dv = sorted(g.district.astype(int).unique().tolist())
    seats = SEATS[st]
    exp = [0] if seats == 1 else list(range(1, seats + 1))
    if dv != exp:
        hit(check_id='C2', state=st, district=';'.join(map(str, dv)),
            evidence=f'US_house_us_district_medsl.tab 2024 GEN district codes {dv} vs expected {exp}',
            severity='blocker', rule_applied='rule 4', proposed_action='investigate returns district codes')
P('returns rows', len(r), 'states', r.state.nunique(), 'district units', r.groupby(['state', 'district']).ngroups,
  'non-integer district', (r.district != np.floor(r.district)).sum(), 'NA district', r.district.isna().sum())
P('returns at-large codes', r[r.state.map(SEATS) == 1].groupby('state').district.unique().to_dict())

# ---- C1: cdid118_post vs cdid119_post
x = post.copy(); x['state'] = x.inputstate_post.map(FIPS)
diff = x[(x.cdid118_post != x.cdid119_post) & x.cdid119_post.notna()]
P('--- cdid118_post != cdid119_post by state:', diff.state.value_counts().to_dict())
oth = diff[~diff.state.isin(['ALABAMA', 'GEORGIA', 'LOUISIANA', 'NORTH CAROLINA', 'NEW YORK'])]
if len(oth):
    for st, g in oth.groupby('state'):
        hit(check_id='C1', state=st, evidence=f'{len(g)} tookpost respondents have cdid118_post != cdid119_post outside AL/GA/LA/NC/NY; pairs {g.groupby(["cdid118_post","cdid119_post"]).size().to_dict()}',
            severity='decision', decision_needed='Why do CD codes differ in a non-redistricted state?', proposed_action='inspect')
red = diff.groupby('state').size()
for st in ['ALABAMA', 'GEORGIA', 'LOUISIANA', 'NORTH CAROLINA', 'NEW YORK']:
    n = int(red.get(st, 0)); tot = int((x.state == st).sum())
    P(f'  {st}: {n}/{tot} respondents ({n/tot:.1%}) have cdid118_post != cdid119_post')
# pre vs post (movers / geocode changes)
x['state_pre'] = x.inputstate.map(FIPS)
mv_state = x[x.inputstate != x.inputstate_post]
mv_cd = x[(x.inputstate == x.inputstate_post) & (x.cdid119 != x.cdid119_post)]
P('--- inputstate != inputstate_post:', len(mv_state), '; same state but cdid119 != cdid119_post:', len(mv_cd))
P('  pre-post state changes by post state', mv_state.state.value_counts().head(10).to_dict())
# cdid119_post missing among tookpost
P('cdid119_post NA among tookpost:', x.cdid119_post.isna().sum())
# change-flag variables
meta = json.load(open(os.path.join(os.path.dirname(ces_p), 'ces24_meta.json')))
names = [v['name'] for v in meta['vars']]
labels = {v['name']: v['label'] for v in meta['vars']}
cand = [n for n in names if any(k in (n + ' ' + str(labels[n])).lower() for k in
        ['flag', 'change', 'moved', 'redistrict', 'incorrect', 'wrong', 'cdid', 'district', 'geocod', 'lookup'])]
P('--- possible change-flag vars:', [(n, labels[n]) for n in cand])
pd.DataFrame(hits).to_csv(os.path.join(out, 'hits_c2_c1geo.csv'), index=False)
open(os.path.join(out, 'c2_geo_log.txt'), 'w').write('\n'.join(lines))
print('\n'.join(lines)); print(len(hits), 'hits')
