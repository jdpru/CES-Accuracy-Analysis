"""Assemble hits.csv for House 2024 from match.py / c2_geo.py outputs.
Usage: python -I hits.py <ces24.parquet> <medsl_house.tab> <outdir>"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pandas as pd, numpy as np
from common import *

ces_p, ret_p, out = sys.argv[1:4]
RF = 'US_house_us_district_medsl.tab'
m = pd.read_csv(os.path.join(out, 'name_matches.csv'))
cov = pd.read_csv(os.path.join(out, 'returns_cov.csv'))
d1 = pd.read_csv(os.path.join(out, 'd1_jaro.csv'))
ds = pd.read_csv(os.path.join(out, 'ces_district_summary.csv'))
r = load_returns(ret_p)
d = load_ces(ces_p)
s = analysis_sample(d)
hits = []
def hit(**k):
    base = dict(check_id='', year=2024, state='', office='US House', district='', candidates='',
                evidence='', severity='fyi', rule_applied='', decision_needed='', proposed_action='')
    base.update(k); hits.append(base)
TOPTWO = {'CALIFORNIA', 'WASHINGTON', 'LOUISIANA'}
def cdlab(st, cd):
    return str(int(cd))

# ---------- previously computed C2 / C1-geo hits ----------
p = os.path.join(out, 'hits_c2_c1geo.csv')
if os.path.exists(p) and os.path.getsize(p) > 2:
    try:
        for _, x in pd.read_csv(p).iterrows():
            hits.append(x.to_dict())
    except pd.errors.EmptyDataError:
        pass

# ---------- C1: district name set vs returns; respondent-level consistency ----------
N = [f'HouseCand{i}Name_post' for i in range(1, 6)]
s['nset'] = s[N].apply(lambda row: tuple(x for x in row if x), axis=1)
for (st, cd), g in s.groupby(['state', 'cd']):
    vc = g.nset.value_counts()
    if len(vc) > 1:
        odd = g[g.nset != vc.index[0]]
        hit(check_id='C1', state=st, district=cdlab(st, cd), candidates='; '.join(vc.index[0]),
            evidence=f'{len(odd)} of {len(g)} analysis-sample respondents have a different HouseCand*Name_post set: '
                     f'{dict((" | ".join(k) or "<all blank>", int(v)) for k, v in vc.iloc[1:].items())}; caseid(s) {odd.caseid.astype("int64").tolist()[:10]}; their CC24_412 = {odd.CC24_412.tolist()[:10]}',
            severity='fyi', rule_applied='rule 4 (no names shown, CC24_412 missing -> drops out)',
            proposed_action='none (respondent has no House item; drops out of House)')

# ---------- B1/B3/B2: CES names not matched to their district's returns ----------
for _, x in m[m.ret_candidate.isna()].iterrows():
    els = x.elsewhere if isinstance(x.elsewhere, str) and x.elsewhere else ''
    if els:
        cid = 'B1' if not any(e.startswith(x.state + '-') for e in els.split('; ')) else 'C1'
        sev = 'decision'
    else:
        cid, sev = 'B3', 'fyi'
    distc = cov[(cov.state == x.state) & (cov.cd == x.cd)].sort_values('rank')
    hit(check_id=cid, state=x.state, district=cdlab(x.state, x.cd), candidates=f'{x.ces_name} ({x.ces_party})',
        evidence=(f'ces24.parquet HouseCand{x.slot}Name_post="{x.ces_name}" / Party_post="{x.ces_party}" shown to {x.n_filled} of {x.n_resp} analysis respondents; '
                  f'{x.n_chose} chose it (CC24_412=={x.slot}), weighted share {x.w_share:.1%}. No match (exact/normalized/last-name/fuzzy) among {RF} 2024 GEN candidates for this district '
                  f'[{"; ".join(f"{c.candidate} {c.party} {c.share:.1%}" for c in distc.itertuples())}] '
                  + (f'Found elsewhere: {els}' if els else 'and not found in any other district or state (probably did not qualify for the general ballot; not verified against the state canvass).')),
        severity=sev, rule_applied='rule 15 (off-ballot extra: keep respondents in denominator like Other)' if not els else '',
        decision_needed='' if not els else 'Name belongs to another district/state: was the list wrong for every respondent?',
        proposed_action='none (disclose); no skip row; respondents choosing it stay in the denominator' if not els else 'review; possible skip row (rule 15)')

# questionable identity matches (first name differs, matched on last name only)
for _, x in m[m.method.isin(['last-only', 'last+first'])].iterrows():
    cf, rt = first_token(x.ces_name), norm_tokens(x.ret_candidate)
    nick_ok = cf in rt or (cf[:3] in {t[:3] for t in rt}) or any(t.startswith(cf[:2]) for t in rt)
    known_nick = {('rick', 'eric'), ('buddy', 'earl'), ('bobby', 'robert'), ('bob', 'robert'), ('bill', 'william'),
                  ('chuy', 'jesus'), ('lexy', 'alexandra'), ('liz', 'elizabeth'), ('hal', 'harold'), ('jim', 'james'),
                  ('lou', 'luis'), ('jerry', 'jerrold'), ('pat', 'patrick'), ('marc', 'marcus'), ('tom', 'thomas'),
                  ('jen', 'jennifer'), ('kim', 'kimberly'), ('william', 'bill'), ('santos', 's'), ('xan', 'xan'),
                  ('vinny', 'v'), ('frankie', 'j'), ('johnny', 'john'), ('greg', 'gregory'), ('mike', 'michael'),
                  ('chris', 'christopher'), ('zach', 'zachary'), ('rich', 'richard'), ('teddy', 'theodore'),
                  ('joe', 'joseph'), ('jeff', 'jefferson'), ('andy', 'andrew'), ('dan', 'daniel'), ('steve', 'stephen'),
                  ('chuck', 'charles'), ('gerry', 'gerald'), ('don', 'donald'), ('tim', 'timothy'), ('nick', 'nicholas'),
                  ('alex', 'alexander'), ('eli', 'elijah'), ('rob', 'robert'), ('robby', 'robert'), ('cinde', 'cynthia'),
                  ('rocky', 'robert'), ('hank', 'henry'), ('kate', 'katy'), ('jennifer', 'jen'), ('christopher', 'chris'),
                  ('zacheray', 'zach'), ('kimberly', 'kim'), ('haroon', 'aaron'), ('robert', 'greg'), ('john', 'justin')}
    if (cf, rt[0] if rt else '') in known_nick and cf not in ('haroon', 'robert', 'john'):
        continue
    if nick_ok and cf not in ('haroon', 'robert', 'john'):
        continue
    if cf.upper() in x.ret_candidate.upper().replace('\\', ' ').replace('"', ' ').split():
        continue  # CES uses the quoted nickname printed in the returns
    ft_raw = x.ret_candidate.split()[0].strip('.').upper()
    if len(ft_raw) == 1 and ft_raw == cf[:1].upper() and len(norm_tokens(x.ret_candidate)) == 1:
        continue  # returns prints only an initial (S. LIMON)
    hit(check_id='B2', state=x.state, district=cdlab(x.state, x.cd), candidates=f'{x.ces_name} / {x.ret_candidate}',
        evidence=(f'CES HouseCand{x.slot}Name_post="{x.ces_name}" ({x.ces_party}) matched only on last name to returns "{x.ret_candidate}" ({x.ret_party}, '
                  f'{x.ret_share:.1%}, rank {int(x.ret_rank)}; {RF} row {x.ret_rows}); first names differ. {x.n_chose} respondents chose it.'),
        severity='fyi' if (x.n_chose == 0 and x.ret_rank > 2) else 'decision', decision_needed='Same person under a different given name, or a wrong name shown? (outside knowledge needed; not the benchmark candidate)' if x.ret_rank > 1 else 'Benchmark candidate first name differs: confirm identity',
        proposed_action='confirm identity; if same person, none (disclose); else apply rule 15')

# ---------- B2: Other share ----------
off = m.dropna(subset=['ret_candidate']).groupby(['state', 'cd']).ret_share.sum().rename('offered_share')
ds2 = ds.merge(off, on=['state', 'cd'], how='left').fillna({'offered_share': 0})
ds2['official_minor'] = 1 - ds2.offered_share
ds2['ces_other'] = ds2.w_10
ds2['gap'] = ds2.ces_other - ds2.official_minor
codes = [1, 2, 3, 4, 5, 10]
for _, x in ds2.iterrows():
    counts = {k: x[f'n_{k}'] for k in codes}
    wshares = {k: x[f'w_{k}'] for k in codes}
    modal_other = x.n_valid > 0 and max(wshares, key=lambda k: (wshares[k] if pd.notna(wshares[k]) else -1)) == 10
    if (pd.notna(x.gap) and x.gap > 0.05) or modal_other:
        names = m[(m.state == x.state) & (m.cd == x.cd)].ces_name.tolist()
        hit(check_id='B2', state=x.state, district=cdlab(x.state, x.cd), candidates='; '.join(names),
            evidence=(f'CC24_412 weighted Other (code 10) share {x.ces_other:.1%} (n_other={int(x.n_10)}, n_valid={int(x.n_valid)}) vs official share of candidates not offered by CES {x.official_minor:.1%} '
                      f'(gap {x.gap*100:+.1f} pts; {RF} 2024 GEN); Other modal: {modal_other}'),
            severity='decision' if modal_other else 'fyi',
            rule_applied='' if modal_other else 'rule 2 (Other stays in denominator); rule 15 only if names were wrong',
            decision_needed='Other is modal: AK-2014-type exclusion (rule 15)?' if modal_other else '',
            proposed_action='none (disclose); likely sampling noise at this n' if not modal_other else 'decide on exclusion')

# ---------- B4: leading / second candidate not offered ----------
for _, x in cov[(~cov.offered) & (cov.share >= 0.05)].iterrows():
    rank = int(x['rank'])
    sev = 'blocker' if rank == 1 else 'fyi'
    names = m[(m.state == x.state) & (m.cd == x.cd)].ces_name.tolist()
    hit(check_id='B4', state=x.state, district=cdlab(x.state, x.cd), candidates=x.candidate,
        evidence=f'{RF} row {x.rows}: {x.candidate} ({x.party}) {int(x.votes):,} votes, {x.share:.1%}, rank {rank}; not among CES HouseCand*Name_post {names}',
        severity=sev, rule_applied='rule 8' if rank == 1 else ('PI rule (19 runner-up-missing units 2006-22): no change needed' if rank == 2 else 'rule 2 (counted as Other)'),
        decision_needed='', proposed_action='override + modal_exceptions row' if rank == 1 else 'none (disclose)')

# ---------- B5: party blank / slot partially filled ----------
for _, x in m.iterrows():
    if x.n_party_blank > 0 or (x.ces_party == '<blank>'):
        hit(check_id='B5', state=x.state, district=cdlab(x.state, x.cd), candidates=x.ces_name,
            evidence=f'HouseCand{x.slot}Name_post="{x.ces_name}" present but HouseCand{x.slot}Party_post blank for {x.n_party_blank} of {x.n_filled} rows (variants {x.party_variants})',
            severity='blocker' if x.n_chose > 0 else 'fyi', rule_applied='rule 11', proposed_action='hand-fill party at AHQ:762-793 style block')
    if x.n_filled < x.n_resp:
        hit(check_id='B5', state=x.state, district=cdlab(x.state, x.cd), candidates=x.ces_name,
            evidence=f'HouseCand{x.slot}Name_post filled for {x.n_filled} of {x.n_resp} analysis respondents in district',
            severity='fyi', rule_applied='rule 4', proposed_action='see C1 row for the blank respondent(s)')
    if x.n_name_variants > 1:
        hit(check_id='B5', state=x.state, district=cdlab(x.state, x.cd), candidates=x.ces_name,
            evidence=f'HouseCand{x.slot}Name_post has {x.n_name_variants} distinct values in district', severity='decision',
            decision_needed='Slot shows different names to different respondents', proposed_action='inspect')

# ---------- B6: party mismatch ----------
def ces_bucket(p):
    return {'Democrat': 'DEM', 'Republican': 'REP'}.get(clean_party_names(p), 'OTHER')
mm = m.dropna(subset=['ret_candidate']).copy()
mm['ces_b'] = mm.ces_party.map(ces_bucket)
for _, x in mm[mm.ces_b != mm.ret_ps].iterrows():
    bench = x.ret_rank == 1
    hit(check_id='B6', state=x.state, district=cdlab(x.state, x.cd), candidates=x.ces_name,
        evidence=(f'CES HouseCand{x.slot}Party_post="{x.ces_party}" (clean_party_names -> {clean_party_names(x.ces_party)}) vs returns party "{x.ret_party}" '
                  f'(simplified {x.ret_ps}) for {x.ret_candidate} ({x.ret_share:.1%}, rank {int(x.ret_rank)}; {RF} row {x.ret_rows})'),
        severity='blocker' if (x.ret_party == 'REPUBLICAN, LIBERTARIAN') else ('blocker' if bench else 'decision'),
        rule_applied='rule 11 (code the benchmark candidate with the CES label once confirmed against official returns)',
        decision_needed='' if x.ret_party == 'REPUBLICAN, LIBERTARIAN' else 'Is the CES label right? If wrong, rule 16 (exclude both sides)',
        proposed_action=('returns fix: party_simplified = REP for MARK COESTER (Republican nominee also on the Libertarian line; '
                         'otherwise his 104,451 votes go to OTHER in the statewide VT House party share)')
                        if x.ret_party == 'REPUBLICAN, LIBERTARIAN' else 'verify label; rule 11 or rule 16')
# other-to-other label differences: count only
oth = mm[(mm.ces_b == mm.ret_ps) & (mm.ces_b == 'OTHER')]
oth_diff = oth[oth.ces_party.str.upper() != oth.ret_party.astype(str).str.upper()]
# same major party twice on the CES list
for (st, cd), g in mm.groupby(['state', 'cd']):
    vc = g.ces_b.value_counts()
    for pty in ['DEM', 'REP']:
        if vc.get(pty, 0) >= 2:
            tt = st in TOPTWO
            hit(check_id='B6', state=st, district=cdlab(st, cd), candidates='; '.join(g[g.ces_b == pty].ces_name),
                evidence=f'{int(vc[pty])} CES options labelled {pty} ({"; ".join(f"{a} {b:.1%}" for a, b in zip(g[g.ces_b == pty].ces_name, g[g.ces_b == pty].ret_share))}); returns agree on party',
                severity='fyi', rule_applied='rule 14 (top-two/jungle same-party race: keep and disclose)' if tt else '',
                decision_needed='' if tt else 'Two same-major-party candidates outside a top-two state',
                proposed_action='none (disclose)' if tt else 'verify')

# ---------- B7: party strings ----------
pc = [f'HouseCand{i}Party{p}' for i in range(1, 6) for p in ['', '_post']]
raw = pd.read_parquet(ces_p, columns=pc)
vals = {}
for c in pc:
    for v, n in raw[c].astype(object).value_counts(dropna=False).items():
        vals.setdefault(v, {})[c] = int(n)
b7_table = []
for v, dct in vals.items():
    cv = clean_str(v)
    bucket = clean_party_names(cv) if cv else None
    b7_table.append(dict(value=repr(v), bucket=bucket, total=sum(dct.values()), by_var=dct))
    if cv and bucket == 'Other' and any(k in cv.lower() for k in ['repub', 'gop', 'democ', 'dem ', 'dfl', 'npl']):
        hit(check_id='B7', state='', district='', candidates='', evidence=f'party string {v!r} -> {bucket}; counts {dct}',
            severity='blocker', rule_applied='rule 11', proposed_action='add recode before clean_party_names')
pd.DataFrame(b7_table).to_csv(os.path.join(out, 'b7_party_strings.csv'), index=False)

# ---------- D1 ----------
ne = d1[d1.jaro_dist > 0].sort_values('jaro_dist', ascending=False)
ne.to_csv(os.path.join(out, 'd1_nonexact_review.csv'), index=False)
for _, x in ne.iterrows():
    bad_last = not x.last_token_in_returns and x.jaro_match != 'Other'
    disagree = not x.agrees
    if not (bad_last or disagree):
        continue
    if x.ret_rank == 1:
        sev = 'blocker'
    else:
        sev = 'fyi'
    why = []
    if disagree:
        why.append(f'Jaro pick "{x.jaro_match}" differs from the normalized-name match "{x.normalized_match}"' if isinstance(x.normalized_match, str)
                   else f'returns candidate not offered by CES; Jaro picks "{x.jaro_match}" (wrong person)')
    if bad_last and isinstance(x.normalized_match, str):
        why.append('CES last-name token not in returns name')
    hit(check_id='D1', state=x.state, district=cdlab(x.state, x.cd), candidates=f'{x.ret_candidate} -> {x.jaro_match}',
        evidence=(f'match_candidate_fuzzy replica: true_cand="{x.ret_candidate}" ({x.ret_party}, rank {int(x.ret_rank)}, {x.ret_share:.1%}), pool={x.pool} '
                  f'[{x.pool_values}], Jaro distance {x.jaro_dist:.3f}; ' + '; '.join(why)),
        severity=sev, rule_applied='rule 19' + ('' if x.ret_rank == 1 else '; not the benchmark (pipeline matches only the top candidate)'),
        decision_needed='', proposed_action='none (only the benchmark candidate is matched)' if x.ret_rank > 1 else 'crosswalk entry')
# spelling-variant matches (CES misspellings) for the record
for _, x in m[m.method == 'fuzzy-last'].iterrows():
    dd = d1[(d1.state == x.state) & (d1.cd == x.cd) & (d1.ret_candidate == x.ret_candidate)]
    jd = f'{dd.jaro_dist.iloc[0]:.3f} ({dd.pool.iloc[0]} pool, picks "{dd.jaro_match.iloc[0]}")' if len(dd) else 'n/a (returns candidate <5%, not matched by pipeline)'
    hit(check_id='D1', state=x.state, district=cdlab(x.state, x.cd), candidates=f'{x.ces_name} / {x.ret_candidate}',
        evidence=f'CES spelling "{x.ces_name}" vs returns "{x.ret_candidate}" ({x.ret_party}, rank {int(x.ret_rank)}, {x.ret_share:.1%}); last names differ by spelling; Jaro dist {jd}',
        severity='fyi', rule_applied='rule 19 (distance match, reviewed: same person)', proposed_action='none (disclose CES misspelling)')

# ---------- D3: outer join ----------
ces_d = set(map(tuple, ds[ds.n_valid > 0][['state', 'cd']].values.tolist()))
ces_all = set(map(tuple, ds[['state', 'cd']].values.tolist()))
ret_d = set(map(tuple, cov[['state', 'cd']].drop_duplicates().values.tolist()))
for st, cd in sorted(ces_d - ret_d):
    hit(check_id='D3', state=st, district=str(cd), evidence='CES district with responses but no 2024 GEN returns', severity='blocker',
        proposed_action='returns fix (add district) or skip row')
for st, cd in sorted(ret_d - ces_d):
    hit(check_id='D3', state=st, district=str(cd), evidence=f'returns district with no CES responses (respondents in sample: {(st, cd) in ces_all})',
        severity='fyi', proposed_action='none (disclose)')
d3_log = f'CES districts with valid responses: {len(ces_d)}; returns districts: {len(ret_d)}; CES-only: {len(ces_d - ret_d)}; returns-only: {len(ret_d - ces_d)}'

# ---------- Returns-side issues that change House benchmarks (xref E1/E2/E9/E10/E13/E14) ----------
gar = r[r.candidate.isin(['WORKING FAMILIES', 'CONSERVATIVE', 'INDEPENDENT'])]
owner = {('CONNECTICUT', 1): ('JOHN B. LARSON', 'DEM', 'CT SOV p. "Representative in Congress, CD1": Working Families Party line = John B. Larson, total 10,861 (text/returns/legislature/CT/CT_legislature_district_sos.txt ~L1316-1366)'),
         ('CONNECTICUT', 3): ('MICHAEL MASSEY', 'REP', 'CT SOV CD3: Independent Party line = Michael Massey, total 5,018 (same file ~L1468-1504)'),
         ('CONNECTICUT', 5): ('JAHANA HAYES', 'DEM', 'CT SOV CD5: Working Families Party line = Jahana Hayes, total 8,931 (same file ~L1540-1610)'),
         ('NEW YORK', 5): ('PAUL KING', 'REP', 'NY SBOE CD5: "Paul King (CON, CS) 5,840", King total 62,529 (text/returns/legislature/NY/NY_legislature_district_sboe.txt p.15)')}
for _, x in gar.iterrows():
    own, op, src = owner.get((x.state, int(x.district)), ('?', '?', ''))
    dist = cov[(cov.state == x.state) & (cov.cd == x.cd)]
    top = dist.sort_values('rank').iloc[0]
    tot = dist.votes.sum()
    if own == top.candidate:
        before, after = top.votes / tot, (top.votes + x.candidatevotes) / tot
        eff = f'benchmark {own} share {before:.2%} as aggregated vs {after:.2%} with the line credited (+{(after-before)*100:.2f} pts)'
        sev = 'blocker'
    else:
        eff = f'benchmark ({top.candidate}) share unchanged; {own} and the statewide {op} House party share are understated'
        sev = 'blocker'
    hit(check_id='E2', state=x.state, district=str(int(x.cd)), candidates=own,
        evidence=f'{RF} row {x._row}: candidate="{x.candidate}" party={x.party!r} votes {int(x.candidatevotes):,} (a fusion line with the candidate name missing). {src}. {eff}',
        severity=sev, rule_applied='rule 9 (sum fusion lines into the major-party line)',
        proposed_action=f'returns fix: set candidate = {own} on this row (party line kept) so it sums into the {op} candidate')
nv = r[r.kind == 'nonvote']
for (st, dist), g in nv.groupby(['state', 'district']):
    hit(check_id='E1', state=st, district=str(int(dist) if dist else 1), candidates='; '.join(g.candidate),
        evidence=f'{RF} rows {g._row.tolist()}: non-vote rows {dict(zip(g.candidate, g.candidatevotes))}. recalculate_total_votes(level="district") sums every row, so these would enter the denominator',
        severity='blocker', rule_applied='rule 7', proposed_action='drop these rows when building US_House_Returns 2024 (xref p1_6 E1)')
# RCV
me2 = r[(r.state == 'MAINE') & (r.district == 2)]
hit(check_id='E10', state='MAINE', district='2', candidates='JARED F. GOLDEN; AUSTIN THERIAULT',
    evidence=(f'{RF} rows {me2._row.tolist()}: ' + '; '.join(f'{a} {int(b):,}' for a, b in zip(me2.candidate, me2.candidatevotes)) +
              '. An EXHAUSTED BALLOTS row exists only in an RCV tabulation, and there is no write-in row, so these look like RCV-report (possibly final-round) counts, not first-round. '
              'No Maine congressional source is in the collection to confirm round 1. With the exhausted row dropped, Golden = 50.35%; with it in the denominator, 48.93%.'),
    severity='decision', rule_applied='rule 13 (first round); rule 7 (exhausted never in denominator)',
    decision_needed='Need the Maine SoS round-1 counts for ME-2 (incl. write-ins) to confirm MEDSL is first round',
    proposed_action='replace with ME SoS first-round counts; drop EXHAUSTED BALLOTS row either way')
ak = r[(r.state == 'ALASKA')]
hit(check_id='E10', state='ALASKA', district='1', candidates='NICK BEGICH; MARY SATTLER PELTOLA',
    evidence=(f'{RF} rows {ak._row.tolist()}: ' + '; '.join(f'{a} {int(b):,}' for a, b in zip(ak.candidate, ak.candidatevotes)) +
              '. Identical to the AK Division of Elections Election Summary Report "U.S. Representative" first-preference totals (Begich 159,550; Hafner 3,417; Howe 13,010; Peltola 152,828; Write-in 750; Total 329,555; text/returns/legislature/AK/AK_stateleg_district_sos.txt L36-48). First round confirmed.'),
    severity='fyi', rule_applied='rule 13', proposed_action='none')
# specials
for st, cd in [('TEXAS', 18), ('WISCONSIN', 8)]:
    g = r[(r.state == st) & (r.district == cd)]
    cn = m[(m.state == st) & (m.cd == cd)].ces_name.tolist()
    hit(check_id='E11', state=st, district=str(cd), candidates='; '.join(g.candidate),
        evidence=f'{RF}: one 2024 GEN contest only, special=FALSE on all rows {g._row.tolist()} ({"; ".join(f"{a} {int(b):,}" for a, b in zip(g.candidate, g.candidatevotes))}); no special rows anywhere in 2024 (special==TRUE count 0). CES list {cn} = regular-race candidates.'
                 + (' TX-18 regular nominee Turner differs from the special-election candidates, so the contest is identifiably the regular one.' if st == 'TEXAS' else
                    ' WI-8: the same two candidates are believed to have contested the same-day special (outside knowledge); MEDSL has one contest, totals not checked against the WI canvass, so whether it is the regular-term count is unverified.'),
        severity='fyi' if st == 'TEXAS' else 'decision', rule_applied='rule 12 (drop concurrent special)',
        decision_needed='' if st == 'TEXAS' else 'Confirm the WI-8 MEDSL row is the regular (full-term) contest',
        proposed_action='none' if st == 'TEXAS' else 'check against WI Elections Commission canvass')
# LA open primary
la_lines = []
for cd in range(1, 7):
    c = cov[(cov.state == 'LOUISIANA') & (cov.cd == cd)].sort_values('rank')
    mc = m[(m.state == 'LOUISIANA') & (m.cd == cd)]
    la_lines.append(f'LA-{cd}: returns {len(c)} candidates, CES offers {len(mc)}, all returns candidates offered={c.offered.all()}, top {c.iloc[0].candidate} {c.iloc[0].share:.1%}')
hit(check_id='E14', state='LOUISIANA', district='1-6', evidence='November 2024 open (jungle) primary; ' + ' | '.join(la_lines) +
    '. Every winner has >50% so no December runoff is needed. CES lists every ballot candidate in every district (up to 5), with the party labels the returns show.',
    severity='fyi', rule_applied='rule 14 (jungle race: keep and disclose)', proposed_action='none (disclose)')
# same-party CA/WA/LA (from returns)
pers = cov.copy()
for (st, cd), g in pers.groupby(['state', 'cd']):
    top2 = g.sort_values('rank').head(2)
    if len(top2) == 2 and top2.ps.iloc[0] == top2.ps.iloc[1] and top2.ps.iloc[0] in ('DEM', 'REP'):
        hit(check_id='E14', state=st, district=str(cd), candidates='; '.join(top2.candidate),
            evidence=f'top two both {top2.ps.iloc[0]}: ' + '; '.join(f'{a} {b:.1%} offered={o}' for a, b, o in zip(top2.candidate, top2.share, top2.offered)),
            severity='fyi', rule_applied='rule 14', proposed_action='none (disclose)')
# uncontested
for (st, cd), g in cov.groupby(['state', 'cd']):
    named = g[~g.writein.astype(bool)]
    if len(named) <= 1 or g.share.max() >= 0.99:
        hit(check_id='E13', state=st, district=str(cd), candidates='; '.join(g.candidate),
            evidence=f'uncontested: {len(named)} non-write-in candidate(s); ' + '; '.join(f'{a} {int(v):,} ({b:.1%})' for a, v, b in zip(g.candidate, g.votes, g.share)) +
                     (f'; placeholder vote (<=10), totalvotes={r[(r.state == st) & (r.cd == cd)].totalvotes.iloc[0]}' if g.votes.max() <= 10 else ''),
            severity='fyi', rule_applied='rule 14 (uncontested: keep and disclose)', proposed_action='none (disclose)')
# FL/OK placeholders
for _, x in r[(r.totalvotes <= 10) | ((r.candidatevotes <= 1) & (r.kind == 'person') & r.state.isin(['FLORIDA', 'OKLAHOMA']))].iterrows():
    pass

H = pd.DataFrame(hits)
cols = ['check_id', 'year', 'state', 'office', 'district', 'candidates', 'evidence', 'severity', 'rule_applied', 'decision_needed', 'proposed_action']
H = H[cols]
H.to_csv(os.path.join(out, 'hits.csv'), index=False)
print(H.groupby(['check_id', 'severity']).size().to_string())
print(d3_log)
print('B6 other-vs-other label differences (not hits):', len(oth_diff))
print(oth_diff[['state', 'cd', 'ces_name', 'ces_party', 'ret_party']].to_string())
print('non-exact D1 rows:', len(ne), 'of which rank-1:', (ne.ret_rank == 1).sum(), 'max rank-1 dist', ne[ne.ret_rank == 1].jaro_dist.max())
