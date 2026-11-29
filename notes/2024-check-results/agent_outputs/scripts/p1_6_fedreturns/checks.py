import sys, json; sys.path.insert(0,sys.argv[1]); from std import *
OUT=sys.argv[2]
pd.set_option("display.width",250); pd.set_option("display.max_rows",800); pd.set_option("display.max_colwidth",60)
d=std_all(); T=turnout24()
H=[]
def hit(check,state,office,district,cands,evidence,severity,rule="",question="",action=""):
    H.append(dict(check_id=check,year=2024,state=state,office=office,district=district,candidates=cands,evidence=evidence,severity=severity,rule_applied=rule,decision_needed=question,proposed_action=action))
def ref(r): return f"{r.file}:row {int(r.row)}"
OFF={"MEDSL_PRES":"President","MEDSL_SEN":"US Senate","XLSX_SEN":"US Senate","MEDSL_HOUSE":"US House","XLSX_GOV":"Governor"}
def office_of(src): return OFF[src]
# proposed simplification used for the House and as a check elsewhere
def simp(pd_, ps, wi):
    if isinstance(ps,str) and ps.upper() in ("DEM","DEMOCRAT"): return "DEM"
    if isinstance(ps,str) and ps.upper() in ("REP","REPUBLICAN"): return "REP"
    if isinstance(ps,str): return "OTHER"
    p=str(pd_).upper()
    if wi is True: return "OTHER"
    if p in ("DEMOCRAT","DEMOCRATIC","DEMOCRATIC-FARMER-LABOR","DEMOCRATIC-NONPARTISAN LEAGUE"): return "DEM"
    if p in ("REPUBLICAN","REPUBLICAN, LIBERTARIAN"): return "REP"
    return "OTHER"
d["ps2"]=[simp(a,b,c) for a,b,c in zip(d.party_d,d.party_s,d.writein)]
d["nonvote"]=d.candidate.astype(str).str.contains(NONVOTE)
NV_OK={"NONE OF THESE CANDIDATES"}

# ---------------- E1 ----------------
for src,g in d[d.nonvote].groupby("src"):
    for _,r in g.iterrows():
        if r.candidate.upper() in NV_OK: continue
        share=100*r.votes/r.total if r.total>0 else np.nan
        if src=="MEDSL_PRES":
            handled = r.candidate in PIPE_NONVOTE
            caught = bool(PIPE_LEFTOVER.search(r.candidate))
            sev="fyi" if handled else ("blocker" if not caught else "blocker")
            act=("none: dropped by drop_president_nonvotes()" if handled else
                 "returns fix: drop the row when building the 2024 rows, and add 'SPOILED' to president_nonvote_rows and 'SPOIL' to the leftover regex in election_return_utilities.R (it is not caught, so it would stay in the denominator silently)")
            hit("E1",r.state,"President","nationwide",r.candidate,f"{r.candidate}={int(r.votes)} ({share:.2f}% of MEDSL totalvotes {int(r.total)}); in president_nonvote_rows={handled}; caught by leftover regex={caught}; {ref(r)}",sev,"rule 7","",act)
        elif src=="MEDSL_SEN":
            hit("E1",r.state,"US Senate","statewide",r.candidate,f"{r.candidate}={int(r.votes)} ({share:.2f}% of totalvotes {int(r.total)}); the Senate path only filters candidate=='BLANK' (AHQ:128); {ref(r)}. Absent from the xlsx, whose totalvotes excludes it",
                "blocker","rule 7","","returns fix: drop the row if MEDSL is used; the xlsx already drops it (use the xlsx)")
        elif src=="MEDSL_HOUSE":
            hit("E1",r.state,"US House",r.district,r.candidate,f"{r.candidate}={int(r.votes)} ({share:.2f}% of totalvotes {int(r.total)}); no House non-vote filter exists in AHQ (recalculate_total_votes sums every row); {ref(r)}",
                "blocker","rule 7" + ("; rule 13" if "EXHAUST" in r.candidate else ""),"","returns fix: drop the row when building the 2024 House rows")
        else:
            hit("E1",r.state,office_of(src),r.district,r.candidate,f"{r.candidate}={int(r.votes)}; {ref(r)}","blocker","rule 7","","returns fix: drop the row")
# NV rows (fine)
for _,r in d[d.candidate.astype(str).str.upper().isin(NV_OK)].iterrows():
    hit("E1",r.state,office_of(r.src),r.district,r.candidate,f"{int(r.votes)} votes; {ref(r)}","fyi","rule 7 (NV 'None of these candidates' counts as a vote)","","none (keep)")
# MEDSL president vs FEC: row-by-row explanation of the nine-state excess
fx=pd.read_csv(OUT+"/pres_medsl_vs_fec.csv")
for _,r in fx[fx.st.isin(["DC","HI","ID","MA","ME","NH","NY","VT","WY"])].iterrows():
    ev=(f"MEDSL candidate-row sum {int(r.medsl_sum)} vs FEC TOTAL VOTES {int(r.fec_total)} (federal/US_president_state_fec.xlsx row {int(r.fec_row)}): +{int(r.diff_all)} ({r.pct_all:.2f}%). Non-vote rows: {r.nonvote_rows} sum {int(r.nonvote)}. Residual after dropping them: {int(r.diff_clean)}")
    if r.st=="NY": ev+=(". NY residual +105: MEDSL itemizes 5 minor write-ins (McNeil 5, O'Donnell 20, Future Madam Potus 18, Hubbard 6, Scollin 51 = 100) AND keeps SCATTERING=100 (FEC scattered=100), so the 100 is double-counted; Stein 46,703 vs FEC 46,698 (+5). Also MEDSL NY totalvotes 8,381,429 ≠ row sum 8,380,555 (−874)")
    sev="fyi" if r.st not in ("VT",) else "blocker"
    act="none: the excess is non-vote rows, removed by drop_president_nonvotes()" if r.st not in ("VT","NY") else ("drop SPOILED (see the VT SPOILED hit)" if r.st=="VT" else "returns fix: drop NY 'SCATTERING' (100, row 4639) or the 5 itemized write-ins, so the 100 votes count once; tiny (0.001%)")
    hit("E1",PO[r.st],"President","nationwide","(state total)",ev,sev,"rule 7","",act)

