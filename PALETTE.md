# Celadon 青瓷 · 完整色板（1.0.0）

> 机器可读权威源：[`palette.json`](palette.json)（本页表格与数值均以它为准）。VS Code / Obsidian / Edge 三端主题都取自这同一套色板：主题里出现的每个十六进制色（含 `#RRGGBBAA` 透明变体）都必须能在下面的 light / dark 表里找到基色。
> 色值自 0.9.1 起未变；0.9.5 新增 `error` 与 7 个 `syntax*` 键。

![色板预览](assets/palette-preview.png)

## 1. 语义色（24）

| Token | Light | Dark | 用途 |
|---|---|---|---|
| `bg` | `#FAF8F1` | `#24211D` | 页面 / 画布底色 |
| `surface` | `#F6F2E8` | `#1D1B18` | 侧栏、状态栏、卡片 |
| `surfaceAlt` | `#F3EFE7` | `#2E2A24` | 输入框、次级面板 / 浮层底 |
| `text` | `#2B2B2B` | `#DED8CC` | 正文 |
| `textMuted` | `#67635B` | `#ADA395` | 次要文字、状态栏 |
| `textFaint` | `#776D5E` | `#9A9184` | 行号、占位符等非关键文字（不用于正文） |
| `line` | `#E5DED0` | `#443E35` | 分隔线、表格线、节点描边（弱线，有意低于 3:1） |
| `lineStrong` | `#B9AD9B` | `#5A5245` | 缩进参考线、强调分隔 |
| `accent` | `#496879` | `#8FAEBD` | 主按钮、选中、强调 |
| `accentHover` | `#405E6C` | `#A8C2CD` | 强调悬停 |
| `accentSoft` | `#DDE6EA` | `#384C55` | 选中背景 |
| `link` | `#3F6579` | `#8FAEBD` | 链接 |
| `linkHover` | `#345A6B` | `#A8C2CD` | 链接悬停 |
| `highlight` | `#F4E5AD` | `#5E512F` | 搜索命中 / 荧光笔 |
| `active` | `#EDE7DB` | `#3A342C` | 悬停 / 当前项 |
| `selection` | `#DDE6EA` | `#384C55` | 选区 / 文本选中背景（与 accentSoft 同值，独立令牌） |
| `codeBg` | `#F2EEE6` | `#332E27` | 行内代码底 |
| `codeBlock` | `#F2EEE6` | `#2E2A24` | 代码块底 |
| `lineControl` | `#8A8274` | `#887F6F` | 控件边框、滚动条滑块（≥3:1） |
| `find` | `#E8D48F` | `#584D2C` | 查找的当前匹配 |
| `comment` | `#6F685F` | `#9A9184` | 注释、内联提示 |
| `dim` | `#6B6459` | `#9A9184` | 弱提示（未跟踪、排队、meta） |
| `const` | `#4A6F82` | `#8FB0C2` | 常量 / 特殊变量（语法高亮） |
| `chartY` | `#8A6A1F` | `#D4B896` | 图表黄 |

## 2. 错误与语法专用（8）

| Token | Light | Dark | 用途 |
|---|---|---|---|
| `error` | `#8A4A42` | `#C98A7D` | 错误语义（诊断、Git 删除、--text-error） |
| `syntaxPunct` | `#4B4640` | `#BBB6AE` | 标点 / 分隔符 / 括号基准 |
| `syntaxString` | `#72691F` | `#C6D08A` | 字符串 / HTML 属性值 |
| `syntaxEscape` | `#AC4C1A` | `#E9A88F` | 转义 / 正则 / 装饰器 / 宏 |
| `syntaxAttr` | `#5E4A80` | `#EDCBEE` | 属性名 / YAML 键 |
| `syntaxConst` | `#124457` | `#BFD5DE` | 常量 / 枚举成员 |
| `syntaxParam` | `#2E6E66` | `#8FB5A2` | 参数 / 成员访问 |
| `syntaxTag` | `#3F6579` | `#8FAEBD` | 标签（= type 钢蓝） |

## 3. 12 类语法色（VS Code 与 Obsidian 同色）

| 类别 | Light | Dark | 来源 |
|---|---|---|---|
| 注释 | `#6F685F` | `#9A9184` | comment 键 |
| 标点 | `#4B4640` | `#BBB6AE` | syntaxPunct |
| 关键字 | `#7A4A6B` | `#C0A3C9` | ansi16[5] 品红 |
| 属性名 | `#5E4A80` | `#EDCBEE` | syntaxAttr |
| 字符串 | `#72691F` | `#C6D08A` | syntaxString |
| 函数 | `#46704F` | `#A3B18A` | ansi16[2] 绿 |
| 数字 | `#8A5A2A` | `#D4B896` | ansi16[11] 亮黄（浅）/ ansi16[3] 黄（深） |
| 转义 / 正则 | `#AC4C1A` | `#E9A88F` | syntaxEscape |
| 类型 | `#3F6579` | `#8FAEBD` | syntaxTag |
| 常量 | `#124457` | `#BFD5DE` | syntaxConst |
| 参数 | `#2E6E66` | `#8FB5A2` | syntaxParam |
| 标签 | `#3F6579` | `#8FAEBD` | syntaxTag |

