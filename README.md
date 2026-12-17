# Research Studio Skills

**Private preview · v0.1.0**

Fifteen portable skills for academic and corporate R&D. Start from a research question, follow the evidence through analysis and review, and produce a document, decision or implementation. The skills also work individually.

[Installation manual](docs/INSTALLATION.md) · [All 15 skills](docs/SKILLS.md) · [Examples](docs/WORKFLOWS.md) · [Test results](docs/BENCHMARKS.md)

## Start in OpenCode

From a checkout with Python 3.11 or later run

```sh
python tools/install.py validate
python tools/install.py install
python tools/install.py check
```

For stronger automatic selection review the [optional routing guide](integrations/opencode/AGENTS.md) and follow [the installation steps](docs/INSTALLATION.md). Reload OpenCode and begin a new session. The installer preserves unrelated skills and refuses to overwrite a changed group. The [manual](docs/INSTALLATION.md) also covers Claude, ChatGPT, Codex, VS Code, Gemini CLI, Antigravity and Cursor-compatible clients.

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

## What runs locally

The package supplies instructions, optional Python utilities and synthetic test examples. OpenCode provides the model and host tools. Background literature discovery uses permitted searches and public pages. There is no built-in access to Scholar, paywalls or Scopus. The local tools check ledger consistency, file coverage and sampled satellite pixels. They cannot establish that a scientific claim is true. Review direct evidence before relying on conclusions.

## Documentation

- [Installation, update, rollback and removal](docs/INSTALLATION.md) and [platform compatibility](docs/COMPATIBILITY.md)
- [Architecture and handoffs](docs/ARCHITECTURE.md), [catalog](docs/SKILLS.md) and [worked workflows](docs/WORKFLOWS.md)
- [Code manual and file formats](docs/CODE.md), [test procedures](docs/TESTING.md) and [benchmark results](docs/BENCHMARKS.md)
- [How 19 responsibilities became 15 skills](docs/MERGE-METHODOLOGY.md), [source credits](docs/SOURCES.md) and [third-party notices](THIRD-PARTY-NOTICES.md)
- [Release history](CHANGELOG.md) and [maintenance](CONTRIBUTING.md)

This repository is private. Keep unpublished material, raw model traces, project data and credentials outside Git.
