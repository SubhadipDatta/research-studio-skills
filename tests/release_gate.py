"""Reject incomplete, stale or unsuccessful OpenCode routing receipts."""
import argparse
from collections import Counter
import json
from pathlib import Path
import statistics

from opencode_smoke import CONTROLS, PROMPTS, fingerprint, passed


def validate(rows, repeats=2):
    """Every paired case must pass, without skipping failed trials or adding retries."""
    if repeats < 2:
        raise ValueError("At least two full trials are required")
    names = [*PROMPTS, *CONTROLS]
    wanted = Counter((i, mode, case) for i in range(1, repeats+1)
                     for mode in ("plan", "build") for case in names)
    actual = Counter((r["trial"], r["agent"], r["expected"]) for r in rows)
    if actual != wanted:
        raise ValueError(f"Missing {sum((wanted-actual).values())}, unexpected {sum((actual-wanted).values())}")
    models = {r["model"] for r in rows}
    if len(models) != 1 or not next(iter(models)).startswith("nvidia/qwen/"):
        raise ValueError("Mixed or unexpected models")
    if {r["revision"] for r in rows} != {fingerprint()}:
        raise ValueError("Receipt belongs to a different revision")
    for r in rows:
        if r["matched"] is not True or not passed(r["expected"], r):
            raise ValueError(f"Failed trial {r['trial']} {r['agent']} {r['expected']}")
        loaded = [ev for ev in r["events"] if ev == ["skill", "completed"]]
        if len(loaded) != len(r["skills"]) or any(
                tool not in ("skill", "read") or status != "completed" for tool, status in r["events"]):
            raise ValueError("Unexpected tool record")
    return {"checks": len(rows), "model": next(iter(models)),
            "median_seconds": round(statistics.median(r["seconds"] for r in rows), 2),
            "revision": rows[0]["revision"]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("receipt", type=Path)
    parser.add_argument("--repeat", type=int, default=2)
    args = parser.parse_args()
    data = [json.loads(s) for s in args.receipt.read_text(encoding="utf-8-sig").splitlines()]
    print(json.dumps(validate(data, args.repeat)))
