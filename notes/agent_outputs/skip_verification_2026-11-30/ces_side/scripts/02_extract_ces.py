"""Task 1: what every respondent was shown and how they answered, all years and offices.
Usage: python -I 02_extract_ces.py <work_dir>   (run from the repo root)
Writes <work>/ces_shown.csv (slot-level) and <work>/ces_split.csv (state-year-office split)."""
import sys, os, pandas as pd, numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from ces_config import *
work = sys.argv[1]
def label_check(y):
    with pd.read_stata(CES_DIR+FILES[y], iterator=True, convert_categoricals=False) as r:
        vl = r.value_labels(); names = dict(zip(r._varlist, r._lbllist)); return vl, names, r.variable_labels()
def clean(s):
    s = s.astype("object").where(s.notna(), "")
    return s.astype(str).str.strip().replace({"NA":"","nan":"","__NA__":"","_NA_":"","-1":""})
shown_all, split_all, lab_rows, cdsplit = [], [], [], []
for y in FILES:
    vl, names, varlab = label_check(y)
    cols = {STATE.get(y,"inputstate_post"), CITIZEN.get(y,"immstat"), CD[y]}
    for it in ITEMS[y].values():
        cols.add(it["var"])
        for n,p in it["slots"].values():
            cols.add(n)
            if not p.startswith("="): cols.add(p)
    if y == 2018: cols |= {"CC18_408","CC18_409"}
    if y == 2008: cols |= {"V265","V264"}
    cols = [c for c in cols if c in varlab]
    d = pd.read_stata(CES_DIR+FILES[y], columns=cols, convert_categoricals=False)
    if y == 2008:   # candidate names come from the separate 2008 file, joined exactly as analysisHQ.Rmd does
        c = pd.read_csv("data/misc./2008 CCES Election File (House and Senate).csv", encoding="latin-1", dtype=str, engine="python", on_bad_lines=lambda r: r[:14])
        c["f"] = pd.to_numeric(c["State FIPS Code"], errors="coerce")
        s = c[c.Election=="S"].copy(); s["k"] = s.groupby("f").cumcount()+1
        s = s[~(s.f.isin([28,56]) & (s.k==2))]
        s = s[["f","Democrat Name","Republican Name","Other Name"]].set_axis(["f","US_Senate_Democrat_Name","US_Senate_Republican_Name","US_Senate_Other_Name"],axis=1)
        h = c[c.Election=="H"].copy(); h["cd"] = h.District.str.zfill(2)
        h = h[["f","cd","Democrat Name","Republican Name","Other Name"]].set_axis(["f","cd","US_House_Democrat_Name","US_House_Republican_Name","US_House_Other_Name"],axis=1)
        assert not s.f.duplicated().any() and not h.duplicated(["f","cd"]).any()
        d["f"] = pd.to_numeric(d.V265, errors="coerce"); d["cd"] = clean(d.V264).str.zfill(2).replace("00","00")
        d = d.merge(s, on="f", how="left").merge(h, on=["f","cd"], how="left")
    st = d[STATE.get(y,"inputstate_post")]
    d["state"] = st.map(ABB) if y==2006 else pd.to_numeric(st, errors="coerce").map(FIPS)
    cit = pd.to_numeric(d[CITIZEN.get(y,"immstat")], errors="coerce")
    d["in_sample"] = ~(cit == 2)
    cdv = pd.to_numeric(clean(d[CD[y]]).replace("",np.nan), errors="coerce"); d["cdn"] = cdv.where(cdv>=0).replace(0,1)
    d = d[d.state.notna()].copy()
    for off,it in ITEMS[y].items():
        if it["var"] not in d: print("missing", y, off, it["var"]); continue
        v = pd.to_numeric(d[it["var"]], errors="coerce")
        lb = vl.get(names.get(it["var"],""), vl.get(it["var"],{}))
        for c in sorted(v.dropna().unique()):
            role = ("slot" if c in it["slots"] else it["generic"].get(c) or ("other" if c in it["other"] else "not_voted" if c in it["nv"] else "not_sure" if c in it["ns"] else "no_race" if c in it["nr"] else "UNMAPPED"))
            lab_rows.append((y,off,it["var"],varlab.get(it["var"],""),int(c),lb.get(int(c),""),role,int((v==c).sum())))
        st_fill = pd.Series(False, index=d.index); v0 = v.copy()
        if y==2018 and off in ST18:
            tick = np.where((d.CC18_408==2)&(d.CC18_409==1),"Democratic",np.where((d.CC18_408==2)&(d.CC18_409==2),"Republican",""))
            for c,(n,p) in it["slots"].items():
                hit = (tick!="") & v.isna() & (clean(d[p])==tick)
                v = v.where(~hit, c); st_fill |= hit
        # slot-level names shown
        for c,(n,p) in it["slots"].items():
            if n not in d: print("missing name var", y, off, n); continue
            nm = clean(d[n]); pt = clean(d[p]) if not p.startswith("=") else pd.Series(p[1:], index=d.index)
            t = pd.DataFrame(dict(state=d.state, cdn=d.cdn if off=="US House" else np.nan, name=nm, party=pt.where(nm!="",pt if not p.startswith("=") else ""),
                 chose_all=(v==c), chose=(v==c)&d.in_sample, chose0=(v0==c)&d.in_sample, shown=nm!="", asked=v.notna()))
            g = t.groupby(["state","cdn","name","party"],dropna=False).agg(n_rows=("name","size"),n_shown=("shown","sum"),n_asked=("asked","sum"),n_chose_all=("chose_all","sum"),n_chose=("chose","sum"),n_chose0=("chose0","sum")).reset_index()
            g = g[(g.name!="")|(g.n_chose_all>0)]
            g["year"],g["office"],g["var"],g["code"],g["name_var"] = y,off,it["var"],c,n
            shown_all.append(g)
        for c,tx in it["generic"].items():
            t = pd.DataFrame(dict(state=d.state, chose_all=(v==c), chose=(v==c)&d.in_sample, asked=v.notna()))
            g = t.groupby("state").agg(n_rows=("asked","size"),n_asked=("asked","sum"),n_chose_all=("chose_all","sum"),n_chose=("chose","sum")).reset_index()
            g = g[g.n_asked>0]; g["name"]=""; g["party"]=tx; g["cdn"]=np.nan; g["n_shown"]=g.n_asked
            g["year"],g["office"],g["var"],g["code"],g["name_var"] = y,off,it["var"],c,""
            shown_all.append(g)
        def role(c):
            if pd.isna(c): return "blank"
            if c in it["slots"]: return f"slot{int(c)}"
            if c in it["generic"]: return {D:"D",R:"R",O:"Other"}[it["generic"][c]]
            for k,nme in (("other","Other"),("nv","did_not_vote_in_race"),("ns","not_sure"),("nr","no_race_for_office")):
                if c in it[k]: return nme
            return f"code{int(c)}"
        roles = v.map(role)
        # party_rc as the analysis codes it: slot party; blank party or name -> NA
        party = pd.Series("", index=d.index)
        for c,(n,p) in it["slots"].items():
            pp = clean(d[p]) if not p.startswith("=") else pd.Series(p[1:], index=d.index)
            party = party.where(v!=c, pp)
        if y==2006: party = party.where(~v.isin(list(it["slots"])), "x")
        answered = (v.isin(list(it["slots"])) & (party!="")) | v.isin(list(it["generic"])) | v.isin(it["other"])
        if y==2008 and off in ("US Senate","US House","Governor"): answered = v.isin([1,2,3])
        t = pd.DataFrame(dict(state=d.state, role=roles, ans=answered, smp=d.in_sample, post=True, fill=st_fill, cdn=d.cdn))
        g = t.groupby("state").agg(n_resp=("post","size"),n_resp_sample=("smp","sum"),n_answered_all=("ans","sum"),n_straight_fill=("fill","sum")).reset_index()
        g["n_answered"] = t[t.ans & t.smp].groupby("state").size().reindex(g.state).fillna(0).astype(int).values
        piv = t[t.smp].groupby(["state","role"]).size().unstack(fill_value=0)
        g["split"] = [ "; ".join(f"{k}={piv.loc[s,k]}" for k in piv.columns if piv.loc[s,k]>0) if s in piv.index else "" for s in g.state]
        g["year"],g["office"],g["var"] = y,off,it["var"]
        split_all.append(g)
        if off in ("State House","State Senate"):
            x = t[t.ans & t.smp].groupby(["state","cdn"]).size().reset_index(name="n"); x["year"],x["office"]=y,off; cdsplit.append(x)
    print(y, len(d), "post-wave respondents with a state")
pd.concat(shown_all).to_csv(work+"/ces_shown.csv",index=False)
pd.concat(split_all).to_csv(work+"/ces_split.csv",index=False)
pd.concat(cdsplit).to_csv(work+"/ces_cd_split.csv",index=False)
L = pd.DataFrame(lab_rows,columns="year office var varlabel code label role n".split()); L.to_csv(work+"/ces_codes.csv",index=False)
print(L[L.role=="UNMAPPED"].to_string())
