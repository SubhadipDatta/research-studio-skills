# Code manual

All commands start at the repository root. Python 3.11+ is required. Helpers use UTF-8 JSON. Running --help shows parameters for the installer, inventory and literature tools. Keep data under an authorized working directory. The examples below use an ignored runs directory. Create it first. Each JSON output must have a fresh filename. Results may contain full document text and should remain private.

## Installation and packaging

[tools/install.py](../tools/install.py) exposes validate, install, check and export. The validation routine checks the exact preview count, header convention, directory name, file extensions and symlinks. It is a project-specific check. The install routine stages a copy, verifies SHA-256 digests and renames it into a fresh group. On different contents it stops before replacing anything. Check compares the installed payload. Export creates one ZIP per skill under --out, with the named folder at the top. Existing ZIPs are refused. See [installation](INSTALLATION.md) for targets.

## Literature tools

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
