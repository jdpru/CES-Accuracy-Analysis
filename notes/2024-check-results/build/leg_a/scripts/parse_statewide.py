"""leg_a: 2024 Attorney General and Secretary of State rows (IN MO MT NC OR PA UT VT WA WV), re-derived from raw files.

Usage: python -I parse_statewide.py -> work/statewide_rows.csv, work/statewide_checks.csv
"""
import sys, os, re, io, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import warnings; warnings.filterwarnings("ignore")
import pandas as pd
from common import RAWS, RAW, OUT, SCR, num, clean_ws, row, check

R, C = [], []
AG, SOS = "Attorney General", "Secretary of State"
TXT = SCR + "/text/returns/statewide/"


def lines(p):
    return open(TXT + p, encoding="utf-8").read().replace("\x0c", "").split("\n")


def IN():
    url = "https://enr.indianavoters.in.gov/archive/2024General/download/AllOfficeResults.csv"
    d = pd.read_csv(RAWS + "IN/IN_ag_county_sos.csv", dtype=str)
    d = d[d.OfficeCategory == "Attorney General"]
    assert d.groupby("ReportingCountyName").DataEntryLevelName.nunique().max() == 1
    g = d.assign(v=d.TotalVotes.map(num)).groupby(["NameonBallot", "PoliticalParty"]).v.sum()
    for (n, p), v in g.items():
        R.append(row("IN", AG, "", n, p, v, url, "statewide/IN/IN_ag_county_sos.csv", note="Precinct- and locality-level rows summed (no county reports both)"))


def MO():
    url = "https://www.sos.mo.gov/CMSImages/ElectionResultsStatistics/2024GeneralElection.pdf"
    L = lines("MO/MO_statewide_state_sos.txt")
    for off, head in [(SOS, "Secretary of State"), (AG, "Attorney General")]:
        i = [k for k, l in enumerate(L) if l.startswith(head + " ")][0]
        tot = 0
        for l in L[i + 1:]:
            m = re.match(r"^(\S.*?)\s{2,}(\S.*?)\s{2,}([\d,]+)\s+[\d.]+%$", l.strip())
            if m:
                v = num(m.group(3)); tot += v
                R.append(row("MO", off, "", clean_ws(m.group(1)), clean_ws(m.group(2)), v, url, "statewide/MO/MO_statewide_state_sos.pdf"))
                continue
            m = re.match(r"^Total Votes\s+([\d,]+)$", l.strip())
            assert m, l
            C.append(check("MO", off, "", num(m.group(1)), "MO official returns 'Total Votes'"))
            break


def MT():
    url = "https://sosmt.gov/wp-content/uploads/wpfd/preview_files/2024-General-Election-Report-State-Canvass(3fd2e0fa14a56e4f98388a56f4362170).pdf"
    L = lines("MT/MT_ag_state_sos.txt")
    spec = {SOS: ("SECRETARY OF STATE", [("Jesse James Mullen", "Democratic"), ("John Lamb", "Libertarian"), ("Christi Jacobsen", "Republican")]),
            AG: ("ATTORNEY GENERAL", [("Ben Alke", "Democratic"), ("Austin Knudsen", "Republican")])}
    for off, (head, cands) in spec.items():
        i = [k for k, l in enumerate(L) if l.strip() == head][0]
        # header lines printed above the county table (names wrap); verify the order against the printed header
        hdr = L[i + 1].upper()
        pos = [hdr.find(n.split()[0].upper()) for n, _ in cands]
        assert all(p >= 0 for p in pos) and pos == sorted(pos), (off, pos)
        sums = [0] * len(cands)
        for l in L[i + 1:]:
            m = re.match(r"^([A-Z][A-Z .&]+?)\s{2,}([\d\s]+)$", l.strip())
            if m and m.group(1) != "Total":
                vals = [float(x) for x in m.group(2).split()]
                if len(vals) == len(cands):
                    sums = [a + b for a, b in zip(sums, vals)]
            m = re.match(r"^Total\s+([\d\s]+)$", l.strip())
            if m:
                tots = [float(x) for x in m.group(1).split()]
                break
        assert tots == sums, (off, tots, sums)
        for (n, p), v in zip(cands, tots):
            R.append(row("MT", off, "", n, p, v, url, "statewide/MT/MT_ag_state_sos.pdf",
                         note="Candidate order and party from the printed column headers; 56 county rows re-added to the Total row"))
        C.append(check("MT", off, "", sum(tots), "MT state canvass Total row (county rows re-added and equal)"))


