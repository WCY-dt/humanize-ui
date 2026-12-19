# Humanize UI

**An Agent Skill for SaaS web apps that look and work like the product they serve.** It gives coding agents 54 practical checks for reviewing screenshots, refining an existing UI, or designing a new page.

[简体中文](README.md) · [Skill instructions](skills/humanize-ui/SKILL.md) · [Download ZIP](https://github.com/WCY-dt/humanize-ui/releases/latest/download/humanize-ui.zip) · [MIT](LICENSE)

## Install

Choose one method. The skill contains only text files. It has no runtime dependencies, hooks, or API keys. The instructions and reference files are in Chinese. Agents should respond in your language.

### Ask Codex

Paste this into Codex with [Skill Installer](https://github.com/openai/skills#installing-a-skill) available.

```text
$skill-installer Install https://github.com/WCY-dt/humanize-ui/tree/main/skills/humanize-ui and verify that all three reference files were installed.
```

This installs the skill for your user. Start a new conversation and type `$humanize-ui`. Restart Codex if it does not appear.

### Install for one project

Run the matching command at your project root with Node.js, npx and Git available. These [Skills CLI](https://github.com/vercel-labs/skills) commands skip prompts. Back up local edits to an existing copy before replacing it.

**Codex**

```sh
npx --yes skills@1.11.0 add WCY-dt/humanize-ui -a codex -p -y
```

**Claude Code**

```sh
npx --yes skills@1.11.0 add WCY-dt/humanize-ui -a claude-code -p -y
```

Replace `-p` with `-g` to install for your user. For other clients run `npx skills add WCY-dt/humanize-ui` and select the target agent. Avoid installing multiple copies in different scopes.

### Install manually

[Download humanize-ui.zip](https://github.com/WCY-dt/humanize-ui/releases/latest/download/humanize-ui.zip). Extract and copy the entire `humanize-ui` folder to `.agents/skills/` (Codex) or `.claude/skills/` (Claude Code) in your project. Check that `humanize-ui/SKILL.md` and the adjacent `references/` directory are present.

## Try it

Use `$humanize-ui` in Codex or `/humanize-ui` in [Claude Code](https://code.claude.com/docs/en/skills).

- **Review** — `$humanize-ui Review this screenshot. Can I find failed subscriptions quickly? Prioritize issues and fixes. Do not edit files.`
- **Refine** — `$humanize-ui Improve the file list so filenames with identical prefixes are distinguishable on narrow screens. Preserve keyboard navigation.`
- **Build** — `$humanize-ui Implement notification settings with existing components. Keep email controls easy to find on desktop and mobile.`

A review should connect a visible problem to a specific change. If two filenames differ only in their final version numbers, trailing truncation can make them identical. Preserve the suffix and extension by truncating the middle. Verify both rows at the narrowest supported width. Interaction details that cannot be inferred from a screenshot should be marked unverified.

## Coverage

| Reference | Checks |
| --- | --- |
| [Product and hierarchy](skills/humanize-ui/references/foundations.md) | 01–07 Product content · 08–10 Design system · 11–17 Information hierarchy |
| [Layout and typography](skills/humanize-ui/references/layout.md) | 18–26 Space and alignment · 27–31 Color · 32–38 Typography and tables |
| [Components and interactions](skills/humanize-ui/references/components.md) | 39–43 Containers · 44–47 Visual detail · 48–54 Actions and states |

Apply only relevant checks. Existing brand rules and explicit product requirements take precedence over aesthetic defaults.

## Maintenance

| Project install via Skills CLI | Command |
| --- | --- |
| List | `npx skills list` |
| Update | `npx skills update humanize-ui -p` |
| Remove | `npx skills remove humanize-ui` |

For user-level installs add `-g`, replacing `-p` for updates. For manual or built-in installer copies, confirm the location before replacing or removing the specific `humanize-ui` directory.

See [Contributing](CONTRIBUTING.md) for checks and packaging. Report concrete examples in [Issues](https://github.com/WCY-dt/humanize-ui/issues). Released under the [MIT License](LICENSE).
