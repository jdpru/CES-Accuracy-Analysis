"""Match a candidate name the CES showed to the returns. Surname plus given-name agreement,
with a fuzzy fallback for spelling differences."""
import re, unicodedata
from difflib import SequenceMatcher as SM
NICK = {"bob":"robert","rob":"robert","bobby":"robert","bill":"william","billy":"william","will":"william","jim":"james","jimmy":"james","mike":"michael","dan":"daniel","danny":"daniel","dave":"david","tom":"thomas","joe":"joseph","chuck":"charles","charlie":"charles","dick":"richard","rick":"richard","rich":"richard","ted":"edward","ed":"edward","steve":"steven","stephen":"steven","ken":"kenneth","greg":"gregory","jeff":"jeffrey","tim":"timothy","pat":"patrick","matt":"matthew","chris":"christopher","liz":"elizabeth","beth":"elizabeth","sue":"susan","debbie":"deborah","deb":"deborah","kathy":"katherine","cathy":"catherine","larry":"lawrence","ron":"ronald","don":"donald","tony":"anthony","andy":"andrew","drew":"andrew","ben":"benjamin","sam":"samuel","nick":"nicholas","alex":"alexander","jerry":"gerald","gene":"eugene","hank":"henry","jack":"john","johnny":"john","jon":"john","doug":"douglas","ray":"raymond","fred":"frederick","walt":"walter","art":"arthur","al":"albert","vic":"victor","phil":"philip","phillip":"philip","russ":"russell","stan":"stanley","marty":"martin","gabby":"gabrielle","mandy":"amanda","mick":"michael","randy":"randall","terry":"terrence","vern":"vernon","lou":"louis","jake":"jacob","josh":"joshua","zach":"zachary","nate":"nathan","abby":"abigail","maggie":"margaret","peggy":"margaret","jenny":"jennifer","jen":"jennifer","cindy":"cynthia","sandy":"sandra","barb":"barbara","pete":"peter","leo":"leonard","ernie":"ernest","gus":"august","max":"maxwell","tammy":"tamara","val":"valerie","vicky":"victoria","vicki":"victoria","trish":"patricia","patty":"patricia"}
SUF = {"jr","sr","ii","iii","iv","v","dr","md","mr","mrs","ms","the","hon","phd"}
def toks(s):
    s = unicodedata.normalize("NFKD", str(s)); s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    s = s.replace("’","'")
    s = re.sub(r"[\(\[].*?[\)\]]"," ",s); s = re.sub(r"[\"“”].*?[\"“”]"," ",s)
    if "," in s:
        a,b = s.split(",",1)
        if re.sub(r"[^a-z]","",b) not in SUF: s = b+" "+a
        else: s = a
    s = s.replace("'","").replace("-"," ").replace("."," ")
    t = [w for w in re.findall(r"[a-z]+",s) if w not in SUF]
    return t
def score(a,b):
    """1 = same person by surname+given name; below ~0.80 = no match."""
    ta,tb = toks(a),toks(b)
    if not ta or not tb: return 0
    if set(ta)==set(tb): return 1.0
    la,lb = ta[-1],tb[-1]
    sim = SM(None,la,lb).ratio()
    if len(ta)==1 or len(tb)==1:                      # surname-only row in the returns
        return 0.9 if (ta[-1] in tb or tb[-1] in ta) else (0.82 if sim>=.88 else 0)
    surname_in = la in tb[1:] or lb in ta[1:]
    ga = {NICK.get(w,w) for w in ta[:-1]}; gb = {NICK.get(w,w) for w in tb[:-1]}
    given = bool(ga & gb) or any(x[0]==y[0] and (len(x)==1 or len(y)==1) for x in ga for y in gb) or any(len(x)>=3 and len(y)>=3 and (x.startswith(y[:3]) or y.startswith(x[:3])) for x in ga for y in gb)
    if (sim==1 or surname_in) and given: return 0.97
    if sim>=.8 and given: return 0.9
    if sim==1 or surname_in: return 0.8               # same surname, given name differs (middle names, nicknames)
    f = SM(None," ".join(ta)," ".join(tb)).ratio()
    return f if f>=.85 else f*0.8
def best(name, cands):
    """cands: list of (candidate, payload). Returns (score, candidate, payload)."""
    r = max(((score(name,c),c,p) for c,p in cands), key=lambda x:x[0], default=(0,None,None))
    return r
