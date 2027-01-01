# Celadon 青瓷 1.0.0

**主角是一套暖米底、青灰强调的日 / 夜色板**（[`palette.json`](palette.json) / [`PALETTE.md`](PALETTE.md)）。下面四个平台主题 —— VS Code、Obsidian、Microsoft Edge、SumatraPDF —— 是同一份色板的**应用示例**：全部只从色板取色，不另起色值。

**仓库**：<https://github.com/artemisiaannua/celadon-theme> · **发布 / 下载**：<https://github.com/artemisiaannua/celadon-theme/releases>

## 色板

![Celadon 青瓷色板预览](assets/palette-preview.png)

核心 token（完整 34 项、12 类语法色、ANSI 16 色、分支 10 色见 [`PALETTE.md`](PALETTE.md)，机器可读版 [`palette.json`](palette.json)）：

| Token | Light | Dark | 用途 |
|---|---|---|---|
| `bg` | `#FAF8F1` | `#24211D` | 画布 / 页面底 |
| `surface` | `#F6F2E8` | `#1D1B18` | 侧栏、状态栏、卡片 |
| `surfaceAlt` | `#F3EFE7` | `#2E2A24` | 输入框、浮层 |
| `text` | `#2B2B2B` | `#DED8CC` | 正文 |
| `textMuted` | `#67635B` | `#ADA395` | 次要文字 |
| `accent` | `#496879` | `#8FAEBD` | 强调 / 主按钮 |
| `link` | `#3F6579` | `#8FAEBD` | 链接 |
| `active` | `#EDE7DB` | `#3A342C` | 悬停 / 当前项 |

对比度：正文与常用前景均 ≥ 4.5:1；控件边框 ≥ 3:1。示例里出现的每个颜色（含 `#RRGGBBAA` 透明变体）都必须能在 `palette.json` 的 light / dark 中找到基色，`verify.py` 会检查。

## 四个应用示例

| 示例 | 成品 | 形态 | 来自 / 致谢 | 推荐设置 |
|---|---|---|---|---|
| VS Code | `vscode/dist/Celadon-1.0.0.vsix` | 浅 440 键 / 深 435 键；26 条 `tokenColors`、24 条 `semanticTokenColors`；纯声明式无脚本 | 基于 VS Code 内置 `Light Modern` / `Dark Modern`（Microsoft，MIT） | [`vscode/SETTINGS.md`](vscode/SETTINGS.md) |
| Obsidian | `obsidian/theme.css`（+ `manifest.json`、`NOTICE.md`） | **Minimal 9.1.4 的改色版**：Minimal 原文逐字节内嵌（MIT，SHA-256 锁定）+ 青瓷叠层 `celadon.css`（只改颜色与文档区排版）；跟随 Obsidian 明暗自动切换 | Minimal 9.1.4（Steph Ango @kepano，MIT） | [`obsidian/SETTINGS.md`](obsidian/SETTINGS.md) |
| Microsoft Edge | `edge/release/`（CRX ×2、ZIP ×2、`README.md`） | 两套静态主题（各 22 色，无 images / 脚本 / 权限） | 原生 Edge / Chromium 静态主题写法（无上游改色基础） | [`edge/SETTINGS.md`](edge/SETTINGS.md) |
| SumatraPDF 3.7+ | `sumatrapdf/`（主题定义 + 切换脚本 + `.cmd` + `native-shortcuts.txt` + `README.md`） | 两套主题 `Celadon Day` / `Celadon Night`（3.7 字段 18 个）；PDF 页面底色 on/off（默认不改底色）；可选脚本整套切换 | 主题字段参考 SumatraPDF 3.7 官方主题文档与内置 `Light` 定义 | [`sumatrapdf/SETTINGS.md`](sumatrapdf/SETTINGS.md) |

四个示例的主题本身都是纯配置（不含字体文件、不联网）；SumatraPDF 目录里的 `.ps1` / `.cmd` 只是可选的设置切换辅助脚本，不随主题运行。每个示例都附一份推荐设置 `SETTINGS.md`。

## 快速开始

### VS Code

1. `code --install-extension vscode/dist/Celadon-1.0.0.vsix --force`（或 扩展 → … → 从 VSIX 安装…）
2. 设置 → 主题 → 颜色主题 → `青瓷 · 浅色` / `青瓷 · 夜间`。

默认只附加 `editor.lineHeight: 1.78`，不绑定字体；`vscode/settings.json` 是可选的阅读向设置模板（关闭小地图、面包屑等）。推荐设置见 [`vscode/SETTINGS.md`](vscode/SETTINGS.md)。

### Obsidian

1. 把 `obsidian/manifest.json`、`obsidian/theme.css`、`obsidian/NOTICE.md` 复制到 `<vault>/.obsidian/themes/Celadon/`（目录名必须是 `Celadon`）。
2. 设置 → 外观 → 主题 → 选 `Celadon`（随 Obsidian 明暗自动切换）。

