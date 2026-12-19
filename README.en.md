# Humanize UI

[简体中文](README.md) · [Download ZIP](https://github.com/WCY-dt/humanize-ui/releases/latest/download/humanize-ui.zip)

I collected the changes I keep asking AI coding assistants to make to SaaS web apps and turned them into an [Agent Skill](skills/humanize-ui/SKILL.md). Each of the [56 design checks](#56-design-checks) has a before-and-after screenshot.

## Install

In Codex, paste this into a conversation.

```text
$skill-installer Install https://github.com/WCY-dt/humanize-ui/tree/main/skills/humanize-ui
```

Or run the following command in your terminal and choose the client and installation scope.

```sh
npx skills add WCY-dt/humanize-ui
```

<details>
<summary>Client-specific commands, manual installation, updates and removal</summary>

The [Skills CLI](https://github.com/vercel-labs/skills) requires Node.js, npx and Git. These commands skip prompts and install in the current project. Replace `-p` with `-g` to install for your user.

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

Start a new conversation. Use `$humanize-ui` in Codex or `/humanize-ui` in Claude Code. You can ask for a review, request a specific change, or build a page from scratch.

```text
$humanize-ui Review this settings screenshot. What makes it look AI-generated?
Suggest changes without editing files.
```

```text
/humanize-ui Fix the file list. The truncated names hide which PDF I can send to the client.
Keep sorting and multi-select intact.
```

```text
$humanize-ui Build a dispatch page with our existing components.
Help warehouse staff find orders that are about to miss pickup.
```

## 56 design checks

Expand a check to see the original on the left and the revision on the right. The examples and [rule files](skills/humanize-ui/SKILL.md) are in Chinese. The skill asks the agent to respond in your language.

[Product and content](#product-and-content) · [Design system](#design-system) · [Information hierarchy](#information-hierarchy) · [Layout and spacing](#layout-and-spacing) · [Color](#color) · [Typography and tables](#typography-and-tables) · [Borders, corners and shadows](#borders-corners-and-shadows) · [Icons, images and decoration](#icons-images-and-decoration) · [Interactions](#interactions)

### Product and content

<details open>
<summary><b>01</b>　Once someone picks a screening, show the seats. Viewing history belongs on the profile page.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/cinema-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/cinema-light.png">
  <img alt="Viewing history and a separate seat button give way to a seat map for the selected screening." src="docs/images/cinema-light.png" width="844">
</picture>

</details>

<details>
<summary><b>02</b>　Open the translator with the source and translation in view. Skip the sales pitch and the extra start button.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/translate-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/translate-light.png">
  <img alt="The translation fills the space previously occupied by a slogan and a start button." src="docs/images/translate-light.png" width="844">
</picture>

</details>

<details>
<summary><b>03</b>　Put the next meeting's time and location where the daily greeting used to be.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/agenda-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/agenda-light.png">
  <img alt="The upcoming 09:30 meeting takes the place of a greeting." src="docs/images/agenda-light.png" width="844">
</picture>

</details>

<details>
<summary><b>04</b>　Show the estimated wait of 24 minutes. Put the calculation behind the info icon and drop the redundant disclaimer.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/waitTime-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/waitTime-light.png">
  <img alt="The queue ticket shows a 24-minute wait. A tooltip explains the estimate of three minutes per table with eight tables ahead." src="docs/images/waitTime-light.png" width="844">
</picture>

</details>

<details>
<summary><b>05</b>　Give the email signature editor room. An empty margin doesn't need a sidebar full of tips.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/signature-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/signature-light.png">
  <img alt="Removing the tips sidebar gives the email signature a wider editing area." src="docs/images/signature-light.png" width="844">
</picture>

</details>

<details>
<summary><b>06</b>　Let the warehouse team go straight to the three orders about to miss their deadline.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/shipping-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/shipping-light.png">
  <img alt="The revised screen shows the first deadline at 15:40 and a button to process the three urgent orders." src="docs/images/shipping-light.png" width="844">
</picture>

</details>

<details>
<summary><b>07</b>　“3 minutes less than last week” saves patients a calculation and tells them what changed.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/trend-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/trend-light.png">
  <img alt="The revised wait time reads 12 minutes this week, down 3 minutes from last week. The other counts lose their trend arrows." src="docs/images/trend-light.png" width="844">
</picture>

</details>

<details>
<summary><b>08</b>　Use article covers to tell stories apart. Identical file icons give no clues.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/gallery-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/gallery-light.png">
  <img alt="Three different article covers replace three identical file icons." src="docs/images/gallery-light.png" width="844">
</picture>

</details>

### Design system

<details>
<summary><b>09</b>　Choose a small set of type styles, colors and dimensions. Reuse them across related controls.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/tokens-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/tokens-light.png">
  <img alt="The invitation form uses consistent sizing, corner radii and colors." src="docs/images/tokens-light.png" width="844">
</picture>

</details>

<details>
<summary><b>10</b>　Use spacing to group controls. This form uses 4, 12 and 24 px gaps for three levels of separation.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/spacing-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/spacing-light.png">
  <img alt="The highlighted gaps show which labels, fields and buttons belong together." src="docs/images/spacing-light.png" width="844">
</picture>

</details>

<details>
<summary><b>11</b>　Style form controls consistently while preserving native keyboard behavior and visible focus.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/form-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/form-light.png">
  <img alt="Text and select controls now share sizing and focus styles." src="docs/images/form-light.png" width="844">
</picture>

</details>

### Information hierarchy

<details>
<summary><b>12</b>　Make the amount due easier to spot than discounts and reward points.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/focus-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/focus-light.png">
  <img alt="The amount due, ¥48, stands out from loyalty points and discounts." src="docs/images/focus-light.png" width="844">
</picture>

</details>

<details>
<summary><b>13</b>　Keep the heading structure intact while giving the storage reading more visual weight than the page title.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/hierarchy-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/hierarchy-light.png">
  <img alt="The 68 GB reading now carries more weight than the storage heading." src="docs/images/hierarchy-light.png" width="844">
</picture>

</details>

<details>
<summary><b>14</b>　When a meeting moves, bolding the new room name can be enough.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/emphasis-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/emphasis-light.png">
  <img alt="A bold room name replaces a boxed location alert." src="docs/images/emphasis-light.png" width="844">
</picture>

</details>

<details>
<summary><b>15</b>　Soften the timestamp so the message stands out. Keep both legible.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/tone-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/tone-light.png">
  <img alt="The message has stronger contrast than its timestamp." src="docs/images/tone-light.png" width="844">
</picture>

</details>

<details>
<summary><b>16</b>　Arrange stations and times in travel order. Omit labels when position already conveys their meaning.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/ticket-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/ticket-light.png">
  <img alt="Departure and arrival are displayed in travel order instead of a grid of field names." src="docs/images/ticket-light.png" width="844">
</picture>

</details>

<details>
<summary><b>17</b>　Reserve a badge for the pending review. The author, date and comment count can stay plain.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/badges-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/badges-light.png">
  <img alt="Only the pending review status keeps a tinted background." src="docs/images/badges-light.png" width="844">
</picture>

</details>

<details>
<summary><b>18</b>　Export formats are alternatives. Numbering them makes them look like steps.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/numbers-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/numbers-light.png">
  <img alt="PDF, PNG and JPG are presented as choices with no step numbers." src="docs/images/numbers-light.png" width="844">
</picture>

</details>

### Layout and spacing

<details>
<summary><b>19</b>　Keep each event's time close to its venue and leave a larger gap between events.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/group-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/group-light.png">
  <img alt="A larger gap separates the talk from the souvenir sale. Each venue sits just below its event." src="docs/images/group-light.png" width="844">
</picture>

</details>

<details>
<summary><b>20</b>　Give the notification switch space to operate. Keep the login history compact.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/density-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/density-light.png">
  <img alt="The notification control gets more room while login records remain compact." src="docs/images/density-light.png" width="844">
</picture>

</details>

<details>
<summary><b>21</b>　On wide settings pages, place the section description beside the controls.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/columns-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/columns-light.png">
  <img alt="The weekly report schedule sits beside its description." src="docs/images/columns-light.png" width="844">
</picture>

</details>

<details>
<summary><b>22</b>　Align the page heading, file rows and footer actions to a shared edge.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/align-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/align-light.png">
  <img alt="Vertical guides mark common edges for the title, rows and download action." src="docs/images/align-light.png" width="844">
</picture>

</details>

<details>
<summary><b>23</b>　Keep a switch near its label, even when the row spans a wide screen.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/switches-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/switches-light.png">
  <img alt="Switches move from the far side of the panel to their labels." src="docs/images/switches-light.png" width="844">
</picture>

</details>

<details>
<summary><b>24</b>　Once the icon box is centered, check the visible shape against the text.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/center-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/center-light.png">
  <img alt="A center line shows the offset between the envelope drawing and its canvas." src="docs/images/center-light.png" width="844">
</picture>

</details>

<details>
<summary><b>25</b>　Condense repeated navigation and stats to fit more files above the fold.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/workspace-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/workspace-light.png">
  <img alt="A compact toolbar leaves room for all five file rows." src="docs/images/workspace-light.png" width="844">
</picture>

</details>

<details>
<summary><b>26</b>　Constrain long text, but let the calendar timeline use the available width.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/width-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/width-light.png">
  <img alt="The weekly schedule expands to fill the panel." src="docs/images/width-light.png" width="844">
</picture>

</details>

<details>
<summary><b>27</b>　A profile photo can straddle the cover and bio, freeing a row.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/profile-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/profile-light.png">
  <img alt="The avatar overlaps the banner and the profile area." src="docs/images/profile-light.png" width="844">
</picture>

</details>

### Color

<details>
<summary><b>28</b>　Choose default, hover and pressed colors from the same scale.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/scale-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/scale-light.png">
  <img alt="The save button states use shades from one blue scale." src="docs/images/scale-light.png" width="844">
</picture>

</details>

<details>
<summary><b>29</b>　Take a cue from the product. Leaf green fits this florist's order form.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/theme-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/theme-light.png">
  <img alt="The florist's booking button matches the leaves." src="docs/images/theme-light.png" width="844">
</picture>

</details>

<details>
<summary><b>30</b>　Highlight the category over budget. The others can share a color.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/accent-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/accent-light.png">
  <img alt="Only the ¥80 overrun is highlighted." src="docs/images/accent-light.png" width="844">
</picture>

</details>

<details>
<summary><b>31</b>　Use a neutral Cancel button and reserve red for the final Delete file action.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/danger-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/danger-light.png">
  <img alt="The file name and Cancel button lose their accent colors. Delete file stays red." src="docs/images/danger-light.png" width="844">
</picture>

</details>

<details>
<summary><b>32</b>　Keep the gradient on the album art and use solid colors for the title and background.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/gradient-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/gradient-light.png">
  <img alt="The gradient stays on the penguin album cover. The title, background and play button use solid colors." src="docs/images/gradient-light.png" width="844">
</picture>

</details>

### Typography and tables

<details>
<summary><b>33</b>　Set the book title in a serif face and align page numbers with tabular figures.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/fonts-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/fonts-light.png">
  <img alt="The book title uses a serif face and the page numbers align." src="docs/images/fonts-light.png" width="844">
</picture>

</details>

<details>
<summary><b>34</b>　Use type, tracking and spacing to distinguish headings. Drop the extra icon and badge above the title.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/titles-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/titles-light.png">
  <img alt="The extra badge disappears and spacing distinguishes the chapter from its heading." src="docs/images/titles-light.png" width="844">
</picture>

</details>

<details>
<summary><b>35</b>　Limit line length, increase leading on wider paragraphs and tighten large, bold headlines.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/leading-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/leading-light.png">
  <img alt="A tighter heading pairs with narrower and more generously spaced body text." src="docs/images/leading-light.png" width="844">
</picture>

</details>

<details>
<summary><b>36</b>　Left-align long notices so readers can find the start of each line.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/paragraph-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/paragraph-light.png">
  <img alt="The lines of the library’s lost-and-found notice now share a left edge." src="docs/images/paragraph-light.png" width="844">
</picture>

</details>

<details>
<summary><b>37</b>　Keep refund terms legible. Adjust contrast before shrinking text.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/small-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/small-light.png">
  <img alt="The refund policy below the ticket price is readable at the regular text size." src="docs/images/small-light.png" width="844">
</picture>

</details>

<details>
<summary><b>38</b>　Both filenames end in v7.pdf. Truncate the middle so readers can tell the client copy from the internal notes.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/filename-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/filename-light.png">
  <img alt="The two truncated PDFs now show different endings, 给客户_v7.pdf for the client and 内部吐槽_v7.pdf for internal comments." src="docs/images/filename-light.png" width="844">
</picture>

</details>

<details>
<summary><b>39</b>　Right-align amounts. Give product details a second line beneath the item name.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/table-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/table-light.png">
  <img alt="Separate product and variant lines leave room for aligned prices." src="docs/images/table-light.png" width="844">
</picture>

</details>

### Borders, corners and shadows

<details>
<summary><b>40</b>　Align receipt columns and tint the total row. Each dish can do without its own border.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/borders-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/borders-light.png">
  <img alt="The receipt separates the total with a subtle background." src="docs/images/borders-light.png" width="844">
</picture>

</details>

<details>
<summary><b>41</b>　Save the colored left border for the missing attachment warning.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/stripe-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/stripe-light.png">
  <img alt="Only the missing attachment warning retains the colored edge." src="docs/images/stripe-light.png" width="844">
</picture>

</details>

<details>
<summary><b>42</b>　Scale corner radii to the controls. Input fields and buttons don't all need pill shapes.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/radius-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/radius-light.png">
  <img alt="The newsletter signup field and button use smaller radii." src="docs/images/radius-light.png" width="844">
</picture>

</details>

<details>
<summary><b>43</b>　Keep rounded containers to two levels where possible. Covers and alignment already separate tracks.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/nested-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/nested-light.png">
  <img alt="Cover art and aligned durations replace the boxes around every song." src="docs/images/nested-light.png" width="844">
</picture>

</details>

<details>
<summary><b>44</b>　Give the open menu a shadow to show that it floats above the list.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/shadow-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/shadow-light.png">
  <img alt="The open sort menu is the only surface casting a shadow." src="docs/images/shadow-light.png" width="844">
</picture>

</details>

### Icons, images and decoration

<details>
<summary><b>45</b>　A small icon can look heavy when enlarged. At larger sizes, choose a more detailed illustration.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/iconSize-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/iconSize-light.png">
  <img alt="A detailed envelope drawing replaces an enlarged outline icon." src="docs/images/iconSize-light.png" width="844">
</picture>

</details>

<details>
<summary><b>46</b>　Use a background only for the selected tool.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/iconBox-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/iconBox-light.png">
  <img alt="Only the selected left-align control has a background." src="docs/images/iconBox-light.png" width="844">
</picture>

</details>

<details>
<summary><b>47</b>　Add a fine outline where an image blends into the page. Check both light and dark themes.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/edges-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/edges-light.png">
  <img alt="A fine outline separates the light and dark headphone photos from their backgrounds." src="docs/images/edges-light.png" width="844">
</picture>

</details>

<details>
<summary><b>48</b>　Small details can be purely decorative. A perforated stub makes this ticket look like one from the cinema.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/decoration-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/decoration-light.png">
  <img alt="A movie ticket gains a skyline illustration and a perforated stub." src="docs/images/decoration-light.png" width="844">
</picture>

</details>

### Interactions

<details>
<summary><b>49</b>　Navigation links can lose the arrows. Inline links should be recognizable before hover.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/links-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/links-light.png">
  <img alt="Inline links remain underlined while navigation loses redundant arrows." src="docs/images/links-light.png" width="844">
</picture>

</details>

<details>
<summary><b>50</b>　Give Publish priority over Save draft and Cancel.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/priority-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/priority-light.png">
  <img alt="Publish stands out from Save draft and Cancel." src="docs/images/priority-light.png" width="844">
</picture>

</details>

<details>
<summary><b>51</b>　In transit is a status. View delivery details is the action.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/affordance-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/affordance-light.png">
  <img alt="The delivery status reads as a label and the details control expands the route." src="docs/images/affordance-light.png" width="844">
</picture>

</details>

<details>
<summary><b>52</b>　Rename albums directly in the list to avoid stacking two dialogs.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/modal-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/modal-light.png">
  <img alt="The photo album name can be edited in its original row." src="docs/images/modal-light.png" width="844">
</picture>

</details>

<details>
<summary><b>53</b>　A page number takes one field. Fit the dialog to its contents and check the menu and drawer too.</summary>

Open the menu next to the Tools button. Make the entire row clickable, including the space beside the label.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/reader-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/reader-light.png">
  <img alt="After the change, hovering to the right of Contents highlights the entire row. Clicking there opens the drawer." src="docs/images/reader-light.png" width="844">
</picture>

Right-align the page numbers in the contents drawer and highlight the current chapter.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/reader-contents-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/reader-contents-light.png">
  <img alt="The contents drawer highlights the current chapter on page 86 and lines up the page numbers on the right." src="docs/images/reader-contents-light.png" width="844">
</picture>

Size the dialog to fit the input and buttons. Show the total page count next to the input.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/reader-jump-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/reader-jump-light.png">
  <img alt="The smaller dialog shows the total page count beside the input and leaves the book visible behind it." src="docs/images/reader-jump-light.png" width="844">
</picture>

</details>

<details>
<summary><b>54</b>　Let people check off a task without leaving the list.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/steps-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/steps-light.png">
  <img alt="A checked task remains visible alongside the other two tasks." src="docs/images/steps-light.png" width="844">
</picture>

</details>

<details>
<summary><b>55</b>　Confirm a save on the button itself and skip the extra toast.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/toast-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/toast-light.png">
  <img alt="The Save button shows the saved state in place of a separate notification." src="docs/images/toast-light.png" width="844">
</picture>

</details>

<details>
<summary><b>56</b>　Offer Clear search for no results and Create folder for first use.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/empty-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/empty-light.png">
  <img alt="The empty search offers a button to clear the query instead of an empty table." src="docs/images/empty-light.png" width="844">
</picture>

</details>

---

[Foundations](skills/humanize-ui/references/foundations.md) · [Layout](skills/humanize-ui/references/layout.md) · [Components](skills/humanize-ui/references/components.md)

[Issues](https://github.com/WCY-dt/humanize-ui/issues) · [Contributing](CONTRIBUTING.md) · [MIT License](LICENSE)
