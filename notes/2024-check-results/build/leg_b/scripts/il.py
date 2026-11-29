import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from ordinals import ordinal_to_int
URL = "https://www.elections.il.gov/DocDisplay.aspx?doc=Downloads/ElectionOperations/VoteTotals/2024/ByCandidate/2024GEOfficialVote.pdf"
b = Builder("IL", URL)
L = open(f"{TXT}/IL_legislature_county_sbe.txt", encoding="utf-8").read().splitlines()
cand = re.compile(r"^\s+(?:\(Won\))?\s*(\S.*?)\s{2,}([A-Z]{2,4})\s+([\d,]+)\s+(?:[\d.]+|< \.01)%\s*$")
wi = re.compile(r"^\s+(?:\(Won\))?\s*(\S.*?)\s{2,}([\d,]+)\s+(?:[\d.]+|< \.01)%\s+W-I\s*$")
county = re.compile(r"^([A-Za-z][A-Za-z .'\-]*?)\s{2,}([\d,]+)\((?:[A-Z-]{2,4}|W-I)\)\s+(.*)$")
county0 = re.compile(r"^([A-Za-z][A-Za-z .'\-]*?)\s{2,}(0|TIE|-)\s+(.*)$")
EXTRA = {"WCP": "Working Class"}
skipped = []
i = 0; cur = None; cands = []; csum = None; stop_words = ("REPRESENTATIVE IN CONGRESS", "REGIONAL SUPERINTENDENT", "JUDGE", "TRUSTEES")
def flush():
    global cur, cands, csum
    if cur and cands:
        for (n, p, ps, v) in cands:
            b.add(cur[0], cur[1], n, p, ps, v)
        # county-sum check
        if csum is not None:
            tots = [c[3] for c in cands]
            if csum != tots:
                print("COUNTY-SUM MISMATCH", cur, tots, csum)
            else:
                b.set_total(cur[0], cur[1], sum(tots))
    cur = None; cands = []; csum = None
while i < len(L):
    s = L[i].strip()
    if s in ("STATE SENATOR", "REPRESENTATIVE IN THE GENERAL ASSEMBLY"):
        flush()
        office = "State Senate" if s == "STATE SENATOR" else "State House"
        j = i + 1
        while not L[j].strip(): j += 1
        dl = L[j].strip()
        m = re.match(r"(.+?)\s+(LEGISLATIVE|REPRESENTATIVE) DISTRICT$", dl)
        dnum = ordinal_to_int(m.group(1))
        k = j + 1
        while not L[k].strip(): k += 1
        if "unexpired" in L[k].lower():
            skipped.append((office, dnum, L[k].strip())); cur = None; i = k + 1; continue
        cur = (office, dnum); i = j + 1; continue
    if any(s.startswith(w) for w in stop_words) or (s.isupper() and "DISTRICT" in s and cur and not cands):
        pass
    if cur is not None:
        if any(s.startswith(w) for w in stop_words):
            flush(); i += 1; continue
        m = cand.match(L[i])
        if m and csum is None:
            p = m.group(2); cands.append((m.group(1), p, simp(p, EXTRA), int(m.group(3).replace(",", "")))); i += 1; continue
        m = wi.match(L[i])
        if m and csum is None:
            cands.append((m.group(1), "W-I", "Write-In", int(m.group(2).replace(",", "")))); i += 1; continue
        if s.startswith("COUNTY") and "PLURALITY" in s:
            csum = [0] * len(cands); i += 1; continue
        if csum is not None and s:
            m = county.match(s) or county0.match(s)
            if m:
                nums = [int(x.replace(",", "")) for x in m.group(3).split()]
                if len(nums) != len(cands): print("COLS?", cur, s)
                else: csum = [a + b_ for a, b_ in zip(csum, nums)]
            elif re.fullmatch(r"\d+", s):
                pass
    i += 1
flush()
print("skipped unexpired:", skipped)
rows, bad = b.write()
