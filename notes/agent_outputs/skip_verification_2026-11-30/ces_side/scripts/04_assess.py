"""Tasks 2-6: build the output files from the work-directory extracts.
Usage: python -I 04_assess.py <work_dir> <out_dir>   (run from the repo root)"""
import sys, math, re, pandas as pd, numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from ces_config import ITEMS
W, OUT = sys.argv[1], sys.argv[2]
inp = pd.read_csv("notes/agent_outputs/skip_verification_2026-11-30/skip_rows_to_verify.csv")
skip = pd.read_excel("data/misc./skip_conditions_final.xlsx")
skip["state_"],skip["year_"] = skip.State, skip.Year.astype(int)
PRE = {'ST_REP':'State House','ST_SENATOR':'State Senate','AG':'Attorney General','SECSTATE':'Secretary of State','GOV':'Governor','HOUSE':'US House','SENATOR':'US Senate'}
skip["office"] = skip.Race.str.replace(r"_(PARTY|CANDIDATE)_rc","",regex=True).map(PRE)
shown, split, nm = (pd.read_csv(f"{W}/{f}.csv") for f in ("ces_shown","ces_split","name_matches"))
cd = pd.read_csv(W+"/ces_cd_split.csv")
ret = pd.read_csv(W+"/returns_state.csv",low_memory=False); ret["state"]=ret.state.str.upper(); ret["rm"]=ret.removed_by_special_list.astype(str).str.lower().eq("true"); ret["office_district"]=ret.office_district.fillna("")
used = ret[~ret.rm]
fed = []
for f,o in (("gov","Governor"),("sen_used","US Senate"),("house","US House")):
    x = pd.read_csv(f"{W}/returns_{f}.csv",low_memory=False); fed.append(pd.DataFrame(dict(state=x.state.str.upper(),year=x.year,office=o,candidate=x.candidate,votes=x.candidatevotes)))
allret = pd.concat([used[used.office!="Governor"][["state","year","office","candidate","votes"]]]+fed)
cnt = allret.groupby(["state","year","office"]).agg(rows=("votes","size"),votes=("votes","sum")).to_dict("index")
used_c = used[~used.office_district.str.startswith("All districts")]
def contests(st,y,o):
    g = used_c[(used_c.state==st)&(used_c.year==y)&(used_c.office==o)]
    return sorted(g.groupby("office_district",sort=False), key=lambda x:(0,int(dno(x[0]))) if dno(x[0]).isdigit() else (1,0))
def dno(s):
    s=str(s); m=re.search(r"(\d+)\s*$",s); return str(int(m.group(1))) if m else s
sizes = used_c.groupby(["state","office","year"]).office_district.nunique()
def seats(st,o):  # largest number of contests our returns hold for this chamber in any year
    return int(sizes[(st,o)].max()) if (st,o) in sizes.index.droplevel(2) else 0

# ---------------------------------------------------------------- task 3: thresholds
rule = pd.read_csv(W+"/cross_rule_table.csv"); OFF={"ST_REP_PARTY_rc":"State House","ST_SENATOR_PARTY_rc":"State Senate","AG_PARTY_rc":"Attorney General","SECSTATE_PARTY_rc":"Secretary of State"}
rule["office"]=rule.race_col.map(OFF); tot = pd.read_csv(W+"/chamber_totals.csv"); tot["office"]=tot.race_col.map(OFF)
rule = rule.merge(tot[["State","Year","office","all_rows_votes","chamberwide_writein_votes","other_writein_votes"]],on=["State","Year","office"])
assert (rule.total_votes==rule.all_rows_votes).all()     # every row, write-in rows included, is in the denominator
def to_drop(cross,total):                                # smallest whole x with cross/(total+x) < 1%
    return max(0, math.floor(100*cross-total)+1)
T=[]
def cited(reason):
    m=re.search(r"([\d.]+)\s*(?:%|percent)",reason); n=re.search(r"(\d+) (?:D\+R )?(?:cross-nominated )?candidate",reason); g=re.search(r"([\d.]+)-point D-R margin|D-R margin is ([\d.]+)",reason)
    return (float(m.group(1)) if m else None, int(n.group(1)) if n else None, float(next(x for x in g.groups() if x)) if g else None)
def add(st,y,o,rl,cross,total,marg,reason,ncross,cw,ow,threshold=True,note=""):
    share=100*cross/total; c,cn,cm=cited(reason); dec = 1 if rl=="sc_2012_petition" else 2
    tol = 0.5*10**-dec+1e-3
    meets1 = share>=1; flip = share>=100*marg
    drop = to_drop(cross,total) if meets1 else 0
    parts=[]
    if c is None: parts.append("reason cites no share")
    elif abs(share-c)>tol: parts.append(f"cited {c} but now {share:.3f}")
    if cm is not None and abs(100*marg-cm)>0.0051 and abs(100*marg-share-cm)<=0.0051: note+=f"; cited margin {cm} counts the hybrid candidate as the party named; among all other candidates it is {100*marg:.3f}"
    elif cm is not None and abs(100*marg-cm)>0.0051: parts.append(f"cited margin {cm} but now {100*marg:.3f}")
    if cn is not None and rl in("dr_cross_nominee","not_excluded_below_1pct") and cn!=ncross: parts.append(f"cited {cn} candidates but now {ncross}")
    T.append(dict(state=st,year=y,office=o,rule=rl,share_cited_in_reason=c,share_now=round(share,3),dr_margin_now=round(100*marg,3),
      still_meets_rule=("yes" if (meets1 or flip) else "no") if rl not in("sc_2012_petition","not_excluded_below_1pct") else ("no_numeric_rule" if rl=="sc_2012_petition" else ("yes (kept: below both tests)" if not(meets1 or flip) else "NO: rule now excludes")),
      writein_votes_to_drop_below_1pct="n/a (no 1% rule)" if rl=="sc_2012_petition" else (drop if meets1 else "already below 1%"),
      meets_1pct=meets1, meets_flip=flip, n_candidates_now=ncross, n_cited=cn, margin_cited=cm, votes_now=int(cross), chamber_votes_now=int(total),
      chamberwide_writein_votes_in_denominator=int(cw), other_writein_label_votes_in_denominator=int(ow), cited_number_stale="; ".join(parts) if parts else "no", note=note))
