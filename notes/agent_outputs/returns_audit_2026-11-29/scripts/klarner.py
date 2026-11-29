import pandas as pd, sys
sys.path.insert(0,'/home/claude/audit_dupes/scripts')
from common import *
KP='/home/claude/kl_in/legislative_vote_share_agent_bundle/source/klarner_v1_candidate_returns.csv'
AB={'AL':'Alabama','AK':'Alaska','AZ':'Arizona','AR':'Arkansas','CA':'California','CO':'Colorado','CT':'Connecticut','DE':'Delaware','FL':'Florida','GA':'Georgia','HI':'Hawaii','ID':'Idaho','IL':'Illinois','IN':'Indiana','IA':'Iowa','KS':'Kansas','KY':'Kentucky','LA':'Louisiana','ME':'Maine','MD':'Maryland','MA':'Massachusetts','MI':'Michigan','MN':'Minnesota','MS':'Mississippi','MO':'Missouri','MT':'Montana','NE':'Nebraska','NV':'Nevada','NH':'New Hampshire','NJ':'New Jersey','NM':'New Mexico','NY':'New York','NC':'North Carolina','ND':'North Dakota','OH':'Ohio','OK':'Oklahoma','OR':'Oregon','PA':'Pennsylvania','RI':'Rhode Island','SC':'South Carolina','SD':'South Dakota','TN':'Tennessee','TX':'Texas','UT':'Utah','VT':'Vermont','VA':'Virginia','WA':'Washington','WV':'West Virginia','WI':'Wisconsin','WY':'Wyoming'}
def klarner():
    p='/home/claude/audit_dupes/cache/klarner.pkl'
    import os
    if os.path.exists(p): return pd.read_pickle(p)
    k=pd.read_csv(KP,low_memory=False)
    k=k[(k.month==11)&(k.etype=='g')&(k.year>=2006)].copy()
    k['state']=k.sab.map(AB); k['office']=k.sen.map({0:'State House',1:'State Senate'})
    k['sn']=k.cand.astype(str).map(lambda c:surname(c))
    k.to_pickle(p); return k
