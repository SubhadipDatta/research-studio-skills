# Compatibility and limits

**Portability applies to the Markdown instructions.** Each of the 25 folders uses a matching lowercase ID and SKILL.md with a concise name, description and MIT license field. Optional references and scripts use relative paths. Each package also contains LICENSE and references/credits.md. Keep both even when a host ignores optional metadata. The host decides whether it can discover a folder, execute code, visit a website or install a plugin. The [manual](INSTALLATION.md) describes these as separate steps.

| Host | What to install | Evidence for this beta |
|---|---|---|
| OpenCode Desktop on Windows | Research Studio group. Optionally add the matching guide and JavaScript integration. | Tested on OpenCode 2.6.1 via the bundled CLI and shared service with NVIDIA Qwen, Plan and Build. No Desktop UI automation. |
| OpenCode on macOS or Linux | Same Markdown. Use the host config directory. | Portable layout and commands documented. No live OS test. |
| [Claude Code](https://code.claude.com/docs/en/skills) | Individual folders in .claude/skills or the personal equivalent. | Documented interface. No live client test. |
| [Claude on the web or desktop](https://support.claude.com/en/articles/12512180-use-skills-in-claude) | Upload individual ZIPs if enabled. | ZIP structure tested locally. Availability depends on account, execution and workspace settings. |
| [ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) | Use the Skills upload option in an eligible workspace. | Documented for eligible Business, Enterprise, Healthcare and Edu users. Access, scanning, supported file types and admin approval vary. No account upload tested. |
| [Qwen Code](https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/) | Individual .qwen/skills folders. Check /skills. | Documented interface. The Qwen model was tested in OpenCode. Qwen Code itself remains untested. |
| Qwen chat app and other chat clients | Use native import only if the client explicitly supports it. Otherwise provide reviewed instructions in a chat. | Persistent skill discovery unconfirmed. |
| Codex, VS Code Copilot, Gemini CLI, Antigravity, Cursor | See the [folder locations](INSTALLATION.md) for each host. | Documented destinations only. |
| Mobile apps | Use a supported workspace feature, when available. | Local scripts, folder discovery and plugins unverified. |

## Features that need an execution environment

- Automatic selection is model-dependent. Confirm completed skill events on critical tasks. Use an explicit ID if necessary.
- **literature_scan** and automatic keyword suggestions need the OpenCode integration. Do not install it as a generic plugin in another client. Without it, use permitted background HTML tools and preserve the search log.
- Python helpers, OCR and local media encoding require compatible dependencies and file access. Availability of native wheels and codecs varies by OS and CPU.
- A model provider, index subscription, real-time data feed, clinical service and quantum hardware are not included. Keep sensitive information out of hosted tools. Review the [test record](BENCHMARKS.md).
