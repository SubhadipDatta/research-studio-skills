# Code manual

All commands start at the repository root. Python 3.11+ is required. Helpers use UTF-8 JSON. Running --help shows parameters for the installer, inventory and literature tools. Keep data under an authorized working directory. The examples below use an ignored runs directory. Create it first. Each JSON output must have a fresh filename. Results may contain full document text and should remain private.

## Installation and packaging

[tools/install.py](../tools/install.py) exposes validate, install, check, routing, check-routing and export. The validation routine checks the exact preview count, header convention, directory name, file extensions and symlinks. It is a project-specific check. The install routine stages a copy, verifies SHA-256 digests and renames it into a fresh group. On different contents it stops before replacing anything. Check compares the installed payload. Export creates one ZIP per skill under --out, with the named folder at the top. Existing ZIPs are refused. See [installation](INSTALLATION.md) for targets.

## Attribution tools

Run `python tools/credits.py` after editing the catalog, source index or register. This rewrites only references/credits.md in the cataloged skills. Each input row identifies the associated skill IDs, topic, use, upstream owner and source, content blob, license evidence, date and caution. The source headings provide annotated method references. The generator performs no network calls, license discovery or legal review. Review the diff. The [test suite](../tests/test_attribution.py) compares the generated pages with the checked-in copies and verifies source coverage. The installer requires the MIT field, a byte-identical LICENSE and local credit links. Validation also regenerates credits in memory and rejects stale records before installation or export. The exporter includes exactly one copy of each file.

## Optional OpenCode routing integration

The [root guide](../AGENTS.md) and its [installation copy](../integrations/opencode/AGENTS.md) must be byte-identical and list every installed ID. The routing command verifies the group before it copies both the guide and [JavaScript hook](../integrations/opencode/research-studio.js) into a global OpenCode profile. It refuses a conflicting file. check-routing only reads and compares. Neither command adjusts permissions.

The selection hook examines text from the most recent user message, bounded to 12,000 characters, before a Plan or Build response. It recognizes English task patterns, selects up to three matching IDs, and adds a short native tool call recommendation to the outgoing instructions. It suggests IDs only on the initial user step, skipping other agents, unsupported hosts and recognized opt-outs. A separate rule reads the latest user message through tool continuations and filters websearch for recognized literature requests when webfetch is available, unless the user explicitly enables that provider. It does not execute tools, contact providers, retain data, change the message or override a denied skill. The LLM can still select a different skill. The portable fallback is the description and instructions in each skill folder.

## Literature tools

### Build public HTML searches

The [query builder](../skills/research-discovery/scripts/queue.py) normalizes outer whitespace, preserves terms and interleaves sources for each query. Supply multiple concept variants derived from the request. It generates a plan with URLs, no HTTP requests. A query remains unexecuted until the agent records the actual engine, pages and stop condition.

```sh
python skills/research-discovery/scripts/queue.py --query "wetland cooling" --query "pond land surface temperature" --sources springer mdpi google --output runs/queue.json
```

Use pubmed or arxiv when relevant. Google Scholar is excluded by default. The optional --include-scholar switch is for an explicit user request only. Stop on an access challenge. Use public result pages and direct lawful links. There is no API fallback. A general web search and a native database search are distinct evidence channels.

### Merge and screen

Save a UTF-8 JSON array as runs/hits.json. This example is synthetic. Proof values illustrate the field structure only.

```json
[
  {"title":"Sample pond study","year":2024,"doi":"10.1234/example","query":"Q1","page":1,"relevant":true,"peer":true,"peer_proof":"fixture p1","scopus":null},
  {"title":"Sample pond study","year":2024,"doi":"https://doi.org/10.1234/EXAMPLE","query":"Q2","page":3,"relevant":true}
]
```

```sh
python skills/research-discovery/scripts/ledger.py runs/hits.json --date 2026-12-17 --output runs/first.json
python skills/research-discovery/scripts/ledger.py runs/hits.json --date 2026-12-18 --previous runs/first.json --output runs/next.json
python skills/research-discovery/scripts/screen.py runs/hits.json --years 2018,2020-2026 --require both --output runs/screened.json
```

