# Research Studio Skills

**Private preview · v0.1.1**

Fifteen portable skills for academic and corporate R&D. Start from a research question, follow the evidence through analysis and review, and produce a document, decision or implementation. The skills also work individually.

[Components and how they work](docs/ARCHITECTURE.md) · [Source index](docs/SOURCES.md) · [AGENTS.md](AGENTS.md) · [Installation manual](docs/INSTALLATION.md) · [All 15 skills](docs/SKILLS.md) · [Examples](docs/WORKFLOWS.md) · [Test results](docs/BENCHMARKS.md)

## How a request becomes a result

OpenCode uses your request and the skill descriptions to select a workflow. The optional routing helper suggests matching IDs. **Plan** outlines the method and checks. **Build** uses permitted tools to carry them out. Verify activation in the skill tool history.

For a literature review, discovery finds reports, document intake records what could be read, and review reconciles PRISMA counts. Bibliometric analysis can then map collaborations and trends in a curated corpus. [Follow the flow diagram and see the seven Python helpers](docs/ARCHITECTURE.md), or [look up a skill and its design sources](docs/SKILLS.md).

## Start in OpenCode

From a checkout with Python 3.11 or later run

```sh
python tools/install.py validate
python tools/install.py install
python tools/install.py check
```

For automatic selection in both Plan and Build review [the root routing rules](AGENTS.md) and [the optional OpenCode helper](integrations/opencode/research-studio.js). On a fresh OpenCode v2 setup run `python tools/install.py routing` and `python tools/install.py check-routing`. For an existing installation follow [the upgrade steps](docs/INSTALLATION.md) to preserve your own guidance. Reload OpenCode and begin a new session. The installer preserves unrelated skills and refuses to overwrite a changed group. The [manual](docs/INSTALLATION.md) also covers Claude, ChatGPT, Codex, VS Code, Gemini CLI, Antigravity and Cursor-compatible clients.

**Try Plan**

> Plan a literature search for cooling from urban ponds in India since 2020. I need peer-reviewed evidence, a separate Scopus check, conflicting studies and a repeatable update process.

**Try Build**

> Run the permitted searches in the background. Track each query and accessible result page. Keep abstract-only findings separate. Show missing evidence and verify every DOI used in the synthesis.

You can ask in natural language. The model may miss a skill, so inspect the skill event or request its ID directly on critical tasks.

## Coverage

| Work | Capabilities |
|---|---|
| Research and review | Protocols, literature discovery, search updates, duplicate review, page and visual checks, critical appraisal, systematic reviews, scientific writing |
| Data and geography | Excel, statistics, Python, R, MATLAB, graphs, GIS filters, remote sensing, spatial SQL, GeoAI and maps |
| Communication | DOCX, PPTX, Canva handoffs, editable draw.io diagrams, technical documentation, accessible charts and web design |
| Engineering | Full-stack development, multi-source debugging, code review, parallel computing, MCP tools, IoT and AI training through deployment |
| Decisions | Product and market research, risk, uncertainty, sensitivity analysis and investment choices |

## Bibliometrics and trends

Run [the bibliometric workflow](skills/literature-review/references/bibliometrics.md) on screened records to map keyword co-occurrence, co-authors, institutions, cross-country collaboration, co-citations, bibliographic coupling and study locations. Count full and fractional contributions and inspect year-by-year trends. See [the worked PRISMA example](docs/WORKFLOWS.md) and [code manual](docs/CODE.md).

## What runs locally

The package supplies instructions, optional Python utilities and synthetic test examples. OpenCode provides the model and host tools. Background literature discovery uses public HTML search pages and no literature APIs. Google Scholar is off unless the user explicitly asks for it. The [search protocol](skills/research-discovery/references/search.md) covers sources, pagination, updates and direct evidence. There is no built-in access to Scholar, paywalls or Scopus. The local tools check ledger consistency, file coverage and sampled satellite pixels. They cannot establish that a scientific claim is true. Review direct evidence before relying on conclusions.

## Documentation

- [Installation, update, rollback and removal](docs/INSTALLATION.md) and [platform compatibility](docs/COMPATIBILITY.md)
- [Architecture and handoffs](docs/ARCHITECTURE.md), [catalog](docs/SKILLS.md) and [worked workflows](docs/WORKFLOWS.md)
- [Code manual and file formats](docs/CODE.md), [test procedures](docs/TESTING.md) and [benchmark results](docs/BENCHMARKS.md)
- [How 19 responsibilities became 15 skills](docs/MERGE-METHODOLOGY.md), [source credits](docs/SOURCES.md) and [third-party notices](THIRD-PARTY-NOTICES.md)
- [Release history](CHANGELOG.md) and [maintenance](CONTRIBUTING.md)

This repository is private. Keep unpublished material, raw model traces, project data and credentials outside Git.