字体在 设置 → 外观 → 字体 里自选（推荐 Interface / Text `Noto Sans SC`、Monospace `JetBrains Mono NL`）。需要 Obsidian 1.14.0 及以上。推荐设置见 [`obsidian/SETTINGS.md`](obsidian/SETTINGS.md)。

> **说明：这是 Minimal 9.1.4 的改色版，不是从零重写的主题。** `obsidian/upstream/minimal-9.1.4.theme.css` 是 Minimal 9.1.4 原文的逐字节副本（MIT，Steph Ango，SHA-256 锁定、一字不改）；`build.py` 只在它后面接上 `celadon.css` 叠层——覆盖青瓷色板（§2–§6、§11 token 对齐）并重构文档阅读区排版（§10），**Minimal 的外壳结构、组件形状与交互原样保留**。成品 `theme.css` 就是「Minimal 原文 + 青瓷叠层」的拼接结果；要改色/改排版只动 `celadon.css` 后重跑 `build.py`。

### Microsoft Edge

安装包与说明在 [`edge/release/`](edge/release/)：

- **推荐**：把 `Celadon-Day-1.0.0.zip`（或 Night）解压到空文件夹 → `edge://extensions` → 开发人员模式 → 加载解压缩的扩展 → 选那个文件夹。
- 或把 `Celadon-Day-1.0.0.crx` 拖入 `edge://extensions`（若被 Edge 拦截，改用上面的 ZIP 方式）。
- 安装后请按 [`edge/SETTINGS.md`](edge/SETTINGS.md) 过一遍推荐设置：最关键是新标签页齿轮 → 页面设置 → 背景 → 关闭「每日图片」（Edge 安装 / 切换主题时可能把此开关重置，装完需再关一次）；整体外观日间配「浅色」、夜间配「深色」。

### SumatraPDF（3.7+）

把 `sumatrapdf/themes/sumatrapdf-celadon-themes.txt` 的 `Themes [...]` 段放进 `SumatraPDF-settings.txt`（设置 → 打开高级设置文件…），保存后在 设置 → 主题 选 `Celadon Day` / `Celadon Night`。默认 `DocumentColorsFollowTheme = off`，不改 PDF 页面底色；要整套切换（外壳 + 可选青瓷纸面）用 `sumatrapdf/` 里的 `.cmd` / `switch-celadon-theme.ps1`（`-PageColors on|off`），或用 `native-shortcuts.txt` 的原生命令面板条目 / 快捷键。详见 [`sumatrapdf/README.md`](sumatrapdf/README.md) 与 [`sumatrapdf/SETTINGS.md`](sumatrapdf/SETTINGS.md)。

## 预览

| 日间 | 夜间 |
|---|---|
| ![day](edge/assets/screenshot-day-1280x800.png) | ![night](edge/assets/screenshot-night-1280x800.png) |

> 样张按 Edge 清单 22 色渲染；四个示例共用同一套色板。

## 致谢

- **VS Code 示例**：基于 VS Code 内置颜色主题 `Light Modern` / `Dark Modern`（Microsoft，MIT）；6 个上游文件逐字节保存在 `vscode/upstream/theme-defaults/`，附 `LICENSE.txt` 与 `SHA256SUMS.txt`，本主题在其上按青瓷色板覆写。
- **Obsidian 示例**：基于 **Minimal 9.1.4**（Steph Ango / @kepano，MIT，<https://github.com/kepano/obsidian-minimal>）；上游 `theme.css` 逐字节保存在 `obsidian/upstream/`（SHA-256 锁定），青瓷只做 `celadon.css` 叠层，完整许可见 `obsidian/NOTICE.md`。
- **Edge 示例**：按 Microsoft Edge / Chromium 原生静态主题清单（`theme.colors` 22 键）直接写成，没有基于其它主题改色；字段参考 Edge / Chromium 主题文档。
- **SumatraPDF 示例**：主题字段格式参考 SumatraPDF 3.7 官方文档「Customize theme colors」（<https://www.sumatrapdfreader.org/docs/Customize-theme-colors>）与其中的内置 `Light` 主题定义，只按同一字段结构填入青瓷色板。
- **色板本身**（`palette.json` / `PALETTE.md`）为本项目原创，MIT。

完整许可与归属见 [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md)。

## 仓库结构

