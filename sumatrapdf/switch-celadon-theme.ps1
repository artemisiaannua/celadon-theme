#Requires -Version 5.1
<#
.SYNOPSIS
    在 SumatraPDF 3.7 的 Celadon 日间 / 夜间 / 标准 Light 主题之间切换，并可单独开关「PDF 页面底色」。
.DESCRIPTION
    主题（界面外壳 + 画布）：
      Day     -> Theme = Celadon Day    外壳/画布 surface #F6F2E8，文字 #2B2B2B，链接 #3F6579
      Night   -> Theme = Celadon Night  外壳/画布 surface #1D1B18，文字 #DED8CC，链接 #8FAEBD
      Default -> Theme = Light          标准内置 Light
      Keep    -> 不改主题，只改页面底色开关（必须同时给 -PageColors on|off）

    PDF 页面底色开关 -PageColors on|off（DocumentColorsFollowTheme 固定为 off，走 FixedPageUI）：
      on  = 套用青瓷纸面：Day 纸面 #FAF8F1 / 文字 #2B2B2B / 选区 #5FDDE6EA；
            Night 纸面 #24211D / 文字 #DED8CC / 选区 #5F384C55。
            纸面(bg) 比画布(surface) 略亮/略暗，四周有可见边界（最大 RGB 差 9 / 7）。
      off = 保持 PDF 原始颜色：#000000 / #ffffff / 选区 #5FF5FC0C。
      Day/Night 未给 -PageColors 时，沿用当前开关状态；Default 固定为 off。

    说明：本脚本操控设置文件，所以若 SumatraPDF 正在运行会先请求优雅关闭，改完默认重新打开；
    -NoRestart 时若应用在运行则拒绝改动。
    软件内的 Settings -> Theme / Ctrl+K -> Set Theme 只换外壳、不会联动页面（联动的 smart 方案见 README）。
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [ValidateSet('Day', 'Night', 'Default', 'Keep')]
    [string]$Mode,

    [ValidateSet('on', 'off')]
    [string]$PageColors,

    [string]$SettingsPath = (Join-Path $env:LOCALAPPDATA 'SumatraPDF\SumatraPDF-settings.txt'),

    [string]$ExePath = '',

    [switch]$NoRestart
)

$ErrorActionPreference = 'Stop'

function Write-Info([string]$Message) {
    Write-Host "[Celadon] $Message"
}

$pagePresets = @{
    'Celadon Day'   = @{ Text = '#2B2B2B'; Bg = '#FAF8F1'; Sel = '#5FDDE6EA' }
    'Celadon Night' = @{ Text = '#DED8CC'; Bg = '#24211D'; Sel = '#5F384C55' }
}
$originalPage = @{ Text = '#000000'; Bg = '#ffffff'; Sel = '#5FF5FC0C' }

