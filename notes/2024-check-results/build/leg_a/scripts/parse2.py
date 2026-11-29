"""leg_a parsers, part 2: MA ME NH VT NC CT NY.

Usage: python -I parse2.py  -> work/part2_rows.csv, work/part2_checks.csv, work/part2_flags.csv
"""
import sys, os, re, io, zipfile, glob, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import warnings; warnings.filterwarnings("ignore")
import pandas as pd
from common import RAW, OUT, SCR, num, clean_ws, row, check

R, C, FLAGS = [], [], []
H, S = "State House", "State Senate"
TXT = SCR + "/text/returns/legislature/"


def last_first(n):
    n = clean_ws(n)
    if "," not in n:
        return n
    last, _, first = n.partition(",")
    first, last = first.strip(), last.strip()
    suf = ""
    for part in ("first", "last"):
        s = first if part == "first" else last
        m = re.match(r"^(.*?)\s+(Jr\.?|Sr\.?|II|III|IV|2nd)$", s)
        if m:
            suf = m.group(2)
            if part == "first":
                first = m.group(1)
            else:
                last = m.group(1)
    return clean_ws(f"{first} {last} {suf}")


# ---------------------------------------------------------------- MA
ORD = {"first": "1st", "second": "2nd", "third": "3rd"}


def ma_key(s):
    t = re.sub(r"[,]", " ", s.lower()).replace(" district", "").split()
    t = [ORD.get(x, x) for x in t if x not in ("and",)]
    return tuple(t)


def MA():
    old = pd.read_pickle(OUT + "old.pkl")
    old = old[(old.state == "Massachusetts") & (old.election_date.dt.year == 2022)]
    names = {}
    for off, pre in [(H, "Massachusetts House of Representatives "), (S, "Massachusetts State Senate ")]:
        for od in old[old.office == off].office_district.unique():
            nm = od.replace(pre, "")
            names.setdefault(off, {})[ma_key(nm)] = nm.replace(" District", "")
    tracker = pd.read_csv(SCR + "/raw/2024_returns/tracker.csv")
    for off, sub in [(H, "house"), (S, "senate")]:
        for f in sorted(glob.glob(RAW + f"MA/{sub}/*.csv")):
            rel = f[len(RAW):]
            base = os.path.basename(f)
            m = re.match(r"^MA_state(house|senate)_(.+)_(\d+)_precinct_sos\.csv$", base)
            raw_d, eid = m.group(2), m.group(3)
            key = ma_key(raw_d.replace("_", " "))
            dname = names[off].get(key)
            assert dname, (off, raw_d)
            url = f"https://electionstats.state.ma.us/elections/download/{eid}/precincts_include:1/"
            d = pd.read_csv(f, header=None, dtype=str)
            hdr = d.iloc[0].tolist(); parties = d.iloc[1].tolist()
            body = d.iloc[2:]
            tot = body[body[0].astype(str).str.strip().str.upper() == "TOTALS"]
            body = body[body[0].astype(str).str.strip().str.upper() != "TOTALS"]
            assert len(tot) == 1
            tot = tot.iloc[0]
            cand_sum = 0
            for k in range(3, len(hdr)):
                n = hdr[k]
                v = num(tot[k])
                assert body[k].map(num).fillna(0).sum() == (v or 0), (rel, n)
                if n in ("Blanks",):
                    blanks = v; continue
                if n == "Total Votes Cast":
                    tvc = v; continue
                cand_sum += v or 0
                if n == "All Others":
                    R.append(row("MA", off, dname, "All Others", "Write-In", v, url, rel,
                                 district=int(re.match(r"\d+", dname).group(0)) if re.match(r"\d+", dname) else None,
                                 note="'All Others' (write-ins) column of the official PD43 results"))
                    continue
                p = parties[k] if isinstance(parties[k], str) and parties[k].strip() else None
                R.append(row("MA", off, dname, clean_ws(n), p, v, url, rel,
                             district=int(re.match(r"\d+", dname).group(0)) if re.match(r"\d+", dname) else None))
            C.append(check("MA", off, dname, tvc - blanks, "MA PD43 TOTALS row: 'Total Votes Cast' minus 'Blanks' (precinct rows re-added and equal)"))


