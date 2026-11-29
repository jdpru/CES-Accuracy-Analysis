"""Build the per-chamber inventory / readiness table (E12 ratios, E13/E17 shares) from tracker + parsed stats.

Usage: python -I build_inventory.py <tracker.csv> <out_dir>
"""
import sys
import pandas as pd

T, O = sys.argv[1], sys.argv[2].rstrip("/") + "/"
t = pd.read_csv(T, dtype=str).fillna("")
t = t[t.office.isin(["state_house", "state_senate"])].copy()
names = {"AK": "Alaska", "AL": "Alabama", "AR": "Arkansas", "AZ": "Arizona", "CA": "California", "CO": "Colorado", "CT": "Connecticut", "DE": "Delaware", "FL": "Florida", "GA": "Georgia", "HI": "Hawaii", "IA": "Iowa", "ID": "Idaho", "IL": "Illinois", "IN": "Indiana", "KS": "Kansas", "KY": "Kentucky", "LA": "Louisiana", "MA": "Massachusetts", "MD": "Maryland", "ME": "Maine", "MI": "Michigan", "MN": "Minnesota", "MO": "Missouri", "MS": "Mississippi", "MT": "Montana", "NC": "North Carolina", "ND": "North Dakota", "NE": "Nebraska", "NH": "New Hampshire", "NJ": "New Jersey", "NM": "New Mexico", "NV": "Nevada", "NY": "New York", "OH": "Ohio", "OK": "Oklahoma", "OR": "Oregon", "PA": "Pennsylvania", "RI": "Rhode Island", "SC": "South Carolina", "SD": "South Dakota", "TN": "Tennessee", "TX": "Texas", "UT": "Utah", "VA": "Virginia", "VT": "Vermont", "WA": "Washington", "WI": "Wisconsin", "WV": "West Virginia", "WY": "Wyoming"}
mx = pd.read_csv(O + "bp_max_districts.csv")
mx["chamber"] = mx.office.map({"State House": "state_house", "State Senate": "state_senate"})
inv = name2 = {v: k for k, v in names.items()}
mx["st"] = mx.state.map(name2)
cs = pd.read_csv(O + "chamber_stats.csv")

# regular contests in file, after removing specials / canceled additions (from tracker notes and parse)
specials = {("IL", "state_senate"): 4, ("ND", "state_house"): 3, ("ND", "state_senate"): 2, ("OH", "state_senate"): 1, ("OK", "state_senate"): 1, ("UT", "state_senate"): 1}
canceled = {("FL", "state_house"): 15, ("FL", "state_senate"): 2, ("HI", "state_house"): 16, ("HI", "state_senate"): 4, ("OK", "state_house"): 69, ("OK", "state_senate"): 13}
rows = []
for _, r in t.iterrows():
    k = (r.state, r.office)
    dif = pd.to_numeric(r.districts_in_file, errors="coerce")
    reg = dif - specials.get(k, 0) if pd.notna(dif) else None
    m = mx[(mx.st == r.state) & (mx.chamber == r.office)].office_district
    m = int(m.iloc[0]) if len(m) else None
    s = cs[(cs.state == r.state) & (cs.chamber == r.office)]
    row = dict(state=r.state, chamber=r.office, up_2024="yes", seats_up=r.seats_up_2024, file_format=r.file_format, geo_level=r.geographic_level,
               official_status=r.official_status, tracker_status=r.status, unopposed_listed=r.unopposed_listed, includes_writeins=r.includes_writeins,
               districts_in_file=r.districts_in_file, regular_contests_in_file=reg, canceled_omitted=canceled.get(k, 0), special_contests_in_file=specials.get(k, 0),
               bp_max_districts_2006_22=m, e12_ratio=round(reg / m, 2) if (reg and m) else None,
               parsed_here=bool(len(s)))
    if len(s):
        s = s.iloc[0]
        c = canceled.get(k, 0)
        n = s.districts_parsed + c
        row.update(share_no_D_or_R=round((s.share_no_D_or_R * s.districts_parsed + c) / n, 3),
                   share_NA_votes=round(c / n, 3), vote_share_in_no_D_or_R=s.vote_share_in_no_D_or_R, D_share=s.D_share, R_share=s.R_share)
    elif k in canceled:
        row.update(share_NA_votes=round(canceled[k] / (reg + canceled[k]), 3))
    rows.append(row)
for st in ["AL", "LA", "MD", "MS", "NJ", "VA"]:
    for ch in ["state_house", "state_senate"]:
        rows.append(dict(state=st, chamber=ch, up_2024="no", file_format="none (not collected)"))
rows.append(dict(state="MI", chamber="state_senate", up_2024="no", file_format="none (MI txt has 0 senate rows)"))
rows.append(dict(state="MN", chamber="state_senate", up_2024="no (special SD45 only)", file_format="MNSEN* columns in MN_statehouse_precinct_sos.xlsx"))
rows.append(dict(state="NE", chamber="state_house", up_2024="no (unicameral)", file_format="n/a"))
inv = pd.DataFrame(rows).sort_values(["state", "chamber"])
inv.to_csv(O + "chamber_inventory.csv", index=False)
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30)
print(inv[["state", "chamber", "up_2024", "districts_in_file", "regular_contests_in_file", "bp_max_districts_2006_22", "e12_ratio", "share_no_D_or_R", "share_NA_votes"]].to_string())
