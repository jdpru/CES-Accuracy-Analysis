import pandas as pd
S="/private/tmp/claude-501/-Users-jdpruett-Repos-CES-Accuracy-Analysis--claude-worktrees-2024-ces-data-validation-d84163/65f05fb8-58b6-4a58-9b90-b4e337bcb08c/scratchpad"
F=S+"/raw/2024_returns/federal/"
R="/Users/jdpruett/Repos/CES Accuracy Analysis/data/Benchmarks/Election Returns/"
def pres():
    d=pd.read_csv(F+"US_president_state_medsl.csv",keep_default_na=False,na_values=[""],dtype=str)
    d["_row"]=d.index+2
    return d[d.year=="2024"].copy()
def sen():
    d=pd.read_csv(F+"US_senate_us_state_medsl.csv",keep_default_na=False,na_values=[""],dtype=str)
    d["_row"]=d.index+2
    return d[d.year=="2024"].copy()
def house():
    d=pd.read_csv(F+"US_house_us_district_medsl.tab",keep_default_na=False,na_values=[""],dtype=str)
    d["_row"]=d.index+2
    return d
def senx():
    d=pd.read_excel("/Users/jdpruett/Downloads/US_Senate_Returns_2024.xlsx"); d["_row"]=d.index+2; return d
def gov():
    d=pd.read_excel("/Users/jdpruett/Downloads/Governor_Returns_2024.xlsx"); d["_row"]=d.index+2; return d
