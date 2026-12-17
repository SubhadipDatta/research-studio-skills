# How the parts work together

Each skill is a self-contained folder. Its SKILL.md header names the task and advertises a short description. A host can list descriptions before loading the full body. The body describes the method, output and optional next skills. Supporting files use relative paths. Only three skills have executable helpers. All helpers run locally and none make network requests.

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

The optional OpenCode [routing guidance](../integrations/opencode/AGENTS.md) requests a relevant skill before substantive work. It does not register commands, bypass a permission prompt, grant browser or file access, change models, or automatically switch agents. The host and model control selection and execution. A normal answer with no skill tool event is not a verified activation.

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