# ---------------- E5 ----------------
for src,g in d.groupby("src"):
    vals=g.party_s.value_counts(dropna=False).to_dict()
    bad={k:v for k,v in vals.items() if not (isinstance(k,str) and k in ("DEM","REP","OTHER"))}
    if bad:
        hit("E5","ALL",office_of(src),"all","(all rows)",f"{g.file.iloc[0]}: party_simplified values outside DEM/REP/OTHER: {bad}","blocker","inventory §4 (party_simplified exactly DEM/REP/OTHER)","",
            "returns fix: recode DEMOCRAT→DEM, REPUBLICAN→REP, LIBERTARIAN/other→OTHER" if src!="MEDSL_HOUSE" else "returns fix: create party_simplified from `party` (DEMOCRAT, DEMOCRATIC-FARMER-LABOR, DEMOCRATIC-NONPARTISAN LEAGUE→DEM; REPUBLICAN and VT 'REPUBLICAN, LIBERTARIAN'→REP; write-ins and all else→OTHER) and rename party→party_detailed")
    # NaN party_simplified
    for _,r in g[g.party_s.isna() & (src!="MEDSL_HOUSE")].iterrows():
        hit("E5",r.state,office_of(src),r.district,r.candidate,f"party_simplified is blank; {int(r.votes)} votes; {ref(r)}. collapse_fusion_lines() computes any(party_simplified=='DEM') = NA for this group and both of its filters drop NA, so the row would vanish from the OTHER share while staying in totalvotes",
            "blocker","inventory §4","","returns fix: set party_simplified=OTHER")
    # detail -> >1 simplified
    gg_=g[(g.writein!=True)].dropna(subset=["party_d"])
    m=gg_.groupby("party_d").ps2.nunique()
    for pdv in m[m>1].index:
        hit("E5","ALL",office_of(src),"all",pdv,f"party_detailed '{pdv}' (non-write-in rows) maps to {sorted(gg_[gg_.party_d==pdv].ps2.unique())}; rows {gg_[gg_.party_d==pdv].row.tolist()[:12]}","decision","","Is the split intended?","review")
    # OTHER rows with D/R token >=1%
    rx=re.compile(r"\b(?:DEM|DEMOCRAT\w*|REP|REPUBLICAN|GOP|DFL|NPL|D|R)\b",re.I)
    for _,r in g[(g.ps2=="OTHER")&g.party_d.astype(str).str.contains(rx)].iterrows():
        sh=100*r.votes/r.total if r.total>0 else 0
        if sh>=1:
            hit("E5",r.state,office_of(src),r.district,r.candidate,f"party_detailed '{r.party_d}' coded OTHER with {sh:.2f}% ({int(r.votes)}); {ref(r)}","decision","rule 10/11","Count as the major party?","review")
    # write-ins coded D/R
    wsel=(g.writein==True)&(g.party_s.astype(str).str.upper().isin(["DEM","REP","DEMOCRAT","REPUBLICAN"]) if src!="MEDSL_HOUSE" else g.party_d.astype(str).str.upper().isin(["DEMOCRAT","REPUBLICAN"]))
    for _,r in g[wsel].iterrows():
        oth=g[(g.contest==r.contest)&(g.ps2==r.ps2)&(g.row!=r.row)]
        hit("E5",r.state,office_of(src),r.district,r.candidate,f"write-in row (writein=TRUE) with party '{r.party_d}', {int(r.votes)} votes ({100*r.votes/r.total:.3f}%); the contest also has ballot candidate(s) of that party: {oth.candidate.tolist()}; {ref(r)}",
            "fyi","rule 11","","returns fix: when creating party_simplified, code write-in rows OTHER (not the nominee the CES showed); keep party_detailed. Harmless at candidate level; at the statewide House party level it adds 22/88 votes to DEM")

# ---------------- E7 ----------------
g2=d.groupby(["src","contest"])
for (src,c),g in g2:
    r0=g.iloc[0]; s=g.votes.sum(); tots=g.total.dropna().unique()
    if len(tots)>1:
        hit("E7",r0.state,office_of(src),r0.district,"(contest)",f"{len(tots)} distinct totalvotes in one contest: {tots.tolist()}; rows {g.row.tolist()} of {r0.file}","fyi","","","none: totals are recomputed (recalculate_total_votes)")
    t=tots[0] if len(tots) else np.nan
    if t>0 and abs(s-t)>0.5:
        pct=100*(s-t)/t; nvs=g[g.nonvote].votes.sum(); res=s-nvs-t
        expl=f"; non-vote rows in the contest sum to {int(nvs)}, residual after dropping them {res:+.0f}"
        ok=abs(res)<=0.005*t or abs(s-t)<=0.005*t
        if abs(s-t)<=0.005*t: expl=f"; non-vote rows are included in totalvotes here (they sum to {int(nvs)}); the rows fall {s-t:+.0f} short of/over totalvotes"
        hit("E7",r0.state,office_of(src),r0.district,"(contest)",f"sum of candidatevotes {int(s)} ≠ totalvotes {int(t)} ({pct:+.3f}%){expl}; rows {g.row.min()}–{g.row.max()} of {r0.file}","fyi" if ok else "decision","",
            "" if ok else "Which figure is right?","none: MEDSL totalvotes already excludes the blank/void rows; the pipeline recomputes totalvotes after the non-vote rows are dropped (E1)" if ok else "check against the official canvass")
    if t<=0 or pd.isna(t):
        hit("E7",r0.state,office_of(src),r0.district,"|".join(g.candidate),f"totalvotes={t} and candidatevotes={g.votes.tolist()}; rows {g.row.tolist()} of {r0.file}. MEDSL codebook: FL (and here OK) uncontested races carry a placeholder vote of 1","fyi","rule 14 (keep uncontested and disclose)","","none: winner gets 100% after recalculation; see E16")
    for _,r in g[g.votes>t].iterrows():
        if t>0: hit("E7",r.state,office_of(src),r.district,r.candidate,f"candidatevotes {int(r.votes)} > totalvotes {int(t)}; {ref(r)}","blocker","","","returns fix")
