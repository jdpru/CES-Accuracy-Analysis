"""A10: weight stats. Usage: python -I a10_weights.py SCRATCH"""
import sys, json
import pandas as pd
S = sys.argv[1]; OUT = f"{S}/out/p1_1_vars"
m = json.load(open(f"{S}/out/ces24_meta.json"))
w = [v["name"] for v in m["vars"] if "weight" in v["name"].lower() or "wt" in v["name"].lower()]
print("weight-like vars:", w, [ (v['name'],v['label']) for v in m['vars'] if 'eight' in v['label'].lower()])
d = pd.read_parquet(f"{S}/out/ces24.parquet", columns=w + ["tookpost", "TS_voterstatus", "TS_g2024"])
rows = []
for c in w:
    x = d[c]
    nn = x.notna()
    rows.append(dict(weight=c, label=next(v["label"] for v in m["vars"] if v["name"] == c), N=int(nn.sum()),
                     mean=x.mean(), sd=x.std(ddof=1), min=x.min(), max=x.max(), sum=x.sum(),
                     n_nonmiss_tookpost_yes=int((nn & (d.tookpost == 2)).sum()), n_nonmiss_tookpost_no=int((nn & (d.tookpost == 1)).sum()),
                     n_missing_tookpost_yes=int((~nn & (d.tookpost == 2)).sum()), n_zero=int((x == 0).sum()),
                     n_gt15=int((x > 15).sum()), n_eq_max=int((x == x.max()).sum()),
                     n_nonmiss_TS_voterstatus_missing=int((nn & d.TS_voterstatus.isna()).sum()),
                     n_TS_voterstatus_nonmiss_weight_missing=int((~nn & d.TS_voterstatus.notna()).sum())))
r = pd.DataFrame(rows)
r.to_csv(f"{OUT}/weight_stats.csv", index=False, float_format="%.6f")
pd.set_option("display.width", 300)
print(r.T.to_string())
print("TS_voterstatus:", d.TS_voterstatus.value_counts(dropna=False).to_dict())
q = d.commonpostweight[d.tookpost == 2]
print("commonpostweight quantiles:", q.quantile([0, .001, .01, .5, .99, .999, 1]).to_dict())
print("commonpostweight top 10:", sorted(q.nlargest(10).round(4).tolist()))
print("commonweight top 5:", d.commonweight.nlargest(5).round(4).tolist())
