# Builds Photo Desk from source/photo-desk.src.html. Run from the repository root: python3 source/build.py
#  - index.html + sw.js : the website (GitHub Pages). Strict security policy, fonts and the HEIC converter served from this site.
#  - dist/Photo Desk X.html : the single-file program for saving and opening offline. Fonts are built in.
# The helper libraries (JSZip, ExcelJS) are placed inside both pages, so nothing is loaded from other companies.
import re, os, base64, hashlib, json
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = lambda *p: os.path.join(R, *p)
src = open(J('source', 'photo-desk.src.html'), encoding='utf-8').read()
name = re.search(r'APP_NAME="([0-9.]+)"', src).group(1)
assert f'<title>Photo Desk {name}</title>' in src, 'title must match APP_NAME'

LIBS = {'jszip@3.10.1/dist/jszip.min.js': 'jszip.min.js', 'exceljs@4.4.0/dist/exceljs.min.js': 'exceljs.min.js'}
def lib(m):
    js = open(J('source', 'vendor', LIBS[m.group(1).split('/npm/')[1]]), encoding='utf-8').read()
    js = re.sub(r'//# sourceMappingURL=\S+', '', js)
    assert '</script' not in js.lower() and '<!--' not in js
    return '<script>' + js + '</script>'
src, n = re.subn(r'<script src="(https://cdn\.jsdelivr\.net/npm/[^"]+)"[^>]*></script>', lib, src)
assert n == 2, n

FONTS = [('Inter', 400, 'inter-latin-400-normal'), ('Inter', 500, 'inter-latin-500-normal'), ('Inter', 600, 'inter-latin-600-normal'),
         ('Inter', 700, 'inter-latin-700-normal'), ('JetBrains Mono', 400, 'jetbrains-mono-latin-400-normal'),
         ('JetBrains Mono', 500, 'jetbrains-mono-latin-500-normal'), ('Tinos', 700, 'tinos-latin-700-normal')]
def fonts(inline):
    out = []
    for fam, w, f in FONTS:
        url = ('data:font/woff2;base64,' + base64.b64encode(open(J('fonts', f + '.woff2'), 'rb').read()).decode()) if inline else f'fonts/{f}.woff2'
        out.append(f'@font-face{{font-family:"{fam}";font-style:normal;font-weight:{w};font-display:swap;src:url({url}) format("woff2")}}')
    return '<style>' + ''.join(out) + '</style>'

CSP_OLD = '''<meta http-equiv="Content-Security-Policy" content="object-src 'none'; base-uri 'none'; form-action 'none'">'''
assert CSP_OLD in src
# 'unsafe-eval' is only needed by the HEIC converter (vendor/heic2any.min.js) on browsers that can't open HEIC themselves.
CSP_SITE = ("default-src 'none'; script-src 'self' 'unsafe-inline' 'unsafe-eval'; style-src 'self' 'unsafe-inline'; font-src 'self' data:; "
            "img-src 'self' data: blob:; media-src 'self' data: blob:; connect-src 'self' data: blob:; worker-src 'self' blob:; "
            "child-src 'self' blob:; frame-src 'self' blob: data:; manifest-src 'self'; base-uri 'none'; form-action 'none'; object-src 'none'")
SITE_HEAD = ('<meta name="referrer" content="no-referrer">\n<link rel="icon" href="icon.svg" type="image/svg+xml">\n<link rel="apple-touch-icon" href="icon-180.png">\n'
             '<link rel="manifest" href="manifest.webmanifest">\n<meta name="theme-color" content="#1e1e1e">\n<meta name="mobile-web-app-capable" content="yes">\n'
             '<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-title" content="Photo Desk">')
HEIC_CDN = '"https://cdn.jsdelivr.net/npm/heic2any@0.0.4/dist/heic2any.min.js"'
assert HEIC_CDN in src

site = (src.replace('<!--SITE-HEAD-->', SITE_HEAD).replace('<meta name="claude:viewport-fit-sides" content="cover">\n', '').replace('<!--FONTS-->', fonts(False))
        .replace(CSP_OLD, f'<meta http-equiv="Content-Security-Policy" content="{CSP_SITE}">').replace(HEIC_CDN, '"vendor/heic2any.min.js"'))
if not site.rstrip().endswith('</html>'): site = site.rstrip() + '\n</body>\n</html>\n'
open(J('index.html'), 'w', encoding='utf-8').write(site)

single = src.replace('<!--SITE-HEAD-->\n', '').replace('<!--FONTS-->', fonts(True))
if not single.rstrip().endswith('</html>'): single = single.rstrip() + '\n</body>\n</html>\n'
os.makedirs(J('dist'), exist_ok=True)
open(J('dist', f'Photo Desk {name}.html'), 'w', encoding='utf-8').write(single)

# Offline cache for the website. The cache name changes with every build, so the new version installs.
FILES = ['./', 'index.html', 'manifest.webmanifest', 'icon.svg', 'icon-180.png', 'icon-512.png', 'vendor/heic2any.min.js'] + [f'fonts/{f}.woff2' for _, _, f in FONTS]
h = hashlib.sha256()
for f in FILES[1:]: h.update(open(J(f), 'rb').read())
sw = open(J('source', 'sw.template.js'), encoding='utf-8').read().replace('__CACHE__', f'pd-{name}-{h.hexdigest()[:10]}').replace('__FILES__', json.dumps(FILES))
open(J('sw.js'), 'w', encoding='utf-8').write(sw)
print('built', name, len(site), len(single))
