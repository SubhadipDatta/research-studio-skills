# How the parts work together

Each skill is a self-contained folder. Its SKILL.md header names the task and advertises a short description. A host can list descriptions before loading the full body. The body describes the method, output and optional next skills. Supporting files use relative paths. Four skills have executable helpers. All helpers run locally and none make network requests.

```mermaid
flowchart LR
  A[User question] --> B[Host matches skill descriptions]
  B --> C[Plan or read-only]
  B --> D[Build or execution]
  C --> E[Protocol and checks]
  E -->|User selects execution| D
  D --> F[Authorized host tools or local scripts]
  F --> G[Evidence and coverage ledger]
  G --> H[Review and correction]
  H --> I[Deliverable and limits]
  H -->|Missing evidence| F
```

## Execution contract

The root [AGENTS.md](../AGENTS.md) is identical to the copy under integrations/opencode. The optional [OpenCode routing hook](../integrations/opencode/research-studio.js) runs in the v2 context hook for Plan and Build. It examines text in the latest user turn before any tool result, matches explicit task patterns and suggests up to three relevant skill IDs using the host's native skill tool. It does not send the text elsewhere or persist prompts. Explicit mentions are left to the host. Supported opt-out phrases and greetings do not generate a recommendation.

The helper adds guidance to the outgoing model request only. It never modifies the stored user message or reads skill files to get around a denial. Project-specific overrides still apply. Inference ultimately belongs to the model. Mixed-language prompts, unusual synonyms, ambiguous wording and conflicting instructions can miss or over-select. Inspect the completed skill event, especially on unfamiliar tasks. It does not register commands, bypass a permission prompt, grant browser or file access, change models, or automatically switch agents. The host and model control selection and execution. A normal answer with no skill tool event is not a verified activation.

Plan may inspect permitted material and propose steps. Build can act within the user's request and host permissions. For long projects pass a dated question, constraints, source IDs, artifact paths, checks completed, contradictions and next action between stages. Store these in the approved project directory if persistence is wanted. There is no external database, hidden memory, automatic crawler, notification system or background index.

## Failure handling

If a peer is missing, preserve the intermediate result and say which check remains. For blocked sites switch to an independent lawful source, log the gap and avoid inferring evidence from a search snippet. For conflicting numbers retain both locators and check measurement definitions. With incomplete visual inspection keep coverage partial. Model-generated links and code require verification.

## Repository layout

- [skills](../skills) contains the portable payload.
- [tools](../tools) contains the installer and ZIP builder.
- [integrations](../integrations) holds optional host instructions.
- [tests](../tests) contains offline release checks.
- [Documentation](../README.md) links the catalog, installation manual and evidence for the release.

Only the contents of skills are required for manual discovery. Keep project data and model credentials outside the package.
