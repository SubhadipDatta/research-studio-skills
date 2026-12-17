# Literature search protocol

## Define the evidence need

Write one line each for population or place, exposure, comparison, outcomes, designs, allowable evidence types, time, languages and exclusions. Separate eligibility criteria from useful keywords. Avoid requiring every eligibility concept in every query. Resolve rolling dates from the search day. A date window can apply to publication, data collection or an event. Record which one.

## When results are noisy or a provider fails

A returned page can include references, author links, similar records and navigation. Count only distinct eligible reports. Record each failed request individually. Never treat one failed query as a failed database or silently discard the others. For a request like "five latest WRF papers", expand WRF to Weather Research and Forecasting and try both terms in relevant journal or repository HTML searches. Exclude unrelated expansions and papers that only cite the model. Follow observed article links, compare dated online publication records on the same basis, and separate accepted manuscripts from published versions. If two eligibility criteria are required, an unknown on either leaves the paper pending. Report verified and pending sets separately and specify where and when recency was checked. Never promise the globally newest five from incomplete coverage.

## Build a query matrix

Use one row per query family and record its purpose. Translate syntax for each source. Split long Boolean expressions for engines with limited support. Pilot recall on known eligible papers when available. Keep a holdout set for checking missed studies. Never search only the titles used to validate the method.

| Family | Example for peri-urban lentic cooling | Purpose |
|---|---|---|
| Core | "urban lakes" cooling India | Find anchor studies |
| Synonyms | pond "heat mitigation" South Asia | Catch terminology differences |
| Outcome | wetlands "land surface temperature" Kolkata | Satellite studies |
| Measurement | lake "air temperature" Bangalore sensors | Ground validation |
| Mechanism | "blue space" humidity thermal comfort tropics | Test alternative measures |
| Geography | waterbodies Bengaluru cooling | Alternate spelling and omitted region names |
| Contrary | lake warming nighttime urban heat | Detect trade-offs and nulls |
| Application | peri-urban water retention planning development report | Practice and grey literature |

Refine after inspecting false positives. Search broader concepts without the location or planning term, then screen manually. Add translated queries when needed. Keep a changelog of added or removed terms and reasons. Do not conflate standing waters with rivers, or skin temperature with ambient exposure.

## Use independent channels

1. Default to public publisher searches, repositories and ordinary Google Search where accessible. Google Scholar is opt-in only. No Scholar requests, site queries or retries without an explicit request. Even on opt-in stop at a challenge and continue independently. Use the host's authorized background search and fetch tools. Verify the actual engine before naming it. A site-restricted web query is a search of indexed pages, not a native database search.
2. Add field-specific public search pages. Examples include PubMed or Europe PMC for health, ACM or IEEE for engineering, ERIC for education, RePEc for economics, DOAJ for open journals, arXiv for preprints and local university repositories for theses. Classify the **individual item**. Search across publishers, regions and languages. Use non-API web access, respect restrictions and record any unavailable channel. Do not send unpublished text, project identifiers or personal data to a search engine.
3. For grey evidence try government and institutional domains, standards bodies, reports, official posts and reputable reporting. Trace news back to primary data. Record organization, version, incentive, date and methodology. Maintain a separate context set when the primary set is restricted.
4. Trace backward references and forward citations from both typical and dissenting studies. Log seed, edge direction, depth, source, new records and stopping rule. Check publisher corrections and withdrawals. Seek public accepted manuscripts, author repositories, preprints or ResearchGate versions by title and DOI. Distinguish versions and check discrepancies.
5. For each accessible page append one log entry. Follow the provided next link or cursor until exhaustion or a recorded limit. Detect loops by cursor and ordered record IDs, including when pagination silently serves page one. Never guess whole-site coverage from the first page. If a host tool returns only top results, mark capped, vary independent queries and state the limitation. Avoid repeated requests on a block.

## Build and audit the queue

Generate the concept matrix yourself from the user's question. If scripting is available, run the following with your own terms. Otherwise use the equivalent approach with host web tools.

```sh
python scripts/queue.py --query "Kolkata wetland cooling" --query "urban pond land surface temperature India" --sources springer mdpi google --output queue.json
```

Start with different channels before expanding a single source. Search HTML returned by Springer Nature Link or MDPI for journal leads. For medicine consider PubMed's public website. In relevant fields include arXiv's public search and tag preprints. Follow up with a university archive or government site via a general web query. Record what the tool actually used, not the name of a desired engine. A generated URL alone is not proof of execution. Check availability, terms and result count every time. The queue makes no requests and includes no API endpoints.

Use each observed next link as the next cursor. Store actual record IDs per page. Until proven exhausted keep stop as a concrete reason such as blocked, engine-cap, budget, inaccessible or repeated-page. Set executed_at on the first attempt, record failures, and preserve resume URLs for interrupted searches. Count budget across the entire task. For a large corpus maintain an inclusive search window with overlap for late arrivals. Calibrate coverage against independently identified seed papers, trace their citations, and explain any missed seeds before synthesis.

## Verify before including

Check canonical title, author list, date, venue, article type, persistent identifier and access on the source. For peer review record article type plus editorial evidence. For Scopus distinguish an indexed article from a covered source and record ISSN, dates of coverage, discontinuation and proof URL. Apply the requested criterion literally. Unknown status stays pending. Verify retractions, notices and supersession. Keep snippets as leads only.

Assign one decision per report after abstract and full-text stages. Use explicit reason codes such as wrong geography, wrong exposure, duplicate report, unavailable text or unclear measurements. Missing full text is an access state unless the protocol excludes it. Link same-study cohorts before synthesis.

Run python scripts/screen.py hits.json --years 2018,2020-2024,2026 --require both --output screened.json for a local check. Other modes include peer, scopus, either and any. Only mark peer or scopus true with a supporting locator in peer_proof or scopus_proof. Set relevant only after screening the content. Leave unresolved fields null. The tool checks consistency, never certifies editorial practice or indexing. Retractions are held out of the primary set. Use --strict to additionally require a direct match, explicit retraction check, source locator and accessible evidence. Record match as direct, context or unclear. Record access as full, partial, abstract, metadata or unavailable. For strict screening supply url or source_locator, retracted false only after checking, and retraction_proof with that check's locator. If Scopus is required, supply scopus_year matching the report year and scopus_scope article. Source coverage alone stays pending. Check full text separately before extracting claims. Use --full-text when that is an eligibility condition.

## Report and refresh

Return per-channel queries, timestamps, visited pages, retrieved counts, duplicates, newly found records, eligible reports, unresolved cases, access levels and primary links. Explain major exclusions. When reference papers are known report recovered / eligible test papers and investigate misses. Do not report this as recall of all literature. Sample excluded hits for false negatives. On a refresh rerun the last period with overlap, search newly citing articles, compare versions, recheck old exclusions affected by corrections and reconcile old versus current decisions. Archive the previous ledger.
