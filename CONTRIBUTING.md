# 参与 Humanize UI

欢迎提交能说明规则适用范围的具体问题。请说明用户要完成的操作、当前界面的障碍及建议的调整。涉及真实产品时，先移除个人数据、内部地址和访问凭证。

## 修改规则

- 在 `skills/humanize-ui/references/` 内修改相应主题。修订已有条目时保留编号。增删条目导致编号变化时，在版本说明中列出新旧编号的对应关系。
- 写清可观察的现象、调整方式和会改变判断的条件。避免依赖特定框架或复制一套固定的界面样式。
- 只有任务识别或执行流程变化时才修改 `SKILL.md`。如规则范围变更，同步中英文 README、目录索引及校验范围。

## 本地验证

在仓库根目录执行 `python tools/check.py`。脚本使用 Python 3.10+ 标准库，检查规则编号、文件引用、中英文 README 的亮暗主题截图和安装包内容，并将可单独安装的压缩包写入 `dist/humanize-ui.zip`。

可使用 `npx skills add . --list` 查看 CLI 能否识别该技能。在临时项目试用时，至少验证与变动相关的一项任务。

| 输入 | 观察结果 |
| --- | --- |
| 仅提供截图并要求评审 | 不写文件，不把无法确认的交互描述成已验证的问题 |
| 要求修复长文件名显示 | 具有相同前缀的文件仍可区分，其他操作不受影响 |
| 要求保留已有品牌色和高密度表格 | 尊重约束，不强制改色或统一增加行距 |

提交 Pull Request 时说明修改理由和已完成的检查。技能目录只包含安装时需要的文档、元数据与许可证。

## English

Describe the user task, observable issue, and proposed change. Remove private data from examples. Keep IDs stable when revising a check. If adding or removing checks changes the numbering, update both READMEs and map old IDs to new ones in the release notes. Run `python tools/check.py` with Python 3.10+ to validate and package the skill. Test the relevant behavior in a disposable project and report the results in your pull request.
