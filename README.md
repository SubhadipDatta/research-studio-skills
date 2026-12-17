# Research Studio Skills

**Public beta · v0.4.0-beta.1 · [MIT](LICENSE)**

**Research Studio helps academic and industry teams keep track of what supports a result, how it was produced and where it can safely be used.** Its 25 portable skills guide an AI assistant through the parts of a project you need, from finding papers to testing code, assessing an investment or making a short research film.

[Install](docs/INSTALLATION.md) · [See the skill tree and handoffs](docs/SKILL-TREE.md) · [Explore all 25 skills](docs/SKILLS.md) · [See worked examples](docs/WORKFLOWS.md) · [Read the test results](docs/BENCHMARKS.md)

## In this beta

- **[Ethics and human rights](skills/ethics-human-rights/SKILL.md)** connects all 25 workflows. A researcher can draft a documentary storyboard while holding public release of interviews recorded for internal use. A mapping team can test aggregate areas while withholding household locations. The assistant identifies the affected action, evidence needed to proceed, a safer alternative and a route to remedy.
- **[Attribution and reuse](docs/ATTRIBUTION.md)** travel with each skill. Open its LICENSE and references/credits.md to distinguish original MIT work from design inputs, excluded candidates and separately licensed resources. [Inspect the 70-file register](docs/source-register.csv). Research Studio was developed with AI assistance.
- [Mathematics and the sciences](docs/SCIENCE.md) cover precalculus through differential equations, physics, astronomy, planetary and interstellar motion, classical engineering, quantum circuits and published genomics summaries. The statistics workflow now covers hierarchical models, survival analysis and Bayesian checks.
- [Literature and history](skills/humanities-research/SKILL.md) covers close reading, archival sources and competing historical explanations.
- [Faster article lookup](docs/SEARCH.md) uses a permission-checked OpenCode tool to search selected public HTML pages and return compact article records. It does not call literature APIs. A targeted lookup cannot establish exhaustive coverage.

**Compatibility**. The 25 folders follow the portable Agent Skills structure. OpenCode on Windows was tested with NVIDIA Qwen. Other hosts have different installation and execution rules. Check [which features travel](docs/COMPATIBILITY.md) before enabling automation.

## Why Research Studio exists

Consider a request for the five newest peer-reviewed WRF papers indexed in Scopus. A search can return dozens of links, including author pages, duplicate versions and journals that mention indexing. Which five papers actually qualify? Which sources failed? Could a colleague repeat the search next month and identify what changed?