rd = rule.set_index(["State","Year","office"])
for t in inp[inp.category=="dr_cross_nominees"].itertuples():
    k=(t.state,t.year,t.office); r=rd.loc[k]
    add(*k,"dr_cross_nominee",r.cross_votes,r.total_votes,r.dr_margin,t.reason_party_row,int(r.n_cross),r.chamberwide_writein_votes,r.other_writein_votes,
        note="reason says 'cross-filed', so check 2 of check_cross_nominee_rule() does not read this row; returns still unofficial" if k==("NEW HAMPSHIRE",2006,"State House") else "")
for t in skip[(skip["Skip?"]==False)&skip.Race.str.contains("PARTY")].itertuples():
    k=(t.State,int(t.Year),t.office)
    if k not in rd.index: continue          # SC 2012 Senate: no cross-nominee in the returns; handled below
    r=rd.loc[k]
    add(*k,"not_excluded_below_1pct",r.cross_votes,r.total_votes,r.dr_margin,t.Reason,int(r.n_cross),r.chamberwide_writein_votes,r.other_writein_votes)
# Washington: labels that name a major party and say Independent ("Independent-type", JD Nov 28)
wa = used[(used.state=="WASHINGTON")&used.office.isin(["State House","State Senate"])].copy()
po = wa.party_original.fillna("").str.lower()
wa["hyb"] = po.str.contains(r"\bind(?:ependent|\.)?(?=\W|$)") & po.str.contains(r"dem|rep|gop|g\.o\.p|\br\b")
WAr={}
for (y,o),g in wa.groupby(["year","office"]):
    h=g[g.hyb]; tv=g.votes.sum(); 
    if h.empty: continue
    n=g[~g.hyb]; D,R=n[n.party_simplified=="Democrat"].votes.sum(),n[n.party_simplified=="Republican"].votes.sum()
    lab="; ".join(f"{p.replace(' Party','')} x{len(x)} {int(x.votes.sum())}" for p,x in h.groupby("party_original"))
    WAr[(y,o)]=(h.votes.sum(),tv,abs(D-R)/tv,len(h),lab,n[n.office_district.str.startswith("All districts")].votes.sum())
for t in inp[inp.category=="wa_hybrid_label"].itertuples():
    c,tv,m,n,lab,cw=WAr[(t.year,t.office)]
    add("WASHINGTON",t.year,t.office,"wa_hybrid_label",c,tv,m,t.reason_party_row,n,cw,0,note=lab)
    labs=set(re.findall(r'"([^"]+)"',t.reason_party_row)); 
sc = used[(used.state=="SOUTH CAROLINA")&(used.year==2012)]
for o in ("State House","State Senate"):
    g=sc[sc.office==o].copy()
    # fusion rule, as make_bp_prop_table(): a candidate's minor lines follow their one major party
    key=g.groupby(["office_district","candidate"]).party_simplified.transform(lambda s:"Democrat" if (s=="Democrat").any() else "Republican" if (s=="Republican").any() else "Other")
    g["party_simplified"]=key; p=g[g.party_original=="Petitioning Candidate"]; n=g.drop(p.index); D=n[n.party_simplified=="Democrat"].votes.sum();R=n[n.party_simplified=="Republican"].votes.sum()
    cw=g[g.office_district.str.startswith("All districts")].votes.sum()
    if o=="State House": add("SOUTH CAROLINA",2012,o,"sc_2012_petition",p.votes.sum(),g.votes.sum(),abs(D-R)/g.votes.sum(),inp[(inp.category=="sc_2012_petition")].iloc[0].reason_party_row,len(p),cw,0,note="26 rows labelled Petitioning Candidate")
    else:
        p2=p[p.party_simplified=="Other"]; SCS=(p.votes.sum(),g.votes.sum(),abs(D-R)/g.votes.sum(),len(p),p2.votes.sum(),len(p2))
thr=pd.DataFrame(T).sort_values(["rule","share_now"]); thr.to_csv(OUT+"/threshold_recheck.csv",index=False)
tk={(r.state,r.year,r.office):r for r in thr.itertuples()}

