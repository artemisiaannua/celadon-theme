# Celadon 青瓷 1.0.0

简体中文 | [English](README.en.md)

一套暖米底、青灰强调的**日 / 夜色板**（[`palette.json`](palette.json) · [`PALETTE.md`](PALETTE.md)），附四个平台主题示例：VS Code、Obsidian、Microsoft Edge、SumatraPDF。四个示例都只从这套色板取色。

**仓库**：<https://github.com/artemisiaannua/celadon-theme> · **发布 / 下载**：<https://github.com/artemisiaannua/celadon-theme/releases>

![Celadon 青瓷色板预览](assets/palette-preview.png)

## 四个示例

| 示例 | 成品 | 安装说明 | 推荐设置 |
|---|---|---|---|
| VS Code | `vscode/dist/Celadon-1.0.0.vsix` | [`vscode/README.md`](vscode/README.md) | [`vscode/SETTINGS.md`](vscode/SETTINGS.md) |
| Obsidian | `obsidian/theme.css`（Minimal 9.1.4 改色版） | [`obsidian/README.md`](obsidian/README.md) | [`obsidian/SETTINGS.md`](obsidian/SETTINGS.md) |
| Microsoft Edge | `edge/release/`（CRX ×2、ZIP ×2） | [`edge/README.md`](edge/README.md) | [`edge/SETTINGS.md`](edge/SETTINGS.md) |
| SumatraPDF 3.7+ | `sumatrapdf/`（主题 + 切换脚本） | [`sumatrapdf/README.md`](sumatrapdf/README.md) | [`sumatrapdf/SETTINGS.md`](sumatrapdf/SETTINGS.md) |

每个示例目录里都有安装说明、推荐设置和来源说明；也可以从 [Releases](https://github.com/artemisiaannua/celadon-theme/releases) 直接下载安装包。

## 预览

| 日间 | 夜间 |
|---|---|
| ![day](assets/screenshot-day-1280x800.png) | ![night](assets/screenshot-night-1280x800.png) |

> 样张按 Edge 清单的 22 色渲染；四个示例共用同一套色板。

## 致谢

- **VS Code**：基于 VS Code 内置 `Light Modern` / `Dark Modern`（Microsoft，MIT）。
- **Obsidian**：基于 **Minimal 9.1.4**（Steph Ango @kepano，MIT）。
- **Edge / SumatraPDF**：按各自官方主题格式直接编写，没有基于其它主题改色。

完整归属见 [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md)；本项目为 MIT，见 [`LICENSE`](LICENSE)。不随仓库分发任何字体文件。

## 更多文档

- [`PALETTE.md`](PALETTE.md)：完整色板（34 项 / 模式、语法色、ANSI 16、分支 10）
- [`docs/BUILD.md`](docs/BUILD.md)：从源码重建与校验
- [`docs/STRUCTURE.md`](docs/STRUCTURE.md)：仓库结构与命名约定
- [`CHANGELOG.md`](CHANGELOG.md)：版本记录