# 2x office median (House: district totals; statewide: compare to 2024 total ballots)
h=d[(d.src=="MEDSL_HOUSE")&~d.nonvote]
ct=h.groupby(["state","district"]).votes.sum(); med=ct[ct>10].median()
for _,r in h[h.votes>2*med].iterrows():
    hit("E7",r.state,"US House",r.district,r.candidate,f"candidatevotes {int(r.votes)} > 2× median House district candidate-vote total {int(med)}; {ref(r)}","decision","","Typo?","check")
for k,v in ct[ct>2*med].items():
    hit("E7",k[0],"US House",k[1],"(contest)",f"district candidate-vote sum {int(v)} > 2× median {int(med)}","decision","","Typo?","check")
for src in ["MEDSL_PRES","MEDSL_SEN","XLSX_SEN","XLSX_GOV"]:
    q=d[(d.src==src)&~d.nonvote]
    for c,g in q.groupby("contest"):
        r0=g.iloc[0]; s=g.votes.sum(); tb=T.get(r0.state,np.nan)
        if s>tb*1.0005:
            hit("E7",r0.state,office_of(src),r0.district,"(contest)",f"candidate-vote sum {int(s)} exceeds 2024 total ballots {int(tb)} in VEP_including_ineligible_felons.xlsx (ratio {s/tb:.4f})","decision" if s>tb*1.01 else "fyi","","Turnout figure rounded/estimated (G1) or vote error?","check (UF v0.4 rounded states: AL MS MO OK PA TN TX)")
# House district sums vs turnout by state
hs=h.groupby("state").votes.sum()
for st,v in hs.items():
    if v>T.get(st,np.inf)*1.0005:
        hit("E7",st,"US House","all","(state sum)",f"sum of House candidate votes across districts {int(v)} > 2024 total ballots {int(T[st])} (ratio {v/T[st]:.4f})","decision","","Rounded turnout or extra rows?","check")

# fusion: major line < minor line ; and raw-string mismatches between lines of one candidate
for src in ["MEDSL_HOUSE","MEDSL_SEN","XLSX_SEN"]:
    q=d[(d.src==src)&~d.nonvote].copy(); q["k"]=q.candidate.map(nkey)
    for (c,k),g in q.groupby(["contest","k"]):
        if len(g)<2: continue
        maj=g[g.ps2.isin(["DEM","REP"])]; mino=g[~g.ps2.isin(["DEM","REP"])]
        if len(maj) and len(mino) and mino.votes.max()>maj.votes.max():
            hit("E7",g.state.iloc[0],office_of(src),g.district.iloc[0],"|".join(g.candidate),f"fusion candidate has more votes on a minor line ({mino.votes.max():.0f}) than on the major line ({maj.votes.max():.0f}); rows {g.row.tolist()}","decision","rule 9","Swapped lines (cf. NY-17 2006)?","check NYS BOE canvass")
        if g.candidate.nunique()>1:
            hit("E7",g.state.iloc[0],office_of(src),g.district.iloc[0],"|".join(g.candidate),f"same candidate on {len(g)} lines under different strings {g.candidate.unique().tolist()} (parties {g.party_d.tolist()}, votes {g.votes.astype(int).tolist()}); the pipeline groups by the exact string, so the minor-line votes would go to OTHER; rows {g.row.tolist()} of {g.file.iloc[0]}",
                "blocker","rule 9","","returns fix: make the candidate string identical on every line (use the major-line spelling)")
# digit / ratio outliers vs prior
H22=pd.read_excel(R+"US_House_Returns_2006_2022.xlsx"); H22=H22[H22.year==2022]
p22=H22.groupby(["state","district"]).candidatevotes.sum()
for (st,di),v in ct.items():
    pv=p22.get((st,int(di)),np.nan)
    if pd.isna(pv): 
        hit("E7",st,"US House",di,"(contest)",f"no 2022 contest with this (state, district) in US_House_Returns_2006_2022.xlsx; 2024 sum {int(v)}","fyi","","","none (check E13/D3: unreported 2022 district)")
        continue
    ratio=v/pv if pv>0 else np.inf
    nd24=len(str(int(v))) if v>0 else 0; nd22=len(str(int(pv))) if pv>0 else 0
    if (ratio>2.5 or ratio<0.6) or abs(nd24-nd22)>=1 and (ratio>2 or ratio<0.5):
        hit("E7",st,"US House",di,"(contest)",f"2024 district candidate-vote sum {int(v)} vs 2022 {int(pv)} (ratio {ratio:.2f}; digits {nd24} vs {nd22})",
            "fyi" if (v<=10 or pv<=10) else "decision","", "" if (v<=10 or pv<=10) else "Explained by an unopposed race / placeholder in one year, or a vote error?",
            "none (placeholder or unopposed in one year; see E16/E13)" if (v<=10 or pv<=10) else "check against the state canvass")