# ---------------------------------------------------------------- ME
def ME():
    for f, off, url in [("ME/ME_statehouse_district_sos.xlsx", H, "https://www.maine.gov/sos/sites/maine.gov.sos/files/content/assets/Rep-20to-20the-20Legislature-20FINAL-20--20Corrected.xlsx"),
                        ("ME/ME_statesenate_district_sos.xlsx", S, "https://www.maine.gov/sos/sites/maine.gov.sos/files/content/assets/State-20Senator-20FINAL.xlsx")]:
        d = pd.read_excel(RAW + f, header=None, dtype=str)
        hdr = None; body = []; dist = None
        NONCAND = {"Blank", "Blanks", "TBC", "TBD", "Total", "TOTAL"}
        for i in range(len(d)):
            r = d.iloc[i].tolist()
            c3 = r[3]
            is_total = any(isinstance(r[q], str) and r[q].strip().upper() == "TOTAL" for q in (0, 1, 2))
            if is_total:
                assert hdr is not None, (f, i)
                names, parties = hdr
                ctot = 0
                for k in range(3, len(names)):
                    n = names[k]
                    if not isinstance(n, str) or not n.strip():
                        continue
                    v = num(r[k])
                    colsum = sum((num(b[k]) or 0) for b in body)
                    assert colsum == (v or 0), (f, dist, n, colsum, v)
                    if n.strip() in NONCAND:
                        if n.strip() in ("TBC", "TBD"):
                            tbc = v
                        elif n.strip() in ("Blank", "Blanks"):
                            blank = v
                        continue
                    p = parties[k] if isinstance(parties[k], str) else None
                    nm = last_first(n)
                    if n.strip() == "Others":
                        R.append(row("ME", off, dist, "Write-ins", "Write-In", v, url, f, district=int(dist), note="'Others' column (write-ins)"))
                        ctot += v or 0
                        continue
                    wi = False
                    if re.search(r"write", n, re.I) or (p and re.search(r"write", p, re.I)):
                        wi = True
                    R.append(row("ME", off, dist, nm, p, v, url, f, district=int(dist),
                                 note=("Name reordered from 'Last, First' (source: '%s')" % clean_ws(n))))
                    ctot += v or 0
                C.append(check("ME", off, dist, tbc - blank, "ME TBC (total ballots cast) minus Blank on the district TOTAL row (town rows re-added and equal)"))
                hdr = None; body = []; dist = None
                continue
            # header block: a row whose col 3 is a candidate name (non numeric) followed by residence row and party row
            if isinstance(c3, str) and not re.match(r"^[\d,]+$", c3.strip()) and (pd.isna(r[0]) or str(r[0]).strip() == "DIST") and hdr is None:
                # find party row: first of the next 3 rows whose col3 contains a party word
                prow = None
                for q in (i + 2, i + 1, i + 3):
                    v = d.iat[q, 3]
                    if isinstance(v, str) and re.search(r"Republican|Democrat|Independ|Green|Libertarian|Unenrolled|Party|Candidate|Write", v):
                        prow = d.iloc[q].tolist(); break
                assert prow is not None, (f, i)
                names = r[:]
                # non-candidate labels can sit on the party row (e.g. 'Blank','TBC' one row lower)
                for k in range(3, len(names)):
                    if (not isinstance(names[k], str) or not names[k].strip()) and isinstance(prow[k], str) and prow[k].strip() in NONCAND:
                        names[k] = prow[k]; prow[k] = None
                hdr = (names, prow)
                continue
            if hdr is not None and isinstance(r[0], str) and re.match(r"^\d+$", r[0].strip()):
                dist = r[0].strip()
                body.append(r)
            elif hdr is not None and isinstance(r[2], str) and r[2].strip():
                body.append(r)   # UOCAVA rows etc.


# ---------------------------------------------------------------- NH
NH_URL = {
    "belknap": "https://www.sos.nh.gov/sites/g/files/ehbemt561/files/inline-documents/sonh/2024-ge-house-belknap.xls",
}