```
.
├── README.md / README.en.md
├── CHANGELOG.md
├── LICENSE                   MIT
├── THIRD_PARTY_NOTICES.md    上游 MIT 归属与致谢（VS Code 内置主题 / Minimal / SumatraPDF 文档）
├── PALETTE.md                完整色板文档（数值以 palette.json 为准）
├── palette.json              色板权威源：light / dark、mapping、typography
├── build.py                  一键重建全部产物
├── verify.py                 全仓校验（版本、色板、产物、卫生）
├── .gitignore / .gitattributes
├── assets/palette-preview.png  色板预览图（1600×1000）
├── vscode/                   VS Code 示例
│   ├── SETTINGS.md / README.md / package.json / settings.json / LICENSE / icon.png
│   ├── build.py              主题生成器（vendor 基底，SHA-256 锁定）
│   ├── build_vsix.py         确定性 VSIX 打包
│   ├── upstream/theme-defaults/   VS Code 内置主题（MIT 原文 + SHA256SUMS.txt + LICENSE.txt）
│   ├── themes/celadon-{light,dark}.json
│   └── dist/Celadon-1.0.0.vsix
├── obsidian/                 Obsidian 示例（Minimal 9.1.4 改色版）
│   ├── SETTINGS.md / README.md / manifest.json / celadon.css / theme.css / build.py / NOTICE.md
│   └── upstream/minimal-9.1.4.theme.css   Minimal 9.1.4 原文（MIT，SHA-256 锁定）
├── edge/                     Microsoft Edge 示例
│   ├── light/manifest.json / night/manifest.json
│   ├── dist/Celadon-{Day,Night}-1.0.0.{crx,zip}
│   ├── release/              自包含安装文件夹（README、SETTINGS、4 个包、SHA256SUMS.txt）
│   ├── assets/               logo 与 1280×800 样张
│   ├── build.py              ZIP + CRX3（可选私钥）+ release 同步
│   └── SETTINGS.md / README.md / open-install.cmd / switch-theme.cmd
└── sumatrapdf/               SumatraPDF 3.7+ 示例
    ├── README.md / SETTINGS.md
    ├── themes/sumatrapdf-celadon-themes.txt
    ├── switch-celadon-theme.ps1
    ├── celadon-*.cmd         日 / 夜 / 默认 与 页面底色 on/off
    └── native-shortcuts.txt  LastLight/DarkTheme + 自定义 Shortcuts
```

## 从源码重建

要求 Python 3.8+，只用标准库（无第三方依赖）。

```powershell
python build.py     # 重建全部产物
python verify.py    # 运行全部校验（退出码 0 表示全过）
```

- `vscode/build.py`：读 `vscode/upstream/theme-defaults/`（由 `SHA256SUMS.txt` 锁定的 6 个 VS Code 内置主题文件）展开 include 链后逐键覆写 → `vscode/themes/*.json`；**不需要预先安装 VS Code**，任何机器重建结果一致。
- `vscode/build_vsix.py`：固定时间戳、固定条目顺序的确定性 VSIX → `vscode/dist/Celadon-<version>.vsix`。
- `obsidian/build.py`：校验 Minimal 9.1.4 原文 SHA-256 → 原文 + `celadon.css` 叠加 → `obsidian/theme.css`（Minimal 改色版的全部改动都只在 `celadon.css` 里）。
- `edge/build.py`：校验清单（版本、22 色、色值都在 `palette.json` 内）→ 写 `edge/dist/*.zip`（固定时间戳）→ 同步 `edge/release/`（复制 README / SETTINGS / 4 个包 + 生成 `SHA256SUMS.txt`）。
- `sumatrapdf/` 是 SumatraPDF 3.7 的静态设置片段与切换脚本（无构建步骤）；`verify.py` 会校验主题字段、色板范围与脚本 / CMD 编码。

### Edge CRX 签名

- 清单里的 `key` 是公开公钥（固定扩展 ID）；签名私钥**不在仓库**。
- 有私钥时：`python edge/build.py --key-dir <含 light.pem / night.pem 的目录>`（或设环境变量 `CELADON_EDGE_KEYS`）→ 同时重签 CRX 并校验签名。
- 无私钥时：ZIP 与 `release/` 仍可完整重建，`dist/` 里已有的签名 CRX 会被逐字节校验后保留。

## 版本

见 [`CHANGELOG.md`](CHANGELOG.md)：当前 **1.0.0**（0.9.6：VS Code 去字体默认；0.9.5：商业级审查整改；0.9.1–0.9.4 为早期版本）。

## 许可

- 本项目：MIT，见 [`LICENSE`](LICENSE)。
- 第三方：Obsidian 主题基于 Minimal 9.1.4（MIT，Steph Ango），见 `obsidian/NOTICE.md`；VS Code 主题基于 VS Code 内置 color themes（MIT，Microsoft），见 `vscode/upstream/theme-defaults/LICENSE.txt` 与 [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md)；SumatraPDF 字段格式参考其官方文档（未复制代码）。
- 不随仓库分发任何字体文件；文档与页面中提到的字体请自行按各自许可安装。
