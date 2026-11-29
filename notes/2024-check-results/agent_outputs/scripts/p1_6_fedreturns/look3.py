import sys, openpyxl
wb=openpyxl.load_workbook(sys.argv[1],data_only=True)
for ws in wb.worksheets:
    print("SHEET",ws.title,ws.max_row,ws.max_column)
    for r in ws.iter_rows(min_row=1,max_row=12,values_only=True): print(r)
