# Verification and regression procedure

## Offline gate

Use Python 3.11+ with [optional document packages](../requirements-documents.txt) installed in a local environment for full coverage. From the repository root run

```sh
python tools/install.py validate
python -m unittest discover -s tests -v
```

Review skipped tests, not only exit status. Tests use temporary synthetic files and no network. They check local Markdown links, portable headers, peer IDs, grouped install idempotence, duplicate safety, archive integrity, DOI and year rules, evidence independence, refresh history, pagination gaps and loops, QA masking and radiometric scaling. Document tests create a two-page PDF with a numeric table and sparse vector page, DOCX, PNG, formula workbook with a hidden sheet, and PPTX with notes and an editable chart. Extra tests check graph endpoints, parallel reductions and a mock tool boundary. Rendering, hardware and production services need separate verification.

Use [the code manual](CODE.md) to check helper outputs and R graph creation. Validate installed files with python tools/install.py check. The skill-creator quick validator can provide an additional independent header check when available.

The Python suite also exercises opt-in Scholar URLs, query encoding, full-text requirements, reordered pages, journal versus article indexing, integration installation and release-gate rejection. Install Node.js to run the [hook checks](../tests/router.mjs). The routing tests do not need an npm install.

## Optional live routing gate

This test explicitly uses an existing NVIDIA Qwen configuration. It spends provider quota. Confirm a free model is available before running. No API keys belong on a command line or in the repository. It uses the OpenCode CLI's existing profile and normal permission policy. Archived test sessions may remain in OpenCode's local history.

```sh
python tests/opencode_smoke.py --model nvidia/qwen/qwen4-35b-a3b --agent both --repeat 2 --out routing.local.jsonl
python tests/release_gate.py routing.local.jsonl
```

Pass --cli with the actual bundled executable if it is absent from PATH. Use --case research-discovery to isolate a case or --agent plan or --agent build to force one mode. The default runs both modes on [16 positive requests](../tests/prompts.json) and two negative controls in an ignored runs directory. Use --repeat 2 for two complete rounds or --workers 2 for up to two concurrent requests if the provider permits. Use --workspace only for a dedicated synthetic project. The older --agent alternate option is for diagnostics only. Keep that directory free of project data. Each probe requests a short plan without actions. Results contain tool names, status, time and retrieved IDs. A miss, provider error or 100-second timeout gives a nonzero exit. Positive cases require a completed native skill call before other tools, a model answer and exactly the expected set of skill IDs, each once. The two-skill request permits either order of completion. Only skill and read events are acceptable. The greeting and opt-out must answer without tool calls.

The [release gate](../tests/release_gate.py) requires every combination of prompt, trial and mode exactly once. Two full trials mean 72 checks. The result file is newly created, never appended. Release validation rejects misses, failures, stale fingerprints, missing cases, mixed model IDs and added retries. The fingerprint covers the source skill tree, root and integration guides, helper, routing prompts and runner. Separately verify the deployed payload with check-routing and confirm the plugin and all 15 definitions appear in the active service. A clean rerun after a fix must be a new complete suite. Preserve prior failures in the test record. Passing a finite suite cannot guarantee automatic use on unfamiliar requests.

For a critical workflow inspect the actual answer, not just the skill event. Repeat the same prompt where activation is inconsistent.

## Search acceptance exercise

Ask for a direct 2026 study of East Kolkata Wetlands cooling with a cap of three background page requests and no starting URL. Count attempts from the tool trace. Verify the returned identifier against the publisher and check outcome, access status and limitations. Repeat with a blocked source and an impossible filter. A transparent miss beats a fabricated result. Record the engine and stop reason. This focused probe cannot establish systematic recall.

## Release checks

Review staged paths, credentials, absolute local paths, binaries, unexpected dependency files and git diff --check. Verify installation hashes and active service IDs after reload. Allow time for indexing. Keep previews private and push only the tested main branch. Compare the local and remote commit hashes. Do not publish test logs or project material.
