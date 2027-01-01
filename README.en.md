# Celadon 1.0.0

English | [简体中文](README.md)

A warm-paper, celadon-accent **day / night colour palette** ([`palette.json`](palette.json) · [`PALETTE.md`](PALETTE.md)), with four platform examples built from the same colours: VS Code, Obsidian, Microsoft Edge and SumatraPDF.

**Repository**: <https://github.com/artemisiaannua/celadon-theme> · **Releases**: <https://github.com/artemisiaannua/celadon-theme/releases>

![Celadon palette preview](assets/palette-preview.png)

## Four examples

| Example | Artefact | Install guide | Recommended settings |
|---|---|---|---|
| VS Code | `vscode/dist/Celadon-1.0.0.vsix` | [`vscode/README.md`](vscode/README.md) | [`vscode/SETTINGS.md`](vscode/SETTINGS.md) |
| Obsidian | `obsidian/theme.css` (recolour of Minimal 9.1.4) | [`obsidian/README.md`](obsidian/README.md) | [`obsidian/SETTINGS.md`](obsidian/SETTINGS.md) |
| Microsoft Edge | `edge/release/` (2 CRX, 2 ZIP) | [`edge/README.md`](edge/README.md) | [`edge/SETTINGS.md`](edge/SETTINGS.md) |
| SumatraPDF 3.7+ | `sumatrapdf/` (themes + switching scripts) | [`sumatrapdf/README.md`](sumatrapdf/README.md) | [`sumatrapdf/SETTINGS.md`](sumatrapdf/SETTINGS.md) |

Each example folder holds its install guide, recommended settings and source notes; prebuilt packages are also attached to [Releases](https://github.com/artemisiaannua/celadon-theme/releases).

## Preview

| Day | Night |
|---|---|
| ![day](assets/screenshot-day-1280x800.png) | ![night](assets/screenshot-night-1280x800.png) |

> Mock-ups are rendered from the Edge manifest's 22 colours; all four examples share the same palette.

## Acknowledgements

- **VS Code**: based on VS Code's built-in `Light Modern` / `Dark Modern` themes (Microsoft, MIT).
- **Obsidian**: based on **Minimal 9.1.4** (Steph Ango @kepano, MIT).
- **Edge / SumatraPDF**: written directly against the official theme formats; no other theme was recoloured.

Full attributions: [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md); this project is MIT ([`LICENSE`](LICENSE)). No font files are distributed with this repository.

## More docs

- [`PALETTE.md`](PALETTE.md): full palette reference (34 entries per mode, syntax colours, ANSI 16, branches)
- [`docs/BUILD.md`](docs/BUILD.md): rebuild from source and verify (in Chinese)
- [`docs/STRUCTURE.md`](docs/STRUCTURE.md): repository layout and naming (in Chinese)
- [`CHANGELOG.md`](CHANGELOG.md): release history