S18=pd.read_excel(R+"US_Senate_Returns_2006_2022.xlsx"); 
P20=pd.read_excel(R+"President_Returns_2008_2020.xlsx"); P20=P20[(P20.year==2020)&~P20.candidate.isin(list(PIPE_NONVOTE)+["BLANK VOTES"])]
G20=pd.read_excel(R+"Governor_Returns_2006_2022.xlsx"); G20=G20[G20.year==2020]
prior={"MEDSL_PRES":P20.groupby("state").candidatevotes.sum(),
       "MEDSL_SEN":S18[(S18.year==2018)&(~S18.special)].groupby("state").candidatevotes.sum(),
       "XLSX_SEN":S18[(S18.year==2018)&(~S18.special)].groupby("state").candidatevotes.sum(),
       "XLSX_GOV":G20.groupby("state").candidatevotes.sum()}
plabel={"MEDSL_PRES":"2020 President","MEDSL_SEN":"2018 Senate (same class)","XLSX_SEN":"2018 Senate (same class)","XLSX_GOV":"2020 Governor"}
ratios={}
for src,pv in prior.items():
    q=d[(d.src==src)&~d.nonvote&(d.special!=True)]
    cs=q.groupby("state").votes.sum()
    rr=(cs/pv).dropna(); ratios[src]=rr
    medr=rr.median()
    for st,r_ in rr.items():
        if r_>1.5*medr or r_<medr/1.5 or len(str(int(cs[st])))!=len(str(int(pv[st]))) and (r_>1.3*medr or r_<medr/1.3):
            hit("E7",st,office_of(src),"statewide","(contest)",f"2024 candidate-vote sum {int(cs[st])} vs {plabel[src]} {int(pv[st])}: ratio {r_:.2f} (median across states {medr:.2f})","decision","","Real turnout change or vote error?","check")
# second sources
f=fec()
cols=[c for c in f.columns if c not in ("STATE","ELECTORAL VOTES","ELECTORAL VOTE: TRUMP (R)","ELECTORAL VOTE: HARRIS (D)","TOTAL VOTES","_row","WRITE-INS (SCATTERED)")]
p=d[d.src=="MEDSL_PRES"].copy()
def fcol(c):
    c=str(c).upper()
    for k in cols:
        if re.search(r"(^|[\s,/])"+re.escape(k)+r"($|[\s,/])",c): return k
    return "OTHER"
p["fec"]=p.candidate.map(fcol)
for _,r in f.iterrows():
    st=PO[r.STATE]; q=p[(p.state==st)&~p.nonvote]
    for k in ["HARRIS","TRUMP"]:
        mv=q[q.fec==k].votes.sum(); fv=r[k]
        if abs(mv-fv)>0: hit("E7",st,"President","nationwide",k,f"MEDSL {int(mv)} vs FEC {int(fv)} ({100*(mv-fv)/fv:+.3f}%)","fyi" if abs(mv-fv)<=0.005*fv else "blocker","","","check")
    mt=q.votes.sum(); ft=r["TOTAL VOTES"]
    if abs(mt-ft)/ft>0.0001:
        bits=[]
        for k in cols:
            fv=0 if pd.isna(r[k]) else r[k]; mv=q[q.fec==k].votes.sum()
            if fv!=mv: bits.append(f"{k} MEDSL {int(mv)} / FEC {int(fv)}")
        fs=0 if pd.isna(r["WRITE-INS (SCATTERED)"]) else r["WRITE-INS (SCATTERED)"]; ms=q[q.fec=="OTHER"].votes.sum()
        bits.append(f"unmatched/write-in rows MEDSL {int(ms)} / FEC scattered {int(fs)}")
        pct=100*(mt-ft)/ft
        hit("E7",st,"President","nationwide","(total)",f"after dropping non-vote rows, MEDSL candidate sum {int(mt)} vs FEC TOTAL VOTES {int(ft)} ({pct:+.3f}%; FEC row {int(r._row)}). Line items that differ: "+"; ".join(bits),
            "decision" if abs(pct)>=0.05 else "fyi","rule 7 (write-ins and scattering belong in the denominator)","" if abs(pct)<0.05 else "Add the FEC write-in/scattered votes missing from MEDSL?",
            "returns fix: add a write-in/scattered row from FEC" if pct<0 else "none (disclose)")
# Senate MEDSL vs xlsx
sm=d[(d.src=="MEDSL_SEN")&~d.nonvote].copy(); sx=d[d.src=="XLSX_SEN"].copy()
sm["k"]=np.where(sm.candidate=="OTHER","SCATTERED",sm.candidate.map(nkey)); sx["k"]=np.where(sx.candidate=="SCATTERED","SCATTERED",sx.candidate.map(nkey))
A=sm.groupby(["state","special","k"]).agg(mv=("votes","sum"),mrows=("row",lambda s: list(map(int,s))),mname=("candidate","first")).reset_index()
B=sx.groupby(["state","special","k"]).agg(xv=("votes","sum"),xrows=("row",lambda s: list(map(int,s))),xname=("candidate","first")).reset_index()
J=A.merge(B,on=["state","special","k"],how="outer").astype({"xrows":object,"mrows":object,"xname":object})
# fall back to (state, special, votes) for name-format differences
lo=J[J.xv.isna()].copy(); ro=J[J.mv.isna()].copy()
for i,r in lo.iterrows():
    m=ro[(ro.state==r.state)&(ro.special==r.special)&(ro.xv==r.mv)]
    if len(m)==1:
        j=m.index[0]; J.at[i,"xv"]=ro.at[j,"xv"]; J.at[i,"xrows"]=ro.at[j,"xrows"]; J.at[i,"xname"]=ro.at[j,"xname"]; J=J.drop(j); ro=ro.drop(j)
