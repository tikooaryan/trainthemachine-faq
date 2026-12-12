"""Build the two release versions of the Train the Machine FAQ page.

  site/faq/                  -> drop-in folder for trainthemachine.com/faq/ (zip for the developer)
  trainthemachine-faq/ (repo) -> the Vercel preview at trainthemachine-faq.vercel.app (noindex)

Both come from the same source page (faqpage/index.html), built by build.py, then
this script adds the link-preview tags, icons and per-target URLs."""
import re, shutil, subprocess, os, html

SITE = '/home/claude/site'
REPO = '/home/claude/trainthemachine-faq'
ASSETS = ['favicon.svg', 'favicon.ico', 'apple-touch-icon.png', 'og.jpg']
TITLE = 'Train the Machine FAQ'
DESC = ('Answers for parents, teachers and schools: how Train the Machine teaches Classes 6–8 how AI works '
        'by training real models in the browser, with no coding, mapped to CBSE and ICSE.')

# On trainthemachine.com the page uses the site's own icons, the same links as its other pages.
SITE_ICONS = [
    '<link rel="icon" href="/static/favicon.png" type="image/png" sizes="300x300">',
    '<link rel="icon" href="/static/js/images/website%20artifacts/train-the-machine-icon-final.svg" type="image/svg+xml">',
    '<link rel="apple-touch-icon" href="/static/favicon.png">',
]
# The Vercel preview has no /static/ folder, so it carries its own copies.
OWN_ICONS = [
    '<link rel="icon" href="favicon.svg" type="image/svg+xml">',
    '<link rel="icon" href="favicon.ico" sizes="any">',
    '<link rel="apple-touch-icon" href="apple-touch-icon.png">',
]

def head_tags(base, preview):
    t = (OWN_ICONS if preview else SITE_ICONS) + [
        '<meta property="og:site_name" content="Train the Machine">',
        f'<meta property="og:image:width" content="1200">',
        f'<meta property="og:image:height" content="630">',
        '<meta property="og:image:alt" content="Questions parents and teachers ask about AI, with a 3D chart of next-word predictions">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{TITLE}">',
        f'<meta name="twitter:description" content="{html.escape(DESC)}">',
        f'<meta name="twitter:image" content="{base}og.jpg">',
    ]
    return '\n'.join(t)

def variant(src, base, preview):
    s = src
    s = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{base}">', s)
    s = re.sub(r'<meta property="og:image" content="[^"]*">', f'<meta property="og:image" content="{base}og.jpg">', s)
    s = s.replace('<meta name="theme-color" content="#ffffff">', '<meta name="theme-color" content="#ffffff">\n' + head_tags(base, preview), 1)
    if preview:
        s = re.sub(r'<link rel="canonical" href="[^"]*">\n?', '', s)
        if 'name="robots"' not in s:
            s = s.replace('<meta name="theme-color" content="#ffffff">', '<meta name="theme-color" content="#ffffff">\n<meta name="robots" content="noindex">', 1)
    assert s.count('og.jpg') >= 2 and ('favicon.svg' in s if preview else '/static/favicon.png' in s)
    return s

NOT_FOUND = '''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><title>Page not found · Train the Machine FAQ</title>
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500&family=Work+Sans:wght@300..600&display=swap" rel="stylesheet">
<style>body{margin:0;min-height:100vh;display:grid;place-items:center;background:#fff;color:#1c1e26;font:17px/1.6 "Work Sans",system-ui,sans-serif;text-align:center;padding:24px}
h1{font:500 clamp(2rem,1.5rem + 2.5vw,3rem)/1.1 Fraunces,Georgia,serif;margin:18px 0 8px;letter-spacing:-.02em}p{color:#5b6070;margin:0 0 26px}
a.b{display:inline-block;background:#1c1e26;color:#fff;text-decoration:none;border-radius:999px;padding:12px 22px;font-weight:600}a.b:hover{background:#4c5fd6}</style></head>
<body><main><img src="/favicon.svg" width="64" height="64" alt=""><h1>This page doesn’t exist</h1><p>Even good models guess wrong sometimes.</p><a class="b" href="/">Back to the FAQ</a></main></body></html>
'''

VERCEL_JSON = '''{
  "headers": [
    {
      "source": "/(.*)",
      "headers": [
        { "key": "X-Content-Type-Options", "value": "nosniff" },
        { "key": "Referrer-Policy", "value": "strict-origin-when-cross-origin" }
      ]
    },
    {
      "source": "/media/(.*)",
      "headers": [{ "key": "Cache-Control", "value": "public, max-age=86400, stale-while-revalidate=604800" }]
    },
    {
      "source": "/(og.jpg|favicon.svg|favicon.ico|apple-touch-icon.png)",
      "headers": [{ "key": "Cache-Control", "value": "public, max-age=86400" }]
    }
  ]
}
'''

if __name__ == '__main__':
    subprocess.run(['python3', f'{SITE}/build.py'], check=True, cwd=SITE)
    base_src = open(f'{SITE}/faq/index.html').read()
    # 1) drop-in for her site
    open(f'{SITE}/faq/index.html', 'w').write(variant(base_src, 'https://trainthemachine.com/faq/', preview=False))
    os.makedirs(f'{SITE}/faq/media', exist_ok=True)
    for f in os.listdir('/home/claude/faqpage/media'): shutil.copy(f'/home/claude/faqpage/media/{f}', f'{SITE}/faq/media/{f}')
    shutil.copy(f'{SITE}/assets/og.jpg', f'{SITE}/faq/og.jpg')
    for a in ASSETS:
        if a != 'og.jpg' and os.path.exists(f'{SITE}/faq/{a}'): os.remove(f'{SITE}/faq/{a}')
    # 2) Vercel preview (repo)
    open(f'{REPO}/index.html', 'w').write(variant(base_src, 'https://trainthemachine-faq.vercel.app/', preview=True))
    os.makedirs(f'{REPO}/media', exist_ok=True)
    for f in os.listdir('/home/claude/faqpage/media'):
        if not os.path.exists(f'{REPO}/media/{f}') or os.path.getsize(f'{REPO}/media/{f}') != os.path.getsize(f'/home/claude/faqpage/media/{f}'):
            shutil.copy(f'/home/claude/faqpage/media/{f}', f'{REPO}/media/{f}')
    for a in ASSETS: shutil.copy(f'{SITE}/assets/{a}', f'{REPO}/{a}')
    open(f'{REPO}/404.html', 'w').write(NOT_FOUND)
    open(f'{REPO}/vercel.json', 'w').write(VERCEL_JSON)
    print('release built')
