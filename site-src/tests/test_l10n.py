import sys
"""Localisation tests. Run: SITE=/tmp/site python3 -I tests/test_l10n.py"""
import os, re, sys, glob, json, unittest
SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, SRC)
import l10n_extra as LX
from fs_i18n import FS
SITE = os.environ.get('SITE', '/tmp/site')
EN_TM = LX.TM['en']

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from guides_blog import BLOG_SLUGS as BLOG
from guides_tips import TIPS_SLUGS as TIPS
import postbuild_noindex as NI
from guides_market import MARKET_SLUGS as MARKET, MARKET_LANGS

class Data(unittest.TestCase):
    def test_trademark_line_in_every_language(self):
        self.assertEqual(set(LX.TM), set(FS))
        for k, v in LX.TM.items():
            self.assertEqual(v.count('Google Play'), 2, k); self.assertIn('Google LLC', v, k)
            if k != 'en': self.assertNotEqual(v, EN_TM, k)
    def test_number_formats(self):
        self.assertEqual(LX.num100k('en'), '100,000+'); self.assertEqual(LX.num100k('de'), '100.000+')
        self.assertEqual(LX.num100k('fr'), '100 000+'); self.assertEqual(LX.num100k('hi'), '1,00,000+')
        self.assertTrue(LX.num100k('ar').endswith('‎')); self.assertEqual(LX.n98('fa'), '۹۸')
    def test_percent_style(self):
        self.assertEqual(LX.norm('de', 'bis 1000% und 200 %'), 'bis 1000 % und 200 %')
        self.assertEqual(LX.norm('es', 'hasta 1000 % y 200%'), 'hasta 1000% y 200%')
        self.assertEqual(LX.norm('tr', '1000% ve %200'), '%1000 ve %200')
        self.assertEqual(LX.norm('eu', '1000% arte, %130'), '% 1000 arte, % 130')
        self.assertEqual(LX.norm('en', 'up to 1000%'), 'up to 1000%')
    def test_native_digits(self):
        self.assertEqual(LX.norm('fa', 'از 100% تا 1000% در 30 ثانیه'), 'از ۱۰۰٪ تا ۱۰۰۰٪ در ۳۰ ثانیه')
        self.assertEqual(LX.norm('fa', 'Android 14 و 8x و Android 7.0+'), 'Android 14 و 8x و Android 7.0+')
        self.assertEqual(LX.norm('bn', '30 সেকেন্ড 200%'), '৩০ সেকেন্ড ২০০%')
    def test_rich_desc(self):
        self.assertEqual(LX.rich_desc('uk', 'Короткий опис', 'Перше речення про Android 7.0 тут. Друге.'), 'Короткий опис. Перше речення про Android 7.0 тут.')
        self.assertEqual(LX.rich_desc('zh-CN', '短描述', '第一句。第二句。'), '短描述。第一句。')

