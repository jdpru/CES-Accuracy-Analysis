import pandas as pd, numpy as np, re, sys
sys.path.insert(0,'/home/claude/audit_dupes/scripts')
from load import load, B
WI_RE=re.compile(r"write|scatter|all others|^others?$|miscellaneous|w/i|unassigned|not assigned|^misc", re.I)
NONVOTE_RE=re.compile(r"blank|under ?vote|over ?vote|undervote|overvote|spoil|void|none of th|over/under|exhaust|reject|^total|total votes|ballots cast|times counted|registered|turnout|precincts|^votes$|invalid|null|empty|scattered blank|^nota$", re.I)
RACE={'State House':'ST_REP_PARTY_rc','State Senate':'ST_SENATOR_PARTY_rc','Attorney General':'AG_PARTY_rc','Secretary of State':'SECSTATE_PARTY_rc'}
def prep(k='sl'):
    d=load(k).copy()
    d['year']=pd.to_datetime(d.election_date).dt.year
    d['cand']=d.candidate.astype(str)
    d['po']=d.party_original.astype(str)
    d['wi']=d.cand.str.contains(WI_RE)|d.po.str.contains(WI_RE)
    d['added_wi']=d.cand.eq('Write-in and scattering votes')&d.office_district.astype(str).str.contains('All districts',na=False)
    return d
def mixed():
    return pd.read_excel(B+"data/misc./mixed_in_special_election_candidates.xlsx")
def skips():
    s=pd.read_excel(B+"data/misc./skip_conditions_final.xlsx"); s=s[s['Skip?']==True]
    return set(zip(s.State.str.upper(),s.Year.astype(int),s.Race))
def shares_csv():
    return pd.read_csv(B+"notes/our_statewide_legislative_shares.csv")
def analysis_rows(d):
    """rows the analysis uses: anti-join mixed-in by office_district,candidate,year (as in analysisHQ.Rmd)"""
    m=mixed(); key=set(zip(m.office_district,m.candidate,m.year.astype(int)))
    flag=[(a,b,c) in key for a,b,c in zip(d.office_district,d.candidate,d.year)]
    return d[~np.array(flag)]
def used_map():
    s=shares_csv(); return {(r.state,int(r.year),r.office):bool(r.used_in_paper) for r in s.itertuples()}
def party3(ps):
    return np.where(ps=='Democrat','D',np.where(ps=='Republican','R','O'))
def primary_party(d):
    """fusion rule like make_bp_prop_table; cross-nominees -> assigned or Other"""
    d=d.copy(); d['P']=party3(d.party_simplified.astype(str).values)
    pol=d.po.str.lower(); d['drl']=pol.str.contains('dem')&pol.str.contains('rep')&d.party_original.notna()
    g=d.groupby(['year','state','office_district','district','candidate'],dropna=False)
    anyD=g.P.transform(lambda s:(s=='D').any()); anyR=g.P.transform(lambda s:(s=='R').any()); anyX=g.drl.transform('any')
    cross=(anyD&anyR)|anyX
    d['PP']=np.where(cross,'X',np.where(anyD,'D',np.where(anyR,'R','O')))
    x=pd.read_excel(B+"data/misc./cross_nominee_party.xlsx")
    am={(r.state.upper(),int(r.year),r.office_district,r.candidate):r.assigned_party for r in x.itertuples()}
    asg=[am.get((s.upper(),y,od,c)) for s,y,od,c in zip(d.state,d.year,d.office_district,d.candidate)]
    asg=pd.Series(asg,index=d.index).map({'Democrat':'D','Republican':'R'})
    d['PP']=np.where((d.PP=='X')&asg.notna(),asg,d.PP); d['PP']=np.where(d.PP=='X','O',d.PP)
    return d
def chamber_shares(d):
    d=primary_party(d)
    t=d.groupby(['state','year','office','PP']).votes.sum().unstack(fill_value=0)
    for c in 'DRO':
        if c not in t: t[c]=0
    t['T']=t.D+t.R+t.O
    t['d_pct']=100*t.D/t['T']; t['r_pct']=100*t.R/t['T']; t['o_pct']=100*t.O/t['T']
    return t.reset_index()

SUFFIX={'jr','sr','ii','iii','iv','v','jr.','sr.'}
def surname(c):
    c=str(c).strip().strip(',').strip()
    c=re.sub(r'\(.*?\)','',c); c=re.sub(r'"[^"]*"','',c)
    if ',' in c:
        a,b=c.split(',',1); bt=b.strip().lower().strip('.')
        if bt and bt not in SUFFIX: c=a
        else: c=a
    toks=[t for t in re.split(r'[\s\.]+',c.lower()) if t and t.strip('.') not in SUFFIX]
    return re.sub(r'[^a-z\-\']','',toks[-1]) if toks else ''
def normname(c):
    c=str(c).lower(); c=re.sub(r'\(.*?\)|"[^"]*"','',c)
    toks=[t for t in re.split(r'[^a-z]+',c) if t and t not in SUFFIX and len(t)>1]
    return ' '.join(sorted(toks))
ORD=re.compile(r'(\d+)(st|nd|rd|th)\b')
def normdist(od,state=''):
    s=str(od).lower()
    s=s.replace(str(state).lower(),' ')
    s=ORD.sub(r'\1',s)
    for w in ['state house of representatives','house of representatives','house of delegates','state representative','state senator','state senate','representative in state legislature','state assembly','assembly district','assembly','representative','senate','senator','house','delegate','legislative district','district','dist.','dist','county','position','seat','rep.','state','in','legislature','the','of','sen.','no.','rep','sen','no','sd','hd','ld','general court','floterial','member']:
        s=re.sub(r'\b'+re.escape(w)+r'\b',' ',s)
    s=re.sub(r'\b0+(\d)',r'\1',s)
    s=re.sub(r'[^a-z0-9]+',' ',s).strip()
    return s
