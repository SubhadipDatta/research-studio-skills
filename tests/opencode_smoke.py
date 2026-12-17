"""Opt-in OpenCode routing test. Pass an existing free NVIDIA Qwen model ID."""
import argparse
import json
from pathlib import Path
import subprocess
import time

PROMPTS = json.loads(Path(__file__).with_name("prompts.json").read_text(encoding="utf-8"))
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
    actual, events, answer = [], [], False
    for line in proc.stdout.splitlines():
        try:
            row = json.loads(line)
        except json.JSONDecodeError:
            continue
        part = row.get("part", {})
        if row.get("type") == "tool_use":
            state = part.get("state", {})
            events.append([part.get("tool"), state.get("status")])
            if part.get("tool") == "skill" and state.get("status") == "completed":
                args = state.get("input", {})
                actual.append(args.get("id") or args.get("name"))
        if row.get("type") == "text" and part.get("text"):
            answer = True
    return dict(seconds=round(time.monotonic()-start, 2), skills=actual,
                status="answered" if proc.returncode == 0 and answer else "error", events=events)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cli", default="opencode")
    p.add_argument("--model", required=True)
    p.add_argument("--agent", choices=["build", "plan", "alternate"], default="alternate")
    p.add_argument("--case", choices=list(PROMPTS))
    args = p.parse_args()
    if not args.model.lower().startswith("nvidia/qwen/"):
        p.error("Choose a configured NVIDIA Qwen model")
    failures = 0
    folder = Path(__file__).resolve().parents[1]/"runs"/"opencode-smoke"
    folder.mkdir(parents=True, exist_ok=True)
    for i, (name, prompt) in enumerate(PROMPTS.items()):
        if args.case and args.case != name:
            continue
        agent = (["plan", "build"][i % 2] if args.agent == "alternate" else args.agent)
        result = probe(args.cli, agent, args.model, prompt, folder)
        match = set(name.split("+")).issubset(result["skills"]) and result["status"] == "answered"
        print(json.dumps(dict(expected=name, agent=agent, matched=match, **result)), flush=True)
        failures += int(not match)
    raise SystemExit(int(failures > 0))
