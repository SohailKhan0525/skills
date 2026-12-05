# Install from GitHub, without an installer

This repository distributes one portable skill folder, `premium-next-react/`. Keep its `SKILL.md`, references, assets and scripts together. Do not place both the original and a duplicate in two discovery directories. The name in YAML frontmatter must match the folder.

1. Open the GitHub repository (`https://github.com/SohailKhan0525/skills`) and pick a versioned release or a specific commit. Inspect the license, manifest, and any scripts before use.
2. Use a supplied skill-only ZIP, or use GitHub’s source ZIP / `git clone` and extract the named skill directory from `skills/`. A GitHub source ZIP includes its own repository wrapper folder; it is not a skill-upload ZIP.
3. Copy the entire named folder to your platform’s chosen skills directory, or upload a skill-only ZIP on supported web platforms.
4. Start a new agent session or refresh its skills list if needed. Explicitly invoke the skill on the first run; confirm it can read the referenced motion catalog. No package-manager skill installer is required.

| Host | Project scope | Personal scope | Use |
| --- | --- | --- | --- |
| [Codex CLI / IDE extension](https://learn.chatgpt.com/docs/build-skills) | `.agents/skills/` | `~/.agents/skills/` | Type `$premium-next-react` or select it from `/skills`. |
| [ChatGPT Work / desktop](https://learn.chatgpt.com/docs/build-skills) | For a Codex session using a checked-out repo, follow the Codex row. | For the desktop Work skill interface, verify the skill is present in the Skills sidebar before using it. | Type `@` and choose the skill when it appears. Do not assume a local folder is shared with a remote session. |
| [ChatGPT in a browser](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) | Not a local filesystem. | On eligible workspaces: Plugins → Skills → Add → Upload from your computer. If unavailable, use the session-only fallback below. | Name the skill explicitly or select it via `@` if offered. A GitHub URL is not a persistent install. |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | `~/.claude/skills/` | Type `/premium-next-react`. |
| [Claude.ai](https://support.claude.com/en/articles/12512180-use-skills-in-claude) | Not a local filesystem. | Customize → Skills → + Create skill → Upload a skill. Upload a ZIP with just the skill directory as its sole top-level folder. | Enable the skill and ask for it by name. Organization settings may restrict custom skills. |
| [OpenCode](https://opencode.ai/docs/skills/) | `.opencode/skills/`; `.agents/skills/` also supported | `~/.config/opencode/skills/`; `~/.agents/skills/` also supported | Ask the agent to load the skill by name with its skill tool. Arbitrary GitHub pages are not native OpenCode HTTP catalogs. |
| [Kilo Code](https://kilo.ai/docs/customize/skills) | `.kilo/skills/`; current versions also read `.agents/skills/` | `~/.kilo/skills/` or `~/.agents/skills/` | Ask it to use the named skill. Older Kilo versions may need the documented legacy `.kilocode/skills/` directory. For Cloud Agents use a committed project skill, not a local home folder. |
| [Cursor editor, client-version dependent](https://cursor.com/docs/context/skills) | `.cursor/skills/` or `.agents/skills/` | `~/.cursor/skills/` or `~/.agents/skills/` | Verify Agent Skills support in your installed editor, then select it from Agent’s slash menu or request it by name. If the linked docs redirect to another product, use that product’s own documented path or the attachment fallback. Native repository marketplace import requires a real plugin, not a bare skill folder. |
| [Antigravity IDE](https://antigravity.google/docs/skills/#antigravity-ide-skill-locations) | `.agents/skills/` | `~/.gemini/config/skills/` | Check Customizations in the agent side panel and request the skill by name. |
| [Antigravity CLI](https://antigravity.google/docs/skills/#cli-skill-locations) | `.agents/skills/` | `~/.gemini/config/skills/` | Type `/premium-next-react`. Run `/skills reload` or start a new session after copying. |

## Local example (Git and a shell)

Clone into a temporary directory, not your project. Replace the commit placeholder, then review the folder before copying it. The following example uses the common project location; use the table for client-specific paths. Do not merge it into a pre-existing installation.

```sh
git clone 'https://github.com/SohailKhan0525/skills' 'downloaded-skill-source'
git -C 'downloaded-skill-source' checkout --detach '<RELEASE_TAG_OR_COMMIT>'
# Inspect downloaded-skill-source/skills/premium-next-react before installing.
test -f downloaded-skill-source/skills/premium-next-react/SKILL.md &&
  test ! -e .agents/skills/premium-next-react &&
  mkdir -p .agents/skills &&
  cp -R downloaded-skill-source/skills/premium-next-react .agents/skills/
```

On Windows, the shell is optional: extract the skill-only ZIP, show hidden folders if necessary, and use File Explorer to copy the whole skill folder into the directory from the table.

## Prompt for a coding agent with repository and filesystem access

> Open this GitHub repository at the pinned commit or release I gave you. Find and inspect the `premium-next-react` directory and the license. Copy only that entire skill directory into the project-scoped skill location for this client, preserving relative paths and confirming `SKILL.md` is there. Do not execute any downloaded script, replace an existing skill, change permissions, publish anything, or install dependencies as part of skill setup. Report the exact path and how I can invoke it. Use it now only if you can read the complete skill folder and I have given you a website brief.

## Browser-only fallback

Attach the skill-only ZIP if this chat can inspect archives. Otherwise attach `SKILL.md` and the relevant Markdown references, or give exact links to them at the same commit. Ask: “Read the skill and relevant references for this task. Tell me which files you can access, then follow them in this chat. If you cannot read any required reference, ask me to attach it rather than improvising.” A chat with web reading but without a repository or command execution can plan, review and generate code, but cannot represent that it installed, edited, built or tested a real project.
