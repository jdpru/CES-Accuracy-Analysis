"""Independent parse of the NY SBOE certified legislative PDF text.
Usage: python -I ny_parse.py <NY_legislature_district_sboe.txt> <outcsv>
Per line: label, county values..., party total, [candidate total].
Party total located as first j with sum(v[:j]) == v[j]."""
import re, sys, csv
txt = open(sys.argv[1], encoding='utf-8', errors='replace').read().splitlines()
hdr = re.compile(r'^(State Senator|Member of Assembly|Representative in Congress)\s+(\d+)\w*\s+(Senate|Assembly|Congressional) District - General')
num = re.compile(r'\d[\d,]*')
rows = []; problems = []
cur = None
for i, line in enumerate(txt, 1):
    if 'General Election - November' in line and not hdr.match(line.strip()):
        cur = None; continue
    m = hdr.match(line.strip())
    if m:
        cur = (m.group(1), int(m.group(2))); continue
    if cur is None: continue
    s = line.rstrip()
    m2 = re.match(r'^(\S.*?)\s{2,}(\d[\d,]*(?:\s+\d[\d,]*)*)\s*$', s)
    if not m2: continue
    label = m2.group(1).strip()
    if label.startswith('Candidate Name') or label.startswith('Page'): continue
    v = [int(x.replace(',', '')) for x in num.findall(m2.group(2))]
    j = None
    for k in range(1, len(v)):
        if sum(v[:k]) == v[k] and k >= len(v) - 2:
            j = k
    if j is None:
        problems.append((i, cur, label, v))
        if len(v) > 3: continue
        j = 1 if len(v) >= 2 else 0
    pm = re.match(r'^(.*)\((\w[\w\- ]*)\)$', label)
    if pm:
        cand, party = pm.group(1).strip(), pm.group(2)
    else:
        cand, party = label, ''
    rows.append(dict(office=cur[0], district=cur[1], label=label, candidate=cand, party=party,
                     party_total=v[j], cand_total=(v[j+1] if len(v) > j+1 else ''), line=i))
with open(sys.argv[2], 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print('rows', len(rows), 'problems', len(problems))
for p in problems[:30]: print('PROB', p)
