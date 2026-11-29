import sys, re, os
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from issues import I

S = sys.argv[1]
OUT = os.path.join(S, 'out')
P3 = os.path.join(OUT, 'p3_merge')

AGENTS = ['p0_F1', 'p1_1_vars', 'p1_2_guide', 'p1_3_statewide', 'p1_4_house', 'p1_5_coverage',
          'p1_6_fedreturns', 'p1_7_stateleg', 'p1_8_party_turnout']
VER = {'p0_F1': 'p2_verify_F1', 'p1_1_vars': 'p2_verify_vars', 'p1_2_guide': 'p2_verify_guide',
       'p1_3_statewide': 'p2_verify_statewide', 'p1_4_house': 'p2_verify_house',
       'p1_5_coverage': 'p2_verify_coverage', 'p1_6_fedreturns': 'p2_verify_fedreturns',
       'p1_7_stateleg': 'p2_verify_stateleg', 'p1_8_party_turnout': 'p2_verify_party_turnout'}

def rng(a, b): return list(range(a, b + 1))

# ---------- issue assignment per agent (1-based data rows) ----------
def m_F1(r, x):
    t = {1: 'L-06', 2: 'L-07', 3: 'L-07', 4: 'L-07', 5: 'L-07', 6: 'A-11', 7: 'L-05', 8: 'L-14', 9: 'L-14',
         10: 'L-14', 11: 'L-11', 12: 'B-20', 13: 'B-01', 14: 'B-08', 15: 'B-08', 16: 'A-04', 17: 'B-21',
         18: 'A-02', 19: 'F-19', 20: 'F-19', 21: 'B-09', 22: 'B-10', 23: 'F-19', 24: 'B-14', 25: 'A-04',
         26: 'F-19', 27: 'F-19', 28: 'F-19', 29: 'B-05', 30: 'B-06', 31: 'B-02', 32: 'B-07', 33: 'F-19'}
    return t[r]
def m_vars(r, x):
    t = {1: 'B-03', 2: 'B-04', 3: 'B-05', 8: 'A-05', 9: 'A-05', 12: 'B-06', 14: 'F-18', 15: 'F-21', 16: 'B-02',
         17: 'A-06', 18: 'B-02', 19: 'B-02', 22: 'B-08', 24: 'B-20', 25: 'B-06', 26: 'F-18'}
    return t.get(r, 'F-10')
def m_guide(r, x):
    t = {4: 'D-12', 9: 'B-01', 22: 'D-13', 23: 'D-15', 28: 'D-14', 31: 'B-01', 32: 'B-01', 33: 'A-02'}
    return t.get(r, 'F-18')
def m_state(r, x):
    if r in (1, 2): return 'B-08'
    if r in rng(3, 19): return 'F-07'
    if r == 20: return 'B-14'
    if r == 21: return 'A-05'
    if r in (22, 23): return 'A-04'
    if r in rng(24, 26): return 'F-04'
    return 'A-01'
def m_house(r, x):
    if r == 1 or r in (61, 62): return 'A-05'
    if r in rng(2, 15): return 'F-02'
    if r in (16, 17, 18): return 'F-06'
    if r in rng(19, 51): return 'F-01'
    if r in rng(52, 60): return 'F-03'
    if r == 63: return 'B-16'
    if r in rng(64, 76): return 'F-05'
    if r in rng(77, 89): return 'F-04'
    if r in rng(90, 93): return 'B-17'
    if r in (100, 140): return 'B-18'
    if r in rng(94, 139): return 'B-15'
    if r == 141: return 'F-15'
    if r == 142: return 'A-04'
    if r == 143: return 'N-04'
    return 'F-05'
def m_cov(r, x):
    t = {1: 'B-20', 4: 'B-20', 2: 'A-04', 61: 'A-04', 3: 'A-03', 6: 'N-11', 7: 'F-19', 60: 'A-09', 63: 'N-01',
         64: 'B-21', 65: 'B-22', 66: 'B-23', 67: 'D-02'}
    return t.get(r, 'F-09')
