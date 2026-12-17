# Sources and design provenance

This index covers the external references linked throughout the v0.4.0-beta.1 Markdown guides. The original 15 skill sections cite **68 distinct upstream files from 29 GitHub repositories**. Two files inform more than one skill, giving 70 entries. To connect a user request to a source, start with the [skill catalog](SKILLS.md). For the implementation, see [the component guide](ARCHITECTURE.md).

- [Research methods and bibliometrics](#research-methods-and-bibliometrics)
- [Host installation and compatibility](#host-installation-and-compatibility)
- [Document tools and debugging](#document-tools-and-debugging)
- [Live search examples](#live-search-examples)
- [Technical standards](#standards-and-technical-references) and [OpenCode integration](#opencode-v2-integration)

These are design references examined during selection. Each link identifies the upstream repository owner, project and file. The hexadecimal value identifies the Git file blob reviewed, not a commit or a license grant. Links to branches can move. The workflows here were written independently. No external skill is downloaded at runtime.

Discovery directories included [AwesomeSkill](https://awesomeskill.ai/), [MD Skills](https://www.mdskills.ai/), [Agentic Skills](https://agenticskills.io/), [SkillsLLM](https://skillsllm.com/), [MCP Servers](https://mcpservers.org/agent-skills) and [skills.sh](https://skills.sh/). Directory rank was not evidence of reliability. The sources below reflect the selected design inputs, not an endorsement of every capability or installation command.

## Ethics and human rights

The guidance distinguishes the status of each instrument. For legal applications verify the current local text, actor, time and jurisdiction. Review date for these references was 17 December 2026.

- [United Nations, Universal Declaration of Human Rights](https://www.un.org/en/about-us/universal-declaration-of-human-rights) (1948), arts. 1–2, 12, 19 and 27. A declaration informing dignity, equality, privacy, expression and participation in science and culture.
- [United Nations, International Covenant on Civil and Political Rights](https://www.ohchr.org/sites/default/files/ccpr.pdf) (1966), arts. 2, 7, 17, 19 and 26. Treaty duties for states parties include protections concerning remedy, experimentation, privacy, expression and equality. Consult the [UN Treaty Collection status and reservations](https://treaties.un.org/pages/ViewDetails.aspx?chapter=4&mtdsg_no=IV-4&src=TREATY) and domestic implementation.
- [United Nations, Convention on the Rights of Persons with Disabilities, art. 9](https://www.un.org/development/desa/disabilities/convention-on-the-rights-of-persons-with-disabilities/article-9-%20accessibility.html) (2006). Accessible information, technology and services under state-party obligations.
- [UN Guiding Principles on Business and Human Rights](https://documents.un.org/api/symbol/access?l=en&s=a%2Fhrc%2F17%2F31&t=pdf) (2011), annex, principles 17–22 and 29–31. Guidance on due diligence, remediation and grievance mechanisms.
- [National Commission, Belmont Report](https://www.hhs.gov/ohrp/regulations-and-policy/belmont-report/read-the-belmont-report/index.html) (1979), parts B and C. US research ethics framework for respect, benefits and harms, fair selection and consent.
- [Office of Research Integrity, guidelines on avoiding plagiarism](https://ori.hhs.gov/28-guidelines-glance-avoiding-plagiarism) for credit, quotation and paraphrase.
- [Creative Commons BY-NC-SA 4.0 legal code](https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode.en), sections 1–3, and [Creative Commons FAQ](https://creativecommons.org/faq/) on distinguishing independent items in collections from adaptations.

## Attribution and license review

The [file register](source-register.csv) identifies 68 design references and two additional Kalaris candidate files. Each row gives owner and project, reviewed Git blob, topic, use, license evidence and review date. The [audit procedure](ATTRIBUTION.md) distinguishes intellectual credit from permission. See the [MIT terms](https://opensource.org/license/mit), [Creative Commons BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), [US Copyright Office explanation of expression and methods](https://www.copyright.gov/help/faq/faq-protect.html) and [GitHub licensing guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository). These are reference links. No rights in external publications are conveyed.

Inherited notices warrant separate review, including [MapLibre](https://github.com/maplibre/maplibre-agent-skills/blob/main/NOTICE) and [Kalaris](https://github.com/KalarisLabs/research-agent-skills/blob/main/THIRD_PARTY_NOTICES.md).

### Repository license evidence

The evidence links may move. The register preserves the corresponding Git file identities at review.

- [AlterLab-IEU/AlterLab-Academic-Skills](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/main/LICENSE) · MIT (License file)
- [Getty/skills](https://github.com/Getty/skills/blob/main/LICENSE) · Artistic-2.0 (License file)
- [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/LICENSE.md) · MIT (License file)
- [KalarisLabs/research-agent-skills](https://github.com/KalarisLabs/research-agent-skills/blob/main/LICENSE) · MIT (License file)
- [Meghshyams/Production-Readiness](https://github.com/Meghshyams/Production-Readiness/blob/main/LICENSE) · MIT (License file)
- [NVIDIA/skills](https://github.com/NVIDIA/skills/blob/main/README.md) · Apache-2.0 for code and CC BY 4.0 for documentation (README)
- [ShaishavMaisuria/research-paper-lifecycle-skills](https://github.com/ShaishavMaisuria/research-paper-lifecycle-skills/blob/main/LICENSE) · Apache-2.0 (License file)
- [TerraLabAI/geoai-skills](https://github.com/TerraLabAI/geoai-skills/blob/main/LICENSE) · MIT (License file)
- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/main/LICENSE) · MIT (License file)
- [addyosmani/web-quality-skills](https://github.com/addyosmani/web-quality-skills/blob/main/LICENSE) · MIT (License file)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/main/LICENSE) · MIT (License file)
- [aicodedecode/awesome-muse-skills](https://github.com/aicodedecode/awesome-muse-skills/blob/main/LICENSE) · MIT (License file)
- [biocheming/literature-research](https://github.com/biocheming/literature-research/blob/main/README.md) · MIT (README)
- [deanpeters/Product-Manager-Skills](https://github.com/deanpeters/Product-Manager-Skills/blob/main/LICENSE) · CC BY-NC-SA 4.0 (License file)
- [dsebastien/ai-skill-scholar](https://github.com/dsebastien/ai-skill-scholar/blob/main/LICENSE) · MIT (License file)
- [magnus919/agent-skills](https://github.com/magnus919/agent-skills/blob/main/LICENSE.md) · MIT (License file)
- [maplibre/maplibre-agent-skills](https://github.com/maplibre/maplibre-agent-skills/blob/main/LICENSE.md) · MIT (License file)
- [mejbaurbahar/software-tester-skills](https://github.com/mejbaurbahar/software-tester-skills/blob/main/LICENSE) · MIT (License file)
- [microsoft/ResearchStudio](https://github.com/microsoft/ResearchStudio/blob/main/LICENSE) · MIT (License file)
- [microsoft/cat-agent-skills](https://github.com/microsoft/cat-agent-skills/blob/main/LICENSE) · MIT (License file)
- [neuromechanist/research-skills](https://github.com/neuromechanist/research-skills/blob/main/LICENSE) · BSD-3-Clause (License file)
- [peterbamuhigire/proposal-skills](https://github.com/peterbamuhigire/proposal-skills/blob/main/LICENSE) · MIT (License file)
- [phuryn/pm-skills](https://github.com/phuryn/pm-skills/blob/main/LICENSE) · MIT (License file)
- [posit-dev/skills](https://github.com/posit-dev/skills/blob/main/LICENSE) · MIT (License file)
- [r-iki/embedded-systems-kit](https://github.com/r-iki/embedded-systems-kit/blob/main/LICENSE) · MIT (License file)
- [smallnest/crawl4ai-skill](https://github.com/smallnest/crawl4ai-skill/blob/master/README.md) · MIT (README)
- [stephenrogan/leadership-skills](https://github.com/stephenrogan/leadership-skills/blob/main/LICENSE) · MIT (License file)
- [testland/qa](https://github.com/testland/qa/blob/main/LICENSE) · MIT (License file)
- [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills/blob/main/README.md) · MIT (README)

## Research planning and methodology

Join work breakdown with sampling, ethics, qualitative methods and open-science checks.

- [addyosmani/agent-skills/skills/planning-and-task-breakdown](https://github.com/addyosmani/agent-skills/blob/main/skills/planning-and-task-breakdown/SKILL.md) · `a30ecd63ffb7009dc9b4187918fc8838c5697354`
- [AlterLab-IEU/AlterLab-Academic-Skills/skills/research-tools/alterlab-qualitative-methods](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/main/skills/research-tools/alterlab-qualitative-methods/SKILL.md) · `a88f379c30816dfc356a36ba89708f35afb1bb31`
- [AlterLab-IEU/AlterLab-Academic-Skills/skills/research-tools/alterlab-survey-design](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/main/skills/research-tools/alterlab-survey-design/SKILL.md) · `ebe0d6610e4a6ba4ca37bc676ba79c37f9533616`
- [AlterLab-IEU/AlterLab-Academic-Skills/skills/research-tools/alterlab-research-ethics](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/main/skills/research-tools/alterlab-research-ethics/SKILL.md) · `a657779d9d75e7617c7ae71a815043fb6394e307`
- [AlterLab-IEU/AlterLab-Academic-Skills/skills/research-tools/alterlab-open-science](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/main/skills/research-tools/alterlab-open-science/SKILL.md) · `f11f6760a4337f0b578e84637fa1f648c424b41e`
- [AlterLab-IEU/AlterLab-Academic-Skills/skills/research-tools/alterlab-mixed-methods](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/main/skills/research-tools/alterlab-mixed-methods/SKILL.md) · `5144afde02e516ad94f448fe001b884c83af9ff0`
- [microsoft/cat-agent-skills/submissions/education-for-cowork/research-project-brief](https://github.com/microsoft/cat-agent-skills/blob/main/submissions/education-for-cowork/research-project-brief/SKILL.md) · `ada651dbcc3b69876fcb391946418eb9442b34c9`

## Research discovery

Use author and publisher discovery, full-text checks and controlled pagination. Replace API-specific flows with host tools and a local ledger.

- [KalarisLabs/research-agent-skills/skills/fulltext-acquisition](https://github.com/KalarisLabs/research-agent-skills/blob/main/skills/fulltext-acquisition/SKILL.md) · `6c50d0ac2e2e2d2cc34530b7764f765ce64265ae`
- [smallnest/crawl4ai-skill](https://github.com/smallnest/crawl4ai-skill/blob/master/SKILL.md) · `a0d42e780203506ebbf3469391527bdb50e2ad27`
- [dsebastien/ai-skill-scholar/skills/scholar-search](https://github.com/dsebastien/ai-skill-scholar/blob/main/skills/scholar-search/SKILL.md) · `e78f7c98f1bac2487ca296bea9a5c029fb8fd691`
- [microsoft/ResearchStudio/ResearchStudio-Idea/skills/paper_search](https://github.com/microsoft/ResearchStudio/blob/main/ResearchStudio-Idea/skills/paper_search/SKILL.md) · `28c266673e64be022965e08b60b9aff6c6f8e08a`

## Document intelligence

Separate extraction from evidence coverage and require visual inspection.

- [AlterLab-IEU/AlterLab-Academic-Skills/skills/document-tools/alterlab-pdf-explore](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/main/skills/document-tools/alterlab-pdf-explore/SKILL.md) · `7ed6a9b9a2cb484737f3a679775980013ec3b2d5`
- [AlterLab-IEU/AlterLab-Academic-Skills/skills/research-tools/alterlab-pdf-extract](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/main/skills/research-tools/alterlab-pdf-extract/SKILL.md) · `68688b72ecf961f38a83ca82daf1d5e0a0a01673`

## Literature review

Keep study identity, screening, reporting and appraisal distinct.

- [biocheming/literature-research/skills/systematic-screening](https://github.com/biocheming/literature-research/blob/main/skills/systematic-screening/SKILL.md) · `e282c47465954df3c18cedf47b786ff4b8a39d94`
- [KalarisLabs/research-agent-skills/skills/systematic-review-prisma](https://github.com/KalarisLabs/research-agent-skills/blob/main/skills/systematic-review-prisma/SKILL.md) · `d13a0c915d85aeb1cc0d54b0edcc539fb7550bc8`
- [k-dense-ai/scientific-agent-skills/skills/literature-review](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/literature-review/SKILL.md) · `5178dce6419cee412155e7b9dd523d5b2ef703f5`

## Scientific review and argument

Tie objections to claims, evidence and specific reopening tests.

- [aicodedecode/awesome-muse-skills/skills/scientific-argumentation](https://github.com/aicodedecode/awesome-muse-skills/blob/main/skills/scientific-argumentation/SKILL.md) · `01e02c84bc7ec68b15abe7c34b547308cb90d0e8`
- [ShaishavMaisuria/research-paper-lifecycle-skills/skills/verify-claims](https://github.com/ShaishavMaisuria/research-paper-lifecycle-skills/blob/main/skills/verify-claims/SKILL.md) · `3de9e5702d15f0317b4e63cbde29a4340bea1388`
- [aicodedecode/awesome-muse-skills/skills/statistical-review-checklist](https://github.com/aicodedecode/awesome-muse-skills/blob/main/skills/statistical-review-checklist/SKILL.md) · `23d8d8020cbf27044a889d39547476a4b308b5f1`
- [neuromechanist/research-skills/plugins/grant/skills/grant-review](https://github.com/neuromechanist/research-skills/blob/main/plugins/grant/skills/grant-review/SKILL.md) · `c20f00c4f88536c30276ba34d859076c61574c38`
- [AlterLab-IEU/AlterLab-Academic-Skills/skills/writing-tools/alterlab-peer-review](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/blob/main/skills/writing-tools/alterlab-peer-review/SKILL.md) · `577087fad9de94ccc929c4b4f512391204b0eba7`

## Data analysis and statistics

Combine experiment and cohort reasoning with units and uncertainty.

- [phuryn/pm-skills/pm-data-analytics/skills/ab-test-analysis](https://github.com/phuryn/pm-skills/blob/main/pm-data-analytics/skills/ab-test-analysis/SKILL.md) · `58c239714c0e20e19167fcde3d4cd3a608578754`
- [phuryn/pm-skills/pm-data-analytics/skills/cohort-analysis](https://github.com/phuryn/pm-skills/blob/main/pm-data-analytics/skills/cohort-analysis/SKILL.md) · `e2d7b0e9fb83e04d7ff584747efedd4d0701d6fd`
- [K-Dense-AI/scientific-agent-skills/skills/uncertainty-and-units](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/uncertainty-and-units/SKILL.md) · `28bcc333961e29f41681a7b7afdd01f402d54646`
- [magnus919/agent-skills/data-scientist](https://github.com/magnus919/agent-skills/blob/main/data-scientist/SKILL.md) · `95103f81db27c77119847fa2dd450c86aca479ab`

## Software engineering

Connect implementation to API contracts, performance, telemetry and production checks.

- [addyosmani/agent-skills/skills/api-and-interface-design](https://github.com/addyosmani/agent-skills/blob/main/skills/api-and-interface-design/SKILL.md) · `ce58d72ed0ee6568400f36564c94becfaeede717`
- [addyosmani/agent-skills/skills/spec-driven-development](https://github.com/addyosmani/agent-skills/blob/main/skills/spec-driven-development/SKILL.md) · `b96b9f757adcff8c71ab9da3bce638791763a8fa`
- [addyosmani/agent-skills/skills/observability-and-instrumentation](https://github.com/addyosmani/agent-skills/blob/main/skills/observability-and-instrumentation/SKILL.md) · `7cfd593d226bf66bdd557a2f248e6f95780d618e`
- [vercel-labs/agent-skills/skills/react-best-practices](https://github.com/vercel-labs/agent-skills/blob/main/skills/react-best-practices/SKILL.md) · `f5a51b96071cb285913badc2376c2aa56d9124a7`
- [Meghshyams/production-readiness/skills/production-readiness](https://github.com/Meghshyams/Production-Readiness/blob/main/skills/production-readiness/SKILL.md) · `241d5f85ac2a3f460199bc831e140a59220a184d`

## Code review and testing

Keep independent audits for both production and scientific software.

- [aicodedecode/awesome-muse-skills/skills/reviewing-code-for-science](https://github.com/aicodedecode/awesome-muse-skills/blob/main/skills/reviewing-code-for-science/SKILL.md) · `45402c67f31c811ecb06363bc50a2c353470d1d8`
- [addyosmani/agent-skills/skills/code-review-and-quality](https://github.com/addyosmani/agent-skills/blob/main/skills/code-review-and-quality/SKILL.md) · `24607e441094e345150cdf714bc86c11f928d987`
- [posit-dev/skills/posit-dev/review-testing](https://github.com/posit-dev/skills/blob/main/posit-dev/review-testing/SKILL.md) · `f21e21ab6dbdb056cd60660705648583d6b077c1`
- [posit-dev/skills/posit-dev/critical-code-reviewer](https://github.com/posit-dev/skills/blob/main/posit-dev/critical-code-reviewer/SKILL.md) · `0bad586500f2866be6f2f38c2a7cce50bdbbf02a`
- [ShaishavMaisuria/research-paper-lifecycle-skills/skills/test-research-code](https://github.com/ShaishavMaisuria/research-paper-lifecycle-skills/blob/main/skills/test-research-code/SKILL.md) · `a0816d66915a3e3a38d9423a091c4775fc9952ee`

## Design and visualization

Combine layout, responsive web performance and accessibility with chart integrity.

- [posit-dev/skills/posit-dev/describe-design](https://github.com/posit-dev/skills/blob/main/posit-dev/describe-design/SKILL.md) · `903ba1c66b28fa84122f8a95c71fa5e676234d98`
- [posit-dev/skills/shiny/shiny-bslib](https://github.com/posit-dev/skills/blob/main/shiny/shiny-bslib/SKILL.md) · `7d63226eaa347846baaa17b6812c981168bfe5b1`
- [vercel-labs/agent-skills/skills/web-design-guidelines](https://github.com/vercel-labs/agent-skills/blob/main/skills/web-design-guidelines/SKILL.md) · `6e67f6e080d104973fe89a7903464c74d980edca`
- [addyosmani/web-quality-skills/skills/accessibility](https://github.com/addyosmani/web-quality-skills/blob/main/skills/accessibility/SKILL.md) · `22a244430f890fe44cbd7a50590d5cbf8528c77b`
- [addyosmani/web-quality-skills/skills/core-web-vitals](https://github.com/addyosmani/web-quality-skills/blob/main/skills/core-web-vitals/SKILL.md) · `60343a52d1832f89eb0ebf6722f4d150fe806777`

## Geospatial intelligence

Link GIS preparation and sensing to spatial queries, cartography and tiles.

- [MapLibre/maplibre-agent-skills/skills/maplibre-cartography](https://github.com/maplibre/maplibre-agent-skills/blob/main/skills/maplibre-cartography/SKILL.md) · `be19b79bd50ec601f20547e5057d384f3954b9af`
- [TerraLabAI/geoai-skills/skills/remote-sensing](https://github.com/TerraLabAI/geoai-skills/blob/main/skills/remote-sensing/SKILL.md) · `a2d1c7036f6335f55bb2aa85f9234fcba343b7fc`
- [TerraLabAI/geoai-skills/skills/spatial-analysis](https://github.com/TerraLabAI/geoai-skills/blob/main/skills/spatial-analysis/SKILL.md) · `33a451951e0add711578863cc7432d0369823089`
- [TerraLabAI/geoai-skills/skills/spatial-sql](https://github.com/TerraLabAI/geoai-skills/blob/main/skills/spatial-sql/SKILL.md) · `5a0f1b14d0d8b637f3370a4c3a69b14c2d9839c1`
- [MapLibre/maplibre-agent-skills/skills/maplibre-pmtiles-patterns](https://github.com/maplibre/maplibre-agent-skills/blob/main/skills/maplibre-pmtiles-patterns/SKILL.md) · `032ba19311d2cbbffd6ad67c383fdf97168d41d9`
- [terralabai/geoai-skills/skills/gis-data](https://github.com/TerraLabAI/geoai-skills/blob/main/skills/gis-data/SKILL.md) · `e4054ec390fd007e043872a72057bb213ba2ca57`
- [terralabai/geoai-skills/skills/qgis](https://github.com/TerraLabAI/geoai-skills/blob/main/skills/qgis/SKILL.md) · `0fce9426d60a0690ea3e33aa29412cefd3008d6b`

## IoT and embedded engineering

Join firmware, sensor and network testing in a fault-oriented workflow.

- [magnus919/agent-skills/esp32-development](https://github.com/magnus919/agent-skills/blob/main/esp32-development/SKILL.md) · `618d9d82dab0a79b2ec1dc317e53cf9455fc846f`
- [r-iki/embedded-systems-kit/skills/embedded-firmware-drivers](https://github.com/r-iki/embedded-systems-kit/blob/main/skills/embedded-firmware-drivers/SKILL.md) · `9531eea9d64aa6d7b8d4463eb37fea7bebd2c7ef`
- [mejbaurbahar/software-tester-skills/skills/iot-embedded-testing](https://github.com/mejbaurbahar/software-tester-skills/blob/main/skills/iot-embedded-testing/SKILL.md) · `a6d4e879e23ab0bf0ccec6e9f1e2e746cb0feda2`
- [Getty/skills/smart-home/smart-home-esphome-mqtt](https://github.com/Getty/skills/blob/main/smart-home/smart-home-esphome-mqtt/SKILL.md) · `6095e09da53e4c20b06f03483293711e4788757c`
- [testland/qa/plugins/qa-realtime-protocols/skills/mqtt-tests](https://github.com/testland/qa/blob/main/plugins/qa-realtime-protocols/skills/mqtt-tests/SKILL.md) · `0307b5568bfb26cd38fef56013d62b6e998c5b92`

## Research writing

Link scientific argument, submission hygiene and work plans.

- [aicodedecode/awesome-muse-skills/skills/scientific-argumentation](https://github.com/aicodedecode/awesome-muse-skills/blob/main/skills/scientific-argumentation/SKILL.md) · `01e02c84bc7ec68b15abe7c34b547308cb90d0e8`
- [ShaishavMaisuria/research-paper-lifecycle-skills/skills/anonymize-paper](https://github.com/ShaishavMaisuria/research-paper-lifecycle-skills/blob/main/skills/anonymize-paper/SKILL.md) · `c3f0d276b4bbbd4d0dc9828a805ef56f4e8d6d79`
- [peterbamuhigire/proposal-skills/skills/pipeline/08-work-plan](https://github.com/peterbamuhigire/proposal-skills/blob/main/skills/pipeline/08-work-plan/SKILL.md) · `aaa5f2ac590c8716735cab449f7ef942932ebe0c`

## Market and product research

Join sizing and competitor research with behavior-based validation.

- [phuryn/pm-skills/pm-market-research/skills/market-sizing](https://github.com/phuryn/pm-skills/blob/main/pm-market-research/skills/market-sizing/SKILL.md) · `58cc6c2de00e10cbdc94d976448812a7c6a79feb`
- [phuryn/pm-skills/pm-product-discovery/skills/interview-script](https://github.com/phuryn/pm-skills/blob/main/pm-product-discovery/skills/interview-script/SKILL.md) · `7ec574e0d107507cb6c1926d2620e2ac822c00b6`
- [phuryn/pm-skills/pm-product-discovery/skills/prioritize-assumptions](https://github.com/phuryn/pm-skills/blob/main/pm-product-discovery/skills/prioritize-assumptions/SKILL.md) · `bf7ed8a8ba9522cba14a7d5d0080fcfb69282e6b`
- [phuryn/pm-skills/pm-product-discovery/skills/opportunity-solution-tree](https://github.com/phuryn/pm-skills/blob/main/pm-product-discovery/skills/opportunity-solution-tree/SKILL.md) · `d62668118be00de5626e08488673ec22e7f83491`
- [deanpeters/Product-Manager-Skills/skills/competitive-research-snapshot](https://github.com/deanpeters/Product-Manager-Skills/blob/main/skills/competitive-research-snapshot/SKILL.md) · `80b082f69919143a29ed8440c156bf162fea9ebe`

## Decision analysis

Require downside cases, decision thresholds and review triggers.

- [phuryn/pm-skills/pm-product-discovery/skills/prioritize-assumptions](https://github.com/phuryn/pm-skills/blob/main/pm-product-discovery/skills/prioritize-assumptions/SKILL.md) · `bf7ed8a8ba9522cba14a7d5d0080fcfb69282e6b`
- [phuryn/pm-skills/pm-execution/skills/pre-mortem](https://github.com/phuryn/pm-skills/blob/main/pm-execution/skills/pre-mortem/SKILL.md) · `3fc7007114980219fd024b4f7267af795361fdef`
- [deanpeters/Product-Manager-Skills/skills/roadmap-planning](https://github.com/deanpeters/Product-Manager-Skills/blob/main/skills/roadmap-planning/SKILL.md) · `c3d1579481f7858adeafac76e5d2182cb306c7ea`
- [stephenrogan/leadership-skills/skills/decision-memo](https://github.com/stephenrogan/leadership-skills/blob/main/skills/decision-memo/SKILL.md) · `51e4956a66ce8d8ed167f5a5c05837a687059f31`

## AI and ML engineering

Cover classical baselines, deep learning, model training and controlled serving together.

- [magnus919/agent-skills/ml-engineering](https://github.com/magnus919/agent-skills/blob/main/ml-engineering/SKILL.md) · `5143adb7507d89f37a32615c655ae38e33b0c6c6`
- [affaan-m/ECC/.agents/skills/mle-workflow](https://github.com/affaan-m/ECC/blob/main/.agents/skills/mle-workflow/SKILL.md) · `c91e626f54d60acd2a588f6e513686c5f1710f11`
- [K-Dense-AI/scientific-agent-skills/skills/scikit-learn](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scikit-learn/SKILL.md) · `9e26cff8bd282c523b645719c817c1415e0ddb3f`
- [K-Dense-AI/scientific-agent-skills/skills/pytorch-lightning](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/pytorch-lightning/SKILL.md) · `c34088a4cf9d09210ee10cc4cf101bc11ae2252a`
- [K-Dense-AI/scientific-agent-skills/skills/transformers](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/transformers/SKILL.md) · `96348190164b67fbe2f565d48f2bb5942deb587a`
- [NVIDIA/skills/skills/tao-finetune-huggingface-model](https://github.com/NVIDIA/skills/blob/main/skills/tao-finetune-huggingface-model/SKILL.md) · `67e944eaf79173d0b6c0f6a3c5427b7f4238bde3`

## Standards and technical references

- The package follows the [Agent Skills specification](https://agentskills.io/specification) and OpenCode's [skill discovery](https://opencode.ai/docs/skills/), [agent modes](https://opencode.ai/docs/agents/) and [instruction loading](https://opencode.ai/docs/rules/).
- The review checklists draw on [PRISMA 2020](https://www.prisma-statement.org/prisma-2020) and the [Cochrane Handbook](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current). Select the relevant disciplinary extension for actual studies.
- The pixel example follows [USGS scaling](https://www.usgs.gov/faqs/how-do-i-use-a-scale-factor-landsat-level-2-science-products) and [QA bits](https://www.usgs.gov/landsat-missions/landsat-collection-2-quality-assessment-bands). See [GeoJSON](https://www.rfc-editor.org/rfc/rfc7946) for export.
- See [WCAG 2.2](https://www.w3.org/TR/WCAG22/) for accessibility and [scikit-learn pitfalls](https://scikit-learn.org/stable/common_pitfalls.html) for leakage tests.
- The [debugging guide](../skills/software-engineering/references/debugging.md) links to Git, Python, Chrome DevTools, GitHub and Stack Overflow. See [compatibility](COMPATIBILITY.md) for host documentation.

## OpenCode v2 integration

For the 0.1.1 selection hook, consult the [server plugin lifecycle and context hook](https://opencode.ai/docs/build/plugins/server), [plugin discovery](https://opencode.ai/docs/plugins/), the [v2.5.1 session interface](https://github.com/anomalyco/opencode/blob/v2.5.1/packages/plugin/src/promise/session.ts) and [v2.5.1 plugin interface](https://github.com/anomalyco/opencode/blob/v2.5.1/packages/plugin/src/promise/plugin.ts). The host owns skill resolution and permission checks. The local helper suggests an ID without embedding any skill body or changing permissions.

## Additional workflows

- For document voice and creative direction see [Google's audience guidance](https://developers.google.com/tech-writing/one/audience), [technical tone](https://developers.google.com/style/tone), [Penn State's presentation method](https://writing.engr.psu.edu/assertion_evidence_EA.html) and [Nature's figure panel guide](https://research-figure-guide.nature.com/figures/building-and-exporting-figure-panels/). These provide alternatives to compare against a user's brief.
- For editable design exchange see [Canva PowerPoint import](https://www.canva.com/en_gb/help/powerpoint-import/) and [draw.io formats](https://www.drawio.com/doc/faq/save-file-formats).
- For concurrency and integration see [MCP architecture](https://modelcontextprotocol.io/docs/learn/architecture), [Python pools](https://docs.python.org/3/library/concurrent.futures.html), [R clusters](https://stat.ethz.ch/R-manual/R-devel/library/parallel/html/clusterApply.html) and [MATLAB parfor](https://www.mathworks.com/help/parallel-computing/parfor.html).

## Research methods and bibliometrics

- **Selection and reporting.** Use the [PRISMA 2020 flow templates](https://www.prisma-statement.org/prisma-2020-flow-diagram) for the relevant review type. The [PRISMA extension for scoping reviews](https://www.prisma-statement.org/scoping) covers scoping review reporting. See the [worked flow](WORKFLOWS.md#prisma-flow-reconciliation) for how to reconcile reports and studies.
- **Science mapping.** The [VOSviewer manual](https://www.vosviewer.com/documentation/Manual_VOSviewer_1.6.20.pdf) and [Biblioshiny](https://www.bibliometrix.org/biblioshiny/) provide background on network and publication analyses. Research Studio uses its own [counting and rendering methods](../skills/literature-review/references/bibliometrics.md). Neither external application is required to run the bundled scripts.

## Host installation and compatibility

Use the [installation manual](INSTALLATION.md) for package-specific steps and [compatibility](COMPATIBILITY.md) for what was tested.

- **OpenCode** uses the [skill discovery rules](https://opencode.ai/docs/skills/) and the [server plugin lifecycle](https://opencode.ai/docs/build/plugins/server).
- **Claude** has separate instructions for [Claude Code](https://code.claude.com/docs/en/skills), [archive structure](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) and [enabling or uploading skills](https://support.claude.com/en/articles/12512180-using-skills-in-claude).
- **OpenAI** documents [Codex skill directories](https://developers.openai.com/codex/skills/) and [ChatGPT workspace availability and upload](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).
- **Other clients** have their own discovery and trust settings. See [VS Code](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference), [Gemini CLI](https://geminicli.com/docs/cli/skills/), [Antigravity](https://antigravity.google/docs/skills/) and [Cursor](https://cursor.com/docs/context/skills).

## Document tools and debugging

- **Document intake** uses [pdfplumber](https://github.com/jsvine/pdfplumber), [python-docx](https://github.com/python-openxml/python-docx), [openpyxl](https://openpyxl.readthedocs.io/en/stable/), [python-pptx](https://python-pptx.readthedocs.io/en/latest/) and [Pillow](https://github.com/python-pillow/Pillow) by format. [Tesseract](https://github.com/tesseract-ocr/tesseract) is a separate optional OCR executable. [ReportLab](https://www.reportlab.com/opensource/) creates the synthetic PDF test fixture. Check [dependencies](../requirements-documents.txt) and [third-party notices](../THIRD-PARTY-NOTICES.md).
- **Debugging** starts with a [minimal reproducible example](https://stackoverflow.com/help/minimal-reproducible-example). Check [upstream issues](https://docs.github.com/en/search-github/searching-on-github/searching-issues-and-pull-requests) against local evidence using [Python pdb](https://docs.python.org/3/library/pdb.html), [Chrome DevTools](https://developer.chrome.com/docs/devtools/javascript/) or [Git bisect](https://git-scm.com/docs/git-bisect/). See the [workflow](../skills/software-engineering/references/debugging.md).

## Live search examples

The [historical benchmark](BENCHMARKS.md) discusses a [2026 East Kolkata Wetlands paper](https://www.mdpi.com/2073-4441/18/6/672) and a [2021 Kolkata wetland study](https://doi.org/10.1016/j.crsust.2021.100066). These were retrieval examples. They do not establish comprehensive coverage or substitute for a project's own evidence ledger. The JSON examples in the repository are synthetic.

## Documentary production

The new workflows and local helpers are original implementations. These references informed the methods. They are separate from the upstream skill-file count.

- [Documentary Accountability Working Group framework](https://www.docaccountability.org/framework) for participant care and accountability.
- [W3C accessible audio and video](https://www.w3.org/WAI/media/av/) and [WebVTT](https://www.w3.org/TR/webvtt1/) for alternatives, subtitles and timed cues.
- [FFmpeg filters](https://ffmpeg.org/ffmpeg-filters.html) for trimming, padding, mixing and concatenating video and [PyAV](https://pyav.org/docs/stable/) for stream inspection.

## Animation and motion graphics

- [Blender Grease Pencil animation tools](https://docs.blender.org/manual/en/latest/grease_pencil/animation/tools.html) and [Manim](https://docs.manim.community/en/stable/) for optional artist and code workflows.
- [Pillow drawing](https://pillow.readthedocs.io/en/stable/reference/ImageDraw.html), [NumPy cross products](https://numpy.org/doc/stable/reference/generated/numpy.cross.html) and [imageio-ffmpeg](https://github.com/imageio/imageio-ffmpeg) for frames, surface shading and local encoding.
- [Graphic design basics](https://helpx.adobe.com/si/express/how-to/graphic-design-basics.html) supplements the original design references for poster hierarchy and composition.

## Search integration

The [OpenCode 2.5.1 Parallel provider](https://github.com/anomalyco/opencode/blob/v2.5.1/packages/core/src/plugin/websearch/parallel.ts) explains the external search tool shown in the WRF case. A generic failure cannot identify the provider-side cause. See the [test record](BENCHMARKS.md).

## Review of candidate collections

Evaluated as design references. No external skill text, scripts, templates or bulk installations were imported. Direct links may change. SHA values below identify the specific README or skill file reviewed.

| Source | Useful idea | Decision and limits |
|---|---|---|
| [Kalaris Labs catalog](https://github.com/kalarislabs/research-agent-skills), README `f2277a58665a59472992e6f840f371deb9a7140d` | Separate evidence checking from drafting. Compare assumptions and effect estimates. | Examined [statistics](https://github.com/KalarisLabs/research-agent-skills/blob/main/skills/statistical-analysis/SKILL.md) (`c0c96707ba35bc35ee00e6395dae29ecbed62d9d`) and [citation verification](https://github.com/KalarisLabs/research-agent-skills/blob/main/skills/citation-verification/SKILL.md) (`337c8325cdeed7b5449591a656e425abf9330e80`). The latter requires external APIs and was excluded. The catalog describes MIT terms and separate third-party terms. |
| [GoekeLab genomic skills directory](https://github.com/GoekeLab/awesome-genomic-skills), README `c2d47e1cb3e207e1441fd980c3805bce20b724bc` | Separate workflow guidance, connected tools and benchmarks. | Added summary interpretation and provenance checks. No external server, executable workflow or private data transfer. Each linked project needs its own review. |
| [Antigravity skills topic](https://github.com/topics/antigravity-skills) | Compare how general collections organize discovery. | Topic membership and stars do not establish peer review, compatibility or license. Use targeted routing tests. |
| [AgenticSkills directory](https://agenticskills.io/skills) | Compare task descriptions across hosts. | No ranking was treated as scientific validation. Excluded managed research services and overlapping bundles. |

## Mathematical methods

[OpenStax Precalculus](https://openstax.org/details/books/precalculus-2e) for domains and trigonometry, [MIT single-variable calculus](https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/) for differentiation and integration and [MIT linear algebra](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/) for matrix methods.

## Advanced physics

[NIST fundamental constants](https://physics.nist.gov/cuu/Constants/) for units and values, [MIT quantum physics](https://ocw.mit.edu/courses/8-04-quantum-physics-i-spring-2016/) for state and measurement concepts and [NASA energy balance](https://www.grc.nasa.gov/www/k-12/airplane/thermo1.html) for first-law conventions.

## Astronomy and dynamics

[JPL Horizons manual](https://ssd.jpl.nasa.gov/horizons/manual.html) for frames, times and observer conventions. [Astropy space motion](https://docs.astropy.org/en/stable/coordinates/apply_space_motion.html) for epoch propagation and radial velocity assumptions.

## Classical engineering

[MIT Solid Mechanics](https://ocw.mit.edu/courses/1-050-solid-mechanics-fall-2004/) for equilibrium, loading and material response. [NASA thermodynamics](https://www.grc.nasa.gov/www/k-12/airplane/thermo1.html) for energy accounting. These are educational references. Verify the specific codes applicable to an actual installation.

## Quantum computing

[IBM quantum information course](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information) for states and measurements. [Qiskit bit ordering](https://quantum.cloud.ibm.com/docs/en/guides/bit-ordering) for interpreting registers. Local examples require no cloud account.

## Bioinformatics and genomics

[EMBL-EBI introductory bioinformatics](https://www.ebi.ac.uk/training/online/courses/introductory-bioinformatics-pathway/) and [functional genomics](https://www.ebi.ac.uk/training/online/courses/functional-genomics-introduction-embl-ebi-resource/) provide the domain context. [NHGRI association studies](https://www.genome.gov/about-genomics/fact-sheets/Genome-Wide-Association-Studies-Fact-Sheet) and [genomic privacy](https://www.genome.gov/about-genomics/policy-issues/Privacy) inform interpretation and handling of published summaries.

## Literature and history

[Library of Congress primary source guide](https://memory.loc.gov/static/programs/teachers/getting-started-with-primary-sources/documents/Analyzing_Primary_Sources.pdf), [American Historical Association standards](https://www.historians.org/resource/statement-on-standards-of-professional-conduct/) and [UW–Madison close reading](https://writing.wisc.edu/handbook/academicwriting/closereading/) inform source criticism, context and interpretation.

## Advanced statistical inference

[NIST statistical methods](https://www.itl.nist.gov/div898/handbook/) for design and diagnostics. [Stan predictive checks](https://mc-stan.org/docs/stan-users-guide/posterior-predictive-checks.html) for model criticism. See the [advanced guide](../skills/data-analysis/references/advanced-statistics.md).

## HTML search and software terms

The optional tool uses the [OpenCode server plugin interface](https://opencode.ai/docs/build/plugins/server) for registration, cancellation and permission checks. Live flood probes checked the publisher pages for [Xiang et al.](https://hess.copernicus.org/articles/29/7217/2025/) and [Zhang et al.](https://hess.copernicus.org/articles/29/5955/2025/). Search sites and models are external services, not distributed dependencies.

See [the MIT text](https://opensource.org/license/mit) and [FFmpeg legal information](https://ffmpeg.org/legal.html). Package records for [PyAV](https://pypi.org/project/av/), [imageio-ffmpeg](https://pypi.org/project/imageio-ffmpeg/), [NumPy](https://pypi.org/project/numpy/), [Pillow](https://pypi.org/project/Pillow/), [ReportLab](https://pypi.org/project/reportlab/), [openpyxl](https://pypi.org/project/openpyxl/), [python-pptx](https://pypi.org/project/python-pptx/), [python-docx](https://pypi.org/project/python-docx/) and [pdfplumber](https://pypi.org/project/pdfplumber/) supplement the [notices](../THIRD-PARTY-NOTICES.md).

Host checks also used [Qwen Code skills](https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/), [Claude Skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude) and [ChatGPT workspace eligibility](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).
