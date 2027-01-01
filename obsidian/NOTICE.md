# 上游说明 —— Minimal Theme for Obsidian 9.1.4

> 一句话：这是 **Minimal 9.1.4 的改色版**——上游原文逐字节保留，青瓷只通过 `celadon.css` 叠层盖在它上面。

`Celadon` 的 Obsidian 主题基于 **Minimal 9.1.4**。应用外壳、组件与交互结构来自 Minimal 原文；
Celadon 在 `celadon.css` 中追加了青瓷色板，并对**文档阅读区的正文排版**做了重构
（行宽 46rem、行高 1.9、标题层级、列表、引用块、表格、代码块、callout 间距与链接下划线，见 §10）。
这些是 Celadon 的衍生改动，不是 Minimal 原版所有；上游版权与 MIT 许可仍完整保留。

| 项 | 值 |
|---|---|
| 上游 | Minimal Theme for Obsidian |
| 作者 | Steph Ango（@kepano） |
| 版本 | 9.1.4（manifest 的 `minAppVersion` 为 1.14.0） |
| 许可 | MIT License，Copyright 2020–2026 Steph Ango (@kepano) |
| 上游 `theme.css` SHA-256 | `B63EF8A162529A06A945B51A4DACF73333B1D273660BE26C86DEF455584996A8` |
| 上游 `manifest.json` SHA-256 | `67A4FF8E848607644A3092BB5B016C934DBA0672A3411143E314348AC6D4F7E7` |
| 上游项目主页 | https://github.com/kepano/obsidian-minimal |

`upstream/minimal-9.1.4.theme.css` 是上游 `theme.css` 的逐字节副本（MIT 头注释原样保留）。
`build.py` 每次构建都校验它的 SHA-256；改上游必须同步更新版本号、哈希与许可证说明。

## MIT License

Copyright (c) 2020-2026 Steph Ango (@kepano)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## Celadon 改色部分

- 叠加源：`celadon.css`（仓库内的 `theme.css` 即由 `build.py` 生成：上游逐字节 + 叠加层）。
- 色板：仓库根 `palette.json`（浅/深各 34 项，青瓷色值自 0.9.1 未变）。
- 字体：主题不设字体族，不含 `@font-face`、远程 URL 或字体载荷；字体由 Obsidian「设置 → 外观 → 字体」控制（推荐 Interface font / Text font = `Noto Sans SC`，Monospace font = `JetBrains Mono NL`）。`celadon.css` §1 仅保留 `--font-editor: var(--font-text)` 桥接，让 GUI 的 Text font 到达编辑视图。
- 排版：Celadon 叠加层 §10 在文档区重构正文（46rem 宽列、1.9 行高、30/24/19/17/15/14px 标题级、15px 表格/代码、引用带/表头带/链接下划线等）；Minimal 的外壳与交互形状未改。
- Celadon 改色部分同样按 MIT License 提供；Minimal 的版权与许可声明必须随主题保留。