def NH():
    tr = pd.read_csv(SCR + "/raw/2024_returns/tracker.csv")
    urls = [u for u in tr[(tr.state == "NH") & (tr.office == "state_house")].source_url.iloc[0].split(";")]
    surl = tr[(tr.state == "NH") & (tr.office == "state_senate")].source_url.iloc[0]
    # Senate
    f = "NH/NH_statesenate_district_sos.xls"
    seen = set()
    for s, d in pd.read_excel(RAW + f, sheet_name=None, header=None, dtype=str).items():
        if d.shape[0] < 3 or d.shape[1] < 2:
            continue
        heads = [(i, int(re.search(r"District\s*(\d+)", x).group(1))) for i, x in enumerate(d[0].astype(str)) if re.search(r"State Senate District\s*\d+", x)]
        for b, (i, dist) in enumerate(heads):
            assert dist not in seen; seen.add(dist)
            end = heads[b + 1][0] if b + 1 < len(heads) else len(d)
            hdr = d.iloc[i + 1].tolist()
            body = d.iloc[i + 2:end]
            tl = body[body[0].astype(str).str.strip().str.upper().isin(["TOTALS", "TOTAL"])]
            body = body[~body[0].astype(str).str.strip().str.upper().isin(["TOTALS", "TOTAL"])]
            body = body[body[0].notna()]
            assert len(tl) == 1, (s, dist)
            tl = tl.iloc[0]
            for k in range(1, len(hdr)):
                n = hdr[k]
                if not isinstance(n, str) or not n.strip():
                    continue
                v = num(tl[k])
                assert body[k].map(num).fillna(0).sum() == (v or 0), (s, dist, n)
                if n.strip() in ("Undervotes", "Overvotes"):
                    continue
                if n.strip() == "Write-Ins":
                    R.append(row("NH", S, dist, "Write-ins", "Write-In", v, surl, f, district=dist, note="Aggregate 'Write-Ins' column"))
                    continue
                nm, _, p = n.rpartition(",")
                R.append(row("NH", S, dist, clean_ws(nm), p.strip(), v, surl, f, district=dist))
    assert seen == set(range(1, 25))
    # House
    for f in sorted(glob.glob(RAW + "NH/house/*")):
        rel = f[len(RAW):]
        cty = re.search(r"statehouse_(\w+)_sos", f).group(1)
        url = [u for u in urls if f"house-{cty}" in u]
        assert len(url) == 1, (cty, urls)
        url = url[0]
        for s, d in pd.read_excel(f, sheet_name=None, header=None, dtype=str).items():
            blocks = []
            for i in range(len(d)):
                m = re.match(r"\s*District\s*(No\.?)?\s*(\d+)\s*\((\d+)\)\s*(.*)$", str(d.iat[i, 0]))
                if m:
                    blocks.append((i, int(m.group(2)), int(m.group(3)), m.group(4).strip()))
            # recount blocks replace the earlier block for the same district
            recount_d = {b[1] for b in blocks if "RECOUNT" in b[3].upper()}
            for bi, (i, dist, seats, extra) in enumerate(blocks):
                is_rc_block = "RECOUNT" in extra.upper()
                if dist in recount_d and not is_rc_block:
                    FLAGS.append(dict(st="NH", what="original count superseded by RECOUNT FIGURES block", where=f"{cty} {dist}"))
                    continue
                end = blocks[bi + 1][0] if bi + 1 < len(blocks) else len(d)
                # a district block can hold several sub-tables (continuation header rows with an empty first cell).
                # Candidate columns belong to their own sub-table; the Undervotes/Overvotes/Write-Ins columns are
                # labelled only in the district header and their values can sit in any sub-table.
                subs = []; cur_h = d.iloc[i].tolist(); cur_b = []; cur_t = None
                for q in range(i + 1, end):
                    rr = d.iloc[q]
                    c0 = rr[0]
                    blank0 = pd.isna(c0) or not str(c0).strip()
                    vals = [x for x in rr.iloc[1:].tolist() if isinstance(x, str) and x.strip()]
                    if blank0 and not vals:
                        continue
                    if blank0 and any(num(x) is None for x in vals):
                        subs.append((cur_h, cur_b, cur_t)); cur_h = rr.tolist(); cur_b = []; cur_t = None
                        continue
                    if not blank0 and str(c0).strip().upper() in ("TOTALS", "TOTAL"):
                        cur_t = rr.tolist(); continue
                    cur_b.append(rr.tolist())
                subs.append((cur_h, cur_b, cur_t))
                dk = f"{cty.capitalize()} {dist}"
                h0 = subs[0][0]
                vecs = []
                for hdr, body, tl in subs:
                    vec = {}
                    for k in range(1, len(h0)):
                        colsum = sum((num(b[k]) or 0) for b in body)
                        anyv = any(num(b[k]) is not None for b in body) or (tl is not None and num(tl[k]) is not None)
                        if tl is not None:
                            v = num(tl[k])
                            assert colsum == (v or 0), (cty, dist, k, colsum, v)
                        else:
                            if len(body) > 1 and anyv:
                                FLAGS.append(dict(st="NH", what="multi-town sub-table without Totals row (summed)", where=dk))
                            v = colsum if anyv else None
                        vec[k] = v
                    vecs.append(vec)
                # labels: candidate labels per sub-table; non-candidate labels from the first header
                NONC = ("Undervotes", "Overvotes", "Write-Ins")
                def labels(hdr):
                    cols = []
                    for k in range(1, len(hdr)):
                        n = hdr[k]
                        if not isinstance(n, str) or not n.strip():
                            continue
                        if n.strip().upper() == "RECOUNT":
                            assert cols, (cty, dist)
                            cols[-1] = (cols[-1][0], k, True)
                            continue
                        cols.append((n.strip(), k, False))
                    return cols
                for si, (hdr, body, tl) in enumerate(subs):
                    for n, k, rc in labels(hdr):
                        note = None
                        if rc:
                            note = "Recount figures used (RECOUNT column)"
                        if is_rc_block:
                            note = "Recount figures used (RECOUNT FIGURES block supersedes the original count)"
                        if n in NONC:
                            if si > 0:
                                FLAGS.append(dict(st="NH", what="non-candidate label in continuation header", where=dk, value=n))
                                continue
                            got = [vv[k] for vv in vecs if vv.get(k) is not None]
                            if len(got) > 1:
                                FLAGS.append(dict(st="NH", what="non-candidate column has values in >1 sub-table (summed)", where=dk, value=f"{n} {got}"))
                            if n != "Write-Ins":
                                continue
                            v = sum(got) if got else 0.0
                            R.append(row("NH", H, dk, "Write-ins", "Write-In", v, url, rel, district=dist,
                                         note=("Aggregate 'Write-Ins' column" + ("; " + note if note else ""))))
                            continue
                        v = vecs[si][k]
                        assert v is not None, (dk, n)
                        mwi = re.match(r"^WRITE-IN\s+(.+)$", n)
                        if mwi:
                            R.append(row("NH", H, dk, clean_ws(mwi.group(1)), "Write-In", v, url, rel, district=dist,
                                         note="Named write-in column ('WRITE-IN' prefix removed)"))
                            continue
                        nm, _, p = n.rpartition(",")
                        assert nm, (cty, dist, n)
                        R.append(row("NH", H, dk, clean_ws(nm), p.strip(), v, url, rel, district=dist, note=note))
                FLAGS.append(dict(st="NH", what="seats", where=f"{cty.capitalize()} {dist}", value=seats))


