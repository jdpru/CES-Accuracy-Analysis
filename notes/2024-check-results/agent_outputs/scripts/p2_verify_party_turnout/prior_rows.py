import sys, pandas as pd
ER = sys.argv[1]
H = pd.read_excel(f'{ER}/US_House_Returns_2006_2022.xlsx')
Se = pd.read_excel(f'{ER}/US_Senate_Returns_2006_2022.xlsx')
P = pd.read_excel(f'{ER}/President_Returns_2008_2020.xlsx')
SL = pd.read_excel(f'{ER}/State_Legislative_and_Constitutional_Offices_2006_2023.xlsx')
def show(df, nm, r):
    # try excel row (r-2 index) and pandas index r
    for lab, idx in [('xlrow', r-2), ('idx', r)]:
        if 0 <= idx < len(df):
            row = df.iloc[idx]
            keep = [c for c in df.columns if c in ('year','election_date','state','office','district','candidate','name','party_detailed','party_simplified','party_original','candidatevotes','votes','office_name','district_name','writein')]
            print(nm, r, lab, row[keep].to_dict())
checks = [(Se,'Senate',1812),(SL,'SL',99602),(H,'House',11503),(H,'House',11779),(H,'House',11781),(H,'House',9103),(Se,'Senate',1526),(Se,'Senate',1719),(P,'Pres',1189),(H,'House',10807),(H,'House',12030),(H,'House',12612),(H,'House',12211),(H,'House',12223),(SL,'SL',105188),(SL,'SL',98772),(SL,'SL',96313),(SL,'SL',96520),(SL,'SL',96680),(H,'House',10340),(H,'House',11786),(SL,'SL',107278),(SL,'SL',52836),(Se,'Senate',1563)]
for df,nm,r in checks: show(df,nm,r)
print(SL.columns.tolist())
