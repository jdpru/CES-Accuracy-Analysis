import openpyxl, sys
wb=openpyxl.load_workbook(sys.argv[1],read_only=True,data_only=True)
print(wb.sheetnames)
for sh,lo,hi in [("22",1,240),("20",150,175)]:
    ws=wb[sh]
    for i,row in enumerate(ws.iter_rows(min_row=lo,max_row=hi,values_only=True),start=lo):
        v=row[6:12]
        if any(x is not None for x in v): print(sh,i,v)
