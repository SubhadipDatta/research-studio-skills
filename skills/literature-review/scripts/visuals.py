"""Safe local SVG previews for the bibliometric report. Full records stay in JSON."""
from html import escape
from math import cos, sin, pi, sqrt


def text(x, y, label, size=14, anchor="start", color="#16364a"):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" '
            f'fill="{color}">{escape(str(label))}</text>')


def svg(target, title, subtitle, body, height=690):
    data = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 {height}" '
            f'font-family="Arial,sans-serif"><title>{escape(title)}</title>'
            '<rect width="100%" height="100%" fill="#f7faf9"/>'
            + text(40, 48, title, 28) + text(40, 78, subtitle, 15, color="#38616e")
            + "".join(body) + '</svg>')
    target.write_text(data, encoding="utf-8")


def network(key, title, links, target):
    # Most connected nodes by weighted degree. Layout is an index, not a clustering model.
    degree = {}
    for link in links:
        for end in ("left", "right"):
            label = link[end]
            degree[label] = degree.get(label, 0)+link["weight"]
    labels = sorted(degree, key=lambda v: (-degree[v], v))[:16]
    if not labels:
        return
    xy = {v: (316+224*cos(2*pi*i/len(labels)), 378+224*sin(2*pi*i/len(labels)))
          for i, v in enumerate(labels)}
    body = []
    for link in links:
        a, b, w = link["left"], link["right"], link["weight"]
        if a in xy and b in xy:
            x, y = xy[a]
            u, v = xy[b]
            body.append(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="#428c91" '
                        f'stroke-opacity=".55" stroke-width="{min(10, 1.6*sqrt(w))}">'
                        f'<title>{escape(a)} / {escape(b)} ({w})</title></line>')
    for i, label in enumerate(labels, 1):
        x, y = xy[label]
        body.append(f'<circle cx="{x}" cy="{y}" r="18" fill="#075c65"/>')
        body.append(text(x, y+5, i, 14, "middle", "#ffffff"))
        body.append(text(620, 115+31*i, f"{i}.  {label[:40]}"))
        body.append(text(1030, 115+31*i, degree[label], 14, "end"))
    body.append(text(620, 115, "Entity", 14))
    body.append(text(1030, 115, "Link strength", 14, "end"))
    body.append(text(40, 657, "Position is schematic. Isolates and full names are retained in the source tables.", 14))
    svg(target/(key+".svg"), title,
        f"{len(labels)} of {len(degree)} linked nodes by total link strength. Thicker edges indicate larger shared counts.", body)


def render(result, target):
    labels = {"authors": "Co-authorship", "keywords": "Keyword co-occurrence",
              "institutions": "Institutional collaboration", "affiliation_countries": "Cross-country collaboration",
              "references": "Co-citation of references", "coupling": "Bibliographic coupling of reports"}
    for key, links in result["networks"].items():
        network(key, labels[key], links, target)

    years = result["annual"]
    if years:
        top = max([1]+[r["count"] or 0 for r in years])
        step = 950/len(years)
        body = ['<path d="M60 125V425H1020" fill="none" stroke="#77979e"/>']
        for i, row in enumerate(years):
            x = 60+(i+.5)*step
            amount = row["count"]
            height = 265*(amount or 0)/top
            color = "#075c65" if row["complete"] else "#bd6619"
            body.append(f'<rect x="{x-.31*step}" y="{425-height}" width="{step*.62}" height="{height}" '
                        f'fill="{color}"><title>{row["year"]} / {amount}</title></rect>')
            if i % max(1, int(50/step)+1) == 0:
                body.append(text(x, 451, row["year"], 13, "middle"))
                body.append(text(x, 412-height, "?" if amount is None else amount, 14, "middle", color))
        svg(target/"annual.svg", "Reports by publication year",
            "Teal = complete coverage declared. Orange = observed only. ? = unknown. Counts refer to this corpus.", body, 490)

    features = result["study_sites"]["features"]
    if features:
        body = ['<rect x="90" y="130" width="900" height="450" fill="#eef4f3"/>']
        for lon in range(-180, 181, 60):
            x = 540+lon*2.5
            body.append(f'<path d="M{x} 130v450" stroke="#b6cecf"/>')
            body.append(text(x, 605, f"{lon}°", 13, "middle"))
        for lat in range(-90, 91, 30):
            y = 355-lat*2.5
            body.append(f'<path d="M90 {y}h900" stroke="#b6cecf"/>')
            body.append(text(77, y+5, f"{lat}°", 13, "end"))
        for f in features:
            x, y = f["geometry"]["coordinates"]
            s = f["properties"]
            body.append(f'<circle cx="{540+x*2.5}" cy="{355-y*2.5}" r="{min(20, 5*sqrt(s["reports"]))}" '
                        f'fill="#b34d22" fill-opacity=".62"><title>{escape(s["name"])} ({s["reports"]})</title></circle>')
        body.append(text(45, 652, "Open study-sites.geojson in a GIS for local detail. Nearby points may overlap.", 15))
        svg(target/"study-sites.svg", "Locations studied",
            f'WGS 84 longitude and latitude. {len(features)} sites. {len(result["unmapped_reports"])} reports without mapped locations.', body)
