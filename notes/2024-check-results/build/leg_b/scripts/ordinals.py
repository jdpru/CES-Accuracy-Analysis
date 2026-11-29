import re
ONES = {"first":1,"second":2,"third":3,"fourth":4,"fifth":5,"sixth":6,"seventh":7,"eighth":8,"ninth":9,
        "tenth":10,"eleventh":11,"twelfth":12,"thirteenth":13,"fourteenth":14,"fifteenth":15,"sixteenth":16,
        "seventeenth":17,"eighteenth":18,"nineteenth":19}
TENS_ORD = {"twentieth":20,"thirtieth":30,"fortieth":40,"fiftieth":50,"sixtieth":60,"seventieth":70,
            "eightieth":80,"ninetieth":90,"hundredth":100}
TENS = {"twenty":20,"thirty":30,"forty":40,"fifty":50,"sixty":60,"seventy":70,"eighty":80,"ninety":90}
def ordinal_to_int(s):
    s = s.lower().replace("-", " ").split()
    n = 0
    for w in s:
        if w == "one" : n += 100 if False else 0
        if w == "hundred": n += 100; continue
        if w in ONES: n += ONES[w]
        elif w in TENS_ORD: n += TENS_ORD[w]
        elif w in TENS: n += TENS[w]
        elif w in ("one","and"): 
            if w == "one": n += 0
        else: raise ValueError(w)
    return n
