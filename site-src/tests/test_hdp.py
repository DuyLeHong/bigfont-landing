# -*- coding: utf-8 -*-
"""Checks the 'About the developer: HDP Solutions Group' section on a built site.
SITE=/tmp/site python3 -I tests/test_hdp.py"""
import os, re, glob, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from hdp_i18n import T, prefix
SITE = os.environ.get('SITE', '/tmp/site')
LOW = {k.lower(): k for k in T}
assert len(T) == 74, len(T)
for k, v in T.items():
    assert '{app}' in v[1] and '{hdp}' in v[1] and '{app}' in v[3], k
pages = 0
for f in glob.glob(f'{SITE}/**/*.html', recursive=True):
    s = open(f, encoding='utf-8').read()
    if '<footer' not in s: continue
    pages += 1
    rel = os.path.relpath(f, SITE)
    assert s.count('<!-- hdp-dev:start -->') == 1 and s.count('<!-- hdp-dev:end -->') == 1, rel
    blk = s[s.index('<!-- hdp-dev:start -->'):s.index('<!-- hdp-dev:end -->')]
    assert s.index('<!-- hdp-dev:end -->') < s.index('<footer'), rel
    k = LOW.get(rel.split('/')[0], 'en')
    base = 'https://hdpsolutions.com/' + prefix(k)
    hrefs = re.findall(r'<a [^>]*href="([^"]+)"', blk)
    assert hrefs == [base, base, base + 'apps/biggy-big-font/', base + '#apps'], (rel, hrefs)
    assert 'nofollow' not in blk, rel
    assert T[k][0].replace("'", '&#x27;') in blk, rel
    assert 'BigFont' in blk and 'HDP Solutions Group' in blk, rel
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        d = json.loads(m.group(1))
        for n in (d if isinstance(d, list) else d.get('@graph', [d])):
            if n.get('@type') in ('MobileApplication', 'SoftwareApplication'):
                assert n.get('publisher', {}).get('url') == 'https://hdpsolutions.com/', rel
assert pages > 1000, pages
for name in ('llms.txt', 'llms-full.txt'):
    assert 'https://hdpsolutions.com/apps/biggy-big-font/' in open(f'{SITE}/{name}', encoding='utf-8').read(), name
assert prefix('en') == '' and prefix('zh-TW') == 'zh-hant/' and prefix('zh-CN') == 'zh-hans/' and prefix('pt-PT') == 'pt-br/' and prefix('sk') == '' and prefix('fil') == 'fil/'
print('hdp section OK on', pages, 'pages')
