"""Compare the first pass with second_pass/ (blind recount in R). Usage: python -I 05_compare_second_pass.py <out_dir>"""
import sys, pandas as pd
O=sys.argv[1]; rows=[]
def add(check,key,a,b): rows.append(dict(check=check,contest=key,first_pass=a,second_pass=b,agree=(abs(float(a)-float(b))<6e-4 if str(a).replace('.','',1).lstrip('-').isdigit() and str(b).replace('.','',1).lstrip('-').isdigit() else str(a)==str(b))))
t=pd.read_csv(O+"/threshold_recheck.csv"); u=pd.read_csv(O+"/second_pass/thresholds.csv")
u=u[~u.rule.astype(str).str.contains("broad|info",case=False)]
for r in t.itertuples():
    tag={"dr_cross_nominee":"dr_cross","not_excluded_below_1pct":"dr_cross","wa_hybrid_label":"wa","sc_2012_petition":"sc"}[r.rule]
    g=u[(u.state==r.state)&(u.year==r.year)&(u.office==r.office)&u.rule.str.startswith(tag)]; k=f"{r.state} {r.year} {r.office}"
    if len(g)>1: g=g[g.in_input==True] if (g.in_input==True).any() else g.iloc[:1]
    g=g.iloc[0] if len(g) else None
    if g is None: add("threshold",k,"present","missing"); continue
    add("share",k,r.share_now,round(g.share_pct,3)); add("candidates",k,r.n_candidates_now,g.n_flagged); add("votes",k,r.votes_now,g.flagged_votes); add("chamber total",k,r.chamber_votes_now,g.total_votes)
    add("margin (absolute)",k,r.dr_margin_now,round(abs(g.dr_margin_others_pct),3)); add("meets 1%",k,str(r.meets_1pct),str(g.meets_1pct)); add("meets flip",k,str(r.meets_flip),str(g.meets_flip))
    if str(r.writein_votes_to_drop_below_1pct).replace('.0','').isdigit(): add("write-ins to drop below 1%",k,float(r.writein_votes_to_drop_below_1pct),float(g.extra_writein_votes_to_drop_below_1pct))
c=pd.DataFrame(rows); c.to_csv(O+"/second_pass/agreement_thresholds.csv",index=False)
print(c.groupby("check").agree.agg(["size","sum"])); print(c[~c.agree].to_string())
