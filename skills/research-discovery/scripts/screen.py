"""Flag local screening decisions and incomplete pagination without network requests."""
import argparse
import json
import re
from pathlib import Path


def parse_years(spec):
    """Return inclusive calendar years from a list such as 2015,2020-2024."""
    if not spec:
        return None
    years = set()
    for part in spec.split(","):
        if not re.fullmatch(r"\d{4}(?:-\d{4})?", part.strip()):
            raise ValueError("Use YYYY or YYYY-YYYY separated by commas")
        bounds = [int(x) for x in part.split("-")]
        if not 1 <= bounds[0] <= bounds[-1] <= 9999:
            raise ValueError("Invalid year range")
        years.update(range(bounds[0], bounds[-1]+1))
    return years


def decide(hit, years, require):
    """Use tri-state eligibility. Only explicit positive evidence qualifies."""
    fail, pending = [], []
    if not str(hit.get("title") or "").strip():
        pending.append("title")
    if hit.get("retracted") is True:
        fail.append("retracted")
    if hit.get("relevant") is False:
        fail.append("relevance")
    elif hit.get("relevant") is not True:
        pending.append("relevance")
    if years is not None:
        year = str(hit.get("year") or "")
        if not re.fullmatch(r"\d{4}", year):
            pending.append("year")
        elif int(year) not in years:
            fail.append("year")
    def verify(k):
        v = hit.get(k)
        if v is False:
            return False
        if v is True and isinstance(hit.get(k+"_proof"), str) and hit[k+"_proof"].strip():
            return True
        return None

    peer, scopus = verify("peer"), verify("scopus")
    flags = {"peer": [peer], "scopus": [scopus], "both": [peer, scopus],
             "either": [peer, scopus], "any": []}[require]
    if require == "either":
        if True not in flags:
            (pending if None in flags else fail).append(require)
    elif False in flags:
        fail.append(require)
    elif None in flags:
        pending.append(require)
    return {"decision": "exclude" if fail else "pending" if pending else "candidate",
            "failed": fail, "unresolved": pending, "hit": hit}


def coverage(log):
    """Check page continuity and loop signals. Exhaustion applies to one query only."""
    report = []
    for q in log["queries"]:
        pages = q["pages"]
        seen, signatures, problems = set(), set(), set()
        count = 0
        for i, page in enumerate(pages):
            cursor = page["cursor"]
            ids = tuple(page["ids"])
            if cursor in seen or (ids and ids in signatures):
                problems.add("repeat")
            if i and pages[i-1].get("next") != cursor:
                problems.add("gap")
            seen.add(cursor)
            signatures.add(ids)
            count += len(ids)
        if not pages or pages[-1].get("next") is not None or q["stop"] != "exhausted":
            problems.add("incomplete")
        if not q.get("executed_at") or not q.get("engine") or not q.get("query"):
            problems.add("unverified")
        report.append(dict(id=q["id"], pages=len(pages), observations=count,
                           problems=sorted(problems), stop=q["stop"]))
    return report


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("hits", type=Path)
    p.add_argument("--years")
    p.add_argument("--require", choices=["any", "peer", "scopus", "both", "either"], default="any")
    p.add_argument("--log", type=Path)
    p.add_argument("--output", required=True, type=Path)
    a = p.parse_args()
    hits = json.loads(a.hits.read_text(encoding="utf-8-sig"))
    years = parse_years(a.years)
    result = {"screening": [decide(h, years, a.require) for h in hits]}
    if a.log:
        result["coverage"] = coverage(json.loads(a.log.read_text(encoding="utf-8-sig")))
    with a.output.open("x", encoding="utf-8") as out:
        json.dump(result, out, indent=2, ensure_ascii=False, allow_nan=False)
