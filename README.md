# Humanize UI

[English](README.en.md) · [下载 ZIP](https://github.com/WCY-dt/humanize-ui/releases/latest/download/humanize-ui.zip)

我把平时用 AI 做网页时反复要改的地方整理成了一个 [Skill](skills/humanize-ui/SKILL.md)，主要用来减少 SaaS Web App 的 AI 味儿。共 [56 条设计建议](#56-条设计建议)，每条都配了修改前后的截图。

## 安装

在 Codex 里直接发送这句话，安装后所有项目都能用。

```text
$skill-installer 安装 https://github.com/WCY-dt/humanize-ui/tree/main/skills/humanize-ui
```

或者在终端运行这条命令，按提示选择客户端和安装范围。

```sh
npx skills add WCY-dt/humanize-ui
```

<details>
<summary>指定客户端安装、手动安装、更新与卸载</summary>

[Skills CLI](https://github.com/vercel-labs/skills) 需要 Node.js、npx 和 Git。在项目根目录任选一条命令。将 `-p` 换成 `-g` 可安装到用户目录。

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

## 用法

新开一个对话，在 Codex 中用 `$humanize-ui`，在 Claude Code 中用 `/humanize-ui`。可以让它只提意见，也可以直接改代码。

```text
$humanize-ui 看看这张设置页截图，哪些地方有 AI 味儿？先别改代码。
```

```text
/humanize-ui 改一下文件列表。两份附件都只显示了开头，我分不清哪份是给客户的。
保留原来的排序和多选功能。
```

```text
$humanize-ui 用项目现有的组件写一个发货页，方便仓库人员优先处理快超时的订单。
```

## 56 条设计建议

点击任意一条展开对照图。左边是修改前，右边是修改后。编号与 [Skill 里的规则](skills/humanize-ui/SKILL.md) 一致。

[产品定位与页面内容](#产品定位与页面内容) · [设计规范与一致性](#设计规范与一致性) · [视觉层级与信息表达](#视觉层级与信息表达) · [布局与空间关系](#布局与空间关系) · [配色](#配色) · [字体、文本与表格](#字体文本与表格) · [边框、圆角与阴影](#边框圆角与阴影) · [图标、图片与装饰](#图标图片与装饰) · [交互与操作](#交互与操作)

### 产品定位与页面内容

<details open>
<summary><b>01</b>　选好场次就该看到座位图，没必要先看一遍自己的观影统计。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/cinema-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/cinema-light.png">
  <img alt="改进前，从观影概览进入选座。改进后，打开场次就能挑座位。" src="docs/images/cinema-light.png" width="844">
</picture>

</details>

<details>
<summary><b>02</b>　翻译页打开就能输入原文、对照译文，省去宣传语和「立即体验」。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/translate-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/translate-light.png">
  <img alt="改进前，宣传语占了半屏。改进后，直接对照原文和译文。" src="docs/images/translate-light.png" width="844">
</picture>

</details>

<details>
<summary><b>03</b>　日程表里，下一场会议的时间和地点比每天重复的问候有用。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/agenda-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/agenda-light.png">
  <img alt="改进前，每次打开都要读一遍。改进后，先看下一场会议。" src="docs/images/agenda-light.png" width="844">
</picture>

</details>

<details>
<summary><b>04</b>　排队票上写了「预计等位 24 分钟」，就不用再解释什么叫预计等位。怎么算的，放在旁边的 ⓘ 里。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/waitTime-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/waitTime-light.png">
  <img alt="改进前，排队票下方堆了一整段说明。改进后，悬停在信息图标上可看到前面有 8 桌，每桌约等 3 分钟。" src="docs/images/waitTime-light.png" width="844">
</picture>

</details>

<details>
<summary><b>05</b>　邮件签名编辑器旁边留点空白也没关系，没必要再塞一栏使用技巧。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/signature-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/signature-light.png">
  <img alt="改进前，边栏挤窄了编辑区。改进后，给签名留出书写空间。" src="docs/images/signature-light.png" width="844">
</picture>

</details>

<details>
<summary><b>06</b>　待发货的 24 单里，有 3 单快超时了。把这 3 单挑出来，让仓库人员能直接处理。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/shipping-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/shipping-light.png">
  <img alt="改进前，数字多，仍要翻订单。改进后，先处理即将超时的订单。" src="docs/images/shipping-light.png" width="844">
</picture>

</details>

<details>
<summary><b>07</b>　候诊时间写「比上周少 3 分钟」，省得患者自己换算「↓ 20%」。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/trend-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/trend-light.png">
  <img alt="改进前，每个数字都配涨跌幅。改进后，比上周少等了 3 分钟。" src="docs/images/trend-light.png" width="844">
</picture>

</details>

<details>
<summary><b>08</b>　文章有封面就用封面。三个相同的文件图标帮不了用户找文章。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/gallery-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/gallery-light.png">
  <img alt="改进前，每篇文章用同一个图标。改进后，根据封面认出文章。" src="docs/images/gallery-light.png" width="844">
</picture>

</details>

### 设计规范与一致性

<details>
<summary><b>09</b>　先定好字体、颜色和组件尺寸。同类控件复用同一组取值。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/tokens-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/tokens-light.png">
  <img alt="改进前，按钮、输入框各用一套。改进后，统一高度、圆角和用色。" src="docs/images/tokens-light.png" width="844">
</picture>

</details>

<details>
<summary><b>10</b>　间距用固定的几档。图里用了 4px、12px、24px，分别隔开不同层次的内容。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/spacing-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/spacing-light.png">
  <img alt="改进前，间距忽大忽小。改进后，用 4、12、24 像素分组。" src="docs/images/spacing-light.png" width="844">
</picture>

</details>

<details>
<summary><b>11</b>　统一表单控件的外观，保留原生的键盘操作和焦点提示。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/form-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/form-light.png">
  <img alt="改进前，混用自定义和原生控件。改进后，控件共享尺寸和焦点样式。" src="docs/images/form-light.png" width="844">
</picture>

</details>

### 视觉层级与信息表达

<details>
<summary><b>12</b>　结账时先让人看清要付多少钱。优惠券和积分的数字不用都标成亮蓝色。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/focus-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/focus-light.png">
  <img alt="改进前，优惠、积分和金额抢眼。改进后，一眼找到应付金额。" src="docs/images/focus-light.png" width="844">
</picture>

</details>

<details>
<summary><b>13</b>　标题层级和视觉层级分开处理。存储页最醒目的可以是已用容量。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/hierarchy-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/hierarchy-light.png">
  <img alt="改进前，标题比读数更醒目。改进后，先读数值，再看单位。" src="docs/images/hierarchy-light.png" width="844">
</picture>

</details>

<details>
<summary><b>14</b>　会议室换了，加重显示新地点就够了。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/emphasis-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/emphasis-light.png">
  <img alt="改进前，为新地点单独做提示卡。改进后，只加重变更后的会议室。" src="docs/images/emphasis-light.png" width="844">
</picture>

</details>

<details>
<summary><b>15</b>　消息正文和发送时间用不同深浅的文字，两者都要能看清。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/tone-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/tone-light.png">
  <img alt="改进前，时间和正文同样醒目。改进后，先读消息，再看时间。" src="docs/images/tone-light.png" width="844">
</picture>

</details>

<details>
<summary><b>16</b>　车票上把出发时间放在出发站下方，就可以省掉「出发时间」这个字段名。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/ticket-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/ticket-light.png">
  <img alt="改进前，逐项查找出发时间。改进后，按行程顺序读车票。" src="docs/images/ticket-light.png" width="844">
</picture>

</details>

<details>
<summary><b>17</b>　给「待审核」留一个标签。作者、日期和评论数用普通文字。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/badges-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/badges-light.png">
  <img alt="改进前，每项信息都带底色。改进后，只标出待审状态。" src="docs/images/badges-light.png" width="844">
</picture>

</details>

<details>
<summary><b>18</b>　PDF、PNG 和 JPG 是三种选择，给它们编号容易让人误以为有先后顺序。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/numbers-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/numbers-light.png">
  <img alt="改进前，独立选项看起来有先后。改进后，按用途选一种导出格式。" src="docs/images/numbers-light.png" width="844">
</picture>

</details>

### 布局与空间关系

<details>
<summary><b>19</b>　把同一场活动的时间和地点排紧些，两场活动之间多留点空白。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/group-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/group-light.png">
  <img alt="改进前，场次和地点等距排列。改进后，靠间距辨认两场活动。" src="docs/images/group-light.png" width="844">
</picture>

</details>

<details>
<summary><b>20</b>　登录记录可以紧凑，提醒开关周围要留够操作空间。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/density-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/density-light.png">
  <img alt="改进前，选项和记录同样紧凑。改进后，为设置留出更多空间。" src="docs/images/density-light.png" width="844">
</picture>

</details>

<details>
<summary><b>21</b>　设置项多时，试试把分组说明放左栏，控件放右栏。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/columns-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/columns-light.png">
  <img alt="改进前，说明和表单排成一列。改进后，分栏对照说明与选项。" src="docs/images/columns-light.png" width="844">
</picture>

</details>

<details>
<summary><b>22</b>　把标题、列表和底部操作区放在一起看，检查它们的左右边缘是否对齐。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/align-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/align-light.png">
  <img alt="改进前，各行的起点不同。改进后，标题、列表和操作对齐。" src="docs/images/align-light.png" width="844">
</picture>

</details>

<details>
<summary><b>23</b>　开关紧跟对应的设置项。两端对齐容易把两者推到屏幕两边。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/switches-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/switches-light.png">
  <img alt="改进前，视线来回横跨整行。改进后，开关紧跟对应的设置。" src="docs/images/switches-light.png" width="844">
</picture>

</details>

<details>
<summary><b>24</b>　图标画布居中后，再看图形本身是否与文字对齐。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/center-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/center-light.png">
  <img alt="改进前，图标的画布居中。改进后，让图形和文字视觉居中。" src="docs/images/center-light.png" width="844">
</picture>

</details>

<details>
<summary><b>25</b>　收起重复的导航和统计，让首屏多显示几行文件。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/workspace-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/workspace-light.png">
  <img alt="改进前，要先滚过导航和统计。改进后，同样高度多看几行内容。" src="docs/images/workspace-light.png" width="844">
</picture>

</details>

<details>
<summary><b>26</b>　正文需要限制行宽，日历的时间轴却可以铺满整页。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/width-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/width-light.png">
  <img alt="改进前，日程挤在页面正中。改进后，让时间轴铺满可用宽度。" src="docs/images/width-light.png" width="844">
</picture>

</details>

<details>
<summary><b>27</b>　头像可以横跨封面和资料区，不必单独占一行。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/profile-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/profile-light.png">
  <img alt="改进前，头像单独占一行。改进后，头像跨过背景边界。" src="docs/images/profile-light.png" width="844">
</picture>

</details>

### 配色

<details>
<summary><b>28</b>　先定一组色阶，再从中选出按钮的默认、悬停和按下颜色。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/scale-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/scale-light.png">
  <img alt="改进前，同一操作用了几种蓝。改进后，从同一色阶选出各状态。" src="docs/images/scale-light.png" width="844">
</picture>

</details>

<details>
<summary><b>29</b>　主题色可以取自产品本身。花店用叶片的绿色就很合适。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/theme-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/theme-light.png">
  <img alt="改进前，花店套用默认蓝色。改进后，从花叶中取色。" src="docs/images/theme-light.png" width="844">
</picture>

</details>

<details>
<summary><b>30</b>　预算表里只有超支的那一项标红，一眼就能找到。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/accent-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/accent-light.png">
  <img alt="改进前，每一类都在吸引注意。改进后，让超支的项目先被看到。" src="docs/images/accent-light.png" width="844">
</picture>

</details>

<details>
<summary><b>31</b>　把红色留给最后一步的「删除文件」按钮，取消按钮用普通样式。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/danger-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/danger-light.png">
  <img alt="改进前，每个动作各有一种颜色。改进后，红色留给最后的删除操作。" src="docs/images/danger-light.png" width="844">
</picture>

</details>

<details>
<summary><b>32</b>　渐变放在专辑封面里，页面背景和标题保持纯色。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/gradient-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/gradient-light.png">
  <img alt="改进前，背景、标题和按钮都渐变。改进后，只在专辑图案里保留渐变。" src="docs/images/gradient-light.png" width="844">
</picture>

</details>

### 字体、文本与表格

<details>
<summary><b>33</b>　书名可以用宋体，页码用等宽数字逐行对齐。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/fonts-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/fonts-light.png">
  <img alt="改进前，书名、作者和页码同字体。改进后，用宋体排书名，等宽数字排页码。" src="docs/images/fonts-light.png" width="844">
</picture>

</details>

<details>
<summary><b>34</b>　用字体、字距和留白区分标题层级，去掉标题上方重复的图标和徽章。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/titles-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/titles-light.png">
  <img alt="改进前，用徽章装饰标题。改进后，用字体、字距和留白分层。" src="docs/images/titles-light.png" width="844">
</picture>

</details>

<details>
<summary><b>35</b>　控制正文行宽。行越长，行距可适当放宽，大号粗标题则可以收紧。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/leading-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/leading-light.png">
  <img alt="改进前，长行密排，标题却很松。改进后，缩短行宽，放宽正文行距。" src="docs/images/leading-light.png" width="844">
</picture>

</details>

<details>
<summary><b>36</b>　多行说明左对齐，让每一行从同一位置开始。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/paragraph-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/paragraph-light.png">
  <img alt="改进前，每一行都要重新找起点。改进后，让下一行从同一位置开始。" src="docs/images/paragraph-light.png" width="844">
</picture>

</details>

<details>
<summary><b>37</b>　退改条件要看得清。用灰度区分主次，保留正常字号。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/small-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/small-light.png">
  <img alt="改进前，把退改条件缩成小字。改进后，保留字号，用灰度区分。" src="docs/images/small-light.png" width="844">
</picture>

</details>

<details>
<summary><b>38</b>　两份文件都以 v7.pdf 结尾。省略中间一段，把「给客户」和「内部吐槽」留下来。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/filename-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/filename-light.png">
  <img alt="改进前，两个文件名只剩相同的开头。改进后，末尾分别显示「给客户_v7.pdf」和「内部吐槽_v7.pdf」。" src="docs/images/filename-light.png" width="844">
</picture>

</details>

<details>
<summary><b>39</b>　金额右对齐，商品规格放到品名下方，给第二行留足高度。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/table-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/table-light.png">
  <img alt="改进前，金额难比较，备注被截断。改进后，分行放备注，按小数点对齐。" src="docs/images/table-light.png" width="844">
</picture>

</details>

### 边框、圆角与阴影

<details>
<summary><b>40</b>　菜名、数量和金额各自对齐，合计行加浅底色，每道菜就不用单独画框了。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/borders-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/borders-light.png">
  <img alt="改进前，订单和每道菜都描边。改进后，靠列对齐，浅底区分合计。" src="docs/images/borders-light.png" width="844">
</picture>

</details>

<details>
<summary><b>41</b>　左侧彩条用来提示邮件漏了附件，标题和正文不需要跟着加。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/stripe-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/stripe-light.png">
  <img alt="改进前，标题和正文也有彩条。改进后，只标出遗漏附件的提醒。" src="docs/images/stripe-light.png" width="844">
</picture>

</details>

<details>
<summary><b>42</b>　圆角大小跟着控件尺寸走，输入框和按钮不必全做成胶囊形。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/radius-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/radius-light.png">
  <img alt="改进前，从外框到输入框全是胶囊。改进后，按控件大小收小圆角。" src="docs/images/radius-light.png" width="844">
</picture>

</details>

<details>
<summary><b>43</b>　圆角容器尽量不超过两层。歌单里的曲目靠封面和对齐就能分清。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/nested-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/nested-light.png">
  <img alt="改进前，歌单里每首歌又是一张卡。改进后，用封面和对齐组织曲目。" src="docs/images/nested-light.png" width="844">
</picture>

</details>

<details>
<summary><b>44</b>　阴影用来交代谁浮在上面。排序菜单展开时，下面的列表不用投影。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/shadow-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/shadow-light.png">
  <img alt="改进前，所有元素都在浮动。改进后，只有展开的菜单投影。" src="docs/images/shadow-light.png" width="844">
</picture>

</details>

### 图标、图片与装饰

<details>
<summary><b>45</b>　小图标放大后线条容易过粗，大尺寸可以换成细节更丰富的插画。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/iconSize-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/iconSize-light.png">
  <img alt="改进前，放大后线条过粗。改进后，为大尺寸补上细节。" src="docs/images/iconSize-light.png" width="844">
</picture>

</details>

<details>
<summary><b>46</b>　工具栏只给当前选中的图标加底色。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/iconBox-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/iconBox-light.png">
  <img alt="改进前，图标各有一块彩色底板。改进后，只突出当前选中的工具。" src="docs/images/iconBox-light.png" width="844">
</picture>

</details>

<details>
<summary><b>47</b>　图片边缘和背景接近时，加一条细边框。亮色和暗色下都看一遍。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/edges-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/edges-light.png">
  <img alt="改进前，白底和黑底画布融入背景。改进后，用细线框出画布边缘。" src="docs/images/edges-light.png" width="844">
</picture>

</details>

<details>
<summary><b>48</b>　电影票上加一排齿孔，留一截票根。装饰也可以单纯为了好看。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/decoration-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/decoration-light.png">
  <img alt="改进前，套用通用卡片样式。改进后，用齿孔和票根装饰电影票。" src="docs/images/decoration-light.png" width="844">
</picture>

</details>

### 交互与操作

<details>
<summary><b>49</b>　导航链接可以省去箭头，正文里的链接要在鼠标移上去之前就能认出来。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/links-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/links-light.png">
  <img alt="改进前，每个链接都加箭头。改进后，区分导航链接和文中链接。" src="docs/images/links-light.png" width="844">
</picture>

</details>

<details>
<summary><b>50</b>　发布、存草稿、取消三个操作里，只突出「发布」。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/priority-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/priority-light.png">
  <img alt="改进前，三个按钮同样显眼。改进后，突出发布，弱化次要操作。" src="docs/images/priority-light.png" width="844">
</picture>

</details>

<details>
<summary><b>51</b>　「运输中」只是状态，别把它画得比「查看配送详情」更像按钮。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/affordance-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/affordance-light.png">
  <img alt="改进前，状态也像能点的按钮。改进后，只有可展开的详情响应操作。" src="docs/images/affordance-light.png" width="844">
</picture>

</details>

<details>
<summary><b>52</b>　相册改名，直接在列表里改就行，省去两层弹窗。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/modal-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/modal-light.png">
  <img alt="改进前，查看和改名各弹一层。改进后，留在原列表里改名。" src="docs/images/modal-light.png" width="844">
</picture>

</details>

<details>
<summary><b>53</b>　跳页只要填一个页码，弹窗没必要占半个屏幕。菜单和抽屉也要按内容调整。</summary>

工具菜单紧挨着按钮展开。点在文字右边的空白处，也能选中这一行。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/reader-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/reader-light.png">
  <img alt="改进前，点在「目录」右边的空白处没有反应。改进后，鼠标移到这里就会高亮整行，点击即可打开目录。" src="docs/images/reader-light.png" width="844">
</picture>

目录抽屉里，页码靠右对齐，当前读到的章节用底色标出来。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/reader-contents-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/reader-contents-light.png">
  <img alt="改进前，页码紧跟章名。改进后，页码靠右排成一列，正在阅读的「写在前面」和第 86 页一同高亮。" src="docs/images/reader-contents-light.png" width="844">
</picture>

跳页弹窗的大小由输入框和按钮决定。总页数放在输入框旁边。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/reader-jump-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/reader-jump-light.png">
  <img alt="改进前，跳页弹窗几乎盖住整页。改进后，弹窗缩小，输入框旁显示总页数。" src="docs/images/reader-jump-light.png" width="844">
</picture>

</details>

<details>
<summary><b>54</b>　在待办事项旁放一个复选框，勾选完成时不用离开列表。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/steps-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/steps-light.png">
  <img alt="改进前，进入详情再编辑、保存、返回。改进后，在任务旁直接勾选。" src="docs/images/steps-light.png" width="844">
</picture>

</details>

<details>
<summary><b>55</b>　保存成功就在原按钮上显示「已保存」，少弹一次通知。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/toast-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/toast-light.png">
  <img alt="改进前，每次操作都弹出通知。改进后，在按钮原位确认结果。" src="docs/images/toast-light.png" width="844">
</picture>

</details>

<details>
<summary><b>56</b>　搜索无结果时提供「清空搜索」，首次使用时提供「新建收藏夹」。</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/empty-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/empty-light.png">
  <img alt="改进前，只剩表头和空分页。改进后，根据原因给出下一步。" src="docs/images/empty-light.png" width="844">
</picture>

</details>

---

[产品与层级](skills/humanize-ui/references/foundations.md) · [布局与排版](skills/humanize-ui/references/layout.md) · [组件与操作](skills/humanize-ui/references/components.md)

[反馈问题](https://github.com/WCY-dt/humanize-ui/issues) · [贡献指南](CONTRIBUTING.md) · [MIT 许可证](LICENSE)
