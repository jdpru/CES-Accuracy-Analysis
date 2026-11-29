import sys, pandas as pd
r = pd.read_csv(sys.argv[1], dtype={"dkey": str}); c = pd.read_csv(sys.argv[2], dtype={"dkey": str})
pd.set_option("display.width", 250); pd.set_option("display.max_rows", 500); pd.set_option("display.max_colwidth", 60)
s = r.groupby(["st", "office", "dkey"]).votes.sum(min_count=1).reset_index()
cc = c[c["party"].isna()] if "party" in c else c
m = cc.merge(s, on=["st", "office", "dkey"], how="left")
m["diff"] = m.votes - m.official_total
out = m.groupby(["st", "office", "what"]).agg(n=("dkey", "size"), bad=("diff", lambda x: int((x.abs() > 0.5).sum())), nomatch=("votes", lambda x: int(x.isna().sum()))).reset_index()
print(out.to_string())
print(m[(m["diff"].abs() > 0.5) | m.votes.isna()].to_string())
