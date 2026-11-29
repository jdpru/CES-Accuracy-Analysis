import pandas as pd, sys
pd.set_option('display.width',250); pd.set_option('display.max_rows',500); pd.set_option('display.max_columns',50)
R=sys.argv[1]
for f in ['President_Returns_2008_2020.xlsx','US_Senate_Returns_2006_2022.xlsx','Governor_Returns_2006_2022.xlsx']:
    d=pd.read_excel(R+f)
    print('=====',f,d.shape); print(d.dtypes.to_string())
    print(d.party_simplified.value_counts(dropna=False).to_string())
    for c in ['district','stage','special','writein','concurrent_special','cand_num','office']:
        if c in d: print(c, d[c].value_counts(dropna=False).head(8).to_dict())
    print(d.tail(3).to_string())
