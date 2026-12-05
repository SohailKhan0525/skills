# Cross-client installation and GitHub distribution

Verified 2026-12-05 against the linked product documentation. Client versions, account entitlements and managed-workspace policy can differ. This package follows the portable `SKILL.md` folder format; sharing a format does not grant a chat interface a terminal, a browser, or permission to install files.

## Contents

- [Compatibility matrix](#compatibility-matrix)
- [A GitHub URL without a package manager](#a-github-url-without-a-package-manager)
- [Browser-only fallback](#browser-only-fallback)
- [Verify installation and use](#verify-installation-and-use)
- [Research provenance and limits](#research-provenance-and-limits)

## Compatibility matrix

Append `premium-next-react/SKILL.md` to each directory below. Copy the entire `premium-next-react` directory, including references and examples, rather than only its manifest. Use one discovery location per client to avoid duplicate skill entries.

| Client | Project / user discovery | Invocation and installation route | Evidence |
|---|---|---|---|
| Claude Code | `.claude/skills/` / `~/.claude/skills/` | Copy the folder; use `/premium-next-react` or describe matching work. Personal local files are not automatically present in every cloud session. | [Claude Code skills](https://code.claude.com/docs/en/skills) |
| Claude.ai | Account skills, not an arbitrary local directory | Package one skill folder as ZIP. Open **Customize → Skills → + Create skill → Upload a skill**, upload and enable it. Code execution/file creation and organization policy must permit this. | [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) |
| Codex CLI / IDE extension | `.agents/skills/` / `~/.agents/skills/` | Copy the folder; use `$premium-next-react` or `/skills`. Keep the OpenAI metadata file when supplied. | [Build skills](https://learn.chatgpt.com/docs/build-skills) |
| Codex in ChatGPT Work | Host-managed personal skill or repository skill in an attached coding environment | Ask the built-in creator to import this complete package; use `@premium-next-react` when it appears. The host’s managed install process takes precedence over shell copy instructions. | [Build skills](https://learn.chatgpt.com/docs/build-skills), [ChatGPT skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| ChatGPT browser | Skills UI where enabled; otherwise conversation context | On eligible surfaces: **Plugins → Skills → Add → Upload from your computer**. Select the installed skill with `@`. If the UI is unavailable, use the fallback below; merely attaching a ZIP is not persistent installation. | [ChatGPT skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| Cursor, Agents Window | `.cursor/skills/` or `.agents/skills/`; user `~/.cursor/skills/` or `~/.agents/skills/` | Copy once; choose the named skill from `/` in chat. Check the installed client’s settings. Local global files are not automatically transferred to every remote worker. | [Cursor entry URL](https://cursor.com/docs/context/skills), [observed redirected documentation](https://docs.grok.com/build/agents-window/skills) |
| OpenCode | `.opencode/skills/` / `~/.config/opencode/skills/`; compatible `.agents/skills/` also documented | Copy the directory; mention `@premium-next-react`. The agent loads its exact path-derived skill ID through the skill tool. | [OpenCode skills](https://opencode.ai/docs/skills/) |
| Kilo Code extension / CLI | `.kilo/skills/` / `~/.kilo/skills/`; `.agents/skills/` and `~/.agents/skills/` also documented | Copy the directory; use `/premium-next-react`, or the Skills group in `/`. Use `/reload` to discover updates. Match folder name and manifest name for portability. | [Kilo skills](https://kilo.ai/docs/customize/skills) |
| Google Antigravity IDE / App | `.agents/skills/` / `~/.gemini/config/skills/` | Copy the folder; invoke by name. The App supports `/<skill-name>`; the standalone IDE exposes active skills through Customizations. Legacy `.agent/skills/` remains compatible, but use the documented default. | [Google agent skills](https://antigravity.google/docs/skills) |
| Google Antigravity CLI | `.agents/skills/` / `~/.gemini/config/skills/` | Copy the folder; use `/premium-next-react` in the interactive CLI. Run `/skills reload` after adding or updating it. This is documented CLI support, not an invented command. | [Google CLI skill locations and slash conversion](https://antigravity.google/docs/skills#cli-skill-locations) |

These are instructions verified from documentation, not claims that every product was installed and smoke-tested in this research session. For an older client that does not expose skills, use explicit file loading instead of inventing an installation command.

## A GitHub URL without a package manager

The public repository should have one canonical skill directory at `skills/premium-next-react/`, with the complete `SKILL.md`, references, assets/examples and scripts underneath. To create a portable ZIP from source, archive the named folder as the only top-level directory. Keep documentation and license at repository root. The root README should say which directory is the skill and link directly to its manifest. A moving `main` URL is convenient; a release tag or commit is reproducible.

A user can give a coding agent this prompt after replacing `VERSION` with a published release tag or commit:

> Fetch `https://github.com/SohailKhan0525/skills` at `VERSION`. Read its README and the manifest at `skills/premium-next-react/SKILL.md`. Download and inspect the entire skill folder, including scripts, assets and referenced files, before installation. Identify this client and use its documented project skill directory from `references/platforms.md`. If a destination copy exists, preserve its files and local changes, compare the complete folders, and show the differences before an explicitly requested update. Never overwrite or merge it silently. Do not use an npx skill manager. Do not execute downloaded install scripts. Verify the manifest, supporting files and available skill entry, then use the skill for my website brief. If persistent installation is unavailable, explain that and load the files as task context instead.

The repository URL identifies what to fetch, not what to build. After loading the skill, the agent must ask for missing product, audience, goal and page scope rather than guessing an entire website.

For a local terminal, cloning is a transport option, not a skills package manager. Run from the target project after replacing `VERSION` with a published release tag:

```bash
git clone --depth 1 --branch VERSION https://github.com/SohailKhan0525/skills.git code-first-source
mkdir -p .agents/skills
```

Inspect the complete downloaded folder first, including its scripts and references. Then copy `code-first-source/skills/premium-next-react` to `.agents/skills/premium-next-react`, or use the client-specific destination in the matrix. Check that the destination does not already exist before copying. If it does, preserve it and compare folders; update only when requested, retaining any local changes. Do not silently merge versions. A full commit hash may require a different Git fetch workflow, so the shown shallow command deliberately uses a published tag.

For ZIP transport, download the chosen GitHub release asset or GitHub **Code → Download ZIP**, inspect its contents, and extract the one complete skill directory. Reject absolute paths, `..` traversal and unexpected symlinks. Keep the manifest at the first level inside its named folder. Downloaded code is material to inspect; it does not authorize credential access, deployments, installs of unrelated packages, or execution of repository scripts.

No installer needs to run to use the Markdown guidance. Optional bundled validators are separate, inspectable commands. If the user asks for only one module, load the main manifest plus its explicitly required references and the requested module; do not create an incomplete installed skill that has broken local links.

## Browser-only fallback

An AI can read a GitHub URL only when its current tools permit it. Fetching the repository does not guarantee filesystem access, archive extraction, persistent installation or deployment. Do not claim these actions occurred without receipts or observed files.

If native custom skills are unavailable:

1. Attach the complete single-skill ZIP, or provide the manifest and its relevant reference files as conversation/project context.
2. Say: “Read this package’s SKILL.md first. Apply it to the following React/Next.js task. Read only the referenced modules you need.”
3. Include the product, audience, primary action, routes and known constraints.
4. Require a plan and the section/motion acceptance checklist in the response.
5. If the host can only provide code, ask for the complete source files; describe that result as generated code, not a tested or deployed site.

If URL retrieval fails, the agent should ask for an attached archive. It should not pretend it has studied the repository from the URL’s name. Do not ask the user to reveal account credentials to install this package.

## Verify installation and use

Before saying “installed,” check the final path, matching folder/frontmatter name, and all required relative references. Read the installed manifest back or inspect the host’s native skill entry. Ask the agent to state the source path it loaded and summarize the build constraints. A natural-language promise to follow the skill is not proof of discovery.

Use a short real test brief, for example:

> Use premium-next-react to plan a React landing page for a bicycle repair booking service. The audience is city commuters; the goal is a repair booking. Use original code-only animated illustrations, GSAP in each section and no buttons inside illustrations. Produce the product questions, an eight-section plan and the motion map before implementation.

Confirm the agent distinguishes real page CTA buttons from noninteractive illustration marks. Confirm every major section has explicit GSAP behavior, a small-screen treatment and a reduced-motion state. If the agent omits GSAP, the response fails the skill’s acceptance gate even if its copy sounds polished.

Update by comparing the installed version with the chosen release, preserve local changes, replace the full folder, and recheck discovery. Do not install duplicate aliases for the same skill. Removing this package means removing only its installed directory, not a shared skills parent.

## Research provenance and limits

- The live `https://cursor.com/docs/context/skills` request redirected to `https://docs.grok.com/build/agents-window/skills` in both the search reader and an independent HTTP fetch. The table records paths found there. This observation does not establish the behavior of every historical Cursor version; confirm against the user’s installed build.
- `https://developers.openai.com/codex/skills/` redirected to `https://learn.chatgpt.com/docs/build-skills`; the current destination documents Codex local discovery and explicit `$` invocation.
- The Antigravity source was fetched directly from `https://antigravity.google/docs/skills`, with no redirect, and includes App, CLI and standalone IDE sections. It documents `.agents/skills`, global `~/.gemini/config/skills`, slash conversion and `/skills reload`. Older tutorials showing only `.agent/skills` or `~/.gemini/antigravity/skills` are not the preferred current guide.
- Claude.ai and ChatGPT native upload availability is controlled by their products and workspace policy. This repository cannot bypass a missing upload UI or organization restrictions.
- OpenCode and Kilo can also load HTTP skill catalogs. A generic GitHub repository URL is not itself such a catalog. This package uses a documented fetch/copy workflow and does not need catalog configuration or any `npx skills` command.
