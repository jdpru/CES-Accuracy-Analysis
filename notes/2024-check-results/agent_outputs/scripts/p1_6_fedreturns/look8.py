import sys,re; sys.path.insert(0,sys.argv[1]); from load import *
pd.set_option("display.width",250); pd.set_option("display.max_rows",600); pd.set_option("display.max_colwidth",60)
rx=re.compile(r"BLANK|OVER ?VOTE|UNDER ?VOTE|VOID|EXHAUST|SPOIL|NONE OF THE ABOVE|TOTAL|SCATTER.*BLANK",re.I)
for f in ["US_House_Returns_2006_2022.xlsx","Governor_Returns_2006_2022.xlsx"]:
    d=pd.read_excel(R+f)
    m=d[d.candidate.astype(str).str.contains(rx)]
    print(f, len(d)); print(m.groupby(["year","candidate"]).size().to_string())
    print("party_simplified:",d.party_simplified.value_counts(dropna=False).to_dict())
    print("source by year:", d.groupby("year").source.apply(lambda s: s.isna().mean()).round(2).to_dict())
    if "concurrent_special" in d: print("cs:",d.groupby(["year"]).concurrent_special.value_counts(dropna=False).to_dict())
    if f.startswith("US_House"):
        dd=d[d.year==2022]; print(dd.party_detailed.value_counts().head(30).to_dict()); print(dd.district.value_counts().sort_index().head(3)); print(dd[dd.state=="ALASKA"].to_string())