# ---------------------------------------------------------------- task 1: items offered
PRIMARY={("ALASKA",2014,"Governor")}
rows=[]
sk=inp[["state","year","office"]]
for t in sk.itertuples():
    k=(t.state,t.year,t.office)
    g=nm[(nm.state==t.state)&(nm.year==t.year)&(nm.office==t.office)]
    if len(g):
        for r in g.itertuples():
            mc={"regular":"regular","special_contest":"special","special_only_contest":"special","other_state":"other_state","other_district":"not_in_returns","none":"not_in_returns"}[r.where]
            if k in PRIMARY and mc=="not_in_returns": mc="primary_only"
            rows.append(dict(state=t.state,year=t.year,office=t.office,district="statewide" if r.office!="US House" else r.cdn,ces_variable=r.var,candidate_shown=r.name,party_shown={"1.0":"Democratic","2.0":"Republican"}.get(str(r.party),r.party),n_chose=r.n_chose,match_class=mc,
               returns_candidate=(f"{r.ret_cand} ({r.ret_state})" if r.where=="other_state" else (r.ret_cand if mc in("regular","special") else "")), returns_votes=r.ret_votes if mc in("regular","special","other_state") else "",
               name_variable=r.name_var,n_shown=r.n_shown,n_answering_item_any_code=r.n_asked,n_chose_before_2018_straight_ticket_fill=r.n_chose0))
    h=shown[(shown.state==t.state)&(shown.year==t.year)&(shown.office==t.office)&(shown.name.isna())]
    for (c,p,v),x in h.groupby(["code","party","var"],dropna=False):
        leg=t.office in("State House","State Senate"); gen=str(p).endswith("candidate")
        rows.append(dict(state=t.state,year=t.year,office=t.office,district="not asked by district" if leg else "statewide",ces_variable=v,candidate_shown="(no name shown)",party_shown=p if gen else ({1:"Democratic",2:"Republican"}.get(c,p) if t.year in(2006,2008) else "(blank)"),n_chose=x.n_chose.sum(),match_class="no_name_offered",returns_candidate="",returns_votes="",name_variable="",n_shown=0,n_answering_item_any_code=x.n_asked.sum()))
    if not len(g) and not len(h):
        v=ITEMS[t.year].get(t.office,{}).get("var","(no item this year)")
        rows.append(dict(state=t.state,year=t.year,office=t.office,district="not asked by district" if t.office in("State House","State Senate") else "statewide",ces_variable=v,candidate_shown="(item not asked in this state)",party_shown="",n_chose=0,match_class="no_name_offered",returns_candidate="",returns_votes="",name_variable="",n_shown=0,n_answering_item_any_code=0))
off=pd.DataFrame(rows); off.to_csv(OUT+"/ces_items_offered.csv",index=False)

# ---------------------------------------------------------------- web agent's findings (../web_side)
WS=pd.read_csv(OUT+"/../web_side/special_contests.csv"); WV=pd.read_csv(OUT+"/../web_side/skip_verification.csv").set_index(["state","year","office"])
def webnov(k):   # districts with a special on the November general date (runoff dates excluded: first date per district), plus off-date ones the agent dates
    g=WS[(WS.state==k[0])&(WS.year==k[1])&(WS.office==k[2])]
    return sorted({int(x) for x in g.district},key=int)
def special_text(k):
    d=list(map(str,webnov(k)))
    if not d: return None
    return ("only a special election in District "+d[0]) if len(d)==1 else "only special elections in Districts "+", ".join(d[:-1])+" and "+d[-1]
GAP={("MINNESOTA",2008,"State House"):"The Minnesota House elects all 134 seats every even year (the returns hold 133 or 134 contests in every other even year). Web agent: 134 regular contests on Nov 4, 2008. Our returns have none, so this is a gap in our file, not an absent election.",
     ("OKLAHOMA",2008,"State Senate"):"The Oklahoma Senate is staggered and holds regular contests every even year (the returns hold 9 to 25 in every other even year). Web agent: 11 contested regular races on Nov 4, 2008. Our returns have none, so this is a gap in our file, not an absent election."}
# ---------------------------------------------------------------- task 2: assessment
sp={(r.state,r.year,r.office):r for r in split.itertuples()}
def parse(s): 
    return {a.split("=")[0]:int(a.split("=")[1]) for a in str(s).split("; ") if "=" in a}
def norace(k):
    r=sp.get(k); 
    if r is None or k[1]<2010: return None
    d=parse(r.split); den=r.n_answered+d.get("no_race_for_office",0)+d.get("did_not_vote_in_race",0)
    return (d.get("no_race_for_office",0),den) if den and (k[2].startswith("State ") or k[1]<=2016) and k[2] not in("US House","US Senate","Governor") else None
skset=set(zip(inp.state,inp.year,inp.office))
base={}
for k in sp:
    nr=norace(k)
    if nr and k not in skset and nr[1]>=30: base.setdefault(k[2],[]).append(nr[0]/nr[1])
