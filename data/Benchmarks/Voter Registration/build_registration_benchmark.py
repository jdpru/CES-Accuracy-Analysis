"""Build the voter registration benchmark: active registrations divided by adult citizens, by state and year.

Usage, from the repository root (needs pandas and openpyxl):

    python "data/Benchmarks/Voter Registration/build_registration_benchmark.py"
        Rebuild registration_rates_by_state.csv from the tracked jurisdiction-level extract.

    python "data/Benchmarks/Voter Registration/build_registration_benchmark.py" --workbook PATH
        First rebuild the extract from the EAC workbook (see README.md for the download and checksum).

Sources, rules and column definitions are in README.md next to this file.
"""
import argparse
import csv
import gzip
import hashlib
import html
import io
import re
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
EXTRACT = HERE / "eavs_registration_by_jurisdiction.csv.gz"
OUTPUT = HERE / "registration_rates_by_state.csv"
DENOMINATOR = HERE.parent / "VEP_including_ineligible_felons.xlsx"
WORKBOOK_SHA256 = "2c8c0b0094950d196930dedb8cec6af973d8208d5d0c4ff6757c085270e8e4bf"

YEARS = range(2006, 2025, 2)
# EAC column label -> name used here. The workbook's header row holds labels, not variable names.
COLUMNS = {
    "FIPS Code": "fips",
    "State Full Name": "state",
    "Jurisdiction Name": "jurisdiction",
    "Year": "year",
    "Total Registered Voters": "total",
    "Registered and Eligible Voters, Active": "active",
    "Registered and Eligible Voters, Inactive": "inactive",
    "Registered and Eligible Voters, Other": "other",
}
COUNTS = ["total", "active", "inactive", "other"]

MIN_ROLL_SHARE = 0.98          # active counts must cover this share of the state's registrations
MIN_JURISDICTION_SHARE = 0.95  # ... or of its jurisdictions, where totals are too incomplete to weight by
# State-years whose active counts are complete but wrong.
KNOWN_ERRORS = {
    ("NEW YORK", 2016): "New York City counties reported about twice their 2014 and 2018 registrations",
}
NO_REGISTRATION = "NORTH DAKOTA"
TOWN_STATES = ["NEW HAMPSHIRE", "WISCONSIN"]  # registration is reported by town, not by county


def extract_from_workbook(path):
    """Stream the 1 GB worksheet and write the registration columns for the study years to EXTRACT."""
    digest = hashlib.sha256(Path(path).read_bytes()).hexdigest()
    if digest != WORKBOOK_SHA256:
        raise SystemExit(f"Unexpected workbook (sha256 {digest}). The EAC may have released a new version; see README.md.")
    archive = zipfile.ZipFile(path)
    text_of = lambda xml: html.unescape("".join(re.findall(r"<t[^>]*>([^<]*)</t>", xml)))
    shared = [text_of(s) for s in re.findall(r"<si>(.*?)</si>", archive.read("xl/sharedStrings.xml").decode("utf8"), re.S)]
    cell_re = re.compile(r'<c r="([A-Z]+)\d+"([^>]*?)(?:/>|>(.*?)</c>)', re.S)
    value_re = re.compile(r"<v>([^<]*)</v>")

    def rows(handle):
        decoder = io.TextIOWrapper(handle, encoding="utf8")
        buffer = ""
        while chunk := decoder.read(1 << 24):
            *complete, buffer = (buffer + chunk).split("</row>")
            yield from complete

    def cells(row):
        out = {}
        for column, attributes, body in cell_re.findall(row):
            value = value_re.search(body)
            text = value[1] if value else text_of(body)
            out[column] = shared[int(text)] if value and 't="s"' in attributes else html.unescape(text)
        return out

    row_iter = rows(archive.open("xl/worksheets/sheet1.xml"))
    header = cells(next(row_iter))
    keep = {column: COLUMNS[label] for column, label in header.items() if label in COLUMNS}
    if sorted(keep.values()) != sorted(COLUMNS.values()):
        raise SystemExit("The workbook does not have exactly one of each expected column.")
    records = []
    for row in row_iter:
        values = cells(row)
        record = {name: values.get(column, "") for column, name in keep.items()}
        if record["year"] and int(float(record["year"])) in YEARS:
            record["year"] = int(float(record["year"]))
            records.append(record)
    records.sort(key=lambda r: (r["year"], r["state"], r["fips"], r["jurisdiction"]))
    # mtime=0 and no stored name keep the file identical from run to run
    with open(EXTRACT, "wb") as raw, gzip.GzipFile(filename="", fileobj=raw, mode="wb", mtime=0) as zipped:
        writer = csv.DictWriter(io.TextIOWrapper(zipped, encoding="utf8", newline="", write_through=True),
                                fieldnames=list(COLUMNS.values()), lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)
    print(f"Wrote {EXTRACT.name}: {len(records):,} jurisdiction-years")


