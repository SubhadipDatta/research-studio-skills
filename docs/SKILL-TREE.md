# Research Studio skill tree

Start with the outcome you want. Each leaf below is one installed skill. The five branches match [AGENTS.md](../AGENTS.md). They organize the guide only. All 25 folders are siblings inside the installed Research Studio group, so a task can cross branches without loading a whole category.

```text
Research Studio
├── Research, evidence and writing
│   ├── ethics-human-rights        Rights, permissions, harms and remedies
│   ├── research-planning          Question, comparison and protocol
│   ├── research-discovery         Queries, records and eligibility evidence
│   ├── document-intelligence      Page, figure and table coverage
│   ├── literature-review          Synthesis, PRISMA and bibliometrics
│   ├── scientific-review          Claim checks and counterevidence
│   └── research-writing           Manuscript, proposal or brief
├── Data, engineering and verification
│   ├── data-analysis              Estimates, statistical tests and uncertainty
│   ├── geospatial-intelligence    Spatial data, remote sensing and maps
│   ├── software-engineering       Code, debugging and developer documentation
│   ├── code-review                Independent audit and regression checks
│   ├── iot-engineering            Sensors, calibration and telemetry
│   └── ai-ml-engineering          Training, fine-tuning, RAG and deployment
├── Design and production
│   ├── design-visualization       Layout, identity, posters and static graphics
│   ├── documentary-production     Filming, edit, narration and captions
│   └── animation-motion           2D, 3D, motion graphics and composites
├── Industry and decisions
│   ├── market-research            Demand, customers and alternatives
│   └── decision-analysis          Costs, risks and decision thresholds
└── Mathematics, science and the humanities
    ├── mathematical-methods        Functions, proofs, trigonometry and calculus
    ├── physics-modeling            Mechanics, fields, quanta and relativity
    ├── astronomy-dynamics          Planetary orbits and interstellar motion
    ├── classical-engineering       Loads, circuits, fluids and controls
    ├── quantum-computing           Circuit design and simulator checks
    ├── bioinformatics-genomics     Published cohort and annotation audits
    └── humanities-research         Close reading and historical evidence
```

## How the skills connect

In this example, a team studies pond cooling and prepares a policy brief and a narrated film. The arrows name the material passed between steps. Follow only the paths the project needs.

```mermaid
flowchart TD
    E["Ethics and human rights"] -.->|Consent and permitted use| P
    E -.->|Release review| R
    P["Research planning"] -->|Question and criteria| S["Research discovery"]
    S -->|Unique records and access status| I["Document intelligence"]
    I -->|Extracts and unread sections| L["Literature review"]
    L -->|Synthesis and disagreements| R["Scientific review"]
    G["Geospatial intelligence"] -->|Sites, scale and units| A["Data analysis"]
    A -->|Estimates and uncertainty| R
    R -->|Supported claims and limits| W["Research writing"]
    W -->|Brief and captions| D["Design and visualization"]
    W -->|Script with sources| F["Documentary production"]
    A -->|Checked series and missing values| M["Animation and motion"]
    D -->|Style frames| M
    M -->|Timed clips and labels| F
```

## Where each responsibility ends