med={o:np.median(v) for o,v in base.items()}; p95={o:np.quantile(v,.95) for o,v in base.items()}
elec={}                                            # November-of-even-year contests for AG/SoS, all years in the returns
for (s,o),g in used[used.office.isin(["Attorney General","Secretary of State"])].groupby(["state","office"]): elec[(s,o)]=sorted(set(int(y) for y in g.year))
A=[]; detail=[]
for t in inp.itertuples():
    k=(t.state,t.year,t.office); r=sp.get(k); n=int(r.n_answered) if r is not None else 0; spl=r.split if r is not None else ""
    g=off[(off.state==t.state)&(off.year==t.year)&(off.office==t.office)]
    real=g[(g.match_class!="no_name_offered")&(g.n_answering_item_any_code>0)]; mc=set(real.match_class)
    asked=g.n_answering_item_any_code.max()>0
    minor=len(real)==0
    if n==0 and not real.n_chose.sum(): cls="not_asked"
    elif minor: cls="no_names_offered"
    elif mc=={"other_state"}: cls="wrong_candidates"
    elif mc=={"primary_only"}: cls="primary_candidates"
    elif mc<={"regular","not_in_returns"}: cls="regular_only"
    elif mc<={"special"}: cls="special_only"
    else: cls="mixed_special_and_regular"
    c=cnt.get(k); rr=f"returns hold {c['rows']} rows ({int(c['votes'])} votes)" if c else "returns hold no rows"
    nr=norace(k); nrt=f"{nr[0]} of {nr[1]} ({100*nr[0]/nr[1]:.0f}%) chose 'There was no race for this office' (median of non-skipped {t.office} state-years {100*med[t.office]:.0f}%)" if nr and t.office in med else ""
    sup,why="yes",""
    if t.category=="dr_cross_nominees":
        x=tk[k]; sup="yes" if x.still_meets_rule=="yes" else "no"
        why=f"CES item can be matched only at the party level (no names). Threshold: share {x.share_now}% on current returns ({'1% test met' if x.meets_1pct else '1% test not met'}; D-R margin {x.dr_margin_now}; {'flip test met' if x.meets_flip else 'flip test not met'})."
    elif t.category=="wa_hybrid_label":
        x=tk[k]; sup="yes" if x.still_meets_rule=="yes" else "no"; why=f"Independent-type labels hold {x.share_now}% (D-R margin {x.dr_margin_now}). {x.note}."
    elif t.category=="sc_2012_petition":
        x=tk[k]; why=f"Petition candidates hold {x.share_now}% ({x.n_candidates_now} rows, {x.votes_now} votes); D-R margin {x.dr_margin_now}. The rules give no numeric test for this skip; JD decided it on Nov 27."
    elif t.category=="nebraska":
        g2=used_c[(used_c.state=="NEBRASKA")&(used_c.year==t.year)&(used_c.office==t.office)]
        why=(f"{rr}; party labels in the returns: {', '.join(sorted(set(map(str,g2.party_original))))}." if len(g2) else f"{rr}.")+(" CES left the item blank." if n==0 else f" CES still asked it: {n} answered.")
        if len(g2): sup="yes" if not g2.party_simplified.isin(["Democrat","Republican"]).any() else "no"
    elif t.category=="only_special_elections":
        G=contests(*k); N=seats(t.state,t.office); ds=[dno(d) for d,_ in G]
        cands="; ".join(f"D{dno(d)}: "+", ".join(f"{a} ({p}) {'' if pd.isna(v) else int(v)}" for a,p,v in zip(h.candidate,h.party_original,h.votes)) for d,h in G)
        hist=[]
        for dname,h in G:
            o_=used_c[(used_c.state==t.state)&(used_c.office==t.office)&(used_c.year!=t.year)&(used_c.office_district.map(dno)==dno(dname))]
            o_=o_.merge(sizes.rename("nc").reset_index().query("state==@t.state and office==@t.office and nc>=0.5*@N")[["year","nc"]],on="year")
            mv=o_.groupby("year").votes.sum(); mv=mv[mv>0]
            hist.append(f"D{dno(dname)}: {int(h.votes.sum())} vs median {int(mv.median()) if len(mv) else 'n/a'} in regular years"+(f" ({h.votes.sum()/mv.median():.2f}x)" if len(mv) else ""))
        z=cd[(cd.state==t.state)&(cd.year==t.year)&(cd.office==t.office)]; cdd="; ".join(f"CD{int(a)}={b}" for a,b in zip(z.cdn,z.n) if pd.notna(a))
        exp = n*len(ds)/N if N else np.nan
        detail.append(dict(state=t.state,year=t.year,office=t.office,n_contests_in_returns=len(ds),districts=", ".join(ds),seats_in_full_election=N,contests=cands,votes_vs_same_district_regular_years="; ".join(hist),ces_item="Democratic / Republican / Other candidate; no names; asked statewide",n_answered=n,answer_split=spl,respondents_by_congressional_district=cdd,expected_respondents_in_contested_districts=round(exp,1) if N else ""))
        why=(f"Returns hold {len(ds)} contest(s) (D{', D'.join(ds)}) against {N} in the chamber's largest year. " if ds else "Returns hold no contest. ")+f"CES asked everyone in the state with no names or district, so {n} answered; about {exp:.0f} would live in the contested district(s) if districts are equal in size. Rule: a chamber-year whose only contests were specials is skipped."
        if nrt: why+=" "+nrt+"."
    elif t.category=="returns_unavailable":
        G=contests(*k); v=sum(h.votes.sum()>0 for _,h in G); tt=len(G); sup="no"
        why=f"The stated reason does not match our file: {rr}; {v} of {tt} districts have votes, each a contested district, and the {tt-v} single-candidate districts have none. Used Arkansas chamber-years have the same gap (districts with votes: House 32 of 100 in 2006 (33 labels, one a typo of District 2), 54 in 2012, 38 in 2014, 34 in 2016; Senate 3, 18, 4 and 5). Source here is Ballotpedia, not the SOS. No rule as written covers the skip; Certified archived SoS returns now match our counts in every contested district but one vote; JD decided on Nov 30, 2026 to lift the skip."
    elif t.category=="few_ces_respondents":
        sup="needs_decision"; why=f"Confirmed: {n} of {int(r.n_resp)} DC respondents answered v4015 (chose Democrat; no names shown). {rr}. The rules as written set no minimum number of respondents; the smallest state-year the analysis keeps is Oregon 2006 State House (9)."
    elif t.category=="december_general_or_runoff":
        why=f"CES did not ask it: SecCand names are blank for Louisiana in 2018 and nobody answered. {rr}, all dated November 6 and flagged special (the open-primary field). The skip has no effect on any estimate; the reason describes the runoff, not why there is nothing to compare."
    elif t.category=="ces_listed_wrong_candidates":
        if cls=="wrong_candidates": why="Every name offered is another state's nominee: "+"; ".join(f"{a} ({p}) n={m}, matches {q}" for a,p,m,q in zip(real.candidate_shown,real.party_shown,real.n_chose,real.returns_candidate))+f". {rr}."
        else: why="Names offered: "+"; ".join(f"{a} ({p}) n={m}" for a,p,m in zip(real.candidate_shown,real.party_shown,real.n_chose))+f". Neither is in our November returns (Walker, Parnell, Clift, Myers). {parse(spl).get('Other',0)} of {n} who answered chose Other; of those, 24 wrote in a Walker variant and 15 a Parnell variant (second pass, open text). That they were the August primary's Democratic nominee and a losing Republican is general knowledge, not in the repo."
    elif t.category=="unopposed_no_returns":
        why=f"{rr}. CES asked it as Democratic/Republican/Other: {n} answered. {nrt}."
    else:  # no_regular_election / not_an_elected_office
        why=f"{rr}."
        if t.office in("Attorney General","Secretary of State"):
            e=elec.get((t.state,t.office),[]); why+=f" {t.office} contests in our returns: {', '.join(map(str,e)) if e else 'none in any year'}."
        elif t.office in("State House","State Senate"):
            e=sizes[(t.state,t.office)].to_dict() if (t.state,t.office) in sizes.index.droplevel(2) else {}; why+=" Contests by year in our returns: "+", ".join(f"{int(a)}:{b}" for a,b in e.items())+"."
        if t.state=="KENTUCKY" and t.year==2018 and cls=="wrong_candidates": why+=" 188 of the answers are the 2018 straight-ticket fill-in; %d chose a name or Other directly."%(n-188)+" Kansas held this race in 2018, but the CES showed Kansas respondents no names for it and none answered."
        if cls=="wrong_candidates": why+=" CES showed another state's candidates: "+"; ".join(f"{a} ({p}) n={m}, {q}" for a,p,m,q in zip(real.candidate_shown,real.party_shown,real.n_chose,real.returns_candidate))+"."
        elif cls=="not_asked": why+=" CES did not ask it here"+("" if r is None or not parse(spl) else f" (stray codes: {spl})")+"."
        else: why+=" CES item offers parties, not names, and was asked regardless of whether the state held the race."
        if nrt: why+=" "+nrt+"."
        if k==("KANSAS",2014,"State Senate"):
            why+=" The reason is wrong in detail: the returns hold two contests (D35, D37), the same situation as Kansas 2010, 2018 and 2022, so the chamber-year falls under the only-specials rule."
        if k in GAP: sup="no"; why=GAP[k]+f" CES: {n} respondents answered a party-only item. Corrected after the web check; the first version marked this row yes because the returns held no rows."
        else: why+=f" Web agent: {WV.loc[k].premise_status}; {str(WV.loc[k].rule_applies)[:160]}"
    for rr_ in (nm[(nm.state==t.state)&(nm.year==t.year)&(nm.office==t.office)&(nm.n_asked>0)]).itertuples(): spl=spl.replace(f"slot{int(rr_.code)}=",f"{rr_.name} ({rr_.party})=")
    A.append(dict(state=t.state,year=t.year,office=t.office,category=t.category,ces_item_class=cls,n_answered=n,answer_split=spl,supports_skip=sup,why=why.strip(),
                  input_n_pre_state=t.ces_respondents_answering))
