# Design history and merging decisions

The design started with 19 proposed responsibilities. Four pairs shared inputs, artifacts and acceptance tests. Combining each pair reduced the number of competing triggers to 15. This is a design consolidation, not a count of imported upstream files.

| Earlier responsibilities | Current owner | Reason |
|---|---|---|
| Project planning + methodology | research-planning | The method determines milestones, approvals and sample needs. |
| Literature and web search | research-discovery | Search and page coverage share a ledger. |
| Document intake | document-intelligence | Source locators stay separate from analysis. |
| Literature synthesis | literature-review | Requires study-level eligibility and overlap checks. |
| Scientific critique | scientific-review | A claim can be reviewed independently of a corpus. |
| Quantitative analysis | data-analysis | Owns estimands, diagnostics and uncertainty. |
| Software engineering + web development | software-engineering | Share contracts, implementation and delivery tests. |
| Code review | code-review | Keeps audit independent of implementation. |
| Design and communication | design-visualization | Visual decisions and accessibility share QA. |
| Spatial analysis + cartography | geospatial-intelligence | A map inherits its data preparation, CRS, imagery QA and uncertainty. |
| Embedded systems | iot-engineering | Hardware and telemetry need distinct fault tests. |
| Writing | research-writing | Turns supported claims into audience-specific outputs. |
| Market intelligence + product discovery | market-research | Customer evidence and competitor data test the same opportunities. |
| Decisions | decision-analysis | Values and thresholds belong to the decision maker. |
| AI and ML | ai-ml-engineering | Deployment and training require separate leakage and drift gates. |

## How a source became a workflow

1. Identify its trigger, input, concrete test, output, dependencies and access assumptions. Record the upstream file in [Sources](SOURCES.md).
2. Group capabilities by the artifact a user needs. Keep different validity checks separate even when they use similar vocabulary.
3. Write new portable instructions. Remove provider-specific commands, hidden credentials, unnecessary dependencies and assumptions about paid access.
4. Put specialized procedures and executable checks beside the owner. Keep a human-readable fallback. Link adjacent work by ID without forcing all skills into context.
5. Test natural requests, overlapping tasks, failures and counterexamples. Split a skill later if the same description repeatedly attracts incompatible requests. Merge further only when the evidence and verification criteria also match.

For example, web discovery and academic search share query refinement and access logging. Study synthesis remains separate because multiple papers can describe one sample. Likewise, remote sensing and map production share spatial provenance, while claims about the effect of cooling require an independent scientific check.

## 0.2.0-beta.1 media decisions

The original 15 workflows remain. Two additional workflows bring the total to 17. Filming, documentary storytelling, interviews, voice-over, sound, captions and editing depend on the same source timecodes and permissions, so one workflow owns the cut. 2D, 3D, motion typography and compositing share a storyboard, frame timing and render checks. They stay separate from editing because an animation can stand alone and needs checks for scales, occlusion and misleading interpolation. Static graphic design extends design-visualization, keeping posters and thumbnails independent of film tools. See [handoffs and examples](MEDIA.md).

## 0.3.0-beta.1 discipline review

[Candidate collections](SOURCES.md#review-of-candidate-collections) supplied ideas for what to evaluate. Selection used the required inputs, unique failure modes, verification method, overlaps with existing workflows, licensing and dependency cost. The outcome was seven new workflows and one expanded statistical guide. See [the decision table](SCIENCE.md).

The HTML collector lives in the existing optional OpenCode integration. It is an execution tool for discovery, so it does not compete with research-discovery for activation. No external collection, API client or MCP server was installed.

## 0.4.0-beta.1 ethics and human rights

The 25th workflow addresses decisions that recur across disciplines. A local check in each workflow handles routine tasks. A separate assessment becomes useful when a change in audience, use, exposure or impact alters the decision. This keeps a literature search on consent separate from an assessment of consent for real interviews. The [ethics references](SOURCES.md#ethics-and-human-rights) distinguish declarations, treaty duties, business guidance, research principles and license terms. No external skill was imported. See [the provenance review](ATTRIBUTION.md).
