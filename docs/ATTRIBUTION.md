# Attribution, rights and release review

[Per-skill catalog](SKILLS.md) · [Source index](SOURCES.md) · [File register](source-register.csv) · [Third-party notices](../THIRD-PARTY-NOTICES.md) · [Ethics workflow](../skills/ethics-human-rights/SKILL.md)

## What travels with each skill

Each SKILL.md declares MIT for the original project material. Its sibling LICENSE preserves the copyright and permission notice. Open references/credits.md in the same folder for design inputs, methods and use restrictions, even after a standalone export. For example, [decision analysis](../skills/decision-analysis/references/credits.md) credits a noncommercial planning reference. Its underlying files are excluded from the MIT distribution. [Physics](../skills/physics-modeling/references/credits.md) cites scientific methods directly. A linked textbook, dataset, article or tool keeps its own terms.

## Who contributed what

Research Studio Skills was developed with AI assistance for drafting, synthesis, implementation, testing and documentation. AI assistance can obscure source history. Project maintainers are responsible for checking factual claims, provenance and rights. No assertion is made that every generated phrase attracts copyright. Report specific contributions and follow the applicable institution and venue rules for disclosure.

Credit identifiable creators and the primary work for any specific idea, method, design, dataset or interpretation that materially influenced the output, including paraphrases. Cite a collection separately if it shaped selection. A repository owner identifies a project and may differ from the individual authors. Preserve named author and contributor notices when reusing work. Do not invent contributors, imply endorsement or cite uninspected material as read.

| Relationship | Record before distribution |
|---|---|
| Candidate only | Identify the option considered and any exclusion. Keep its files outside the package. |
| Design or method reference | Describe the relevant idea and cite the source. Write the workflow independently. |
| Quotation, adaptation or incorporation | Identify the exact passage or component, creator, version, date, terms, permission or other applicable basis, changes and inherited notices. Confirm compatibility and include required notices in every affected package. |
| Unclear or restricted | Keep the material out until resolved. Continue with an independent implementation or an authorized substitute. |

## Evidence and limits

The 17 December 2026 review of 0.3.0-beta.1 compared **70 identified upstream skill files from 29 repositories** against 96 tracked project files excluding LICENSE. The original 15 workflows had 68 distinct design sources, with two used twice. Two additional Kalaris candidates were examined. External methods, standards and other websites are cataloged separately. The register records source and license evidence as distinct Git blob IDs. A blob identifies content, not its author or the date license terms took effect. Links may move.

The review indexed runs of five lowercase Unicode alphanumeric tokens and extended matching sequences. Both matches of ten or more tokens were URLs in documentation. No such sequence appeared in the skill text or helper code. A separate structural review of the two noncommercial references found different workflows. This screen has no legal threshold and cannot detect every paraphrase, translation, structural similarity or omitted influence. New credits intentionally reproduce bibliographic identifiers. See [test results](BENCHMARKS.md) for the scope of current checks.

- **38 of 70** files supplied license metadata. Missing metadata does not imply unrestricted use. Four projects provided README declarations as the evidence examined. Verify actual file terms before reuse.
- **Two CC BY-NC-SA 4.0 references** concern competitor research and roadmaps. Keep them as references only. Credit does not remove noncommercial or share-alike conditions.
- **Mixed terms** occur across K-Dense skill files and NVIDIA materials. Review MapLibre and Kalaris inherited notices. A top-level project license alone cannot settle all file permissions.
- License evidence dates refer to the recorded review. Confirm historical and current terms, dependencies, assets and third-party services separately when use changes. Neither a citation nor a passing automated check confers legal clearance.

## Required release review

1. Compare every changed workflow and its inputs with the last tested version. Record creators where known, the title, version or stable locator, access date, relevant contribution and relationship. For skill files update the register and source index together. For methods use the appropriate annotated source section.
2. Review changed sources at the recorded version and the proposed use. Resolve file-specific terms and notice chains. Check quotations, translated or close paraphrases, distinctive structure, example assets and copied code. Record exclusions. Block affected distribution for unresolved imports.
3. Check consent, data minimization, accessibility, potential exclusion and remedies when people are affected. Record decisions without publishing private approvals or raw conversations. Keep the AI contribution statement accurate.
4. Run `python tools/credits.py` from the root after bibliography changes. Review the resulting diff and run [all checks](TESTING.md). The generator rebuilds the credits pages from the catalog, source index and register. Keep additional method mappings in [the generator](../tools/credits.py). Edit inputs, then regenerate. New references require review of the expected inventory in [attribution tests](../tests/test_attribution.py).
5. Verify extracted archives, any installed copies, release notes and the publication target. Record the scope, exceptions and test evidence in the benchmark log. Keep the original notices and document changes. After pushing, compare the remote commit with the tested checkout. If a problem emerges, stop affected distribution where authorized, preserve evidence, investigate the report and publish a correction when authorized.

For source and licensing guidance see [the annotated references](SOURCES.md#attribution-and-license-review). For an attribution correction identify the affected file, earlier work, stable evidence and requested correction. Use a private channel for sensitive evidence.
