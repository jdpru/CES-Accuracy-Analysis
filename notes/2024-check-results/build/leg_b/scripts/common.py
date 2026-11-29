"""Shared helpers for leg_b 2024 state-legislature rows (Ballotpedia schema)."""
import os, re, csv

SCR = "/private/tmp/claude-501/-Users-jdpruett-Repos-CES-Accuracy-Analysis--claude-worktrees-2024-ces-data-validation-d84163/65f05fb8-58b6-4a58-9b90-b4e337bcb08c/scratchpad"
RAW = SCR + "/raw/2024_returns/legislature"
DL = SCR + "/raw/leg_b_downloads"
OUT = SCR + "/build/leg_b"
TXT = OUT + "/text"
PARTS = OUT + "/parts"
os.makedirs(PARTS, exist_ok=True)

COLS = ["state", "election_date", "office_district", "office", "district", "candidate",
        "party_original", "party_simplified", "votes", "total_votes", "special_election",
        "source_url", "concurrent_special", "notes"]

STATE_NAMES = {"AK": "Alaska", "AZ": "Arizona", "CO": "Colorado", "HI": "Hawaii", "IA": "Iowa",
               "ID": "Idaho", "IL": "Illinois", "KS": "Kansas", "KY": "Kentucky", "MO": "Missouri",
               "MT": "Montana", "NE": "Nebraska", "NM": "New Mexico", "OR": "Oregon",
               "RI": "Rhode Island", "SD": "South Dakota", "TX": "Texas", "UT": "Utah",
               "WI": "Wisconsin", "WY": "Wyoming"}


def office_district(st, office, dist):
    name = STATE_NAMES[st]
    if office == "State House":
        if st == "WI":
            return f"Wisconsin State Assembly District {dist}"
        return f"{name} House of Representatives District {dist}"
    return f"{name} State Senate District {dist}"


def clean_name(s):
    s = s.replace(" ", " ")
    s = re.sub(r"\s+", " ", s).strip()
    return s


class Builder:
    """Collect candidate rows per contest; total_votes = sum of candidate votes."""

    def __init__(self, st, source_url):
        self.st = st
        self.source_url = source_url
        self.contests = {}   # key -> dict(office, dist, label, rows, official_total, notes)
        self.order = []

    def contest(self, office, dist_label, official_total=None, source_url=None, note=None):
        key = (office, str(dist_label))
        if key not in self.contests:
            self.contests[key] = dict(office=office, dist=str(dist_label), rows=[],
                                      official_total=official_total,
                                      source_url=source_url or self.source_url, note=note)
            self.order.append(key)
        c = self.contests[key]
        if official_total is not None:
            c["official_total"] = official_total
        if note:
            c["note"] = note
        return c

    def add(self, office, dist_label, candidate, party_original, party_simplified, votes,
            note=None, source_url=None):
        c = self.contest(office, dist_label, source_url=source_url)
        c["rows"].append(dict(candidate=clean_name(candidate), party_original=party_original,
                              party_simplified=party_simplified,
                              votes=None if votes is None else float(votes), note=note))

    def set_total(self, office, dist_label, total):
        self.contest(office, dist_label)["official_total"] = float(total)

    def rows(self):
        out = []
        for key in self.order:
            c = self.contests[key]
            vs = [r["votes"] for r in c["rows"] if r["votes"] is not None]
            tot = float(sum(vs)) if vs else None
            m = re.match(r"(\d+)", c["dist"])
            dnum = float(m.group(1)) if m else None
            for r in c["rows"]:
                notes = "; ".join([n for n in [c.get("note"), r.get("note")] if n]) or None
                out.append(dict(state=STATE_NAMES[self.st], election_date="2024-11-05",
                                office_district=office_district(self.st, c["office"], c["dist"]),
                                office=c["office"], district=dnum, candidate=r["candidate"],
                                party_original=r["party_original"],
                                party_simplified=r["party_simplified"], votes=r["votes"],
                                total_votes=tot, special_election=False,
                                source_url=c["source_url"], concurrent_special=False,
                                notes=notes))
        return out

    def check_totals(self):
        """Return list of (office, dist, sum, official) where they differ."""
        bad = []
        for key in self.order:
            c = self.contests[key]
            s = sum(r["votes"] for r in c["rows"] if r["votes"] is not None)
            if c["official_total"] is not None and abs(s - c["official_total"]) > 0.5:
                bad.append((c["office"], c["dist"], s, c["official_total"]))
        return bad

    def n_with_total(self):
        return sum(1 for k in self.order if self.contests[k]["official_total"] is not None)

    def write(self):
        path = f"{PARTS}/{self.st}.csv"
        rows = self.rows()
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=COLS)
            w.writeheader()
            for r in rows:
                w.writerow(r)
        bad = self.check_totals()
        print(f"{self.st}: wrote {len(rows)} rows, {len(self.order)} contests "
              f"({sum(1 for k in self.order if k[0]=='State House')} House, "
              f"{sum(1 for k in self.order if k[0]=='State Senate')} Senate); "
              f"official totals checked {self.n_with_total()}, mismatches {len(bad)}")
        for b in bad[:20]:
            print("  MISMATCH", b)
        return rows, bad


# Raw-label -> party_simplified maps (old-file labels)
GENERIC = {
    "REP": "Republican", "R": "Republican", "REPUBLICAN": "Republican", "REPUBLICAN PARTY": "Republican",
    "DEM": "Democrat", "D": "Democrat", "DEMOCRATIC": "Democrat", "DEMOCRAT": "Democrat",
    "DEMOCRATIC PARTY": "Democrat",
    "LIB": "Libertarian", "L": "Libertarian", "LIBERTARIAN": "Libertarian", "LIBERTARIAN PARTY": "Libertarian",
    "GRN": "Green", "GRE": "Green", "G": "Green", "GREEN": "Green", "GREEN PARTY": "Green",
    "CON": "Constitution", "CST": "Constitution", "CONSTITUTION": "Constitution", "CONSTITUTION PARTY": "Constitution",
    "IND": "Independent/Nonpartisan", "I": "Independent/Nonpartisan", "INDEPENDENT": "Independent/Nonpartisan",
    "NP": "Independent/Nonpartisan", "NONPARTISAN": "Independent/Nonpartisan",
    "UNA": "Independent/Nonpartisan", "UNAFFILIATED": "Independent/Nonpartisan",
    "NON": "Independent/Nonpartisan",
    "WRI": "Write-In", "W-I": "Write-In", "WRITE-IN": "Write-In", "WRITE IN": "Write-In",
}


def simp(label, extra=None):
    k = label.strip().upper()
    if extra and k in extra:
        return extra[k]
    if k in GENERIC:
        return GENERIC[k]
    raise KeyError(f"no party map for {label!r}")