## 4. 终端 ANSI 16 色

| # | 名称 | Light | Dark |
|---|---|---|---|
| 0 | 黑 black | `#2B2B2B` | `#5A5245` |
| 1 | 红 red | `#8A4A42` | `#C98A7D` |
| 2 | 绿 green | `#46704F` | `#A3B18A` |
| 3 | 黄 yellow | `#A05A20` | `#D4B896` |
| 4 | 蓝 blue | `#3F6579` | `#8FAEBD` |
| 5 | 品红 magenta | `#7A4A6B` | `#C0A3C9` |
| 6 | 青 cyan | `#4A6F82` | `#A8C2CD` |
| 7 | 白 white | `#67635B` | `#DED8CC` |
| 8 | 亮黑 bright black | `#6B6459` | `#9A9184` |
| 9 | 亮红 bright red | `#A05A20` | `#DBA196` |
| 10 | 亮绿 bright green | `#5F7040` | `#BCC7A6` |
| 11 | 亮黄 bright yellow | `#8A5A2A` | `#E0C9AC` |
| 12 | 亮蓝 bright blue | `#496879` | `#A8C2CD` |
| 13 | 亮品红 bright magenta | `#63527D` | `#D3BCDA` |
| 14 | 亮青 bright cyan | `#3F6B5A` | `#BFD5DE` |
| 15 | 亮白 bright white | `#2B2B2B` | `#EFEAE0` |

## 5. 图表 / 分支系列色（10）

| # | Light | Dark |
|---|---|---|
| 0 | `#496879` | `#8FAEBD` |
| 1 | `#46704F` | `#A3B18A` |
| 2 | `#A05A20` | `#D4B896` |
| 3 | `#7A4A6B` | `#C0A3C9` |
| 4 | `#3F6B5A` | `#8FB5A2` |
| 5 | `#8A4A42` | `#C98A7D` |
| 6 | `#63527D` | `#B49DC4` |
| 7 | `#8A5A2A` | `#8FB0C2` |
| 8 | `#3F6579` | `#9EBAC9` |
| 9 | `#5F7040` | `#A8B894` |

分支超过 10 条时循环复用，不新增色值。

## 6. 各端怎么取

### VS Code（`vscode/themes/*.json` 的 UI 键映射，27 条）

| Token | VS Code 键（light） | VS Code 键（dark） |
|---|---|---|
| `bg` | `editor.background` | `editor.background` |
| `text` | `editor.foreground` | `editor.foreground` |
| `surface` | `sideBar.background` | `sideBar.background` |
| `surfaceAlt` | `input.background` | `input.background` |
| `textMuted` | `statusBar.foreground` | `statusBar.foreground` |
| `textFaint` | `editorLineNumber.foreground` | `editorLineNumber.foreground` |
| `line` | `editorIndentGuide.background1` | `editorIndentGuide.background1` |
| `lineStrong` | `editorIndentGuide.activeBackground1` | — |
| `accent` | `button.background` | `button.background` |
| `accentSoft` | `editor.selectionBackground` | `editor.selectionBackground` |
| `link` | `textLink.foreground` | `textLink.foreground` |
| `highlight` | `editor.findMatchHighlightBackground` | `editor.findMatchHighlightBackground` |
| `active` | `list.activeSelectionBackground` | `list.activeSelectionBackground` |
| `codeBg` | `textCodeBlock.background` | `textCodeBlock.background` |

### Obsidian（`obsidian/celadon.css`）

§2 / §3 把上面的语义色与语法色写成 `--celadon-*` CSS 变量（浅、深成对），§4–§6 覆盖 Obsidian 默认的 `--color-*` / `--mono-*` / accent 系列，§11 把阅读视图与实时预览的 token 桶拆到与 VS Code 同色。主题不声明任何字体族，字体走 Obsidian「设置 → 外观 → 字体」。

### Edge（`edge/{light,night}/manifest.json`，各 22 色）

