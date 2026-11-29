import sys, os, re, csv, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from ia_read import read
URL = "https://electionresults.iowa.gov/IA/122322/356043/reports/detailxls.zip"
PURL = "https://electionresults.iowa.gov/IA/122322/356043/reports/summary.zip"
b = Builder("IA", URL)
d = read(f"{OUT}/unz/IA/detail.xls")
# party labels from the same official results system's summary.csv
party = {}
summ = {}
for r in csv.DictReader(open(f"{DL}/IA/summary_unz/summary.csv", encoding="utf-8-sig")):
    m = re.match(r"(State Senator|State Representative) District (\d+) \(Vote For 1\)", r["contest name"])
    if m:
        key = (m.group(1), m.group(2), r["choice name"])
        party[key] = r["party name"]; summ[key] = int(r["total votes"])
PM = {"DEM": "Democrat", "REP": "Republican", "LIB": "Libertarian", "PSL": "Party For Socialism And Liberation",
      "SOC": "Socialist", "WTP": "We The People", "": None}
nchk = 0
for nm, rows in d.items():
    if not rows or not rows[0] or not rows[0][0]: continue
    m = re.match(r"(State Senator|State Representative) District (\d+) \( 1\)", rows[0][0])
    if not m: continue
    if "unexpired" in rows[0][0].lower() or "special" in rows[0][0].lower(): print("SKIP", rows[0][0]); continue
    office = "State Senate" if m.group(1) == "State Senator" else "State House"; dist = m.group(2)
    names = rows[1]; hdr = rows[2]; tot = [r for r in rows if r and r[0] == "Total:"][0]
    b.contest(office, dist, source_url=URL + "; https://sos.iowa.gov/elections/pdf/2024/general/canvsummary.pdf", note=("Kayla Koether (984 votes, Winneshiek only, in the 12/16/2024 results export) left out: not in the certified 12/02/2024 state canvass" if (office, dist) == ("State House", "63") else None))
    for c, n in enumerate(names):
        if not n: continue
        v = int(tot[c + 2]); assert hdr[c + 2] == "Total Votes"
        key = (m.group(1), dist, n)
        p = party[key]
        if summ[key] != v: print("SUMMARY MISMATCH", key, v, summ[key])
        else: nchk += 1
        if n == "Kayla Koether" and dist == "63":
            print("DROP Koether HD63 (984 Winneshiek votes; not in the certified 12/02/2024 state canvass)"); continue
        if n == "Write-in":
            b.add(office, dist, "Write-in", "Write-in", "Write-In", v)
        else:
            if p == "":
                b.add(office, dist, n, "(no party label)", "Independent/Nonpartisan", v,
                      note="no party printed in the certified IA state canvass summary (12/02/2024) or the results summary.csv; coded Independent/Nonpartisan")
            else:
                b.add(office, dist, n, p, PM[p], v, note="party label from the IA SoS results summary.csv (election 122322), matches the certified canvass summary")
    b.set_total(office, dist, int(tot[-1]) - (984 if (office, dist) == ("State House", "63") else 0))
print("candidate totals matching summary.csv:", nchk)
rows, bad = b.write()
print(collections.Counter(r["party_original"] for r in rows))
