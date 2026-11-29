import sys; sys.path.insert(0,'/home/claude/audit_dupes/scripts')
from common import *
_D=pd.read_pickle('/home/claude/audit_dupes/cache/sl_prep.pkl')
_A=analysis_rows(_D)
_cache={}
def chamber(s,y,o):
    k=(s,y,o)
    if k not in _cache:
        x=_A[(_A.state==s)&(_A.year==y)&(_A.office==o)]
        _cache[k]=primary_party(x)
    return _cache[k]
def effect(s,y,o,remove=(),add=None,set_votes=None):
    """remove: xrows; add: dict party->votes; set_votes: {xrow:new_votes}. returns string of share changes (pts) and new shares"""
    x=chamber(s,y,o).copy()
    def sh(z):
        T=z.votes.sum(); return {p:100*z.loc[z.PP==p,'votes'].sum()/T for p in 'DRO'},T
    cur,T0=sh(x)
    z=x[~x.xrow.isin(list(remove))].copy()
    if set_votes:
        for r,v in set_votes.items(): z.loc[z.xrow==r,'votes']=v
    if add:
        z=pd.concat([z,pd.DataFrame([{'PP':p,'votes':v} for p,v in add.items()])])
    new,T1=sh(z)
    return 'D %+.2f, R %+.2f, Other %+.2f (D %.2f->%.2f, R %.2f->%.2f)'%(new['D']-cur['D'],new['R']-cur['R'],new['O']-cur['O'],cur['D'],new['D'],cur['R'],new['R'])
def used(s,y,o):
    return used_map().get((s,y,o))
