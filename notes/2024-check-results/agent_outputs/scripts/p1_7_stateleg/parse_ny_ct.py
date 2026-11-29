"""Parse NY (NYSBOE) and CT (Statement of Vote) legislative text (pdftotext -layout) into long rows.

Usage: python -I parse_ny_ct.py <text_legislature_dir> <out_csv>
"""
import sys, re
import pandas as pd

T = sys.argv[1].rstrip("/") + "/"
OUT = sys.argv[2]
rows, issues = [], []


def nums(s):
    return [float(x.replace(",", "")) for x in re.findall(r"(?<![\w.])\d[\d,]*(?![\w.])", s)]


# ---------------- NY
f = "NY/NY_legislature_district_sboe.txt"
L = open(T + f, encoding="utf-8", errors="replace").read().replace("\x0c", "").split("\n")
hdr = re.compile(r"^(State Senator|Member of Assembly) (\d+)\w\w (Senate|Assembly) District - General Election")
i = 0
while i < len(L):
    m = hdr.match(L[i])
    if not m:
        i += 1; continue
    ch = "state_senate" if m.group(1) == "State Senator" else "state_house"
    dist = int(m.group(2))
    j = i + 1
    seen = {}
    cand_tot = {}
    while j < len(L) and not hdr.match(L[j]):
        mm = re.match(r"^(.+?) \(([A-Z]{2,4})\)\s{2,}(.*)$", L[j])
        if mm:
            name, party, rest = mm.group(1).strip(), mm.group(2), mm.group(3)
            ns = nums(rest)
            if name not in seen:
                pt = ns[-2] if len(ns) >= 2 else None
                cand_tot[name] = ns[-1] if ns else None
                seen[name] = 1
            else:
                pt = ns[-1] if ns else None
            rows.append(dict(state="NY", chamber=ch, district=dist, vote_for=1, candidate=name, party=party, votes=pt, special=False, src=f + f":{j+1}"))
        elif L[j].startswith(("Blank", "Void", "Scattering")):
            ns = nums(L[j])
            if L[j].startswith("Scattering"):
                rows.append(dict(state="NY", chamber=ch, district=dist, vote_for=1, candidate="Scattering", party="Write-in", votes=ns[-1] if ns else None, special=False, src=f + f":{j+1}"))
        elif L[j].startswith("Total Votes by County"):
            break
        j += 1
    # validate party-line sums vs candidate totals
    sub = pd.DataFrame([r for r in rows if r["state"] == "NY" and r["chamber"] == ch and r["district"] == dist and r["candidate"] != "Scattering"])
    if len(sub):
        for nm, g in sub.groupby("candidate"):
            if cand_tot.get(nm) is not None and abs(g.votes.sum() - cand_tot[nm]) > 0.5:
                issues.append(f"NY {ch} {dist} {nm}: party-line sum {g.votes.sum()} != candidate total {cand_tot[nm]} ({f}:{i+1})")
    i = j

# ---------------- CT
f = "CT/CT_legislature_district_sos.txt"
L = open(T + f, encoding="utf-8", errors="replace").read().replace("\x0c", "").split("\n")
i = 0
while i < len(L):
    m = re.match(r"^Election Results for State (Senator|Representative)\s*$", L[i])
    if not m:
        i += 1; continue
    ch = "state_senate" if m.group(1) == "Senator" else "state_house"
    # find district line
    j = i + 1
    while j < len(L) and not re.search(r"(Assembly|Senatorial) District\s+(\d+)", L[j]):
        j += 1
    dist = int(re.search(r"District\s+(\d+)", L[j]).group(1))
    k = j + 1
    nonblank = []
    while k < len(L) and not L[k].strip().startswith("Total") and not L[k].startswith("Election Results for"):
        if L[k].strip():
            nonblank.append(k)
        k += 1
    if k >= len(L) or not L[k].strip().startswith("Total"):
        issues.append(f"CT {ch} {dist}: no Total line ({f}:{j+1})"); i = k; continue
    party_line, name_line = L[nonblank[0]], L[nonblank[1]]
    parties = [p for p in re.split(r"\s{2,}", party_line.strip()) if p]
    names = [p for p in re.split(r"\s{2,}", name_line.strip()) if p]
    tots = nums(L[k])
    if not (len(parties) == len(names) == len(tots)):
        issues.append(f"CT {ch} {dist}: column mismatch parties={parties} names={names} totals={tots} ({f}:{k+1})")
    for p, n, v in zip(parties, names, tots):
        rows.append(dict(state="CT", chamber=ch, district=dist, vote_for=1, candidate=n, party=p, votes=v, special=False, src=f + f":{k+1}"))
    i = k

df = pd.DataFrame(rows)
df.to_csv(OUT, index=False)
print(df.groupby(["state", "chamber"]).district.nunique())
print(len(issues), "issues")
for s in issues[:60]:
    print(s)
open(OUT.replace(".csv", "_issues.txt"), "w").write("\n".join(issues))