# ---------------------------------------------------------------- VT
def VT():
    man = json.load(open(RAW + "VT/VT_legislature_download_manifest.json"))
    mf = {x["file_name"]: x for x in man["results"]}
    for off, sub in [(H, "house"), (S, "senate")]:
        files = sorted(glob.glob(RAW + f"VT/{sub}/*.csv"))
        for f in files:
            rel = f[len(RAW):]
            info = mf[f"{sub}/{os.path.basename(f)}"]
            dname = info["district"]
            url = info["contest_url"]
            d = pd.read_csv(f, header=None, dtype=str)
            names = d.iloc[0].tolist(); parties = d.iloc[1].tolist()
            tl = d[d[0].astype(str).str.startswith("State ")]
            tl = tl.iloc[0]
            # town rows re-add to district row
            towns = d[d[0] == "City/Town"]
            csum = 0
            for k in range(2, len(names)):
                n = names[k]
                if not isinstance(n, str):
                    continue
                v = num(tl[k])
                assert towns[k].map(num).fillna(0).sum() == (v or 0), (rel, n)
                if n == "Total Votes Cast":
                    tvc = v; continue
                if n.startswith("Total ") or n in ("Undervotes", "Overvotes"):
                    continue
                csum += v or 0
                if n == "Write-Ins":
                    R.append(row("VT", off, dname, "Write-ins", "Write-In", v, url, rel, note="Aggregate 'Write-Ins' column"))
                    continue
                p = parties[k] if isinstance(parties[k], str) else None
                note = None
                if p and re.search(r"Republican", p) and re.search(r"Democratic", p):
                    note = ("D+R cross-nominee (combined '%s' line, no separate line counts); coded with the first-listed party; "
                            "chamber excluded under the 1%% rule (skip row)" % p)
                R.append(row("VT", off, dname, clean_ws(n), p, v, url, rel, note=note))
            C.append(check("VT", off, dname, tvc, "VT 'Total Votes Cast' on the district row (town rows re-added and equal)"))
            FLAGS.append(dict(st="VT", what="seats", where=dname, value=info.get("seats")))


