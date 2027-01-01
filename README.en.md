# Celadon 1.0.0

**The main product is a warm-paper, celadon-accent day / night palette** ([`palette.json`](palette.json) / [`PALETTE.md`](PALETTE.md)). The four platform themes — VS Code, Obsidian, Microsoft Edge, SumatraPDF — are **usage examples** of that single palette: every colour comes from it.

**Repository**: <https://github.com/artemisiaannua/celadon-theme> · **Releases**: <https://github.com/artemisiaannua/celadon-theme/releases>

## The palette

![Celadon palette preview](assets/palette-preview.png)

Core tokens (all 34 entries, the 12 syntax classes, ANSI 16 and branch colours are in [`PALETTE.md`](PALETTE.md); machine-readable source of truth: [`palette.json`](palette.json)):

| Token | Light | Dark | Usage |
|---|---|---|---|
| `bg` | `#FAF8F1` | `#24211D` | Canvas / page background |
| `surface` | `#F6F2E8` | `#1D1B18` | Side bars, status bar, cards |
| `surfaceAlt` | `#F3EFE7` | `#2E2A24` | Inputs, floating surfaces |
| `text` | `#2B2B2B` | `#DED8CC` | Body text |
| `textMuted` | `#67635B` | `#ADA395` | Secondary text |
| `accent` | `#496879` | `#8FAEBD` | Accent / primary buttons |
| `link` | `#3F6579` | `#8FAEBD` | Links |
| `active` | `#EDE7DB` | `#3A342C` | Hover / current item |

Contrast: body text and common foregrounds are all ≥ 4.5:1; control borders ≥ 3:1. Every colour in the examples (including `#RRGGBBAA` alpha variants) must trace back to a base colour in `palette.json`; `verify.py` enforces this.

## Four usage examples

| Example | Artefact | Format | Based on / credit | Recommended settings |
|---|---|---|---|---|
| VS Code | `vscode/dist/Celadon-1.0.0.vsix` | 440 keys (light) / 435 keys (dark); 26 `tokenColors`, 24 `semanticTokenColors`; declarative only, no scripts | Based on VS Code's built-in `Light Modern` / `Dark Modern` (Microsoft, MIT) | [`vscode/SETTINGS.md`](vscode/SETTINGS.md) |
| Obsidian | `obsidian/theme.css` (+ `manifest.json`, `NOTICE.md`) | **A recolour of Minimal 9.1.4**: Minimal's theme.css vendored verbatim (MIT, SHA-256 pinned) + Celadon overlay `celadon.css` (colours and reading typography only); follows Obsidian light / dark | Minimal 9.1.4 (Steph Ango @kepano, MIT) | [`obsidian/SETTINGS.md`](obsidian/SETTINGS.md) |
| Microsoft Edge | `edge/release/` (2 CRX, 2 ZIP, `README.md`) | Two static themes (22 colours each, no images / scripts / permissions) | Original Edge / Chromium static theme manifest (no upstream theme recoloured) | [`edge/SETTINGS.md`](edge/SETTINGS.md) |
| SumatraPDF 3.7+ | `sumatrapdf/` (theme definitions + switching script + `.cmd` wrappers + `native-shortcuts.txt` + `README.md`) | Two themes `Celadon Day` / `Celadon Night` (18 fields of the 3.7 schema); PDF page colours on/off (original colours by default); optional script-based full switching | Theme fields follow the SumatraPDF 3.7 docs and the built-in `Light` definition | [`sumatrapdf/SETTINGS.md`](sumatrapdf/SETTINGS.md) |

The themes themselves are pure configuration (no font files, no network). The `.ps1` / `.cmd` files in `sumatrapdf/` are optional settings-switching helpers — they do not run as part of the theme. Every example ships a `SETTINGS.md` with recommended settings.

## Quick start

### VS Code

1. `code --install-extension vscode/dist/Celadon-1.0.0.vsix --force` (or Extensions → … → Install from VSIX…)
2. Settings → Themes → Color Theme → `青瓷 · 浅色` (light) / `青瓷 · 夜间` (dark).

Only `editor.lineHeight: 1.78` is contributed as a default; no fonts are forced. `vscode/settings.json` is an optional reading-oriented template (minimap / breadcrumbs off, etc.). See [`vscode/SETTINGS.md`](vscode/SETTINGS.md) for recommended settings.

### Obsidian

