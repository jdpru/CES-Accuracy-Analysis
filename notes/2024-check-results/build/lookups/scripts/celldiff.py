"""Cell-level diff between a backup and an edited file (xlsx/xlsm/csv).

usage: python -I celldiff.py BEFORE AFTER OUT.csv [--values]
Writes rows: sheet,row,column,before,after. For xlsx it compares formulas
(openpyxl default) and, with --values, also cached values (data_only=True).
"""
import csv
import sys

import openpyxl
from openpyxl.utils import get_column_letter


def cells_xlsx(path, data_only):
    wb = openpyxl.load_workbook(path, data_only=data_only, keep_vba=path.endswith("xlsm"))
    out = {}
    for ws in wb.worksheets:
        d = {}
        for row in ws.iter_rows():
            for c in row:
                if c.value is not None:
                    d[(c.row, c.column)] = c.value
        out[ws.title] = d
    return out


def cells_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    d = {}
    for i, r in enumerate(rows, 1):
        for j, v in enumerate(r, 1):
            if v != "":
                d[(i, j)] = v
    return {"csv": d}


def main():
    before, after, out = sys.argv[1:4]
    values = "--values" in sys.argv
    if before.endswith(".csv"):
        a, b = cells_csv(before), cells_csv(after)
        kinds = [("", a, b)]
    else:
        kinds = [("formula", cells_xlsx(before, False), cells_xlsx(after, False))]
        if values:
            kinds.append(("cached_value", cells_xlsx(before, True), cells_xlsx(after, True)))
    n = 0
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["kind", "sheet", "row", "column", "before", "after"])
        for kind, A, B in kinds:
            for sheet in list(A) + [s for s in B if s not in A]:
                if sheet not in A:
                    w.writerow([kind, sheet, "", "", "(sheet absent)", "(new sheet)"])
                if sheet not in B:
                    w.writerow([kind, sheet, "", "", "(sheet present)", "(sheet removed)"])
                da, db = A.get(sheet, {}), B.get(sheet, {})
                for key in sorted(set(da) | set(db)):
                    va, vb = da.get(key), db.get(key)
                    if va != vb:
                        w.writerow([kind, sheet, key[0], get_column_letter(key[1]), va, vb])
                        n += 1
    print(f"{n} changed cells -> {out}")


if __name__ == "__main__":
    main()