# ---------------------------------------------------------------- NC (certified PDF primary; precinct file cross-check)
def NC():
    url = "https://s3.amazonaws.com/dl.ncsbe.gov/State_Board_Meeting_Docs/2024-11-26/Canvass/Certification%20of%20State%20Jurisdiction%20Contests%20112624.pdf"
    f = "NC/NC_legislature_district_sos.pdf"
    L = open(TXT + "NC/NC_legislature_district_sos.txt", encoding="utf-8").read().replace("\x0c", "").split("\n")
    cur = None
    pat = re.compile(r"^(?P<nm>\S.*?)\s{2,}(?:(?P<p>[A-Z]{3})\s+)?(?P<t>[\d,]+)\s+[\d,]+\s+[\d,]+\s+[\d,]+\s+[\d,]+\s*$")
    for line in L:
        m = re.match(r"^(NC STATE SENATE|NC HOUSE OF REPRESENTATIVES) DISTRICT (\d+)\s{2,}(.*)$", line)
        rest = None
        if m:
            cur = (S if m.group(1) == "NC STATE SENATE" else H, int(m.group(2)))
            rest = m.group(3)
        elif cur and re.match(r"^\s{30,}\S", line):
            rest = line.strip()
        elif cur and line.strip() and not re.match(r"^\s{30,}", line) and not line.startswith(("Contest", "November", " ")):
            cur = None
        if cur and rest:
            if rest.strip() == "(Write-In)":
                # '(Write-In)' wrapped onto its own line: it belongs to the previous candidate line
                last = R[-1]
                assert last["st"] == "NC" and last["party"] is None, last
                last["party"] = "Write-In"; last["note"] = "Write-in candidate ('(Write-In)' suffix removed)"
                continue
            mm = pat.match(rest.strip())
            if not mm:
                continue
            nm = clean_ws(mm.group("nm")); p = mm.group("p")
            wi = "(Write-In)" in nm or nm.startswith("Write-In")
            if nm == "Write-In (Miscellaneous)":
                nm2, p = "Write-In (Miscellaneous)", "Write-In"
            elif wi:
                nm2, p = clean_ws(nm.replace("(Write-In)", "")), "Write-In"
            else:
                nm2 = nm
            R.append(row("NC", cur[0], cur[1], nm2, p, num(mm.group("t")), url, f, district=cur[1],
                         note=("Write-in candidate ('(Write-In)' suffix removed)" if wi and nm2 != "Write-In (Miscellaneous)" else None)))
    # precinct cross-check
    z = zipfile.ZipFile(RAW + "NC/NC_legislature_precinct_sos.zip")
    d = pd.read_csv(io.BytesIO(z.read("results_pct_20241105.txt")), sep="\t", dtype=str, encoding="latin-1",
                    usecols=["Contest Name", "Choice", "Choice Party", "Total Votes"])
    d = d[d["Contest Name"].str.match(r"^NC (STATE SENATE|HOUSE OF REPRESENTATIVES) DISTRICT", na=False)].copy()
    d["v"] = d["Total Votes"].map(num)
    g = d.groupby("Contest Name").v.sum()
    have = {(r_["office"], int(r_["dkey"])) for r_ in R if r_["st"] == "NC" and r_["votes"] is not None}
    purl = "https://www.ncsbe.gov/results-data/election-results/historical-election-results-data"
    gc = d.groupby(["Contest Name", "Choice", "Choice Party"], dropna=False).v.sum().reset_index()
    for cn, v in g.items():
        m = re.match(r"NC (STATE SENATE|HOUSE OF REPRESENTATIVES) DISTRICT (\d+)", cn)
        off, dist = (S if m.group(1) == "STATE SENATE" else H), int(m.group(2))
        if (off, dist) not in have:
            # the Nov 26 certification prints these contests without votes (recounts pending); use the final precinct file
            for _, rr in gc[gc["Contest Name"] == cn].iterrows():
                nm = clean_ws(rr.Choice); p = rr["Choice Party"] if isinstance(rr["Choice Party"], str) else None
                R[:] = [x for x in R if not (x["st"] == "NC" and x["office"] == off and x["dkey"] == str(dist) and x["votes"] is None)]
                R.append(row("NC", off, dist, nm, p, rr.v, purl, "NC/NC_legislature_precinct_sos.zip", district=dist,
                             note="The Nov 26, 2024 state certification lists this contest without votes (recount); votes summed from the NCSBE final precinct results file (results_pct_20241105.txt, Dec 3, 2024)"))
            FLAGS.append(dict(st="NC", what="contest filled from precinct file (no votes in Nov 26 certification)", where=f"{off} {dist}"))
            continue
        C.append(check("NC", off, dist, v, "NC precinct results file (results_pct_20241105.txt) contest sum"))


