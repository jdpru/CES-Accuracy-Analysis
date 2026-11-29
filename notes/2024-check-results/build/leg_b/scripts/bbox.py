import subprocess, re, html
def pages(pdf, first=None, last=None):
    cmd = ["pdftotext", "-bbox"]
    if first: cmd += ["-f", str(first)]
    if last: cmd += ["-l", str(last)]
    cmd += [pdf, "-"]
    out = subprocess.run(cmd, capture_output=True, text=True).stdout
    res = []
    for pg in out.split("<page ")[1:]:
        ws = []
        for m in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', pg):
            ws.append(dict(x0=float(m.group(1)), y0=float(m.group(2)), x1=float(m.group(3)), y1=float(m.group(4)), t=html.unescape(m.group(5))))
        res.append(ws)
    return res
