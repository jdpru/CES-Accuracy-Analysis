import pandas as pd, os, sys
B="/mnt/user-data/uploads/CES Accuracy Analysis/"
ER=B+"data/Benchmarks/Election Returns/"
C="/home/claude/audit_dupes/cache/"
FILES={
 'sl':ER+"State_Legislative_and_Constitutional_Offices_2006_2023.xlsx",
 'sl_bak':ER+"_backup_2026-11-27/State_Legislative_and_Constitutional_Offices_2006_2023.xlsx",
 'sl24':ER+"State_Legislative_and_Constitutional_Offices_2024.xlsx",
 'house':ER+"US_House_Returns_2006_2022.xlsx",'senate':ER+"US_Senate_Returns_2006_2022.xlsx",
 'gov':ER+"Governor_Returns_2006_2022.xlsx",'pres':ER+"President_Returns_2008_2020.xlsx",
 'house24':ER+"US_House_Returns_2024.xlsx",'senate24':ER+"US_Senate_Returns_2024.xlsx",
 'gov24':ER+"Governor_Returns_2024.xlsx",'pres24':ER+"President_Returns_2024.xlsx",
}
def load(k):
    p=C+k+".pkl"
    if os.path.exists(p): return pd.read_pickle(p)
    df=pd.read_excel(FILES[k])
    df.insert(0,'xrow',range(2,len(df)+2))
    df.to_pickle(p); return df
if __name__=="__main__":
    for k in FILES:
        d=load(k); print(k,d.shape,list(d.columns))