# ---------------------------------------------------------------- CT
def CT():
    url = "https://portal.ct.gov/-/media/sots/electionservices/statementofvote_pdfs/2024_statement_of_vote.pdf"
    f = "CT/CT_legislature_district_sos.pdf"
    L = open(TXT + "CT/CT_legislature_district_sos.txt", encoding="utf-8").read().replace("\x0c", "").split("\n")
    i = 0
    found = {H: set(), S: set()}
    while i < len(L):
        m = re.match(r"^\s*(Assembly|Senatorial) District\s+(\d+)\s*$", L[i])
        if not m:
            i += 1; continue
        off = H if m.group(1) == "Assembly" else S
        dist = int(m.group(2))
        j = i + 1; nonblank = []
        while j < len(L) and not L[j].strip().startswith("Total") and not re.match(r"^\s*(Assembly|Senatorial) District\s+\d+\s*$", L[j]):
            if L[j].strip():
                nonblank.append(j)
            j += 1
        assert L[j].strip().startswith("Total"), (off, dist)
        pl, nl = L[nonblank[0]], L[nonblank[1]]
        # column positions from the party line (right-aligned headers)
        def cells(s):
            return [(mm.start(), mm.end(), mm.group(0)) for mm in re.finditer(r"\S+(?: \S+)*", s)]
        pc, nc_, tc = cells(pl), cells(nl), cells(L[j])
        tots = [num(x[2]) for x in tc[1:]]
        assert len(pc) == len(nc_) == len(tots), (off, dist, pc, nc_, tc)
        # town rows: re-add
        sums = [0] * len(tots)
        for q in nonblank[2:]:
            parts = re.split(r"\s{2,}", L[q].strip())
            vals = [num(x) for x in parts[1:]]
            if len(vals) == len(tots) and all(v is not None for v in vals):
                sums = [a + b for a, b in zip(sums, vals)]
            else:
                FLAGS.append(dict(st="CT", what="town row not parsed", where=f"{off} {dist}", value=L[q].strip()))
        for (a, b, p), (_, _, n), v, sm in zip(pc, nc_, tots, sums):
            if sm != v:
                FLAGS.append(dict(st="CT", what="town rows do not re-add to Total", where=f"{off} {dist} {n}", value=f"{sm} vs {v}"))
            R.append(row("CT", off, dist, clean_ws(n), clean_ws(p), v, url, f, district=dist,
                         note=("Write-in line" if re.match(r"Write.?In", p, re.I) else None)))
        found[off].add(dist)
        i = j + 1
    assert found[H] == set(range(1, 152)) and found[S] == set(range(1, 37)), (len(found[H]), len(found[S]))


