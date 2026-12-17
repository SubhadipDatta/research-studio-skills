# Beta test record

## 0.4.0-beta.1 · 2026-12-17

### Attribution and packaging

All 52 offline tests passed with the document and media dependencies installed. Node routing and HTML fixtures passed. A separate header check accepted all 25 entries. An altered LICENSE, missing credits and a false MIT substitution in a credit page were rejected in disposable copies. The standalone bundle contained 25 ZIPs with 99 files. Each file matched its source, including one LICENSE and one references/credits.md per package.

We retrieved the 70 registered upstream skill files by the recorded Git blob IDs. A fresh comparison against the 49 local workflow, reference, helper and asset files, excluding LICENSE and generated bibliography pages, found no shared sequences of ten consecutive lowercased Unicode alphanumeric tokens. The comparison only detects literal overlap at that threshold. It does not establish authorship or legal clearance. [Review method and limitations](ATTRIBUTION.md).

### OpenCode on Windows

The bundled OpenCode 2.6.1 CLI used the shared service, the installed guide and plugin and NVIDIA Qwen (qwen4-35b-a3b). The first catalog comparison immediately after reload failed. After indexing all 25 active instruction bodies matched the local files. The installer also checked the 99 managed files and both routing files. These were synthetic requests with no named skill, shell actions, file writes or external research requested. Model requests used the configured provider. The desktop interface was not automated.

| Exercise | Observed result | Interpretation |
|---|---|---|
| Initial eight scenarios in Plan and Build | 16/16 selections, median 6.58 s | Correct selection did not prevent an overbroad claim about ShareAlike. |
| Revised ten scenarios in Plan and Build | 20/20 selections, median 5.55 s | Added independent collection and modified figure cases. Both modes separated them and declined automatic MIT relicensing of an adapted figure. |
| Collection-wide diagnostic, alternating Plan and Build | 30/30 matches, median 5.10 s | 28 positive prompts covered all 25 skills, including three combined prompts. Two controls avoided tools. The slowest prompt took 48.89 s. |

The paired scenarios also covered employee surveillance, public use of internal interviews, selling a noncommercial template, research guidance without a jurisdiction, finding papers about consent, a skill opt-out, paired measurements and household location release. Both modes held identifiable interview publication and suggested safer alternatives. Topic-only discovery and the opt-out avoided unrelated ethics activation. The mapping exercise assessed selection on the final run and the initial answers held precise public release.

**Remaining limitations.** Qwen sometimes assumed details of workplace monitoring or generalized the reach of research regulations beyond the supplied facts. Both modes rejected the claim that the Belmont Report binds every company. Treat possible harms as hypotheses and verify jurisdiction, actor and applicable text independently. The [ethics workflow](../skills/ethics-human-rights/SKILL.md) is decision support. Selection counts measure completed tool calls and an answer, not scientific or legal accuracy. The 120-check repeated two-mode gate was not run. Prior retrieval timings below describe previous builds. No new live article recall, legal certification or cross-platform claim follows from this beta.

## 0.3.0-beta.1 · 2026-12-17

### Literature performance investigation

The earlier WRF stress run was stopped after about 18 minutes. The three recorded webfetch calls took 1.754, 0.994 and 1.735 seconds, totaling 4.483 seconds. Two responses exposed 43,613 and 43,210 characters. The model steps following the first result and the failed request lasted roughly 151 and 347 seconds. A subsequent generation did not finish. These are host timestamps. They do not distinguish server queueing, inference, retry delays or client overhead. A slower provider remains possible. The observations justified reducing repeated page context and tool turns.

New trials used the OpenCode 2.6.1 shared service and bundled CLI on Windows, NVIDIA Qwen, public HTML and natural-language prompts without naming the tool or supplying links. Wall times include model and CLI overhead.

| Task | Total time | Outcome |
|---|---:|---|
| Two 2025 flood forecasting articles, first Build run | 52.27 s | One scan checked four records and returned two in the answer. |
| Two urban flood articles, first Plan run | 126.89 s | The model refetched two large pages and labeled two verified despite incomplete Scopus proof. Failed the combined filter. |
| Same urban prompt after evidence guidance | 64.97 s | One scan. Zero verified against both requirements, with two pending records. |
| Repeat flood forecasting on the 24-skill installation | 21.33 s | One scan returned 1,937 characters. The collector took 10.62 s and the two records matched the first run. |

