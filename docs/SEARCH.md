# Fast article lookup and systematic searches

## Choose the scope

> Find two research papers published in 2025 about flood forecasting. Give exact titles, dates, DOI links and one sentence on what each studies. Report source coverage and limitations. Use public HTML only.

With [the optional OpenCode integration](INSTALLATION.md), look for **research-discovery** followed by **literature_scan**. This is a narrow pilot for finding a few articles quickly. For a full review, follow [the search protocol](../skills/research-discovery/references/search.md), add independent sources, cover all accessible result pages, record stop and resume points, and perform study-level screening. A volume and a search page cannot establish worldwide recency.

## Data flow and limits

1. OpenCode derives short topic keywords, one calendar year and a requested sample size. Missing year defaults to the current UTC year. Specify the intended year. The scan takes one to five records. Use a broader strategy for ranges, disjoint years, rolling dates, strict page budgets or a restricted set of publishers.
2. The tool checks the host's webfetch permissions. It sends the public query to J-STAGE. Subject keywords select applicable annual volumes from Hydrology and Earth System Sciences (HESS), Natural Hazards and Earth System Sciences (NHESS) or Atmospheric Chemistry and Physics (ACP). These are different journals from one publisher. They do not count as independent publishers. Other topics may get J-STAGE alone. Use independent subject catalogs and publishers for broader work.
3. For each permitted site the tool checks its robots policy, reads public HTML and skips disallowed or unrecognized responses. The tool disallows arbitrary destinations, redirects, logins and remote scripts. Public query terms, source URLs and short records are visible to the host and may reach the configured model. Never include private research, credentials or participant data in the query.
4. Independent origins can load together. The tool spaces requests per origin and reads only observed, same-origin article links of supported forms. It does not call search APIs or open visible tabs. It requests the first J-STAGE page and the selected whole volume listings. The title filter normalizes some flood, forecast, WRF and heat-island terms. Synonyms, abstracts and papers with different wording may be missed. J-STAGE display dates may be absent or differ from online dates.
5. Listing matches are ordered by available dates and deduplicated by DOI. The tool checks up to the requested count plus two article pages. It rejects conflicting dates or DOI records. A candidate requires an in-year publisher date and a topic match. The result is a small sample. Only metadata and a short abstract opening are sent for each candidate. Empty or changed markup, source errors and limits are recorded. Keep the actual tool result with the project evidence log.
6. Per-download timeout is 6.5 seconds with a 5 MB page cap. A 22-second signal limits collector network work. Host permission prompts, model inference and provider queues can add time outside those limits. Only robots rules and request timing are cached in memory. Separate requests may take different times.

## Verify claims separately

> Find two 2025 papers about urban flooding. Are both peer reviewed and Scopus indexed? Keep unverified cases separate.

An article DOI, journal listing or abstract alone does not establish either filter. Without independent article-level proof, report zero verified for the combined criterion and separate the leads. If permitted, inspect an authoritative index record or an authorized export. Record the date basis and coverage limits. Use [the ranking helper](CODE.md#date-ranking-for-recent-publications) on a reviewed, deduplicated list. Do not reuse an abstract excerpt as full-text evidence.

For methods, tables, figures, corrections or quotations, inspect the actual publication and any supplements. Mark material that could not be read. If a source fails, save successful records, identify the failed step and switch to a permitted independent source. Do not bypass a block or repeatedly submit the same query. Never call a failed page proof of zero papers.

## Why this helps

The original WRF run spent seconds fetching pages but minutes between tool calls. Returning short records together reduces the number of model turns and repeated navigation text. Full webfetch requests can still be slow. See [measured results](BENCHMARKS.md) and [implementation details](CODE.md).
