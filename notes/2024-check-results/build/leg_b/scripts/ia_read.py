import sys, os, re
import xml.etree.ElementTree as ET
NS = {"s": "urn:schemas-microsoft-com:office:spreadsheet"}
def read(path):
    root = ET.parse(path).getroot()
    out = {}
    for ws in root.findall("s:Worksheet", NS):
        name = ws.get("{urn:schemas-microsoft-com:office:spreadsheet}Name")
        rows = []
        for r in ws.findall(".//s:Row", NS):
            cells = []
            for c in r.findall("s:Cell", NS):
                idx = c.get("{urn:schemas-microsoft-com:office:spreadsheet}Index")
                if idx: 
                    while len(cells) < int(idx) - 1: cells.append(None)
                d = c.find("s:Data", NS)
                cells.append(d.text if d is not None else None)
                ma = c.get("{urn:schemas-microsoft-com:office:spreadsheet}MergeAcross")
                if ma:
                    cells += [None] * int(ma)
            rows.append(cells)
        out[name] = rows
    return out
if __name__ == "__main__":
    d = read(sys.argv[1])
    toc = d["Table of Contents"]
    for r in toc: 
        if r and r[-1] and ("State" in str(r[-1])): print(r)
    names = list(d)
    print(names[:5], len(names))
    for nm in names:
        rows = d[nm]
        if rows and any("State Senator" in str(x) for x in rows[0] if x):
            for r in rows[:12]: print(r)
            break
