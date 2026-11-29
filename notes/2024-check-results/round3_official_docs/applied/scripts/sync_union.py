import openpyxl, sys, copy
d=sys.argv[1]; out=sys.argv[2]
NEB_HOUSE="Nebraska has a unicameral legislature with no lower chamber; there is no State House election to compare."
NEB_SEN="Nebraska's unicameral legislature is elected on a nonpartisan ballot; the returns carry no party labels, so there is no party-level benchmark."
for f in ["skip_conditions_final","cross_nominee_party"]:
    base=openpyxl.load_workbook(f"{d}/{f}_base.xlsx").worksheets[0]
    baserows={tuple(c.value for c in r) for r in base.iter_rows()}
    mine=openpyxl.load_workbook(f"{d}/{f}_mine.xlsx").worksheets[0]
    wbm=openpyxl.load_workbook(f"{d}/{f}_main.xlsx"); ws=wbm.worksheets[0]
    new=[r for r in mine.iter_rows() if tuple(c.value for c in r) not in baserows]
    idx=[r[0].row for r in new]; print(f,"new rows at",idx[0],"..",idx[-1],len(idx))
    for r in new:
        tr=ws.max_row+1
        for c in r:
            nc=ws.cell(row=tr,column=c.column,value=c.value)
            if c.has_style:
                nc.font=copy.copy(c.font); nc.fill=copy.copy(c.fill); nc.border=copy.copy(c.border)
                nc.alignment=copy.copy(c.alignment); nc.number_format=c.number_format
        if f=="skip_conditions_final" and r[0].value=="NEBRASKA":
            ws.cell(row=tr,column=5).value = NEB_HOUSE if "ST_REP" in r[2].value else NEB_SEN
            print("  reworded NE",r[1].value,r[2].value)
    wbm.save(f"{out}/{f}.xlsx"); print(f,"rows",ws.max_row)
