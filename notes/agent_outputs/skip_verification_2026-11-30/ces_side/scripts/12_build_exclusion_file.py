"""Build data/misc./ces_ballot_list_errors.csv (Dec 2, 2026; rule revised Dec 3).

One row per contest whose CES candidate list did not match the general-election
ballot. Rule (JD, Dec 3, 2026): a contest stays in the analysis as long as the
winner was listed in the CES questionnaire; it is excluded only when the winner
was not listed (or, FL-23 2014, was listed under the wrong party). Contests kept
are flagged for the sensitivity analysis (Supplement H) and reported in the
appendix. Column `excluded` is TRUE/FALSE; analysisHQ drops only TRUE rows.

Inputs (ces_side/):
  proposed_exclusions.csv          the 41 contests reviewed Nov 30 - Dec 2
  proposed_contest_exclusions.csv  sources for the 36 web-checked contests
  blind_lists/lists.csv            what the CES listed and what the returns have
Plus contests handled before Dec 2 and gathered here so that every CES list
error sits in one file: FL-23 2014 (was hard-coded), AK 2014 Governor and ND 2022
SoS (were skip-file rows), LA 2016 Senate (was a benchmark override), and the
four retained Supplement C cases (KS and IA Senate 2014, CT SoS 2022, OR SoS 2024;
were a hand-coded list in sensitivity_analyses/build_flags.py).

Run: python3 -I scripts/12_build_exclusion_file.py <repo root>
"""
import csv
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
REPO = Path(sys.argv[1])
OUT = REPO / "data" / "misc." / "ces_ballot_list_errors.csv"

OFFICE_CODE = {"US House": "HOUSE", "Governor": "GOVERNOR", "Secretary of State": "SOS",
               "US Senate": "SENATE", "Attorney General": "AG"}

def dkey(d):
    d = str(d).strip()
    return "" if d in ("", "nan") else str(int(float(d)))

lists = {}
for x in csv.DictReader(open(HERE / "blind_lists" / "lists.csv", encoding="utf-8")):
    if x["seat"] == "main":
        lists[(x["year"], x["state"].upper(), x["office"], dkey(x["district"]))] = x

src = {}
fec_clerk = {}
for x in csv.DictReader(open(HERE / "proposed_contest_exclusions.csv", encoding="utf-8")):
    k = (x["year"], x["state"].upper(), x["office"], dkey(x["district"]))
    src[k] = x["source_url"]
    parts = [p.strip() for p in x["source_url"].split(" ; ") if p.strip().startswith(("FEC", "Clerk"))]
    if len(parts) == 2:
        fec_clerk.setdefault(x["year"], " ; ".join(parts))

FOUND = {  # contests not found with the first 36 on Nov 30
    ("2008", "NEW YORK", "US House", "9"): "2026-12-01",
    ("2016", "INDIANA", "US House", "1"): "2026-12-01",
    ("2018", "WASHINGTON", "US House", "9"): "2026-12-01",
    ("2012", "MARYLAND", "US House", "1"): "2026-11-30",
    ("2018", "NORTH DAKOTA", "Secretary of State", ""): "2026-12-01",
}

rows = []
for x in csv.DictReader(open(HERE / "proposed_exclusions.csv", encoding="utf-8")):
    k = (x["year"], x["state"].upper(), x["office"], dkey(x["district"]))
    desc = x["what_the_ces_got_wrong"].replace(" JD, Dec 2: exclude", "").rstrip(". ")
    if k in src:
        source = src[k]
    elif k[2] == "US House":
        source = fec_clerk[k[0]]
    else:  # ND 2018 SoS
        source = ("North Dakota Secretary of State, 2018 general election results "
                  "(our returns, State_Legislative_and_Constitutional_Offices_2006_2023.xlsx)")
    rows.append(dict(year=k[0], state=k[1], office=k[2], district=k[3], type=x["type"],
                     what_the_ces_got_wrong=desc, source=source,
                     found=FOUND.get(k, "2026-11-30"), previously=""))

