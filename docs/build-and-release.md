# Building and releasing Photo Desk

All changes are made in `source/photo-desk.src.html`. `index.html`, `sw.js` and `dist/` are built from it.

1. **Edit the source.**
   - Raise `APP_VERSION` (the build number, always goes up) and `APP_NAME` (for example "3.2.0").
   - Change `<title>Photo Desk X.Y.Z</title>` to match.
   - Add an `UPDATE_LOG` entry at the top: `[build,"YYYY-MM-DD","Version X.Y.Z","what changed","X.Y.Z"]`.
2. **Build.** From the repository root run `python3 source/build.py`. It writes:
   - `index.html` and `sw.js`: the website. The service worker cache name changes with every build, which is what makes the installed apps update.
   - `dist/Photo Desk X.Y.Z.html`: the single-file program (not committed).
3. **Test** in Chrome on a desktop and on a phone-sized screen: no errors, exports work, and Help › Check for updates finds a new build.
4. **Sign the update file.** Keep `signing-key-private.jwk.json` outside this repository. Copy `source/make-update.js` next to the key and run `node make-update.js "dist/Photo Desk X.Y.Z.html" <outDir>`. It writes `Photo Desk update X.Y.Z.mprupdate`. The update keeps the internal app id "Meal Photo Renamer" so copies from before 3.0 still accept it. Never change the key pair, or older copies will refuse updates.
5. **Update** `CHANGELOG.md`, the version line in `README.md` and `docs/features.md`.
6. **Commit and push** to `main` with a message that starts with `Release X.Y.Z:`. GitHub Pages publishes the website within a minute or two, and installed apps pick it up on their next check.
7. **Create a GitHub release** named `vX.Y.Z` and attach `Photo Desk X.Y.Z.html` and `Photo Desk update X.Y.Z.mprupdate`.

## Rules

- Keep the Content Security Policy in `source/build.py`. No CDNs, analytics, cookies or third-party requests on the website. Self-host fonts and libraries, and list each one in `THIRD-PARTY-NOTICES.md` with its licence text in `licenses/`.
- If a change starts to collect, store or send any data, update the privacy notice in `README.md` first.
- Photos must never be uploaded. The open project must survive updates.