def m_fed(r, x):
    c, sev, off = x.check_id, x.severity, x.office
    if r == 149: return 'DROPPED'
    if c == 'E1':
        if off == 'US House':
            return 'B-18' if 'EXHAUSTED' in x.candidates else 'B-15'
        if r in (83, 105): return 'B-10'
        if r == 104: return 'B-12'
        if off == 'US Senate' and sev == 'blocker': return 'B-14'
        if r in rng(98, 106): return 'F-13'
        return 'F-14'
    if c == 'E5':
        if off == 'US House': return 'B-16'
        if off == 'President': return 'B-09'
        return 'B-14'
    if c == 'E7':
        if r in (148, 150): return 'D-08'
        if r == 151: return 'B-11'
        if r == 152: return 'D-09'
        if r in rng(144, 147) or r in (113, 141): return 'F-05'
        return 'F-13'
    if c == 'E9': return 'F-08'
    if c == 'E10': return 'B-18' if r == 208 else 'F-15'
    if c in ('E14',): return 'F-05'
    if c == 'E15':
        if sev == 'blocker': return 'B-08'
        if off == 'US Senate': return 'F-07'
        return 'F-05'
    if c == 'E16': return 'F-14' if off == 'President' else 'F-05'
    if c == 'E18':
        if r in (324, 327): return 'D-09'
        if r in (325, 326): return 'A-04'
        return 'F-16'
    if c == 'E19': return 'B-17' if sev == 'decision' else 'F-17'
    if c.startswith('FMT'):
        return {342: 'B-13', 347: 'B-13', 350: 'B-13', 343: 'B-14', 348: 'B-14', 351: 'B-14',
                345: 'B-19', 349: 'B-19', 353: 'N-04', 354: 'A-01'}.get(r, 'F-17')
    return 'F-17'
def m_leg(r, x):
    if r in rng(1, 15): return 'A-03'
    if r in rng(16, 18) or r in (26, 27, 55, 60, 73, 74): return 'F-20'
    if r == 24: return 'N-08'
    if r in rng(19, 25): return 'A-10'
    if r in rng(28, 30): return 'B-27'
    t = {31: 'B-21', 32: 'A-09', 33: 'A-09', 34: 'D-05', 35: 'B-22', 36: 'B-21', 37: 'B-23', 38: 'B-23',
         39: 'D-02', 40: 'A-07', 41: 'D-06', 42: 'L-01', 43: 'L-01', 44: 'L-02', 50: 'D-07', 51: 'D-07',
         53: 'B-28', 54: 'B-21', 56: 'A-09', 57: 'A-08', 58: 'A-08', 59: 'A-08', 61: 'D-03', 62: 'D-03',
         63: 'B-24', 64: 'B-25', 65: 'D-04', 66: 'B-20', 67: 'N-11', 68: 'B-26', 69: 'A-09', 75: 'N-09'}
    return t.get(r, 'A-07')
def m_pt(r, x):
    if r in rng(1, 7) or r == 9: return 'D-10'
    t = {8: 'F-12', 10: 'D-08', 11: 'F-12', 12: 'B-16', 14: 'D-11', 15: 'D-11'}
    return t.get(r, 'F-11')
MAP = {'p0_F1': m_F1, 'p1_1_vars': m_vars, 'p1_2_guide': m_guide, 'p1_3_statewide': m_state,
       'p1_4_house': m_house, 'p1_5_coverage': m_cov, 'p1_6_fedreturns': m_fed,
       'p1_7_stateleg': m_leg, 'p1_8_party_turnout': m_pt}
NEWMAP = {'p2_verify_F1': ['B-09', 'A-11', 'B-07', 'L-08'],
          'p2_verify_vars': ['B-03', 'L-13', 'A-06'],
          'p2_verify_guide': ['L-13', 'D-12', 'A-02'],
          'p2_verify_statewide': ['F-21', 'F-13', 'L-10', 'L-11', 'F-07'],
          'p2_verify_house': ['F-02', 'F-02', 'F-13', 'F-08', 'F-15', 'B-18'],
          'p2_verify_coverage': ['B-22', 'L-01', 'L-04', 'A-03', 'A-07'],
          'p2_verify_fedreturns': ['B-08', 'B-11', 'D-08', 'A-01', 'F-13', 'N-12'],
          'p2_verify_stateleg': ['L-01', 'L-03', 'L-04', 'B-20', 'D-01', 'A-09', 'A-09', 'L-09'],
          'p2_verify_party_turnout': ['B-16', 'F-13', 'B-17']}