for _,r in J.iterrows():
    if pd.isna(r.mv) or pd.isna(r.xv) or abs(r.mv-r.xv)>0:
        big=max(np.nan_to_num(r.mv),np.nan_to_num(r.xv)); diff=np.nan_to_num(r.mv)-np.nan_to_num(r.xv)
        sev="fyi" if abs(diff)<=0.005*big else "decision"
        hit("E7",r.state,"US Senate","statewide"+(" (special)" if r.special else ""),f"{r.mname} / {r.xname}",
            f"MEDSL {r.mv} (rows {r.mrows}) vs xlsx {r.xv} (rows {r.xrows}); diff {diff:+.0f}"+(" ; xlsx NY rows cite elections.ny.gov certified results (D+WF and R+CRV lines split)" if r.state=="NEW YORK" else "")+(" ; xlsx AZ SCATTERED row cites Wikipedia" if r.state=="ARIZONA" else ""),
            sev,"","" if sev=="fyi" else "Which source?","none (disclose); prefer the certified source")
mt=sm.groupby(["state","special"]).votes.sum(); xt=sx.groupby(["state","special"]).votes.sum()
for k in mt.index.union(xt.index):
    a,b=mt.get(k,np.nan),xt.get(k,np.nan)
    if a!=b: hit("E7",k[0],"US Senate","statewide"+(" (special)" if k[1] else ""),"(total)",f"candidate-vote sum excl. non-vote rows: MEDSL {a} vs xlsx {b} ({100*(a-b)/b:+.3f}%)","fyi" if abs(a-b)<=0.005*b else "decision","","","none (disclose)")

# ---------------- E8 ----------------
for src,g in d.groupby("src"):
    key=["state","district","special","candidate","party_d","mode"]
    dup=g[g.duplicated(key,keep=False)]
    for k,gg in dup.groupby(key,dropna=False):
        same=gg.votes.nunique()==1
        hit("E8",gg.state.iloc[0],office_of(src),gg.district.iloc[0],gg.candidate.iloc[0],f"{len(gg)} rows share (state, office, district, candidate, party, mode); votes {gg.votes.tolist()} ({'identical' if same else 'differ'}); rows {gg.row.tolist()}","blocker" if same else "decision","","" if same else "Two contests merged?","returns fix: drop the duplicate" if same else "check")
    # same candidate twice, different party, outside fusion states
    q=g[~g.nonvote]
    dd=q[q.duplicated(["state","district","special","candidate"],keep=False)]
    for k,gg in dd.groupby(["state","district","special","candidate"]):
        if gg.state.iloc[0] in ("NEW YORK","CONNECTICUT") : continue
        hit("E8",k[0],office_of(src),k[1],k[3],f"same candidate string on {len(gg)} rows with parties {gg.party_d.tolist()} votes {gg.votes.tolist()}; rows {gg.row.tolist()}","decision","rule 9","Fusion lines or duplicated rows?","check")

# ---------------- E9 ----------------
grx=re.compile(r"Ã|â€|Â|\?|\t|#|\*|\s{2,}|\\")
for src,g in d.groupby("src"):
    for _,r in g.iterrows():
        c=str(r.candidate); why=[]
        if grx.search(c): why.append("pattern "+repr(grx.search(c).group(0)))
        if c!=c.strip(): why.append("leading/trailing space")
        toks=re.findall(r"[^\W\d_]+",c)
        if any(t.islower() and len(t)>1 for t in toks) and not c.islower(): 
            lt=[t for t in toks if t.islower() and len(t)>1]
            if lt and not all(t in ("de","la","van","von","du","del","da","di","le") for t in lt): why.append(f"lowercase token {lt}")
        if c.isupper() and re.search(r"[a-zà-ÿ]",c): why.append("mixed case inside an all-caps name")
        if re.search(r"[a-zà-ÿ]",c) and re.sub(r"[^A-Za-zÀ-ÿ]","",c).isupper()==False and src.startswith("MEDSL") and re.search(r"[A-Z]{3,}",c): why.append("lowercase letter inside an all-caps MEDSL name")
        if why:
            hit("E9",r.state,office_of(src),r.district,c,f"{'; '.join(sorted(set(why)))}; {ref(r)}","fyi","","","returns fix: clean the name string (CES name matching is fuzzy, but the exact string must agree across fusion lines and with any override row)")

# ---------------- E10 ----------------
for src,g in d[d.state.isin(["ALASKA","MAINE"])].groupby("src"):
    for c,gg in g.groupby("contest"):
        ex=gg[gg.candidate.str.contains("EXHAUST",case=False)]
        dupc=gg[gg.duplicated("candidate",keep=False)&~gg.nonvote]
        s=gg[~gg.nonvote].votes.sum(); tb=T.get(gg.state.iloc[0])
        note=f"{gg.state.iloc[0]} {office_of(src)} {gg.district.iloc[0]}: rows {gg.row.min()}–{gg.row.max()} of {gg.file.iloc[0]}; candidates {dict(zip(gg.candidate,gg.votes.astype(int)))}; candidate sum {int(s)} vs 2024 total ballots {int(tb)}"
        if len(ex) or len(dupc):
            hit("E10",gg.state.iloc[0],office_of(src),gg.district.iloc[0],"|".join(gg.candidate),note+f"; exhausted rows {ex.candidate.tolist()} dup rows {dupc.candidate.tolist()}","decision" if len(ex) else "blocker","rule 13",
                "Are these first-round counts? An 'EXHAUSTED BALLOTS' row usually comes from the final RCV round. Not verifiable from the files here (the ME legislature xlsx has no US House rows).","returns fix: replace ME-2 with the ME SoS first-round (round 1) counts and drop the exhausted row")
        else:
            hit("E10",gg.state.iloc[0],office_of(src),gg.district.iloc[0],"|".join(gg.candidate),note+"; no exhausted or duplicate rows","fyi","rule 13","","none")
