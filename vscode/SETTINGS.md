# Celadon 青瓷 · VS Code 推荐设置

主题本身只提供颜色与一个默认值（`editor.lineHeight: 1.78`），其余按需设置。

| # | 设置位置 | 推荐值 | 说明 |
|---|---|---|---|
| 1 | 颜色主题（`Ctrl+K Ctrl+T`） | `青瓷 · 浅色` / `青瓷 · 夜间` | 装入主题后可选 |
| 2 | `editor.fontFamily`（说明见下） | 正文：`Source Han Serif SC` 或 `Source Han Sans SC`；等宽：`JetBrains Mono` | 主题**不绑定字体**；本仓库不带字体文件，请自行安装并从许可允许的字体里选 |
| 3 | `terminal.integrated.fontFamily` | 同上的等宽字体（`JetBrains Mono`） | 可选 |
| 4 | `editor.lineHeight` | `1.78`（主题已通过 `configurationDefaults` 自动附加） | 无需手写；已在用户设置里显式指定过则以前者为准 |
| 5 | `editor.fontLigatures` | `false`（可选） | 等宽无连字更清爽 |
| 6 | 可选阅读模板 `vscode/settings.json` | 按需合并进用户设置 | 关闭小地图 / 面包屑 / 吸顶滚动，行内提示改为 `offUnlessPressed`，`hover.delay: 1200`，光标 `phase`，关闭行内灯泡等 |

> 说明：主题只改颜色，不改布局/字号；上面第 6 条是仓库提供的可选模板，不合并不影响主题。
