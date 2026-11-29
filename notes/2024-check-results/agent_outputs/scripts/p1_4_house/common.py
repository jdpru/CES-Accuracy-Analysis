"""Shared loaders and helpers for the p1_4_house checks (House, 2024)."""
import re
import unicodedata
import pandas as pd
import numpy as np

FIPS = {1: 'ALABAMA', 2: 'ALASKA', 4: 'ARIZONA', 5: 'ARKANSAS', 6: 'CALIFORNIA', 8: 'COLORADO',
        9: 'CONNECTICUT', 10: 'DELAWARE', 11: 'DISTRICT OF COLUMBIA', 12: 'FLORIDA', 13: 'GEORGIA',
        15: 'HAWAII', 16: 'IDAHO', 17: 'ILLINOIS', 18: 'INDIANA', 19: 'IOWA', 20: 'KANSAS',
        21: 'KENTUCKY', 22: 'LOUISIANA', 23: 'MAINE', 24: 'MARYLAND', 25: 'MASSACHUSETTS',
        26: 'MICHIGAN', 27: 'MINNESOTA', 28: 'MISSISSIPPI', 29: 'MISSOURI', 30: 'MONTANA',
        31: 'NEBRASKA', 32: 'NEVADA', 33: 'NEW HAMPSHIRE', 34: 'NEW JERSEY', 35: 'NEW MEXICO',
        36: 'NEW YORK', 37: 'NORTH CAROLINA', 38: 'NORTH DAKOTA', 39: 'OHIO', 40: 'OKLAHOMA',
        41: 'OREGON', 42: 'PENNSYLVANIA', 44: 'RHODE ISLAND', 45: 'SOUTH CAROLINA',
        46: 'SOUTH DAKOTA', 47: 'TENNESSEE', 48: 'TEXAS', 49: 'UTAH', 50: 'VERMONT',
        51: 'VIRGINIA', 53: 'WASHINGTON', 54: 'WEST VIRGINIA', 55: 'WISCONSIN', 56: 'WYOMING'}

# 2020 apportionment (seats for the 118th/119th Congress). DC = 1 (delegate).
SEATS = {'ALABAMA': 7, 'ALASKA': 1, 'ARIZONA': 9, 'ARKANSAS': 4, 'CALIFORNIA': 52, 'COLORADO': 8,
         'CONNECTICUT': 5, 'DELAWARE': 1, 'DISTRICT OF COLUMBIA': 1, 'FLORIDA': 28, 'GEORGIA': 14,
         'HAWAII': 2, 'IDAHO': 2, 'ILLINOIS': 17, 'INDIANA': 9, 'IOWA': 4, 'KANSAS': 4,
         'KENTUCKY': 6, 'LOUISIANA': 6, 'MAINE': 2, 'MARYLAND': 8, 'MASSACHUSETTS': 9,
         'MICHIGAN': 13, 'MINNESOTA': 8, 'MISSISSIPPI': 4, 'MISSOURI': 8, 'MONTANA': 2,
         'NEBRASKA': 3, 'NEVADA': 4, 'NEW HAMPSHIRE': 2, 'NEW JERSEY': 12, 'NEW MEXICO': 3,
         'NEW YORK': 26, 'NORTH CAROLINA': 14, 'NORTH DAKOTA': 1, 'OHIO': 15, 'OKLAHOMA': 5,
         'OREGON': 6, 'PENNSYLVANIA': 17, 'RHODE ISLAND': 2, 'SOUTH CAROLINA': 7,
         'SOUTH DAKOTA': 1, 'TENNESSEE': 9, 'TEXAS': 38, 'UTAH': 4, 'VERMONT': 1, 'VIRGINIA': 11,
         'WASHINGTON': 10, 'WEST VIRGINIA': 2, 'WISCONSIN': 8, 'WYOMING': 1}
assert sum(v for k, v in SEATS.items() if k != 'DISTRICT OF COLUMBIA') == 435

MISSING_STR = {'-1', '', '__NA__', 'nan', 'NaN', '<NA>'}

# Returns "candidate" values that are not people.
NONVOTE = {'BLANK', 'BLANKS', 'BLANK VOTES', 'VOID', 'OVER VOTES', 'UNDER VOTES',
           'EXHAUSTED BALLOTS', 'OVERVOTES', 'UNDERVOTES', 'OVER VOTE', 'UNDER VOTE'}
AGGREGATE = {'WRITEIN', 'SCATTERING', 'ALL OTHERS', 'OTHER WRITE-INS', 'MISCELLANEOUS',
             'WRITE-IN', 'WRITE-INS'}
GARBLED = {'WORKING FAMILIES', 'CONSERVATIVE', 'INDEPENDENT'}  # party names in the candidate column

DEM_LABELS = {'DEMOCRAT', 'DEMOCRATIC-FARMER-LABOR', 'DEMOCRATIC-NONPARTISAN LEAGUE'}
REP_LABELS = {'REPUBLICAN'}


def clean_str(s):
    if s is None or (isinstance(s, float) and np.isnan(s)) or s is pd.NA:
        return None
    s = str(s)
    return None if s.strip() in MISSING_STR else s


def simplify_party(p):
    if p is None or (isinstance(p, float) and np.isnan(p)):
        return 'OTHER'
    p = str(p).strip().upper()
    if p in DEM_LABELS:
        return 'DEM'
    if p in REP_LABELS:
        return 'REP'
    return 'OTHER'


