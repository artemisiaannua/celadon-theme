# Celadon 青瓷 · SumatraPDF 主题（3.7+）

面向 **SumatraPDF 3.7+** 的两套主题：`Celadon Day`（日间）与 `Celadon Night`（夜间），取自本仓库同一套色板（[`../palette.json`](../palette.json) / [`../PALETTE.md`](../PALETTE.md)），作为「同一色板在 PDF 阅读器上的利用示例」。主题只是设置文件里的 `Themes` 定义 + `Theme` + `FixedPageUI`，没有插件、不注入代码，零运行时开销。

> 四个平台示例之一（VS Code / Obsidian / Edge / SumatraPDF 都从同一套色板取色）。

## 文件

| 文件 | 说明 |
|---|---|
| `themes/sumatrapdf-celadon-themes.txt` | 两套主题的完整定义（3.7 主题字段 19 个里除 `ErrorBackgroundColor` 外全部设置 = 18 个字段，色值全部来自 `palette.json`）；替换进 `SumatraPDF-settings.txt` 的 `Themes [...]` 段 |
| `switch-celadon-theme.ps1` | 切换脚本（pwsh 7）：`-Mode Day\|Night\|Default\|Keep`、`-PageColors on\|off`、`-NoRestart`、`-SettingsPath`、`-ExePath`；优雅关闭 → 改设置 → 回读校验 → 重开 |
| `celadon-day.cmd` / `celadon-night.cmd` | 双击整套切到日 / 夜（保持当前页面底色开关状态） |
| `celadon-default.cmd` | 回到内置 `Light` 主题 + PDF 原始颜色 |
| `celadon-pagecolors-on.cmd` / `celadon-pagecolors-off.cmd` | 只切换「PDF 页面底色」：开启青瓷纸面 / 关闭恢复原始颜色（主题不变，当前须 Celadon Day/Night） |
| `native-shortcuts.txt` | 原生一键切换片段：`LastLightTheme` / `LastDarkTheme` + 两条 `Shortcuts` 命令面板 / 快捷键条目 |

## 主题（3.7 字段）

| 字段 | Celadon Day | Celadon Night | 来源 token |
|---|---|---|---|
| `TextColor` | `#2B2B2B` | `#DED8CC` | text |
| `BackgroundColor`（画布） | `#F6F2E8` | `#1D1B18` | surface |
| `ControlBackgroundColor`（菜单/工具栏/控件） | `#F6F2E8` | `#1D1B18` | surface |
| `TabBarBackgroundColor` | `#F6F2E8` | `#1D1B18` | surface |
| `ActiveTabBackgroundColor` | `#EDE7DB` | `#3A342C` | active |
| `ActiveTabTextColor` | `#2B2B2B` | `#DED8CC` | text |
| `InactiveTabBackgroundColor` | `#F6F2E8` | `#1D1B18` | surface |
| `LinkColor` | `#3F6579` | `#8FAEBD` | link |
| `DisabledTextColor` | `#776D5E` | `#9A9184` | textFaint |
| `DarkerTextColor` | `#67635B` | `#ADA395` | textMuted |
| `HotBackgroundColor` | `#EDE7DB` | `#3A342C` | active |
| `EdgeColor` / `HotEdgeColor` / `DisabledEdgeColor` | `#B9AD9B` / `#8A8274` / `#E5DED0` | `#5A5245` / `#887F6F` / `#443E35` | lineStrong / lineControl / line |
| `NotificationBackgroundColor` | `#F3EFE7` | `#2E2A24` | surfaceAlt |
| `NotificationHighlightColor` | `#F4E5AD` | `#5E512F` | highlight |
| `NotificationHighlightTextColor` | `#2B2B2B` | `#DED8CC` | text |
| `ColorizeControls` | `true` | `true` | — |

`ErrorBackgroundColor` 没有合适的柔和错误底色 token，**不设**（由 SumatraPDF 自行派生）。

对比度（浅 / 深）：正文对画布 12.67 / 12.11；活动标签文字 11.50 / 8.67；链接 5.61 / 7.33；禁用文字 4.54 / 5.53；次要文字 5.35 / 6.91；通知高亮文字 11.23 / 5.49；页面（开关 on 时）纸面文字 13.32 / 11.30。

## 安装

1. 打开设置文件：菜单 **设置 → 打开高级设置文件…**（或 `Ctrl+K` → `Open Advanced Settings File...`）。
2. 把 `themes/sumatrapdf-celadon-themes.txt` 的 `Themes [ ... ]` 整段替换进设置文件的 `Themes [...]` 段（保留其他设置）。
3. 保存后到 **设置 → 主题** 选 `Celadon Day`；默认 `DocumentColorsFollowTheme = off` + `FixedPageUI` 默认色，**不改 PDF 页面颜色**。
4. 整套切换 / 页面底色开关：Windows 下双击本目录 `.cmd`，或 `pwsh -File switch-celadon-theme.ps1 -Mode Day|Night|Default|Keep [-PageColors on|off]`。脚本默认读 `%LOCALAPPDATA%\SumatraPDF\SumatraPDF-settings.txt`，exe 自动探测（PATH / App Paths），也可用 `-SettingsPath` / `-ExePath` 指定。

## 「修改 PDF 底色」开关（`-PageColors on|off`）

`DocumentColorsFollowTheme` 固定为 `off`，页面颜色由 `FixedPageUI` 显式写入：

