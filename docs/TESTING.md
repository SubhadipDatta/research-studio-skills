# Verification and regression procedure

## Offline gate

Use Python 3.11+ with [optional document packages](../requirements-documents.txt) installed in a local environment for full coverage. From the repository root run

```sh
python tools/install.py validate
python -m unittest discover -s tests -v
```

Review skipped tests, not only exit status. Tests use temporary synthetic files and no network. They check local Markdown links, portable headers, peer IDs, grouped install idempotence, duplicate safety, archive integrity, DOI and year rules, evidence independence, refresh history, pagination gaps and loops, QA masking and radiometric scaling. Document tests create a two-page PDF with a numeric table and sparse vector page, DOCX, PNG, formula workbook with a hidden sheet, and PPTX with notes and an editable chart. Extra tests check graph endpoints, parallel reductions and a mock tool boundary. Rendering, hardware and production services need separate verification.

Use [the code manual](CODE.md) to check helper outputs and R graph creation. Validate installed files with python tools/install.py check. The skill-creator quick validator can provide an additional independent header check when available.

## Optional live routing gate

This test explicitly uses an existing NVIDIA Qwen configuration. It spends provider quota. Confirm a free model is available before running. No API keys belong on a command line or in the repository. It uses the OpenCode CLI's existing profile and normal permission policy. Archived test sessions may remain in OpenCode's local history.

```sh
python tests/opencode_smoke.py --model nvidia/qwen/qwen4-35b-a3b
```

Pass --cli with the actual bundled executable if it is absent from PATH. Use --case research-discovery to isolate a case or --agent plan or --agent build to force one mode. The default alternates modes across [16 requests](../tests/prompts.json) in an ignored runs directory. Keep that directory free of project data. Each probe requests a short plan without actions. Results contain tool names, status, time and retrieved IDs. A miss, provider error or 100-second timeout gives a nonzero exit. Activation requires a completed skill event and a model answer. Additional skills are visible but do not negate a match.

For a negative control ask a trivial greeting and inspect tool activity. For a critical workflow inspect the actual answer, not just the skill event. Repeat the same prompt where activation is inconsistent.

## Search acceptance exercise

Ask for a direct 2026 study of East Kolkata Wetlands cooling with a cap of three background page requests and no starting URL. Count attempts from the tool trace. Verify the returned identifier against the publisher and check outcome, access status and limitations. Repeat with a blocked source and an impossible filter. A transparent miss beats a fabricated result. Record the engine and stop reason. This focused probe cannot establish systematic recall.

## Release checks

Review staged paths, credentials, absolute local paths, binaries, unexpected dependency files and git diff --check. Verify installation hashes and active service IDs after reload. Allow time for indexing. Keep previews private and push only the tested main branch. Compare the local and remote commit hashes. Do not publish test logs or project material.
