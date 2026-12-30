# -*- coding: utf-8 -*-
"""Checks which pages are kept out of Google on a built site.
SITE=/tmp/site python3 -I tests/test_noindex.py"""
import os, re, sys, glob
import xml.etree.ElementTree as ET
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from postbuild_noindex import HIDDEN, META, BASE
SITE = os.environ.get('SITE', '/tmp/site')
hid, shown = set(), set()
for f in glob.glob(f'{SITE}/**/index.html', recursive=True):
    s = open(f, encoding='utf-8').read()
    u = BASE + os.path.relpath(f, SITE)[:-len('index.html')]
    parts = u[len(BASE):].strip('/').split('/')
    want = parts[0] in HIDDEN and len(parts) > 1
    assert (META in s) == want, u
    assert 'name="robots" content="index, follow' in s, u
    assert f'<link rel="canonical" href="{u}">' in s, u
    (hid if want else shown).add(u)
for u in sorted(shown):
    s = open(f'{SITE}/{u[len(BASE):]}index.html', encoding='utf-8').read()
    alts = re.findall(r'<link rel="alternate" hreflang="[^"]*" href="([^"]*)"', s)
    assert not set(alts) & hid, u
    assert not alts or u in alts, u
for u in hid:
    assert 'rel="alternate" hreflang' not in open(f'{SITE}/{u[len(BASE):]}index.html', encoding='utf-8').read(), u
x = open(f'{SITE}/sitemap.xml', encoding='utf-8').read(); ET.fromstring(x)
locs = re.findall(r'<loc>([^<]*)</loc>', x)
assert len(locs) == len(set(locs)) and set(locs) == shown, (len(locs), len(shown), sorted(set(locs) ^ shown)[:5])
assert not set(re.findall(r'href="([^"]*)"', x)) - shown
print('noindex OK:', len(hid), 'hidden,', len(shown), 'in Google')
