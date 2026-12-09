# Third-party notices

Photo Desk includes the following third-party software and fonts. Each keeps its own licence. The full licence texts are in the [`licenses/`](licenses/) folder.

| Component | Version | Where | Licence |
| --- | --- | --- | --- |
| [JSZip](https://github.com/Stuk/jszip) | 3.10.1 | Built into `index.html` and the program file (zip export) | MIT (JSZip is dual-licensed MIT or GPLv3; Photo Desk uses it under MIT) |
| [ExcelJS](https://github.com/exceljs/exceljs) | 4.4.0 | Built into `index.html` and the program file (Excel export) | MIT |
| [heic2any](https://github.com/alexcorvi/heic2any) | 0.0.4 | `vendor/heic2any.min.js` (converts iPhone HEIC photos) | MIT |
| [libheif](https://github.com/strukturag/libheif), inside heic2any | as bundled by heic2any 0.0.4 | `vendor/heic2any.min.js` | LGPL-3.0 |
| [Inter](https://github.com/rsms/inter) font | from @fontsource/inter 5.1.0 | `fonts/` | SIL Open Font License 1.1 |
| [JetBrains Mono](https://github.com/JetBrains/JetBrainsMono) font | from @fontsource/jetbrains-mono 5.1.0 | `fonts/` | SIL Open Font License 1.1 |
| [Tinos](https://fonts.google.com/specimen/Tinos) font | from @fontsource/tinos 5.1.0 | `fonts/` | Apache License 2.0 |

## Notes

- **libheif (LGPL-3.0):** heic2any includes a compiled copy of libheif. It is kept as its own unchanged file, `vendor/heic2any.min.js`, which the website loads only when needed. You may replace this file with your own build of heic2any and libheif. The libheif source code is available at https://github.com/strukturag/libheif, and the licence texts are in `licenses/libheif-LGPL-3.0.txt` and `licenses/GPL-3.0.txt`.
- **Saved program file:** the single-file program does not include heic2any. If a browser can't open a HEIC photo by itself, that file loads heic2any 0.0.4 from jsDelivr, locked to an exact, fingerprinted copy (Subresource Integrity).
- The Photo Desk licence (see [LICENSE](LICENSE)) does not apply to these components.