SUPP_C = "Supplement C (retained there; previously flagged by hand in build_flags.py)"
rows += [
    dict(year="2014", state="FLORIDA", office="US House", district="23", type="Wrong party label",
         what_the_ces_got_wrong="Showed both candidates as Republicans, including the winner, Democrat Debbie Wasserman Schultz (62.7%)",
         source=fec_clerk.get("2014", "FEC and Clerk 2014"), found="before 2026-11",
         previously="excluded; hard-coded in accuracy_utilities.R and analysisHQ.Rmd"),
    dict(year="2014", state="ALASKA", office="Governor", district="", type="Named the wrong person",
         what_the_ces_got_wrong=("Listed Byron Mallott (D) and Gerald Heikes (R); the ballot had Walker (I, winner), Parnell (R), "
                                 "Clift and Myers, and no Democrat (Mallott ran for lieutenant governor on Walker's ticket). "
                                 "43 of 69 voters chose Other. The CES confirmed the data file names are wrong"),
         source="Alaska Division of Elections 2014 general results; CES correspondence (Supplement C)",
         found="before 2026-11", previously="excluded; skip_conditions_final.xlsx"),
    dict(year="2022", state="NORTH DAKOTA", office="Secretary of State", district="", type="Named the wrong person",
         what_the_ces_got_wrong=("Listed Ohio's candidates, Chelsea Clark (D) and Frank LaRose (R); the ballot had "
                                 "Michael Howe (R, winner), Jeffrey Powell (D) and Charles Tuttle"),
         source="North Dakota Secretary of State 2022 general results (our returns)",
         found="before 2026-11", previously="excluded; skip_conditions_final.xlsx"),
    dict(year="2016", state="LOUISIANA", office="US Senate", district="", type="Left out a candidate on the ballot",
         what_the_ces_got_wrong=("Left out the first-place finisher, John Kennedy (R, 25.0%), and Charles Boustany "
                                 "(R, 15.4%), both on the November open-primary ballot; listed Fayard (D), Fleming (R), "
                                 "Campbell (D) and Clements (L). The pipeline had scored Campbell (second) by hand override"),
         source="Louisiana Secretary of State, Nov 8, 2016 results (our returns, US_Senate_Returns_2006_2022.xlsx)",
         found="2026-12-02", previously="scored by override in candidate_benchmark_overrides (accuracy_utilities.R)"),
    dict(year="2014", state="KANSAS", office="US Senate", district="", type="Listed a candidate who was not on the ballot",
         what_the_ces_got_wrong="Listed a third candidate, Scott Barnhart (Independent), who was not on the ballot; 9 respondents chose him",
         source="Kansas Secretary of State 2014 general results (our returns); Supplement C", found="before 2026-11",
         previously=SUPP_C),
    dict(year="2014", state="IOWA", office="US Senate", district="", type="Listed a candidate who was not on the ballot",
         what_the_ces_got_wrong="Listed a third candidate, Jay Williams (Independent), who was not on the ballot; 8 respondents chose him",
         source="Iowa Secretary of State 2014 general results (our returns); Supplement C", found="before 2026-11",
         previously=SUPP_C),
    dict(year="2022", state="CONNECTICUT", office="Secretary of State", district="", type="Listed a candidate who was not on the ballot",
         what_the_ces_got_wrong=("The data file names the third option Harold Harris (R), who was not on the ballot; the CES said the "
                                 "post-election item listed no third candidate. 53 respondents chose the third option; Cynthia Jennings "
                                 "(Independent, 2.0%) was on the ballot"),
         source="Connecticut Secretary of the State 2022 results (our returns); CES correspondence (Supplement C)",
         found="before 2026-11", previously=SUPP_C),
    dict(year="2024", state="OREGON", office="Secretary of State", district="", type="Listed a candidate who was not on the ballot",
         what_the_ces_got_wrong=("Listed Liam Keel (no party affiliation), who was not on the ballot, and left out Nathalie Paravicini "
                                 "(Pacific Green, 3.6%); 17 respondents chose Keel"),
         source="Oregon Secretary of State 2024 general results (our returns); Supplement C", found="before 2026-11",
         previously=SUPP_C),
]