# ---------------- E14 ----------------
for src,g in d[~d.nonvote].groupby("src"):
    for c,gg in g.groupby("contest"):
        for party in ["DEM","REP"]:
            m=gg[(gg.ps2==party)]
            if m.candidate.map(nkey).nunique()>1:
                st=gg.state.iloc[0]
                tt=gg.votes.sum()
                desc="; ".join(f"{a} {int(v)} ({100*v/tt:.1f}%)" for a,v in zip(m.candidate,m.votes))
                wi=m[m.writein==True]
                if len(wi)==len(m)-1 and len(wi)>0: 
                    continue  # reported under E5 write-ins
                top=gg.loc[gg.votes.idxmax()]
                hit("E14",st,office_of(src),gg.district.iloc[0],"|".join(m.candidate),f"{m.candidate.map(nkey).nunique()} {party} candidates: {desc}; top: {top.candidate} {100*top.votes/tt:.1f}%"+("; LA November open primary" if st=="LOUISIANA" else "")+("; top-two general" if st in ("CALIFORNIA","WASHINGTON") else ""),
                    "fyi","rule 14 (keep jungle/same-party races)" + ("; rule 6" if st=="LOUISIANA" else ""),"" if st!="LOUISIANA" or top.votes/tt>0.5 else "Winner below 50%: was there a December runoff?","none (disclose)")
    bad=g[(g.stage.notna())&(~g.stage.astype(str).str.upper().isin(["GEN"]))]
    for _,r in bad.iterrows(): hit("E14",r.state,office_of(src),r.district,r.candidate,f"stage={r.stage}; {ref(r)}","decision","","Non-general stage?","check")
h0=house(); h0=h0[h0.year=="2024"]
if (h0.runoff!="FALSE").any(): hit("E14","ALL","US House","all","",f"runoff TRUE rows: {(h0.runoff!='FALSE').sum()}","decision","","","check")

# ---------------- E15 / E16 ----------------
for src,g in d[~d.nonvote].groupby("src"):
    for c,gg in g.groupby("contest"):
        if gg.special.iloc[0]==True and gg.state.iloc[0] in ("CALIFORNIA","NEBRASKA"): spec=True
        else: spec=False
        tt=gg.votes.sum(); top=gg.loc[gg.votes.idxmax()]
        parties=set(gg.ps2)
        st=gg.state.iloc[0]; di=gg.district.iloc[0]
        if top.ps2=="OTHER" or not {"DEM","REP"}<=parties:
            desc="; ".join(f"{a} [{b}] {int(v)} ({100*v/tt:.1f}%)" for a,b,v in gg.sort_values("votes",ascending=False)[["candidate","ps2","votes"]].head(4).values)
            if top.ps2=="OTHER":
                sec=gg[gg.ps2.isin(["DEM","REP"])].sort_values("votes",ascending=False)
                ben=sec.iloc[0] if len(sec) else None
                hit("E15",st,office_of(src),di,top.candidate,f"top candidate is OTHER: {desc}; {top.file}. Without the two rows the candidate benchmark is the independent and the party benchmark is OTHER, unlike the 2012/2018 practice","blocker","rule 8","" ,
                    f"override row (Year, State, Office, District, Candidate): 2024, \"{st}\", \"US Senate\", \"statewide\", \"{ben.candidate if ben is not None else '?'}\"; modal_exceptions row (Year, State, Variable, Category): 2024, \"{st}\", \"U.S. Senate\", \"{'Republican' if ben is not None and ben.ps2=='REP' else 'Democrat'}\"")
            else:
                missing=sorted({"DEM","REP"}-parties)
                lvl="fyi"
                q=""
                if spec: q=""
                hit("E15",st,office_of(src),di,top.candidate,f"{'/'.join(missing)} absent; {desc}"+(" (concurrent special: dropped by rule 12)" if spec else ""),lvl,"rule 6; rule 14" + ("; rule 12" if spec else ""),q,"none (disclose)")
        sh=top.votes/tt if tt>0 else np.nan
        if sh>=0.99:
            hit("E16",st,office_of(src),di,top.candidate,f"winner share {100*sh:.2f}% ({int(top.votes)} of {int(tt)}); other rows {gg[gg.row!=top.row].candidate.tolist()}; {ref(top)}","fyi","rule 14","","none (keep uncontested and disclose)" + ("; placeholder vote of 1 (FL/OK convention) gives 100%" if top.votes<=1 else ""))
    for _,r in g[g.votes==0].iterrows():
        hit("E16",r.state,office_of(src),r.district,r.candidate,f"0-vote row; party {r.party_d}; writein={r.writein}; {ref(r)}","fyi","","","none (harmless; drop if not on the ballot)")
# ---------------- E18 ----------------
for src,g in d.groupby("src"):
    u=g[g.unofficial==True]
    for c,gg in u.groupby("contest"):
        hit("E18",gg.state.iloc[0],office_of(src),gg.district.iloc[0],"|".join(gg.candidate),f"unofficial=TRUE on rows {gg.row.tolist()}; version {gg.version.unique().tolist()}"+("; the xlsx copies these same numbers with source=MEDSL DOI" if src=="MEDSL_SEN" else ""),
            "decision","","Replace with certified state canvass numbers?","returns fix: verify against the state's certified canvass (AZ, WA SoS; CA SoS Statement of Vote; NE SoS official report)")
    vs=g.version.dropna().unique().tolist()
    hit("E18","ALL",office_of(src),"all","(file)",f"{g.file.iloc[0]}: version stamps {vs}; rows with a source value {g.source.notna().sum()}/{len(g)}; source values {g.source.dropna().map(lambda s: s.split('/')[2] if '//' in s else s).value_counts().to_dict()}",
        "fyi","catalog E18 (every 2024 row carries a source)","","returns fix: add a `source` column (MEDSL Dataverse DOI + version, or FEC/SoS URL) to every row" if not g.source.notna().all() else "none")