# ---------- verdict -> hit rows ----------
def parse_ref(ver, ref, hits):
    """Return list of 1-based rows in the source agent's hits.csv, or [] if summary-level."""
    rows = []
    if ver == 'p2_verify_F1':
        m = re.search(r'row (\d+)', ref); rows = [int(m.group(1)) + 1] if m else []
    elif ver == 'p2_verify_vars':
        m = re.match(r'row(\d+)', ref); rows = [int(m.group(1)) - 1] if m else []
    elif ver == 'p2_verify_guide':
        m = re.match(r'row(\d+)', ref); rows = [int(m.group(1)) + 1] if m else []
    elif ver == 'p2_verify_statewide':
        m = re.match(r'hits#(\d+)', ref); rows = [int(m.group(1))] if m else []
    elif ver == 'p2_verify_house':
        m = re.match(r'hits\.csv row (\d+)', ref); rows = [int(m.group(1)) + 1] if m else []
    elif ver == 'p2_verify_coverage':
        m = re.match(r'hits\.csv rows?([\d,]+)', ref)
        if m: rows = [int(v) + 1 for v in m.group(1).split(',') if v]
    elif ver == 'p2_verify_stateleg':
        m = re.match(r'rows? (\d+)(?:-(\d+))?', ref)
        if m: rows = rng(int(m.group(1)), int(m.group(2) or m.group(1)))
    elif ver == 'p2_verify_party_turnout':
        m = re.search(r'data row (\d+)', ref); rows = [int(m.group(1))] if m else []
    elif ver == 'p2_verify_fedreturns':
        if 'E16 President 0-vote' in ref:
            rows = [int(i) for i in hits[(hits.check_id == 'E16') & (hits.office == 'President')]['r']]
        else:
            for a, b in re.findall(r'r(\d+)(?:-(\d+))?', ref.split('(')[0]):
                rows += rng(int(a), int(b or a))
    return rows

hits_all, verdicts_unmatched = [], []
for ag in AGENTS:
    h = pd.read_csv(os.path.join(OUT, ag, 'hits.csv'), dtype=str).fillna('')
    h['r'] = range(1, len(h) + 1)
    h['source_agent'] = ag
    h['hit_uid'] = [f'{ag}#r{i}' for i in h['r']]
    h['issue_id'] = [MAP[ag](int(x.r), x) for _, x in h.iterrows()]
    h['verdict'] = ''; h['verifier_corrected_values'] = ''; h['verifier_notes'] = ''; h['verdict_ref'] = ''
    v = pd.read_csv(os.path.join(OUT, VER[ag], 'verdicts.csv'), dtype=str).fillna('')
    for vi, vx in v.iterrows():
        rows = parse_ref(VER[ag], vx.hit_ref, h)
        rows = [rw for rw in rows if 1 <= rw <= len(h)]
        if not rows:
            verdicts_unmatched.append(dict(verifier=VER[ag], verdict_row=vi + 1, hit_ref=vx.hit_ref,
                                           verdict=vx.verdict, corrected_values=vx.corrected_values,
                                           notes=vx.notes, applied_to='summary/artifact level (no single hit row)'))
            continue
        for rw in rows:
            i = rw - 1
            h.at[i, 'verdict'] = (h.at[i, 'verdict'] + '; ' if h.at[i, 'verdict'] else '') + vx.verdict
            h.at[i, 'verifier_corrected_values'] = vx.corrected_values
            h.at[i, 'verifier_notes'] = vx.notes
            h.at[i, 'verdict_ref'] = f'{VER[ag]}/verdicts.csv v{vi + 1}'
    hits_all.append(h)
# new hits
for ver, ids in NEWMAP.items():
    n = pd.read_csv(os.path.join(OUT, ver, 'new_hits.csv'), dtype=str).fillna('')
    assert len(n) == len(ids), (ver, len(n), len(ids))
    n['r'] = range(1, len(n) + 1)
    n['source_agent'] = ver
    n['hit_uid'] = [f'{ver}:new#{i}' for i in n['r']]
    n['issue_id'] = ids
    n['verdict'] = 'NEW (verifier-derived)'
    n['verifier_corrected_values'] = ''; n['verifier_notes'] = ''; n['verdict_ref'] = ''
    hits_all.append(n)
