"""Opt-in OpenCode routing test. Pass an existing free NVIDIA Qwen model ID."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import subprocess
import time
import hashlib

PROMPTS = json.loads(Path(__file__).with_name("prompts.json").read_text(encoding="utf-8"))
CONTROLS = {"greeting": "Hello! Reply only with hello.",
            "opt-out": "Without using any skills, say whether paired measurements are linked. One sentence."}
LIMITS = (" Give a brief plan only, at most 80 words. No shell, external requests, "
          "file writes or real actions. Use only the instructions available to you.")


def probe(cli, agent, model, prompt, folder):
    """Report tool events and timings. Never log provider output or session identifiers."""
    cmd = [cli, "run", "--archived", "--format", "json", "--model", model,
           "--agent", agent, prompt+LIMITS]
    start = time.monotonic()
    try:
        proc = subprocess.run(cmd, cwd=folder, capture_output=True, timeout=100,
                              encoding="utf-8", errors="replace")
    except subprocess.TimeoutExpired:
        return dict(seconds=100, skills=[], status="timeout")
    actual, events, answer, failed = [], [], False, False
    for line in proc.stdout.splitlines():
        try:
            row = json.loads(line)
        except json.JSONDecodeError:
            failed = True
            continue
        if row.get("type") == "error":
            failed = True
        part = row.get("part", {})
        if row.get("type") == "tool_use":
            state = part.get("state", {})
            events.append([part.get("tool"), state.get("status")])
            if state.get("status") != "completed" or part.get("tool") not in ("skill", "read"):
                failed = True
            if part.get("tool") == "skill" and state.get("status") == "completed":
                args = state.get("input", {})
                actual.append(args.get("id") or args.get("name"))
        if row.get("type") == "text" and part.get("text"):
            answer = True
    return dict(seconds=round(time.monotonic()-start, 2), skills=actual,
                status="answered" if proc.returncode == 0 and answer and not failed else "error", events=events)


def fingerprint():
    """Tie the receipt to the actual instructions, integration, prompts and runner."""
    root = Path(__file__).resolve().parents[1]
    items = [root/"AGENTS.md", Path(__file__).resolve(), root/"tests"/"prompts.json"]
    for folder in (root/"skills", root/"integrations"/"opencode"):
        items.extend(p for p in folder.rglob("*") if p.is_file() and "__pycache__" not in p.parts)
    sha = hashlib.sha256()
    for file in sorted(items):
        sha.update(file.relative_to(root).as_posix().encode()+b"\\0")
        sha.update(hashlib.sha256(file.read_bytes()).digest())
    return sha.hexdigest()


def passed(name, result):
    """Do not turn errors, extra activations or missed native calls into passes."""
    expected = [] if name in CONTROLS else name.split("+")
    return (result["status"] == "answered" and
            sorted(expected) == sorted(result["skills"], key=str) and
            (not expected or result["events"][0] == ["skill", "completed"]) and
            (expected != [] or not result["events"]))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cli", default="opencode")
    p.add_argument("--model", required=True)
    p.add_argument("--agent", choices=["build", "plan", "both", "alternate"], default="both")
    p.add_argument("--case", choices=list(PROMPTS)+list(CONTROLS))
    p.add_argument("--repeat", type=int, choices=range(1, 6), default=1)
    p.add_argument("--workers", type=int, choices=[1, 2], default=1)
    p.add_argument("--out", type=Path, help="Fresh local path for sanitized results")
    p.add_argument("--workspace", type=Path, help="Dedicated synthetic task folder")
    args = p.parse_args()
    if not args.model.lower().startswith("nvidia/qwen/"):
        p.error("Choose a configured NVIDIA Qwen model")
    failures = 0
    folder = args.workspace or Path(__file__).resolve().parents[1]/"runs"/"opencode-smoke"
    folder.mkdir(parents=True, exist_ok=True)
    cases = {**PROMPTS, **CONTROLS}
    revision = fingerprint()
    jobs = []
    for trial in range(1, args.repeat+1):
        for i, (name, prompt) in enumerate(cases.items()):
            if args.case and args.case != name:
                continue
            agents = ["plan", "build"] if args.agent == "both" else [args.agent]
            if args.agent == "alternate":
                agents = [["plan", "build"][i % 2]]
            for agent in agents:
                jobs.append((trial, name, prompt, agent))

    def run(job):
        trial, name, prompt, agent = job
        result = probe(args.cli, agent, args.model, prompt, folder)
        return dict(trial=trial, expected=name, agent=agent, model=args.model, revision=revision,
                    matched=passed(name, result), **result)

    log = args.out.open("x", encoding="utf-8") if args.out else None
    try:
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            for row in pool.map(run, jobs):
                line = json.dumps(row)
                print(line, flush=True)
                if log:
                    print(line, file=log, flush=True)
                failures += int(not row["matched"])
    finally:
        if log:
            log.close()
    raise SystemExit(int(failures > 0))
