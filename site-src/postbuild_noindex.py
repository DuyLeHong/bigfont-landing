# -*- coding: utf-8 -*-
"""Post-build step: keep some article pages out of Google (Duy, 30/12/2026).
In the languages of HIDDEN every page below the home page gets <meta name="googlebot" content="noindex, follow">.
The pages stay online, linked and open to other search engines and AI assistants; home pages stay in Google.
Hidden pages also leave sitemap.xml and the hreflang groups, because both must only list pages Google may index.
To show a language in Google again: remove it from HIDDEN, build and deploy.
Usage: python3 postbuild_noindex.py <OUT>   (build.py calls run() at the end, after every step that adds pages)"""
import sys, os, re, glob

BASE = 'https://bigfont.app/'
# languages whose article texts were only sampled, not read in full (review of 29/12/2026)
HIDDEN = set('cs sk hu bg hr sr sl mk be sq lt lv et kk ky az el hy ka af sw zu am '
             'fa he ur hi bn mr ne gu pa ta te kn ml si'.split())
META = '<meta name="googlebot" content="noindex, follow">'
ROBOTS = re.compile(r'<meta name="robots" content="[^"]*">')
ALT = re.compile(r'<(?:xhtml:)?link rel="alternate" hreflang="[^"]*" href="([^"]*)" ?/?>\n?')
URL = re.compile(r'<url><loc>([^<]*)</loc>.*?</url>\n?', re.S)

def hidden(url):
    p = url[len(BASE):].strip('/').split('/') if url.startswith(BASE) else []
    return len(p) > 1 and p[0] in HIDDEN

def run(OUT):
    n = 0
    for f in sorted(glob.glob(f'{OUT}/**/*.html', recursive=True)):
        s = old = open(f, encoding='utf-8').read()
        rel = os.path.relpath(f, OUT).replace(os.sep, '/')
        if rel.endswith('/index.html') and hidden(BASE + rel[:-len('index.html')]):
            s = ALT.sub('', s)
            if META not in s:
                s, k = ROBOTS.subn(lambda m: m.group(0) + '\n' + META, s, count=1)
                assert k == 1, rel
            n += 1
        else:
            s = ALT.sub(lambda m: '' if hidden(m.group(1)) else m.group(0), s)
        if s != old: open(f, 'w', encoding='utf-8').write(s)
    p = f'{OUT}/sitemap.xml'
    s = open(p, encoding='utf-8').read()
    s = URL.sub(lambda m: '' if hidden(m.group(1)) else m.group(0), s)
    s = ALT.sub(lambda m: '' if hidden(m.group(1)) else m.group(0), s)
    open(p, 'w', encoding='utf-8').write(s)
    return n

if __name__ == '__main__':
    print('hidden from Google:', run(sys.argv[1]), 'pages')
