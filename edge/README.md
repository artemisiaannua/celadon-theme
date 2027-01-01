# Celadon 青瓷 · Microsoft Edge 主题 1.0.0

两套独立的静态浏览器主题：`light/`（日间 · `Celadon 青瓷 · 日`）与 `night/`（夜间 · `Celadon 青瓷 · 夜`）。纯 manifest 主题：不含脚本、不发起网络请求、不申请任何网页权限。日 / 夜不会自动切换，需要在 Edge 外观设置里手动选择（可两套都装，随时切）。

## 直接安装（用户）

安装包都在 [`release/`](release/) 文件夹里（自包含：安装说明、推荐设置、4 个安装包、校验值）：

- **推荐：ZIP → 加载解压缩**（实测可用）——把 `Celadon-Day-1.0.0.zip`（或 Night）解压到空文件夹 → `edge://extensions` → 开发人员模式 → **加载解压缩的扩展** → 选那个文件夹。
- **CRX**：`edge://extensions` 打开开发人员模式后，把 `Celadon-Day-1.0.0.crx`（或 Night）拖进页面。Edge 116+ 默认禁用 `edge://` 页面的拖放、Edge 152+ 会把部分外部 CRX 安装标记为停用（`disable_reasons:[8192]`）；若提示“不再受支持 / 已停用”，请用上面的 ZIP 方式。
- 装好后到 `edge://settings/appearance` →「主题」选 `Celadon 青瓷 · 日` / `Celadon 青瓷 · 夜`。
- 装完请按 [`SETTINGS.md`](SETTINGS.md) 过一遍推荐设置（最关键：新标签页右上角齿轮 → 页面设置 → 背景 → 关闭「每日图片」）。

Windows 下也可以双击 `open-install.cmd`（打开本目录与 `edge://extensions`）和 `switch-theme.cmd`（打开 `edge://settings/appearance`）。

## 文件

| 路径 | 说明 |
|---|---|
| `light/manifest.json` / `night/manifest.json` | 主题清单：`manifest_version: 3`、`version: 1.0.0`、各 22 色、无 `theme.images`、无 `update_url`、保留公开 `key` |
| `dist/Celadon-Day-1.0.0.crx` / `dist/Celadon-Night-1.0.0.crx` | CRX3 签名包（RSA-2048 新密钥签署；包内即同一份 ZIP 载荷） |
| `dist/Celadon-Day-1.0.0.zip` / `dist/Celadon-Night-1.0.0.zip` | 只含 `manifest.json` 的确定性 ZIP（解压后「加载解压缩的扩展」） |
| `release/` | 自包含安装文件夹：`README.md`、`SETTINGS.md`、上面 4 个安装包、`SHA256SUMS.txt` |
| `assets/logo-300.png`、`assets/screenshot-{day,night}-1280x800.png` | 300×300 图标与 1280×800 效果样张（按清单 22 色自建、无头 Edge 渲染的静态样张） |
| `build.py` | 校验清单 + 重打 ZIP / CRX + 同步 `release/`（`python build.py [--key-dir DIR]`） |
| `SETTINGS.md` | Edge 推荐设置清单 |
| `open-install.cmd` / `switch-theme.cmd` | Windows 快捷入口（纯 ASCII + CRLF，无 BOM） |

两份清单里的 `key` 是公开公钥（不是私钥），用来固定扩展 ID：日 `ocigdobifbjabkphbjmibkbdmololhhi`（hex `e2863e1851901af719c81a13cebeb778`）、夜 `pjnkiinllikcfgboennkkfgfdbobfghi`（hex `f9da88dbb8a2561e4ddaa56531e15678`）。1.0.0 起改用重新生成的签名密钥（旧 0.9.5 私钥已随备份清空丢失），因此扩展 ID 与 0.9.x 不同；卸载旧条目后重新加载即可。

## 产物校验值（1.0.0）

| 文件 | 字节 | SHA-256 |
|---|---:|---|
| `dist/Celadon-Day-1.0.0.crx` | 1,576 | `9DFC9167ECEA40EB829DAC95E957A7E4706E5E8D4CB6999342D160B84E8AF81D` |
| `dist/Celadon-Day-1.0.0.zip` | 983 | `788A9B5BE35F24A5EAB339B6837A95FCE2A98D0D8BD508D869145030E217233D` |
| `dist/Celadon-Night-1.0.0.crx` | 1,572 | `1B0606DD07981517911886A7F67E71D2673DE73FBB6DA9B5CF5FE115F88AAFA6` |
| `dist/Celadon-Night-1.0.0.zip` | 979 | `EEDC5444BD66D95A0F27CFA3C514CA1966098E4A6E01C9D7669E718F07630C18` |

## 构建

```powershell
python build.py                                   # 校验 + 重建 ZIP + 同步 release/（无密钥则保留已有 CRX）
python build.py --key-dir <含 light.pem / night.pem 的目录>   # 或设环境变量 CELADON_EDGE_KEYS：重签 CRX
```

- 只用 Python 标准库。ZIP 与 CRX 都是固定时间戳（`2027-01-01 12:00:00`），同输入重跑字节一致。
- CRX 签名私钥 **不在仓库、不进 release**（PKCS#1 RSA-2048 PEM，`light.pem` / `night.pem`）；仓库与安装包里只有公钥 `key` 与签名结果。
- 校验：`build.py` 内置 `verify_crx`（CRX3 验签、`crx_id` 一致、清单 `key` == CRX 公钥、载荷 ZIP 逐字节一致）；根目录 `verify.py` 会再验一遍。

## 限制与已知现象

- 不能自动日夜切换（Chromium 静态主题没有动态 API）；不能给菜单、侧边栏、网页上色；不能改圆角、阴影、边框粗细。
- **InPrivate 窗口不跟随主题**：Edge 158 实测普通窗口生效，InPrivate 仍为默认深色（补 `*_incognito` 键实测无效，保持 22 色）。
- **新标签页背景**：Edge 的新标签页有自己的背景设置。开着「每日图片」会盖住主题底色，首次打开还可能先显示缓存的旧图、刷新后才回到青瓷底色。解决：新标签页右上角齿轮 → 页面设置 → 背景 → 关闭「每日图片」（或设为跟随主题）。注意 Edge 在安装 / 切换 / 更新主题时会把「每日图片」重新打开一次，装完主题要再关一遍。
- **地址栏输入框底色**由 Edge 从 `toolbar` 自动派生（日 `#DDDBD5` / 夜 `#151310`）；实测 `toolbar_field` / `toolbar_field_focus` / `omnibox_background` 写入不生效，清单保持 22 色。夜间 `toolbar` 取 `surfaceAlt`（`#2E2A24`），比 `bg` 亮一档，使地址栏从近黑变为暖黑。
- Edge 152+ 对外部 CRX 安装会标记停用（`disable_reasons:[8192]`）；装不上就用 ZIP + 加载解压缩。
- 卸载：`edge://extensions` 移除对应条目，再到 `edge://settings/appearance` 选回默认主题即可完全还原。

## 来源与致谢

- 使用 Microsoft Edge / Chromium 原生的静态主题清单写法（`manifest_version: 3` + `theme.colors` 22 键）直接写成，**不基于其它主题改色**，没有上游素材或字体。
- 主题字段含义参考 Microsoft Edge / Chromium 扩展主题文档；地址栏字段由 Edge 从 `toolbar` 派生（实测记录见上文）。

## 许可

MIT，见仓库根 `LICENSE`。