# ---------------------------------------------------------------- NY
NY_NAME_FIX = {"Michael A. OReilly": "Michael A. O'Reilly"}


def NY():
    url = "https://ny.elstats2.civera.com/eng/files/serve/476"
    f = "NY/NY_legislature_district_sboe.pdf"
    L = open(TXT + "NY/NY_legislature_district_sboe.txt", encoding="utf-8", errors="strict").read().replace("\x0c", "").split("\n")
    hdr = re.compile(r"^(State Senator|Member of Assembly) (\d+)\w\w (Senate|Assembly) District - General Election")
    i = 0
    found = {H: set(), S: set()}
    while i < len(L):
        m = hdr.match(L[i])
        if not m:
            i += 1; continue
        off = S if m.group(1) == "State Senator" else H
        dist = int(m.group(2))
        assert dist not in found[off]
        found[off].add(dist)
        j = i + 1
        seen, cand_tot, lines = {}, {}, []
        blank = void = tbc = None
        while j < len(L) and not hdr.match(L[j]):
            mm = re.match(r"^(.+?) \(([A-Z]{2,4})\)\s{2,}(.*)$", L[j])
            ns = [num(x) for x in re.findall(r"(?<![\w.])\d[\d,]*(?![\w.])", L[j])]
            if mm:
                name, party = mm.group(1).strip(), mm.group(2)
                cn_ = NY_NAME_FIX.get(name, name)
                if cn_ not in seen and len(ns) >= 2 and ns[-1] >= ns[-2]:
                    pt = ns[-2]; cand_tot[cn_] = ns[-1]; seen[cn_] = 1
                else:
                    pt = ns[-1]
                lines.append((name, party, pt))
            elif L[j].startswith("Blank"):
                blank = ns[-1]
            elif L[j].startswith("Void"):
                void = ns[-1]
            elif L[j].startswith("Scattering"):
                lines.append(("Scattering", "Write-In", ns[-1]))
            elif L[j].startswith("Total Votes by County"):
                tbc = ns[-1]
                break
            j += 1
        # checks: party lines per candidate (by canonical name) re-add to 'Total Votes by Candidate'
        canon = lambda n: NY_NAME_FIX.get(n, n)
        bycand = {}
        for n, p, v in lines:
            bycand[canon(n)] = bycand.get(canon(n), 0) + v
        for n, t in cand_tot.items():
            if bycand.get(canon(n)) != t:
                FLAGS.append(dict(st="NY", what="party-line sum != candidate total", where=f"{off} {dist} {n}", value=f"{bycand.get(canon(n))} vs {t}"))
        for n, p, v in lines:
            note = None
            if n in NY_NAME_FIX:
                note = "Name as printed on this line: '%s'; canonicalized to the candidate's main-line spelling (fusion rule 9)" % n
            if n == "Scattering":
                note = "Scattering (write-ins)"
            R.append(row("NY", off, dist, canon(n), p, v, url, f, district=dist, note=note))
        C.append(check("NY", off, dist, tbc - blank - void, "NY 'Total Votes by County' (district total) minus Blank and Void"))
        i = j
    assert found[H] == set(range(1, 151)) and found[S] == set(range(1, 64)), (len(found[H]), len(found[S]))


if __name__ == "__main__":
    for fn in [MA, ME, NH, VT, NC, CT, NY]:
        n0 = len(R)
        fn()
        print(fn.__name__, len(R) - n0)
    pd.DataFrame(R).to_csv(OUT + "work/part2_rows.csv", index=False)
    pd.DataFrame(C).to_csv(OUT + "work/part2_checks.csv", index=False)
    pd.DataFrame(FLAGS).to_csv(OUT + "work/part2_flags.csv", index=False)
    print(pd.DataFrame(FLAGS).groupby(["st", "what"]).size() if FLAGS else "no flags")
