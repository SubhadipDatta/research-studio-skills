"""Build standalone credits from the reviewed register and annotated bibliography."""
import csv
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
# Additional annotated methods used beyond the main catalog section.
EXTRAS = {
    "literature-review": ("Research methods and bibliometrics", "PRISMA 2020"),
    "document-intelligence": ("Document intake",),
    "software-engineering": ("Debugging", "For concurrency"),
    "code-review": ("Debugging",),
    "research-writing": ("For document voice", "Office of Research Integrity"),
    "research-planning": ("National Commission",),
    "data-analysis": ("NIST statistical methods", "For concurrency"),
    "geospatial-intelligence": ("The pixel example",),
    "ai-ml-engineering": ("See WCAG",),
    "design-visualization": ("For document voice", "For editable design", "Graphic design basics", "See WCAG"),
    "bioinformatics-genomics": ("GoekeLab",),
    "research-discovery": ("OpenCode 2.5.1 Parallel",),
}


def portable(line):
    """Preserve public links, remove repository-relative paths from standalone copies."""
    return re.sub(r"\[([^\]]+)\]\((?!https://)[^)]+\)", r"\1", line)


def render(root=ROOT):
    docs = root / "docs"
    with (docs / "source-register.csv").open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    index = (docs / "SOURCES.md").read_text(encoding="utf8")
    catalog = (docs / "SKILLS.md").read_text(encoding="utf8")
    sections = {}
    for block in re.split(r"^## ", index, flags=re.M)[1:]:
        heading, body = block.split("\n", 1)
        sections[heading.lower().replace(" ", "-")] = body.strip()
    for name, anchor in re.findall(r"skills/([^/]+)/SKILL.md.*?SOURCES.md#([\w-]+)", catalog):
        selected = [r for r in rows if name in r["skills"].split()]
        title = name.replace("-", " ").capitalize()
        lines = [f"# {title} · credits and permissions", "",
                 "Research Studio Skills contributors · [MIT license](../LICENSE) for the original workflow and bundled project material. Retain the copyright and permission notice in substantial copies.",
                 "", "Developed with AI assistance. The sources below inform the design or document alternatives considered. No external skill files are bundled. External works, linked software, data and standards retain their own terms. Check permissions separately before reuse.",
                 "", "## Design and methods", ""]
        body = sections[anchor]
        if selected:
            lines.append(body.split("\n")[0])
            for r in selected:
                lines.extend(["", f"- **{r['topic']}** · {r['use']}. [{r['project']} / {r['path']}]({r['source']})",
                              f"  · reviewed blob `{r['blob']}` · checked {r['checked']}.",
                              f"  File metadata — {r['file_terms']}. [Project evidence]({r['license_url']}) — {r['project_terms']} ({r['evidence']}). {r['caution']}"])
        else:
            lines.append(portable(body))
        for key in EXTRAS.get(name, ()):
            if key == "Research methods and bibliometrics":
                extra = sections["research-methods-and-bibliometrics"]
            else:
                extra = next(line for line in index.splitlines()
                             if key in re.sub(r"[\[\]*]", "", line) and "https://" in line)
            if key == "GoekeLab":
                extra = extra.strip("|").replace(" | ", ". ").strip()
            if key == "See WCAG":
                a, b = extra.split(" and [scikit-learn")
                extra = a + "." if name == "design-visualization" else "- [scikit-learn" + b
            lines.extend(["", portable(extra)])
        lines.extend(["", "## Reuse check", "",
                      "Credit the specific people, publications and methods that influenced your own output, including paraphrases. Record versions, changes, applicable licenses and required notices. Verify earlier credits and rights before adapting material. Exclude material whose reuse is unresolved. These workflow references do not establish evidence for a new scientific claim.", ""])
        yield root / "skills" / name / "references" / "credits.md", "\n".join(lines)


if __name__ == "__main__":
    for file, body in render():
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(body, encoding="utf8", newline="\n")
