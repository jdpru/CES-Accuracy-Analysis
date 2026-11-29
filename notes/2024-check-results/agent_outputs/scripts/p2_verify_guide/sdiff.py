import re, sys, difflib
def norm(t):
    t = re.sub(r'-\n(?=[a-z])', '', t)
    t = re.sub(r'\s+', ' ', t)
    return t
def section(path, start, end):
    t = open(path).read()
    i = t.index(start, t.index(start)+1) if t.count(start)>1 else t.index(start)
    j = t.index(end, i)
    return norm(t[i:j])
def sents(t):
    return [s.strip() for s in re.split(r'(?<=[.)])\s+(?=[A-Z])', t) if len(s.strip())>15]
g = {y: section(f'{sys.argv[1]}/guide{y}.txt', 'Sampling Frame and Matching', 'Variable name') for y in (2020,2022,2024)}
s20, s22 = sents(g[2020]), sents(g[2022])
for s in sents(g[2024]):
    b20 = max(s20, key=lambda x: difflib.SequenceMatcher(None, s, x).ratio())
    b22 = max(s22, key=lambda x: difflib.SequenceMatcher(None, s, x).ratio())
    r20 = difflib.SequenceMatcher(None, s, b20).ratio(); r22 = difflib.SequenceMatcher(None, s, b22).ratio()
    print(f'[20:{r20:.3f} 22:{r22:.3f}] {s[:150]}')
    if r20 < 1 and r20 >= r22: print('     2020>', b20[:150])
    elif r22 < 1: print('     2022>', b22[:150])