[ledger.merge](../skills/research-discovery/scripts/ledger.py) keeps one report per normalized DOI and appends each observation. For missing DOI only identical URL and normalized title/year match automatically. Equal titles and years across different records become review_groups. Inspect changed dates and titles, compare history and manually link versions. Dates are ISO calendar dates in ascending order. Replaying hits adds observations. The example starts with one record, then adds no new IDs on the next day. A new ledger ID means newly observed, irrespective of publication date.

[screen.decide](../skills/research-discovery/scripts/screen.py) checks each supplied hit. Use any, peer, scopus, both or either. True status requires a nonempty proof string. Actual proof quality still needs review. Missing evidence leaves the example pending under both. False relevance, known retraction or an incompatible year excludes a hit. Review candidate status, reconcile duplicates and create one approved hit per report before counting. The tools neither visit sources nor certify eligibility.

For pagination add --log runs/search.json. Copy the [query template](../skills/research-discovery/assets/search-log.json), set engine, query and executed_at, then record each page as in the example.

```json
{"queries":[{"id":"Q1","engine":"fixture","query":"pond","executed_at":"2026-12-17","stop":"exhausted","pages":[{"cursor":"1","ids":["a","b"],"next":"2"},{"cursor":"2","ids":["c"],"next":null}]}]}
```

coverage checks observed count, gaps, repeats, missing execution fields and unfinished queries. An empty problems list cannot prove that the search engine exposed every result. For month, relative or disjoint day windows resolve dates during screening. The helper accepts inclusive year sets only.

### Strict screening exercise

Use the bundled [synthetic hits](../examples/discovery/hits.json), [three-page search and blocked channel](../examples/discovery/search-log.json) and [update batch](../examples/discovery/updates.json). They are fixtures only. No DOI, editorial status or indexing record in this exercise is an actual scientific source.

```sh
python skills/research-discovery/scripts/screen.py examples/discovery/hits.json --years 2018,2020-2026 --require both --strict --full-text --log examples/discovery/search-log.json --output runs/audit.json
python skills/research-discovery/scripts/ledger.py examples/discovery/hits.json --date 2026-12-16 --output runs/initial.json
python skills/research-discovery/scripts/ledger.py examples/discovery/updates.json --date 2026-12-17 --previous runs/initial.json --output runs/update.json
```

Expect one candidate, two pending and four exclusions. The blocked query remains incomplete. The update adds one new report, groups the repeated DOI and preserves eight reports in total.

Strict mode requires match=direct, relevance, a URL or source_locator, evidence access (full, partial or abstract), retracted=false and a nonempty retraction_proof. If Scopus is required, a true flag additionally needs scopus_scope=article and scopus_year equal to year alongside its proof. For either, a verified peer-review status can independently qualify. The separate --full-text flag holds abstract and partial items for follow-up. A candidate still needs manual verification of the supplied proof, location, outcome and eligibility. Leave unknown fields null. Use --strict explicitly for the stronger checks. Earlier records still work in standard mode.

## Bibliometric analysis and maps

Run the [local analyzer](../skills/literature-review/scripts/bibliometrics.py) on the [synthetic corpus](../examples/discovery/reports.json) from the repository root.

```sh
python skills/literature-review/scripts/bibliometrics.py examples/discovery/reports.json --output runs/bibliometrics --complete-years 2021 2022 2023
```

