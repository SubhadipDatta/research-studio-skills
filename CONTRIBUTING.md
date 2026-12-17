# Maintaining the public beta

Use a minimal synthetic example for public issues and pull requests. Include the host version, operating system, mode, expected behavior and observed result. Remove credentials, session identifiers, raw logs and private media. Never post sensitive security reports in a public issue.

Keep the repository as the source of truth. Edit skill sources here and deploy a checked copy after tests. Do not develop inside a live skills directory.

1. Reproduce the user task with a public or synthetic example. Identify the expected skill, evidence, output and a likely failure.
2. Edit the owning workflow. Keep descriptions specific, supporting files relative and helpers optional. Document why a cross-skill handoff is needed. Update the source record for new design references.
3. Update tests, examples and the installation manual for changed behavior. If the skill count changes, update the intentional count check, tests and catalog together.
4. Run the [verification procedure](docs/TESTING.md). Record misses, unsupported hosts and limits alongside successes.
5. Update VERSION and CHANGELOG.md for a release. Review the exact staged paths, push main only with authorization, and verify the installed copy.

Never add model credentials, private research, unpublished user documents, full web traces or machine-specific configuration. Confirm rights before copying external material. Report security concerns privately to the repository owner.
