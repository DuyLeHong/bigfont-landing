"""Unit tests for the website text-size feature. Run: SITE=/tmp/site python3 -I -m unittest tests/test_fs_build.py"""
import os, re, sys, glob, unittest
SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, SRC)
from fs_i18n import FS
from fsweb import scale_css, fs_widget
SITE = os.environ.get('SITE', '/tmp/site')
LANGS = ['en','zh-TW','pt-BR','th','ar','es','vi','ko','ja','ru','id','ms','he','hi','tr','it','uk','sr','kk','ky','mn','ka','gl','is','rm','zu','ur','mr','ne','gu','pa','ta','te','kn','ml','si','my','km','lo','fr','de','nl','pl','pt-PT','sv','da','no','fi','ca','cs','sk','hu','ro','hr','sl','bg','be','mk','el','lt','lv','zh-CN','fa','af','sw','fil','et','sq','az','eu','hy','bn','am','zh-HK']

class I18n(unittest.TestCase):
    def test_every_site_language_translated(self):
        self.assertEqual(len(LANGS), 74)
        self.assertEqual(set(FS), set(LANGS))
    def test_four_non_empty_distinct_strings(self):
        for k, t in FS.items():
            self.assertEqual(set(t), {'label','smaller','larger','reset'}, k)
            for v in t.values(): self.assertTrue(v.strip(), k)
            self.assertNotEqual(t['smaller'], t['larger'], k)
    def test_not_left_in_english(self):
        for k, t in FS.items():
            if k != 'en': self.assertNotEqual(t['label'], FS['en']['label'], k)

class Css(unittest.TestCase):
    def test_px_and_clamp_scaled(self):
        out = scale_css('a{font-size:18px}b{font-size:clamp(36px,6vw,64px)}body{font:18px/1.6 sans-serif}')
        self.assertIn('font-size:calc(18px*var(--fs,1))', out)
        self.assertIn('font-size:calc(clamp(36px,6vw,64px)*var(--fs,1))', out)
        self.assertIn('font:calc(18px*var(--fs,1))/1.6 sans-serif', out)
    def test_no_unscaled_font_size_in_site_css(self):
        css = open(os.path.join(SRC, 'style.css')).read()
        out = scale_css(css).split('.tools{')[0]
        self.assertFalse(re.search(r'font-size:\d+px', out))
        self.assertFalse(re.search(r'font-size:clamp', out))
        self.assertEqual(out.count('var(--fs,1)'), len(re.findall(r'font(?:-size)?:(?:\d|clamp)', css)))

class Widget(unittest.TestCase):
    def test_escaped_and_complete(self):
        h = fs_widget({'label':'A<b>','smaller':'s','larger':'l','reset':'r'})
        self.assertIn('A&lt;b&gt;', h)
        for x in ('data-fs="-1"','data-fs="1"','data-fs="0"','type="range"','min="80"','max="200"'): self.assertIn(x, h)

@unittest.skipUnless(os.path.isdir(SITE), 'built site missing')
class BuiltSite(unittest.TestCase):
    def test_fs_js_shipped(self):
        self.assertTrue(os.path.isfile(f'{SITE}/fs.js'))
    def test_every_html_page_has_widget_in_own_language(self):
        pages = glob.glob(f'{SITE}/**/index.html', recursive=True)
        self.assertGreaterEqual(len(pages), 74 * 7)
        for p in pages:
            s = open(p, encoding='utf-8').read()
            self.assertEqual(s.count('class="fsmenu"'), 1, p)
            self.assertIn('src="/fs.js"', s, p)
            self.assertLess(s.index('localStorage.getItem("bf-fs")'), s.index('<style>'), p)
            lang = re.search(r'<html lang="([^"]+)"', s).group(1)
            k = next((k for k in FS if p.startswith(f'{SITE}/{k.lower()}/') or p.startswith(f'{SITE}/{k}/')), 'en')
            self.assertIn(f'aria-label="{FS[k]["larger"]}"', s.replace('&#x27;',"'"), (p, lang))
    def test_llms_mentions_text_size(self):
        self.assertIn('text size control', open(f'{SITE}/llms.txt').read())

if __name__ == '__main__': unittest.main()
