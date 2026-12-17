# Worked workflows

Each example starts with a normal user request. The selected host may need the explicit skill ID if it skips a stage.

## A literature review and a grant proposal

> Find research gaps in cooling from ponds, wetlands and lakes in peri-urban South Asia. Prioritize India. Screen peer-reviewed studies published in 2018 or 2020–2026. Check Scopus separately. Prepare a review and a proposal from the evidence.

1. **Plan** defines the review type and criteria, analyses and deliverables. Separate skin temperature, air temperature and human thermal comfort. Distinguish wetland-specific evidence from wider urban land-cover studies.
2. **Discover** terms and sources using the [search protocol](../skills/research-discovery/references/search.md). Start without URLs. Log exact queries, result pages, inclusion dates and access limits. If Google Scholar is blocked, record that and try permitted publisher and repository searches. Keep reports and news in a separate context set. Follow citations in both directions.
3. **Refresh** the [local ledger](CODE.md) with repeat searches. Check new records, alternate reports, corrections and changes in dates. Publisher metadata can establish a title without establishing a study's findings.
4. **Inspect** HTML or the legally accessible full PDF. Verify figures, legends, tables, units, samples and supplements. Mark unread pages and unavailable data. Abstract-only evidence stays labeled. Use a local retrieval index only when useful and verify every critical passage at its source.
5. **Synthesize** using study IDs, flow counts, appraisal and incompatible-outcome strata. A missing full text remains visible in the flow. Critique whether comparisons identify a cooling effect. Give alternate explanations and specific gaps.
6. **Deliver** a review with an evidence table and a separate proposal that tests a gap. Chart only real values. For maps record coordinates, scale, source and confidence. Verify DOCX pagination, references, figure captions and unresolved checks.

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
