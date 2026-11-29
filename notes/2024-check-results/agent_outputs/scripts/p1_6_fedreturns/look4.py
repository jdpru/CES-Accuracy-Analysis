import sys, openpyxl
wb=openpyxl.load_workbook(sys.argv[1],data_only=True); ws=wb.worksheets[0]
for i,r in enumerate(ws.iter_rows(min_row=48,max_row=75,values_only=True),start=48): print(i,[x for x in r if x is not None])
