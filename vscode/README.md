# Celadon 青瓷 · VS Code 主题 1.0.0

暖米底、青灰强调的浅色与夜间两套配色；界面颜色、语法高亮与终端 ANSI 色全部取自同一套青瓷色板。纯声明式配色：没有 `main`、没有 `activationEvents`、没有脚本，不进入扩展宿主进程。

仓库 / 问题反馈：<https://github.com/artemisiaannua/celadon-theme> · <https://github.com/artemisiaannua/celadon-theme/issues>

## 安装

- `code --install-extension Celadon-1.0.0.vsix --force`（或在 VS Code「扩展 → … → 从 VSIX 安装…」）
- 安装后在 设置 → 主题 → 颜色主题 里选「青瓷 · 浅色」或「青瓷 · 夜间」。

## 默认设置与字体

- `package.json` 的 `contributes.configurationDefaults` 只设一项：`editor.lineHeight: 1.78`。
- 主题**不绑定字体**（不设置 fontFamily / fontLigatures）；字体请按需自选：推荐 `Source Han Serif SC` / `Source Han Sans SC` / `JetBrains Mono`，或你已装的等宽字体。
- 同目录 `settings.json` 是可选的阅读向模板（关闭小地图、面包屑、吸顶滚动、行内提示等），按需合并进用户设置；不合并不影响主题。

## 文件

| 文件 | 说明 |
|---|---|
| `themes/celadon-light.json` / `themes/celadon-dark.json` | 主题成品：`build.py` 基于随仓库 vendor 的 VS Code 内置主题（`light_modern` / `dark_modern`，SHA-256 锁定）展开后逐键覆写；浅 440 键 / 深 435 键、26 条 `tokenColors`、24 条 `semanticTokenColors` |
| `build.py` | 主题生成器（优先读 vendor 基底，写 `themes/`） |
| `settings.json` | 可选用户设置模板 |
| `icon.png` | 扩展图标（128×128） |
| `dist/Celadon-1.0.0.vsix` | 安装包（确定性 zip，同输入字节一致） |

## 说明

- 全部颜色都在仓库根 `palette.json` 的色板内；抽查 25 组常用前景 / 背景对比度全部 ≥ 4.5:1（浅色最低 4.78:1，深色最低 5.16:1）。
- 推荐设置：见同目录 [`SETTINGS.md`](SETTINGS.md)。
- 许可：MIT，见 `LICENSE`。

## 来源与致谢

- 基底：VS Code 内置颜色主题 `Light Modern` / `Dark Modern`（Microsoft，MIT）；6 个原始文件逐字节保存在 `upstream/theme-defaults/`（附 `LICENSE.txt` 与 `SHA256SUMS.txt`），`build.py` 在其上按青瓷色板覆写。
