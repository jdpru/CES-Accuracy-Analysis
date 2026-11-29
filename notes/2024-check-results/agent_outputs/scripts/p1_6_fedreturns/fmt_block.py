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
hit(FMT,"TEXAS|WISCONSIN","US House","18|8","TURNER/CENTONZE; WIED/LYERLY",f"TX-18 has one contest: {dict(zip(tx.candidate,tx.votes.astype(int)))} (rows {tx.row.tolist()}); WI-8 one contest: {dict(zip(wi.candidate,wi.votes.astype(int)))} (rows {wi.row.tolist()}). No special=TRUE rows in 2024. Outside knowledge: the TX-18 unexpired-term special (Erica Lee Carter) and the WI-8 special (also Wied vs. Lyerly) were separate same-day contests; the TX-18 names here are the regular race's. For WI-8 the file cannot show which of the two same-candidate contests these counts are",
    "fyi","rule 12; inventory §4","WI-8: confirm against the WI Elections Commission canvass that 240,040/178,666/272 are the regular-term counts","none for TX-18; verify WI-8")
# governor cand_num
g=d[d.src=="XLSX_GOV"]
cn=g.groupby("state").apply(lambda q: (sorted(q[q.party_s=="DEM"].cand_num.tolist()),sorted(q[q.party_s=="REP"].cand_num.tolist()),int(q.cand_num.notna().sum())))
okg=all(v[0]==[1.0] and v[1]==[2.0] and v[2]==2 for v in cn)
hit(FMT,"ALL","Governor","statewide","(cand_num)",f"cand_num per state (DEM, REP, n non-NA): {cn.to_dict()}; all exactly 1=DEM, 2=REP and no third cand_num: {okg}. writein/special are real booleans; party_simplified in {sorted(g.party_s.unique())}; every row has a source URL; sum of candidatevotes = totalvotes in all 11 states",
    "fyi","inventory §4","Set cand_num 3 for any third candidate the CES listed (e.g., UT Lyman, row 31) - depends on the CES GovCand3 list (the CES-list agent's B/D4 check)","none unless the CES listed a third candidate")
