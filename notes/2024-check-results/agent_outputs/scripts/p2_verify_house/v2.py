"""C1, B4, D1 checks. usage: v2.py <ces24.parquet> <medsl.tab> <d1_nonexact_review.csv>"""
import sys, os, re, unicodedata, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from load import load
import pandas as pd, numpy as np
pd.set_option('display.width', 250); pd.set_option('display.max_rows', 500); pd.set_option('display.max_colwidth', 120)

def jaro(a, b):
    if a == b: return 0.0
    la, lb = len(a), len(b)
    if la == 0 or lb == 0: return 1.0
    win = max(0, max(la, lb) // 2 - 1)
    ma = [False]*la; mb = [False]*lb; m = 0
    for i in range(la):
        lo, hi = max(0, i-win), min(lb, i+win+1)
        for j in range(lo, hi):
            if not mb[j] and a[i] == b[j]:
                ma[i] = mb[j] = True; m += 1; break
    if m == 0: return 1.0
    t = 0; k = 0
    for i in range(la):
        if ma[i]:
            while not mb[k]: k += 1
            if a[i] != b[k]: t += 1
            k += 1
    t /= 2
    return 1 - (m/la + m/lb + (m-t)/m)/3
print('martha/marhta', round(jaro('martha','marhta'),4), 'dixon/dicksonx', round(jaro('dixon','dicksonx'),4))

ces_p, ret_p, d1_p = sys.argv[1:4]
FIPS = {}
r = load(ret_p)
for _, x in r.drop_duplicates('state_fips').iterrows(): FIPS[int(x.state_fips)] = x.state
r['cd'] = r.district.astype(int).clip(lower=1)
cols = ['caseid','tookpost','immstat','commonpostweight','inputstate_post','cdid118_post','cdid119_post','CC24_412']+[f'HouseCand{i}{k}_post' for i in range(1,6) for k in ['Name','Party']]
c = pd.read_parquet(ces_p, columns=cols)
c = c[(c.tookpost==2)&(c.immstat!=2)].copy()
c['state'] = c.inputstate_post.map(lambda v: FIPS.get(int(v)) if pd.notna(v) else None)
c['cd'] = c.cdid119_post.clip(lower=1)
diff = c[c.cdid118_post != c.cdid119_post]
print('118!=119 by state:', diff.groupby('state').size().to_dict())
def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii','ignore').decode().lower()
    s = re.sub(r'\\"|"[^"]*"', ' ', s)
    s = re.sub(r'[^a-z ]', ' ', s)
    return [t for t in s.split() if t not in {'jr','sr','ii','iii','iv'} and len(t)>1]
def last(s):
    t = norm(s); return t[-1] if t else ''
# CES names per district
names = {}
for (st, cd), g in c.groupby(['state','cd']):
    ns = set()
    for i in range(1,6):
        ns |= set(x for x in g[f'HouseCand{i}Name_post'].dropna() if x.strip() not in ('','-1','__NA__'))
    names[(st,int(cd))] = ns
persons = r[~r.candidate.isin(['BLANK','BLANKS','BLANK VOTES','VOID','OVER VOTES','UNDER VOTES','EXHAUSTED BALLOTS','WRITEIN','SCATTERING','ALL OTHERS','OTHER WRITE-INS','MISCELLANEOUS','WORKING FAMILIES','INDEPENDENT','CONSERVATIVE'])]
agg = persons.groupby(['state','cd','candidate']).v.sum().reset_index()
tot = r.groupby(['state','cd']).v.sum()
agg['share'] = agg.apply(lambda x: x.v/tot[(x.state,x.cd)], axis=1)
def check(st, cd, verbose=False):
    ces = names.get((st,cd), set())
    ret = agg[(agg.state==st)&(agg.cd==cd)].sort_values('v', ascending=False)
    rtoks = [set(norm(x)) for x in ret.candidate]
    unmatched = [n for n in ces if not any(last(n) in t for t in rtoks)]
    winner = ret.candidate.iloc[0]
    win_off = any(last(winner) in set(norm(n)) for n in ces)
    # does any CES name match a candidate elsewhere in the state better?
    if verbose:
        print(st, cd, 'CES:', sorted(ces), '| returns:', [(a, round(b,3)) for a,b in zip(ret.candidate, ret.share)], '| unmatched CES:', unmatched, '| winner offered:', win_off)
    return unmatched, win_off
random.seed(7)
keys = sorted(k for k in names)
samp = random.sample(keys, 5)
print('\nC1 random 5'); [check(*k, verbose=True) for k in samp]
print('\nC1 NC + AL')
for k in keys:
    if k[0] in ('NORTH CAROLINA','ALABAMA'): check(*k, verbose=True)
# all-district summary
bad = []; nowin = []
for k in sorted(set(zip(agg.state, agg.cd))):
    u, w = check(*k)
    if u: bad.append((k,u))
    if not w: nowin.append(k)
print('\nall districts: n=', len(set(zip(agg.state, agg.cd))), 'with CES:', len(names), 'districts with unmatched CES names (last token):', bad)
print('winner not offered (last-token test):', nowin)
# respondents whose names set differs from district modal
odd = 0
for (st, cd), g in c.groupby(['state','cd']):
    sets = g[[f'HouseCand{i}Name_post' for i in range(1,6)]].fillna('').apply(lambda r: tuple(sorted(x for x in r if x.strip() not in ('','-1','__NA__'))), axis=1)
    vc = sets.value_counts()
    if len(vc) > 1: print('mixed name sets', st, cd, vc.to_dict()); odd += 1
for k in [('TEXAS',18),('WISCONSIN',8),('NEVADA',2),('PENNSYLVANIA',2),('VERMONT',1),('MAINE',2),('ALASKA',1)]:
    check(*k, verbose=True)
    g = c[(c.state==k[0])&(c.cd==k[1])]
    print('   parties:', {i: g[f'HouseCand{i}Party_post'].dropna().unique().tolist() for i in range(1,4)}, 'CC24_412:', g.CC24_412.value_counts().to_dict())

# ---- D1
d1 = pd.read_csv(d1_p)
d1['my_jaro'] = [jaro(str(a).lower(), str(b).lower()) for a, b in zip(d1.ret_candidate, d1.jaro_match)]
# recompute best match within pool
def best(row):
    pool = str(row.pool_values).split('|')
    sc = [jaro(row.ret_candidate.lower(), p.lower()) for p in pool]
    return pool[int(np.argmin(sc))], min(sc)
d1[['my_best_all','my_best_all_d']] = d1.apply(lambda x: pd.Series(best(x)), axis=1)
d1['absdiff'] = (d1.my_jaro - d1.jaro_dist).abs()
print('\nD1 rows', len(d1), 'max |my-their| jaro', d1.absdiff.max())
s20 = d1.sample(20, random_state=3)
print(s20[['state','cd','ret_candidate','jaro_match','jaro_dist','my_jaro','pool']].to_string())
flag = d1[(d1.jaro_dist > 0.25) | (~d1.last_token_in_returns.astype(bool))]
flag = flag.copy(); flag['ret_rank'] = flag.ret_rank
print('\nflagged', len(flag))
print(flag[['state','cd','ret_candidate','ret_party','ret_share','ret_rank','jaro_match','jaro_dist','pool','normalized_match','last_token_in_returns','agrees']].to_string())
d1.to_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'd1_recomputed.csv'), index=False)
