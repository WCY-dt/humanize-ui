# Humanize UI

**让 AI 按产品的实际用途设计 SaaS 界面。** 这份 Agent Skill 收录了 54 条设计检查项，可以用来评审截图、修改已有页面，也可以在新建页面时约束 AI 的设计选择。

[English](README.en.md) · [查看 Skill](skills/humanize-ui/SKILL.md) · [下载独立 ZIP](https://github.com/WCY-dt/humanize-ui/releases/latest/download/humanize-ui.zip) · [MIT](LICENSE)

## 安装

以下方式任选其一。Skill 本身只包含文本文件，没有运行脚本、第三方依赖或 API 密钥要求。

### 一句话交给 Codex

复制下面一行，直接发送给带有 [Skill Installer](https://github.com/openai/skills#installing-a-skill) 的 Codex。

```text
$skill-installer 请安装 https://github.com/WCY-dt/humanize-ui/tree/main/skills/humanize-ui ，并确认 humanize-ui 的参考文件已一并安装。
```

这是用户级安装。安装后在新对话中输入 `$humanize-ui` 即可调用。如果暂时没有出现在技能列表中，重启 Codex 后再试。

### 一条命令安装到当前项目

在项目根目录执行与所用工具对应的命令。需要 Node.js、npx 和 Git。以下命令使用 [Skills CLI](https://github.com/vercel-labs/skills)，会跳过交互选择。已有同名本地修改时请先备份。

**Codex**

```sh
npx --yes skills@1.11.0 add WCY-dt/humanize-ui -a codex -p -y
```

**Claude Code**

```sh
npx --yes skills@1.11.0 add WCY-dt/humanize-ui -a claude-code -p -y
```

将 `-p` 改为 `-g` 可安装到用户目录。使用其他客户端时，可运行 `npx skills add WCY-dt/humanize-ui` 并按提示选择。不要重复安装到不同范围。

### 手动安装

[下载 humanize-ui.zip](https://github.com/WCY-dt/humanize-ui/releases/latest/download/humanize-ui.zip)，解压后将整个 `humanize-ui` 文件夹复制到项目的 `.agents/skills/`（Codex）或 `.claude/skills/`（Claude Code）。检查 `humanize-ui/SKILL.md` 是否存在，保留同级的 `references/` 文件夹。下载 ZIP 不会自动修改本机配置。

## 使用

在 Codex 中使用 `$humanize-ui`，在 [Claude Code](https://code.claude.com/docs/en/skills) 中使用 `/humanize-ui`。也可以直接告诉其他兼容客户端使用 `humanize-ui`。接着说明要处理的页面、用户的主要任务和允许修改的范围。

**只评审截图**

```text
$humanize-ui 评审这张订阅管理页截图。用户要快速定位失败的订阅源。按影响排序列出问题和修改建议，不改文件。
```

**改造已有页面**

```text
$humanize-ui 修改文件列表。保留现有组件和操作逻辑，让同名前缀的文件在窄屏下也能区分，检查键盘操作。
```

**新建页面**

```text
$humanize-ui 按项目现有的设计规范实现通知设置页。用户最常做的是开关邮件提醒，桌面和手机上都需要方便操作。
```

## 评审会得到什么

以文件列表为例，一条有用的评审意见应能直接指导修改。

| 位置 | 问题与影响 | 建议 |
| --- | --- | --- |
| 文件名列 | 两份报告的版本号都在末尾，右侧截断后显示相同，用户难以选对文件 | 保留文件名首尾，优先省略中段。窄屏下检查版本号与扩展名能否同时辨认 |
| 文件大小列 | 数字左对齐，逐行比较大小时难以对齐数位 | 将可比较的数值右对齐，并同步调整列标题 |

规则按任务选用。只提供截图时，无法确认的交互会标为待验证项。已有的品牌规范和明确的产品需求优先于默认审美偏好。

## 54 条检查项

| 参考文件 | 章节 |
| --- | --- |
| [产品与层级](skills/humanize-ui/references/foundations.md) | 01–07 产品定位与页面内容 · 08–10 设计规范与一致性 · 11–17 视觉层级与信息表达 |
| [布局与排版](skills/humanize-ui/references/layout.md) | 18–26 布局与空间关系 · 27–31 配色 · 32–38 字体、文本与表格 |
| [组件与操作](skills/humanize-ui/references/components.md) | 39–43 边框、圆角与阴影 · 44–47 图标、图片与装饰 · 48–54 交互与操作 |

## 更新与卸载

使用 Skills CLI 安装后，在项目根目录按需执行对应操作。管理用户级安装时，请使用 `-g`，更新时将 `-p` 换成 `-g`。

| 操作 | 命令 |
| --- | --- |
| 查看 | `npx skills list` |
| 更新 | `npx skills update humanize-ui -p` |
| 卸载 | `npx skills remove humanize-ui` |

使用 Codex 内置安装器或手动安装时，先确认实际安装路径，再替换或移除对应的 `humanize-ui` 文件夹。

## 参与改进

欢迎通过 [Issues](https://github.com/WCY-dt/humanize-ui/issues) 提交让规则失效的具体界面问题。提交改动前请阅读[贡献指南](CONTRIBUTING.md)。项目采用 [MIT 许可证](LICENSE)。
