"""Do respondents in races where the CES left out a ballot candidate choose Other / did not vote in this race / not sure more often?
Usage: python -I 11_escape_rates.py <ces_side_dir>"""
import sys,re,numpy as np,pandas as pd,statsmodels.api as sm,statsmodels.formula.api as smf
O=sys.argv[1]
l=pd.read_csv(O+"/blind_lists/lists.csv",low_memory=False); h=l[(l.office=="HOUSE")&(l.seat.fillna("main")=="main")].copy()
h["state"]=h.state.str.upper(); h["d"]=pd.to_numeric(h.district,errors="coerce").replace(0,1)
def codes(s):
    c={"other":0,"dnv_race":0,"not_sure":0,"dnv_all":0}
    for m in re.finditer(r"\d+\[([^\]]*)\]=(\d+)",str(s)):
        lab,n=m.group(1).lower(),int(m.group(2))
        if lab=="other": c["other"]+=n
        elif lab=="i did not vote in this race": c["dnv_race"]+=n
        elif lab=="not sure": c["not_sure"]+=n
        elif lab=="i did not vote": c["dnv_all"]+=n
    return pd.Series(c)
h=pd.concat([h,h.other_answer_codes.apply(codes)],axis=1)
h["chose"]=h.n_choosing_a_candidate.fillna(0)
h["escape"]=h.other+h.dnv_race+h.not_sure; h["base"]=h.chose+h.escape          # leaves out "I did not vote" at all
def majors(s):
    p={"D":0.,"R":0.}
    for m in re.finditer(r"\((DEM|REP)[^)]*\) ([\d.]+)%",str(s)): p[m.group(1)[0]]+=float(m.group(2))
    return pd.Series(p)
h=pd.concat([h,h.returns_list.apply(majors)],axis=1); h["both"]=(h.D>=5)&(h.R>=5)
e=pd.read_csv(O+"/proposed_exclusions.csv"); e["state"]=e.state.str.upper(); e["d"]=pd.to_numeric(e.district,errors="coerce")
om=set(zip(e[e.type.str.startswith("Left out")].year,e[e.type.str.startswith("Left out")].state,e[e.type.str.startswith("Left out")].d))
other39=set(zip(e.year,e.state,e.d))-om
key=list(zip(h.year,h.state,h.d))
clean=h.mismatch_type.isin(["none","name_variant_same_person","only_write_in_difference"])
h["group"]=np.select([[k in om for k in key],[k in other39 for k in key],clean&h.both,clean&~h.both],["left_out","other_39","contested_complete","one_major_party_on_ballot"],"other_excluded")
h=h[(h.base>0)&h.group.ne("other_excluded")&h.group.ne("other_39")].copy()
h["rate"]=h.escape/h.base
assert (h.group=="left_out").sum()==18, (h.group=="left_out").sum()
print("Escape rate = (Other + did not vote in this race + not sure) / (those + chose a candidate)")
g=h.groupby("group"); print(pd.DataFrame({"races":g.size(),"respondents":g.base.sum(),"pooled_rate":g.escape.sum()/g.base.sum(),"median_race":g.rate.median(),"other":g.other.sum()/g.base.sum(),"dnv_or_notsure":(g.dnv_race.sum()+g.not_sure.sum())/g.base.sum()}).round(3))
# quasi-binomial GLM with year fixed effects (race = unit), contested complete races as reference
d=h[h.group.isin(["left_out","contested_complete","one_major_party_on_ballot"])].copy()
d["grp"]=pd.Categorical(d.group,["contested_complete","left_out","one_major_party_on_ballot"])
m=smf.glm("rate ~ C(grp) + C(year)",data=d,family=sm.families.Binomial(),var_weights=d.base).fit(scale="X2")
print(m.summary().tables[1].iloc[:3] if hasattr(m.summary().tables[1],'iloc') else m.summary().tables[1])
for t in ["C(grp)[T.left_out]","C(grp)[T.one_major_party_on_ballot]"]: print(t,"odds ratio",round(np.exp(m.params[t]),2),"95% CI",np.exp(m.conf_int().loc[t]).round(2).tolist(),"p",f"{m.pvalues[t]:.2g}")
# per race: observed vs the same year's contested-complete pooled rate; binomial tail
from scipy.stats import binom
yr=d[d.group=="contested_complete"].groupby("year").apply(lambda q:q.escape.sum()/q.base.sum())
r=d[d.group=="left_out"].copy(); r["year_baseline"]=r.year.map(yr); r["excess"]=r.rate-r.year_baseline
r["p_one_sided"]=[binom.sf(x-1,n,p) for x,n,p in zip(r.escape,r.base,r.year_baseline)]
r["missing_share"]=[(e2.R if "(D" in str(cl) and "(R" not in str(cl) else e2.D) for cl,e2 in zip(r.ces_list,r.itertuples())]
ee=e.set_index(["year","state","d"]).error_unweighted; r["error"]=[ee.get(k) for k in zip(r.year,r.state,r.d)]
out=r[["year","state","d","base","chose","other","dnv_race","not_sure","rate","year_baseline","excess","p_one_sided","error"]].sort_values("p_one_sided")
print(out.round(3).to_string()); print("races with p<.05:",(out.p_one_sided<.05).sum(),"of 18; corr(excess,error)",round(out.excess.corr(out.error),2))
out.to_csv(O+"/escape_rates_left_out.csv",index=False); h.drop(columns=["ces_list","returns_list","other_answer_codes"]).to_csv(O+"/escape_rates_all_house.csv",index=False)