Use a fresh folder. This fixture deliberately declares 2023 completely observed with no reports. Omit --complete-years to represent unknown coverage. Check the [field definitions and counting rules](../skills/literature-review/references/bibliometrics.md). The sample produces six network SVGs, two chart or location SVGs, annual.csv, summary.json and study-sites.geojson. Two reports lack geocoded sites. No locations are inferred. Use normalized institution IDs, retain unlinked authors and inspect collaborations before drawing conclusions. For concepts see the [VOSviewer manual](https://www.vosviewer.com/documentation/Manual_VOSviewer_1.6.20.pdf) and [Biblioshiny](https://www.bibliometrix.org/biblioshiny/). Neither application is required.

## Local inventory

```sh
python skills/document-intelligence/scripts/inventory.py runs/source.pdf --output runs/source.json
python skills/document-intelligence/scripts/inventory.py runs/scan.png --ocr --language eng --output runs/scan.json
```

[inventory.inspect](../skills/document-intelligence/scripts/inventory.py) returns a file hash, unverified coverage and located units. PDF units include text, detected tables, image count and vector cues. Sparse pages under 40 characters can use local Tesseract. PDF extraction errors leave partial results with a failing exit status. Image frames expose dimensions and optional OCR. DOCX covers body paragraphs and top-level tables. PPTX records top-level objects, notes and chart type. XLSX reads cell values and formula strings with a 250,000-cell limit per sheet. The helper does not recalculate, run macros or render Office pages. UTF-8 text and supported code files are grouped by 100 lines. Unsupported suffixes raise ValueError. Use separate readers for nested objects or complex assets.

## Remote sensing

Save raw Landsat 8/9 Collection 2 Level-2 samples as runs/pixels.csv with this exact header.

```csv
id,QA_PIXEL,QA_RADSAT,SR_B4,SR_B5,ST_B10
clear,0,0,10000,20000,44947
cloud,8,0,10000,20000,44947
```

```sh
python skills/geospatial-intelligence/scripts/pixels.py runs/pixels.csv
```

[pixel](../skills/geospatial-intelligence/scripts/pixels.py) writes a JSON array to standard output. The first row gives NDVI about 0.647 and surface temperature about 29.48 °C. The second is masked. This conservative example rejects QA_PIXEL bits 0–5 and any nonzero QA_RADSAT. Confirm product-specific rules and temperature quality layers before production work. Missing columns or non-integer data fail. This is a sample checker, not a raster engine.

## Examples and test code

- [R parallel graph](../examples/paired.R) runs with Rscript --vanilla examples/paired.R runs/plot.pdf. It uses two workers and compares the aggregate with the serial result. The output must be new.
- [MATLAB example](../examples/check_values.m) shows the same missing-value policy. Run only in an authorized installation.
- [Mock handler](../examples/mock_tool.py) demonstrates allowlisted inputs and untrusted output. It implements no MCP transport or authentication.
- [Office and parallel tests](../tests/test_formats.py) show synthetic workbook, slide, chart and process-pool round trips. [Offline tests](../tests/test_release.py) exercise failure modes. [Routing probes](../tests/opencode_smoke.py) contact the explicitly selected configured provider. Read [testing](TESTING.md) before running them.

## Date ranking for recent publications

For an already deduplicated hit list on one publication date basis, run

```sh
python skills/research-discovery/scripts/screen.py examples/discovery/latest.json --require both --latest 5 --as-of 2026-12-17 --output runs/ranked.json
```

[The five synthetic WRF records](../examples/discovery/latest.json) should yield C, B and A in descending order. D and E stay pending. D has journal coverage only and E has no indexing confirmation. Replace the example path with the project hit list to run the check on real observations.

The paired flags imply strict screening. Supply `published` in YYYY-MM-DD, matching `year`, and a `date_proof` locator. Required peer review needs `peer_scope` equal to `article` and a proof locator. Scopus needs the existing article scope, year and proof. Missing dates or evidence remain pending, dates after the cutoff are excluded. The ranking returns at most N candidates sorted newest first. Equal dates retain input order. Check boundary ties. The helper cannot authenticate the evidence, merge duplicates or establish completeness. Inspect each source before reporting any candidate as verified.

## Local film utilities

[Media commands and input contracts](MEDIA.md) cover render.py and cut.py. Both use a temporary output location. The renderer validates the frame count before copying the MP4 and PNG to new paths. The editor probes local sources with PyAV, invokes FFmpeg with an argument list, checks duration and audio presence, and renames the review directory after success. The [regression tests](../tests/test_media.py) exercise synthetic media. Neither program generates a voice.

## OpenCode literature_scan

The [JavaScript integration](../integrations/opencode/research-studio.js) registers a direct tool through the host tool transform. Its inputs are public keywords, an optional calendar year and a count from one to five. The tool issues webfetch permission checks for robots and listing URLs, then for each observed same-origin article URL. The host must support permission assertions. Registration adds no new package dependency.

The parser uses source-specific heading, citation and date fields, refuses conflicting DOI values or dates, and sorts qualified metadata by date. It returns an in-memory report with sources, parse counts, title matches, failed article checks, accepted metadata, stop reason and elapsed milliseconds. The model sees a short abstract opening when available. No article text database is created. [Search behavior](SEARCH.md) describes the limits. Changes in publisher markup require refreshing the parser tests.
