import pandas as pd, sys, openpyxl
R="/Users/jdpruett/Repos/CES Accuracy Analysis/data/Benchmarks/Election Returns/"
for f in ["President_Returns_2008_2020.xlsx","US_Senate_Returns_2006_2022.xlsx","US_House_Returns_2006_2022.xlsx","Governor_Returns_2006_2022.xlsx"]:
    wb=openpyxl.load_workbook(R+f,read_only=True); print(f, wb.sheetnames)
    d=pd.read_excel(R+f)
    print(d.dtypes.to_dict()); print(d.tail(2).to_string()); print()
for f in ["/Users/jdpruett/Downloads/US_Senate_Returns_2024.xlsx","/Users/jdpruett/Downloads/Governor_Returns_2024.xlsx"]:
    wb=openpyxl.load_workbook(f); print(f, wb.sheetnames, wb.properties.creator, wb.properties.created, wb.properties.modified, wb.properties.lastModifiedBy)
    for ws in wb.worksheets: print(ws.title, ws.max_row, ws.max_column)
