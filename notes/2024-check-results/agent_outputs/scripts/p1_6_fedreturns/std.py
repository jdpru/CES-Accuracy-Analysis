# Standardize the six 2024 sources into one long frame
import re, numpy as np, pandas as pd, openpyxl
from load import *
def b(x):
    return {"TRUE":True,"FALSE":False,"True":True,"False":False,True:True,False:False}.get(x, np.nan)
def std_all():
    out=[]
    p=pres()
    out.append(pd.DataFrame(dict(src="MEDSL_PRES",file="federal/US_president_state_medsl.csv",state=p.state,office="US PRESIDENT",district="nationwide",stage=np.nan,special=np.nan,
        candidate=p.candidate,party_d=p.party_detailed,party_s=p.party_simplified,writein=p.writein.map(b),mode=np.nan,votes=p.candidatevotes.astype(float),total=p.totalvotes.astype(float),
        row=p._row,unofficial=np.nan,version=p.version,source=np.nan)))
    s=sen()
    out.append(pd.DataFrame(dict(src="MEDSL_SEN",file="federal/US_senate_us_state_medsl.csv",state=s.state,office=s.office,district=s.district,stage=s.stage,special=s.special.map(b),
        candidate=s.candidate,party_d=s.party_detailed,party_s=s.party_simplified,writein=s.writein.map(b),mode=s["mode"],votes=s.candidatevotes.astype(float),total=s.totalvotes.astype(float),
        row=s._row,unofficial=s.unofficial.map(b),version=s.version,source=np.nan)))
    x=senx()
    out.append(pd.DataFrame(dict(src="XLSX_SEN",file="~/Downloads/US_Senate_Returns_2024.xlsx",state=x.state,office=x.office,district=x.district,stage=x.stage,special=x.special,
        candidate=x.candidate,party_d=x.party_detailed,party_s=x.party_simplified,writein=x.writein,mode=np.nan,votes=x.candidatevotes.astype(float),total=x.totalvotes.astype(float),
        row=x._row,unofficial=np.nan,version=np.nan,source=x.source,concurrent_special=x.concurrent_special)))
    h=house(); h=h[h.year=="2024"]
    out.append(pd.DataFrame(dict(src="MEDSL_HOUSE",file="federal/US_house_us_district_medsl.tab",state=h.state,office=h.office,district=h.district,stage=h.stage,special=h.special.map(b),
        candidate=h.candidate,party_d=h.party,party_s=np.nan,writein=h.writein.map(b),mode=h["mode"],votes=pd.to_numeric(h.candidatevotes,errors="coerce"),total=pd.to_numeric(h.totalvotes,errors="coerce"),
        row=h._row,unofficial=h.unofficial.map(b),version=h.version,source=np.nan,fusion=h.fusion_ticket.map(b))))
    g=gov()
    out.append(pd.DataFrame(dict(src="XLSX_GOV",file="~/Downloads/Governor_Returns_2024.xlsx",state=g.state,office=g.office,district=g.district,stage=g.stage,special=g.special,
        candidate=g.candidate,party_d=g.party_detailed,party_s=g.party_simplified,writein=g.writein,mode=np.nan,votes=g.candidatevotes.astype(float),total=g.totalvotes.astype(float),
        row=g._row,unofficial=np.nan,version=np.nan,source=g.source,cand_num=g.cand_num)))
    d=pd.concat(out,ignore_index=True)
    d["contest"]=d.src+"|"+d.state+"|"+d.district.astype(str)+"|"+d.special.astype(str)
    return d
def fec():
    wb=openpyxl.load_workbook(F+"US_president_state_fec.xlsx",data_only=True); ws=wb.worksheets[0]
    rows=list(ws.iter_rows(min_row=1,max_row=52,values_only=True))
    df=pd.DataFrame(rows[1:],columns=rows[0]); df["_row"]=range(2,53)
    return df
PO={'AL':'ALABAMA','AK':'ALASKA','AZ':'ARIZONA','AR':'ARKANSAS','CA':'CALIFORNIA','CO':'COLORADO','CT':'CONNECTICUT','DE':'DELAWARE','DC':'DISTRICT OF COLUMBIA','FL':'FLORIDA','GA':'GEORGIA','HI':'HAWAII','ID':'IDAHO','IL':'ILLINOIS','IN':'INDIANA','IA':'IOWA','KS':'KANSAS','KY':'KENTUCKY','LA':'LOUISIANA','ME':'MAINE','MD':'MARYLAND','MA':'MASSACHUSETTS','MI':'MICHIGAN','MN':'MINNESOTA','MS':'MISSISSIPPI','MO':'MISSOURI','MT':'MONTANA','NE':'NEBRASKA','NV':'NEVADA','NH':'NEW HAMPSHIRE','NJ':'NEW JERSEY','NM':'NEW MEXICO','NY':'NEW YORK','NC':'NORTH CAROLINA','ND':'NORTH DAKOTA','OH':'OHIO','OK':'OKLAHOMA','OR':'OREGON','PA':'PENNSYLVANIA','RI':'RHODE ISLAND','SC':'SOUTH CAROLINA','SD':'SOUTH DAKOTA','TN':'TENNESSEE','TX':'TEXAS','UT':'UTAH','VT':'VERMONT','VA':'VIRGINIA','WA':'WASHINGTON','WV':'WEST VIRGINIA','WI':'WISCONSIN','WY':'WYOMING'}
ABB={v:k for k,v in PO.items()}
NONVOTE=re.compile(r"BLANK|OVER ?VOTE|UNDER ?VOTE|VOID|EXHAUST|SPOIL|NONE OF THE ABOVE|TOTAL|SCATTER.*BLANK",re.I)
PIPE_NONVOTE={"OVER VOTE","OVERVOTE","OVERVOTES","OVER VOTES","BLANK VOTE","BLANK VOTES","UNDERVOTES","VOID","VOID VOTE"}
PIPE_LEFTOVER=re.compile(r"BLANK VOTE|UNDER ?VOTE|OVER ?VOTE|VOID")
def turnout24():
    d=pd.read_excel(R+"../VEP_including_ineligible_felons.xlsx",header=None)
    t=d.iloc[2:,[0,30]].dropna(); t.columns=["state","turnout"]; t["state"]=t.state.astype(str).str.upper().str.strip()
    t["state"]=t.state.replace({"WASHINGTON DC":"DISTRICT OF COLUMBIA","WASHINGTON, DC":"DISTRICT OF COLUMBIA"})
    return t[t.state.isin(PO.values())].set_index("state").turnout.astype(float)
def nkey(name):
    n=str(name).upper()
    n=re.sub(r'"[^"]*"',' ',n); n=re.sub(r"[.,'\-]"," ",n)
    toks=[t for t in n.split() if t not in {"JR","SR","II","III","IV","DR"} and len(t)>1]
    return " ".join(sorted(toks))
