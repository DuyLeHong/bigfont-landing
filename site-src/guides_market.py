# -*- coding: utf-8 -*-
# Articles for the markets we want BigFont to rank in on Google Play (Duy, 28/12/2026): Egypt and the Arab countries,
# Brazil, Taiwan and Hong Kong. They are written for the phrases people type there ("تكبير الخط في الهاتف",
# "letra grande para celular", "aumentar letra do celular", "字體放大"), so they exist only in these languages and
# there is no English version (no x-default link). Texts: gmarket_<lang>.py, gm('<lang>', art1..art4), same line format
# as guides_long.py. Wording is free per language, but the number of headings must match because of MARKET_FIGS.
# Menu names checked 28/12/2026 on the support pages of Samsung (AE, BR, TW, HK), Motorola (BR, AR), Huawei (SA),
# Claro (Xiaomi, BR) and Google (zh-Hant).
import glob, os
MARKET_SLUGS = ['increase-phone-font-size-samsung-xiaomi-oppo', 'big-font-app-for-android-free',
                'make-facebook-text-bigger-android', 'make-app-icons-and-text-bigger-android']
MARKET_ICONS = ['📱', '🔎', '👍', '🔲']
MARKET_LANGS = ['ar', 'pt-BR', 'zh-TW', 'zh-HK']
MARKET_PUB = '2026-12-28'
MARKET_PHOTOS = [
    ('Jonas Leupe', 'https://unsplash.com/photos/person-holding-black-android-smartphone-wK-elt11pF0'),
    ('Vitaly Gariev', 'https://unsplash.com/photos/elderly-woman-smiling-while-looking-at-smartphone-cHbyGVOQspk'),
    ('Emmanuel Ikwuegbu', 'https://unsplash.com/photos/man-in-white-crew-neck-t-shirt-holding-smartphone-81fRHbVliQI'),
    ('dlxmedia.hu', 'https://unsplash.com/photos/a-smartphone-displays-social-media-app-icons-ZMlcuVf2URA'),
]
# heading number (1-based) -> pictures: 'n<i>' real screenshot, 'p<i>' drawn phone screen (10-12: phone_shots/shots_market.py)
MARKET_FIGS = [{2: ['p10', 'p11'], 6: ['n2', 'n3'], 7: ['p2']}, {2: ['n1', 'n2'], 3: ['n3'], 4: ['p9'], 5: ['n4', 'p4'], 6: ['p5']},
               {1: ['p0'], 2: ['p11'], 3: ['n1', 'n3'], 4: ['p9'], 6: ['n5']}, {1: ['p6'], 2: ['p12'], 5: ['n1', 'n2']}]
GMARKET = {}

def load(parse, first):
    def gm(key, *arts):
        assert key in MARKET_LANGS and len(arts) == len(MARKET_SLUGS), key
        res = []
        for n, a in enumerate(arts):
            els = parse(key, first + n, a); get = lambda k: [v for kd, v in els if kd == k]
            assert ''.join(kd for kd, _ in els[:3]) == 'TDA' and len(get('S')) == 4 and len(get('Q')) == 4, (key, n)
            assert len(get('H')) == (8 if n == 0 else 7), (key, n, len(get('H')))
            res.append(dict(els=els, title=get('T')[0], desc=get('D')[0], answer=get('A')[0], steps=get('S'), faq=get('Q')))
        GMARKET[key] = res
    here = os.path.dirname(os.path.abspath(__file__))
    for f in sorted(glob.glob(os.path.join(here, 'gmarket_*.py'))):
        exec(compile(open(f, encoding='utf-8').read(), f, 'exec'), {'gm': gm})
    assert set(GMARKET) == set(MARKET_LANGS)
    return GMARKET