@unittest.skipUnless(os.path.isdir(SITE), 'built site missing')
class Built(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pages = {p: open(p, encoding='utf-8').read() for p in glob.glob(f'{SITE}/**/index.html', recursive=True)}
    def lang(self, p):
        rel = os.path.relpath(p, SITE).split('/')
        return next((k for k in FS if k.lower() == rel[0]), 'en')
    def test_no_english_trademark_line_outside_english(self):
        for p, s in self.pages.items():
            k = self.lang(p)
            self.assertEqual(EN_TM in s, k == 'en', p)
    def test_every_guide_has_an_image_that_exists(self):
        n = 0
        for p, s in self.pages.items():
            if '/guides/' not in p: continue
            m = re.search(r'<figure class="gfig[^"]*"><img src="(/img/[^"]+)"[^>]* alt="([^"]+)"', s)
            self.assertTrue(m, p); self.assertTrue(os.path.isfile(SITE + m.group(1)), p); n += 1
        blog = sum(1 for p in self.pages if '/guides/' + BLOG[0] + '/' in p)   # languages that have the blog articles
        self.assertGreaterEqual(blog, 2)
        news = sum(1 for p in self.pages if '/guides/biggy-5-50-' in p)          # languages that have the 5.50 release article
        alt = sum(1 for p in self.pages if '/guides/' in p and ('-alternative' in p.split('/guides/')[1]))  # "alternative to" articles
        tips = sum(1 for p in self.pages if '/guides/' in p and p.split('/guides/')[1].split('/')[0] in TIPS)  # tips articles (guides_tips.py)
        self.assertEqual(tips, 74 * len(TIPS))
        market = sum(1 for p in self.pages if '/guides/' in p and p.split('/guides/')[1].split('/')[0] in MARKET)  # guides_market.py
        self.assertEqual(market, len(MARKET_LANGS) * len(MARKET))
        self.assertEqual(n, 74 * 6 + 5 + blog * len(BLOG) + news + alt + tips + market)  # + the 5 English brand guides (postbuild_brand.py) + blog + release articles
    def test_how_to_guides_are_long_and_illustrated(self):
        for p, s in self.pages.items():
            if any(f'/guides/{g}/' in p for g in ('bigger-text-than-android-maximum', 'set-up-phone-for-elderly-parents', 'phone-camera-magnifier-read-aloud')):
                art = re.search(r'<article.*?</article>', s, re.S).group(0)
                self.assertGreaterEqual(len(set(re.findall(r'<img[^>]*src="(/img/[^"]+)', art))), 4, p); self.assertGreaterEqual(art.count('<h2'), 5, p)
    def test_pictures_are_in_the_language_of_the_page(self):   # Duy, 22/12/2026: never another country's localized picture
        def own(k): return {k.lower(), 'f-' + k.lower()} | ({'en-us'} if k == 'en' else {'hk'} if k == 'zh-hk' else set())
        codes = {self.lang(p).lower() for p in self.pages}; every = set().union(*(own(c) for c in codes))
        for p, s in self.pages.items():
            k = self.lang(p).lower()
            for u in set(re.findall(r'/img/([^"\')\s?]+)', s)):
                for seg in u.lower().split('/')[:-1]:
                    if seg in every: self.assertIn(seg, own(k), (p, u))
    def test_no_language_shows_english_screenshots(self):
        for p, s in self.pages.items():
            if self.lang(p) != 'en': self.assertNotIn('/img/en-US/', s, p)
    def test_meta_description_is_full_sentence_pair(self):
        for p, s in self.pages.items():
            if '/guides/' in p: continue
            d = re.search(r'<meta name="description" content="([^"]*)"', s).group(1)
            self.assertGreaterEqual(len(d), 70, p)
    def test_language_menu_label_is_a_word(self):
        for p, s in self.pages.items():
            self.assertNotIn('aria-label="🌐"', s, p)
    def test_rtl_pages(self):
        for k in ('ar', 'he', 'fa', 'ur'):
            s = self.pages[f'{SITE}/{k}/index.html']
            self.assertIn('dir="rtl"', s); self.assertIn('+‎</dd>', s)
            g = self.pages[f'{SITE}/{k}/guides/bigger-text-than-android-maximum/index.html']
            self.assertIn(' ‹ ', g); self.assertNotIn(' › ', g)
    def test_persian_and_bengali_use_native_digits(self):
        for k, rx in (('fa', r'[0-9]+%'), ('bn', r'(?<![A-Za-z] )\b[0-9]+%')):
            for p, s in self.pages.items():
                if self.lang(p) != k: continue
                body = re.sub(r'<(script|style).*?</\1>', '', s[s.index('<main>'):s.index('</main>')], flags=re.S)
                body = re.sub(r'<div class="fspanel".*?</div>', '', body, flags=re.S)
                self.assertFalse(re.search(rx, re.sub(r'<[^>]+>', ' ', body)), (p, re.search(rx, re.sub(r'<[^>]+>', ' ', body))))
    def test_localized_404(self):
        for k in FS:
            if k == 'en': continue
            s = open(f'{SITE}/{k.lower()}/404.html', encoding='utf-8').read()
            self.assertIn('noindex', s); self.assertIn(LX.TM[k].replace("'", '&#x27;'), s)
    def test_json_ld_parses(self):
        for p, s in self.pages.items():
            for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', s, re.S): json.loads(m.group(1))
    def test_hreflang_reciprocal_count(self):
        for p, s in self.pages.items():
            brand = '/guides/bigger-text-' in p and not re.search(r'/guides/bigger-text-than', p)  # English-only brand guides: en + x-default
            slug = next((x for x in BLOG if '/guides/' + x + '/' in p), None)
            want = 75
            if slug:  # a blog article links only the languages it is translated into (+ x-default)
                want = sum(1 for q in self.pages if '/guides/' + slug + '/' in q) + 1
            if any('/guides/' + x + '/' in p for x in MARKET): want = len(MARKET_LANGS)  # no English version, so no x-default
            m = re.search(r'/([a-z-]+)/(guides/[^/]+|text-size-test)/index\.html$', p)
            tail = m and m.group(2)
            if tail and not brand: want -= sum(f'{SITE}/{l}/{tail}/index.html' in self.pages for l in NI.HIDDEN)  # hidden from Google: not in the group
            if tail and m.group(1) in NI.HIDDEN: want = 0
            self.assertEqual(len(re.findall(r'<link rel="alternate" hreflang=', s)), 2 if brand else want, p)
    def test_market_articles(self):
        for l in MARKET_LANGS:
            home = self.pages[f'{SITE}/{l.lower()}/index.html']
            for x in MARKET:
                p = f'{SITE}/{l.lower()}/guides/{x}/index.html'; s = self.pages[p]
                self.assertIn(f'/{l.lower()}/guides/{x}/', home); self.assertNotIn('hreflang="x-default"', s, p)
                self.assertEqual(len(re.findall(rf'utm_campaign%3D[A-Za-z-]+-{x}"', s)), 2, p)
                art = re.search(r'<article.*?</article>', s, re.S).group(0)
                self.assertGreaterEqual(len(set(re.findall(r'<img[^>]*src="(/img/[^"]+)', art))), 4, p)
                for u in re.findall(r'src="(/img/[^"]+)"', art): self.assertTrue(os.path.isfile(SITE + u), (p, u))
    def test_blog_article_has_photo_with_credit(self):
        n = 0
        for p, s in self.pages.items():
            slug = next((x for x in BLOG if '/guides/' + x + '/' in p), None)
            if not slug: continue
            self.assertIn(f'<img src="/img/blog/{slug}.webp"', s, p); self.assertIn('/ Unsplash</a>', s, p)
            self.assertIn(f'img/blog/{slug}.jpg', s, p); n += 1
            for f in (f'/img/blog/{slug}.webp', f'/img/blog/{slug}.jpg'): self.assertTrue(os.path.isfile(SITE + f), f)
        self.assertGreaterEqual(n, 10)

if __name__ == '__main__': unittest.main()
