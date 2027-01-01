# Celadon · Obsidian 主题 1.0.0（Minimal 9.1.4 改色版）

本目录的 Obsidian 主题**不是从零重写的**：它是 **Minimal Theme 9.1.4 的改色版**。

- **上游原文**：`upstream/minimal-9.1.4.theme.css` —— Minimal 9.1.4（MIT，Steph Ango @kepano）的逐字节副本；`build.py` 每次构建校验它的 SHA-256（`B63EF8A1…96A8`），**一字不改**。
- **青瓷叠层**：`celadon.css` —— 在原文之后追加，只做三件事：
  1. 覆盖青瓷色板（§2–§6：`--celadon-*` 语义色、Obsidian 默认色阶 / 状态色 / accent 等）；
  2. 重构文档阅读区排版（§10：46rem 行宽、1.9 行高、标题级 30/24/19/17/15/14px、表格/代码 15px 等）；
  3. token 对齐（§11：阅读视图 `.token.*` 与实时预览 `.cm-*` 与 VS Code 同色）。
- **Minimal 的外壳结构、组件形状与交互原样保留**；主题不声明任何字体族（字体走 Obsidian 设置 → 外观 → 字体）。
- **成品**：`theme.css` = Minimal 9.1.4 原文 + `\n\n` + `celadon.css`（由 `build.py` 生成，勿手改）。

推荐设置：见同目录 [`SETTINGS.md`](SETTINGS.md)（主题 / 基础颜色方案 / 字体 / 缩减行宽）。

## 安装

把 `manifest.json`、`theme.css`、`NOTICE.md` 复制到 `<vault>/.obsidian/themes/Celadon/`（目录名必须是 `Celadon`），然后在 设置 → 外观 → 主题 里选 `Celadon`。需要 Obsidian 1.14.0 及以上。

## 重建

```powershell
python build.py          # 本目录；在仓库根也可以 python obsidian/build.py
```

校验上游 SHA-256 → 拼接 → 写 `theme.css`，并打印字节数与 SHA-256。

## 来源与致谢

- 基底：**Minimal Theme 9.1.4**（Steph Ango @kepano，MIT，<https://github.com/kepano/obsidian-minimal>）；上游 `theme.css` 逐字节保存在 `upstream/`（SHA-256 锁定），完整许可见 `NOTICE.md`。
- 青瓷只通过 `celadon.css` 叠层覆盖色板与文档区排版，不修改 Minimal 原文。

## 许可

Minimal：MIT（Copyright 2020–2026 Steph Ango）；Celadon 改色部分同样 MIT。完整上游声明见 `NOTICE.md`，上游项目主页 <https://github.com/kepano/obsidian-minimal>。
