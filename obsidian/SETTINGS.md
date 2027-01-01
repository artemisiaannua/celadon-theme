# Celadon 青瓷 · Obsidian 推荐设置

| # | 设置位置 | 推荐值 | 说明 |
|---|---|---|---|
| 1 | 设置 → 外观 → 主题 | `Celadon` | 需要 Obsidian 1.14.0+；把 `manifest.json`、`theme.css`、`NOTICE.md` 放进 `<vault>/.obsidian/themes/Celadon/` |
| 2 | 设置 → 外观 → 基础颜色方案 | 浅色 / 深色 / 跟随系统 都可 | 主题同时提供浅、深两套，随该方案切换 |
| 3 | 设置 → 外观 → 字体 → Interface font | `Noto Sans SC`（或你喜欢的无衬线） | 主题**不声明字体族**，全由这里控制 |
| 4 | 设置 → 外观 → 字体 → Text font | `Noto Sans SC` | `--font-editor` 桥接让编辑器文本也跟随它 |
| 5 | 设置 → 外观 → 字体 → Monospace font | `JetBrains Mono NL` | 代码 / 等宽 |
| 6 | 设置 → 编辑器 → 缩减行宽（Readable line length） | 开启 | 叠层把正文列宽定为 `--line-width: 46rem`（≈736px @16px）、行高 1.9、段距 1.15rem |
| 7 | 设置 → 外观 → 显示内联标题 | 开（默认） | 当笔记首块是 H1 时，主题会自动隐藏重复的文件名内联标题 |
| 8 | 设置 → 编辑器 → 拼写检查 | 按习惯 | 与主题无关 |

> 字体文件不随主题分发，请按各自的许可安装。排版参数（行宽 46rem、标题级 30/24/19/17/15/14px、表格与代码 15px 等）已写在 `celadon.css` §10，无需手动调。