| 状态 | 日间页面 | 夜间页面 | 说明 |
|---|---|---|---|
| **on**（青瓷纸面） | 底 `#FAF8F1`（bg）/ 字 `#2B2B2B` / 选区 `#5FDDE6EA` | 底 `#24211D`（bg）/ 字 `#DED8CC` / 选区 `#5F384C55` | 纸面(bg) 比周围画布(surface) 略亮/略暗（最大 RGB 差 9 / 7）→ **有纸面边界**；矢量图形/图片保持原色，只改文字与页面底 |
| **off**（默认，原始颜色） | 底 `#ffffff` / 字 `#000000` / 选区 `#5FF5FC0C` | 同左（原始） | 保持 PDF 原有颜色；外壳仍是青瓷主题 |

- `.cmd`：`celadon-pagecolors-on.cmd` / `celadon-pagecolors-off.cmd`（当前主题须 Celadon Day/Night）。
- 命令行：`-Mode Keep -PageColors on|off`。
- `celadon-day.cmd` / `celadon-night.cmd` 不给 `-PageColors` 时**沿用当前开关状态**；`celadon-default.cmd` 回 Light 并强制关。

## 怎么切换主题

1. **菜单**：设置 → 主题 → `Celadon Day` / `Celadon Night` / `Light`（立刻生效，自动写回 `Theme =`）。
2. **命令面板**：`Ctrl+K` → `Set Theme 'Celadon Day'` / `'Celadon Night'`；内置还有 `Make Document Colors Follow Theme...`（off / smart / legacy）与 `Change Theme...`。
3. **设置文件**：改 `Theme = ...`（下次读取生效）；`-appdata <dir>` 可指定另一套设置做隔离配置。
4. `Shift+I`：仅本次会话临时反相页面（不写设置）。
5. **本目录 `.cmd` / 脚本**：整套切换（Theme + FixedPageUI 一起，边界优先）。
6. **原生一键（可选）**：把 `native-shortcuts.txt` 的内容写进设置（`LastLightTheme = Celadon Day`、`LastDarkTheme = Celadon Night` + `Shortcuts` 两条）：
   - `Celadon Toggle Light Dark` → `CmdToggleLightDarkTheme`，键 `Ctrl + Alt + T`
   - `Celadon Toggle Page Follow` → `CmdSetDocumentColorsFollowTheme toggle`，键 `Ctrl + Alt + P`

   在 `DocumentColorsFollowTheme = smart` 且 `FixedPageUI` 为默认色时，`Toggle Light Dark` 一次同时切换外壳与 PDF 页面 = 一键全量切换；`Ctrl+Alt+P` 在 `off ↔ smart` 之间切换 PDF 底色跟随。`Theme = System` 时 3.7 会按 `LastLightTheme` / `LastDarkTheme` 跟随系统明暗。

> 默认 `off` + `FixedPageUI` 自定义色时，菜单 / `Ctrl+K` 的 `Set Theme` **只换外壳**，不联动页面（页面色由 `FixedPageUI` 决定）；整套切换请用 `.cmd`/脚本，或改用下面的 `smart` 方案。

### smart 方案（菜单切主题时页面自动跟随）与取舍

把 `DocumentColorsFollowTheme = smart` 且 `FixedPageUI` 用默认色（`#000000 / #ffffff / #5FF5FC0C`），`Set Theme` 会同时换外壳与页面。实际代价：

- 页面底 = 主题 `BackgroundColor`（这里设为 surface），与画布同色 → **没有纸面边界**；
- 矢量图形会被反相变色（测试页红块→青），位图/照片保留原色；
- 页面底是 surface 而不是 bg；页面改色开关变成 `Make Document Colors Follow Theme`（off / smart / legacy）。

两者不要同时混用：跑过 `celadon-pagecolors-on.cmd` 后 `FixedPageUI` 是自定义色，此时 `smart` 会优先用 `FixedPageUI` 固定色（不随主题变）；要回原生 smart 先 `celadon-pagecolors-off.cmd` 还原默认再按 `Ctrl+Alt+P`。

## 性能测试

隔离 appdata、同一个测试 PDF，各跑 3 次：

| 配置 | WorkingSet | 窗口出现 |
|---|---|---|
| 默认 `Light` | 86.4 MB | 616–668 ms |
| `Celadon Day` + 页面 on | 86.3–86.4 MB | 611–639 ms |
| `Celadon Night` + 页面 on | 86.4–86.5 MB | 614–626 ms |

主题只改设置里的颜色字段，无插件/无渲染管线改动，内存与启动无可测差异；切换脚本单次约 0.41 s（主要是 pwsh 启动），改写的设置文件约 11 KB。运行中改设置会被 SumatraPDF 退出时覆盖，所以脚本总是先优雅关闭再改、再回读校验。

## 来源与致谢

- 主题字段格式（`Themes [...]`、3.7 的标签栏 / 通知 / 边框等字段）参考 **SumatraPDF 3.7 官方文档「Customize theme colors」**（<https://www.sumatrapdfreader.org/docs/Customize-theme-colors>）与文档列出的内置 `Light` 主题定义；只按同一字段结构填入青瓷色板，未复制其源码或素材。
- 页面底色切换（`DocumentColorsFollowTheme = off / smart / legacy`）与命令面板条目（`CmdToggleLightDarkTheme`、`CmdSetDocumentColorsFollowTheme`）同样依据该文档，并在 SumatraPDF 3.7.0.26233 上验证过。
- 推荐设置：见同目录 [`SETTINGS.md`](SETTINGS.md)。

## 许可

MIT，见仓库根 [`../LICENSE`](../LICENSE)。