ass=pd.DataFrame(A); ass.to_csv(OUT+"/ces_skip_assessment.csv",index=False); pd.DataFrame(detail).to_csv(OUT+"/only_special_detail.csv",index=False)

# ---------------------------------------------------------------- proposals
det={(d["state"],d["year"],d["office"]):d for d in detail}; P=[]
def prop(k,new_reason,ev,new_skip=None,only=None):
    for s in skip[(skip.State==k[0])&(skip.year_==k[1])&(skip.office==k[2])].itertuples():
        cur=getattr(s,"_4") if hasattr(s,"_4") else True
        if str(s.Reason)==new_reason and new_skip is None: continue
        P.append(dict(state=k[0],year=k[1],race=s.Race,current_skip=cur,proposed_skip=cur if new_skip is None else new_skip,current_reason=s.Reason,proposed_reason=new_reason,evidence=ev))
for t in inp[inp.category=="only_special_elections"].itertuples():
    k=(t.state,t.year,t.office); d=det[k]; ds=d["districts"].split(", ") if d["districts"] else []
    wt=special_text(k); txt="Election did not occur in this year"+(f" ({wt})" if wt else "")
    off_=sorted(set(ds)-set(map(str,webnov(k))),key=int)
    if t.state=="MISSISSIPPI": txt+=". Mississippi special elections are nonpartisan on the ballot; the party labels in our returns could not be validated."
    cur=set(skip[(skip.State==k[0])&(skip.year_==k[1])&(skip.office==k[2])].Reason)
    if cur=={txt}: continue
    prop(k,txt,f"{d['n_contests_in_returns']} of {d['seats_in_full_election']} seats contested in our returns: {d['contests']}. CES: {d['n_answered']} answered a statewide no-name item. Web agent's November contests: {', '.join('D'+str(z) for z in webnov(k)) or 'none'}."+(f" In our returns but not on the November ballot: D{', D'.join(off_)}." if off_ else "")+{('ALABAMA',2020):' District 49 was on Nov 17, not Nov 3.',('LOUISIANA',2018):' Our D90 rows are the December 8 runoff; D33 is not in our file.'}.get(k[:2] if k[2]=='State House' else None,''))
