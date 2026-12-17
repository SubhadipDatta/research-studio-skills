# Compatibility and limits

See the [installation manual](INSTALLATION.md) for commands and current host references.

| Environment | Evidence for this preview |
|---|---|
| Windows OpenCode Desktop bundled CLI and shared service | Deployed, catalog checked, optional routing hook and Qwen Plan and Build probes. Desktop window interactions were not automated. |
| Claude Code, Codex, Gemini CLI, VS Code Copilot, Antigravity and Cursor | Folder layouts documented. No live client tests. |
| Claude.ai, Claude Desktop and eligible ChatGPT workspaces | Archive structure checked locally. Account, workspace policy and accepted import formats vary. No upload performed. |
| Other chat tools | Manual use of reviewed instructions only unless the host supports Agent Skills. |
| Python 3.11+ | Local helpers. See the [test record](BENCHMARKS.md) for the tested runtime. |

The OpenCode integration recommends skill IDs. The host model still chooses whether to load a skill. Folder or ZIP installation in other clients does not install the OpenCode helper. A host can restrict network, local folders, helper execution or writable formats. Access to a search tool does not imply access to Google Scholar, Scopus or full articles. No model, database subscription or Office application is included. Tool names and model availability vary across hosts. Use the [catalog](SKILLS.md) as a fallback if automatic selection misses.
