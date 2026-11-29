import sys, pandas as pd, os
src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
for f in ["Governor_Returns_2006_2022.xlsx","President_Returns_2008_2020.xlsx","State_Legislative_and_Constitutional_Offices_2006_2023.xlsx","US_House_Returns_2006_2022.xlsx","US_Senate_Returns_2006_2022.xlsx"]:
    x = pd.read_excel(os.path.join(src,f), sheet_name=None)
    for k,v in x.items():
        print("=====",f,k,v.shape)
        print(v.dtypes.to_string())
        v.to_pickle(os.path.join(out, f.replace(".xlsx","")+("" if len(x)==1 else "__"+k)+".pkl"))