for k_ in [x for x in WS[["state","year","office"]].drop_duplicates().itertuples(index=False,name=None)]:
    if k_ in skset and k_!=("KANSAS",2014,"State Senate") and (inp[(inp.state==k_[0])&(inp.year==k_[1])&(inp.office==k_[2])].category=="no_regular_election").all():
        prop(k_,f"Election did not occur in this year ({special_text(k_)})","Web agent: November special contests, no regular chamber election. Reason wording only; our returns hold no rows.")
for k_,why_ in GAP.items(): prop(k_,"(remove the skip once official returns are added)",why_,new_skip="FALSE (after proposed_return_rows.csv is applied)")
for c_ in ("CANDIDATE","PARTY"): P.append(dict(state="NEW JERSEY",year=2018,race=f"ST_REP_{c_}_rc",current_skip="(no row)",proposed_skip=True,current_reason="",proposed_reason="Election did not occur in this year (only special elections in Districts 5, 15, 22, 32, 34, 36 and 38)",evidence="New row (JD, Nov 30, 2026). Returns hold 7 of 40 districts; the Assembly is elected in odd years. D5-D38 were read from our returns; the web check did not list the NJ 2018 House contests."))
for c_ in ("CANDIDATE","PARTY"): P.append(dict(state="NEW MEXICO",year=2006,race=f"GOV_{c_}_rc",current_skip="(no row)",proposed_skip=True,current_reason="",proposed_reason="CES listed the wrong person as a major party's candidate: J.R. Damron (R), who had left the ticket; the Republican on the ballot was John Dendahl",evidence="New row (JD, Nov 30, 2026: exclude races where the CES list was wrong). v5011 = J.R. Damron; 72 of 226 chose that option. Ballot fact rests on Wikipedia (ballot_facts.csv); returns have Dendahl 174,364."))
k=("KANSAS",2014,"State Senate"); prop(k,"Election did not occur in this year (only special elections in Districts 35 and 37)","Returns hold Kansas Senate 035 (Wilborn R 20,149) and 037 (Baumgardner R 19,461), each the only candidate; 40 seats in 2008, 2012, 2016.")
for t in inp[inp.category=="wa_hybrid_label"].itertuples():
    k=(t.state,t.year,t.office); x=tk[k]
    labs=sorted(set(wa[(wa.year==t.year)&(wa.office==t.office)&wa.hyb].party_original.str.replace(" Party","")))
    q=set(re.findall(r'"([^"]+)"',t.reason_party_row))
    if x.share_cited_in_reason!=x.share_cited_in_reason or x.share_cited_in_reason is None or q!=set(labs):
        ltxt=", ".join(f'"{l}"' for l in labs[:-1])+(" and " if len(labs)>1 else "")+f'"{labs[-1]}"'
        prop(k,f"Party-level benchmark ambiguous: candidates whose official label names a major party without being simply that party ({ltxt} party preference) received enough votes that assigning them to the Democratic or Republican Party could change the compared party or move its share by at least 1 point ({x.share_now:.2f}% of the chamber vote).",f"Labels and votes in our returns: {x.note}; {x.votes_now} of {x.chamber_votes_now} votes. Same wording and number format as WA 2014 House, 2018 Senate and 2020 Senate.")
for r in thr[thr.rule.eq("dr_cross_nominee")&(thr.cited_number_stale!="no")].itertuples():
    k=(r.state,r.year,r.office); cur=skip[(skip.State==k[0])&(skip.year_==k[1])&(skip.office==k[2])].Reason.iloc[0]
    new=cur
    if r.share_cited_in_reason==r.share_cited_in_reason and r.share_cited_in_reason is not None: new=cur.replace(f"({r.share_cited_in_reason:.2f}%",f"({r.share_now:.2f}%")
    else: new=f"Party-level benchmark ambiguous: {r.n_candidates_now} candidates nominated by both the Democratic and Republican parties ({r.share_now:.2f}% of the chamber vote). Rule (Nov 27, 2026): a state legislative chamber-year is excluded from the party comparison when candidates nominated by both the Democratic and Republican parties hold at least 1% of the chamber vote, or enough to flip the D-R margin."
    if new!=cur: prop(k,new,f"cross_nominee_rule_table(): {r.votes_now} of {r.chamber_votes_now}; {r.n_candidates_now} candidates. {r.note}")
for r in thr[thr.rule.eq("not_excluded_below_1pct")&(thr.cited_number_stale!="no")].itertuples():
    k=(r.state,r.year,r.office); cur=skip[(skip.State==k[0])&(skip.year_==k[1])&(skip.office==k[2])].Reason.iloc[0]
    new=cur.replace(f"only {r.share_cited_in_reason:.2f}%",f"only {r.share_now:.2f}%")
    if r.margin_cited==r.margin_cited: new=new.replace(f"{r.margin_cited:.2f}-point",f"{r.dr_margin_now:.2f}-point")
    if new!=cur: prop(k,new,f"Not a skip (Skip? = FALSE). cross_nominee_rule_table(): {r.cited_number_stale}")
