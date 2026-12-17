"""Install a fresh OpenCode skill group, check it, or export per-skill ZIPs."""
import argparse
import hashlib
import os
from pathlib import Path
import re
from runpy import run_path
import shutil
import tempfile
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "skills"
DEFAULT = Path(os.environ.get("XDG_CONFIG_HOME") or Path.home()/".config")/"opencode"/"skills"


def files(folder):
    """List the intended payload only. Exclude caches and refuse linked files."""
    result = {}
    for f in sorted(folder.rglob("*")):
        if f.is_symlink() or getattr(f, "is_junction", lambda: False)():
            raise ValueError(f"Unexpected link: {f.name}")
        rel = f.relative_to(folder)
        if f.is_file() and "__pycache__" not in rel.parts:
            if f.name != "LICENSE" and f.suffix not in {".md", ".py", ".json"}:
                raise ValueError(f"Unexpected file: {rel}")
            result[rel] = hashlib.sha256(f.read_bytes()).hexdigest()
    return result


def validate():
    """Enforce the narrow name and description convention used in this project."""
    import json
    guide = (ROOT/"AGENTS.md").read_bytes()
    if guide != (ROOT/"integrations"/"opencode"/"AGENTS.md").read_bytes():
        raise ValueError("The repository and OpenCode routing guides differ")
    payload = files(SOURCE)
    ids = {path.parts[0] for path in payload}
    if len(ids) != 25:
        raise ValueError("Expected 25 skill directories")
    entries = re.findall(r"^\| [^|\n]+ \| ([a-z0-9-]+) \|$", guide.decode("utf-8").replace("\r", ""), re.M)
    if sorted(entries) != sorted(ids):
        raise ValueError("Routing guide must list every installed skill exactly once")
    # Load the sibling generator by absolute path even when called from another directory.
    render = run_path(str(ROOT/"tools"/"credits.py"))["render"]
    notices = {path.parents[1].name: text for path, text in render(ROOT)}
    if set(notices) != ids:
        raise ValueError("Catalog must have credit records for every skill")
    for name in ids:
        data = (SOURCE/name/"SKILL.md").read_text(encoding="utf-8")
        front = re.match(r"---\nname: ([a-z0-9]+(?:-[a-z0-9]+)*)\ndescription: (.+)\nlicense: MIT\n---\n", data)
        if not front or front[1] != name or len(name) > 64:
            raise ValueError(f"Invalid skill header in {name}")
        if (SOURCE/name/"LICENSE").read_bytes() != (ROOT/"LICENSE").read_bytes():
            raise ValueError(f"License mismatch in {name}")
        credits = (SOURCE/name/"references"/"credits.md").read_text(encoding="utf8")
        if ("[References and reuse terms](references/credits.md)" not in data
                or "](LICENSE)" not in data or "https://" not in credits
                or "[MIT license](../LICENSE)" not in credits):
            raise ValueError(f"Missing attribution in {name}")
        if notices[name] != credits:
            raise ValueError(f"Stale attribution in {name}. Review inputs and run tools/credits.py")
        description = json.loads(front[2])
        if not isinstance(description, str) or not 1 <= len(description.strip()) <= 1024:
            raise ValueError(f"Invalid description in {name}")
    return payload


def install(parent, check=False):
    """Refuse modified installations. Stage on the destination filesystem before rename."""
    payload = validate()
    target = parent/"Research Studio"
    if target.is_symlink() or getattr(target, "is_junction", lambda: False)():
        raise ValueError("Refusing linked installation")
    if target.exists():
        if files(target) != payload:
            raise FileExistsError("Different files at target. Back it up outside skill roots first.")
        return target
    if check:
        raise FileNotFoundError(target)
    parent.mkdir(parents=True, exist_ok=True)
    for skill in parent.rglob("SKILL.md"):
        if (Path(skill.parent.name)/"SKILL.md") in payload:
            raise FileExistsError(f"Potential duplicate skill: {skill.parent.name}")
    with tempfile.TemporaryDirectory(dir=parent.parent) as tmp:
        staged = Path(tmp)/"payload"
        shutil.copytree(SOURCE, staged, ignore=shutil.ignore_patterns("__pycache__"))
        if files(staged) != payload:
            raise RuntimeError("Staging verification failed")
        staged.rename(target)
    return target


def routing(parent, check=False):
    """Opt-in OpenCode global integration. Never replace a different local setup."""
    install(parent, check=True)
    if parent.name != "skills" or parent.parent.name != "opencode":
        raise ValueError("Use the OpenCode global config directory ending in opencode/skills")
    config = parent.parent
    source = ROOT/"integrations"/"opencode"
    plugins = config/"plugins"
    if plugins.is_symlink() or getattr(plugins, "is_junction", lambda: False)():
        raise ValueError("Refusing linked plugin folder")
    guide = config/"AGENTS.md"
    targets = {guide: source/"AGENTS.md", plugins/"research-studio.js": source/"research-studio.js"}
    if not guide.exists() and (Path.home()/".claude"/"CLAUDE.md").is_file():
        raise FileExistsError("Review fallback CLAUDE.md and merge guidance manually first")
    for dest, src in targets.items():
        if dest.is_symlink() or (dest.exists() and dest.read_bytes() != src.read_bytes()):
            raise FileExistsError(f"Review and merge existing {dest.name} manually")
        if check and not dest.is_file():
            raise FileNotFoundError(dest)
    if not check:
        plugins.mkdir(exist_ok=True)
        for dest, src in targets.items():
            if not dest.exists():
                with dest.open("xb") as out:
                    out.write(src.read_bytes())
    return config


def export(destination):
    """Build new archives. Refuse overwriting any existing archive."""
    payload = validate()
    destination.mkdir(parents=True, exist_ok=True)
    for name in sorted({f.parts[0] for f in payload}):
        with ZipFile(destination/(name+".zip"), "x", compression=ZIP_DEFLATED) as z:
            for f in payload:
                if f.parts[0] == name:
                    z.write(SOURCE/f, f.as_posix())


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("action", choices=["validate", "install", "check", "export", "routing", "check-routing"])
    p.add_argument("--parent", type=Path, default=DEFAULT)
    p.add_argument("--out", type=Path, default=ROOT/"dist")
    a = p.parse_args()
    if a.action == "export":
        export(a.out)
    elif a.action in {"routing", "check-routing"}:
        print(routing(a.parent, check=a.action == "check-routing"))
    elif a.action != "validate":
        print(install(a.parent, check=a.action == "check"))
    print(f"{a.action} OK, 25 skills, {len(validate())} files")
