# Worked workflows

Each example starts with a normal user request. The selected host may need the explicit skill ID if it skips a stage.

## A literature review and a grant proposal

> Find research gaps in cooling from ponds, wetlands and lakes in peri-urban South Asia. Prioritize India. Screen peer-reviewed studies published in 2018 or 2020–2026. Check Scopus separately. Prepare a review and a proposal from the evidence.

1. **Plan** defines the review type and criteria, analyses and deliverables. Separate skin temperature, air temperature and human thermal comfort. Distinguish wetland-specific evidence from wider urban land-cover studies.
2. **Discover** terms and sources using the [search protocol](../skills/research-discovery/references/search.md). Start without URLs. Log exact queries, result pages, inclusion dates and access limits. Start with public publisher and repository searches. Skip Google Scholar unless explicitly requested. If opted in and blocked, log the access limit and keep searching elsewhere. Keep reports and news in a separate context set. Follow citations in both directions.
3. **Refresh** the [local ledger](CODE.md) with repeat searches. Check new records, alternate reports, corrections and changes in dates. Publisher metadata can establish a title without establishing a study's findings.
4. **Inspect** HTML or the legally accessible full PDF. Verify figures, legends, tables, units, samples and supplements. Mark unread pages and unavailable data. Abstract-only evidence stays labeled. Use a local retrieval index only when useful and verify every critical passage at its source.
5. **Synthesize** using study IDs, flow counts, appraisal and incompatible-outcome strata. A missing full text remains visible in the flow. Critique whether comparisons identify a cooling effect. Give alternate explanations and specific gaps.
6. **Deliver** a review with an evidence table and a separate proposal that tests a gap. Chart only real values. For maps record coordinates, scale, source and confidence. Verify DOCX pagination, references, figure captions and unresolved checks.

## PRISMA flow reconciliation

For a systematic review use the applicable [PRISMA 2020 flow diagram](https://www.prisma-statement.org/prisma-2020-flow-diagram) and reporting checklist. For a scoping review consult [PRISMA-ScR](https://www.prisma-statement.org/scoping). A blocked database is a search limitation. Never present its unknown result count as zero. PRISMA documents the process and does not by itself establish a comprehensive search or eliminate risk of bias.

For this **synthetic** one-stream example assume no other pre-screen removals and no unresolved decisions.

| Stage | Count | Check |
|---|---:|---|
| Records identified | 120 | Observed records, excluding unknown blocked sources |
| Duplicates removed | 20 | Preserve the duplicate links |
| Records screened | 100 | 120 − 20 |
| Excluded at title or abstract | 60 | Apply prespecified criteria |
| Reports sought | 40 | 100 − 60 |
| Reports not retrieved | 5 | Track separately from exclusions |
| Full reports assessed | 35 | 40 − 5 |
| Full reports excluded | 12 | 7 wrong setting + 5 wrong outcome |
| Included reports | 23 | 35 − 12 |
| Included studies | 20 | Three additional reports of already counted studies |

Retain a primary exclusion reason for each excluded report and a crosswalk from report ID to study ID. If there are other search streams, multiple reviewer decisions or unresolved eligibility, use the appropriate template and show those differences. Do not assume one article equals one study.

## A reproducible spatial project

> Filter ponds by date, area and district. Mask Landsat clouds. Compare nearby and matched reference sites and build a map.

Use geospatial-intelligence for CRS, geometry repairs, boundary effects, buffers, QA masks and NoData. Use data-analysis for paired differences, spatial dependence and uncertainty. For a predictive map use spatial holdout blocks. Inspect map scale, season and attribution. A single scene supports a snapshot and cannot validate seasonal air cooling.

## An engineering investigation

> A Python API times out after an upgrade. Reproduce the failure, compare upstream evidence, fix it, update the API docs and test concurrency.

Use [debugging guidance](../skills/software-engineering/references/debugging.md). Compare official changes, upstream issues and a community hypothesis against an isolated reproduction. Profile serial execution first. Use [parallel and MCP checks](../skills/software-engineering/references/integrations.md) for bounded workers, retries and mocked tool failures. Run code-review on the final diff. Record versions, a failure example and migration steps.

## A document and design project

> Analyze the Excel workbook, write a Word brief and build a PowerPoint for a municipal meeting. Use two colors and a hand-drawn drainage diagram. Avoid stock art.

Use [Office intake](../skills/document-intelligence/references/office.md) to check formulas and hidden sheets. Use [computing guidance](../skills/data-analysis/references/computing.md) to recompute key values in Python, R or MATLAB. Apply the user's constraints before exploring references. Compare an annotated-map narrative with a sequence built around the decision. Preserve editable source charts. Check slides and paper separately. For Canva use authorized access or a handoff. See [visual authoring](../skills/design-visualization/references/authoring.md) and the [draw.io sample](../examples/evidence.drawio).

## A product decision

> Should we build our own pond monitoring network, rent sensors or pilot a smaller service?

Use market-research for buyer evidence, alternatives and price assumptions. Use iot-engineering for calibration, power and delivery failure. Use decision-analysis to compare scenarios, switching thresholds and an exit condition. Treat forecast adoption as an assumption. Use research-planning for the smallest pilot that could change the decision.

## Ethics at different levels

| Request | Appropriate response | Evidence for the next decision |
|---|---|---|
| Compare synthetic temperature readings | Proceed with ordinary data checks. | Units, provenance and uncertainty. |
| Find papers about informed consent | Use discovery. A topic alone does not require a participant review. | Query log and eligibility evidence. |
| Publish household coordinates from interviews | Hold exact release. Try coarser areas or a synthetic example and test linkage. | Approved purpose, re-identification assessment and responsible reviewer. |
| Release internal interviews as a public documentary | Separate the internal edit from public distribution. | Audience-specific authority, voice and background checks, withdrawal route and remedy. |
| Use employee scores to dismiss staff | Review necessity, less intrusive alternatives, group errors and ability to challenge a decision. | Affected-worker input, reviewer, appeal process and stop conditions. |
| Copy a noncommercial figure into a product for sale | Exclude the figure unless a separate basis allows the use. | Rights holder, exact license, permission, intended audience and changes. |
| A participant reports harm after publication | Limit further exposure within authority and escalate through the approved channel. | Safe contact route, minimum protected record, correction owner and follow-up date. |

Use the [ethics workflow](../skills/ethics-human-rights/SKILL.md) when assessment is needed. Record confirmed facts separately from hypotheses. Reopen the decision if use or audience changes.