for (st,y,o),src in {("KENTUCKY",2018,"Attorney General"):"Kansas's candidates (Sarah Swain, Derek Schmidt)",("KENTUCKY",2018,"Secretary of State"):"Kansas's candidates (Brian McClendon, Scott Schwab)"}.items():
    prop((st,y,o),f"Election did not occur in this year. CES showed {src}.","Names shown to all 779 Kentucky post-wave respondents; both match Kansas 2018 rows in our returns and no Kentucky row.")
prop(("NEW YORK",2022,"Secretary of State"),"Not elected position. CES showed North Dakota's candidates (Jeffrey Powell, Michael Howe).","Names shown to all 3,120 New York post-wave respondents; both match North Dakota 2022 rows in our returns. No New York SoS contest in any year.")
prop(("NORTH DAKOTA",2022,"Secretary of State"),"CES showed Ohio's candidates (Chelsea Clark, Frank LaRose), not North Dakota's","Both match Ohio 2022 rows in our returns; North Dakota's returns have Howe, Powell and Pryor.")
prop(("ALASKA",2014,"Governor"),"CES showed primary candidates not on the November ballot (Byron Mallott, Gerald Heikes); 43 of 63 respondents who answered chose Other","GovCand1Name_post = 'Bryon Mallott', GovCand2Name_post = 'Gerald Heikes' for all 88 Alaska post-wave respondents; CC411: 16, 4, Other 43.")
prop(("LOUISIANA",2018,"Secretary of State"),"CES did not ask this race. It was a special election: November open primary, December runoff","SecCand1Name/SecCand2Name blank for every Louisiana respondent and CC18_420b unanswered. Our returns rows are the November 6 field, flagged special. Runoff date is in the current reason's source and is for the web agent to confirm.")
prop(("DISTRICT OF COLUMBIA",2016,"Attorney General"),"Election did not occur in this year","Our returns hold DC AG contests in 2014, 2018 and 2022, so the office was elected by 2016; the current reason says it is not elected. Web agent confirms.")
for st in ("OKLAHOMA","TEXAS","DELAWARE","VIRGINIA","NEW HAMPSHIRE"):
    for t in inp[(inp.state==st)&(inp.office=="Secretary of State")&(inp.category=="no_regular_election")].itertuples():
        prop((st,t.year,t.office),"Not elected position",("Other years of the same office in this file say 'Not elected position'. " if st in("OKLAHOMA","TEXAS") else "")+"Our returns hold no Secretary of State contest for this state in any year, so the year-specific reason looks like a mislabel. Skip unaffected; web agent confirms.")
for t in inp[inp.category=="returns_unavailable"].itertuples():
    k=(t.state,t.year,t.office); G=contests(*k); v=sum(h.votes.sum()>0 for _,h in G)
    prop(k,"(remove the skip)",f"JD, Nov 30, 2026: lift once checked. Certified archived SoS pages for the contested districts (JD's official_candidate_returns.csv) match 158 of our 159 vote counts; the exception is 2010 HD76 Lenderman, 3,965 not 3,865, confirmed on the page. Returns hold votes for {v} of {len(G)} districts, {int(cnt[k]['votes'])} votes; used Arkansas years have the same contested-only coverage.",new_skip="FALSE (after proposed_return_edits.csv is applied)")
prop(("DISTRICT OF COLUMBIA",2006,"US House"),"Only 1 of 18 DC respondents answered the House vote question.","Confirmed (v4015). No rule as written sets a minimum n.",new_skip="needs_decision")
pr=pd.DataFrame(P); pr["state"]=pr.state; pr.to_csv(OUT+"/proposed_skip_changes.csv",index=False)

# ---------------------------------------------------------------- task 6: inverse check
I=[]
def inv(**k): I.append(k)
MAJOR=re.compile("democrat|republican|^1.0$|^2.0$",re.I)
KNOWN={ # general knowledge, not checked in the repo
 (2006,"NEW MEXICO","J.R. Damron"):"Republican primary winner who left the ticket; returns show the replacement",
 (2006,"HAWAII","Colleen Hanabusa"):"lost the Democratic primary (already in build_flags.py)"}
for r in nm.itertuples():
    k=(r.state,r.year,r.office)
    if k in skset or r.where in("regular",): continue
    if r.n_here==0: continue                        # no returns for that district (unopposed, not on the ballot)
    nc=int(r.n_chose)
    if r.where in("special_contest","special_only_contest"): pt="special_only_contest"; note="the only November contest in our returns for this seat is a special; not a mixed list"
    elif r.where=="other_state": pt="other_state_names"; note=""
    elif r.where=="other_district": pt="wrong_district_candidate"; note=f"matches {r.ret_cand}, district {r.ret_cd}"
    else:
        pt="not_in_november_returns_major_party" if MAJOR.search(str(r.party)) else "not_in_november_returns_minor_party"
        note=KNOWN.get((r.year,r.state,r.name),"possible primary, withdrawn or non-ballot candidate; not determined here")
    if r.name in("Nydia Velazquez","Martha Robinson","Erwin Haas","Maebe A. Girl","Christina Conyers"): pt="name_error_same_candidate" ; note=f"spelling or name error in CES or returns ({r.ret_cand})" if r.name!="Christina Conyers" else "returns: Christina L. Barr (R); CES surname differs"
    I.append(dict(state=r.state,year=r.year,office=r.office,district="statewide" if pd.isna(r.cdn) else int(r.cdn),problem=pt,ces_variable=r.var,candidate_shown=r.name,party_shown={"1.0":"Democratic","2.0":"Republican"}.get(str(r.party),r.party),n_shown=r.n_shown,n_chose=nc,detail=note))
