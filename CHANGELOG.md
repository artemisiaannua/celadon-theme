# Changelog

## 1.0.0 — 2027-01-01

First public repository release (upload-ready). Four platform themes (VS Code, Obsidian, Edge, SumatraPDF), the complete palette and reproducible builds.

- **Versions unified at 1.0.0** across VS Code, Obsidian and Edge.
- **VS Code**: bundled font defaults removed (`configurationDefaults` now only sets `editor.lineHeight: 1.78`); `settings.json` template no longer sets fonts; VS Code built-in base themes vendored and SHA-256 pinned, so `vscode/build.py` is reproducible without a local VS Code install; deterministic VSIX packaging.
- **Obsidian**: manifest 1.0.0 (author `artemisiaannua`); `theme.css` rebuilt from the pinned Minimal 9.1.4 + `celadon.css`; `NOTICE.md` cleaned of local paths; docs now state explicitly that this is a **recoloured Minimal 9.1.4** (upstream theme.css kept verbatim, Celadon overlay only).
- **Edge**: manifests 1.0.0; new RSA-2048 signing keys for 1.0.0 (extension IDs changed from 0.9.x: day `ocigdobifbjabkphbjmibkbdmololhhi`, night `pjnkiinllikcfgboennkkfgfdbobfghi`); CRX3 + ZIP packages plus a self-contained `edge/release/` folder (install guide, recommended settings, packages, `SHA256SUMS.txt`); night `toolbar` changed `#24211D` → `#2E2A24` so Edge's auto-derived address-bar field becomes warm `#151310`; Edge cache files excluded from theme folders.
- **SumatraPDF 3.7 (fourth platform example)**: added `sumatrapdf/` — `Celadon Day` / `Celadon Night` theme definitions (every 3.7 field except `ErrorBackgroundColor`), switching script + `.cmd` wrappers with a PDF page-colour toggle (`-PageColors on|off`), `native-shortcuts.txt` for native palette / hotkey toggles (`CmdToggleLightDarkTheme`, `CmdSetDocumentColorsFollowTheme toggle`), and a README documenting every switching route and the `smart` trade-offs.
- **Palette**: added `palette.json` (34 entries per mode + `mapping` + `typography`) and `PALETTE.md` (complete palette reference generated from it); the repository is positioned around the palette with the four platform themes as usage examples.
- **Docs**: every example ships its own `SETTINGS.md` with recommended settings (VS Code / Obsidian / Edge / SumatraPDF); added a Credits / Acknowledgements section and per-platform source notes for the upstream bases (VS Code built-in themes, Minimal, SumatraPDF docs).
- **Repository**: added `build.py`, `verify.py`, `LICENSE`, `THIRD_PARTY_NOTICES.md`, `.gitignore`, `.gitattributes`, `README.md`, `README.en.md`; removed internal notes and legacy 0.9.x artefacts; all docs sanitized (no local paths, no private data).

## 0.9.6 — 2026-12-30

- VS Code: removed bundled font defaults — `configurationDefaults` keeps only `editor.lineHeight: 1.78`; `settings.json` template drops `fontFamily` entries and `editor.fontLigatures`.

## 0.9.5 — 2026-12-25

Commercial-review remediation across the three themes:

- VS Code: bracket colours from the palette (no default rainbow); 12 syntax classes with 8 new palette keys (`error` + 7 `syntax*`); hover/suggest/quick-input floating surfaces with shadow; YAML keys / `<kbd>` colours; lighter ANSI black; `semanticTokenColors` extended to 24; markdown body no longer dimmed; comments no longer italic; metadata (`license`, `icon`, `keywords`).
- Obsidian: token alignment section (§11) matching VS Code; UI token decoupling; colour fixes.
- Edge: tab hierarchy (active/inactive tab colours); store ZIP without `key` (historical); store assets (logo + 1280×800 mock-ups).

## 0.9.4 — 2026-12-25

- Version bump; Obsidian theme switched to no declared font families (fonts owned by Obsidian Appearance settings).

## 0.9.3 — 2026-12-22

- Typora theme removed; Obsidian theme rebuilt on Minimal 9.1.4 with Celadon typography (46rem measure, 1.9 line height, heading scale); VS Code font tweaks.

## 0.9.1 — 2026-12-10

- Initial package: VS Code, Obsidian and Edge themes from one Celadon palette.
