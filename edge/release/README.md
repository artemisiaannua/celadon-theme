# Celadon 青瓷 · Edge 主题 1.0.0（安装包）

本文件夹是 Edge 主题的自包含安装包：两套静态浏览器主题（日间 `Celadon 青瓷 · 日` / 夜间 `Celadon 青瓷 · 夜`）+ 安装包（ZIP 与 CRX）+ 推荐设置清单。纯 manifest 主题：不含脚本、不发起网络请求、不申请任何权限。

## 文件

| 文件 | 说明 |
|---|---|
| `Celadon-Day-1.0.0.zip` / `Celadon-Night-1.0.0.zip` | 只含 `manifest.json` 的 ZIP；解压到空文件夹后用「加载解压缩的扩展」（**推荐，已验证可用**） |
| `Celadon-Day-1.0.0.crx` / `Celadon-Night-1.0.0.crx` | CRX3 签名包（日 / 夜）；拖进 `edge://extensions` 安装（先打开开发人员模式）；被 Edge 拦截时改用 ZIP |
| `SETTINGS.md` | 推荐 Edge 设置清单（外观、新标签页「每日图片」、收藏夹栏、垂直选项卡、性能取舍） |
| `SHA256SUMS.txt` | 上面 4 个安装包的 SHA-256 |

## 安装方式 A：ZIP → 加载解压缩（推荐，已验证可用）

1. 把 `Celadon-Day-1.0.0.zip`（或 `Celadon-Night-1.0.0.zip`）解压到一个空文件夹（里面只有 `manifest.json`）。
2. 打开 `edge://extensions`，打开左下角 **开发人员模式**。
3. 点 **加载解压缩的扩展**，选择那个文件夹。
4. 打开 `edge://settings/appearance` →「主题」里选 `Celadon 青瓷 · 日` 或 `Celadon 青瓷 · 夜`。

## 安装方式 B：CRX

1. 打开 `edge://extensions`，打开左下角 **开发人员模式**。
2. 把 `Celadon-Day-1.0.0.crx`（和/或 `Celadon-Night-1.0.0.crx`）拖进这个页面，弹出确认框时点「添加扩展」。
3. 打开 `edge://settings/appearance` 选对应主题。

> 说明：Edge 116+ 默认禁止在 `edge://` 页面拖放，Edge 152+ 还会把部分外部 CRX 安装标记为停用（`disable_reasons:[8192]`，提示“此扩展程序不再受支持 / 已停用”）。所以 CRX 只作较早 Edge 版本 / 策略允许环境下的备选；装不上请直接用方式 A（ZIP 解压后加载解压缩，已验证可用）。

两套都装上后可在外观页随时切换日 / 夜（主题本身不能自动切换）。

## 推荐设置

安装后请按 `SETTINGS.md` 做两件最影响体验的事：① 新标签页右上角齿轮 → 页面设置 → 背景：**关闭「每日图片」**（或设为跟随主题）；② `edge://settings/appearance` → 整体外观：日间配「浅色」、夜间配「深色」。否则新标签页可能先显示旧的每日图片、刷新后才回到青瓷底色。**注意：Edge 在安装 / 切换 / 更新主题时会把「每日图片」重新打开一次，装完主题请再关一遍。**

## 限制

- 不能自动日夜切换；不能给网页上色；不能改圆角 / 阴影。
- InPrivate 窗口不跟随主题（Edge 158 上保持默认深色）。
- 地址栏输入框底色由 Edge 从工具栏色自动派生（日 `#DDDBD5` / 夜 `#151310`），主题清单无法直接控制。
- 扩展 ID：日 `ocigdobifbjabkphbjmibkbdmololhhi`、夜 `pjnkiinllikcfgboennkkfgfdbobfghi`（由清单里的公开 `key` 固定）。

## 校验

安装包哈希见 `SHA256SUMS.txt`；Windows 可运行 `certutil -hashfile Celadon-Day-1.0.0.zip SHA256` 核对。

## 许可

MIT，见仓库根 `LICENSE`。