1. Copy `obsidian/manifest.json`, `obsidian/theme.css` and `obsidian/NOTICE.md` into `<vault>/.obsidian/themes/Celadon/` (the folder name must be `Celadon`).
2. Settings → Appearance → Themes → `Celadon` (follows Obsidian's light / dark mode).

Fonts are chosen in Settings → Appearance → Font (suggested: Interface / Text `Noto Sans SC`, Monospace `JetBrains Mono NL`). Requires Obsidian 1.14.0 or newer. See [`obsidian/SETTINGS.md`](obsidian/SETTINGS.md).

> **Note: this is a recoloured Minimal 9.1.4, not a theme written from scratch.** `obsidian/upstream/minimal-9.1.4.theme.css` is a verbatim copy of Minimal 9.1.4 (MIT, Steph Ango, SHA-256 pinned, never edited); `build.py` only appends `celadon.css` on top of it — overriding the Celadon palette (§2–§6, §11 token alignment) and restructuring the reading-area typography (§10). **Minimal's app shell, component shapes and behaviour stay exactly as upstream.** `theme.css` is literally "Minimal verbatim + Celadon overlay"; to change colours or typography edit `celadon.css` and rerun `build.py`.

### Microsoft Edge

Packages and instructions live in [`edge/release/`](edge/release/):

- **Recommended**: unzip `Celadon-Day-1.0.0.zip` (or Night) into an empty folder → `edge://extensions` → Developer mode → Load unpacked → select the folder.
- Or drag `Celadon-Day-1.0.0.crx` into `edge://extensions` (use the ZIP route if Edge blocks it).
- After installing, go through [`edge/SETTINGS.md`](edge/SETTINGS.md): most importantly, New tab gear → Page settings → Background → turn off "Image of the day" (Edge may reset this toggle when a theme is installed or switched, so check again after installing); set Overall appearance to Light for the day theme and Dark for the night theme.

### SumatraPDF (3.7+)

Put the `Themes [...]` block from `sumatrapdf/themes/sumatrapdf-celadon-themes.txt` into `SumatraPDF-settings.txt` (Settings → Open Advanced Settings File…), then pick `Celadon Day` / `Celadon Night` in Settings → Theme. By default `DocumentColorsFollowTheme = off`, so PDF pages keep their original colours; for full switching (chrome + optional paper tones) use the `.cmd` wrappers / `switch-celadon-theme.ps1` (`-PageColors on|off`), or the native palette entries / hotkeys from `native-shortcuts.txt`. See [`sumatrapdf/README.md`](sumatrapdf/README.md) and [`sumatrapdf/SETTINGS.md`](sumatrapdf/SETTINGS.md).

## Preview

| Day | Night |
|---|---|
| ![day](edge/assets/screenshot-day-1280x800.png) | ![night](edge/assets/screenshot-night-1280x800.png) |

> Mock-ups are rendered from the Edge manifest's 22 colours; all four examples share the same palette.

## Credits & acknowledgements

- **VS Code example**: based on VS Code's built-in `Light Modern` / `Dark Modern` colour themes (Microsoft, MIT); the six upstream files are kept verbatim in `vscode/upstream/theme-defaults/` with `LICENSE.txt` and `SHA256SUMS.txt`, and overridden with the Celadon palette.
- **Obsidian example**: based on **Minimal 9.1.4** (Steph Ango / @kepano, MIT, <https://github.com/kepano/obsidian-minimal>); the upstream `theme.css` is kept verbatim in `obsidian/upstream/` (SHA-256 pinned) and Celadon only adds the `celadon.css` overlay; full license text in `obsidian/NOTICE.md`.
- **Edge example**: written directly as a native Microsoft Edge / Chromium static theme manifest (`theme.colors`, 22 keys); no other theme was recoloured; field meanings follow the Edge / Chromium theme documentation.
- **SumatraPDF example**: theme field format follows the SumatraPDF 3.7 documentation "Customize theme colors" (<https://www.sumatrapdfreader.org/docs/Customize-theme-colors>) and the built-in `Light` definition listed there; only the field structure is reused, filled with Celadon palette colours.
- **The palette itself** (`palette.json` / `PALETTE.md`) is original to this project, MIT.

Full licenses and attributions: [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).

## Repository layout

```
.
├── README.md / README.en.md
├── CHANGELOG.md
├── LICENSE                  MIT
├── THIRD_PARTY_NOTICES.md   upstream MIT attributions & credits (VS Code built-in themes / Minimal / SumatraPDF docs)
├── PALETTE.md               full palette reference (values follow palette.json)
├── palette.json             palette source of truth: light / dark, mapping, typography
├── build.py                 rebuild every artefact
├── verify.py                full repository checks (version, palette, artefacts, hygiene)
├── .gitignore / .gitattributes
├── assets/palette-preview.png  palette preview (1600×1000)
├── vscode/                  VS Code example
│   ├── SETTINGS.md / README.md / package.json / settings.json / LICENSE / icon.png
│   ├── build.py             theme generator (vendored, SHA-256 pinned base)
│   ├── build_vsix.py        deterministic VSIX packager
│   ├── upstream/theme-defaults/   VS Code built-in themes (MIT verbatim + SHA256SUMS.txt + LICENSE.txt)
│   ├── themes/celadon-{light,dark}.json
│   └── dist/Celadon-1.0.0.vsix
├── obsidian/                Obsidian example (recolour of Minimal 9.1.4)
│   ├── SETTINGS.md / README.md / manifest.json / celadon.css / theme.css / build.py / NOTICE.md
│   └── upstream/minimal-9.1.4.theme.css   Minimal 9.1.4 verbatim (MIT, SHA-256 pinned)
├── edge/                    Microsoft Edge example
│   ├── light/manifest.json / night/manifest.json
│   ├── dist/Celadon-{Day,Night}-1.0.0.{crx,zip}
│   ├── release/              self-contained install folder (README, SETTINGS, 4 packages, SHA256SUMS.txt)
│   ├── assets/               logo and 1280×800 mock-ups
│   ├── build.py              ZIP + CRX3 (optional private key) + release sync
│   └── SETTINGS.md / README.md / open-install.cmd / switch-theme.cmd
└── sumatrapdf/              SumatraPDF 3.7+ example
    ├── README.md / SETTINGS.md
    ├── themes/sumatrapdf-celadon-themes.txt
    ├── switch-celadon-theme.ps1
    ├── celadon-*.cmd         day / night / default and page-colours on/off
    └── native-shortcuts.txt  LastLight/DarkTheme + custom Shortcuts
```

## Rebuilding from source

Requires Python 3.8+; standard library only (no third-party packages).

```powershell
python build.py     # rebuild every artefact
python verify.py    # run all checks (exit code 0 = everything passes)
```

- `vscode/build.py` reads `vscode/upstream/theme-defaults/` (six VS Code built-in theme files pinned by `SHA256SUMS.txt`), expands their include chain and overrides colours → `vscode/themes/*.json`. **No VS Code installation is needed** — identical output on any machine.
- `vscode/build_vsix.py` writes a deterministic VSIX (fixed timestamps and entry order) → `vscode/dist/Celadon-<version>.vsix`.
- `obsidian/build.py` verifies the Minimal 9.1.4 SHA-256, then concatenates the verbatim upstream + `celadon.css` → `obsidian/theme.css`.
- `edge/build.py` validates both manifests (version, 22 colours, all colours inside `palette.json`) → writes `edge/dist/*.zip` (fixed timestamp) → syncs `edge/release/` (README, SETTINGS, the four packages, `SHA256SUMS.txt`).
- `sumatrapdf/` holds SumatraPDF 3.7 static settings fragments and switching scripts (no build step); `verify.py` checks theme fields, palette membership and script / CMD encodings.

### Edge CRX signing

- The manifest `key` is a public key (pins the extension ID); the signing private key is **not** in this repository.
- With keys: `python edge/build.py --key-dir <folder with light.pem / night.pem>` (or the `CELADON_EDGE_KEYS` environment variable) re-signs the CRX files and verifies them.
- Without keys: the ZIPs and `release/` still rebuild completely, and the already-signed CRX files in `dist/` are verified byte-for-byte and kept.

## Version

See [`CHANGELOG.md`](CHANGELOG.md): current **1.0.0** (0.9.6 removed VS Code font defaults; 0.9.5 was the commercial-grade review remediation; 0.9.1–0.9.4 were early iterations).

## License

- This project: MIT, see [`LICENSE`](LICENSE).
- Third party: the Obsidian theme is based on Minimal 9.1.4 (MIT, Steph Ango) — see `obsidian/NOTICE.md`; the VS Code theme is based on VS Code's built-in colour themes (MIT, Microsoft) — see `vscode/upstream/theme-defaults/LICENSE.txt` and [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md); SumatraPDF field format follows its official documentation (no code copied).
- No font files are distributed with this repository; fonts mentioned in the docs should be installed by the user under their own licenses.
