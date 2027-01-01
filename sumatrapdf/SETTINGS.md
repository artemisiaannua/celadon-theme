# Celadon 青瓷 · SumatraPDF 推荐设置（3.7+）

| # | 设置位置 | 推荐值 | 说明 |
|---|---|---|---|
| 1 | 设置 → 主题（或 `Ctrl+K` → `Set Theme 'Celadon Day'`） | `Celadon Day`（白天）/ `Celadon Night`（夜间） | 只换界面外壳；日 / 夜可手动切 |
| 2 | `DocumentColorsFollowTheme` | `off`（默认，不改 PDF 底色）；想联动时 `smart` | `off` = 保持 PDF 原样；`smart` 的取舍见 `README.md` |
| 3 | `FixedPageUI` 的 `TextColor / BackgroundColor / SelectionColor` | 保持默认 `#000000 / #ffffff / #5FF5FC0C` | 默认即“不改 PDF 底色”；用 `celadon-pagecolors-on.cmd` 时才会写入青瓷纸面色 |
| 4 | PDF 页面底色开关 | `celadon-pagecolors-on.cmd` / `-off.cmd`（或 `-Mode Keep -PageColors on\|off`） | on = 青瓷纸面（带纸面边界、矢量/图片原色）；off = 原始颜色 |
| 5 | 整套切换 | `celadon-day.cmd` / `celadon-night.cmd` / `celadon-default.cmd` | 外壳 + 页面开关一并处理；不带 `-PageColors` 时沿用当前开关 |
| 6 | 原生一键（可选） | 把 `native-shortcuts.txt` 写进设置：`Ctrl+Alt+T` 日↔夜、`Ctrl+Alt+P` 页面跟随开↔关 | 需 `smart` + `FixedPageUI` 默认色时，Toggle Light/Dark 才是完整的一键全量切换 |
| 7 | `LastLightTheme` / `LastDarkTheme` | `Celadon Day` / `Celadon Night` | 配合 `Theme = System` 跟随系统明暗；Toggle Light/Dark 也用它 |

> 本机建议（只想看白天 + 不改 PDF 底色）：`Theme = Celadon Day`、`DocumentColorsFollowTheme = off`、`FixedPageUI` 默认色，不需要任何快捷键 / 脚本。