def clean_party_names(x):
    """Replicates AHQ clean_party_names (L942-965) for one raw CES party string."""
    if x is None:
        return None
    if x == 'Democrat':
        return 'Democrat'
    if x == 'Republican':
        return 'Republican'
    if x == 'Democratic-Republican':
        return 'Other'
    if 'Democratic' in x:
        return 'Democrat'
    return 'Other'


SUFFIX = {'jr', 'sr', 'ii', 'iii', 'iv', 'v'}


def fix_mojibake(s):
    try:
        t = s.encode('latin-1').decode('utf-8')
        return t
    except Exception:
        return s


def norm_tokens(name):
    s = fix_mojibake(name)
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c)).lower()
    s = re.sub(r'["“”]([^"“”]*)["“”]', ' ', s)    # drop quoted nicknames
    s = re.sub(r'\(([^)]*)\)', ' ', s)
    s = s.replace('’', '').replace("'", '').replace('`', '')
    s = re.sub(r'[.,]', ' ', s)
    s = s.replace('-', ' ')
    toks = [t for t in s.split() if t]
    toks = [t for t in toks if t not in SUFFIX and len(t) > 1]
    return toks


def norm_key(name):
    return ' '.join(norm_tokens(name))


def last_token(name):
    t = norm_tokens(name)
    return t[-1] if t else ''


def first_token(name):
    t = norm_tokens(name)
    return t[0] if t else ''


def jaro(s1, s2):
    """Jaro similarity, as stringdist method='jw' with p=0 (distance = 1 - jaro)."""
    if s1 == s2:
        return 1.0
    l1, l2 = len(s1), len(s2)
    if l1 == 0 or l2 == 0:
        return 0.0
    win = max(max(l1, l2) // 2 - 1, 0)
    m1 = [False] * l1
    m2 = [False] * l2
    m = 0
    for i in range(l1):
        lo, hi = max(0, i - win), min(i + win + 1, l2)
        for j in range(lo, hi):
            if not m2[j] and s1[i] == s2[j]:
                m1[i] = m2[j] = True
                m += 1
                break
    if m == 0:
        return 0.0
    t = 0
    k = 0
    for i in range(l1):
        if m1[i]:
            while not m2[k]:
                k += 1
            if s1[i] != s2[k]:
                t += 1
            k += 1
    t /= 2
    return (m / l1 + m / l2 + (m - t) / m) / 3


def jw_dist(a, b):
    return 1 - jaro(a, b)


def load_ces(path):
    cols = (['caseid', 'tookpost', 'commonpostweight', 'immstat', 'inputstate', 'inputstate_post',
             'cdid118', 'cdid119', 'cdid118_post', 'cdid119_post', 'CC24_412', 'CC24_412_t']
            + [f'HouseCand{i}{t}{p}' for i in range(1, 6) for t in ['Name', 'Party'] for p in ['', '_post']])
    d = pd.read_parquet(path, columns=cols)
    return d


def analysis_sample(d):
    """tookpost == 2 ('Yes' per the value labels), drop immstat == 2 (rule 1)."""
    s = d[(d.tookpost == 2) & (d.immstat != 2)].copy()
    s['state'] = s.inputstate_post.map(FIPS)
    s['cd'] = s.cdid119_post.apply(lambda x: None if pd.isna(x) else (1 if int(x) == 0 else int(x)))
    for i in range(1, 6):
        for t in ['Name', 'Party']:
            for p in ['', '_post']:
                c = f'HouseCand{i}{t}{p}'
                s[c] = s[c].astype(object).map(clean_str)
    return s


def load_returns(path):
    r = pd.read_csv(path, low_memory=False)
    r['_row'] = r.index + 2  # 1-based file line incl. header
    r = r[(r.year == 2024) & (r.stage == 'GEN')].copy()
    r['cd'] = r.district.astype(int).replace({0: 1})
    r['party_simplified'] = r.party.map(simplify_party)
    r['kind'] = np.where(r.candidate.isin(NONVOTE), 'nonvote',
                np.where(r.candidate.isin(AGGREGATE), 'aggregate',
                np.where(r.candidate.isin(GARBLED), 'garbled', 'person')))
    return r


def aggregate_returns(r):
    """candidate_level_proportions(): sum votes by (state, district, candidate) across modes and
    party lines; party from the max-vote row. Denominator per rule 7: all candidate rows incl.
    write-in/scattering, excluding blank/void/over/under/exhausted rows."""
    rr = r[r.kind != 'nonvote']
    g = rr.groupby(['state', 'cd', 'candidate'], as_index=False).agg(
        votes=('candidatevotes', 'sum'), rows=('_row', lambda x: ';'.join(map(str, x))),
        writein=('writein', 'max'), kind=('kind', 'first'))
    top = (rr.sort_values('candidatevotes', ascending=False)
             .drop_duplicates(['state', 'cd', 'candidate'])[['state', 'cd', 'candidate', 'party', 'party_simplified']])
    g = g.merge(top, on=['state', 'cd', 'candidate'])
    tot = g.groupby(['state', 'cd']).votes.sum().rename('total')
    g = g.merge(tot, on=['state', 'cd'])
    g['share'] = g.votes / g.total
    g['rank'] = g.groupby(['state', 'cd']).votes.rank(ascending=False, method='first')
    return g
