"""Builds a GitHub Pages preview of the site: a copy of site/ in _site/, for
https://ramithransika-srilanka.github.io/Polysocial-mobile/.

The site links from the domain root (/assets/..., /creators.html, /), which is right
on polysocial.cc but not under the /Polysocial-mobile/ folder Pages serves this repo
from. This copy prefixes those links with the folder. site/ itself is not changed,
and nothing here touches the Netlify deploy.

    python3 scripts/build_pages_preview.py [out_dir] [base]
"""
import os, re, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'site')
OUT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(ROOT, '_site')
BASE = (sys.argv[2] if len(sys.argv) > 2 else '/Polysocial-mobile').rstrip('/')

shutil.rmtree(OUT, ignore_errors=True)
shutil.copytree(SRC, OUT)
open(os.path.join(OUT, '.nojekyll'), 'w').close()   # serve files as they are, no Jekyll

# Everything at the top of site/ (pages, folders, icons): only links to these are rewritten.
top = set(os.listdir(SRC)) | {n[:-5] for n in os.listdir(SRC) if n.endswith('.html')}   # /pricing as well as /pricing.html
names = sorted((re.escape(n) for n in top), key=len, reverse=True)
# A root link starts after a quote, backtick, "(", "=" or whitespace (srcset lists), then
# /name, ending at a separator. "//host" (protocol-relative) never matches: a name follows "/".
LINK = re.compile(r'''(?<=["'`(=\s])/(%s)(?=[/"'`)?#\s,]|$)''' % '|'.join(names))
HOME = re.compile(r'''(?<=href=["'])/(?=["'#?])''')   # href="/" (the home page)

TEXT = ('.html', '.css', '.js', '.mjs', '.json', '.webmanifest', '.svg', '.xml', '.txt')
changed = 0
for d, _, files in os.walk(OUT):
    for f in files:
        if not f.endswith(TEXT):
            continue
        p = os.path.join(d, f)
        try:
            s = open(p, encoding='utf-8').read()
        except UnicodeDecodeError:
            continue
        t = HOME.sub(BASE + '/', LINK.sub(lambda m: BASE + m.group(0), s))
        if t != s:
            open(p, 'w', encoding='utf-8').write(t)
            changed += 1
print(f'Preview in {OUT}: {changed} files rewritten for {BASE}/')
