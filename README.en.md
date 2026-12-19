# Humanize UI

[简体中文](README.md) · [Install](#install) · [Usage](#usage) · [Design checks](#design-checks) · [Download ZIP](https://github.com/WCY-dt/humanize-ui/releases/latest/download/humanize-ui.zip)

Humanize UI is an [Agent Skill](skills/humanize-ui/SKILL.md) for Codex, Claude Code, and other coding assistants. It helps them design SaaS interfaces around what people actually need to do.

AI-generated dashboards often begin with a row of metrics, even when someone opens the page to handle a few urgent orders. Choosing components before understanding the task gives very different products the same look.

Humanize UI uses **54 checks across nine areas** to help agents decide what to emphasize, what information to preserve, and where custom details make a difference.

## Before and after

### Put the next action next to the information

The dashboard on the left says three orders are at risk. A dispatcher still has to find them in the full list. The revised view puts the earliest deadline, 15:40, beside a button that opens those three orders.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/shipping-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/shipping-light.png">
  <img alt="Before, six equally prominent metrics. After, three of 24 orders are due within 30 minutes, with an action to process them." src="docs/images/shipping-light.png" width="844">
</picture>

### Preserve the difference between similar files

Truncating at the end makes the draft and print-ready files look identical. Shortening the middle keeps the version and extension visible in the same column width.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/filename-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/filename-light.png">
  <img alt="Before, both filenames show the same prefix. After, the draft ending in v1.pdf and the print version ending in v3.pdf are distinguishable." src="docs/images/filename-light.png" width="844">
</picture>

### Keep details that belong to the product

A perforated edge and ticket stub replace the generic gradient play icon. The film, showtime and seat stay the same, but the result is immediately recognizable as a cinema ticket.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/decoration-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/decoration-light.png">
  <img alt="Before, a rounded card with a play icon. After, a cinema ticket with perforation, a stub and a barcode." src="docs/images/decoration-light.png" width="844">
</picture>

*These design examples use Chinese interface text. The original is on the left and the revision is on the right.*

## Install

**In Codex**, send this line to [Skill Installer](https://github.com/openai/skills#installing-a-skill) for a user-level installation.

```text
$skill-installer Install https://github.com/WCY-dt/humanize-ui/tree/main/skills/humanize-ui
```

**In a terminal**, use the [Skills CLI](https://github.com/vercel-labs/skills) to choose your agent and installation scope.

```sh
npx skills add WCY-dt/humanize-ui
```

<details>
<summary>Client-specific commands, manual installation, updates and removal</summary>

These commands use Node.js, npx and Git. They skip prompts and install in the current project. Replace `-p` with `-g` to install for your user.

```sh
# Codex
npx --yes skills@1.11.0 add WCY-dt/humanize-ui -a codex -p -y

# Claude Code
npx --yes skills@1.11.0 add WCY-dt/humanize-ui -a claude-code -p -y
```

For a manual install, [download the ZIP](https://github.com/WCY-dt/humanize-ui/releases/latest/download/humanize-ui.zip). Extract and copy the entire `humanize-ui` folder into `.agents/skills/` for Codex or `.claude/skills/` for Claude Code. Keep `references/` next to `SKILL.md`. The skill contains text files only and requires no runtime scripts or API keys.

| Skills CLI | Project | User |
| --- | --- | --- |
| List | `npx skills list` | `npx skills list -g` |
| Update | `npx skills update humanize-ui -p` | `npx skills update humanize-ui -g` |
| Remove | `npx skills remove humanize-ui` | `npx skills remove humanize-ui -g` |

For manual or built-in installer copies, confirm the path and back up local edits before replacing or removing the specific `humanize-ui` directory.

</details>

## Usage

Start a new conversation. Use `$humanize-ui` in Codex or replace it with `/humanize-ui` in [Claude Code](https://code.claude.com/docs/en/skills). The skill instructions are in Chinese and ask the agent to respond in your language.

**Review a screenshot** · The agent should distinguish visible problems from interactions it cannot verify.

```text
$humanize-ui Review this dispatch dashboard. Staff need to find urgent orders before pickup.
Prioritize problems and suggest fixes. Do not edit files.
```

**Refine an existing page** · Identify the problem and the behavior to preserve.

```text
$humanize-ui Make versions of the same file distinguishable on narrow screens.
Keep sorting, selection, and keyboard controls intact.
```

**Build a new page** · Specify the main action and the project's design constraints.

```text
$humanize-ui Build notification settings with our existing components.
Make the email reminder toggle easy to find on desktop and mobile.
```

## Design checks

The agent selects checks relevant to the task. Existing brand guidelines and explicit product requirements take precedence over aesthetic defaults.

| Reference | Coverage |
| --- | --- |
| [Product and hierarchy](skills/humanize-ui/references/foundations.md) | 01–07 Content · 08–10 Design system · 11–17 Information hierarchy |
| [Layout and typography](skills/humanize-ui/references/layout.md) | 18–26 Space and alignment · 27–31 Color · 32–38 Typography and tables |
| [Components and interactions](skills/humanize-ui/references/components.md) | 39–43 Containers · 44–47 Visual details · 48–54 Actions and states |

[Issues](https://github.com/WCY-dt/humanize-ui/issues) · [Contributing](CONTRIBUTING.md) · [MIT License](LICENSE)
