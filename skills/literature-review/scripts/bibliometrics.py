"""Offline bibliometrics for screened reports. No API, network, geocoding or model calls."""
import argparse
from collections import Counter, defaultdict
import csv
import datetime
import itertools
import json
import math
from pathlib import Path
import re
from statistics import median
from urllib.parse import unquote

DIMENSIONS = ("authors", "institutions", "affiliation_countries", "keywords", "references")


def clean(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Names and identifiers must be nonempty strings")
    return " ".join(value.split())


def names(row, key):
    """Expect curated author identities and institution aliases, not parsed display strings."""
    values = row.get(key)
    if values is None:
        return []
    if not isinstance(values, list):
        raise ValueError(f"{key} must be a list")
    return sorted({clean(x).casefold() if key == "keywords" else clean(x) for x in values})


def year_value(value):
    if not re.fullmatch(r"[1-9][0-9]{3}", str(value)):
        raise ValueError("Use a four-digit publication year or null")
    return int(value)


def sites(row):
    """A reported study location is distinct from any author's affiliation."""
    points = row.get("study_sites") or []
    if not isinstance(points, list):
        raise ValueError("Use a list of study sites")
    for p in points:
        label = clean(p["name"])
        evidence = clean(p["locator"])
        x, y = p.get("lon"), p.get("lat")
        if x is None and y is None:
            yield (label, None, None, evidence)
            continue
        if not (type(x) in (int, float) and type(y) in (int, float) and
                math.isfinite(x) and math.isfinite(y) and -180 <= x <= 180 and -90 <= y <= 90):
            raise ValueError("Expected WGS 84 longitude and latitude within bounds")
        yield (label, x, y, evidence)


def timeline(annual, topic_counts, denominators, complete):
    """Observed counts, with comparisons restricted to consecutive, complete years."""
    periods = set(annual) | complete
    if not periods:
        return [], None
    if max(periods)-min(periods) > 500:
        raise ValueError("Check implausible year span or split the analysis window")
    rows = []
    for year in range(min(periods), max(periods)+1):
        full = year in complete
        n = annual[year] if full or year in annual else None
        previous = annual[year-1] if full and year-1 in complete else None
        k = denominators[year]
        rows.append(dict(year=year, count=n, complete=full,
                         change=n-previous if previous is not None else None,
                         growth_pct=round(100*(n/previous-1), 3) if previous else None,
                         keyword_records=k, topic_counts=dict(topic_counts[year]),
                         topic_shares={name: round(v/k, 6) for name, v in topic_counts[year].items()}))
    ys = sorted(complete)
    slope = None
    if len(ys) >= 3 and ys[-1]-ys[0]+1 == len(ys):
        slope = median((annual[b]-annual[a])/(b-a) for a, b in itertools.combinations(ys, 2))
    return rows, slope


def analyze(rows, complete_years=(), *, networks=True, max_pairs=500000):
    """Compute publication-level counts, preserving missingness and unscreened ambiguities."""
    if not isinstance(rows, list) or not rows:
        raise ValueError("Provide a JSON array of screened reports")
    complete = {year_value(y) for y in complete_years}
    annual, denominators = Counter(), Counter()
    topic_counts = defaultdict(Counter)
    counts = {k: Counter() for k in DIMENSIONS}
    fractions = {k: Counter() for k in DIMENSIONS}
    links = {k: Counter() for k in DIMENSIONS}
    links["coupling"] = Counter()
    covered = Counter()
    by_ref = defaultdict(list)
    ids, dois, titles = set(), set(), {}
    ambiguous, missing_year, missing_map, unknown_sites = [], [], [], []
    geo, places = {}, Counter()
    pair_count = 0
    multi = Counter()
    citations = defaultdict(list)

    def edge_set(key, values):
        nonlocal pair_count
        if networks:
            pair_count += len(values)*(len(values)-1)//2
            if pair_count > max_pairs:
                raise ValueError("Network too large. Narrow the scope or use --counts-only")
            links[key].update(itertools.combinations(sorted(values), 2))

    for row in rows:
        rid = clean(row["id"])
        title = clean(row["title"])
        doi = re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)", "",
                     str(row.get("doi") or "").strip(), flags=re.I)
        doi = unquote(doi).casefold()
        if rid in ids or (doi and doi in dois):
            raise ValueError("Duplicate report ID or DOI. Reconcile with the search ledger first")
        ids.add(rid)
        if doi:
            dois.add(doi)
        if row.get("retracted") is True or row.get("decision") in ("pending", "exclude"):
            raise ValueError("Remove unresolved, excluded or retracted records before mapping")
        year = year_value(row["year"]) if row.get("year") is not None else None
        key = (re.sub(r"\W+", "", title.casefold()), year)
        if key in titles:
            ambiguous.append([titles[key], rid])
        titles[key] = rid
        if year:
            annual[year] += 1
        else:
            missing_year.append(rid)

        for dim in DIMENSIONS:
            values = names(row, dim)
            if not values:
                continue
            covered[dim] += 1
            counts[dim].update(values)
            if len(values) > 1:
                multi[dim] += 1
            for v in values:
                fractions[dim][v] += 1/len(values)
            edge_set(dim, values)
            if dim == "references" and networks:
                for ref in values:
                    by_ref[ref].append(rid)
            if dim == "keywords" and year:
                denominators[year] += 1
                topic_counts[year].update(values)

        if row.get("citations") is not None:
            n = row["citations"]
            if type(n) is not int or n < 0:
                raise ValueError("Citations must be a nonnegative integer")
            source = clean(row["citation_source"])
            date = datetime.date.fromisoformat(row["citation_date"]).isoformat()
            citations[(source, date)].append(n)

        mapped = False
        for label, lon, lat, locator in set(sites(row)):
            if lon is None:
                unknown_sites.append(dict(id=rid, site=label, locator=locator))
                continue
            mapped = True
            point = geo.setdefault((label, lon, lat), {})
            point.setdefault(rid, set()).add(locator)
        if not mapped:
            missing_map.append(rid)

    for reports in by_ref.values():
        edge_set("coupling", reports)
    series, slope = timeline(annual, topic_counts, denominators, complete)
    nodes = {k: [dict(label=v, reports=n, fractional=round(fractions[k][v], 8))
                 for v, n in sorted(values.items(), key=lambda x: (-x[1], x[0]))]
             for k, values in counts.items()}
    edges = {k: [dict(left=a, right=b, weight=n)
                 for (a, b), n in sorted(values.items(), key=lambda x: (-x[1], x[0]))]
             for k, values in links.items()} if networks else {}
    features = []
    for (name, x, y), reports in sorted(geo.items()):
        features.append(dict(type="Feature", geometry=dict(type="Point", coordinates=[x, y]),
                             properties=dict(name=name, reports=len(reports),
                                             evidence={k: sorted(v) for k, v in sorted(reports.items())})))
    return dict(reports=len(rows), missing_year=missing_year, review_title_year=ambiguous,
                metadata_coverage={k: covered[k] for k in DIMENSIONS},
                multi_entity_reports={k: multi[k] for k in DIMENSIONS[:3]},
                annual=series, median_slope_reports_per_year=slope,
                contributions=nodes, networks=edges,
                citation_groups=[dict(source=s, date=d, n=len(seq), total=sum(seq), median=median(seq))
                                 for (s, d), seq in sorted(citations.items())],
                unmapped_reports=missing_map, unlocated_sites=sorted(unknown_sites, key=lambda x: (x["id"], x["site"])),
                study_sites=dict(type="FeatureCollection", features=features))


def save(result, target):
    from visuals import render
    target.mkdir(parents=True, exist_ok=False)
    for filename, obj in (("summary.json", result), ("study-sites.geojson", result["study_sites"])):
        (target/filename).write_text(json.dumps(obj, indent=2, ensure_ascii=False, allow_nan=False),
                                     encoding="utf-8")
    with (target/"annual.csv").open("x", encoding="utf-8", newline="") as f:
        cols = ["year", "count", "complete", "change", "growth_pct", "keyword_records"]
        writer = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(result["annual"])
    render(result, target)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input", type=Path)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--complete-years", nargs="+", type=int, default=[])
    p.add_argument("--counts-only", action="store_true")
    a = p.parse_args()
    reports = json.loads(a.input.read_text(encoding="utf-8-sig"))
    save(analyze(reports, a.complete_years, networks=not a.counts_only), a.output)