Research Studio gives the assistant a method for answering those questions. It asks for a record of the searches, a decision for each paper and separate evidence for each requirement. If only three papers qualify, the reader should see **three verified papers and the reasons the others are pending**. [Try that case with synthetic records](docs/CODE.md#date-ranking-for-recent-publications).

The same problem appears later in a project. A statistic loses its units on a slide. A map of author affiliations is mistaken for study locations. A film shows a simulation without explaining what was measured. The skills carry the relevant evidence and limits into each new output so a reviewer can check it.

## Why these 25 skills belong together

Each skill owns a different decision or deliverable. Work that shares the same inputs and checks stays together. Steps that benefit from a second look, such as writing code and reviewing it, stay separate. You can use a single workflow or combine several. [Read the grouping rationale](docs/MERGE-METHODOLOGY.md).

| Where work can go wrong | Skills to use | What you can check or reuse |
|---|---|---|
| A broad question leads to an inconsistent search | Research planning and research discovery | A defined question, inclusion criteria, dated search log and update history |
| An unread table or duplicate paper changes the conclusion | Document intelligence and literature review | Page and table coverage, screening decisions, PRISMA counts and a curated evidence set |
| A plausible conclusion goes beyond the evidence | Scientific review and research writing | Counterevidence, limits on causal claims and a draft with source locations |
| A map or estimate hides missing data, units or scale | Data analysis and geospatial intelligence | Explicit transformations, uncertainty, spatial filters and checks on remote sensing products |
| A prototype works once but fails in a new environment | Software engineering, code review, IoT engineering and AI/ML engineering | Reproduction steps, regression tests, sensor checks and model evaluation criteria |
| A business recommendation depends on an optimistic assumption | Market research and decision analysis | Competitor evidence, cost assumptions and the point at which the recommendation changes |
| A visual or film loses its connection to the underlying observations | Design and visualization, documentary production, and animation and motion graphics | Editable artwork, shot and consent records, timed narration, source labels and review cuts |
| A correct-looking calculation uses the wrong domain, frame or force model | Mathematical methods, physics modeling, astronomy and classical engineering | Domain restrictions, units, reference epochs, conservation laws and independent calculations |
| Two measurement methods are confused or observations are counted twice | Quantum computing, bioinformatics and genomics, and advanced statistical inference | Basis conventions, controls, independent samples and model diagnostics |
| A later reprint appears to corroborate an earlier account | Literature and history | Edition, chronology, source dependence and competing interpretations |

## Example project · Do urban ponds cool surrounding streets?

1. **Define the comparison.** Decide whether the question concerns satellite-derived surface temperature or air temperature measured at street level. Plan separate analyses for each.
2. **Find and inspect the evidence.** Search independent sources, record blocked pages, remove duplicates and mark papers where only the abstract was available. Link extracted values to the original page, figure or table.
3. **Analyze and challenge the result.** Map the actual study sites. Check weather, season, vegetation and distance from water as alternative explanations. Report conflicts and uncertainty in the review.
4. **Communicate the finding.** Turn the checked evidence into a planning brief, poster or narrated film. Link each factual statement to a source. Mark missing observations in the animation and distinguish field footage from reconstruction.

[Follow the review example](docs/WORKFLOWS.md) · [Make an eight-second synthetic film](docs/MEDIA.md) · [See the components and nine local Python helpers](docs/ARCHITECTURE.md)

## How it works

Describe the outcome in everyday language. OpenCode uses the skill descriptions and [AGENTS.md](AGENTS.md) to select a workflow. The optional integration suggests relevant skills. **Plan** outlines the method and checks. **Build** uses permitted tools and verifies the result. A completed skill call shows which instructions the assistant actually loaded.

The skills guide the model. They cannot guarantee a complete search, grant database access or replace expert review. [See the evidence behind each workflow](docs/SOURCES.md) and [the measured limitations](docs/BENCHMARKS.md).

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

## Bibliometrics and trends

Run [the bibliometric workflow](skills/literature-review/references/bibliometrics.md) on screened records to map keyword co-occurrence, co-authors, institutions, cross-country collaboration, co-citations, bibliographic coupling and study locations. Count full and fractional contributions and inspect year-by-year trends. See [the worked PRISMA example](docs/WORKFLOWS.md) and [code manual](docs/CODE.md).

## What runs locally

The package supplies instructions, optional Python utilities and synthetic test examples. OpenCode provides the model and host tools. Background literature discovery uses public HTML search pages and no literature APIs. Google Scholar is off unless the user explicitly asks for it. The [search protocol](skills/research-discovery/references/search.md) covers sources, pagination, updates and direct evidence. There is no built-in access to Scholar, paywalls or Scopus. The local tools check ledger consistency, file coverage and sampled satellite pixels. They cannot establish that a scientific claim is true. Review direct evidence before relying on conclusions.

## Documentation

- [Installation, update, rollback and removal](docs/INSTALLATION.md) and [platform compatibility](docs/COMPATIBILITY.md)
- [Architecture and handoffs](docs/ARCHITECTURE.md), [catalog](docs/SKILLS.md) and [worked workflows](docs/WORKFLOWS.md)
- [Code manual and file formats](docs/CODE.md), [test procedures](docs/TESTING.md) and [benchmark results](docs/BENCHMARKS.md)
- [How the workflows were grouped](docs/MERGE-METHODOLOGY.md), [source credits](docs/SOURCES.md) and [third-party notices](THIRD-PARTY-NOTICES.md)
- [Release history](CHANGELOG.md) and [maintenance](CONTRIBUTING.md)

## Before sharing results

Credit the people and methods behind a result, including sources of paraphrased ideas. Confirm a separate basis for reusing text, data, code, figures or recordings. Check affected people, publication scope and conflicts at every handoff. An assistant cannot grant consent, issue ethics clearance or certify compliance. See [worked decisions](docs/WORKFLOWS.md#ethics-at-different-levels) and [the release review](docs/ATTRIBUTION.md#required-release-review).

## Beta feedback and terms

To report a problem, include your host and version, Plan or Build mode, a small synthetic example, the expected skill and the observed result. Remove personal paths, credentials, private research and raw model traces before posting. See [contribution guidance](CONTRIBUTING.md) and [usage and third-party notices](THIRD-PARTY-NOTICES.md).
