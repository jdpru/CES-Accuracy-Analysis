"""Emit the markdown readiness table. Usage: python -I readiness_table.py <out_dir>"""
import sys
import pandas as pd

O = sys.argv[1].rstrip("/") + "/"
inv = pd.read_csv(O + "chamber_inventory.csv", dtype=str).fillna("")
B = {
    ("AK", "*"): "PDF text; RCV: use first-preference summary (rule 13); HD28 recount summary supersedes",
    ("AR", "*"): "precinct XLSX -> aggregate; party codes REP/DEM plus R/D variants",
    ("AZ", "*"): "SCANNED PDF, no text layer: transcribe/OCR; House 2-seat districts; '*' and '(Write-In)' in names",
    ("CA", "*"): "none beyond names with embedded newlines; same-party top-two races (E14, other agent)",
    ("CO", "*"): "PDF text (abstract dated 2025-06-17)",
    ("CT", "*"): "PDF text; fusion lines (IND/WFP) with identical names: write one row per line (rule 9); no D+R",
    ("DE", "*"): "write-in supplement PDF (SD16 McVay, no party)",
    ("FL", "*"): "county TXT -> aggregate; canceled D-unopposed omitted (15 H / 2 S): add NA rows",
    ("GA", "*"): "strip '(I)' and '(Rep)/(Dem)' from names",
    ("HI", "*"): "PDF text; canceled omitted (15 H + HD1 vacancy / 4 S): NA rows, no HD1 row",
    ("IA", "*"): "NO PARTY LABELS in source: add from another source",
    ("ID", "*"): "PDF text; House A/B seat contests per district",
    ("IL", "state_senate"): "PDF text; drop 4 unexpired specials (SD5,20,27,53)",
    ("IL", "state_house"): "PDF text",
    ("IN", "*"): "CSV mixes Precinct and Locality levels: sum both",
    ("KS", "*"): "PDF text (Senate precinct XLSX is 5 inconsistent sheets; use PDF)",
    ("KY", "*"): "PDF text; SD29 11 write-ins labelled 'Write-In'",
    ("MA", "*"): "200 per-district precinct CSVs; 'All Others' = write-ins; keep 6th Worcester special out",
    ("ME", "*"): "drop 'TBD'/'TBC'/'Blank' columns (HD8 'TBD' = total ballots)",
    ("MI", "state_house"): "county TXT -> aggregate",
    ("MI", "state_senate"): "NOT UP: skip rows",
    ("MN", "state_house"): "decision: certified XLSX is major-party only vs unofficial-labelled full TXT",
    ("MN", "state_senate"): "NOT UP (special SD45 only): skip rows; keep SD45 out of file",
    ("MO", "*"): "PDF text",
    ("MT", "*"): "PDF text; HD57 recount supersedes; write-in abstract HD22/33/41",
    ("NC", "*"): "precinct TXT (or certified PDF) -> aggregate; '(Write-In)' names",
    ("ND", "*"): "CSV county rows -> aggregate; drop unexpired specials (H9,15,23; S9,15); 2-seat House districts",
    ("NE", "state_senate"): "decision: nonpartisan, no party labels in PDF; '✔' and two-line names",
    ("NE", "state_house"): "unicameral: skip row",
    ("NH", "*"): "10 county workbooks; RECOUNT block (Strafford 4) and RECOUNT columns (Grafton 7, Hillsborough 9/17/18/24, Sullivan 5): use recount once; i&d/i&r fusion; multi-member; status unknown",
    ("NM", "*"): "PDF text; full 70/42 coverage (MEDSL gap does not apply)",
    ("NV", "*"): "XML: read Race elements only, ignore RaceTopTwo",
    ("NY", "state_house"): "SKIP (rule 10: Yeger, Williams D+R, 1.08 pt); district headers present (MEDSL blank-district issue does not apply)",
    ("NY", "state_senate"): "SKIP (precedent 2008-22; Felder D+R); O'Reilly name variant",
    ("OH", "*"): "wide XLSX; drop SD33 unexpired special; '(WI)*' names; HD97 Wilson no party (decision)",
    ("OK", "*"): "E17 decision: 69 H / 13 S canceled (no votes); SD46 special",
    ("OR", "*"): "Blue Book PDF text: single party letter, cross-nominations not shown (E3 untestable); '**' and OCR typos",
    ("PA", "*"): "county XLSX -> aggregate; HD32 McAndrew 'Democratic / Republican' (0.49 pt, keep; party decision)",
    ("RI", "*"): "PDF text (same file both chambers)",
    ("SC", "*"): "CSV; strip party-code name prefix; fusion lines invisible (decision)",
    ("SD", "*"): "PDF text; 2-seat districts + 26A/B, 28A/B",
    ("TN", "*"): "precinct XLSX (10 slot columns) -> aggregate; 'Write-In - Name'",
    ("TX", "*"): "PDF text",
    ("UT", "*"): "statewide PDF + 8 county PDFs, no double-adding; SD12 special; Belmont blank party",
    ("VT", "*"): "SKIP (rule 10: R/D cross-nominations, ~6 pt); per-district CSVs; drop 'Total Ballots Cast'",
    ("WA", "*"): "'(Prefers X Party)' labels; GOP->R; Culture Republican->Other; position-numbered House seats",
    ("WI", "*"): "PDF text",
    ("WV", "*"): "summary CSV; write-in supplement PDF; HD50 Bowman blank party",
    ("WY", "*"): "PDF text (zip has stale 2022 sheet)",
}
fmt_parse = {"AK": "PDF (text)", "AZ": "PDF (scanned, NO)", "CO": "PDF (text)", "CT": "PDF (text; parsed here)", "HI": "PDF (text)", "ID": "PDF (text)", "IL": "PDF (text)",
             "KS": "PDF (text)", "KY": "PDF (text)", "MO": "PDF (text)", "MT": "PDF (text)", "NE": "PDF (text)", "NM": "PDF (text)", "NY": "PDF (text; parsed here)", "OR": "PDF (text)",
             "RI": "PDF (text)", "SD": "PDF (text)", "TX": "PDF (text)", "UT": "PDF (text)", "WI": "PDF (text)", "WY": "PDF (text) + XLSX", "IA": "SpreadsheetML (no parties)"}
lines = ["| State | Chamber | Up 2024? | Format / level | Parseable? | Contests in file / seats up | E12 ratio | Share of districts with no D or no R | Share NA (canceled) | Blockers / build notes |", "|---|---|---|---|---|---|---|---|---|---|"]
for _, r in inv.iterrows():
    b = B.get((r.state, r.chamber), B.get((r.state, "*"), ""))
    if r.up_2024 == "no":
        b = "NOT UP: skip rows 'Election did not occur in this year'"
    p = fmt_parse.get(r.state, "yes (parsed here)" if r.parsed_here == "True" else "")
    if r.up_2024 != "yes":
        p = "-"
    lines.append(f"| {r.state} | {r.chamber.replace('state_', '')} | {r.up_2024} | {r.file_format} {('/ ' + r.geo_level) if r.geo_level else ''} | {p} | {r.districts_in_file}{(' / ' + r.seats_up) if r.seats_up else ''} | {r.e12_ratio} | {r.share_no_D_or_R} | {r.share_NA_votes} | {b} |")
open(O + "readiness_table.md", "w").write("\n".join(lines) + "\n")
print(len(lines))
