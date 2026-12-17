# Components and how they work

Research Studio Skills v0.1.1 combines [15 task workflows](SKILLS.md) with seven local Python helpers in four of the workflows. OpenCode supplies the model, conversation, permissions and available tools. You can start with a question. You do not need to name a skill or provide a starting URL.

[See all 15 skills and their sources](SKILLS.md) · [Follow an example](WORKFLOWS.md) · [Read the code manual](CODE.md) · [Check test results](BENCHMARKS.md)

## What happens after you ask

```mermaid
flowchart TD
  Q["Your question and constraints"] --> A["OpenCode in Plan or Build"]
  G["AGENTS.md and skill descriptions"] --> S["Model selects relevant skills"]
  A --> S
  R["Optional OpenCode routing helper"] -.-> S
  S --> L["Native skill tool checks permissions and loads SKILL.md"]
  L --> P["Plan: scope, methods and checks"]
  L --> B["Build: authorized execution"]
  P -->|You select Build| B
  B --> W["Host tools for web pages, files and code"]
  B --> H["Optional local Python helpers"]
  W --> V["Check evidence, calculations and coverage"]
  H --> V
  V -->|Missing evidence| B
  V --> D["Deliverables, sources and unresolved issues"]
```

| Component | Responsibility | Where to look |
|---|---|---|
| Host and model | Interpret intent, enforce access, call tools and produce the answer. The host determines which tools are available. | [Compatibility](COMPATIBILITY.md) |
| Selection rules | Map an outcome to a first skill, sequence multi-stage tasks and recognize user exclusions. | [Root AGENTS.md](../AGENTS.md) |
| Optional OpenCode integration | Suggest up to three matching IDs from the current user message. It adds guidance to the model request and leaves tool execution to the host. | [Routing code](../integrations/opencode/research-studio.js) |
| Portable skills | Give each task its method, inputs, output, checks and handoffs. A skill can work alone. | [Catalog and source links](SKILLS.md) |
| Local helpers | Perform specific, reproducible transformations on local data with no network calls. | [Inputs, commands and errors](CODE.md) |
| Installer and tests | Validate the package, check installed hashes, export individual ZIPs and test routing separately from scientific output. | [Installer](../tools/install.py), [test procedure](TESTING.md) and [results](BENCHMARKS.md) |

### How to confirm activation

Look for a completed **skill** tool call with the intended ID in OpenCode. A recommendation alone does not prove activation. If it was missed, ask explicitly, for example `Use research-discovery to plan this search.` If the host denies access, report the missing step and stay within the permission boundary.

The [global guide](../integrations/opencode/AGENTS.md) mirrors the root file. The installer checks that the two copies match. The optional hook recognizes English task patterns in the first 12,000 characters of the latest user text in Plan and Build. The hook skips recognized opt-outs, explicit skill mentions and other agents. It leaves stored messages, permissions and provider settings unchanged. Other clients use their own selection mechanisms. See [installation and rollback](INSTALLATION.md).

## Follow a research question through the system

> Find peer-reviewed evidence on urban pond cooling since 2020. Separate surface and air temperature, map collaboration and study sites, then propose a field study.

This is an example of how the work can proceed across several turns. The model can load the next skill as the required input becomes available.

| Stage | Skills involved | What to carry forward |
|---|---|---|
| 1. Define eligibility | [research-planning](../skills/research-planning/SKILL.md) and [research-discovery](../skills/research-discovery/SKILL.md) | Date basis, geography, water-body types, exposure, outcomes and exclusions. Plan can stop here. |
| 2. Find and screen reports | [research-discovery](../skills/research-discovery/SKILL.md) | Exact terms, sources actually searched, result pages, access limits, unique IDs, possible duplicates and proof of publication status. |
| 3. Read the evidence | [document-intelligence](../skills/document-intelligence/SKILL.md) | Report ID, page, figure or table, measurement definition and unread sections. Keep abstract-only evidence labeled. |
| 4. Synthesize and map | [literature-review](../skills/literature-review/SKILL.md) and [geospatial-intelligence](../skills/geospatial-intelligence/SKILL.md) | A PRISMA flow with study and report counts, a screened publication corpus, bibliometric networks and documented study sites. Keep author addresses separate. |
| 5. Challenge the finding | [data-analysis](../skills/data-analysis/SKILL.md) and [scientific-review](../skills/scientific-review/SKILL.md) | Compatible units, uncertainty, competing explanations and unsupported claims. Surface cooling alone cannot establish pedestrian air cooling. |
| 6. Write and communicate | [research-writing](../skills/research-writing/SKILL.md) and [design-visualization](../skills/design-visualization/SKILL.md) | Supported findings, limitations, editable figures and a separate proposal with testable aims. |

