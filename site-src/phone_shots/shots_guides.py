# -*- coding: utf-8 -*-
"""Localized phone screenshots for the 6 multilingual guides (3 short + 3 long), one set per site language.
Picture n matches store screenshot n, so the existing localized shot_alts work as captions:
 0 before/after chat, 1 BigFont font size screen, 2 eye check, 3 per-app sizes, 4 camera magnifier, 5 contacts for parents.
Strings: aso-screens-v2/_generator/i18n.json + i18n23.json (store screenshot strings) and i18n_fold_a/b.py (the rest).
python3 -I shots_guides.py > guides.json ; node gen.js guides.json <out> ; python3 -I webp.py <out> <phone-shots dir>"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import l10n_extra as LX
sys.path.insert(0, HERE)
from i18n_fold_a import T as TA
from i18n_fold_b import T as TB

GEN = '/mnt/project-files/aso-screens-v2/_generator/'
KEYS = ('before after chat m1 m2 m3 size prevtxt apply custom eye eyeq eyeline result perapp a1 a2 a3 a4 a5 a6 '
        'lbl lbl2 t1 t2 t3 t4 contacts setup names cap1 cap2 cap3 cap4 cap5 cap6').split()
S = {}
for txt in (TA, TB):
    for ln in txt.strip().split('\n'):
        f = ln.split('|'); k = f[0]; v = f[1:]
        assert len(v) == len(KEYS), (k, len(v))
        d = dict(zip(KEYS, v)); d['names'] = d['names'].split(';'); assert len(d['names']) == 6, k
        d['caps'] = [d.pop(f'cap{i}') for i in range(1, 7)]
        S[k] = d
for f in ('i18n.json', 'i18n23.json'):
    for k, v in json.load(open(GEN + f, encoding='utf-8')).items():
        assert k not in S, k
        S[k] = dict(v, caps=None)   # captions come from the site's own shot_alts
# Hong Kong has its own wording (medicine name, family words, app names, contact names), never the Taiwan pictures
S['zh-HK'] = dict(S['zh-TW'], chat='媽咪', m1='媽咪，星期日返嚟食晚飯嗎？', m2='好呀！而家睇你啲訊息好清楚！', m3='太好喇！夜晚 6 點見',
    size='字體大小', prevtxt='大字睇得更輕鬆', eye='視力檢查', eyeq='點選你能清楚閱讀的最細一行', eyeline='舒適閱讀', result='最適合你：180%',
    perapp='各應用程式字體大小', a1='訊息', a2='WhatsApp', a3='電郵', a4='新聞', a5='瀏覽器', a6='預設',
    lbl='必理痛 500毫克', lbl2='每 4 至 6 小時服 1 至 2 粒。24 小時內不可超過 8 粒。', t2='電筒', t3='定格', t4='對比',
    contacts='通訊錄', names=['陳大文', '黃美儀', '李家俊', '嫲嫲', '張偉明', '何淑貞'], setup='撳 3 下就完成')

FONT = {'zh-TW': 'tc', 'zh-HK': 'tc', 'zh-CN': 'sc', 'ja': 'jp', 'ko': 'kr', 'th': 'thai', 'ar': 'arabic', 'fa': 'arabic', 'ur': 'arabic',
        'he': 'hebrew', 'hi': 'devanagari', 'mr': 'devanagari', 'ne': 'devanagari', 'bn': 'bengali', 'gu': 'gujarati', 'pa': 'gurmukhi',
        'ta': 'tamil', 'te': 'telugu', 'kn': 'kannada', 'ml': 'malayalam', 'si': 'sinhala', 'my': 'myanmar', 'km': 'khmer', 'lo': 'lao',
        'ka': 'georgian', 'hy': 'armenian', 'am': 'ethiopic'}
FNAME = {'tc': 'TC', 'sc': 'SC', 'jp': 'JP', 'kr': 'KR'}

def folder(k):  # same as the site path: '' for English
    # Hong Kong got its own pictures on 22/12/2026; new folder name because /img/ is cached for a year
    return {'en': 'en', 'zh-HK': 'hk'}.get(k, k.lower())

def specs(k):
    s = S[k]; n = lambda x: LX.norm(k, x)
    fk = FONT.get(k); font = f"'Noto Sans {FNAME.get(fk, fk.title())}','Roboto','Noto Sans'" if fk else None
    base = dict(dir='rtl' if k in LX.RTL else 'ltr', lang=k, fontPkgs=[f'noto-sans-{fk}'] if fk else [])
    if font: base['font'] = font
    p = folder(k) + '__'
    chat = lambda size: dict(type='chat', who=s['chat'], size=size, msgs=[s['m1'], s['m2'], s['m3'], s['m1'], s['m2']][:3 if size > 20 else 3])
    pct = [n(f'{v}%') for v in (100, 140, 200, 300, 400, 500)]
    out = [
        dict(base, file=p + 'chat-a', theme='pixel', screen=chat(16)),
        dict(base, file=p + 'chat-b', theme='pixel', screen=chat(32)),
        dict(base, file=p + '0', compose=dict(imgs=[p + 'chat-a', p + 'chat-b'], labels=[s['before'], s['after']])),
        dict(base, file=p + '1', theme='app', screen=dict(type='app', app='Big Font', title=s['size'], preview=s['prevtxt'], pvSize=40,
             val=.22, chips=pct, sel=pct[3], tapApply=True, apply=s['apply'])),
        dict(base, file=p + '2', theme='app', screen=dict(type='eye', title=s['eye'], q=s['eyeq'], line=s['eyeline'], pick=4, result=n(s['result']))),
        # 9 replaced 3 on 22/12/2026: per-app sizes go from 100% to 200%
        dict(base, file=p + '9', theme='app', screen=dict(type='perapp', title=s['perapp'], hl=0, rows=[
             [s['a1'], n('200%'), '#3E7BFA'], [s['a2'], n('180%'), '#22B521'], [s['a3'], n('160%'), '#E5484D'],
             [s['a4'], n('140%'), '#F59E0B'], [s['a5'], n('120%'), '#8B5CF6'], [s['a6'], n('100%'), '#64748B']])),
        dict(base, file=p + '4', theme='app', screen=dict(type='mag', lbl=n(s['lbl']), lbl2=n(s['lbl2']), tools=[s['t1'], s['t2'], s['t3'], s['t4']])),
        dict(base, file=p + '5', theme='app', screen=dict(type='contacts', title=s['contacts'], names=s['names'], pill=n(s['setup']))),
    ]
    # 6 display size, 7 bold + high contrast text, 8 magnification: the same chat before and after, no extra strings needed
    PALE = '.msg{color:#7d838c;font-weight:400}'
    BOLD = '.msg{color:#000;font-weight:700;background:#fff;border:2px solid #000;box-shadow:none}.msg.me{background:#fff;border-color:#0B57D0}'
    ZOOM = '.cbar,.chat{transform:scale(2.05);transform-origin:%s 0}.cbar{position:relative;z-index:1}.chat{margin-top:62px}.scr::after{content:"";position:absolute;inset:44px 0 0;border:7px solid #FF8A00;border-radius:0 0 46px 46px;z-index:9}.sbar{position:relative;z-index:8;background:#fff}' % ('88%' if base['dir'] == 'rtl' else '12%')
    c = lambda size, css='': dict(base, theme='pixel', css=css, screen=chat(size))
    for i, a, b in (('6', c(16), c(16, '.cbar,.chat{zoom:1.6}')), ('7', c(21, PALE), c(21, BOLD)), ('8', c(16), c(16, ZOOM))):
        out += [dict(a, file=f'{p}{i}-a'), dict(b, file=f'{p}{i}-b'),
                dict(base, file=p + i, compose=dict(imgs=[f'{p}{i}-a', f'{p}{i}-b'], labels=[s['before'], s['after']]))]
    return out

if __name__ == '__main__':
    ks = sys.argv[1:] or list(S)
    print(json.dumps([x for k in ks for x in specs(k)], ensure_ascii=False))
