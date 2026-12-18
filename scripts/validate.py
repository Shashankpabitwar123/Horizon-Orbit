"""Check the snapshot against the workbook. Use --write to refresh the two CSVs."""
import argparse
import csv
import io
import json
import zipfile
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
URL = "https://shashankpabitwar123.github.io/Horizon-Orbit/"
TYPES = ("Active satellites", "Debris", "Rocket bodies", "Inactive satellites",
         "Status unknown", "Unclassified")
EXPECTED = (17609, 12532, 2311, 1480, 1478, 8)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def embedded(html, name):
    """Read a JSON value from the app without executing JavaScript."""
    marker = "const " + name + "="
    return json.JSONDecoder().raw_decode(html, html.index(marker) + len(marker))[0]


def check_workbook():
    with zipfile.ZipFile(ROOT / "tableau/Horizon.twbx") as workbook:
        require(workbook.testzip() is None, "Broken workbook archive")
        require("Data/Orbit.hyper" in workbook.namelist(), "Missing extract")
        root = ElementTree.fromstring(workbook.read("Horizon.twb"))
        links = [zone.get("param") for zone in root.findall(".//zone[@type-v2='web']")]
        require(links == [URL, URL], "Desktop or phone embed changed")
        text = workbook.read("Data/Orbit.csv").decode("utf-8-sig")
    rows = list(csv.DictReader(io.StringIO(text)))
    by_id = {int(row["CatalogID"]): row for row in rows}
    require(len(rows) == len(by_id) == sum(EXPECTED), "Unexpected or duplicate catalog IDs")
    return by_id


def check_data(write):
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    records = embedded(html, "raw")
    sites = embedded(html, "origins")
    chapters = embedded(html, "episodes")
    workbook = check_workbook()
    require(len({r[0] for r in records}) == len(records), "Duplicate dashboard ID")
    docked = [r for r in records if r[-1]]
    require(len(docked) == 15 and all(r[-1] in workbook for r in docked), "Check docked objects")
    counts, positions, launches = Counter(), Counter(), Counter()
    for oid, name, kind, country, org, date, period, orbit, _, program, flight, shape, host in records:
        if host:
            continue  # A docked object shares its host's position.
        label = TYPES[kind]
        counts[label] += 1
        rocket, site, pad, agency, tag = flight or [None] * 5
        lon, lat = sites[tag][:2] if tag else (None, None)
        if tag:
            require(-180 <= lon <= 180 and -90 <= lat <= 90, f"Invalid origin for {oid}")
            launches[label] += 1
        if orbit:
            positions[label] += 1
        fields = [oid, name, label, period or None, orbit[3] if orbit else None,
                  country or None, org or None, orbit[1] if orbit else None, date or None,
                  rocket or None, site or None, pad or None, lon, lat, agency or None,
                  tag, orbit[0] if orbit else None, program or None, shape[0] if shape else None]
        expected = [str(v) if v is not None else "" for v in fields]
        require(list(workbook[oid].values()) == expected, f"Workbook mismatch for {oid}")

    require(tuple(counts[t] for t in TYPES) == EXPECTED, "Unexpected type totals")
    require(sum(positions.values()) == 30647, "Unexpected orbit coverage")
    require(sum(launches.values()) == 35112, "Unexpected origin coverage")
    require(len(chapters) == len({c["flight"][4] for c in chapters}) == 42, "Check ISS flights")
    require([c["l"] for c in chapters] == sorted(c["l"] for c in chapters), "ISS flight order")

    coverage = [["Object type", "Objects", "With orbit estimates", "With launch origins"]]
    for t in TYPES:
        coverage.append([t, counts[t], positions[t], launches[t]])
        print(f"{t:22} {counts[t]:6,}   {counts[t]/len(workbook):6.2%}")
    flights = [["Launch date (UTC)", "Chapter", "Partner", "Mission", "Vehicle", "Site", "Pad", "Launch ID"]]
    for c in chapters:
        vehicle, site, pad, _, tag = c["flight"]
        flights.append([c["l"], c["title"], c["partner"], c["mission"], vehicle, site, pad, tag])
    for filename, rows in [("coverage.csv", coverage), ("iss-flights.csv", flights)]:
        path = ROOT / "data" / filename
        buf = io.StringIO()
        csv.writer(buf, lineterminator="\n").writerows(rows)
        if write:
            path.write_text(buf.getvalue(), encoding="utf-8")
        require(path.read_text(encoding="utf-8") == buf.getvalue(), f"Outdated {filename}")
    print("Checked 35,418 workbook records, 30,647 orbit estimates, 35,112 origins and 42 flights.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Regenerate the summary tables")
    check_data(parser.parse_args().write)
