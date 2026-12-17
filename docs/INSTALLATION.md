# Installation manual

## Choosing a beta download

For the complete installation use the repository source archive or clone main. It includes [AGENTS.md](../AGENTS.md), the optional OpenCode integration, installers, [skill tree](SKILL-TREE.md), media dependencies list, examples and tests. Keep the full checkout for the installer. It verifies the credit pages against the documentation before exporting. Use the export command below to make 25 individual ZIPs. If using an outer bundle, extract it once and select individual ZIPs. Use the full source for OpenCode.

Use one discovery location per host. All 25 skills work as Markdown instructions. Python 3.11+ is only needed for the installer, local helpers and tests. Use a host that already has an authorized model. No API credentials belong in these files.

## 1. Get the release

For a reproducible beta record the exact commit and use that source archive. For ongoing updates use the main branch. In GitHub Desktop choose **File → Clone repository**, select research-studio-skills, and use a new directory under Documents/GitHub. To register an existing checkout, choose **File → Add local repository** and select its folder. Do not clone over an existing checkout.

```sh
git clone --branch main https://github.com/SubhadipDatta/research-studio-skills.git
cd research-studio-skills
python tools/install.py validate
```

Use python3 on Unix or py -3 on Windows if needed. A GitHub source ZIP is also suitable after extraction. Run commands from the directory containing VERSION. Inspect the files before granting code execution. A GitHub download of the entire repository is not an individual skill upload.

## 2. OpenCode Desktop and CLI

OpenCode discovers grouped skills under the same configuration home for Desktop and CLI when both use the same profile. You can run either client independently. The following commands install a verified copy and check file hashes.

```sh
python tools/install.py install
python tools/install.py check
```

Default destination on Windows is `%USERPROFILE%\.config\opencode\skills\Research Studio`. On macOS and Linux it is `~/.config/opencode/skills/Research Studio`. The installer respects XDG_CONFIG_HOME. For a custom directory use --parent with the actual skills directory. For **project only** use both commands with `--parent .opencode/skills` from the desired project and an absolute path to the installer. Avoid a duplicate personal installation.

Manual installation works without Python. Create the Research Studio group in the selected skills directory. Copy the 25 subfolders from [skills](../skills) into it. The group itself must have no SKILL.md. The final path should end with `Research Studio/research-discovery/SKILL.md`. Never copy the repository into the plugins directory.

### Automatic skill selection in OpenCode v2

The root [AGENTS.md](../AGENTS.md) maps common requests to all 25 IDs. The identical [integration copy](../integrations/opencode/AGENTS.md) and [small JavaScript helper](../integrations/opencode/research-studio.js) support automatic selection in Plan and Build. The routing hook runs locally. The optional literature_scan tool makes permission-checked requests to public HTML pages when called. Read [the scope and data flow](SEARCH.md) before enabling the integration. If network access is unsuitable, install only the skill folders. Review it as executable code. The portable skills still work without this integration.

For a **fresh global installation** use these additional commands after installing the skills.

```sh
python tools/install.py routing
python tools/install.py check-routing
```

The opt-in step adds AGENTS.md and plugins/research-studio.js to the global OpenCode config. It stops on a different existing file or potential fallback CLAUDE.md conflict. To keep custom rules, review the guide, merge the relevant sections yourself and copy just the JavaScript file into the plugins folder. The byte comparison in check-routing is for an exact managed copy. For a manual merge run the skills check and verify the routing cases separately.

For **project only** use the project root AGENTS.md and .opencode/plugins/research-studio.js alongside .opencode/skills. Do not install both project and global copies of the hook. Other hosts can use the Markdown skills and their own instructions. The helper is specific to OpenCode v2.

**Upgrade from any previous beta**. Save the current Research Studio folder and any existing managed AGENTS.md and plugins/research-studio.js outside discovered skill roots. Preserve custom content. Check git status, update the checkout on main and use install and check again. If the previous managed guide and helper were unmodified and backed up, move both aside before running routing. Never replace unrelated rules. For rollback, move the new helper and managed group outside discovered paths and restore the original group and guide. Reload the client after changes.

Run `opencode reload` if supported, or relaunch the app and start a fresh conversation. Use `opencode debug paths` to confirm the active home. Wait for the catalog to refresh. In the tested v2.6.1 runtime the following PowerShell lists IDs only. Desktop bundles may keep opencode-cli.exe inside the application's resources folder. Use its full path with PowerShell's call operator if opencode is absent from PATH.

```powershell
(opencode api GET /api/skill | Out-String | ConvertFrom-Json).data.id
```

