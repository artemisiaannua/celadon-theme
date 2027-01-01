#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Celadon 青瓷 —— VS Code 主题生成器

做法：沿内置主题的 include 链展开成完整基底，按「值级替换 -> 键级精修 -> 补独有面板」
三层覆盖，输出自包含的单文件主题，不依赖 include。

基底默认取自随仓库 vendor 的 VS Code 内置主题 upstream/theme-defaults/（MIT，
SHA-256 锁定，不依赖本机安装的 VS Code 版本）；需要对比新版 VS Code 时可设
QING_VS_THEMES / QING_VS_ROOT 指向本机安装。

用法：python build.py
产出：themes/celadon-light.json  themes/celadon-dark.json
"""
import hashlib
import json
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "themes")
VENDORED = os.path.join(HERE, "upstream", "theme-defaults")
VENDORED_SUMS = os.path.join(VENDORED, "SHA256SUMS.txt")

THEME_REL = os.path.join("resources", "app", "extensions", "theme-defaults", "themes")


def verify_vendored(folder):
    """校验 vendor 基底主题的 SHA-256（SHA256SUMS.txt 随仓库提交）。"""
    sums = {}
    with open(VENDORED_SUMS, encoding="utf-8") as f:
        for line in f:
            parts = line.split()
            if len(parts) == 2:
                sums[parts[1]] = parts[0].upper()
    if not sums:
        raise SystemExit("empty SHA256SUMS.txt under %s" % folder)
    for name, expected in sorted(sums.items()):
        path = os.path.join(folder, name)
        if not os.path.isfile(path):
            raise SystemExit("vendored base theme missing: %s" % path)
        with open(path, "rb") as f:
            actual = hashlib.sha256(f.read()).hexdigest().upper()
        if actual != expected:
            raise SystemExit("vendored base theme hash mismatch: %s" % name)
    return len(sums)


def find_vs_themes():
    """定位 VS Code 内置主题目录。

    1) 优先使用仓库内 vendor 的 VS Code 内置主题（upstream/theme-defaults，SHA-256 锁定），
       保证任何机器上重建结果一致；
    2) 其次环境变量 QING_VS_THEMES / QING_VS_ROOT，最后从 code 命令反推并扫常见安装位置。
       （兼容 app 直接放在安装根目录、以及新版放在哈希子目录两种结构。）
    """
    if os.path.isdir(VENDORED):
        verify_vendored(VENDORED)
        return VENDORED
    env = os.environ.get("QING_VS_THEMES")
    if env and os.path.isdir(env):
        return env

    roots = []
    exe = shutil.which("code")
    if exe:
        # <root>\bin\code.cmd -> <root>
        roots.append(os.path.dirname(os.path.dirname(os.path.abspath(exe))))
    local = os.environ.get("LOCALAPPDATA", "")
    for r in [
        os.environ.get("QING_VS_ROOT"),
        os.path.join(local, "Programs", "Microsoft VS Code") if local else None,
        r"C:\Program Files\Microsoft VS Code",
        r"C:\Program Files (x86)\Microsoft VS Code",
        "/usr/share/code",
        "/Applications/Visual Studio Code.app/Contents",
    ]:
        if r and os.path.isdir(r):
            roots.append(r)

    for root in roots:
        direct = os.path.join(root, THEME_REL)
        if os.path.isdir(direct):
            return direct
        try:
            for sub in os.listdir(root):
                cand = os.path.join(root, sub, THEME_REL)
                if os.path.isdir(cand):
                    return cand
        except OSError:
            pass
    return None


VS = find_vs_themes()


# ---------------------------------------------------------------- 基底展开
def load_theme(path):
    """沿 include 链展开，返回 (colors, tokenColors)。"""
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    colors, toks = {}, []
    inc = d.get("include")
    if inc:
        base = os.path.normpath(os.path.join(os.path.dirname(path), inc))
        c2, t2 = load_theme(base)
        colors.update(c2)
        toks.extend(t2)
    colors.update(d.get("colors", {}))
    toks.extend(d.get("tokenColors", []))
    return colors, toks


# ---------------------------------------------------------------- 青 色板
P = {
    "canvas":  {"l": "#FAF8F1", "d": "#24211D"},   # 画布，正文区
    "panel":   {"l": "#F6F2E8", "d": "#1D1B18"},   # 面板，侧栏/状态栏
    "float":   {"l": "#F3EFE7", "d": "#2E2A24"},   # 浮层，代码块/控件
    "active":  {"l": "#EDE7DB", "d": "#3A342C"},   # 交互底（夜间 0.5 版：ΔE 2.11 -> 5.03）
    "line":    {"l": "#E5DED0", "d": "#443E35"},   # 细线，唯一线色
    "text":    {"l": "#2B2B2B", "d": "#DED8CC"},   # 正文
    "muted":   {"l": "#67635B", "d": "#ADA395"},   # 辅助（0.5 版：原 6B6B6B 在交互底上仅 4.33）
    "faint":   {"l": "#776D5E", "d": "#9A9184"},   # 淡字（行号 / 幽灵文本 / 禁用项）
    "lineStrong": {"l": "#B9AD9B", "d": "#5A5245"},  # 强调线（缩进参考线）
    "lineControl": {"l": "#8A8274", "d": "#887F6F"}, # 控件边框（对浮层 ≥3:1）
    "comment": {"l": "#6F685F", "d": "#9A9184"},   # 注释 / 内联提示
    "const":   {"l": "#4A6F82", "d": "#8FB0C2"},   # 常量 / 特殊变量（语法）
    "chartY":  {"l": "#8A6A1F", "d": "#D4B896"},   # 图表黄（深赭，暖底上 4.75:1）
    "codeBlock": {"l": "#F2EEE6", "d": "#2E2A24"}, # 代码块底（夜间比 codeBg 亮，保注释 ≥4.5）
    "accent":  {"l": "#496879", "d": "#8FAEBD"},   # 强调（0.5 版：原 507386 最高仅 4.78，多档不达标）
    "accentH": {"l": "#405E6C", "d": "#A8C2CD"},   # 强调悬停
    "accentB": {"l": "#DDE6EA", "d": "#384C55"},   # 强调底，选区
    # 链接专用：浅色比强调色更蓝一档，与正文拉开辨识度；夜间沿用强调色
    "link":    {"l": "#3F6579", "d": "#8FAEBD"},
    "linkH":   {"l": "#345A6B", "d": "#A8C2CD"},
    "hilite":  {"l": "#F4E5AD", "d": "#5E512F"},   # 高亮
    "find":    {"l": "#E8D48F", "d": "#584D2C"},   # 搜索当前命中（夜间 4.62 -> 5.89）
    "code":    {"l": "#F2EEE6", "d": "#332E27"},   # 行内代码
    # 语义色，取自青笺的代码高亮色板
    "err":     {"l": "#8A4A42", "d": "#C98A7D"},
    "warn":    {"l": "#A05A20", "d": "#D4B896"},
    "ok":      {"l": "#46704F", "d": "#A3B18A"},
    "info":    {"l": "#3F6579", "d": "#8FAEBD"},
    "dim":     {"l": "#6B6459", "d": "#9A9184"},
}
# ------------------------------------------------- 语法色（0.9.5）
# 12 类语法 token，色值与 palette.json 的 comment / error / syntax* 逐项一致。
S = {
    "comment":  {"l": "#6F685F", "d": "#9A9184"},
    "punct":    {"l": "#4B4640", "d": "#BBB6AE"},
    "keyword":  {"l": "#7A4A6B", "d": "#C0A3C9"},
    "attr":     {"l": "#5E4A80", "d": "#EDCBEE"},
    "string":   {"l": "#72691F", "d": "#C6D08A"},
    "function": {"l": "#46704F", "d": "#A3B18A"},
    "number":   {"l": "#8A5A2A", "d": "#D4B896"},
    "escape":   {"l": "#AC4C1A", "d": "#E9A88F"},
    "type":     {"l": "#3F6579", "d": "#8FAEBD"},
    "const":    {"l": "#124457", "d": "#BFD5DE"},
    "param":    {"l": "#2E6E66", "d": "#8FB5A2"},
    "tag":      {"l": "#3F6579", "d": "#8FAEBD"},
}
C = lambda k, m: P[k][m]
Sx = lambda k, m: S[k][m]
A = lambda k, m, a: C(k, m) + f"{a:02X}"   # 追加 8 位 alpha，输出 #RRGGBBAA


# ------------------------------------------------------- 值级替换（兜底）
# 基底 162 键只用了 46 种颜色，这十几条覆盖 120+ 键。
VALUE_L = {
    "#3b3b3b": C("text", "l"),      # x23 正文
    "#1f1f1f": C("text", "l"),
    "#000000": C("text", "l"),      # 全是前景字，不是阴影
    "#e5e5e5": C("line", "l"),      # x22 细线
    "#cecece": C("line", "l"),      # 次级线并入唯一线色
    "#cccccc": C("line", "l"),
    "#d3d3d3": C("line", "l"),
    "#d8d8d8": C("line", "l"),      # 滚动条
    "#f8f8f8": C("panel", "l"),     # x21 面板档
    "#f2f2f2": C("float", "l"),     # 浮层档
    "#ffffff": C("canvas", "l"),    # 画布档，前景类另由键级精修
    "#005fb8": C("accent", "l"),    # x18 强调
    "#e5ebf1": C("accentB", "l"),   # 选区
    "#e4e6f1": C("accentB", "l"),
    "#616161": C("muted", "l"),
    "#8b949e": C("dim", "l"),
    "#f85149": C("err", "l"),
    "#bb800966": C("warn", "l") + "66",
}

VALUE_D = {
    "#cccccc": C("text", "d"),      # x19 正文
    "#2b2b2b": C("line", "d"),      # x16 全是线/边框，不是面
    "#1f1f1f": C("canvas", "d"),    # 画布
    "#0078d4": C("accent", "d"),    # x15 强调
    "#181818": C("panel", "d"),     # 更暗面
    "#313131": C("float", "d"),     # 浮层
    "#3c3c3c": C("line", "d"),
    "#454545": C("line", "d"),
    "#303031": C("float", "d"),
    "#3a3d41": C("active", "d"),
    "#ffffff": C("text", "d"),      # 前景，深字另由键级精修
    "#9d9d9d": C("muted", "d"),
    "#bb800966": C("hilite", "d") + "66",
}


# ------------------------------------------------------- 键级精修（覆盖值级）
OVR_L = {
    "editor.background": C("canvas", "l"),
    "editorGutter.background": C("canvas", "l"),
    "editor.lineHighlightBackground": C("float", "l"),
    "editorLineNumber.foreground": C("faint", "l"),
    "editorLineNumber.activeForeground": C("accent", "l"),
    "editorCursor.foreground": C("text", "l"),
    "editor.selectionBackground": C("accentB", "l"),
    "editor.selectionHighlightBackground": C("accentB", "l") + "66",
    "editor.inactiveSelectionBackground": C("accentB", "l") + "80",
    "editor.findMatchBackground": C("find", "l"),
    "editor.findMatchHighlightBackground": C("hilite", "l") + "80",
    "editor.findRangeHighlightBackground": C("hilite", "l") + "40",
    "editor.wordHighlightBackground": C("accentB", "l") + "66",
    "editorIndentGuide.background1": C("line", "l"),
    "editorIndentGuide.activeBackground1": C("lineStrong", "l"),
    "editorWhitespace.foreground": C("lineStrong", "l"),
    "editorBracketMatch.background": C("accentB", "l") + "80",
    "editorBracketMatch.border": C("accent", "l"),
    "editorRuler.foreground": C("line", "l"),
    "editorLink.activeForeground": C("link", "l"),
    "editorGhostText.foreground": C("faint", "l"),
    "editorStickyScroll.background": C("canvas", "l"),
    "editorStickyScrollHover.background": C("float", "l"),
    # 侧栏
    "sideBar.background": C("panel", "l"),
    "sideBar.foreground": C("text", "l"),
    "sideBar.border": C("line", "l"),
    "sideBarSectionHeader.background": C("float", "l"),
    "sideBarSectionHeader.foreground": C("muted", "l"),
    "sideBarTitle.foreground": C("muted", "l"),
    "activityBar.background": C("panel", "l"),
    "activityBar.foreground": C("accent", "l"),
    "activityBar.inactiveForeground": C("muted", "l"),
    "activityBar.border": C("line", "l"),
    "activityBarBadge.background": C("accent", "l"),
    "activityBarBadge.foreground": C("canvas", "l"),
    # 标题栏与标签
    "titleBar.activeBackground": C("panel", "l"),
    "titleBar.activeForeground": C("text", "l"),
    "titleBar.inactiveBackground": C("panel", "l"),
    "titleBar.inactiveForeground": C("muted", "l"),
    "titleBar.border": C("line", "l"),
    "menubar.selectionBackground": C("active", "l"),
    "menubar.selectionForeground": C("text", "l"),
    "editorGroupHeader.tabsBackground": C("panel", "l"),
    "editorGroupHeader.tabsBorder": C("line", "l"),
    "editorGroup.border": C("line", "l"),
    "tab.activeBackground": C("canvas", "l"),
    "tab.activeForeground": C("text", "l"),
    "tab.inactiveBackground": C("panel", "l"),
    "tab.inactiveForeground": C("muted", "l"),
    "tab.hoverBackground": C("active", "l"),
    "tab.activeBorderTop": C("accent", "l"),
    "tab.activeBorder": C("canvas", "l"),
    "tab.border": C("line", "l"),
    "tab.unfocusedActiveBorder": C("canvas", "l"),
    "tab.unfocusedActiveBorderTop": C("line", "l"),
    "tab.lastPinnedBorder": C("line", "l"),
    # 面板与状态栏
    "panel.background": C("canvas", "l"),
    "panel.border": C("line", "l"),
    "panelTitle.activeBorder": C("accent", "l"),
    "panelTitle.activeForeground": C("text", "l"),
    "panelTitle.inactiveForeground": C("muted", "l"),
    "statusBar.background": C("panel", "l"),
    "statusBar.foreground": C("muted", "l"),
    "statusBar.border": C("line", "l"),
    "statusBar.noFolderBackground": C("panel", "l"),
    "statusBar.inactiveBackground": C("panel", "l"),
    "statusBarItem.hoverBackground": C("active", "l"),
    "statusBarItem.hoverForeground": C("text", "l"),
    "statusBarItem.compactHoverBackground": C("active", "l"),
    "statusBarItem.remoteForeground": C("canvas", "l"),
    # 列表与树
    "list.hoverBackground": C("active", "l"),
    "list.activeSelectionBackground": C("active", "l"),
    "list.activeSelectionForeground": C("text", "l"),
    "list.activeSelectionIconForeground": C("accent", "l"),
    "list.inactiveSelectionBackground": C("float", "l"),
    "list.focusBackground": C("active", "l"),
    "list.highlightForeground": C("accent", "l"),
    "tree.indentGuidesStroke": C("line", "l"),
    # 弹层：命令面板 / 菜单 / 补全
    "quickInput.background": C("float", "l"),
    "quickInput.foreground": C("text", "l"),
    "quickInputList.focusBackground": C("active", "l"),
    "quickInputList.focusForeground": C("text", "l"),
    "quickInputTitle.background": C("panel", "l"),
    "menu.background": C("float", "l"),
    "menu.foreground": C("text", "l"),
    "menu.selectionBackground": C("active", "l"),
    "menu.selectionForeground": C("text", "l"),
    "menu.separatorBackground": C("line", "l"),
    "menu.border": C("lineControl", "l"),
    "editorSuggestWidget.background": C("float", "l"),
    "editorSuggestWidget.border": C("lineControl", "l"),
    "editorSuggestWidget.selectedBackground": C("active", "l"),
    "editorHoverWidget.background": C("float", "l"),
    "editorHoverWidget.border": C("lineControl", "l"),
    "editorWidget.background": C("float", "l"),
    "editorWidget.border": C("lineControl", "l"),
    # 引用预览
    "peekViewEditor.background": C("float", "l"),
    "peekViewResult.background": C("canvas", "l"),
    "peekViewResult.selectionBackground": C("active", "l"),
    "peekViewResult.lineForeground": C("muted", "l"),
    "peekViewResult.fileForeground": C("text", "l"),
    "peekViewTitle.background": C("panel", "l"),
    "peekView.border": C("accent", "l"),
    # 通知
    "notifications.background": C("canvas", "l"),
    "notifications.foreground": C("text", "l"),
    "notifications.border": C("line", "l"),
    "notificationCenterHeader.background": C("panel", "l"),
    "notificationToast.border": C("line", "l"),
    # 控件
    "input.background": C("float", "l"),
    "input.border": C("lineControl", "l"),
    "input.foreground": C("text", "l"),
    "input.placeholderForeground": C("muted", "l"),
    "inputOption.activeForeground": C("text", "l"),
    "inputOption.activeBorder": C("accent", "l"),
    "dropdown.background": C("canvas", "l"),
    "dropdown.listBackground": C("canvas", "l"),
    "dropdown.border": C("lineControl", "l"),
    "button.background": C("accent", "l"),
    "button.foreground": C("canvas", "l"),
    "button.hoverBackground": C("accentH", "l"),
    "button.secondaryBackground": C("active", "l"),
    "button.secondaryForeground": C("text", "l"),
    "checkbox.background": C("canvas", "l"),
    "checkbox.border": C("lineControl", "l"),
    "badge.background": C("accent", "l"),
    "badge.foreground": C("canvas", "l"),
    "focusBorder": C("accent", "l") + "CC",
    "widget.border": C("lineControl", "l"),
    # 滚动条与 minimap
    "scrollbarSlider.background": C("line", "l") + "66",
    "scrollbarSlider.hoverBackground": C("lineStrong", "l") + "66",
    "scrollbarSlider.activeBackground": C("lineStrong", "l") + "99",
    "scrollbar.shadow": "#00000000",
    "widget.shadow": C("text", "l") + "33",
    "minimap.background": C("canvas", "l"),
    "minimap.selectionHighlight": C("accentB", "l"),
    # 面包屑
    "breadcrumb.background": C("canvas", "l"),
    "breadcrumb.foreground": C("muted", "l"),
    "breadcrumb.focusForeground": C("text", "l"),
    "breadcrumbPicker.background": C("canvas", "l"),
    # 终端
    "terminal.background": C("canvas", "l"),
    "terminal.foreground": C("text", "l"),
    "terminalCursor.foreground": C("text", "l"),
    "terminal.selectionBackground": C("accentB", "l"),
    # 日间终端 ANSI：用浅色语法/语义色，默认冷色在暖底上不可读
    "terminal.ansiBlack": "#2B2B2B",
    "terminal.ansiRed": C("err", "l"),
    "terminal.ansiGreen": C("ok", "l"),
    "terminal.ansiYellow": C("warn", "l"),
    "terminal.ansiBlue": C("link", "l"),
    "terminal.ansiMagenta": "#7A4A6B",
    "terminal.ansiCyan": C("const", "l"),
    "terminal.ansiWhite": C("muted", "l"),
    "terminal.ansiBrightBlack": C("dim", "l"),
    "terminal.ansiBrightRed": "#A05A20",
    "terminal.ansiBrightGreen": "#5F7040",
    "terminal.ansiBrightYellow": "#8A5A2A",
    "terminal.ansiBrightBlue": C("accent", "l"),
    "terminal.ansiBrightMagenta": "#63527D",
    "terminal.ansiBrightCyan": "#3F6B5A",
    "terminal.ansiBrightWhite": "#2B2B2B",
    # 其他
    "keybindingLabel.background": C("code", "l"),
    "keybindingLabel.foreground": C("comment", "l"),
    "walkThrough.embeddedEditorBackground": C("float", "l"),
    "welcomePage.background": C("canvas", "l"),
    "debugToolBar.background": C("canvas", "l"),
    "textBlockQuote.background": C("float", "l"),
    "textCodeBlock.background": C("code", "l"),
    # --- 第二批：值级映射吃不到的冷色/语义色 ---
    "textLink.foreground": C("link", "l"),
    "textLink.activeForeground": C("linkH", "l"),
    "errorForeground": C("err", "l"),
    "statusBar.debuggingBackground": C("err", "l"),
    "statusBar.debuggingForeground": C("canvas", "l"),
    "statusBarItem.errorBackground": C("err", "l"),
    "statusBarItem.errorForeground": C("canvas", "l"),
    "statusBarItem.warningBackground": C("warn", "l"),
    "statusBarItem.warningForeground": C("canvas", "l"),
    "statusBarItem.prominentBackground": C("active", "l"),
    "statusBarItem.prominentForeground": C("text", "l"),
    "editorGutter.addedBackground": C("ok", "l"),
    "editorGutter.modifiedBackground": C("warn", "l"),
    "editorGutter.deletedBackground": C("err", "l"),
    "editorOverviewRuler.border": C("line", "l"),
    "list.dropBackground": C("accentB", "l"),
    "inputOption.activeBackground": C("accentB", "l"),
    "tab.selectedBackground": C("active", "l"),
    "tab.selectedBorderTop": C("accent", "l"),
    "tab.selectedForeground": C("text", "l"),
    "textPreformat.background": C("code", "l"),
    "textPreformat.foreground": C("text", "l"),
    "textSeparator.foreground": C("line", "l"),
    "textBlockQuote.border": C("line", "l"),
    "actionBar.toggledBackground": C("active", "l"),
    "surface.border": C("line", "l"),
    "ports.iconRunningProcessForeground": C("ok", "l"),
    "notebook.selectedCellBackground": C("accentB", "l") + "50",
    "button.border": C("accent", "l") + "00",
    "chat.editedFileForeground": C("warn", "l"),
    "chat.slashCommandBackground": C("accentB", "l") + "7A",
    "chat.slashCommandForeground": C("accent", "l"),
    "agentsChatInput.focusBorder": C("accent", "l"),
    "modernActivityBar.border": C("line", "l"),
    "modernActivityBarItem.activeBackground": C("active", "l"),
    "modernActivityBarItem.hoverBackground": C("float", "l"),
    "editor.lineHighlightBorder": "#00000000",
    "tab.lastPinnedBorder": C("line", "l"),
    "welcomePage.tileBackground": C("float", "l"),
    "welcomePage.tileHoverBackground": C("active", "l"),
}

OVR_D = {
    "editor.background": C("canvas", "d"),
    "editorGutter.background": C("canvas", "d"),
    "editor.lineHighlightBackground": C("float", "d"),
    "editorLineNumber.foreground": C("faint", "d"),
    "editorLineNumber.activeForeground": C("accent", "d"),
    "editorCursor.foreground": C("text", "d"),
    "editor.selectionBackground": C("accentB", "d"),
    "editor.selectionHighlightBackground": C("accentB", "d") + "66",
    "editor.inactiveSelectionBackground": C("accentB", "d") + "80",
    "editor.findMatchBackground": C("find", "d"),
    "editor.findMatchHighlightBackground": C("hilite", "d") + "80",
    "editor.findRangeHighlightBackground": C("hilite", "d") + "40",
    "editor.wordHighlightBackground": C("accentB", "d") + "66",
    "editorIndentGuide.background1": C("line", "d"),
    "editorIndentGuide.activeBackground1": C("lineStrong", "d"),
    "editorWhitespace.foreground": C("lineStrong", "d"),
    "editorBracketMatch.background": C("accentB", "d") + "80",
    "editorBracketMatch.border": C("accent", "d"),
    "editorRuler.foreground": C("line", "d"),
    "editorLink.activeForeground": C("accent", "d"),
    "editorGhostText.foreground": C("faint", "d"),
    "editorStickyScroll.background": C("canvas", "d"),
    "editorStickyScrollHover.background": C("float", "d"),
    "sideBar.background": C("panel", "d"),
    "sideBar.foreground": C("text", "d"),
    "sideBar.border": C("line", "d"),          # 关键：否则与编辑器糊在一起
    "sideBarSectionHeader.background": C("float", "d"),
    "sideBarSectionHeader.foreground": C("muted", "d"),
    "sideBarTitle.foreground": C("muted", "d"),
    "activityBar.background": C("panel", "d"),
    "activityBar.foreground": C("accent", "d"),
    "activityBar.inactiveForeground": C("muted", "d"),
    "activityBar.border": C("line", "d"),
    "activityBarBadge.background": C("accent", "d"),
    "activityBarBadge.foreground": C("panel", "d"),
    "titleBar.activeBackground": C("panel", "d"),
    "titleBar.activeForeground": C("text", "d"),
    "titleBar.inactiveBackground": C("panel", "d"),
    "titleBar.inactiveForeground": C("muted", "d"),
    "titleBar.border": C("line", "d"),
    "menubar.selectionBackground": C("active", "d"),
    "menubar.selectionForeground": C("text", "d"),
    "editorGroupHeader.tabsBackground": C("panel", "d"),
    "editorGroupHeader.connectedTabsBackground": C("panel", "d"),
    "editorGroupHeader.tabsBorder": C("line", "d"),
    "editorGroup.border": C("line", "d"),
    "tab.activeBackground": C("canvas", "d"),
    "tab.activeForeground": C("text", "d"),
    "tab.selectedForeground": C("text", "d"),
    "tab.inactiveBackground": C("panel", "d"),
    "tab.inactiveForeground": C("muted", "d"),
    "tab.hoverBackground": C("active", "d"),
    "tab.activeBorderTop": C("accent", "d"),
    "tab.activeBorder": C("canvas", "d"),
    "tab.border": C("line", "d"),
    "tab.unfocusedActiveBorder": C("canvas", "d"),
    "tab.unfocusedActiveBorderTop": C("line", "d"),
    "panel.background": C("canvas", "d"),
    "panel.border": C("line", "d"),
    "panelInput.border": C("line", "d"),
    "panelTitle.activeBorder": C("accent", "d"),
    "panelTitle.activeForeground": C("text", "d"),
    "panelTitle.inactiveForeground": C("muted", "d"),
    "statusBar.background": C("panel", "d"),
    "statusBar.foreground": C("muted", "d"),
    "statusBar.border": C("line", "d"),
    "statusBar.noFolderBackground": C("panel", "d"),
    "statusBar.inactiveBackground": C("panel", "d"),
    "statusBarItem.hoverBackground": C("active", "d"),
    "statusBarItem.hoverForeground": C("text", "d"),
    "statusBarItem.remoteForeground": C("panel", "d"),
    "statusBar.debuggingForeground": C("panel", "d"),
    "list.hoverBackground": C("active", "d"),
    "list.activeSelectionBackground": C("active", "d"),
    "list.activeSelectionForeground": C("text", "d"),
    "list.activeSelectionIconForeground": C("accent", "d"),
    "list.inactiveSelectionBackground": C("float", "d"),
    "list.focusBackground": C("active", "d"),
    "list.highlightForeground": C("accent", "d"),
    "tree.indentGuidesStroke": C("line", "d"),
    "quickInput.background": C("float", "d"),
    "quickInput.foreground": C("text", "d"),
    "quickInputList.focusBackground": C("active", "d"),
    "quickInputList.focusForeground": C("text", "d"),
    "quickInputTitle.background": C("panel", "d"),
    "menu.background": C("float", "d"),
    "menu.foreground": C("text", "d"),
    "menu.selectionBackground": C("active", "d"),
    "menu.selectionForeground": C("text", "d"),
    "menu.separatorBackground": C("line", "d"),
    "menu.border": C("lineControl", "d"),
    "editorSuggestWidget.background": C("float", "d"),
    "editorSuggestWidget.border": C("lineControl", "d"),
    "editorSuggestWidget.selectedBackground": C("active", "d"),
    "editorHoverWidget.background": C("float", "d"),
    "editorHoverWidget.border": C("lineControl", "d"),
    "editorWidget.background": C("float", "d"),
    "editorWidget.border": C("lineControl", "d"),
    "peekViewEditor.background": C("canvas", "d"),
    "peekViewResult.background": C("canvas", "d"),
    "peekViewResult.selectionBackground": C("active", "d"),
    "peekViewResult.lineForeground": C("muted", "d"),
    "peekViewResult.fileForeground": C("text", "d"),
    "peekViewTitle.background": C("panel", "d"),
    "peekView.border": C("accent", "d"),
    "notifications.background": C("canvas", "d"),
    "notifications.foreground": C("text", "d"),
    "notifications.border": C("line", "d"),
    "notificationCenterHeader.background": C("panel", "d"),
    "notificationToast.border": C("line", "d"),
    "input.background": C("float", "d"),
    "input.border": C("lineControl", "d"),
    "input.foreground": C("text", "d"),
    "input.placeholderForeground": C("muted", "d"),
    "inputOption.activeForeground": C("text", "d"),
    "inputOption.activeBorder": C("accent", "d"),
    "dropdown.background": C("float", "d"),
    "dropdown.listBackground": C("canvas", "d"),
    "dropdown.border": C("lineControl", "d"),
    "button.background": C("accent", "d"),
    "button.foreground": C("panel", "d"),
    "button.hoverBackground": C("accentH", "d"),
    "button.secondaryBackground": C("active", "d"),
    "button.secondaryHoverBackground": C("float", "d"),
    "button.secondaryForeground": C("text", "d"),
    "checkbox.background": C("float", "d"),
    "checkbox.border": C("lineControl", "d"),
    "badge.background": C("accent", "d"),
    "badge.foreground": C("panel", "d"),
    "focusBorder": C("accent", "d") + "CC",
    "widget.border": C("lineControl", "d"),
    "scrollbarSlider.background": A("muted", "d", 0x33),
    "scrollbarSlider.hoverBackground": A("muted", "d", 0x55),
    "scrollbarSlider.activeBackground": A("muted", "d", 0x77),
    "scrollbar.shadow": "#00000000",
    "widget.shadow": C("panel", "d") + "B3",
    "minimap.background": C("canvas", "d"),
    "minimap.selectionHighlight": C("accentB", "d"),
    "breadcrumb.background": C("canvas", "d"),
    "breadcrumb.foreground": C("muted", "d"),
    "breadcrumb.focusForeground": C("text", "d"),
    "breadcrumbPicker.background": C("canvas", "d"),
    "terminal.background": C("canvas", "d"),
    "terminal.foreground": C("text", "d"),
    "terminalCursor.foreground": C("text", "d"),
    "terminal.selectionBackground": C("accentB", "d"),
    # 夜间终端 ANSI 暖化，默认冷蓝在暖底上会跳
    "terminal.ansiBlack": C("lineControl", "d"),
    "terminal.ansiRed": C("err", "d"),
    "terminal.ansiGreen": C("ok", "d"),
    "terminal.ansiYellow": C("warn", "d"),
    "terminal.ansiBlue": C("accent", "d"),
    "terminal.ansiMagenta": "#C0A3C9",
    "terminal.ansiCyan": C("accentH", "d"),
    "terminal.ansiWhite": C("text", "d"),
    "terminal.ansiBrightBlack": C("dim", "d"),
    "terminal.ansiBrightRed": "#DBA196",
    "terminal.ansiBrightGreen": "#BCC7A6",
    "terminal.ansiBrightYellow": "#E0C9AC",
    "terminal.ansiBrightBlue": C("accentH", "d"),
    "terminal.ansiBrightMagenta": "#D3BCDA",
    "terminal.ansiBrightCyan": "#BFD5DE",
    "terminal.ansiBrightWhite": "#EFEAE0",
    "keybindingLabel.background": C("code", "d"),
    "keybindingLabel.foreground": C("muted", "d"),
    "walkThrough.embeddedEditorBackground": C("float", "d"),
    "welcomePage.background": C("canvas", "d"),
    "welcomePage.tileBackground": C("float", "d"),
    "welcomePage.tileHoverBackground": C("active", "d"),
    "debugToolBar.background": C("canvas", "d"),
    "textBlockQuote.background": C("float", "d"),
    "textCodeBlock.background": C("code", "d"),
    # --- 第二批：值级映射吃不到的冷色/语义色 ---
    "textLink.foreground": C("link", "d"),
    "textLink.activeForeground": C("linkH", "d"),
    "errorForeground": C("err", "d"),
    "statusBar.debuggingBackground": C("err", "d"),
    "statusBar.debuggingForeground": C("panel", "d"),
    "statusBarItem.errorBackground": C("err", "d"),
    "statusBarItem.errorForeground": C("panel", "d"),
    "statusBarItem.warningBackground": C("warn", "d"),
    "statusBarItem.warningForeground": C("panel", "d"),
    "statusBarItem.prominentBackground": C("active", "d"),
    "statusBarItem.prominentForeground": C("text", "d"),
    "editorGutter.addedBackground": C("ok", "d"),
    "editorGutter.modifiedBackground": C("warn", "d"),
    "editorGutter.deletedBackground": C("err", "d"),
    "editorOverviewRuler.border": C("line", "d"),
    "list.dropBackground": C("accentB", "d"),
    "inputOption.activeBackground": C("accentB", "d"),
    "tab.selectedBackground": C("active", "d"),
    "tab.selectedBorderTop": C("accent", "d"),
    "textPreformat.background": C("code", "d"),
    "textPreformat.foreground": C("text", "d"),
    "textSeparator.foreground": C("line", "d"),
    "textBlockQuote.border": C("line", "d"),
    "actionBar.toggledBackground": C("active", "d"),
    "surface.border": C("line", "d"),
    "ports.iconRunningProcessForeground": C("ok", "d"),
    "notebook.selectedCellBackground": C("accentB", "d") + "50",
    "button.border": C("accent", "d") + "00",
    "chat.editedFileForeground": C("warn", "d"),
    "chat.slashCommandBackground": C("accentB", "d") + "7A",
    "chat.slashCommandForeground": C("accent", "d"),
    "agentsChatInput.focusBorder": C("accent", "d"),
    "modernActivityBar.border": C("line", "d"),
    "modernActivityBarItem.activeBackground": C("active", "d"),
    "modernActivityBarItem.hoverBackground": C("float", "d"),
    "editor.lineHighlightBorder": "#00000000",
    "tab.lastPinnedBorder": C("line", "d"),
}


# ------------------------------------------- 补青笺有、基底没有的键
def extras(m):
    return {
        # Inlay Hint：Pylance 满屏参数提示，不设会浮出默认深灰块
        "editorInlayHint.background": C("code", m),
        "editorInlayHint.foreground": "#6F685F" if m == "l" else C("muted", m),
        "editorInlayHint.typeBackground": C("code", m),
        "editorInlayHint.typeForeground": "#6F685F" if m == "l" else C("muted", m),
        "editorInlayHint.parameterBackground": C("code", m),
        "editorInlayHint.parameterForeground": "#6F685F" if m == "l" else C("muted", m),
        # 诊断
        "problemsErrorIcon.foreground": C("err", m),
        "problemsWarningIcon.foreground": C("warn", m),
        "problemsInfoIcon.foreground": C("info", m),
        "editorError.foreground": C("err", m),
        "editorWarning.foreground": C("warn", m),
        "editorInfo.foreground": C("info", m),
        "editorHint.foreground": C("dim", m),
        # Git 装饰
        "gitDecoration.modifiedResourceForeground": C("warn", m),
        "gitDecoration.addedResourceForeground": C("ok", m),
        "gitDecoration.deletedResourceForeground": C("err", m),
        "gitDecoration.renamedResourceForeground": C("info", m),
        "gitDecoration.stageModifiedResourceForeground": C("warn", m),
        "gitDecoration.stageDeletedResourceForeground": C("err", m),
        "gitDecoration.untrackedResourceForeground": C("dim", m),
        "gitDecoration.ignoredResourceForeground": C("faint", m),
        "gitDecoration.conflictingResourceForeground": C("warn", m),
        "gitDecoration.submoduleResourceForeground": C("info", m),
        # 测试
        "testing.iconPassed": C("ok", m),
        "testing.iconFailed": C("err", m),
        "testing.iconQueued": C("dim", m),
        "testing.iconSkipped": C("faint", m),
        # 调试控制台：VS Code 没有 debugConsole.background/foreground，
        # 背景跟随 panel.background。真实键只有下列五个。
        "debugConsole.sourceForeground": C("muted", m),
        "debugConsole.errorForeground": C("err", m),
        "debugConsole.warningForeground": C("warn", m),
        "debugConsole.infoForeground": C("info", m),
        "debugConsoleInputIcon.foreground": C("accent", m),
        # 扩展市场
        "extensionButton.prominentBackground": C("accent", m),
        "extensionButton.prominentForeground": C("canvas", m),
        "extensionButton.prominentHoverBackground": C("accentH", m),

        # ---- 2026-11-26 v2.0：1.145 git 扩展仍注册这些键 ----
        # renamed / stageModified / stageDeleted 在 1.145 git 扩展里仍会用到，
        # 不再依赖默认冷色；其余键逐个在 workbench.desktop.main.js 里核对过。
        "disabledForeground": C("faint", m),
        "pickerGroup.foreground": C("dim", m),
        "statusBarItem.compactHoverBackground": C("active", m),
        "button.secondaryBorder": C("line", m),
        "checkbox.foreground": C("accent", m),

        # 输入校验：底 15% 透明，边与字取语义色
        "inputValidation.infoBackground": A("info", m, 0x26),
        "inputValidation.infoBorder": C("info", m),
        "inputValidation.infoForeground": C("text", m),
        "inputValidation.warningBackground": A("warn", m, 0x26),
        "inputValidation.warningBorder": C("warn", m),
        "inputValidation.warningForeground": C("text", m),
        "inputValidation.errorBackground": A("err", m, 0x26),
        "inputValidation.errorBorder": C("err", m),
        "inputValidation.errorForeground": C("text", m),

        # 吸顶、筛选框：只留 1px 边界，不加投影（README 硬约束 1：不加阴影）
        "editorStickyScroll.shadow": "#00000000",
        "editorStickyScroll.border": C("line", m),
        "sideBarStickyScroll.shadow": "#00000000",
        "panelStickyScroll.shadow": "#00000000",
        "listFilterWidget.shadow": "#00000000",

        # 列表失焦/悬停/聚焦：字一律回正文色，避免浮出默认蓝
        "list.inactiveSelectionForeground": C("text", m),
        "list.hoverForeground": C("text", m),
        "list.focusForeground": C("text", m),
        "list.focusOutline": C("accent", m),
        "list.invalidItemForeground": C("err", m),
        "list.errorForeground": C("err", m),
        "list.warningForeground": C("warn", m),

        # 活动栏
        "activityBar.activeBackground": C("active", m),
        "activityBar.activeFocusBorder": C("accent", m),
        "activityBarTop.activeBorder": C("accent", m),
        "menu.selectionBorder": C("accent", m),

        # 命令中心（顶部搜索框）
        "commandCenter.foreground": C("muted", m),
        "commandCenter.activeForeground": C("text", m),
        "commandCenter.background": C("panel", m),
        "commandCenter.activeBackground": C("active", m),
        "commandCenter.border": C("line", m),
        "commandCenter.activeBorder": C("line", m),

        # 编辑区高亮族
        "editor.wordHighlightStrongBackground": A("accentB", m, 0x66),
        "editor.hoverHighlightBackground": A("accentB", m, 0x4D),
        "editor.rangeHighlightBackground": A("accentB", m, 0x40),
        "editorCodeLens.foreground": C("muted", m),

        # 悬浮卡片与补全列表
        "editorWidget.foreground": C("text", m),
        "editorSuggestWidget.foreground": C("text", m),
        "editorSuggestWidget.highlightForeground": C("accent", m),
        "editorSuggestWidget.selectedForeground": C("text", m),
        "editorSuggestWidget.selectedIconForeground": C("accent", m),
        "editorSuggestWidget.focusOutline": C("accent", m),

        # 偷看视图
        "peekViewResult.selectionForeground": C("text", m),
        "peekViewTitleDescription.foreground": C("muted", m),
        "peekViewTitleLabel.foreground": C("text", m),

        # 差异编辑器
        "diffEditor.insertedTextBackground": A("ok", m, 0x22),
        "diffEditor.removedTextBackground": A("err", m, 0x22),

        # 概览标尺
        "editorOverviewRuler.findMatchForeground": C("accent", m),
        "editorOverviewRuler.modifiedForeground": C("muted", m),
        "editorOverviewRuler.addedForeground": C("ok", m),
        "editorOverviewRuler.deletedForeground": C("err", m),
        "editorOverviewRuler.errorForeground": C("err", m),
        "editorOverviewRuler.warningForeground": C("warn", m),

        # 面板小标题
        "panelSection.border": C("line", m),
        "panelSectionHeader.border": C("line", m),

        # 状态栏
        "statusBar.noFolderForeground": C("muted", m),
        "statusBarItem.activeBackground": C("active", m),
        "statusBarItem.prominentHoverBackground": C("accentH", m),
        "statusBarItem.prominentHoverForeground": C("canvas", m),

        # 工具条
        "toolbar.hoverBackground": C("active", m),
        "toolbar.activeBackground": C("active", m),

        # 标签页：失焦态是最容易露默认蓝的地方
        "tab.hoverForeground": C("text", m),
        "tab.unfocusedActiveBackground": C("canvas", m),
        "tab.unfocusedActiveForeground": C("text", m),
        "tab.unfocusedInactiveBackground": C("panel", m),
        "tab.unfocusedInactiveForeground": C("muted", m),

        "breadcrumb.activeSelectionForeground": C("text", m),
        "notificationCenter.border": C("line", m),
        "notificationLink.foreground": C("accent", m),
        "notificationsWarningIcon.foreground": C("warn", m),
        "notificationsErrorIcon.foreground": C("err", m),
        "notificationsInfoIcon.foreground": C("info", m),

        # 角标
        "activityWarningBadge.foreground": C("canvas", m),
        "activityWarningBadge.background": C("warn", m),
        "activityErrorBadge.foreground": C("canvas", m),
        "activityErrorBadge.background": C("err", m),

        # 快速输入
        "quickInputList.focusIconForeground": C("accent", m),
        "quickInputList.focusHighlightForeground": C("accent", m),
        "terminalCursor.background": C("float", m),

        # 对话（1.145 的 chat 面）
        "chat.requestBubbleBackground": C("float", m),
        "chat.requestBubbleHoverBackground": C("active", m),
        "chat.thinkingShimmer": A("accent", m, 0x33),
        "chat.inputWorkingBorderColor1": C("accent", m),
        "editorCommentsWidget.rangeBackground": A("accentB", m, 0x40),
        "editorCommentsWidget.rangeActiveBackground": A("accentB", m, 0x66),
        "inlineChat.border": C("accent", m),

        # 图表（调试/性能分析）
        "charts.foreground": C("text", m),
        "charts.lines": C("line", m),
        "charts.blue": C("info", m),
        "charts.red": C("err", m),
        "charts.yellow": C("chartY", m),  # 原用 hilite 仅 1.39:1，改深赭 4.75:1
        "charts.orange": C("warn", m),
        "charts.green": C("ok", m),
        "charts.purple": "#63527D" if m == "l" else "#B49DC4",

        # 彩带：纯装饰，取色板六色
        "confetti.color1": C("accent", m),
        "confetti.color2": C("ok", m),
        "confetti.color3": C("warn", m),
        "confetti.color4": C("err", m),
        "confetti.color5": C("info", m),
        "confetti.color6": C("hilite", m),

        # 小地图滑块
        "minimapSlider.background": A("muted", m, 0x33),
        "minimapSlider.hoverBackground": A("muted", m, 0x55),
        "minimapSlider.activeBackground": A("muted", m, 0x80),
        "agentStatusIndicator.background": C("accent", m),

        # agents 面板（1.145 新增）
        "agents.background": C("panel", m),
        "agentsPanel.background": C("panel", m),
        "agentsPanel.foreground": C("text", m),
        "surface.background": C("canvas", m),
        "surface.foreground": C("text", m),
        "agentsGradient.tintColor": C("accentB", m),
        "agentsChatInput.background": C("float", m),
        "agentsChatInput.foreground": C("text", m),
        "agentsChatInput.placeholderForeground": C("muted", m),
        "agentsNewSessionButton.background": C("accent", m),
        "agentsNewSessionButton.foreground": C("canvas", m),
        "agentsNewSessionButton.hoverBackground": C("accentH", m),
        "agentsBadge.background": C("accent", m),
        "agentsBadge.foreground": C("canvas", m),
        "agentsUnreadBadge.background": C("err", m),
        "agentsUnreadBadge.foreground": C("canvas", m),

        # ---- 0.9.5：括号配对 / 活动标签修改线 / diff 行底 / 设置输入框 / 灯泡 ----
        "editorBracketHighlight.foreground1": Sx("keyword", m),
        "editorBracketHighlight.foreground2": Sx("function", m),
        "editorBracketHighlight.foreground3": Sx("number", m),
        "editorBracketHighlight.foreground4": Sx("type", m),
        "editorBracketHighlight.foreground5": Sx("param", m),
        "editorBracketHighlight.foreground6": Sx("attr", m),
        "editorBracketHighlight.unexpectedBracket.foreground": C("err", m),
        "tab.activeModifiedBorder": C("warn", m),
        "tab.inactiveModifiedBorder": A("warn", m, 0x66),
        "tab.unfocusedActiveModifiedBorder": C("warn", m),
        "tab.unfocusedInactiveModifiedBorder": A("warn", m, 0x66),
        "diffEditor.insertedLineBackground": A("ok", m, 0x1A),
        "diffEditor.removedLineBackground": A("err", m, 0x1A),
        "settings.textInputBackground": C("float", m),
        "settings.textInputBorder": C("lineControl", m),
        "settings.numberInputBackground": C("float", m),
        "settings.numberInputBorder": C("lineControl", m),
        "editorLightBulb.foreground": C("warn", m),
        "editorLightBulbAutoFix.foreground": C("accent", m),
        "editorLightBulbAi.foreground": C("accent", m),

        # ---- 0.9.5：chat / inlineChat / notebook 控件键补全（键名均已在 1.151 bundle 核对）----
        "chat.requestBackground": C("panel", m),
        "chat.requestBorder": C("line", m),
        "chat.avatarBackground": C("accent", m),
        "chat.avatarForeground": C("canvas", m),
        "chat.linesAddedForeground": C("ok", m),
        "chat.linesRemovedForeground": C("err", m),
        "chat.findMatchBackground": C("find", m),
        "chat.findMatchHighlightBackground": A("hilite", m, 0x80),
        "inlineChat.background": C("float", m),
        "inlineChat.foreground": C("text", m),
        "inlineChat.shadow": (C("text", m) + "33") if m == "l" else (C("panel", m) + "B3"),
        "notebook.cellEditorBackground": C("canvas", m),
        "notebook.focusedCellBackground": C("float", m),
        "notebook.focusedCellBorder": C("accent", m),
        "notebook.focusedEditorBorder": C("accent", m),
        "notebook.inactiveFocusedCellBorder": C("line", m),
        "notebook.inactiveSelectedCellBorder": C("line", m),
        "notebook.selectedCellBorder": C("accent", m),
        "notebook.outputContainerBackgroundColor": C("float", m),
        "notebook.outputContainerBorderColor": C("line", m),
        "notebook.cellInsertionIndicator": C("accent", m),
        "notebook.cellHoverBackground": A("active", m, 0x80),
    }


# ---------------------------------------------------------------- 语法高亮
def tokens(m):
    """青笺 0.9.5 的 12 类语法色，按 TextMate scope 重建（与 palette.json 逐项一致）。"""
    t = lambda k: Sx(k, m)
    it = "italic"
    return [
        {"scope": ["comment", "punctuation.definition.comment"],
         "settings": {"foreground": t("comment")}},
        {"scope": ["string", "string.quoted", "string.template"],
         "settings": {"foreground": t("string")}},
        {"scope": ["constant.character.escape", "string.regexp"],
         "settings": {"foreground": t("escape")}},
        {"scope": ["constant.numeric", "constant.language"],
         "settings": {"foreground": t("number")}},
        {"scope": ["keyword", "keyword.control", "storage.type", "storage.modifier"],
         "settings": {"foreground": t("keyword")}},
        {"scope": ["entity.name.type", "entity.name.class", "support.type", "support.class"],
         "settings": {"foreground": t("type")}},
        {"scope": ["entity.name.function", "support.function", "meta.function-call"],
         "settings": {"foreground": t("function")}},
        {"scope": ["entity.name.tag.yaml", "entity.name.tag.yaml.unknown"],
         "settings": {"foreground": t("attr")}},
        {"scope": ["entity.name.tag"],
         "settings": {"foreground": t("tag")}},
        {"scope": ["entity.other.attribute-name"],
         "settings": {"foreground": t("attr")}},
        {"scope": ["variable", "variable.other", "variable.other.readwrite"],
         "settings": {"foreground": C("text", m)}},
        {"scope": ["variable.other.constant", "variable.language"],
         "settings": {"foreground": t("const")}},
        {"scope": ["variable.parameter", "variable.other.member", "variable.other.property"],
         "settings": {"foreground": t("param")}},
        {"scope": ["meta.annotation", "meta.decorator", "entity.name.function.decorator"],
         "settings": {"foreground": t("escape")}},
        {"scope": ["variable.other.enummember", "constant.other.enum"],
         "settings": {"foreground": t("const")}},
        {"scope": ["punctuation", "punctuation.separator", "punctuation.terminator",
                   "punctuation.definition"],
         "settings": {"foreground": t("punct")}},
        {"scope": ["support.constant", "constant.other"],
         "settings": {"foreground": t("const")}},
        {"scope": ["markup.heading"],
         "settings": {"foreground": t("type"), "fontStyle": "bold"}},
        {"scope": ["markup.underline.link", "string.other.link"],
         "settings": {"foreground": C("link", m)}},
        {"scope": ["markup.quote"],
         "settings": {"foreground": C("ok", m)}},
        {"scope": ["markup.bold"], "settings": {"fontStyle": "bold"}},
        {"scope": ["markup.italic"], "settings": {"fontStyle": it}},
        {"scope": ["markup.inserted", "diff.inserted"], "settings": {"foreground": C("ok", m)}},
        {"scope": ["markup.deleted", "diff.deleted"], "settings": {"foreground": C("err", m)}},
        {"scope": ["markup.changed", "diff.changed"], "settings": {"foreground": C("warn", m)}},
        {"scope": ["invalid"], "settings": {"foreground": C("err", m)}},
    ]


def semantic(m):
    t = lambda k: Sx(k, m)
    return {
        "comment": {"foreground": t("comment")},
        "keyword": {"foreground": t("keyword")},
        "string": {"foreground": t("string")},
        "number": {"foreground": t("number")},
        "regexp": {"foreground": t("escape")},
        "function": {"foreground": t("function")},
        "method": {"foreground": t("function")},
        "decorator": {"foreground": t("escape")},
        "macro": {"foreground": t("escape")},
        "class": {"foreground": t("type")},
        "type": {"foreground": t("type")},
        "interface": {"foreground": t("type")},
        "enum": {"foreground": t("type")},
        "struct": {"foreground": t("type")},
        "typeParameter": {"foreground": t("type")},
        "namespace": {"foreground": t("type")},
        "enumMember": {"foreground": t("const")},
        "parameter": {"foreground": t("param")},
        "property": {"foreground": t("param")},
        "variable": {"foreground": C("text", m)},
        "variable.readonly": {"foreground": t("const")},
        "operator": {"foreground": t("keyword")},
        "event": {"foreground": t("function")},
        "label": {"foreground": t("keyword")},
    }


def expand_hex(c):
    """把 #RGB / #RGBA 简写展开成 #RRGGBB / #RRGGBBAA，统一格式。"""
    if not isinstance(c, str) or not c.startswith("#"):
        return c
    h = c[1:]
    if len(h) in (3, 4):
        return "#" + "".join(ch * 2 for ch in h)
    return c


