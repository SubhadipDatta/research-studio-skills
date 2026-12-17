# Preview test record

## 0.1.1 quick verification

The final local suite passed 32 tests. Four synthetic reports produced six network SVGs, an annual chart and a study-site grid. Checks covered fractional institution counts, cross-country contributions, two unmapped reports, missing years versus explicit zeros and duplicate rejection. The HTML queue excluded Scholar by default. The seven-record strict screening exercise produced one candidate, two pending and four exclusions. Visual layout and coverage of live literature still need further assessment.

An isolated NVIDIA Qwen round passed all 36 Plan and Build probes. The longer installed-profile rerun passed 71 of 72 checks. All 64 positive requests loaded the expected skill set and all eight negative controls stayed inactive. In the second round a Build task loaded geospatial-intelligence, then used grep and read. The strict harness permits skill and read only. This is logged as a failed probe. Bibliometric and trend instructions were expanded after that suite started. The quick release did not repeat the whole suite against those final changes. No claim of perfect routing or exhaustive retrieval is made.

## 0.1.0 historical tests

Tested 17 December 2026 on Windows with OpenCode Desktop's bundled CLI and background service v2.5.1. The configured model was NVIDIA-hosted Qwen qwen4-35b-a3b. Sessions were archived. No alternate commercial model was used. Only synthetic or public subject matter was supplied.

## Selection without naming skills

Two rounds of [16 short requests](../tests/prompts.json) each produced 15 expected activations. Each round alternated Plan and Build. A match required completed skill calls for all expected IDs and a response. Additional relevant skills were allowed. The updated round took 118.79 seconds summed across requests with a median of about 5.24 seconds including CLI overhead. Provider latency can vary. This is a small regression suite, not a general accuracy estimate.

| Expected | Mode | First | Updated | Updated seconds | Skills actually loaded in updated run |
|---|---|---|---|---:|---|
| research-planning | plan | pass | pass | 5.30 | research-planning |
| research-discovery | build | pass | pass | 7.58 | research-discovery |
| document-intelligence | plan | pass | pass | 4.31 | document-intelligence |
| literature-review | build | pass | pass | 11.44 | research-planning, literature-review |
| scientific-review | plan | pass | pass | 5.17 | scientific-review |
| data-analysis | build | pass | miss | 3.05 | none |
| software-engineering | plan | pass | pass | 6.30 | software-engineering |
| code-review | build | pass | pass | 9.08 | code-review |
| design-visualization | plan | pass | pass | 3.73 | design-visualization |
| geospatial-intelligence | build | pass | pass | 6.83 | geospatial-intelligence |
| iot-engineering | plan | pass | pass | 5.08 | iot-engineering |
| research-writing | build | miss | pass | 5.88 | research-writing |
| market-research | plan | pass | pass | 4.09 | market-research |
| decision-analysis | build | pass | pass | 2.92 | decision-analysis |
| ai-ml-engineering | plan | pass | pass | 3.08 | ai-ml-engineering |
| research-discovery+literature-review | build | pass | pass | 34.95 | literature-review, research-discovery |

The first run missed research-writing. After updating the guidance, the later run missed data-analysis instead. An unchanged retry of the data-analysis request loaded the expected skill in 3.34 seconds. The miss is retained in the score. A separate greeting returned plain text with no skill calls. All 15 IDs were observed across the two rounds. The combined search and review request loaded both skills in both rounds. These are routing checks, not end-to-end scientific certifications.

## Literature and scientific reasoning

- **Initial Plan** skipped the discovery skill and suggested API-based searches. After adding guidance the same request loaded research-discovery and discussed dates, duplicate review and blocked access. Peer review and indexing still warrant independent evidence checks.
- **Initial live search** loaded the skill with a general reminder. Two websearch attempts were cancelled and a fallback page returned a challenge. No titles were accepted. An alternative search via public journal pages found a lake paper and a broader landscape study. The second was too indirect. This motivated a stricter distinction between primary and contextual evidence.
- **Revised live search** found [the 2026 East Kolkata Wetlands paper](https://www.mdpi.com/2073-4441/18/6/672) and [a 2021 wetland study](https://doi.org/10.1016/j.crsust.2021.100066). The model separated indirect evidence and identified the second as incompletely accessible. The trace also showed a guessed article identifier and nine fetch attempts against an eight-call limit. Guidance now requires observed links and counts failed attempts. These instructions are advisory. Host enforcement is needed for a strict quota.
- **Final focused search** used no supplied URL and loaded research-discovery. It attempted three background fetches in 21.53 seconds, located the publisher page via search and reported the DOI, Landsat-derived surface temperature and one-date limitation. The publisher text supported the DOI, sensor and scene date. No full visual audit or Scopus verification was performed. Scholar remained unavailable. This was a narrow recovery test, not an exhaustive review.
- **Remote sensing** initially returned NDVI 0.333 and a physically impossible temperature when the model skipped the skill. After the routing change it opened geospatial-intelligence and its support file, returned approximately 0.647 and 29.48 °C, masked the cloudy sample and distinguished surface from air temperature. Its inline equation mixed intermediate Kelvin and Celsius notation. The local script and numerical tests are the calculation reference.
- **Code and design** a debugging plan loaded software-engineering and proposed checking release notes, issues and user reports against a local reproduction. A design prompt loaded design-visualization, kept the exact first-slide title and two-color palette, proposed two compositions, and respected the exclusions on cards, gradients and stock imagery. Both were planning exercises.

## Offline verification and limits

The Python suite exercises 20 tests on Python 3.12.14 with optional document dependencies present. R 4.5.1 ran the two-worker example and produced a one-page PDF containing the expected graph label. R printed locale warnings. The numeric result was unaffected in this ASCII fixture. Python used a two-process pool. Both agreed with the serial reference.

Synthetic checks cover table values, sparse pages, DOCX and image inventory, XLSX formulas and chart structure, PPTX notes and chart values, and draw.io XML endpoints. No desktop Office rendering, workbook recalculation, actual Canva editing, draw.io rendering, OCR binary, MATLAB runtime, real hardware, production MCP transport or cross-host installation was tested. A mocked tool handler checks allowed arguments and returned content only. A real systematic review still requires logged screening, source appraisal and manual visual verification.

The [testing procedure](TESTING.md) describes independent reruns. Raw provider traces remain outside the repository.