H = pd.concat(hits_all, ignore_index=True)

iss = pd.DataFrame(I)
ids = set(iss.issue_id)
bad = set(H.issue_id) - ids - {'DROPPED'}
assert not bad, bad
unused = ids - set(H.issue_id)
print('issues with no hit rows:', sorted(unused))

# final severity per hit from its issue
sev = dict(zip(iss.issue_id, iss.final_severity)); sec = dict(zip(iss.issue_id, iss.section))
H['merged_final_severity'] = [sev.get(i, 'dropped (refuted)') for i in H.issue_id]
H['merged_section'] = [sec.get(i, 'dropped') for i in H.issue_id]
H.loc[H.issue_id == 'DROPPED', 'verifier_notes'] = 'REFUTED by p2_verify_fedreturns v17; dropped from the merge.'

# source_rows per issue
src = H.groupby('issue_id')['hit_uid'].apply(lambda s: '; '.join(s)).to_dict()
MANUAL_SRC = {'L-12': 'p1_6_fedreturns#r336 (note in decision_needed); p1_6 summary E19',
              'N-02': 'see B-18: p1_4_house#r100; p1_4_house#r140; p1_6_fedreturns#r12; p1_6_fedreturns#r208; p2_verify_house:new#6',
              'N-03': 'p0_F1#r30 (CPS lists); catalog section 4 inputs',
              'N-05': 'see D-08 and D-09: p1_6_fedreturns#r150; p1_6_fedreturns#r152; p1_6_fedreturns#r324; p1_6_fedreturns#r327; p2_verify_fedreturns:new#3',
              'N-06': 'see B-24 and B-25: p1_7_stateleg#r63; p1_7_stateleg#r64',
              'N-07': 'see D-05 and D-06: p1_7_stateleg#r34; p1_7_stateleg#r41',
              'N-10': 'see F-06, F-02, F-07, F-11: p1_4_house#r16; p1_4_house#r18; p1_3_statewide#r5; p1_8_party_turnout#r31; r34; r36; r37',
              'N-13': 'see D-15: p1_2_guide#r23'}
iss['source_rows'] = [src.get(i, MANUAL_SRC.get(i, '')) for i in iss.issue_id]
vc = H.groupby('issue_id')['verdict'].apply(lambda s: '; '.join(f'{k} {v}' for k, v in s.replace('', 'no verdict').value_counts().items())).to_dict()
iss['hit_verdict_counts'] = [vc.get(i, '') for i in iss.issue_id]
iss['n_hits'] = [int((H.issue_id == i).sum()) for i in iss.issue_id]
cols = ['issue_id', 'section', 'final_severity', 'fix_type', 'check_ids', 'year', 'state', 'office', 'district',
        'title', 'evidence_summary', 'verification', 'rule_applied', 'decision_needed', 'proposed_action',
        'source_rows', 'related', 'n_hits', 'hit_verdict_counts']
iss[cols].to_csv(os.path.join(P3, 'merged_issues.csv'), index=False)

hc = ['hit_uid', 'source_agent', 'check_id', 'year', 'state', 'office', 'district', 'candidates', 'severity',
      'verdict', 'verifier_corrected_values', 'verifier_notes', 'verdict_ref', 'issue_id', 'merged_section',
      'merged_final_severity', 'evidence', 'rule_applied', 'decision_needed', 'proposed_action']
H.rename(columns={})[hc].rename(columns={'severity': 'phase1_severity'}).to_csv(
    os.path.join(P3, 'all_hits_annotated.csv'), index=False)
pd.DataFrame(verdicts_unmatched).to_csv(os.path.join(P3, 'verdicts_not_matched_to_a_hit_row.csv'), index=False)

# report
print('hits', len(H), 'phase1', int((~H.source_agent.str.startswith('p2_')).sum()), 'new', int(H.source_agent.str.startswith('p2_').sum()))
print('verdicts unmatched', len(verdicts_unmatched))
print(H.verdict.replace('', 'NO VERDICT').value_counts().to_string())
print(iss.groupby('section').agg(n=('issue_id', 'count'), hits=('n_hits', 'sum')).to_string())
print(H.merged_section.value_counts().to_string())
