"""Parse the NH ElectionStats 2024 contest search page; find candidates who won both the D and R primary for the same seat."""
import re, html, sys
import pandas as pd
s = open(sys.argv[1], encoding="utf-8").read()
recs = []
for m in re.finditer(r'<tr id="contest-id-(\d+)" class="contest_item ([^"]*)">(.*?)<!--// END tr#contest-id', s, re.S):
    cid, cls, blk = m.group(1), m.group(2), m.group(3)
    stage = re.search(r'<td class="party_border_top">([^<]*)</td>', blk)
    stage = stage.group(1).strip() if stage else ""
    office = re.search(r'<td class="office"[^>]*>([^<]*)</td>', blk).group(1).strip()
    div = re.search(r'<td class="division"[^>]*>(.*?)</td>', blk, re.S).group(1)
    div = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", div))).strip()
    date = re.search(r'data-sort="(\d+)"', blk).group(1)
    for c in re.finditer(r'<tr class="([^"]*candidate-id-(\d+)[^"]*)"\s*>\s*<th class="candidate"><div class="name">(?:<a[^>]*>)?([^<]+)(?:</a>)?</div>.*?<div class="party">([^<]*)</div>\s*</th>\s*<td class="number">([^<]*)</td>', blk, re.S):
        if "non_candidate" in c.group(1):
            continue
        recs.append(dict(cid=cid, date=date, stage=stage, office=office, division=div, cand_id=c.group(2), name=html.unescape(c.group(3)).strip(),
                         label=c.group(4).strip(), votes=int(c.group(5).replace(",", "") or 0), winner="is_winner" in c.group(1)))
d = pd.DataFrame(recs)
d.to_csv(sys.argv[2], index=False)
leg = d[d.office.isin(["State Representative", "State Senate"])]
print(leg.groupby(["office", "stage", "date"]).agg(contests=("cid", "nunique"), cands=("name", "size"), winners=("winner", "sum")))
w = leg[leg.winner & leg.stage.isin(["Democratic Primary", "Republican Primary"])]
both = w.groupby(["office", "division", "cand_id", "name"]).stage.nunique()
print("won both D and R primaries for the same seat:")
print(both[both > 1])
print("write-in primary winners:")
print(w[w.label.str.contains("Write", na=False)][["office", "division", "stage", "name", "votes"]].to_string())
g = leg[leg.stage == "General Election"]
print("general-election party labels:", g.label.value_counts().to_dict())