def build(mode, base_name, label):
    base_path = os.path.join(VS, base_name)
    colors, _ = load_theme(base_path)
    vmap = VALUE_L if mode == "l" else VALUE_D
    ovr = OVR_L if mode == "l" else OVR_D

    out = {}
    miss_value = 0
    for k, v in colors.items():
        lv = v.lower()
        if lv in vmap:
            out[k] = vmap[lv]
        else:
            out[k] = v
            miss_value += 1

    out.update(ovr)
    out.update(extras(mode))
    out = {k: expand_hex(v) for k, v in out.items()}

    # 统计「原封不动」的键：既没被值映射改写，也没被键级精修覆盖
    untouched = sorted(k for k in colors if out.get(k) == colors[k])

    theme = {
        "$schema": "vscode://schemas/color-theme",
        "name": label,
        "type": "light" if mode == "l" else "dark",
        "semanticHighlighting": True,
        "colors": dict(sorted(out.items())),
        "tokenColors": tokens(mode),
        "semanticTokenColors": semantic(mode),
    }
    return theme, len(colors), untouched


def main():
    if not VS:
        print("找不到 VS Code 内置主题目录。", file=sys.stderr)
        print("请设置环境变量 QING_VS_THEMES，指向：", file=sys.stderr)
        print(r"  <VS Code 安装目录>\resources\app\extensions\theme-defaults\themes", file=sys.stderr)
        return 2
    print("基底目录:", VS)
    os.makedirs(OUT, exist_ok=True)
    report = []

    for mode, base, fname, label in [
        ("l", "light_modern.json", "celadon-light.json", "青瓷 · 浅色"),
        ("d", "dark_modern.json", "celadon-dark.json", "青瓷 · 夜间"),
    ]:
        theme, base_n, untouched = build(mode, base, label)
        path = os.path.join(OUT, fname)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            json.dump(theme, f, ensure_ascii=False, indent=2)
            f.write("\n")

        # 校验
        keys = theme["colors"]
        bad = [k for k, v in keys.items()
               if not (isinstance(v, str) and v.startswith("#") and len(v) in (4, 5, 7, 9))]
        report.append({
            "file": fname,
            "基底键": base_n,
            "输出键": len(keys),
            "净增": len(keys) - base_n,
            "原封不动": untouched,
            "非法色值": bad,
            "tokenColors": len(theme["tokenColors"]),
            "semanticTokenColors": len(theme["semanticTokenColors"]),
            "字节": os.path.getsize(path),
        })

    for r in report:
        print(f"{r['file']:16s} 基底 {r['基底键']:3d} -> 输出 {r['输出键']:3d} "
              f"(+{r['净增']:2d})  未处理 {len(r['原封不动']):2d}  "
              f"tokens {r['tokenColors']:2d}  semantic {r['semanticTokenColors']:2d}  "
              f"{r['字节']:6d}B")
        if r["非法色值"]:
            print("   !! 非法色值:", r["非法色值"][:5])
    print("OK ->", OUT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
