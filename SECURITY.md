# Security policy

## Supported versions

Only the latest version gets security fixes: the website at https://banabhai.github.io/PhotoDesk/ and the newest program file under [Releases](https://github.com/banabhai/PhotoDesk/releases).

## Reporting a problem

Please report security problems privately. Do not open a public issue.

1. Go to the **Security** tab of this repository.
2. Click **Report a vulnerability**.
3. Describe the problem and how to reproduce it.

You will get an answer as soon as possible. Please give reasonable time to fix the problem before you share it publicly.

## How Photo Desk protects you

- **Photos stay on your device.** Photos are opened, edited and saved inside the browser. Nothing is uploaded.
- **No outside code.** The website only loads files from its own address. Its Content Security Policy blocks scripts, styles, fonts and connections to any other site (`default-src 'none'`, `connect-src 'self' data: blob:`).
- **Built-in helpers.** JSZip and ExcelJS are placed inside the page at build time. Fonts and the HEIC converter are served from this site.
- **Signed updates.** Saved copies of the program only accept update files (`.mprupdate`) signed with the owner's private key (ECDSA P-256). Changed or damaged files are refused. The private key is never stored in this repository.
- **Website updates** come only from this site through its service worker (`sw.js`).
- **Photo details.** By default, exported photos have location, camera and date details removed.
- **No referrer.** The pages send no referrer to other sites.

The HEIC converter (`vendor/heic2any.min.js`) needs `'unsafe-eval'` in the Content Security Policy. Safari, including on iPhone, opens HEIC photos by itself, so it does not load the converter at all.
