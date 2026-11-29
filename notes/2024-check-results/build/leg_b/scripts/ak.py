import sys, os, re, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
URL = "https://www.elections.alaska.gov/results/24GENR/ElectionSummaryReport.pdf"
URL_RC = "https://www.elections.alaska.gov/results/24GENR/ElectionSummaryReport-Recount-Result.pdf"
b = Builder("AK", URL)
PM = {"DEM": "Democrat", "REP": "Republican", "LIB": "Libertarian", "NON": "Independent/Nonpartisan", "UND": "Independent/Nonpartisan",
      "AIP": "Alaskan Independence", "VET": "Veterans Party Of Alaska", "CON": "Constitution"}
def parse(fn, url, only=None):
    L = open(f"{TXT}/{fn}", encoding="utf-8").read().splitlines()
    hdr = re.compile(r"^(House|Senate) District ([0-9]+|[A-T])\s*$")
    cand = re.compile(r"^(\S.*?)\s{2,}([A-Z]{3})\s+([\d,]+)\s+[\d.]+%\s*$")
    wi = re.compile(r"^Write-in\s+([\d,]+)\s+[\d.]+%\s*$")
    tot = re.compile(r"^Total Votes\s+([\d,]+)")
    cur = None; got = {}; pend = None
    for ln in L:
        m = hdr.match(ln)
        if m:
            cur = ("State House" if m.group(1) == "House" else "State Senate", m.group(2))
            if only and cur not in only: cur = None; continue
            got[cur] = []; continue
        if cur is None: continue
        if re.match(r"^[A-Z][a-z].*(Precincts|District|Proposition|Judge)", ln) and not ln.startswith("Precincts"): cur = None; continue
        m = cand.match(ln)
        if m: got[cur].append((m.group(1), m.group(2), int(m.group(3).replace(",", "")))); pend = None; continue
        m = re.match(r"^\s+([A-Z]{3})\s+([\d,]+)\s+[\d.]+%\s*$", ln)
        if m and pend:
            got[cur].append((pend, m.group(1), int(m.group(2).replace(",", "")))); pend = None; continue
        if re.match(r"^[A-Z][^\d]*$", ln) and not ln.startswith(("Candidate", "Write-in", "Total", "Times", "Precincts")):
            pend = ln.strip(); continue
        if re.match(r'^"[^\d]*"\s*$', ln) and got[cur]:
            n, pp, vv = got[cur][-1]; got[cur][-1] = (n + " " + ln.strip(), pp, vv); continue
        m = wi.match(ln)
        if m: got[cur].append(("Write-in", "Write-in", int(m.group(1).replace(",", "")))); continue
        m = tot.match(ln)
        if m: got[cur].append(("__TOTAL__", None, int(m.group(1).replace(",", "")))); cur = None
    return got
main = parse("AK_stateleg_district_sos.txt", URL)
rc = parse("AK_statehouse_recount_sos.txt", URL_RC)
print("recount contests:", list(rc))
for key, rows in main.items():
    note = None; url = URL
    if key in rc:
        print("REPLACE with recount", key, rows, "->", rc[key]); rows = rc[key]; url = URL_RC
        note = "official recount result (Dec 2024) replaces the original summary"
    b.contest(key[0], key[1], source_url=url, note=note)
    for nm, p, v in rows:
        if nm == "__TOTAL__": b.set_total(key[0], key[1], v); continue
        if nm == "Write-in": b.add(key[0], key[1], "Write-in", "Write-in", "Write-In", v); continue
        name = (nm.split(", ", 1)[1] + " " + nm.split(", ", 1)[0]) if ", " in nm else nm
        b.add(key[0], key[1], name, p, PM[p], v)
rows, bad = b.write()
print(collections.Counter(r["party_original"] for r in rows))
