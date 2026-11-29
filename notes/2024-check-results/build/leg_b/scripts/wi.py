import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from bbox import pages
SRC = {"State Senate": ("WI/WI_statesenate_county_wec.pdf", "https://web.archive.org/web/20260702163343/https://elections.wi.gov/sites/default/files/documents/County%20by%20County%20Report_State%20Senate.pdf"),
       "State House": ("WI/WI_statehouse_county_wec.pdf", "https://web.archive.org/web/20260702163343/https://elections.wi.gov/sites/default/files/documents/County%20by%20County%20Report_Assembly.pdf")}
b = Builder("WI", None)
num = re.compile(r"^[\d,]+$")
for office, (f, url) in SRC.items():
    cur = None
    for ws in pages(f"{RAW}/{f}"):
        # header
        txt = " ".join(w["t"] for w in ws)
        m = re.search(r"(STATE SENATOR|REPRESENTATIVE TO THE ASSEMBLY|ASSEMBLY\w*) DISTRICT (\d+)", txt)
        if not m: print("no hdr", txt[:200]); continue
        dist = int(m.group(2))
        hy = [w for w in ws if w["t"] == "DISTRICT"][0]["y1"]
        # rows: group words by y (horizontal text only)
        PCODES = {"DEM", "REP", "IND", "NP", "LIB", "GRN", "CON"}
        datarows_y = sorted({round(w["y0"]) for w in ws if re.fullmatch(r"[\d,]+", w["t"]) and w["y0"] > hy})
        first_data_y = datarows_y[0] - 1
        hdrw = [w for w in ws if hy < w["y0"] and w["y1"] < first_data_y + 1]
        plabels = [w for w in hdrw if w["t"] in PCODES and (w["x1"] - w["x0"]) > (w["y1"] - w["y0"])]
        vert = [w for w in hdrw if w not in plabels]
        horiz = [w for w in ws if w["y0"] >= first_data_y]
        rows = {}
        for w in horiz:
            rows.setdefault(round(w["y0"]), []).append(w)
        tot_row = None
        for y, r in rows.items():
            r.sort(key=lambda w: w["x0"])
            if r[0]["t"] == "Office" and r[1]["t"] == "Totals:":
                tot_row = [w for w in r[2:]]
        # also allow the multi-page case: only page with Office Totals counts
        if tot_row is None:
            print("no totals on page", office, dist); continue
        cols = [(w["x0"], w["x1"], int(w["t"].replace(",", ""))) for w in tot_row]
        # cluster vertical words into columns by x gaps
        vert.sort(key=lambda w: w["x0"])
        clusters = []
        for w in vert:
            if clusters and w["x0"] - clusters[-1][-1]["x1"] < 6:
                clusters[-1].append(w)
            else:
                clusters.append([w])
        def name_of(cl):
            # lines = distinct x; reading order: right-most line first; within a line bottom-to-top
            lines = {}
            for w in cl: lines.setdefault(round(w["x0"]), []).append(w)
            out = []
            for x in sorted(lines, reverse=True):
                out += [w["t"] for w in sorted(lines[x], key=lambda w: w["y0"])]
            return re.sub(r"(\w)- (\w)", r"\1-\2", " ".join(out))
        names = [n for n in (name_of(cl) for cl in clusters) if n not in ("County", "Total Votes Cast")]
        # columns: cols[0] total votes cast; cols[1..] candidates incl. SCATTERING (last)
        ccols = cols[1:]
        if len(names) != len(ccols):
            print("NAME/COL COUNT", office, dist, names, cols); continue
        totcast = cols[0][2]
        b.contest(office, dist, source_url=url)
        for nm, (x0, x1, v) in zip(names, ccols):
            cx = (x0 + x1) / 2
            if nm == "SCATTERING":
                b.add(office, dist, "Scattering", "SCATTERING", "Write-In", v); continue
            pl = [w["t"] for w in plabels if abs((w["x0"] + w["x1"]) / 2 - cx) < 20]
            p = pl[0] if pl else "NONE"
            ps = {"DEM": "Democrat", "REP": "Republican", "LIB": "Libertarian", "IND": "Independent/Nonpartisan", "NP": "Independent/Nonpartisan", "NONE": "Independent/Nonpartisan"}.get(p) or simp(p)
            if "(Write-in)" in nm:
                b.add(office, dist, nm.replace("(Write-in)", "").strip(), f"{p} (Write-in)", "Write-In", v); continue
            b.add(office, dist, nm, p if p != "NONE" else "(no party label)", ps, v)
        b.set_total(office, dist, totcast)
rows, bad = b.write()
import collections
print(collections.Counter(r["party_original"] for r in rows))
