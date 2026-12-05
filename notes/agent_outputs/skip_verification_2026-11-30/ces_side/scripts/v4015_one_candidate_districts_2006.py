"""Source of the Supplement C figures on 2006 House districts where the CES file lists one candidate.

Unweighted; no turnout or wave filter. v5001/v5003 are the two House candidate-name slots ("__NA__" when empty), v5002/v5004
their parties; v4015 is the House vote item (1 = Democrat, 2 = Republican, others = third/fourth party etc.).
Rebuilt Dec 5, 2026 from the skip-verification session's Nov 30 computation.
"""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "data/CES Data/cces_2006_common.dta"
df = pd.read_stata(path, convert_categoricals=False,
                   columns=["v1002", "v1003", "v5001", "v5002", "v5003", "v5004", "v4015"])
blank = {"", "__NA__", "nan"}
d = ~df["v5001"].fillna("").astype(str).str.strip().isin(blank)
r = ~df["v5003"].fillna("").astype(str).str.strip().isin(blank)
one = df[d ^ r].copy()
# party of the one listed candidate (v5002/v5004: 1 = Democratic, 2 = Republican)
one["listed"] = one["v5002"].where(d[d ^ r], one["v5004"])
key = ["v1002", "v1003"]
both = df[d & r]
mixed = set(map(tuple, one[key].drop_duplicates().values)) & set(map(tuple, both[key].drop_duplicates().values))
major = one[one["v4015"].isin([1, 2])]
print("districts:", major[key].drop_duplicates().shape[0])
print("respondents choosing D or R:", len(major))
print("chose the opposite major party:", int((major["v4015"] != major["listed"]).sum()))
print("v4015 distribution among all one-candidate respondents:")
print(one["v4015"].value_counts(dropna=False).sort_index().to_string())
print("districts where some respondents see both names:", len(mixed))