# ---------------- E19 ----------------
exp={"MEDSL_PRES":{"US PRESIDENT"},"MEDSL_SEN":{"US SENATE"},"XLSX_SEN":{"US SENATE"},"MEDSL_HOUSE":{"US HOUSE"},"XLSX_GOV":{"GOVERNOR"}}
for src,g in d.groupby("src"):
    for col in ["state","office","district","candidate","votes"]:
        n=g[col].isna().sum()
        if n: hit("E19","ALL",office_of(src),"all","",f"{n} NA in key column {col}: rows {g[g[col].isna()].row.tolist()}","blocker","","","returns fix")
    bad=g[~g.office.isin(exp[src])]
    if len(bad): hit("E19","ALL",office_of(src),"all","",f"unexpected office {bad.office.unique()}","blocker","","","fix")
    ns=g.state.nunique(); hit("E19","ALL",office_of(src),"all","(file)",f"{ns} states; offices {g.office.unique().tolist()}; districts {sorted(g.district.astype(str).unique().tolist())[:8]}...","fyi","","","none")
# candidate field holding a party label
for _,r in d[d.candidate.astype(str).str.upper().isin(["CONSERVATIVE","DEMOCRAT","REPUBLICAN","WORKING FAMILIES","LIBERTARIAN","GREEN","INDEPENDENT"])].iterrows():
    hit("E19",r.state,office_of(r.src),r.district,r.candidate,f"candidate field holds a party name: candidate='{r.candidate}', party='{r.party_d}', fusion={r.get('fusion')}, {int(r.votes)} votes ({100*r.votes/r.total:.2f}%); {ref(r)}","decision","rule 9","Which candidate's line is this? The candidate name is missing, so rule 9 cannot be applied. The 2022 repo file keeps the same CT lines as OTHER ('FAMILIES, WORKING', 'INDEPENDENT'), which is itself inconsistent with rule 9.",
        "returns fix: look up the certified canvass (CT SoS Statement of Vote; NYS BOE) and put the endorsed candidate's exact major-line string on the row. If it is a D/R candidate's line, the share moves by the row's % (CT-1 3.3 pts)")
# ---------------- AK official cross-check (E10) ----------------
ak_off={"NICK BEGICH":159550,"ERIC HAFNER":3417,"JOHN WAYNE HOWE":13010,"MARY SATTLER PELTOLA":152828,"WRITEIN":750}
q=d[(d.src=="MEDSL_HOUSE")&(d.state=="ALASKA")]
mm={c:int(v) for c,v in zip(q.candidate,q.votes)}
hit("E10","ALASKA","US House","0","BEGICH|PELTOLA|HOWE|HAFNER|WRITEIN",f"MEDSL rows 32472–32476 {mm} equal the AK Division of Elections OFFICIAL Election Summary Report (11/30/2024) first-preference totals exactly: Begich 159,550; Hafner 3,417; Howe 13,010; Peltola 152,828; write-in 750; Total Votes 329,555 (raw/2024_returns/legislature/AK/AK_stateleg_district_sos.pdf p.2; text lines 36–48). Howe is 'INDEPENDENCE' in MEDSL, AIP on the ballot",
    "fyi" if mm==ak_off else "blocker","rule 13","","none: first-round counts confirmed")
ak_p={"HARRIS, KAMALA D.":140026,"TRUMP, DONALD J.":184458}
q=d[(d.src=="MEDSL_PRES")&(d.state=="ALASKA")]
hit("E10","ALASKA","President","nationwide","HARRIS|TRUMP|...",f"MEDSL AK president rows sum {int(q.votes.sum())}; AK official summary p.1: Harris/Walz 140,026, Trump/Vance 184,458, Total Votes 338,177 (Trump >50% in round 1, so first round = final). MEDSL Harris {int(q[q.candidate=='HARRIS, KAMALA D.'].votes.iloc[0])}, Trump {int(q[q.candidate=='TRUMP, DONALD J.'].votes.iloc[0])}","fyi","rule 13","","none")
# ---------------- Inventory §4 format rules ----------------
FMT="FMT(inv §4)"
def cols_of(f): return list(pd.read_excel(R+f,nrows=1).columns)
schema={"President":cols_of("President_Returns_2008_2020.xlsx"),"US Senate":cols_of("US_Senate_Returns_2006_2022.xlsx"),"US House":cols_of("US_House_Returns_2006_2022.xlsx"),"Governor":cols_of("Governor_Returns_2006_2022.xlsx")}
src_cols={"President":list(pres().columns[:-1]),"US Senate (MEDSL)":list(sen().columns[:-1]),"US Senate (xlsx)":list(senx().columns[:-1]),"US House":list(house().columns[:-1]),"Governor":list(gov().columns[:-1])}
for k,c in src_cols.items():
    base=schema[k.split(" (")[0]]
    miss=[x for x in base if x not in c]; extra=[x for x in c if x not in base]
    hit(FMT,"ALL",k.split(" (")[0],"all","(columns)",f"{k} columns vs repo file {base}: missing {miss}; extra {extra}",
        "blocker" if any(x in miss for x in ["district","party_simplified","concurrent_special","special","stage","cand_num"]) else "fyi","inventory §4","",
        "returns fix: build the rows in the repo schema (see summary §Readiness)" if (miss or extra) else "none")
