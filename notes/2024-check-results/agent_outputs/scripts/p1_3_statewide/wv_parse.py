import sys, xml.etree.ElementTree as ET
ns={'s':'urn:schemas-microsoft-com:office:spreadsheet'}
f=sys.argv[1]; want=sys.argv[2:]
root=ET.parse(f).getroot()
for ws in root.findall('s:Worksheet',ns):
    name=ws.get('{urn:schemas-microsoft-com:office:spreadsheet}Name')
    rows=[]
    for r in ws.findall('.//s:Row',ns):
        rows.append([ (c.find('s:Data',ns).text if c.find('s:Data',ns) is not None else '') for c in r.findall('s:Cell',ns)])
    title=' | '.join(x for x in rows[0] if x) if rows else ''
    if not want:
        print(name, '::', title[:100]); continue
    if any(w.lower() in title.lower() for w in want) or name in want:
        print('== sheet',name,'::',title)
        for i,r in enumerate(rows[:6]): print(i+1, r)
        for i,r in enumerate(rows):
            if r and r[0] and r[0].strip().lower().startswith('total'): print(i+1, r)
