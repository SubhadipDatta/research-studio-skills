"""Build a local query queue for public search pages. Does not contact any site."""
import argparse
import json
from pathlib import Path
from urllib.parse import urlencode

SOURCES = {
    "springer": ("https://link.springer.com/search", "query", {}),
    "mdpi": ("https://www.mdpi.com/search", "q", {}),
    "google": ("https://www.google.com/search", "q", {}),
    "pubmed": ("https://pubmed.ncbi.nlm.nih.gov/", "term", {}),
    "arxiv": ("https://arxiv.org/search/", "query", {"searchtype": "all"}),
}
DEFAULT = ("springer", "mdpi", "google")


def build(terms, sources=DEFAULT, scholar=False):
    """Interleave sources per query. Preserve wording and skip exact repeat queries."""
    engines = dict(SOURCES)
    if scholar:
        engines["scholar"] = ("https://scholar.google.com/scholar", "q", {})
    selected = list(dict.fromkeys(sources))
    if not selected or any(name not in engines for name in selected):
        raise ValueError("Unknown or unapproved search source")
    if scholar and "scholar" not in selected:
        selected.append("scholar")
    queries = []
    for term in dict.fromkeys(t.strip() for t in terms):
        if not term:
            raise ValueError("Query must not be blank")
        for engine in selected:
            base, key, params = engines[engine]
            url = base + "?" + urlencode({key: term, **params})
            queries.append(dict(id=f"Q{len(queries)+1}", engine=engine, query=term,
                                first_url=url, executed_at=None, filters={}, pages=[],
                                stop="not-run", resume=url))
    if not queries:
        raise ValueError("At least one query is required")
    return {"queries": queries, "limitations": [], "known_studies": [], "screening": []}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--query", action="append", required=True)
    parser.add_argument("--sources", nargs="+", choices=list(SOURCES), default=DEFAULT)
    parser.add_argument("--include-scholar", action="store_true",
                        help="Add only when the user explicitly requested Google Scholar")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    plan = build(args.query, args.sources, args.include_scholar)
    with args.output.open("x", encoding="utf-8") as out:
        json.dump(plan, out, indent=2, ensure_ascii=False)
