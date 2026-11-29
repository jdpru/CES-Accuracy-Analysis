"""Parse MA 2024 primary search pages (electionstats PD43) and find candidates who won both the D and R primaries."""
import re, html, glob, sys
import pandas as pd
D = sys.argv[1]
recs = []
for f in sorted(glob.glob(D + "/ma_*_*.html")):
    office = "State House" if "_8_" in f else "State Senate"
    s = open(f, encoding="utf-8").read()
    for m in re.finditer(r'<tr id="election-id-(\d+)" class="election_item[^"]*">(.*?)<!--// END tr#election-id', s, re.S):
        eid, blk = m.group(1), m.group(2)
        tds = re.findall(r'<td class="[^"]*"[^>]*>([^<]*)</td>', blk)
        dist, stage = html.unescape(tds[2]).strip(), html.unescape(tds[3]).strip()
        for c in re.finditer(r'<tr class="([^"]*)">\s*<td class="candidate"><div class="name">(?:<a[^>]*>)?([^<]+)(?:</a>)?</div>.*?<div class="party">([^<]*)</div>\s*</td>\s*<td class="number">([^<]*)</td>', blk, re.S):
            recs.append(dict(office=office, eid=eid, district=dist, stage=stage, name=html.unescape(c.group(2)).strip(),
                             label=c.group(3).strip(), votes=int(c.group(4).replace(",", "")), winner="is_winner" in c.group(1)))
d = pd.DataFrame(recs)
d.to_csv(D + "/ma_primaries_2024_parsed.csv", index=False)
print(d.groupby(["office", "stage"]).agg(contests=("eid", "nunique"), cands=("name", "size"), winners=("winner", "sum")))
w = d[d.winner & d.stage.isin(["Democratic Primary", "Republican Primary"])]
both = w.groupby(["office", "district", "name"]).stage.nunique()
print("won both D and R primaries:", both[both > 1])
# write-in winners and their general-election party
print(w[w.label.str.contains("Write", na=False)][["office", "district", "stage", "name", "votes"]].to_string())
