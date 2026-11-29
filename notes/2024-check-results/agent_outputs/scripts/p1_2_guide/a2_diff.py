import sys, re, difflib, csv
g = {y: open(f"{sys.argv[1]}/guide{y}.txt", encoding='utf-8', errors='replace').read().split('\f') for y in (2024, 2022, 2020)}
rng = {2024: (6, 18), 2022: (6, 17), 2020: (6, 18)}
skip_pages = {2024: set(range(8, 14)), 2022: set(range(7, 13)), 2020: set(range(7, 13))}
def sents(y):
    out = []
    a, b = rng[y]
    for p in range(a, b+1):
        if p in skip_pages[y]: continue
        t = g[y][p-1]
        lines = [l for l in t.split('\n') if not re.fullmatch(r'\s*\d+\s*', l)]
        t = ' '.join(l.strip() for l in lines)
        t = re.sub(r'-\s+(?=[a-z])', '', t)  # dehyphenate
        t = re.sub(r'\s+', ' ', t)
        for s in re.split(r'(?<=[.!?])\s+(?=[A-Z“"(])', t):
            s = s.strip()
            if len(s) > 25: out.append((p, s))
    return out
def norm(s): return re.sub(r'[^a-z0-9 ]', '', s.lower())
S24, S22, S20 = sents(2024), sents(2022), sents(2020)
def best(s, pool):
    n = norm(s); bp, bs, br = None, None, 0
    for p, t in pool:
        r = difflib.SequenceMatcher(None, n, norm(t)).ratio()
        if r > br: bp, bs, br = p, t, r
    return bp, bs, br
w = csv.writer(open(sys.argv[2], 'w', newline=''))
w.writerow(['p2024', 'sentence2024', 'numbers_years', 'best2022_page', 'ratio2022', 'best2022', 'best2020_page', 'ratio2020', 'best2020', 'status'])
for p, s in S24:
    p22, s22, r22 = best(s, S22); p20, s20, r20 = best(s, S20)
    nums = ';'.join(re.findall(r'\b\d[\d,\.]*\b', s))
    m = max(r22, r20)
    st = 'identical' if m >= 0.995 else ('near-identical' if m >= 0.9 else ('edited' if m >= 0.7 else 'new'))
    w.writerow([p, s, nums, p22, round(r22, 3), s22, p20, round(r20, 3), s20, st])