Ask “Plan a search for wetland cooling papers from 2020 through 2025.” Inspect tool activity for research-discovery. Switch to Build when you want authorized execution. If activation is missed, ask to load the ID explicitly. Check [OpenCode skills](https://opencode.ai/docs/skills/), [agents](https://opencode.ai/docs/agents/) and [rules](https://opencode.ai/docs/rules/).

## 3. Folder-based hosts

For each target below copy **individual folders** directly into the listed location, leaving SKILL.md and its references together. Use the project location for one workspace or personal for all. Shared roots can affect multiple clients. Check for duplicates before copying. Avoid an extra grouping level outside OpenCode.

| Host | Project path | Personal path | Verify |
|---|---|---|---|
| [Qwen Code](https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/) | .qwen/skills | ~/.qwen/skills | Open /skills to inspect and try /research-discovery |
| [Claude Code](https://code.claude.com/docs/en/skills) | .claude/skills | ~/.claude/skills | Start a fresh session, try /research-discovery and a natural request |
| [Codex CLI, IDE or desktop](https://developers.openai.com/codex/skills/) | .agents/skills | ~/.agents/skills | Reopen workspace, inspect skills and try $research-discovery |
| [VS Code with Copilot](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference) | .github/skills | Use a supported personal location for your agent | Reload window, inspect agent customizations and check the skill event |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | .gemini/skills | ~/.gemini/skills | In a trusted workspace run gemini skills list, start a new session |
| [Antigravity](https://antigravity.google/docs/skills/) | .agents/skills | ~/.agents/skills | Check active workspace and skills, then request an example |
| [Cursor-compatible hosts](https://cursor.com/docs/context/skills) | .cursor/skills | ~/.cursor/skills | Check the current client settings and loaded skills |

Example copying one folder in PowerShell. Change the destination for your client.

```powershell
$root = Join-Path $HOME '.claude\skills'
[void][IO.Directory]::CreateDirectory($root)
$dest = Join-Path $root 'research-discovery'
if (Test-Path -LiteralPath $dest) { throw 'Already installed' }
Copy-Item -LiteralPath .\skills\research-discovery -Destination $dest -Recurse
```

On macOS or Linux the equivalent for a personal Codex installation is

```sh
mkdir -p "$HOME/.agents/skills"
test ! -e "$HOME/.agents/skills/research-discovery" && cp -R skills/research-discovery "$HOME/.agents/skills/"
```

Repeat for desired skills. Keep the host-specific OpenCode guide out of other clients unless you deliberately adapt it.

## 4. Claude.ai and Claude Desktop

Create one ZIP per skill using the command below. Use a new output directory on subsequent runs. Each archive contains one named directory with SKILL.md, LICENSE, references/credits.md and any supporting files. Keep the directory intact. Install ethics-human-rights as well for detailed risk assessment. A standalone workflow retains its own brief check.

```sh
python tools/install.py export --out dist
```

In an eligible Claude workspace enable Skills and code execution if permitted. Open **Plugins → Add → Upload plugin**, select one generated ZIP and enable it. In the older interface use **Customize → Skills → + → Create skill → Upload a skill**. Repeat as needed. Start a chat and inspect activation. See [Claude upload and settings](https://support.claude.com/en/articles/12512180-use-skills-in-claude) and [archive structure](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills).

## 5. ChatGPT

Check [workspace eligibility and skill settings](https://help.openai.com/en/articles/20001066-skills-in-chatgpt). Where available open **Skills → Add → Upload from your computer**. Use a single exported skill in the format accepted by the picker. If it expects a folder, extract the ZIP and select that skill folder. Review the scan and enable the skill for yourself. Do not share a private package with the workspace without permission. In a new chat choose the skill or ask the catalog example and inspect the result. Local scripts need compatible execution tools and dependencies.

If upload is unavailable, a manual, single-chat fallback is to supply one reviewed SKILL.md with its required supporting text as task instructions. It provides no native discovery, installed tools or durable configuration. A ChatGPT account and Codex's local skill directory are separate.

## 6. Optional local document tools

```sh
python -m venv .venv
```

Activate with `.venv\Scripts\Activate.ps1` in PowerShell or `source .venv/bin/activate` in Bash. Then run

```sh
python -m pip install -r requirements-documents.txt
python -m unittest discover -s tests -v
```

For OCR install a local Tesseract binary with appropriate language packs and check `tesseract --list-langs`. A missing binary leaves OCR unverified. The inventory works without OCR for supported text inputs. See [helper documentation](CODE.md).

## 7. Update, troubleshoot or remove

1. Check git status and save local changes. Update with git pull --ff-only on main. Run tests before deploying.
2. Close active tasks. Move the exact installed group to a dated backup **outside all skill roots**. Run install and check again. For manual clients back up only the folders you installed. Keep unrelated files. If the new version fails, move it aside and restore the previous copy.
3. For missing skills check casing, folder depth, name collisions, trust, permissions and profile. Reload after moving or replacing a skill. A stale path may need another reload or a clean client restart. A blocked search or missing model is separate from discovery.
4. To uninstall move the installed folders outside the host roots, move plugins/research-studio.js aside if installed, undo only the Research Studio guidance you added, or disable the individual hosted skills. Restart and confirm their IDs are absent. The source checkout can remain in Documents/GitHub.

## Optional media environment

[Install the local rendering dependencies and run the example](MEDIA.md). For clients that use individual ZIPs, install documentary-production and animation-motion separately and update design-visualization. A text-only client can plan a film or write a shot list. File access, a Python runtime with the optional libraries and an encoder are needed to produce the example MP4. Keep the virtual environment outside all skill roots.

## Verify a portable installation

Install one skill first. With folder-based hosts keep the ID immediately below the documented skills root. For example, use `.qwen/skills/astronomy-dynamics/SKILL.md` in a Qwen Code project. Keep file names and case unchanged. For an upload use one individual archive in a format accepted by the host. Do not upload the full distribution as one skill.

Try “Estimate transverse speed for a star at 10 parsecs with total proper motion 0.1 arcsec/year.” Check for a completed skill load and an answer close to 4.74 km/s. It should distinguish transverse from full space velocity. This verifies one path only. Repeat after changing model, app or OS.

On Windows use PowerShell and a supported local Python. On macOS or Linux use the equivalent shell and Python 3.11+. The JavaScript integration targets OpenCode v2.6.1. The core Markdown does not require Python or Node. [Compatibility and limits](COMPATIBILITY.md) lists the tested combinations. Each exported ZIP carries the MIT license. Preserve [LICENSE](../LICENSE) if redistributing source files.