def load_adult_citizens():
    """Adult citizens and turnout by state and year, from the workbook behind the turnout benchmark."""
    sheet = pd.read_excel(DENOMINATOR, sheet_name="Statewide", header=1).iloc[:51]
    denominators = [c for c in sheet.columns if str(c).startswith("VEP incl. Ineligible")]
    assert len(denominators) == len(YEARS)
    frames = []
    for year, column in zip(YEARS, denominators):
        ballots = pd.to_numeric(sheet[f"{year} Total Turnout"])
        rate_column = year if year in sheet.columns else str(year)
        citizens = pd.to_numeric(sheet[column])
        turnout = pd.to_numeric(sheet[rate_column])
        assert np.allclose(ballots / citizens, turnout, atol=1e-6), year  # columns are lined up
        frames.append(pd.DataFrame({"State": sheet["State"].str.upper().str.strip(), "Year": year,
                                    "Adult_Citizens": citizens, "Turnout": turnout}))
    return pd.concat(frames, ignore_index=True)


def build():
    counties = pd.read_csv(EXTRACT, dtype=str, keep_default_na=False)
    counties["State"] = counties["state"].str.upper().str.strip()
    counties["Year"] = counties["year"].astype(int)
    for column in COUNTS:
        values = pd.to_numeric(counties[column], errors="coerce")
        counties[column] = values.where(values >= 0)  # the EAC codes missing answers as negative numbers
    # Some New Hampshire and Wisconsin reporters are unincorporated places or towns with no voters. Drop them.
    empty = counties["state"].str.upper().isin(TOWN_STATES) & (counties["total"] == 0)
    counties = counties[~empty].copy()
    # Every other zero (Alameda County, California, in 2006) stands for a count that was not reported.
    counties["active"] = counties["active"].where(counties["active"] > 0)
    counties["total"] = counties["total"].where(counties["total"] > 0)
    # Kalawao County, Hawaii (under 100 residents), never reports separately.
    counties = counties[~counties["jurisdiction"].str.upper().str.contains("KALAWAO")]

    groups = counties.groupby(["State", "Year"])
    states = groups[["active", "inactive"]].sum(min_count=1)
    states["share_with_total"] = groups["total"].apply(lambda s: s.notna().mean())
    states["share_with_active"] = groups["active"].apply(lambda s: s.notna().mean())
    with_active = counties["total"].where(counties["active"].notna()).groupby([counties["State"], counties["Year"]]).sum()
    states["roll_share"] = with_active / groups["total"].sum(min_count=1)

    out = load_adult_citizens().merge(states.reset_index(), on=["State", "Year"], how="left", validate="1:1")
    weighted = out["share_with_total"] >= MIN_ROLL_SHARE
    out["Coverage_Basis"] = np.where(weighted, "registrations", "jurisdictions")
    out["Coverage"] = np.where(weighted, out["roll_share"], out["share_with_active"])
    minimum = np.where(weighted, MIN_ROLL_SHARE, MIN_JURISDICTION_SHARE)
    rate = out["active"] / out["Adult_Citizens"]

    reason = pd.Series("", index=out.index)
    reason[rate < out["Turnout"]] = "Active registrations are fewer than ballots cast"
    reason[out["Coverage"] < minimum] = "Active counts are incomplete"
    reason[out["active"].isna()] = "No active counts reported"
    for (state, year), text in KNOWN_ERRORS.items():
        reason[(out["State"] == state) & (out["Year"] == year)] = text
    north_dakota = out["State"] == NO_REGISTRATION
    reason[north_dakota] = "No voter registration"

    out["Registration_Rate"] = rate.where(reason == "")
    out["Exclusion_Reason"] = reason
    out = out.rename(columns={"active": "Active", "inactive": "Inactive"})
    out.loc[north_dakota, ["Active", "Inactive", "Coverage", "Coverage_Basis"]] = np.nan
    out = out[["State", "Year", "Active", "Inactive", "Adult_Citizens", "Coverage", "Coverage_Basis",
               "Registration_Rate", "Exclusion_Reason"]].sort_values(["Year", "State"])
    assert len(out) == 51 * len(YEARS) and not out.duplicated(["State", "Year"]).any()
    for column in ["Active", "Inactive", "Adult_Citizens"]:
        out[column] = out[column].round().astype("Int64")
    out["Coverage"] = out["Coverage"].round(4)
    out["Registration_Rate"] = out["Registration_Rate"].round(6)
    out.to_csv(OUTPUT, index=False, lineterminator="\n")

    print(f"Wrote {OUTPUT.name}: {out['Registration_Rate'].notna().sum()} of {len(out)} state-years have a benchmark")
    print(out[out["Exclusion_Reason"] != ""].groupby("Exclusion_Reason").apply(
        lambda d: ", ".join(f"{s.title()} {y}" for s, y in zip(d["State"], d["Year"])), include_groups=False).to_string())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--workbook", help="EAVS_Time_Series_2004_2024_Appended_Labels.xlsx; rebuilds the extract first")
    arguments = parser.parse_args()
    if arguments.workbook:
        extract_from_workbook(arguments.workbook)
    build()