Use [PRISMA reporting](WORKFLOWS.md#prisma-flow-reconciliation) to account for how evidence was selected. Use [bibliometrics](../skills/literature-review/references/bibliometrics.md) to describe publication and collaboration patterns. A highly connected author or frequent keyword supplies no estimate of a cooling effect.

## Which parts actually run code?

| Skill | Bundled helper | What it does | What still needs review |
|---|---|---|---|
| Research discovery | [queue.py](../skills/research-discovery/scripts/queue.py) | Builds search-page URLs and a blank query log. | A host search or fetch tool must visit the pages. A planned URL is not an executed search. |
| Research discovery | [ledger.py](../skills/research-discovery/scripts/ledger.py) | Groups repeated DOI observations, tracks updates and flags possible duplicates. | Resolve title conflicts, versions and multiple reports of a study. |
| Research discovery | [screen.py](../skills/research-discovery/scripts/screen.py) | Checks supplied eligibility fields, dates, pagination gaps and repeated pages. | Verify the actual source behind any peer-review or indexing proof. |
| Document intelligence | [inventory.py](../skills/document-intelligence/scripts/inventory.py) | Inventories supported files, text, tables and visual cues. Optional OCR uses local Tesseract. | Inspect pages, images, figures, notes and formula results before claiming full coverage. |
| Literature review | [bibliometrics.py](../skills/literature-review/scripts/bibliometrics.py) | Counts contributions, publication trends, collaboration and citation links. Exports tables and site points. | Curate names, years, references and study locations before analysis. |
| Literature review | [visuals.py](../skills/literature-review/scripts/visuals.py) | The analyzer calls this renderer for network, publication and location previews. | The network layout is schematic. Inspect full edge lists and GIS layers for detail. |
| Geospatial intelligence | [pixels.py](../skills/geospatial-intelligence/scripts/pixels.py) | Checks quality bits and scaling for sampled Landsat 8/9 Collection 2 Level-2 pixels. | Confirm product metadata and validate the wider spatial analysis. |

### What connects the stages?

For a long project keep the question, decisions, source IDs, paths, coverage and open checks in the approved project folder. The agent carries the relevant evidence between stages. There is no automatic database, continuous crawler or persistent retrieval index.

The tools use different input formats. A ledger snapshot contains histories. Resolve duplicates and prepare a flat list of hits before screening. Review the decisions, then create one curated row per included report with the metadata needed for bibliometrics. Passing the entire ledger or screening response directly to the analyzer would be incorrect. Compare [screening hits](../examples/discovery/hits.json) with the [separate mapping fixture](../examples/discovery/reports.json). Both are synthetic examples.

For literature discovery the default is permitted public HTML search and retrieval. Google Scholar is opt-in. Report blocked sources, limits and unavailable full texts. The workflow uses no literature API. It cannot guarantee access to every record, article or database. See [the full search protocol](../skills/research-discovery/references/search.md).

## Other routes through the same skills

- **A failing web app** uses [software-engineering](../skills/software-engineering/SKILL.md) for reproduction, multi-source debugging and the fix, then [code-review](../skills/code-review/SKILL.md) for independent regression checks.
- **A sensor network** uses [iot-engineering](../skills/iot-engineering/SKILL.md) for calibration and telemetry. [data-analysis](../skills/data-analysis/SKILL.md) checks measurements. [ai-ml-engineering](../skills/ai-ml-engineering/SKILL.md) can evaluate a predictive model if requested.
- **A purchase decision** uses [market-research](../skills/market-research/SKILL.md) to establish alternatives and [decision-analysis](../skills/decision-analysis/SKILL.md) to compare cost, constraints and uncertainty.

[Browse every skill and its sources](SKILLS.md) · [Read the design history](MERGE-METHODOLOGY.md) · [Open the central reference index](SOURCES.md)
