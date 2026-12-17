"""Merge search observations conservatively. Original metadata remains in history."""
import argparse
import datetime as dt
import json
import re
import unicodedata
from pathlib import Path
from urllib.parse import unquote


def doi_key(value):
    """Remove resolver prefixes. Keep DOI punctuation and reject malformed identifiers."""
    value = re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)", "",
                   str(value or "").strip(), flags=re.I)
    value = unquote(value).casefold()
    return value if re.fullmatch(r"10\.\d{4,9}/\S+", value) else ""


def title_key(hit):
    title = unicodedata.normalize("NFKC", hit["title"]).casefold()
    return "".join(c for c in title if c.isalnum()), str(hit.get("year") or "")


def merge(hits, date, prior=None):
    """Return a new snapshot. Merge only equal DOIs or identical no-DOI observations."""
    dt.date.fromisoformat(date)
    if not isinstance(hits, list):
        raise ValueError("Expected a JSON array of hits")
    records = {}
    if prior is not None:
        if prior["version"] != 1 or date < prior["as_of"]:
            raise ValueError("Wrong ledger version or backward refresh")
        records = {r["id"]: dict(r, history=list(r["history"])) for r in prior["records"]}
    by_doi = {r["doi"]: r for r in records.values() if r["doi"]}
    by_source = {}
    for r in records.values():
        for obs in r["history"]:
            h = obs["hit"]
            if not r["doi"] and h.get("url"):
                by_source[(h["url"], title_key(h))] = r
    new, repeated, changed = [], [], set()
    for h in hits:
        if not isinstance(h, dict) or not isinstance(h.get("title"), str) or not h["title"].strip():
            raise ValueError("Every hit requires a nonempty title")
        doi = doi_key(h.get("doi"))
        source = (h.get("url"), title_key(h))
        rec = by_doi.get(doi) if doi else by_source.get(source)
        if rec is None:
            key = f"R{len(records)+1:06d}"
            if key in records:
                raise ValueError("Nonsequential prior record IDs")
            rec = dict(id=key, doi=doi, first_seen=date, history=[])
            new.append(key)
            records[key] = rec
            if doi:
                by_doi[doi] = rec
            elif h.get("url"):
                by_source[source] = rec
        else:
            repeated.append(rec["id"])
            if title_key(rec["history"][-1]["hit"]) != title_key(h):
                changed.add(rec["id"])
        rec["last_seen"] = date
        rec["history"].append({"date": date, "hit": h})
    groups = {}
    for r in records.values():
        for ob in r["history"]:
            k = title_key(ob["hit"])
            if all(k):
                groups.setdefault(k, set()).add(r["id"])
    return dict(version=1, as_of=date, records=list(records.values()), new=new,
                repeated=repeated, changed=sorted(changed),
                review_groups=[sorted(ids) for ids in groups.values() if len(ids) > 1])


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("hits", type=Path)
    p.add_argument("--previous", type=Path)
    p.add_argument("--date", required=True)
    p.add_argument("--output", required=True, type=Path)
    a = p.parse_args()
    result = merge(read(a.hits), a.date, read(a.previous) if a.previous else None)
    with a.output.open("x", encoding="utf-8") as out:
        json.dump(result, out, indent=2, ensure_ascii=False, allow_nan=False)