def NC():
    url = "https://s3.amazonaws.com/dl.ncsbe.gov/State_Board_Meeting_Docs/2024-11-26/Canvass/Certification%20of%20State%20Jurisdiction%20Contests%20112624.pdf"
    L = lines("NC/NC_ag_state_sos.txt")
    for off, head in [(AG, "NC ATTORNEY GENERAL"), (SOS, "NC SECRETARY OF STATE")]:
        i = [k for k, l in enumerate(L) if l.startswith(head + " ")][0]
        for l in L[i:i + 2]:
            m = re.match(r"^(?:NC [A-Z ]+?\s{2,})?\s*(\S.*?)\s{2,}([A-Z]{3})\s+([\d,]+)\s+([\d,]+)\s+([\d,]+)\s+([\d,]+)\s+([\d,]+)\s*$", l)
            assert m, l
            v = num(m.group(3))
            assert v == sum(num(m.group(k)) for k in (4, 5, 6, 7))
            R.append(row("NC", off, "", clean_ws(m.group(1)), m.group(2), v, url, f"statewide/NC/NC_{'ag' if off == AG else 'sos'}_state_sos.pdf"))
        nxt = L[i + 2]
        assert nxt.startswith("NC ") or not nxt.strip(), nxt   # no write-in line follows


def OR():
    url = "https://sos.oregon.gov/blue-book/government/Documents/2024-general.pdf"
    L = lines("OR/OR_ag_state_sos.txt")
    for off, head in [(SOS, "Secretary of State"), (AG, "Attorney General")]:
        i = [k for k, l in enumerate(L) if l.strip() == head][0]
        for l in L[i + 2:]:
            if not l.strip():
                break
            m = re.match(r"^(.+?), (.+?) \((\w+)\)(\**)\s+([\d,]+)$", l.strip())
            if m:
                R.append(row("OR", off, "", clean_ws(m.group(2) + " " + m.group(1)), m.group(3), num(m.group(5)), url, "statewide/OR/OR_ag_state_sos.pdf",
                             note="Name reordered from 'Last, First'; winner marker '**' removed"))
                continue
            m = re.match(r"^Miscellaneous\s+([\d,]+)$", l.strip())
            assert m, l
            R.append(row("OR", off, "", "Miscellaneous", "Write-In", num(m.group(1)), url, "statewide/OR/OR_ag_state_sos.pdf", note="'Miscellaneous' (write-ins)"))


def PA():
    url = "https://www.electionreturns.pa.gov/ReportCenter/Reports"
    d = pd.read_excel(RAWS + "PA/PA_ag_county_sos.xlsx", dtype=str)
    d = d[d["Office Name"] == "Attorney General"]
    assert d["County Name"].nunique() == 67
    g = d.assign(v=d.Votes.map(num)).groupby(["Candidate Name", "Party Name"]).v.sum()
    for (n, p), v in g.items():
        R.append(row("PA", AG, "", n, p, v, url, "statewide/PA/PA_ag_county_sos.xlsx", note="67 county rows summed; PA certifies no write-ins"))


def UT():
    url = "https://vote.utah.gov/wp-content/uploads/2025/02/2024-General-Election-Statewide-Canvass-2.pdf"
    L = lines("UT/UT_ag_state_sos.txt")
    i = [k for k, l in enumerate(L) if l.strip() == "Attorney General"][0]
    cands = [("Derek Brown", "REP"), ("Rudy J Bautista", "DEM"), ("W. Andrew McCullough", "LIB"), ("Austin Hepworth", "UNA"), ("Michelle Quist", "UUP")]
    hdr = " ".join(L[i + 1:i + 7])
    for n, p in cands:
        assert n.split()[-1].upper() in hdr.upper() and f"({p})" in hdr, (n, p)
    sums = [0] * 5
    for k in range(i + 7, len(L)):
        m = re.match(r"^([A-Za-z ]+ County)\s+([\d,\s]+)$", L[k].strip())
        if m:
            sums = [a + b for a, b in zip(sums, [num(x) for x in m.group(2).split()])]
        if L[k].strip().startswith("Total Votes Cast"):
            tots = [num(x) for x in L[k + 1].split()]
            ctot = num([l for l in L[k + 2:k + 8] if re.match(r"^\s+[\d,]+\s*$", l)][0].strip())
            break
    assert tots == sums and sum(tots) == ctot, (tots, sums, ctot)
    for (n, p), v in zip(cands, tots):
        R.append(row("UT", AG, "", n, p, v, url, "statewide/UT/UT_ag_state_sos.pdf",
                     note="Candidate order from the printed header; 29 county rows re-added to 'Total Votes Cast Per Candidate'"))
    C.append(check("UT", AG, "", ctot, "UT statewide canvass 'Total Votes Cast in Contest'"))


