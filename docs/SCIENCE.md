# Scientific and humanities workflows

## How to choose

Each workflow has a distinct question and an independent way to challenge its conclusion. [The skill tree](SKILL-TREE.md) shows the handoffs. [The source assessment](SOURCES.md#review-of-candidate-collections) records the external ideas and exclusions.

| Start with | Why this grouping | Check that could expose an error |
|---|---|---|
| [Mathematical methods](../skills/mathematical-methods/SKILL.md) | Precalculus, trigonometry, calculus, linear algebra and numerical analysis share domain and solution checks. | Substitute roots in the original equation. Refine a derivative approximation. |
| [Physics](../skills/physics-modeling/SKILL.md) | Mechanics, electromagnetism, thermal, statistical, relativistic and quantum models share governing laws and limiting cases. | For an unforced damped oscillator, mechanical energy cannot increase when damping is positive. |
| [Astronomy and motion](../skills/astronomy-dynamics/SKILL.md) | Planetary, stellar and interstellar questions require frames, epochs and reference observations. | A transverse velocity cannot determine total velocity without a radial component. |
| [Classical engineering](../skills/classical-engineering/SKILL.md) | Mechanical, structural, electrical, fluids and control problems use boundaries, loads, design cases and acceptance checks. | Check force and moment balance at both supports. Separate equilibrium from strength. |
| [Quantum computing](../skills/quantum-computing/SKILL.md) | Circuits require explicit qubit order, gates, basis conventions and controls beyond quantum mechanics. | Compare a Bell state and an incoherent mixture in X and Z. Do not rotate twice. |
| [Advanced statistics](../skills/data-analysis/references/advanced-statistics.md) | Existing data analysis owns the estimand, data quality and diagnostics. One workflow avoids duplicate triggers. | Compare readings weighted by sample count with sites weighted equally. State the population of interest. |
| [Bioinformatics and genomics](../skills/bioinformatics-genomics/SKILL.md) | Published summary tables need biological units, versioned annotations and privacy safeguards. | Check if many measurements come from the same donors or if batch and condition are inseparable. |
| [Literature and history](../skills/humanities-research/SKILL.md) | Textual interpretation and historical source criticism depend on editions and provenance. Systematic reviews answer a different question. | Treat a reprint as dependent testimony. Compare a passage against a plausible contrary reading. |

## Worked cross-domain requests

**A moving star.** Start with total proper motion 0.10 arcseconds per year and a distance of 10 pc. Astronomy gives a transverse speed near 4.74 km/s. With no radial velocity the space speed is undetermined. Use data analysis to propagate measurement uncertainty before animation shows the estimated motion. Label the epoch, frame and time compression.

**An urban flood study.** Discovery finds articles. Intake records which maps, tables and methods were inspected. Classical engineering examines drainage assumptions. Geospatial intelligence checks projections and catchment definitions. Data analysis tests validation across storms. Scientific review challenges transfer to other cities. Only then write a brief or narrate a film.

**A historical flood archive.** Separate event time, observation time, publication and reprint. Use document intake for scanned pages, humanities research for provenance and geographic analysis for changing district boundaries. Explain missing years before drawing a trend.

**Quantum measurement.** For the ideal positive Bell state, measure X directly or apply a Hadamard to each qubit and then measure Z. The two matching outcomes each have probability 1/2. In the incoherent mixture all four outcomes have probability 1/4 in X. This assumes ideal preparation and readout. In an experiment, estimate noise and uncertainty before interpreting counts.

## Verification boundaries

Run [the synthetic checks](../tests/test_science.py) with the offline suite. These cover small cases. They do not validate arbitrary models or certify design safety, clinical interpretation, a historical claim or quantum hardware. Use a qualified domain reviewer for consequential work. See [measured limitations](BENCHMARKS.md).
