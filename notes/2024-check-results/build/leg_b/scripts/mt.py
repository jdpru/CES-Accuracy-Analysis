import sys, os, re, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
URL = "https://sosmt.gov/wp-content/uploads/wpfd/preview_files/2024-General-Election-Report-State-Canvass-Legislative%2874db7c6e7c2b43e307ba6bc4818e74d7%29.pdf"
URL_WI = "https://sosmt.gov/wp-content/uploads/wpfd/preview_files/2024-General-Election-Report-State-Canvass-Write-in(227889fbc1fb4a50d87c361b13489beb).pdf"
URL_RC = "https://sosmt.gov/wp-content/uploads/wpfd/preview_files/2024-General-Election-Legislative-HD-57-Recount-Report(3dec3407148ccbc0c48bad5418f5204a).pdf"
b = Builder("MT", URL)
L = open(f"{TXT}/MT_stateleg_district_sos.txt", encoding="utf-8").read().splitlines()
hdr = re.compile(r"^\s+(HD|SD) (\d+)\s")
pl = re.compile(r"^(Democratic|Republican|Libertarian|Independent|Green)\s+([\d\s]+)$")
PM = {"Democratic": "Democrat", "Republican": "Republican", "Libertarian": "Libertarian", "Independent": "Independent/Nonpartisan", "Green": "Green"}
cur = None; cands = []; multi = []; nsum = 0
def flush():
    global cands
    for (p, v, nl) in cands:
        name = " ".join(nl)
        # cell wraps: a space where the word wrapped at a space; joined where a long word was broken (checked on page images)
        name = {"PHILLIPSSULL IVAN": "PHILLIPSSULLIVAN", "LEATHERBARR OW": "LEATHERBARROW", "GREENDORFE R": "GREENDORFER",
                "COLAFRANCES CO": "COLAFRANCESCO", "TOMASZEWSK I": "TOMASZEWSKI", "SEEKINS- CROWE": "SEEKINS-CROWE",
                "DURBIN- WILLIAMS": "DURBIN-WILLIAMS"}.get(name, name)
        if len(nl) > 1: multi.append((cur, nl, name))
        b.add(cur[0], cur[1], name, p, PM[p], v, note="candidate surname as printed in the MT legislative canvass")
    cands = []
for ln in L:
    m = hdr.match(ln)
    if m:
        if cur: flush()
        cur = ("State House" if m.group(1) == "HD" else "State Senate", str(int(m.group(2)))); b.contest(*cur); continue
    if cur is None: continue
    m = pl.match(ln)
    if m:
        nums = [int(x) for x in m.group(2).split()]
        if len(nums) > 1 and sum(nums[:-1]) != nums[-1]: print("COUNTY SUM", cur, ln)
        else: nsum += 1
        cands.append([m.group(1), nums[-1], []]); continue
    s = ln.strip()
    if cands and s and re.fullmatch(r"[A-Z'\-\. ]+", s) and "MONTANA" not in s and "CANVASS" not in s:
        cands[-1][2].append(s); continue
    if not s and cands and cands[-1][2]:
        pass
flush()
print("party lines with county sum == total:", nsum)
for x in multi: print("MULTILINE", x)
# write-ins (abstract of write-in votes)
for d, nm, v in [("22", "James G Whitaker", 34), ("33", "Kathy Hoiland", 263), ("41", "rae peppers", 1)]:
    b.add("State House", d, nm, "Write-In", "Write-In", v, note="from the MT Abstract of Write-In Votes", source_url=URL_WI)
# HD57 recount replaces original canvass numbers
c = b.contests[("State House", "57")]
for r in c["rows"]:
    if r["candidate"] == "MALONE": assert r["votes"] == 3783; r["votes"] = 3785.0
    elif r["candidate"] == "ROSENZWEIG": assert r["votes"] == 3803; r["votes"] = 3802.0
    else: raise SystemExit("HD57?")
    r["note"] = "recount total (HD57 State Canvass - Recount: original 3783 R / 3803 D)"
c["source_url"] = URL_RC
rows, bad = b.write()
print(collections.Counter(r["party_original"] for r in rows))