def VT():
    url = "https://vt2.elstats2.civera.com/eng/files/serve/3208"
    xurl = "https://outside.vermont.gov/dept/sos/Elections_Division/election_info_resources/elections_results_data/2024_general_election_winner_listing.xlsx"
    L = lines("VT/VT_ag_state_sos.txt")
    x = pd.read_excel(RAWS + "VT/VT_ag_state_sos.xlsx", header=None, dtype=str)
    for off, head in [(SOS, "For SECRETARY OF STATE"), (AG, "For ATTORNEY GENERAL")]:
        i = [k for k, l in enumerate(L) if re.match(r"^\d+\s+" + head + r"\s*$", l.strip())][0]
        tot = 0
        for l in L[i + 1:]:
            m = re.match(r"^(.+?)\*?\s+([\d,]+)\s+[\d.]+%$", l.strip())
            if m:
                n = m.group(1).rstrip("*").strip(); v = num(m.group(2))
                if n == "Write-In":
                    R.append(row("VT", off, "", "Write-ins", "Write-In", v, url, "statewide/VT/VT_ag_state_sos.pdf", note="Aggregate write-ins"))
                else:
                    xr = x[(x[0].str.upper() == off.upper()) & (x[7].str.upper() == n.upper())]
                    assert len(xr) == 1 and num(xr.iloc[0, 3]) == v, (n, v)
                    R.append(row("VT", off, "", n, xr.iloc[0, 2], v, url + ";" + xurl, "statewide/VT/VT_ag_state_sos.pdf",
                                 note="Votes from the canvassing committee report; party from the official WinnerListing (same totals); winner marker '*' removed"))
                tot += v
                continue
            if l.strip().startswith("Overvotes"):
                break
        C.append(check("VT", off, "", tot, "VT canvass (named + write-in lines; overvotes and blanks excluded)"))


def WA():
    url = "https://www.sos.wa.gov/sites/default/files/2024-12/Official%20Canvass%20of%20the%20Returns%20G2024_%20Certification%2012%2004%202024.pdf"
    note = ("Read from the scanned certified canvass (p. 3); identical to the WA SoS results export "
            "https://results.vote.wa.gov/results/20241105/export/20241105_AllState.csv (checked 2026-11-28)")
    for off, n, p, v in [(AG, "Pete Serrano", "(Prefers Republican Party)", 1669884), (AG, "Nick Brown", "(Prefers Democratic Party)", 2093570),
                         (AG, "Write-ins", "Write-In", 3616),
                         (SOS, "Steve Hobbs", "(Prefers Democratic Party)", 2234420), (SOS, "Dale Whitaker", "(Prefers Republican Party)", 1535977),
                         (SOS, "Write-ins", "Write-In", 3958)]:
        R.append(row("WA", off, "", n, p, float(v), url, "statewide/WA/WA_ag_state_sos.pdf", note=note))


def WV():
    url = "https://results.enr.clarityelections.com//WV//122766/356048/reports/summary.zip"
    d = pd.read_csv(io.BytesIO(zipfile.ZipFile(RAW + "WV/WV_legislature_state_sos.zip").read("summary.csv")), dtype=str, encoding="cp1252")
    for off, cn in [(AG, "ATTORNEY GENERAL (Vote For 1)"), (SOS, "SECRETARY OF STATE (Vote For 1)")]:
        for _, r in d[d["contest name"] == cn].iterrows():
            R.append(row("WV", off, "", clean_ws(r["choice name"]), r["party name"], num(r["total votes"]), url, "legislature/WV/WV_legislature_state_sos.zip (summary.csv)",
                         note="No write-ins listed for this office in the WV write-in results PDF"))


if __name__ == "__main__":
    for fn in [IN, MO, MT, NC, OR, PA, UT, VT, WA, WV]:
        n0 = len(R); fn(); print(fn.__name__, len(R) - n0)
    pd.DataFrame(R).to_csv(OUT + "work/statewide_rows.csv", index=False)
    pd.DataFrame(C).to_csv(OUT + "work/statewide_checks.csv", index=False)
