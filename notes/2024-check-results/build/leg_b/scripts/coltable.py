"""Generic column-table reader over pdftotext -bbox words."""
import re, collections
from bbox import pages
num = re.compile(r"^[\d,]+$")
def line_stream(pdf, page_filter=None, ygrid=2.0):
    out = []
    for pi, ws in enumerate(pages(pdf)):
        if page_filter and not page_filter(" ".join(w["t"] for w in ws)): continue
        ws = sorted(ws, key=lambda w: w["y0"])
        cur = []; y0 = None
        for w in ws:
            if cur and w["y0"] - y0 > ygrid:
                out.append((pi, y0, sorted(cur, key=lambda w: w["x0"]))); cur = []
            if not cur: y0 = w["y0"]
            cur.append(w)
        if cur: out.append((pi, y0, sorted(cur, key=lambda w: w["x0"])))
    return out
def text(l): return " ".join(w["t"] for w in l[2])
def read_table(lines, i, total_label="Total", first_word_ok=None):
    """lines[i] is the contest header. Returns (names_by_col[list of str], totals[list of int], county_sums, next_i)."""
    j = i + 1; hdr = []
    while not (len(lines[j][2]) >= 2 and num.match(lines[j][2][-1]["t"]) and not num.match(lines[j][2][0]["t"])):
        hdr += lines[j][2]; j += 1
    k = j
    while not text(lines[k]).startswith(total_label): k += 1
    tv = [w for w in lines[k][2] if num.match(w["t"])]
    cent = [(w["x0"] + w["x1"]) / 2 for w in tv]
    cols = [[] for _ in tv]
    for w in hdr:
        if w["t"] in ("County",): continue
        cx = (w["x0"] + w["x1"]) / 2
        cols[min(range(len(tv)), key=lambda q: abs(cent[q] - cx))].append(w)
    names = []
    for cw in cols:
        cw.sort(key=lambda w: (round(w["y0"] / 3), w["x0"]))
        names.append(" ".join(w["t"] for w in cw))
    sums = [0] * len(tv)
    for r in lines[j:k]:
        for w in r[2]:
            if num.match(w["t"]):
                q = min(range(len(tv)), key=lambda q: abs(tv[q]["x1"] - w["x1"]))
                sums[q] += int(w["t"].replace(",", ""))
    return names, [int(w["t"].replace(",", "")) for w in tv], sums, k + 1
