"""Shared loaders for p1_5_coverage. Paths are passed via SCRATCH env/arg."""
import json
import os
import sys

import pandas as pd

SCRATCH = os.environ.get("SCRATCH") or sys.argv[1]
OUT = os.path.join(SCRATCH, "out", "p1_5_coverage")
RAW = os.path.join(SCRATCH, "raw", "2024_returns")
REPO = "/Users/jdpruett/Repos/CES Accuracy Analysis"
GOV24 = "/Users/jdpruett/Downloads/Governor_Returns_2024.xlsx"
SEN24 = "/Users/jdpruett/Downloads/US_Senate_Returns_2024.xlsx"

ABBR = {
    "AL": "ALABAMA", "AK": "ALASKA", "AZ": "ARIZONA", "AR": "ARKANSAS", "CA": "CALIFORNIA",
    "CO": "COLORADO", "CT": "CONNECTICUT", "DE": "DELAWARE", "DC": "DISTRICT OF COLUMBIA",
    "FL": "FLORIDA", "GA": "GEORGIA", "HI": "HAWAII", "ID": "IDAHO", "IL": "ILLINOIS",
    "IN": "INDIANA", "IA": "IOWA", "KS": "KANSAS", "KY": "KENTUCKY", "LA": "LOUISIANA",
    "ME": "MAINE", "MD": "MARYLAND", "MA": "MASSACHUSETTS", "MI": "MICHIGAN", "MN": "MINNESOTA",
    "MS": "MISSISSIPPI", "MO": "MISSOURI", "MT": "MONTANA", "NE": "NEBRASKA", "NV": "NEVADA",
    "NH": "NEW HAMPSHIRE", "NJ": "NEW JERSEY", "NM": "NEW MEXICO", "NY": "NEW YORK",
    "NC": "NORTH CAROLINA", "ND": "NORTH DAKOTA", "OH": "OHIO", "OK": "OKLAHOMA", "OR": "OREGON",
    "PA": "PENNSYLVANIA", "RI": "RHODE ISLAND", "SC": "SOUTH CAROLINA", "SD": "SOUTH DAKOTA",
    "TN": "TENNESSEE", "TX": "TEXAS", "UT": "UTAH", "VT": "VERMONT", "VA": "VIRGINIA",
    "WA": "WASHINGTON", "WV": "WEST VIRGINIA", "WI": "WISCONSIN", "WY": "WYOMING",
}
NAME2ABBR = {v: k for k, v in ABBR.items()}

# office key -> (2024 var, 2022 var, substantive codes 2024, substantive codes 2022, skip-file race stem)
# substantive = codes the CODEBOOK maps to a candidate/party/Other (rule 2); everything else is NA.
ITEMS = {
    "President": ("CC24_410", None, {1, 2, 3, 4, 5, 6, 8}, None, "PRES"),
    "US Senate": ("CC24_411", "CC22_411", {1, 2, 3, 5}, {1, 2, 3, 4, 5}, "SENATOR"),
    "US Senate 2nd race": ("CC24_411b", "CC22_411b", {1, 2, 7}, None, "SENATOR2"),
    "US House": ("CC24_412", "CC22_412", {1, 2, 3, 4, 5, 10}, {1, 2, 3, 4, 5, 6, 7, 8, 10}, "HOUSE"),
    "Governor": ("CC24_413", "CC22_413", {1, 2, 3, 4}, {1, 2, 3, 4}, "GOV"),
    "Attorney General": ("CC24_414a", "CC22_414a", {1, 2, 3, 4}, {1, 2, 3, 4}, "AG"),
    "Secretary of State": ("CC24_414b", "CC22_414b", {1, 2, 3, 4}, {1, 2, 3, 4}, "SECSTATE"),
    "State Senator": ("CC24_415c", "CC22_415c", {1, 2, 3}, {1, 2, 3}, "ST_SENATOR"),
    "State Representative": ("CC24_415d", "CC22_415d", {1, 2, 3}, {1, 2, 3}, "ST_REP"),
}

AG_UP = set("IN MO MT NC OR PA UT VT WA WV".split())
SOS_UP = set("MO MT NC OR VT WA WV".split())


def meta(year):
    return json.load(open(os.path.join(SCRATCH, "out", f"ces{year}_meta.json")))


def load_ces(year, cols):
    m = meta(year)
    have = {v["name"] for v in m["vars"]}
    cols = [c for c in cols if c in have]
    d = pd.read_parquet(os.path.join(SCRATCH, "out", f"ces{year}.parquet"), columns=cols)
    lab = m["value_labels"]["inputstate_post"]
    d["STATE"] = d["inputstate_post"].map(lambda x: lab.get(str(int(x))).upper() if pd.notna(x) else None)
    lab_pre = m["value_labels"]["inputstate"]
    d["STATE_PRE"] = d["inputstate"].map(lambda x: lab_pre.get(str(int(x))).upper() if pd.notna(x) else None)
    return d


def post_citizen(d):
    """Rule 1 + rule 3: post-wave respondents (tookpost==2 'Yes'), drop immstat==2 (noncitizen)."""
    return d[(d["tookpost"] == 2) & (d["immstat"] != 2)].copy()
