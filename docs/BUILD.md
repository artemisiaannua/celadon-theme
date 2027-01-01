# 从源码重建

要求 Python 3.8+，只用标准库（无第三方依赖）。

```powershell
python build.py     # 重建全部产物
python verify.py    # 运行全部校验（退出码 0 表示全过）
```

- `vscode/build.py`：读 `vscode/upstream/theme-defaults/`（由 `SHA256SUMS.txt` 锁定的 6 个 VS Code 内置主题文件），展开 include 链后逐键覆写 → `vscode/themes/*.json`；**不需要预先安装 VS Code**，任何机器重建结果一致。
- `vscode/build_vsix.py`：固定时间戳、固定条目顺序的确定性 VSIX → `vscode/dist/Celadon-<version>.vsix`。
- `obsidian/build.py`：校验 Minimal 9.1.4 原文 SHA-256 → 原文 + `celadon.css` 叠加 → `obsidian/theme.css`（Minimal 改色版的全部改动都只在 `celadon.css` 里）。
- `edge/build.py`：校验清单（版本、22 色、色值都在 `palette.json` 内）→ 写 `edge/dist/*.zip`（固定时间戳）→ 同步 `edge/release/`（复制 README / SETTINGS / 4 个包 + 生成 `SHA256SUMS.txt`）。
- `sumatrapdf/`：静态设置片段与切换脚本（无构建步骤）；`verify.py` 校验主题字段、色板范围与脚本 / CMD 编码。

各平台自己的细节见对应目录的 `README.md`：[`vscode`](../vscode/README.md) · [`obsidian`](../obsidian/README.md) · [`edge`](../edge/README.md) · [`sumatrapdf`](../sumatrapdf/README.md)。

## Edge CRX 签名

- 清单里的 `key` 是公开公钥（固定扩展 ID）；签名私钥**不在仓库**。
- 有私钥时：`python edge/build.py --key-dir <含 light.pem / night.pem 的目录>`（或设环境变量 `CELADON_EDGE_KEYS`）→ 同时重签 CRX 并校验签名。
- 无私钥时：ZIP 与 `release/` 仍可完整重建，`dist/` 里已有的签名 CRX 会被逐字节校验后保留。