try {
    switch ($Mode) {
        'Day'     { $themeName = 'Celadon Day';   $modeLabel = '日间' }
        'Night'   { $themeName = 'Celadon Night'; $modeLabel = '夜间' }
        'Default' { $themeName = 'Light';         $modeLabel = '标准 Light' }
        'Keep'    { $themeName = $null;           $modeLabel = '保持当前主题' }
    }
    if ($Mode -eq 'Keep' -and -not $PageColors) {
        throw 'Keep 模式必须同时指定 -PageColors on 或 off。'
    }

    if (-not (Test-Path -LiteralPath $SettingsPath -PathType Leaf)) {
        throw "找不到设置文件：$SettingsPath"
    }
    if (-not $ExePath) {
        $cmd = Get-Command -Name 'SumatraPDF.exe' -ErrorAction SilentlyContinue
        if ($cmd) { $ExePath = $cmd.Source }
    }
    if (-not $ExePath) {
        try {
            $appPath = 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\SumatraPDF.exe'
            $v = (Get-ItemProperty -LiteralPath $appPath -ErrorAction Stop).'(default)'
            if ($v) { $ExePath = $v }
        } catch { }
    }
    if ($ExePath -and -not (Test-Path -LiteralPath $ExePath -PathType Leaf)) {
        $ExePath = $null
    }
    if ($ExePath) {
        $ver = (Get-Item -LiteralPath $ExePath).VersionInfo.FileVersion
        if ($ver -notmatch '^3\.7\.') {
            throw "本包面向 SumatraPDF 3.7；检测到 exe 版本 $ver（$ExePath）。"
        }
    }

    # 设置文件由 SumatraPDF 在退出时整体写回；运行中修改会被覆盖，所以必须先关闭。
    $running = @(Get-Process -Name 'SumatraPDF' -ErrorAction SilentlyContinue)
    $wasRunning = $running.Count -gt 0
    if ($wasRunning) {
        if ($NoRestart) {
            throw 'SumatraPDF 正在运行。请先完全退出 SumatraPDF，再重新运行本脚本（未修改设置）。'
        }
        Write-Info '检测到 SumatraPDF 正在运行，正在请求关闭……'
        foreach ($proc in $running) {
            if ($proc.MainWindowHandle -ne [IntPtr]::Zero) {
                [void]$proc.CloseMainWindow()
            }
        }
        $deadline = (Get-Date).AddSeconds(10)
        do {
            Start-Sleep -Milliseconds 200
            $running = @(Get-Process -Name 'SumatraPDF' -ErrorAction SilentlyContinue)
        } while ($running.Count -gt 0 -and (Get-Date) -lt $deadline)
        if ($running.Count -gt 0) {
            throw 'SumatraPDF 未在 10 秒内退出（可能有保存提示或后台窗口）。未修改设置；请手动退出后重试。'
        }
        Write-Info 'SumatraPDF 已关闭。'
    }

    $bytes = [System.IO.File]::ReadAllBytes($SettingsPath)
    $hasBom = ($bytes.Length -ge 3 -and $bytes[0] -eq 0xEF -and $bytes[1] -eq 0xBB -and $bytes[2] -eq 0xBF)
    $text = [System.IO.File]::ReadAllText($SettingsPath, [System.Text.Encoding]::UTF8)
    $useCrlf = $text.Contains("`r`n")
    $normalized = $text.Replace("`r`n", "`n")
    $hadFinalNewline = $normalized.EndsWith("`n")

    if ($normalized -notmatch '(?m)^\s*Name\s*=\s*Celadon Day\s*$' -or
        $normalized -notmatch '(?m)^\s*Name\s*=\s*Celadon Night\s*$') {
        throw '设置文件的 Themes 中缺少 Celadon Day / Celadon Night 定义。请先把 themes\sumatrapdf-celadon-themes.txt 的整段替换进设置文件的 Themes [...] 段。'
    }
    if ($normalized -notmatch '(?m)^FixedPageUI\s*\[\s*$') {
        throw '设置文件中找不到 FixedPageUI 配置段。'
    }
    if ($normalized -notmatch '(?m)^DocumentColorsFollowTheme\s*=\s*[^\n]*$') {
        throw '设置文件中找不到 DocumentColorsFollowTheme（3.7 设置）。请先让 SumatraPDF 3.7 打开一次设置后重试。'
    }

    $themeMatch = [regex]::Match($normalized, '(?m)^Theme\s*=\s*(.+?)\s*$')
    if (-not $themeMatch.Success) { throw '设置文件中找不到顶层 Theme = 配置行。' }
    $currentTheme = $themeMatch.Groups[1].Value

    if ($Mode -eq 'Keep') {
        if ($currentTheme -notin @('Celadon Day', 'Celadon Night')) {
            throw "当前主题是 $currentTheme（不是 Celadon Day/Night），不能只改页面底色；请用 -Mode Day 或 -Mode Night。"
        }
        $themeName = $currentTheme
        $modeLabel = if ($currentTheme -eq 'Celadon Day') { '日间' } else { '夜间' }
    }

    # 当前页面底色开关状态：FixedPageUI 为默认黑字白底 => off，否则视为 on。
    $currentPageOn = $true
    $fixedNow = [regex]::Match($normalized, '(?s)FixedPageUI\s*\[(.*?)\n\]')
    if ($fixedNow.Success) {
        $fb = $fixedNow.Groups[1].Value
        $t0 = [regex]::Match($fb, '(?im)^\s*TextColor\s*=\s*(#[0-9A-Fa-f]+)\s*$')
        $b0 = [regex]::Match($fb, '(?im)^\s*BackgroundColor\s*=\s*(#[0-9A-Fa-f]+)\s*$')
        if ($t0.Success -and $b0.Success -and $t0.Groups[1].Value.ToLower() -eq '#000000' -and $b0.Groups[1].Value.ToLower() -eq '#ffffff') {
            $currentPageOn = $false
        }
    }

    if ($themeName -eq 'Light') {
        if ($PageColors -eq 'on') {
            throw 'Default（Light）模式页面固定为原始颜色，不能同时指定 -PageColors on。'
        }
        $pageOn = $false
    }
    elseif ($PageColors) {
        $pageOn = ($PageColors -eq 'on')
    }
    else {
        $pageOn = $currentPageOn
    }

    if ($pageOn) {
        $p = $pagePresets[$themeName]
        $textColor = $p.Text; $backgroundColor = $p.Bg; $selectionColor = $p.Sel
        $pageDesc = "青瓷纸面（底 $backgroundColor / 字 $textColor / 选区 $selectionColor）"
    }
    else {
        $textColor = $originalPage.Text; $backgroundColor = $originalPage.Bg; $selectionColor = $originalPage.Sel
        $pageDesc = 'PDF 原始颜色（不改底色）'
    }

    $allLines = $normalized -split "`n"
    $lines = [System.Collections.Generic.List[string]]::new()
    $lines.AddRange([string[]]$allLines)

    $inFixed = $false
    $fixedFound = $false
    $seen = @{ TextColor = $false; BackgroundColor = $false; SelectionColor = $false }
    for ($i = 0; $i -lt $lines.Count; $i++) {
        $line = $lines[$i]
        if (-not $inFixed) {
            if ($line -match '^FixedPageUI\s*\[\s*$') { $inFixed = $true; $fixedFound = $true }
            continue
        }
        if ($line -match '^\]\s*$') { $inFixed = $false; continue }
        if ($line -match '^\s*TextColor\s*=') { $lines[$i] = "`tTextColor = $textColor"; $seen.TextColor = $true }
        elseif ($line -match '^\s*BackgroundColor\s*=') { $lines[$i] = "`tBackgroundColor = $backgroundColor"; $seen.BackgroundColor = $true }
        elseif ($line -match '^\s*SelectionColor\s*=') { $lines[$i] = "`tSelectionColor = $selectionColor"; $seen.SelectionColor = $true }
        elseif ($line -match '^\s*InvertColors\s*=') { $lines[$i] = "`tInvertColors = false" }
    }
    if (-not $fixedFound) { throw '未能进入 FixedPageUI 配置段。' }
    if ($inFixed) { throw 'FixedPageUI 配置段没有闭合，已中止（未修改设置）。' }
    foreach ($key in $seen.Keys) {
        if (-not $seen[$key]) { throw "FixedPageUI 缺少 $key 配置项，已中止（未修改设置）。" }
    }

    $newText = $lines -join "`n"
    if ($Mode -ne 'Keep') {
        $themePattern = [regex]'(?m)^Theme\s*=\s*[^\n]*$'
        $matchesFound = $themePattern.Matches($newText)
        if ($matchesFound.Count -ne 1) {
            throw "顶层 Theme = 配置行应恰好 1 行，实际找到 $($matchesFound.Count) 行，已中止（未修改设置）。"
        }
        $newText = $themePattern.Replace($newText, "Theme = $themeName", 1)
    }
    $newText = [regex]::Replace($newText, '(?m)^DocumentColorsFollowTheme\s*=\s*[^\n]*$', 'DocumentColorsFollowTheme = off', 1)

    if ($useCrlf) { $newText = $newText.Replace("`n", "`r`n") }
    if ($hadFinalNewline -and -not $newText.EndsWith("`r`n") -and -not $newText.EndsWith("`n")) {
        $newText += if ($useCrlf) { "`r`n" } else { "`n" }
    }

    $backupPath = Join-Path (Split-Path -Parent $SettingsPath) 'SumatraPDF-settings.before-celadon-switch.txt'
    Copy-Item -LiteralPath $SettingsPath -Destination $backupPath -Force

    $encoding = [System.Text.UTF8Encoding]::new($hasBom)
    $tempPath = "$SettingsPath.tmp-$([guid]::NewGuid().ToString('N'))"
    try {
        [System.IO.File]::WriteAllText($tempPath, $newText, $encoding)
        Move-Item -LiteralPath $tempPath -Destination $SettingsPath -Force
    } finally {
        if (Test-Path -LiteralPath $tempPath) { Remove-Item -LiteralPath $tempPath -Force -ErrorAction SilentlyContinue }
    }

    $check = [System.IO.File]::ReadAllText($SettingsPath, [System.Text.Encoding]::UTF8)
    $themeOk = [regex]::IsMatch($check, '(?m)^Theme\s*=\s*' + [regex]::Escape($themeName) + '\s*$')
    $followOk = [regex]::IsMatch($check, '(?m)^DocumentColorsFollowTheme\s*=\s*off\s*$')
    $fixedMatch = [regex]::Match($check, '(?s)FixedPageUI\s*\[(.*?)\r?\n\]')
    $f = $fixedMatch.Groups[1].Value
    $fixedOk = $fixedMatch.Success -and
        ($f -match ('(?im)^\s*TextColor\s*=\s*' + [regex]::Escape($textColor) + '\s*$')) -and
        ($f -match ('(?im)^\s*BackgroundColor\s*=\s*' + [regex]::Escape($backgroundColor) + '\s*$')) -and
        ($f -match ('(?im)^\s*SelectionColor\s*=\s*' + [regex]::Escape($selectionColor) + '\s*$'))
    if (-not ($themeOk -and $followOk -and $fixedOk)) {
        throw "回读校验失败；可用 $backupPath 还原。"
    }

    $pageStateText = if ($pageOn) { 'on（青瓷底色）' } else { 'off（PDF 原始颜色）' }
    Write-Info "已切换到$modeLabel：Theme = $themeName。"
    Write-Info "PDF 页面底色：$pageStateText -> $pageDesc"
    Write-Info 'DocumentColorsFollowTheme = off：Settings -> Theme / Ctrl+K Set Theme 只换外壳；整套切换请用本脚本或对应 .cmd。'
    Write-Info "设置文件：$SettingsPath"

    if ($wasRunning -and $ExePath) {
        Start-Process -FilePath $ExePath | Out-Null
        Write-Info '已重新打开 SumatraPDF。'
    }
    elseif (-not $wasRunning) {
        Write-Info 'SumatraPDF 未运行；下次打开时生效。'
    }
    exit 0
} catch {
    Write-Host "[Celadon] 失败：$($_.Exception.Message)" -ForegroundColor Red
    exit 1
}