# chamber-years kept although the returns hold only a handful of contests
for (st,o),g in sizes.groupby(level=[0,1]):
    if o not in("State House","State Senate"): continue
    mx=g.max()
    for (s,o2,y),n in g.items():
        if y%2==0 and n<=0.25*mx and (s,int(y),o) not in skset:
            r=sp.get((s,int(y),o)); na=int(r.n_answered) if r is not None else 0
            if na==0: continue
            G=contests(s,y,o); sole=o=="State House" and n<=10
            inv(state=s,year=int(y),office=o,district=", ".join(dno(d) for d,_ in G),problem="kept_although_only_specials_in_returns" if (s,int(y),o)==("NEW JERSEY",2018,"State House") else "few_contests_in_returns (contested seats only, staggered chamber)",ces_variable=ITEMS[int(y)][o]["var"],candidate_shown="(no names)",party_shown="",n_shown=0,n_chose=na,detail=f"{n} contests against {mx} in the largest year; {int(used_c[(used_c.state==s)&(used_c.year==y)&(used_c.office==o)].votes.sum())} votes"+("; New Jersey Assembly elections are in odd years (40 districts in 2007-2023 odd years); same situation as the skipped NJ 2018 Senate and 2020/2022 House" if s=="NEW JERSEY" else ""))
inv(state="SOUTH CAROLINA",year=2012,office="State Senate",district="statewide",problem="threshold_inverse: petition candidates",ces_variable="CC413c",candidate_shown="(no names)",party_shown="",n_shown=0,n_chose=int(sp[("SOUTH CAROLINA",2012,"State Senate")].n_answered),detail=f"{SCS[3]} petition-labelled rows hold {100*SCS[0]/SCS[1]:.3f}%; {SCS[5]} of them have no D or R line and hold {100*SCS[4]/SCS[1]:.3f}% (D-R margin {100*SCS[2]:.3f}); the House is skipped for the same reason at {tk[('SOUTH CAROLINA',2012,'State House')].share_now}%, the Senate is kept")
for (y,o),(c,tv,m,n,lab,cw) in WAr.items():
    if ("WASHINGTON",int(y),o) in skset: continue
    s=100*c/tv; inv(state="WASHINGTON",year=int(y),office=o,district="statewide",problem="threshold_inverse: hybrid labels "+("MEET the rule but kept" if s>=1 or s>=100*m else "below the rule, correctly kept"),ces_variable=ITEMS[int(y)][o]["var"],candidate_shown="(no names)",party_shown="",n_shown=0,n_chose=int(sp[("WASHINGTON",int(y),o)].n_answered),detail=f"{s:.3f}% vs D-R margin {100*m:.3f}: {lab}")
for (st_,y_,o_),r in sp.items():          # November contests in the returns that the CES never asked its respondents in that state
    if (st_,y_,o_) in skset or r.n_answered or o_ not in("Attorney General","Secretary of State") or (st_,y_,o_) not in cnt: continue
    inv(state=st_,year=y_,office=o_,district="statewide",problem="contest_not_asked_in_this_state (nothing compared)",ces_variable=r.var,candidate_shown="(blank)",party_shown="",n_shown=0,n_chose=0,detail="returns hold the contest; no respondent in the state has an answer"+{("KANSAS",2018):"; Kentucky respondents were shown these candidates",("OHIO",2022):"; North Dakota respondents were shown these candidates"}.get((st_,y_),""))
iv=pd.DataFrame(I); order={p:i for i,p in enumerate(["kept_although_only_specials_in_returns","other_state_names","wrong_district_candidate","not_in_november_returns_major_party"])}
iv["_o"]=iv.problem.map(order).fillna(9); iv=iv.sort_values(["_o","problem","year","state"]).drop(columns="_o"); iv.to_csv(OUT+"/inverse_check.csv",index=False)

pd.set_option("display.width",230,"display.max_colwidth",150,"display.max_rows",400)
print(ass.groupby(["category","ces_item_class","supports_skip"]).size()); print(off.match_class.value_counts())
print(thr[thr.cited_number_stale!="no"][["state","year","office","rule","share_cited_in_reason","share_now","dr_margin_now","cited_number_stale"]].to_string())
print(thr[(thr.share_now<1.4)&(thr.rule=="dr_cross_nominee")][["state","year","office","share_now","still_meets_rule","writein_votes_to_drop_below_1pct","chamberwide_writein_votes_in_denominator","other_writein_label_votes_in_denominator","chamber_votes_now"]].to_string())
print(thr[thr.rule.isin(["wa_hybrid_label","sc_2012_petition"])].drop(columns=["share_cited_in_reason"]).to_string())
print(len(pr)); print(pr.groupby(["state","year"]).size().to_string()); print(iv.problem.value_counts())
print(pd.Series(p95),pd.Series(med))
