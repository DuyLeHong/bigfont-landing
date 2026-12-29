# -*- coding: utf-8 -*-
"""Post-build step: 'About the developer: HDP Solutions Group' section on every page (Duy, 21/12/2026).
Puts the section just above <footer> of every HTML page in OUT, in the page language (texts in hdp_i18n.py),
with 3 normal (followed) links to hdpsolutions.com and the studio logo on a white chip.
Same markers as ~/Downloads/App2025/hdpdev.py, so it is safe to run again: the block between
<!-- hdp-dev:start --> and <!-- hdp-dev:end --> is replaced.
Usage: python3 postbuild_hdp.py <OUT>   (build.py calls run() at the end)"""
import sys, os, re, glob, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hdp_i18n import T, prefix

APP = 'BigFont'
SLUG = 'biggy-big-font'
LOGO = 'https://hdpsolutions.com/assets/logo.png'
LOW = {k.lower(): k for k in T}
BLOCK = re.compile(r'\n?<!-- hdp-dev:start -->.*?<!-- hdp-dev:end -->\n?', re.S)
CSS = ('<style>.hdp-dev{padding:8px 0 40px}.hdp-dev .card{max-width:860px;margin:0 auto}'
       '.hdp-dev h2{font-size:1.4em;margin:0 0 10px;text-align:start}.hdp-dev p{margin:0 0 14px;line-height:1.6;color:var(--muted)}'
       '.hdp-dev .hdp-row{display:flex;flex-wrap:wrap;gap:10px 18px;align-items:center}'
       '.hdp-dev .hdp-row a{font-weight:700;text-decoration:underline;text-underline-offset:3px}'
       '.hdp-dev .hdp-logo{display:block;background:#fff;padding:6px 10px;border-radius:10px;border:1px solid var(--line)}'
       '.hdp-dev .hdp-logo img{height:34px;width:auto}</style>')

def lang_of(rel):
    first = rel.replace('\\', '/').split('/')[0]
    return LOW.get(first, 'en')

def section(k):
    h, p, l1, l2, l3 = T[k]
    a = html.escape(APP)
    base = 'https://hdpsolutions.com/' + prefix(k)
    p = html.escape(p).replace('{app}', a).replace('{hdp}', '<strong>HDP Solutions Group</strong>')
    return (f'\n<!-- hdp-dev:start -->{CSS}<section class="hdp-dev" id="developer" aria-labelledby="hdp-dev-h"><div class="wrap"><div class="card">'
            f'<h2 id="hdp-dev-h">{html.escape(h)}</h2><p>{p}</p><div class="hdp-row">'
            f'<a class="hdp-logo" href="{base}"><img src="{LOGO}" alt="HDP Solutions Group" width="83" height="34" loading="lazy" decoding="async"></a>'
            f'<a href="{base}">{html.escape(l1)}</a><a href="{base}apps/{SLUG}/">{html.escape(l2).replace("{app}", a)}</a>'
            f'<a href="{base}#apps">{html.escape(l3)}</a></div></div></div></section><!-- hdp-dev:end -->\n')

def run(OUT):
    n = 0
    for f in sorted(glob.glob(f'{OUT}/**/*.html', recursive=True)):
        s = open(f, encoding='utf-8').read()
        i = s.find('<footer')
        if i < 0: continue  # verification files etc.
        s = BLOCK.sub('', s)
        i = s.find('<footer')
        s = s[:i].rstrip('\n') + section(lang_of(os.path.relpath(f, OUT))) + s[i:]
        open(f, 'w', encoding='utf-8').write(s)
        n += 1
    return n

if __name__ == '__main__':
    print('hdp-dev:', run(sys.argv[1]), 'pages')
