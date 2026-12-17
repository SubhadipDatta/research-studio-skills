"""Flag local screening decisions and incomplete pagination without network requests."""
import argparse
from datetime import date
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


def decide(hit, years, require, strict=False, full_text=False):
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

    if full_text and hit.get("access") != "full":
        pending.append("full_text")
    peer, scopus = verify("peer"), verify("scopus")
    if strict:
        if hit.get("match") == "context":
            fail.append("indirect")
        elif hit.get("match") != "direct":
            pending.append("match")
        if not any(isinstance(hit.get(k), str) and hit[k].strip() for k in ("url", "source_locator")):
            pending.append("locator")
        if hit.get("access") not in ("full", "partial", "abstract"):
            pending.append("access")
        if hit.get("retracted") is not True and (hit.get("retracted") is not False or
                not isinstance(hit.get("retraction_proof"), str) or not hit["retraction_proof"].strip()):
            pending.append("retraction_check")
        if scopus is True and (hit.get("scopus_scope") != "article" or
                               not re.fullmatch(r"[0-9]{4}", str(hit.get("year", ""))) or
                               str(hit.get("scopus_year")) != str(hit.get("year"))):
            scopus = None
    flags = {"peer": [peer], "scopus": [scopus], "both": [peer, scopus],
             "either": [peer, scopus], "any": []}[require]
    if require == "either":
        if True not in flags:
            (pending if None in flags else fail).append(require)
    elif require == "both":
        for label, status in (("peer", peer), ("scopus", scopus)):
            if status is False:
                fail.append(label)
            elif status is None:
                pending.append(label)
    elif False in flags:
        fail.append(require)
    elif None in flags:
        pending.append(require)
    return {"decision": "exclude" if fail else "pending" if pending else "candidate",
            "failed": fail, "unresolved": pending, "hit": hit}


def latest(rows, limit, cutoff, require):
    """Rank pre-deduplicated strict decisions on a common publication date basis."""
    if limit < 1:
        raise ValueError("Positive limit required")
    ranked = []
    for row in rows:
        if row["decision"] != "candidate":
            continue
        hit = row["hit"]
        reasons = []
        raw = hit.get("published")
        try:
            when = date.fromisoformat(raw)
            if raw != when.isoformat() or str(when.year) != str(hit.get("year")):
                raise ValueError
        except (TypeError, ValueError):
            reasons.append("published")
        else:
            if when > cutoff:
                row["failed"].append("after_cutoff")
                row["decision"] = "exclude"
                continue
        if not isinstance(hit.get("date_proof"), str) or not hit["date_proof"].strip():
            reasons.append("date_proof")
        if require in ("both", "peer") and hit.get("peer_scope") != "article":
            reasons.append("peer_scope")
        if require == "either" and hit.get("peer_scope") != "article":
            if decide(hit, None, "scopus", strict=True)["decision"] != "candidate":
                reasons.append("article_index_or_review")
        if reasons:
            row["unresolved"].extend(reasons)
            row["decision"] = "pending"
        else:
            ranked.append(hit)
    ranked.sort(key=lambda h: h["published"], reverse=True)
    return dict(as_of=cutoff.isoformat(), requested=limit, eligible=len(ranked),
                newest_candidates=ranked[:limit])


def coverage(log):
    """Check page continuity and loop signals. Exhaustion applies to one query only."""
    report = []
    for q in log["queries"]:
        pages = q["pages"]
        seen, signatures, problems = set(), set(), set()
        count = 0
        for i, page in enumerate(pages):
            cursor = page["cursor"]
            ids = tuple(sorted(page["ids"]))
            if not cursor or "next" not in page:
                problems.add("unverified")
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
    p.add_argument("--strict", action="store_true")
    p.add_argument("--full-text", action="store_true")
    p.add_argument("--latest", type=int, help="Rank deduplicated reports with complete dates, implies strict")
    p.add_argument("--as-of", type=date.fromisoformat, help="Inclusive date for --latest")
    p.add_argument("--output", required=True, type=Path)
    a = p.parse_args()
    if (a.latest is None) != (a.as_of is None):
        p.error("Use --latest and --as-of together")
    if a.latest is not None:
        a.strict = True
    hits = json.loads(a.hits.read_text(encoding="utf-8-sig"))
    years = parse_years(a.years)
    result = {"screening": [decide(h, years, a.require, a.strict, a.full_text) for h in hits]}
    if a.latest is not None:
        result["ranking"] = latest(result["screening"], a.latest, a.as_of, a.require)
    if a.log:
        result["coverage"] = coverage(json.loads(a.log.read_text(encoding="utf-8-sig")))
    with a.output.open("x", encoding="utf-8") as out:
        json.dump(result, out, indent=2, ensure_ascii=False, allow_nan=False)