# TRUE/FALSE flags
for src,f,colsb in [("MEDSL_PRES","US_president_state_medsl.csv",["writein"]),("MEDSL_SEN","US_senate_us_state_medsl.csv",["special","writein","unofficial"]),("MEDSL_HOUSE","US_house_us_district_medsl.tab",["runoff","special","writein","unofficial","fusion_ticket"])]:
    raw=pres() if src=="MEDSL_PRES" else (sen() if src=="MEDSL_SEN" else house()[lambda x:x.year=="2024"])
    hit(FMT,"ALL",office_of(src),"all","(flags)",f"{f}: flag columns are text {{{', '.join(c+':'+str(sorted(raw[c].unique())) for c in colsb)}}}; read_excel on an xlsx written from these strings keeps them as character, and `concurrent_special == TRUE & special == TRUE` then compares strings",
        "blocker" if src=="MEDSL_SEN" else "fyi","inventory §4 (real TRUE/FALSE)","","returns fix: write logical TRUE/FALSE")
# president: one DEM, one REP per state
p=d[d.src=="MEDSL_PRES"]; cnt=p.groupby("state").ps2.apply(lambda s: ((s=="DEM").sum(),(s=="REP").sum()))
bad=cnt[cnt!=(1,1)]
hit(FMT,"ALL","President","nationwide","HARRIS|TRUMP",f"DEM/REP rows per state after recoding: {len(cnt)} states, all (1,1)={bad.empty}; NY fusion already pre-collapsed by MEDSL (rows 4635 'WORKING FAMILIES / DEMOCRAT' 4,619,195 and 4641 'CONSTITUTION / REPUBLICAN' 3,578,899, matching FEC); candidate strings are 'HARRIS, KAMALA D.' / 'TRUMP, DONALD J.' in all 51 states; no `district` column (must be the literal 'nationwide')",
    "fyi" if bad.empty else "blocker","inventory §4","","returns fix: add district='nationwide', stage='gen', special=FALSE; the CODEBOOK '24' labels must equal the chosen name strings")
# senate CA/NE flags
x=d[d.src=="XLSX_SEN"]
fl=x[x.state.isin(["CALIFORNIA","NEBRASKA"])].groupby(["state","special"]).concurrent_special.unique()
other=x[~x.state.isin(["CALIFORNIA","NEBRASKA"])].concurrent_special.unique()
hit(FMT,"CALIFORNIA|NEBRASKA","US Senate","statewide","SCHIFF/GARVEY; FISCHER/OSBORN; RICKETTS/LOVE",f"xlsx: {fl.to_dict()} ; all other states concurrent_special={other.tolist()}. Regular rows special=FALSE/concurrent=TRUE, special rows TRUE/TRUE, so AHQ:126–127 drops the two specials and keeps Schiff–Garvey and Fischer–Osborn. MEDSL has no concurrent_special column: with MEDSL as is, CA and NE would each sum regular+special into one statewide contest (recalculate_total_votes groups by state/year/office)",
    "fyi","rule 12; inventory §4","","none for the xlsx; returns fix (add concurrent_special) if MEDSL is used")
# house district coding / TX-18 / WI-8 / DC
h=d[d.src=="MEDSL_HOUSE"]
al=h[h.district=="0"].state.unique().tolist()
hit(FMT,"ALL","US House","all","(district)",f"district values are integer strings 0–52; at-large coded 0 in {sorted(al)}; 436 contests = 435 + DC (DC rows 32683–32689: Norton D 251,540; Alexander R 19,765; Freeman, Brown, write-in, plus OVER/UNDER VOTES rows). special=FALSE and stage=GEN on all 1,353 rows",
    "fyi","inventory §4","","none (normalize_cd maps 0→1)")
tx=h[(h.state=="TEXAS")&(h.district=="18")]; wi=h[(h.state=="WISCONSIN")&(h.district=="8")]
hit(FMT,"TEXAS|WISCONSIN","US House","18|8","TURNER/CENTONZE; WIED/LYERLY",f"TX-18 has one contest: {dict(zip(tx.candidate,tx.votes.astype(int)))} (rows {tx.row.tolist()}); WI-8 one contest: {dict(zip(wi.candidate,wi.votes.astype(int)))} (rows {wi.row.tolist()}). No special=TRUE rows in 2024. Outside knowledge (not in the files): TX-18 and WI-8 each also held a same-day unexpired-term special; the TX-18 special winner (Erica Lee Carter) is absent here, so these are the regular-race rows. For WI-8 the file cannot show which contest the counts belong to, and whether the special had the same candidates is unverified",
    "fyi","rule 12; inventory §4","WI-8: confirm against the WI Elections Commission canvass that 240,040/178,666/272 are the regular-term counts","none for TX-18; verify WI-8")
# governor cand_num
g=d[d.src=="XLSX_GOV"]
cn=g.groupby("state").apply(lambda q: (sorted(q[q.party_s=="DEM"].cand_num.tolist()),sorted(q[q.party_s=="REP"].cand_num.tolist()),int(q.cand_num.notna().sum())))
okg=all(v[0]==[1.0] and v[1]==[2.0] and v[2]==2 for v in cn)
hit(FMT,"ALL","Governor","statewide","(cand_num)",f"cand_num per state (DEM, REP, n non-NA): {cn.to_dict()}; all exactly 1=DEM, 2=REP and no third cand_num: {okg}. writein/special are real booleans; party_simplified in {sorted(g.party_s.unique())}; every row has a source URL; sum of candidatevotes = totalvotes in all 11 states",
    "fyi","inventory §4","Set cand_num 3 for any third candidate the CES listed (e.g., UT Lyman, row 31) - depends on the CES GovCand3 list (the CES-list agent's B/D4 check)","none unless the CES listed a third candidate")

pd.DataFrame(H).to_csv(OUT+"/hits_raw.csv",index=False)
print(pd.DataFrame(H).groupby(["check_id","severity"]).size())
json.dump({k:{kk:round(vv,3) for kk,vv in v.items()} for k,v in ratios.items()},open(OUT+"/_ratios.json","w"))
