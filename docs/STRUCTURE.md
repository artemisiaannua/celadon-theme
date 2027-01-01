# 仓库结构与命名

## 目录

```
.
├── README.md / README.en.md    中文 / English 总览
├── CHANGELOG.md                版本记录
├── LICENSE                     MIT
├── THIRD_PARTY_NOTICES.md      第三方归属与许可
├── PALETTE.md                  完整色板文档（数值以 palette.json 为准）
├── palette.json                色板权威源：light / dark、mapping、typography
├── build.py                    一键重建全部产物
├── verify.py                   全仓校验（版本、色板、产物、卫生）
├── .gitignore / .gitattributes
├── assets/                     顶层文档用的图片
│   ├── palette-preview.png         色板预览图（1600×1000）
│   └── screenshot-{day,night}-1280x800.png   日夜效果样张（按 Edge 清单 22 色渲染）
├── docs/
│   ├── BUILD.md                从源码重建与校验
│   └── STRUCTURE.md            本文件
├── vscode/                     VS Code 示例
│   ├── README.md / SETTINGS.md / package.json / settings.json / LICENSE / icon.png
│   ├── build.py                主题生成器（vendor 基底，SHA-256 锁定）
│   ├── build_vsix.py           确定性 VSIX 打包
│   ├── upstream/theme-defaults/   VS Code 内置主题（MIT 原文 + SHA256SUMS.txt + LICENSE.txt）
│   ├── themes/celadon-{light,dark}.json   生成的配色
│   └── dist/Celadon-1.0.0.vsix
├── obsidian/                   Obsidian 示例（Minimal 9.1.4 改色版）
│   ├── README.md / SETTINGS.md / manifest.json / NOTICE.md
│   ├── celadon.css             青瓷叠层（改这里）
│   ├── theme.css               生成物 = 上游原文 + celadon.css
│   ├── build.py
│   └── upstream/minimal-9.1.4.theme.css
├── edge/                       Microsoft Edge 示例
│   ├── README.md / SETTINGS.md
│   ├── light/manifest.json / night/manifest.json
│   ├── dist/Celadon-{Day,Night}-1.0.0.{crx,zip}
│   ├── release/                自包含安装文件夹（README、SETTINGS、4 个包、SHA256SUMS.txt）
│   ├── assets/logo-300.png     图标
│   ├── build.py                ZIP + CRX3（可选私钥）+ release 同步
│   └── open-install.cmd / switch-theme.cmd
└── sumatrapdf/                 SumatraPDF 3.7+ 示例
    ├── README.md / SETTINGS.md
    ├── themes/sumatrapdf-celadon-themes.txt
    ├── switch-celadon-theme.ps1
    ├── celadon-*.cmd           日 / 夜 / 默认 与 页面底色 on/off
    └── native-shortcuts.txt    LastLight/DarkTheme + 自定义 Shortcuts
```

## 文件放哪里

- 顶层文档用的图片放 `assets/`；某个示例专用的图片放示例自己的 `assets/`（如 `edge/assets/logo-300.png`）。
- 每个示例目录都有 `README.md`（安装与文件说明）和 `SETTINGS.md`（推荐设置）；详细构建说明放 `docs/BUILD.md`，不放根 README。
- 生成的成品放各示例的 `dist/`（Obsidian 的成品是 `theme.css`）；`edge/release/` 是给用户的整包安装文件夹。
- 上游原文放 `upstream/` 或 `vscode/upstream/`，不改；色值只放在根 `palette.json`。

## 命名约定

- 目录名小写：`vscode/`、`obsidian/`、`edge/`、`sumatrapdf/`、`assets/`、`docs/`。
- 文档文件名：根目录用大写（`README.md`、`README.en.md`、`PALETTE.md`、`CHANGELOG.md`、`THIRD_PARTY_NOTICES.md`），示例目录统一 `README.md` + `SETTINGS.md`。
- 安装包：`Celadon-<版本>.vsix`；Edge 为 `Celadon-{Day,Night}-<版本>.{crx,zip}`，`Day` 是日间主题、`Night` 是夜间主题（对应色板里的 light / dark）。
- 源文件与脚本：文件名一律 ASCII、全小写（`build.py`、`build_vsix.py`、`switch-celadon-theme.ps1`）。
