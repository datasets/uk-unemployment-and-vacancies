"""Build data/labour-market-monthly.csv from the ONS series CSVs in archive/.

Run from the repo root: python3 scripts/build.py
No dependencies beyond the standard library.

ONS labels each rolling three-month estimate by its middle month in the CSV
download ("2026 AUG" is July to September 2026). This script turns that label
into the period's first and last month.
"""
import calendar
import csv
import re

SERIES = {
    "unemployment_rate": "mgsx",
    "unemployed_thousands": "mgsc",
    "youth_unemployment_rate": "mgwy",
    "employment_rate_16_64": "lf24",
    "inactivity_rate_16_64": "lf2s",
    "vacancies_thousands": "ap2y",
}
MONTHS = "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()
ABBR = [m.title() for m in MONTHS]


def load(cdid):
    values = {}
    release = None
    with open(f"archive/{cdid}.csv", newline="") as f:
        for row in csv.reader(f):
            if len(row) != 2:
                continue
            if row[0] == "Release date":
                release = row[1]
            m = re.fullmatch(r"(\d{4}) ([A-Z]{3})", row[0])
            if m:
                values[(int(m[1]), MONTHS.index(m[2]) + 1)] = row[1]
    return values, release


def shift(y, m, k):
    i = y * 12 + (m - 1) + k
    return i // 12, i % 12 + 1


data = {}
releases = set()
for col, cdid in SERIES.items():
    data[col], release = load(cdid)
    releases.add(release)
assert len(releases) == 1, releases

rows = []
for mid in sorted(set().union(*[set(v) for v in data.values()])):
    (y0, m0), (y1, m1) = shift(*mid, -1), shift(*mid, 1)
    row = {
        "period_end": f"{y1}-{m1:02d}-{calendar.monthrange(y1, m1)[1]}",
        "period": f"{ABBR[m0 - 1]}-{ABBR[m1 - 1]} {y1}" if y0 == y1 else f"{ABBR[m0 - 1]} {y0}-{ABBR[m1 - 1]} {y1}",
    }
    for col in SERIES:
        row[col] = data[col].get(mid, "")
    u, v = row["unemployed_thousands"], row["vacancies_thousands"]
    row["unemployed_per_vacancy"] = f"{float(u) / float(v):.2f}" if u and v else ""
    rows.append(row)

# Checks: the build stops if any fails.
assert rows[0]["period"] == "Jan-Mar 1971", rows[0]
assert len({r["period_end"] for r in rows}) == len(rows)
for r in rows:
    for col in ("unemployment_rate", "youth_unemployment_rate", "employment_rate_16_64", "inactivity_rate_16_64"):
        if r[col]:
            assert 0 < float(r[col]) < 100, (r, col)
    if r["vacancies_thousands"]:
        assert 300 < float(r["vacancies_thousands"]) < 1500, r

with open("data/labour-market-monthly.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
print(len(rows), "rows; ONS release", releases.pop())