| Start here | This skill owns | When to involve another skill |
|---|---|---|
| [Ethics and human rights](../skills/ethics-human-rights/SKILL.md) | Review a concrete risk at any stage. | Pass permitted uses, unresolved risks and review triggers to the affected workflow. |
| [Research planning](../skills/research-planning/SKILL.md) | Define the population, sampling and comparison. | Send eligibility criteria to discovery when retrieval begins. |
| [Research discovery](../skills/research-discovery/SKILL.md) | Search, log coverage, deduplicate and record evidence for filters. | Send accessible files to intake. Keep unverified papers separate from eligible ones. |
| [Document intelligence](../skills/document-intelligence/SKILL.md) | Locate text, tables and images. Mark unread content. | Pass extracts and page locators to review. A readable page alone cannot establish validity. |
| [Literature review](../skills/literature-review/SKILL.md) | Screen and synthesize a corpus, reconcile counts and map collaboration. | Send contested conclusions to scientific review. Send study coordinates to geospatial analysis. |
| [Scientific review](../skills/scientific-review/SKILL.md) | Assess bias, causal logic and competing explanations. | Return unsupported claims for more evidence or send bounded claims to writing. |
| [Research writing](../skills/research-writing/SKILL.md) | Write for the journal, funder or decision maker. | Request discovery for missing sources and design for visual presentation. |
| [Data analysis](../skills/data-analysis/SKILL.md) | Check data, estimate effects and report uncertainty. | Pass tested series and valid ranges to visualization or animation. |
| [Geospatial intelligence](../skills/geospatial-intelligence/SKILL.md) | Filter and join spatial layers, process imagery and validate map scale. | Send comparable measurements to data analysis. Keep study sites distinct from author affiliations. |
| [Software engineering](../skills/software-engineering/SKILL.md) | Build, debug, test and document code, web apps and integrations. | Hand the change and reproduction case to code review. |
| [Code review](../skills/code-review/SKILL.md) | Find regressions and assess test evidence. | Return a failing case to implementation. Use scientific review for the assumptions behind a formula. |
| [IoT engineering](../skills/iot-engineering/SKILL.md) | Define device behavior, calibration and telemetry checks. | Send quality flags and observations to analysis. Separate simulation from device measurements. |
| [AI and ML engineering](../skills/ai-ml-engineering/SKILL.md) | Train, evaluate and deploy a model or retrieval system. | Send service integration to software engineering. Verify retrieved evidence against original records. |
| [Design and visualization](../skills/design-visualization/SKILL.md) | Set visual hierarchy, identity, accessible layout and static assets. | Pass layered artwork to animation when timing matters. |
| [Documentary production](../skills/documentary-production/SKILL.md) | Own the treatment, footage, consent, narration, timeline and final checks. | Ask animation for moving sequences. Request scientific review when narration makes a disputed claim. |
| [Animation and motion](../skills/animation-motion/SKILL.md) | Storyboard and render timed graphics, meshes or scenes. | Return timed clips and source labels to the editor. A rendered simulation cannot establish measured behavior. |
| [Market research](../skills/market-research/SKILL.md) | Check customer needs, market evidence and competing products. | Pass ranges and confidence to decision analysis. |
| [Decision analysis](../skills/decision-analysis/SKILL.md) | Compare options under different costs and assumptions. | Return pivotal unknowns to market research or planning for a new test. |
| [Mathematical methods](../skills/mathematical-methods/SKILL.md) | Functions, proofs, trigonometry and calculus. | For physical interpretation pass the checked equations to physics modeling. |
| [Advanced physics](../skills/physics-modeling/SKILL.md) | Mechanics, fields, quanta and relativity. | For trajectories pass force laws to astronomy. For gates use quantum computing. |
| [Astronomy and orbital dynamics](../skills/astronomy-dynamics/SKILL.md) | Planetary orbits and interstellar motion. | Pass time-stamped states and model limits to animation. |
| [Classical engineering](../skills/classical-engineering/SKILL.md) | Loads, circuits, fluids and controls. | Send instruments and data acquisition to IoT engineering. |
| [Quantum computing](../skills/quantum-computing/SKILL.md) | Circuit design and simulator checks. | Pass measurement uncertainty to data analysis. |
| [Bioinformatics and genomics](../skills/bioinformatics-genomics/SKILL.md) | Published cohort and annotation audits. | Send summary-level statistical claims to data analysis and scientific review. |
| [Literature and history](../skills/humanities-research/SKILL.md) | Close reading and historical evidence. | Use research discovery for missing sources and writing for the final essay. |

## How selection works in practice

A request for a poster can stop at design. A request for a film with a moving temperature chart usually needs documentary production and animation. If the temperature series still needs cleaning, involve data analysis first. A sensor-product pilot might instead go from IoT engineering through software engineering and code review, then combine field evidence with market research for a decision.

The host reads the available descriptions and instructions. The optional OpenCode integration suggests up to three IDs per matching request. The model chooses what to load and the host enforces permissions. Arrows describe dependencies between outputs. No automatic transfer, background execution or approval follows from an arrow. Inspect completed tool calls, then check the actual artifacts.

[Skill catalog and sources](SKILLS.md) · [Selection rules](../AGENTS.md) · [Runtime components](ARCHITECTURE.md) · [Media example](MEDIA.md)
