# Photo Desk

Photo Desk is a photo editor and renamer that runs in your browser, on a computer, tablet or phone. Retouch photos, replace backgrounds, put other pictures on top as layers, add a label, give every photo a clear name built from your own name parts, and export the photos, a zip file and an Excel list. Your photos never leave your device.

**Open it here: https://banabhai.github.io/PhotoDesk/**

**Version 3.3.0.** See [CHANGELOG.md](CHANGELOG.md) for what changed in each version. The version is also shown next to the name at the top of the app.

## What it does

- **Add photos** one by one or a whole folder. iPhone HEIC photos are converted to JPG.
- **Name photos** from your own name parts (for example Project, Place, Subject, Version), each with its own list and a separator you choose, or type any name. A live preview shows the new file name. Parts set to None are left out, and duplicates get ` (2)`.
- **Retouch:** automatic background removal and replacement, centring with an even border, crop, rotate and straighten, brightness, contrast, saturation and warmth, plus tools for cleaning up: eraser, brush, rectangle, lasso, magic wand, healing and clone.
- **Layers:** put a cut-out of another picture on top of the photo, then move, size, turn, fade, flip, reorder and colour-match it.
- **New file and text:** start a blank page (the same size as the photo, or a preset or your own size) and add text with the Type tool: font, size, colour, bold, italic, outline and shadow.
- **Draw:** Paint brush, Shapes (line, arrow, rectangle, ellipse), Fill bucket and Gradient, each on its own layer. Layers snap to the middle and edges of the page and can be aligned with one click.
- **Label bar:** an optional bar with your own title, colour and texts.
- **Export:** renamed photos one by one or in a zip (folders kept), and an Excel list with thumbnails, the old and new names and a column for each name part, linked to the photos.
- **Projects:** save your work as a light `.pdproj` project file, and continue where you left off. File › Open file opens a saved project again.
- Works like a desktop photo editor: menu bar, options bar, tool strip with keyboard keys, and docked Colours, Layers and settings panels. On a phone the panels stack in one column.

## Use it on your phone or computer

- **Phone or tablet:** open https://banabhai.github.io/PhotoDesk/. On iPhone, tap Share, then **Add to Home Screen**. On Android, open the browser menu and tap **Install app** or **Add to Home screen**. After the first visit it also works without internet.
- **Computer:** open the same link in Chrome, Edge, Safari or Firefox. Chrome and Edge can also install it as an app (the install icon in the address bar).
- **Offline program file:** download `Photo Desk X.html` from [Releases](https://github.com/banabhai/PhotoDesk/releases) and open it in a browser. It is the whole program in one file.

## Updates

- **The website updates itself,** like a browser. It checks when you open it, when you come back to it and every hour. A new version installs in the background, and a notice at the top offers **Restart**. Help › **Check for updates** checks at once. Your open project, photos and settings stay on your device.
- **A saved program file** is updated with a signed update file (`Photo Desk update X.mprupdate`) from [Releases](https://github.com/banabhai/PhotoDesk/releases): choose File › Install an update. Only genuine, signed updates are accepted.

## Privacy notice

Last updated: 26 November 2026.

Photo Desk is built so that your photos and your work stay with you.

- **Your photos are never uploaded.** They are opened, edited and saved inside your browser, on your own device. Nobody else, including the owner of Photo Desk, can see them.
- **No account, no cookies, no tracking, no analytics and no advertising.**
- **Stored on your device only:** your name parts and lists, saved names, backgrounds, settings, and the work kept for "Continue where you left off". They are kept in your browser's own storage (local storage and IndexedDB) so the app works the next time. You can erase them at any time in Settings › **Erase my saved list entries, backgrounds and kept work**, or by clearing the site data in your browser.
- **Photo details:** by default, exported photos have hidden details such as location (GPS), camera and date removed. You can change this in Settings.
- **Hosting:** the website is hosted by GitHub Pages (GitHub, Inc.). Like any web host, GitHub receives your IP address and browser details when your browser downloads the app's files, and may keep them in its server logs for security. See the [GitHub Privacy Statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement). The app itself sends nothing to GitHub or anyone else after it has loaded.
- **No other companies:** fonts and helper code are served from the same site. The only exception is the saved single-file program: if your browser can't open an iPhone HEIC photo by itself, that file loads a converter from jsDelivr, which then receives your IP address. Safari, including on iPhone, never needs it, and the website never uses jsDelivr.
- **Photos of people:** if your photos show people or other personal data, you decide what to do with them. Photo Desk only processes them on your device, on your instructions.

Under the EU General Data Protection Regulation (GDPR), the owner of Photo Desk does not receive or store any personal data through the app. For questions, open an issue on this repository, or use the private **Report a vulnerability** form under the Security tab.

## Terms of use

Last updated: 26 November 2026.

1. Photo Desk is free to use for personal and commercial work. The [LICENSE](LICENSE) explains what you may and may not do with the program itself: you may use it and share unchanged copies, but you may not change it or share changed versions without written permission.
2. The photos and files you make are yours. You are responsible for having the right to edit and share the photos you use.
3. Photo Desk is provided as is, without any warranty. Keep your own copies of important photos. To the extent the law allows, the owner is not liable for any loss or damage from using it.
4. These terms are governed by Danish law, without removing any protection you have under the law of the country where you live.

## Security

See [SECURITY.md](SECURITY.md) for how Photo Desk protects you and how to report a problem privately.

## Licence

Copyright (c) 2026 banabhai. All rights reserved, except as allowed in [LICENSE](LICENSE): you may use Photo Desk and share unchanged copies, but nobody may change it or share changed versions without written permission.

Third-party code and fonts keep their own licences: JSZip (MIT), ExcelJS (MIT), heic2any (MIT, with libheif under LGPL-3.0), Inter and JetBrains Mono (SIL Open Font License 1.1) and Tinos (Apache 2.0). See [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).

## Files

| Path | What it is |
| --- | --- |
| `index.html` | The app (built file). |
| `sw.js` | Offline cache and automatic updates (built file). |
| `manifest.webmanifest`, `icon.svg`, `icon-180.png`, `icon-512.png` | Home-screen app settings and icons. |
| `fonts/`, `vendor/` | Self-hosted fonts and the HEIC converter. |
| `source/` | The source (`photo-desk.src.html`), build script, service worker template, update signer and the public key that checks update files. |
| `docs/` | The user guide, the full feature list and how to build and release. |
| `licenses/` | Licence texts of third-party components. |
