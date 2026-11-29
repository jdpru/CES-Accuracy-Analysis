"""Shared helpers for the leg_a 2024 state-leg / AG / SoS build.

Every parser returns a list of row dicts (one per candidate x party line x contest)
and a list of check dicts (official totals found in the source, to compare against
the sum of candidate rows). Nothing under RAW is modified.
"""
import re
import pandas as pd

SCR = "/private/tmp/claude-501/-Users-jdpruett-Repos-CES-Accuracy-Analysis--claude-worktrees-2024-ces-data-validation-d84163/65f05fb8-58b6-4a58-9b90-b4e337bcb08c/scratchpad"
RAW = SCR + "/raw/2024_returns/legislature/"
RAWS = SCR + "/raw/2024_returns/statewide/"
OUT = SCR + "/build/leg_a/"

STATE_NAMES = {
    "AR": "Arkansas", "CA": "California", "CT": "Connecticut", "DE": "Delaware", "FL": "Florida",
    "GA": "Georgia", "IN": "Indiana", "MA": "Massachusetts", "ME": "Maine", "MI": "Michigan",
    "MN": "Minnesota", "NC": "North Carolina", "ND": "North Dakota", "NH": "New Hampshire",
    "NV": "Nevada", "NY": "New York", "OH": "Ohio", "OK": "Oklahoma", "PA": "Pennsylvania",
    "SC": "South Carolina", "TN": "Tennessee", "VT": "Vermont", "WA": "Washington",
    "WV": "West Virginia", "MO": "Missouri", "MT": "Montana", "OR": "Oregon", "UT": "Utah",
}


def num(x):
    if x is None or (isinstance(x, float) and pd.isna(x)):
        return None
    s = str(x).replace(",", "").strip()
    if s in ("", "-", "nan", "None"):
        return None
    try:
        return float(s)
    except ValueError:
        return None


def clean_ws(s):
    return re.sub(r"\s+", " ", str(s)).strip()


def row(st, office, dkey, candidate, party, votes, source_url, src_file, district=None,
        note=None, special=False, line_label=None):
    """dkey: the district part used to build office_district; district: numeric or None."""
    return dict(st=st, office=office, dkey=str(dkey), district=district, candidate=candidate,
                party=party, votes=votes, source_url=source_url, src_file=src_file,
                note=note, special=special)


def check(st, office, dkey, official_total, what):
    return dict(st=st, office=office, dkey=str(dkey), official_total=official_total, what=what)
