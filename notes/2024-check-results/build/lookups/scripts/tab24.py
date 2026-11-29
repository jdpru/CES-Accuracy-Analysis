"""Value labels and tabulations of the 2024 CES mother variables."""
import json
import sys

import pandas as pd

S = ("/private/tmp/claude-501/-Users-jdpruett-Repos-CES-Accuracy-Analysis--claude-worktrees-"
     "2024-ces-data-validation-d84163/65f05fb8-58b6-4a58-9b90-b4e337bcb08c/scratchpad/out")
VARS = sys.argv[1].split(",")
meta = json.load(open(f"{S}/ces24_meta.json"))
vinfo = {v["name"]: v for v in meta["vars"]}
vl = meta["value_labels"]
df = pd.read_parquet(f"{S}/ces24.parquet", columns=[v for v in VARS if v in vinfo])
for v in VARS:
    if v not in vinfo:
        print(f"### {v}: NOT IN FILE")
        continue
    info = vinfo[v]
    labs = vl.get(info["vallab"], {})
    print(f"### {v}  [{info['label']}]  vallab={info['vallab']} dtype={info['dtype']}")
    vc = df[v].value_counts(dropna=False).sort_index()
    for code, n in vc.items():
        key = None if pd.isna(code) else (str(int(code)) if float(code).is_integer() else str(code))
        print(f"   {key!s:>6}  n={n:<7} label={labs.get(key, '') if key else 'NaN'}")
    unl = [k for k in labs if k not in {str(int(c)) for c in vc.index if not pd.isna(c)}]
    if unl:
        print("   labels with 0 cases:", {k: labs[k] for k in unl})
