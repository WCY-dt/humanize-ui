# Humanize UI

[English](README.en.md) · [快速安装](#安装) · [使用示例](#使用示例) · [全部规则](#设计规则) · [下载 ZIP](https://github.com/WCY-dt/humanize-ui/releases/latest/download/humanize-ui.zip)

Humanize UI 是一款面向 SaaS Web App 的 [Agent Skill](skills/humanize-ui/SKILL.md)，帮助 Codex、Claude Code 等编程助手**降低网页的 AI 味儿**。

AI 生成的后台常有一排统计卡片，哪怕用户打开页面只想处理几笔订单。页面看起来千篇一律，往往是因为 AI 先选好了组件，再把内容填进去。

Humanize UI 从用户要完成的操作入手，用 **9 类、54 条设计规则** 指导 AI 决定哪些信息该突出、哪些细节必须保留，以及哪些地方值得专门设计。

## 如何降低 AI 味儿

### 让用户知道下一步该做什么

左侧已经显示了 3 单即将超时，发货员却仍得去订单列表里找出这 3 单。右侧把最早截止时间和「处理这 3 单」放在一起，给出了直接入口。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/shipping-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/shipping-light.png">
  <img alt="左侧六项指标权重相同。右侧突出 24 单中即将超时的 3 单，标明最早截止时间 15:40，并提供处理按钮。" src="docs/images/shipping-light.png" width="844">
</picture>

### 给关键信息留出空间

同样的列宽，直接截断末尾会让初稿和送印稿看起来完全一样。省略文件名中段，保留版本号和扩展名，用户在列表里就能选对文件。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/filename-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/filename-light.png">
  <img alt="左侧两份文件只显示相同的前缀。右侧保留初稿_v1.pdf 和送印_v3.pdf，能够直接区分版本。" src="docs/images/filename-light.png" width="844">
</picture>

### 保留只属于这个产品的细节

减少 AI 味儿也可以做加法。电影票上的渐变播放图标换成齿孔和票根后，即使没有增加任何操作，用户也更容易认出这是一张电影票。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/decoration-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/decoration-light.png">
  <img alt="左侧用渐变图标和圆角卡片展示场次。右侧保留同样的片名、场次和座位，用齿孔与票根表现电影票。" src="docs/images/decoration-light.png" width="844">
</picture>

*以上为设计对照示例，左侧为改进前，右侧为改进后。*

## 安装

**在 Codex 中**，把这一行发给内置的 [Skill Installer](https://github.com/openai/skills#installing-a-skill)，安装后可跨项目使用。

```text
$skill-installer 安装 https://github.com/WCY-dt/humanize-ui/tree/main/skills/humanize-ui
```

**在终端中**，运行 [Skills CLI](https://github.com/vercel-labs/skills)，按提示选择客户端和安装范围。

```sh
npx skills add WCY-dt/humanize-ui
```

<details>
<summary>指定客户端安装、手动安装、更新与卸载</summary>

使用命令行需要 Node.js、npx 和 Git。以下命令会跳过选择步骤，将 Skill 安装到当前项目。将 `-p` 换成 `-g` 可安装到用户目录。

```sh
# Codex
npx --yes skills@1.11.0 add WCY-dt/humanize-ui -a codex -p -y

# Claude Code
npx --yes skills@1.11.0 add WCY-dt/humanize-ui -a claude-code -p -y
```

也可以[下载独立 ZIP](https://github.com/WCY-dt/humanize-ui/releases/latest/download/humanize-ui.zip)，解压后将完整的 `humanize-ui` 文件夹复制到项目中的 `.agents/skills/`（Codex）或 `.claude/skills/`（Claude Code）。保留 `SKILL.md` 同级的 `references/` 目录。Skill 本身只有文本文件，无需运行脚本或配置密钥。

| Skills CLI 操作 | 当前项目 | 当前用户 |
| --- | --- | --- |
| 查看 | `npx skills list` | `npx skills list -g` |
| 更新 | `npx skills update humanize-ui -p` | `npx skills update humanize-ui -g` |
| 卸载 | `npx skills remove humanize-ui` | `npx skills remove humanize-ui -g` |

内置安装器或手动安装的版本，可以在确认路径后替换或移除对应的 `humanize-ui` 文件夹。若有本地修改，请先备份。

</details>

## 使用示例

安装后新开一个对话。在 Codex 中使用 `$humanize-ui`，在 [Claude Code](https://code.claude.com/docs/en/skills) 中将开头换成 `/humanize-ui`。

**评审截图**　给出用户任务，要求按影响排序。仅凭截图无法确认的交互会单独标明。

```text
$humanize-ui 评审这张发货后台截图。用户要在揽收前处理即将超时的订单。
按影响列出问题和改法，先不要修改代码。
```

**改造已有页面**　说明要解决的问题和需要保留的行为。

```text
$humanize-ui 修改文件列表，让用户在窄屏上也能区分同一份文件的不同版本。
保留现有的排序、选择和键盘操作。
```

**设计新页面**　说明核心操作和已有设计约束。

```text
$humanize-ui 用项目现有组件实现通知设置页。
用户最常修改邮件提醒，请让他们在桌面和手机上都能快速找到对应开关。
```

## 设计规则

Skill 按任务选用相关规则。已有的品牌规范和明确的产品需求优先于默认的风格建议。

| 参考文件 | 包含的检查项 |
| --- | --- |
| [产品与层级](skills/humanize-ui/references/foundations.md) | 01–07 页面内容 · 08–10 设计规范 · 11–17 信息表达 |
| [布局与排版](skills/humanize-ui/references/layout.md) | 18–26 空间关系 · 27–31 配色 · 32–38 字体与表格 |
| [组件与操作](skills/humanize-ui/references/components.md) | 39–43 容器层次 · 44–47 视觉细节 · 48–54 交互与空状态 |

[反馈问题](https://github.com/WCY-dt/humanize-ui/issues) · [贡献指南](CONTRIBUTING.md) · [MIT 许可证](LICENSE)