| 清单键 | Light | Dark | 对应 Token（light / dark） |
|---|---|---|---|
| `frame` | `#F6F2E8` | `#1D1B18` | `surface` / `surface` |
| `frame_inactive` | `#F6F2E8` | `#1D1B18` | `surface` / `surface` |
| `toolbar` | `#FAF8F1` | `#2E2A24` | `bg` / `surfaceAlt` |
| `toolbar_text` | `#2B2B2B` | `#DED8CC` | `text` / `text` |
| `tab_text` | `#2B2B2B` | `#DED8CC` | `text` / `text` |
| `tab_background_text` | `#67635B` | `#ADA395` | `textMuted` / `textMuted` |
| `tab_background_text_inactive` | `#67635B` | `#ADA395` | `textMuted` / `textMuted` |
| `background_tab` | `#EDE7DB` | `#3A342C` | `active` / `active` |
| `background_tab_inactive` | `#EDE7DB` | `#3A342C` | `active` / `active` |
| `bookmark_text` | `#67635B` | `#ADA395` | `textMuted` / `textMuted` |
| `ntp_background` | `#FAF8F1` | `#24211D` | `bg` / `bg` |
| `ntp_text` | `#2B2B2B` | `#DED8CC` | `text` / `text` |
| `ntp_link` | `#3F6579` | `#8FAEBD` | `link` / `accent` |
| `ntp_header` | `#F3EFE7` | `#2E2A24` | `surfaceAlt` / `surfaceAlt` |
| `omnibox_background` | `#F3EFE7` | `#2E2A24` | `surfaceAlt` / `surfaceAlt` |
| `omnibox_text` | `#2B2B2B` | `#DED8CC` | `text` / `text` |
| `toolbar_button_icon` | `#496879` | `#8FAEBD` | `accent` / `accent` |
| `vertical_frame` | `#F6F2E8` | `#1D1B18` | `surface` / `surface` |
| `vertical_active_tab` | `#FAF8F1` | `#24211D` | `bg` / `bg` |
| `vertical_background_tab` | `#EDE7DB` | `#3A342C` | `active` / `active` |
| `vertical_tab_text` | `#2B2B2B` | `#DED8CC` | `text` / `text` |
| `vertical_tab_background_text` | `#67635B` | `#ADA395` | `textMuted` / `textMuted` |

### SumatraPDF 3.7（`sumatrapdf/themes/sumatrapdf-celadon-themes.txt`）

| 主题字段 | 取色 token（Day / Night 各取自己的 mode） |
|---|---|
| `TextColor` / `ActiveTabTextColor` / `NotificationHighlightTextColor` | `text` |
| `BackgroundColor` / `ControlBackgroundColor` / `TabBarBackgroundColor` / `InactiveTabBackgroundColor` | `surface` |
| `ActiveTabBackgroundColor` / `HotBackgroundColor` | `active` |
| `LinkColor` | `link` |
| `DisabledTextColor` | `textFaint` |
| `DarkerTextColor` | `textMuted` |
| `EdgeColor` / `HotEdgeColor` / `DisabledEdgeColor` | `lineStrong` / `lineControl` / `line` |
| `NotificationBackgroundColor` / `NotificationHighlightColor` | `surfaceAlt` / `highlight` |

PDF 页面底色开关 on（`FixedPageUI`）：`TextColor` = `text`、`BackgroundColor` = `bg`、`SelectionColor` = `5F` + `selection`（`#5FDDE6EA` / `#5F384C55`）；off 为原始颜色 `#000000 / #ffffff / #5FF5FC0C`。`ErrorBackgroundColor` 未设（由 SumatraPDF 派生）。

## 7. 排版与其他令牌（typography）

| 项 | 值 |
|---|---|
| 无衬线字体栈 | `Celadon Sans` → `Noto Sans SC` → `Microsoft YaHei` → `PingFang SC` → `Hiragino Sans GB` → `sans-serif` |
| 衬线字体栈 | `Noto Serif SC` → `Songti SC` → `SimSun` → `serif` |
| 等宽字体栈 | `JetBrains Mono NL` → `Cascadia Code` → `Consolas` → `monospace` |
| 基准字号 | 16 px |
| 行高（通用 / VS Code） | 1.78 |
| 加粗字重 | 600 |
| 圆角 | 8 px（小 4 px） |
| 正文对比度下限 | 4.5 : 1 |
| 控件边框 / 滚动条对比度下限 | 3.0 : 1 |
| Obsidian 正文行宽 | 46 rem；行高 1.9；段距 1.15 rem |
| Obsidian 标题 | H1–H6 = 30 / 24 / 19 / 17 / 15 / 14 px；inline title 32 px |
| Obsidian 表格 / 代码 | 15 px / 15 px |

## 8. 使用红线

1. 一个产物只用**一个**色板，不混浅深。
2. 不新增色值：不够用时从本表挑；确需新色先改 `palette.json`，再同步三端主题。
3. 正文不用 `textFaint`（只给行号、禁用项等非关键文字）；占位符用 `textMuted`。
4. 分支超过 10 条时循环复用，不插新色。
5. 交付前抽查：正文与 `bg` 的实际对比度 ≥ 4.5:1；控件边框 ≥ 3:1。
