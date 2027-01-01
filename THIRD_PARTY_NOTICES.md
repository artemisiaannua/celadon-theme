# Third-party notices

Celadon itself is licensed under MIT (see [`LICENSE`](LICENSE)).
The following third-party material is included in this repository and remains under its own license.

## 1. VS Code built-in colour themes (`vscode/upstream/theme-defaults/`)

- Files (verbatim): `light_modern.json`, `light_plus.json`, `light_vs.json`, `dark_modern.json`, `dark_plus.json`, `dark_vs.json`, pinned by `SHA256SUMS.txt`.
- Source: Microsoft VS Code 1.151.1, extension `theme-defaults` (`resources/app/extensions/theme-defaults/themes/`).
- License: MIT — Copyright (c) 2015 - present Microsoft Corporation; full text in `vscode/upstream/theme-defaults/LICENSE.txt`.
- Use: `vscode/build.py` expands their include chain and overrides colours; the generated themes in `vscode/themes/` are derivative works distributed under the MIT license.

## 2. Minimal Theme for Obsidian 9.1.4 (`obsidian/upstream/minimal-9.1.4.theme.css`)

- File (verbatim): `obsidian/upstream/minimal-9.1.4.theme.css`, SHA-256 pinned in `obsidian/build.py`.
- Author: Steph Ango (@kepano) — homepage: <https://github.com/kepano/obsidian-minimal>.
- License: MIT — Copyright 2020-2026 Steph Ango (@kepano); full text in `obsidian/NOTICE.md`.
- Use: `obsidian/build.py` prepends the verbatim file to `obsidian/celadon.css` to produce `obsidian/theme.css`; the Celadon colour/typography changes are released under MIT as well.

## Fonts and images

- No font files are bundled or redistributed. Fonts mentioned in the documentation are suggestions; install them yourself under their respective licenses.
- `vscode/icon.png`, `assets/*` (palette preview and mock-up screenshots) and `edge/assets/*` are original artwork / mock-ups created for this project and are released under the project's MIT license.

## 3. References and acknowledgements (nothing copied or redistributed)

- **SumatraPDF 3.7** — the theme field set in `sumatrapdf/themes/sumatrapdf-celadon-themes.txt` follows the official "Customize theme colors" documentation (<https://www.sumatrapdfreader.org/docs/Customize-theme-colors>) and the built-in `Light` definition listed there; only the field structure was followed, filled with Celadon palette colours. No SumatraPDF source code or assets are included.
- **Microsoft Edge / Chromium** — the Edge example is an original static theme manifest written against the documented `theme.colors` schema; no upstream theme was recoloured.
- **Palette** — `palette.json` / `PALETTE.md` are original to the Celadon project (MIT).