# ---- Was the winner listed? -------------------------------------------------
def strip(s):
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c))

def ces_names(s):
    return re.findall(r"s\d+/c[\d-]+ (.+?) \(([^)]*)\) chose", strip(s))

def winner(returns_list):
    best = None
    for part in strip(returns_list).split("; "):
        m = re.match(r"(.+?) \(([^)]*)\) ([\d.]+)%(.*)", part.strip())
        if m and "write-in" not in m.group(4) and "misc" not in m.group(4):
            if best is None or float(m.group(3)) > best[2]:
                best = (m.group(1), m.group(2), float(m.group(3)))
    return best

def surnames(n):
    n = re.sub(r'"[^"]*"|\([^)]*\)', "", n).replace(".", " ").replace("'", "")
    if "," in n:
        n = n.split(",")[0]
    return {t.upper() for t in re.split(r"[\s-]+", n) if len(t) > 2 and t.upper() not in ("JR", "SR", "III")}

for r in rows:
    k = (r["year"], r["state"], OFFICE_CODE[r["office"]], r["district"])
    L = lists.get(k)
    if L is None:
        sys.exit(f"no blind list row for {k}")
    r["ces_list"] = L["ces_list"]
    r["returns"] = L["returns_list"]
    w = winner(L["returns_list"])
    shown = [s for s in (ces_names(x) for x in L["ces_list"].split(" || ")) if s]
    hits = [any(surnames(w[0]) & surnames(n) for n, _ in s) for s in shown]
    r["winner"] = f"{w[0]} ({w[1]}, {w[2]}%)"
    if all(hits):
        r["winner_listed"] = "yes"
    elif any(hits):
        r["winner_listed"] = "for some respondents only"
    else:
        r["winner_listed"] = "no"

# HI-2 2006: 27 respondents were shown Hanabusa (primary loser), 25 the winner, Hirono.
for r in rows:
    if (r["year"], r["state"], r["district"]) == ("2006", "HAWAII", "2"):
        assert r["winner_listed"] == "for some respondents only"
        r["winner_listed"] = "for 25 of 52 respondents (27 were shown Hanabusa)"
    if (r["year"], r["state"], r["district"]) == ("2014", "FLORIDA", "23"):
        assert r["winner_listed"] == "yes"
        r["winner_listed"] = "yes, but under the wrong party (Republican)"

for r in rows:
    if r["winner_listed"] == "yes":
        r["excluded"] = "FALSE"
        r["decision"] = "Kept: winner listed (JD, Dec 3); flagged for the sensitivity analysis"
    else:
        r["excluded"] = "TRUE"
        r["decision"] = "Excluded: winner not listed (JD, Dec 3)" if r["winner_listed"] == "no" else \
            "Excluded: winner not properly listed (JD, Dec 3)"

order = {"US House": 0, "US Senate": 1, "Governor": 2, "Attorney General": 3, "Secretary of State": 4}
rows.sort(key=lambda r: (r["excluded"] == "FALSE", int(r["year"]), order[r["office"]], r["state"], int(r["district"] or 0)))
cols = ["year", "state", "office", "district", "excluded", "winner_listed", "winner", "type",
        "what_the_ces_got_wrong", "ces_list", "returns", "source", "decision", "found", "previously"]
with open(OUT, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    for r in rows:
        w.writerow({c: r[c] for c in cols})
print(len(rows), "rows ->", OUT)
print(Counter((r["excluded"], r["winner_listed"]) for r in rows))
print(Counter((r["excluded"], r["type"]) for r in rows))
for r in rows:
    if r["excluded"] == "TRUE":
        print("  excluded:", r["year"], r["state"], r["office"], r["district"], "|", r["winner"], "|", r["winner_listed"])
