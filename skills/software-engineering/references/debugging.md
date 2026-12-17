# Debugging across sources

## Reproduce first

Capture the smallest failing input, expected result, actual result, failing boundary, OS, library versions, lockfile, last working release and change history. Reduce to a [minimal reproducible example](https://stackoverflow.com/help/minimal-reproducible-example). Redact identifiers, credentials, hostnames, business logic and customer data before any external search. Do not post questions or share source code.

## Compare independent evidence

- Inspect local tests, callers, dependency source and release notes matching the installed version. Search official language or framework documentation for the exact API and changed defaults.
- Use an exact public error fragment plus package and version. Search [upstream issues and merged fixes](https://docs.github.com/en/search-github/searching-on-github/searching-issues-and-pull-requests) including closed and reopened issues. Verify the fix shipped in the installed version.
- Search Stack Overflow and maintainers' forums for alternative explanations, including platform differences. Follow secondary answers to originals. Two reposts of one workaround count as one lead. Reject advice that disables verification, exposes secrets or hides the failure.
- Record URL or file and line, version, hypothesis, discriminating test and result. If sources disagree, prefer evidence for the exact revision and a controlled reproduction. If offline, state the limits of local evidence. Never imply a search ran when unavailable.

## Isolate and prove

Form at least one alternative cause. Change one factor at a time. Inspect the first divergence with [pdb](https://docs.python.org/3/library/pdb.html), language-equivalent debugger or [browser breakpoints](https://developer.chrome.com/docs/devtools/javascript/). For a historical regression consider [Git bisect](https://git-scm.com/docs/git-bisect/) only in an isolated checkout with a deterministic test. Preserve user work. Use synthetic traces for races, timeouts and retries. Record failed hypotheses. Add the regression, verify before and after, restore diagnostics, then test adjacent behavior.

## Document the change

Use the repository's doc conventions. Write module purpose and ownership, prerequisites, public API signatures, types, units, defaults, return values, exceptions, side effects, concurrency, security boundaries and compatibility. Explain why a non-obvious invariant matters near the code. Include a runnable happy path and one failure example with expected output. Document config by key name only, setup from a clean checkout, operational limits, rollback, migration and troubleshooting. Run examples against the current revision, verify links and update the change log. Keep examples free of credentials and private data.