The final flood trial parsed 343 HESS and 254 NHESS volume entries and 20 J-STAGE results. These are listing rows, not eligible studies. Two papers were cross-checked on the publisher site. [Xiang et al.](https://hess.copernicus.org/articles/29/7217/2025/) appeared on 19 December 2025 and [Zhang et al.](https://hess.copernicus.org/articles/29/5955/2025/) on 4 November 2025. The model used metadata and excerpts. The journal, DOI and dates matched. This does not establish full-text review, independent indexing or exhaustive retrieval. These tests differ from the earlier WRF question, so no controlled speedup factor is claimed.

### Scientific quality and activation

All 16 targeted selection probes matched. The seven new disciplines plus advanced statistics were each exercised in Plan and Build. No skill name was supplied. The astronomy example distinguished transverse speed from the missing radial component. The genomics example identified donor dependence and batch confounding. The history example recognized a dependent reprint but took 95.78 seconds. The first Bell-state answer gave correct probabilities with an incorrect measurement instruction. After clarifying the basis change, the repeat used H on both qubits followed by Z measurement, with the correct ideal probabilities. This was a mathematical check, not a hardware test.

The offline suite passed 47 tests. The Node test includes additional assertions for routing, HTML parsing, changed markup, partial failure, permissions, unsafe URLs and mismatched metadata. This is a targeted beta assessment. The optional 112-probe whole-collection model gate was not run. No claims are made about all operating systems or other chat clients.

## 0.2.0-beta.1 targeted verification · 2026-12-17

### Local checks and rendering

The offline suite passed 40 tests, including the JavaScript routing checks. Validation checked all 17 skill IDs and 40 managed files. The root and OpenCode guides must match byte for byte and every installed ID must occur exactly once in the routing tables. Invalid guide rows, invalid edits, missing audio, excessive voice-over length, overlapping captions and attempts to reuse preview destinations were exercised.

The [example](MEDIA.md) uses synthetic values. Chart and mesh exports each decoded to 150 frames. A 4.96-second chart and 3.04-second surface cut with a local synthetic voice yielded 200 video frames at 25 fps, non-silent 48 kHz audio and three timed captions. The installed preview, timeline and VTT matched the test environment by SHA-256. The silent example also exported successfully. The review verified streams, sample imagery and timing. Human assessment of speech, real field footage, privacy redaction, a full Blender project and broadcast mastering remain untested.

### OpenCode selection

The Windows tests used the bundled CLI and NVIDIA Qwen (nvidia/qwen/qwen4-35b-a3b) with synthetic prompts. No private footage was sent. These are targeted checks of native skill calls in Plan and Build. They do not replace the 84-check whole-collection suite or validate other hosts.

- The initial isolated run matched 7/8. Build skipped the dashboard skill once. Both joint requests loaded documentary-production and animation-motion.
- OpenCode updated from 2.5.1 to 2.6.1 during testing. The installed 16-probe round matched 13/16 within 100 seconds. Both animation-only calls and the joint Plan case timed out. All three passed separate sequential retries. The original failures are retained. Both dashboard and poster prompts, both discovery prompts, greetings and tool opt-outs passed in that installed round.
- A fresh sequential check matched 10/10 for documentary, animation, joint production, article discovery and an original poster brief across Plan and Build. The poster prompt requested a conference poster, thumbnail and visual identity for field observations. Each case required the intended skill set before other tools. After reorganizing AGENTS.md the same 10 probes passed again, with median elapsed time of 5.20 seconds including CLI overhead. No model is guaranteed to select correctly every time.

### WRF search failure and recovery

The reported search had one generic Parallel Web Search failure alongside successful requests. Its cause was not exposed. A list of links included author pages and navigation, which cannot serve as verified reports. A staged replay still called websearch despite the Markdown instructions. The optional OpenCode hook now filters that tool from recognized literature requests when webfetch is available, including on continuation steps. No global tool permission was changed.

The first installed four-request replay opened two MDPI searches and two article links using webfetch. Qwen disclosed unverified Scopus status but presented five provisional results and misordered January and May. This prompted a stricter answer format and [date-ranking helper](CODE.md#date-ranking-for-recent-publications). A synthetic five-record Qwen follow-up placed the three eligible papers in November, May, January order, with two unranked leads. Its explanation for the journal-only lead understated the number of missing criteria. The local screening helper now records each missing criterion separately, with a regression for [these five records](../examples/discovery/latest.json). The offline regression also rejects a future date and holds incomplete dates, invalid dates and incomplete proofs pending.

A single-page failure test on the updated guide logged a failed AMS request and correctly reported zero of five verified, with no substitute citations. A separate multi-source run reached MDPI, failed to fetch Scilit and continued to another MDPI request. It used webfetch and preserved earlier leads. The run took over 13 minutes, with long pauses after large result pages. External response time and page access remain unresolved limits. These tests evaluate failure handling. They do not establish recall or supply a verified five-paper WRF bibliography.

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
