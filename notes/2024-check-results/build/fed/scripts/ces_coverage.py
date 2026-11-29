"""Coverage of CES 2024 contests by the 2024 returns files, and CES names with no exact match."""
import re
import difflib
import pandas as pd
from pathlib import Path

REPO = Path("/Users/jdpruett/Repos/CES Accuracy Analysis/.claude/worktrees/2024-ces-data-validation-d84163")
SCR = Path("/private/tmp/claude-501/-Users-jdpruett-Repos-CES-Accuracy-Analysis--claude-worktrees-2024-ces-data-validation-d84163/65f05fb8-58b6-4a58-9b90-b4e337bcb08c/scratchpad")
RET = REPO / "data/Benchmarks/Election Returns"
OUT = SCR / "build/fed/out"

H = pd.read_excel(RET / "US_House_Returns_2024.xlsx")
S = pd.read_excel(RET / "US_Senate_Returns_2024.xlsx")
G = pd.read_excel(RET / "Governor_Returns_2024.xlsx")
fips = dict(zip(H.state_fips, H.state_abs))
single = set(H.groupby("state_abs").district.nunique().loc[lambda s: s == 1].index)

cols = ["inputstate", "inputstate_post", "cdid119", "cdid119_post"]
names = {"house": [f"HouseCand{i}Name" for i in range(1, 6)],
         "sen": ["SenCand1Name", "SenCand2Name", "SenCand3Name"],
         "sen2": ["SenCand1Name2", "SenCand2Name2"],
         "gov": ["GovCand1Name", "GovCand2Name", "GovCand3Name"]}
allc = cols + [c + s for v in names.values() for c in v for s in ("", "_post")]
allc += [c.replace("Name", "Party") + s for v in names.values() for c in v for s in ("", "_post")]
D = pd.read_parquet(SCR / "out/ces24.parquet", columns=allc)


def long(office, wave):
    sfx = "_post" if wave == "post" else ""
    st = D["inputstate" + sfx].map(fips)
    cd = D["cdid119" + sfx]
    rows = []
    for c in names[office]:
        n = D[c + sfx]
        pty = D[c.replace("Name", "Party") + sfx]
        x = pd.DataFrame({"state": st, "cd": cd, "slot": c, "name": n, "party": pty})
        rows.append(x)
    x = pd.concat(rows)
    x = x[x.name.notna() & (x.name.str.strip() != "") & ~x.name.isin(["__NA__", "-1"]) & x.state.notna()]
    x["wave"] = wave
    return x


def norm(s):
    s = s.upper().replace(".", "").replace('"', "").replace("'", "")
    s = re.sub(r"\s+", " ", s).strip()
    return s


def flip(s):
    # "LAST, FIRST[, JR.]" -> "FIRST LAST JR."
    parts = [p.strip() for p in s.split(",")]
    if len(parts) == 1:
        return s
    suf = [p for p in parts[2:]]
    return " ".join([parts[1], parts[0]] + suf)


def report(office, ret, keycols):
    ces = pd.concat([long(office, "pre"), long(office, "post")])
    if office == "house":
        ces["district"] = ces.apply(lambda r: 0 if r.state in single else int(r.cd) if pd.notna(r.cd) else -1, axis=1)
    else:
        ces["district"] = 0
    ces = ces.groupby(["state", "district", "name", "party"]).size().rename("n_resp_slots").reset_index()
    if office == "house":
        ret = ret.assign(key=list(zip(ret.state_abs, ret.district)))
        ces["key"] = list(zip(ces.state, ces.district))
    else:
        ret = ret.assign(key=list(zip(ret.state_abs, [0] * len(ret))))
        ces["key"] = list(zip(ces.state, [0] * len(ces)))
    contests_ces = set(ces.key)
    contests_ret = set(ret.key)
    missing = sorted(contests_ces - contests_ret, key=str)
    extra = sorted(contests_ret - contests_ces, key=str)
    out = []
    for _, r in ces.iterrows():
        cands = ret[ret.key == r.key].candidate.tolist()
        exact = [c for c in cands if c.upper() == r["name"].upper()]
        exact_flip = [c for c in cands if flip(c).upper() == r["name"].upper()]
        normd = [c for c in cands if norm(flip(c)) == norm(r["name"])]
        best = max(cands, key=lambda c: difflib.SequenceMatcher(None, norm(flip(c)), norm(r["name"])).ratio()) if cands else None
        out.append(dict(office=office, state=r.state, district=r.district, ces_name=r["name"], ces_party=r.party,
                        n_resp_slots=r.n_resp_slots, exact=bool(exact), exact_after_flip=bool(exact_flip),
                        match_after_normalising=bool(normd), closest_returns_name=best))
    out = pd.DataFrame(out)
    return out, missing, extra


lines = []
allm = []
for office, ret in [("house", H), ("sen", S[~S.special]), ("sen2", S[S.special]), ("gov", G)]:
    m, missing, extra = report(office, ret, None)
    allm.append(m)
    lines.append(f"{office}: CES contests {m[['state','district']].drop_duplicates().shape[0]}; missing from returns: {missing}; in returns but not in CES lists: {extra}")
    lines.append(f"   CES names: {len(m)}; exact (as stored): {m.exact.sum()}; exact after LAST, FIRST -> FIRST LAST: {m.exact_after_flip.sum()}; "
                 f"no exact match either way: {(~m.exact & ~m.exact_after_flip).sum()}; still unmatched after dropping case/punctuation: {(~m.match_after_normalising).sum()}")
allm = pd.concat(allm)
allm.to_csv(OUT / "ces_name_matches.csv", index=False)
nm = allm[~allm.match_after_normalising]
nm.to_csv(OUT / "ces_names_unmatched.csv", index=False)
print("\n".join(lines))
print("\nCES names with no match even after normalising (case, punctuation, LAST, FIRST order):")
print(nm[["office", "state", "district", "ces_name", "ces_party", "n_resp_slots", "closest_returns_name"]].to_string(index=False))
