import openpyxl, sys, pandas as pd, re
wb=openpyxl.load_workbook(sys.argv[1],read_only=True,data_only=True)
ws=wb["22"]
for i,row in enumerate(ws.iter_rows(min_row=3,values_only=True),start=3):
    if row[6] is not None or row[7] is not None: print(i,row[6:12] if i>240 else row[6:10])
