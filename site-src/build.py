import sys, os, json, html, shutil
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from content import C
from content10 import D
from ai import A
C.update(D)
from rest_conv import NEW, NEWA
C.update(NEW); A.update(NEWA)
# ---- store titles (Play listing, renamed from Biggy to BigFont on 29/12/2026): one source for every language ----
from rest_conv import M as _M
TIT = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'store_titles.json'), encoding='utf-8'))
_LOC = {'en':'en-US','zh-TW':'zh-TW','pt-BR':'pt-BR','th':'th','ar':'ar','es':'es-ES','vi':'vi','ko':'ko-KR','ja':'ja-JP','ru':'ru-RU',
        'id':'id','ms':'ms','he':'iw-IL','hi':'hi-IN','tr':'tr-TR','it':'it-IT','zh-HK':'zh-HK'}
OLDNAME = 'Big Font'   # the other spelling, kept in the answer block; the names used before (Big Font, Biggy) stay only in alternateName + llms.txt
for k, c in C.items():
    c['app'] = TIT[_LOC[k] if k in _LOC else _M[k][0]]
    c['title'] = f"{c['app']} | {c['h1']}"
    ab = A[k]['about']
    if OLDNAME not in ab[:90]:
        i = ab.find('(', 0, 40); j = ab.find('（', 0, 40)
        if i >= 0: ab = ab[:i+1] + OLDNAME + ', ' + ab[i+1:]
        elif j >= 0: ab = ab[:j+1] + OLDNAME + '，' + ab[j+1:]
        A[k]['about'] = ab
# ---- per-language home page overrides (h1, desc, kw, lead...: any key of C[lang]); each review thread adds its own languages ----
try:
    from home_over import HOME
except ImportError:
    HOME = {}
for k, o in HOME.items():
    C[k].update(o); C[k]['title'] = f"{C[k]['app']} | {C[k]['h1']}"
from social import S as SOC
from guides import G, SLUGS, ICONS
from guides_long import GL, LSLUGS, LICONS
import guides_blog as BL
import guides_news as NW
from guides_long import NEWS_FIRST as NF, ALT_FIRST as AF, TIPS_FIRST as TF, MARKET_FIRST as MF
import guides_tips as TP
import guides_market as MK
import guides_alt as AL
from guides_more import MORE, PICK, FIGS as SFIGS, LFIGS
from fs_i18n import FS
from fsweb import scale_css, fs_widget, FS_HEAD
import l10n_extra as LX
# Tutorial video with the name BigFont (CodeFresherVN channel, 77 s, 29/12/2026) with captions in 24 languages + English
VID='_zIh3Mpsuxo'; VID_DATE='2026-12-29T00:00:00+07:00'; VID_DUR='PT1M17S'
CC={'vi':'vi','es':'es','pt-BR':'pt-BR','pt-PT':'pt-BR','fr':'fr','de':'de','it':'it','id':'id','ru':'ru','uk':'uk','tr':'tr','ar':'ar','hi':'hi','th':'th','ja':'ja','ko':'ko',
    'zh-TW':'zh-TW','zh-HK':'zh-TW','zh-CN':'zh-Hans','pl':'pl','nl':'nl','ms':'ms','fil':'fil','bn':'bn','fa':'fa','he':'iw'}
def vsrc(k,c):  # embed URL: player UI in the page language, captions on when that language has a track
    cc = f'&amp;cc_load_policy=1&amp;cc_lang_pref={CC[k]}' if k in CC else ''
    return f'https://www.youtube-nocookie.com/embed/{VID}?rel=0&amp;hl={c["hl"]}{cc}'
def vld(name,desc,lang):
    return {"@context":"https://schema.org","@type":"VideoObject","name":name,"description":desc,"thumbnailUrl":[f"https://i.ytimg.com/vi/{VID}/maxresdefault.jpg",f"https://i.ytimg.com/vi/{VID}/hqdefault.jpg"],"uploadDate":VID_DATE,"duration":VID_DUR,"inLanguage":"en","embedUrl":f"https://www.youtube.com/embed/{VID}","contentUrl":f"https://www.youtube.com/watch?v={VID}"}
import re
import datetime
HDP_ORG = {"@type":"Organization","name":"HDP Solutions Group","url":"https://hdpsolutions.com/"}  # app studio that makes BigFont (Duy, 21/12/2026)
APPVER = '5.55'   # version live on Google Play since 30/12/2026: update when a new one is released
TODAY = os.environ.get('BUILD_DATE') or datetime.date.today().isoformat()
RX = re.compile(r'4\s*[.,٫]\s*4|৪\.৪|४\.४|۴٫۴|٤[.,٫]٤|３\.６|\b3[.,\u00a0\u202f ]?6\d\d')
def unrate(k, s):
    m = RX.search(s)
    if not m: return s
    if k == 'th':
        i = s.rfind(' ได้คะแนน'); i = i if i >= 0 else s.rfind(' คะแนน')
        return s[:i] + ' ' + SOC[k][2]
    i = max(s.rfind(ch, 0, m.start()) for ch in '.。!?؟।։።۔។။')
    joiner = '' if k in ('zh-TW','zh-HK','zh-CN','ja') else ' '
    out = (s[:i+1] + joiner + SOC[k][2]) if i >= 0 else SOC[k][2]
    assert not RX.search(out), (k, out)
    return out
# BigFont 5.50 sets 50%-500% (older versions went to 1000%): keep the guides true for the version people install
_K = re.compile(r'(?<!\d)1000(?!\d)|(?<!\d)১০০০(?!\d)|(?<!\d)۱۰۰۰(?!\d)|(?<!\d)١٠٠٠(?!\d)|(?<!\d)१०००(?!\d)')
_K5 = {'1':'500','১':'৫০০','۱':'۵۰۰','١':'٥٠٠','१':'५००'}
def cap500(v):
    if isinstance(v, str): return _K.sub(lambda m: _K5[m.group()[0]], v)
    if isinstance(v, dict): return {a: cap500(b) for a, b in v.items()}
    if isinstance(v, (list, tuple)): return type(v)(cap500(b) for b in v)
    return v
for k in list(G): G[k] = cap500(G[k])
for k in list(GL): GL[k] = cap500(GL[k])
for k in list(C): C[k] = cap500(C[k])   # home pages, FAQ, JSON-LD and llms too (store texts still said 1000%)
for k in list(A): A[k] = cap500(A[k])
# the camera magnifier zooms up to 10x (5.55, MagnifierActivity); store-listing texts still said 8x
_Z8 = re.compile(r'(?<![\d.,%])8(?=\s?[x×х](?![a-zа-я]))')
def zoom10(v):
    if isinstance(v, str): return _Z8.sub('10', v)
    if isinstance(v, dict): return {a: zoom10(b) for a, b in v.items()}
    if isinstance(v, (list, tuple)): return type(v)(zoom10(b) for b in v)
    return v
for k in list(C): C[k] = zoom10(C[k])
for k in list(A): A[k] = zoom10(A[k])
for k, s_ in PICK.items():   # step 'choose a size' in three articles; the old text told people to type a percentage
    a_ = G[k]['arts'][0]; a_['steps'] = [(t, s_ if i == 2 else p) for i, (t, p) in enumerate(a_['steps'])]
    for n_, j in ((0, 2), (6, 1)):
        if len(GL.get(k, [])) > n_:
            a_ = GL[k][n_]; a_['steps'] = [(t, s_ if i == j else p) for i, (t, p) in enumerate(a_['steps'])]; m_ = iter(a_['steps'])
            a_['els'] = [(kd, next(m_)) if kd == 'S' else (kd, v) for kd, v in a_['els']]
ICONS = cap500(ICONS); LICONS = cap500(LICONS)
for k in C:
    A[k]['about'] = unrate(k, A[k]['about'])
    A[k]['faq_extra'] = [(q, unrate(k, x)) for q, x in A[k]['faq_extra']]
    C[k]['faq'] = [(q, unrate(k, x)) for q, x in C[k]['faq']]
    if 'imgs' not in C[k]: C[k]['imgs'] = None
# ---- localisation pass: meta description, language label, % style, native digits ----
for k in C:
    if k in NEW and k != 'zh-HK' and len(C[k]['desc']) < 100 and 'desc' not in HOME.get(k, {}):
        C[k]['desc'] = LX.rich_desc(k, C[k]['desc'], A[k]['about'])
    if C[k]['lang_label'] == '🌐': C[k]['lang_label'] = LX.LANGW[k]
    C[k] = LX.norm_tree(k, C[k]); A[k] = LX.norm_tree(k, A[k]); G[k] = LX.norm_tree(k, G[k])
    if k in GL: GL[k] = LX.norm_tree(k, GL[k])
    if k in MORE: MORE[k] = LX.norm_tree(k, MORE[k])
    SOC[k] = LX.norm_tree(k, SOC[k])
    C[k]['sep'] = '‹' if C[k]['dir'] == 'rtl' else '›'
BASE = sys.argv[1].rstrip('/') + '/'
OUT = sys.argv[2]
PKG = 'com.hdpsolutions.bigfont'
IDXKEY = '7c1f3b9e5a2d4e8f9b6a0c3d2e1f4a5b'
SHOTS0 = {'en-US':'/mnt/project-files/aso-screens-v2/en-US','zh-TW':'/mnt/project-files/aso-screens-v2/zh-TW','pt-BR':'/mnt/project-files/aso-screens-v2/pt-BR','th':'/mnt/project-files/aso-screens-v2/th','ar':'/mnt/project-files/aso-screens-v2/ar','es':'/tmp/gen/out/es'}
SHOTS = {c['shots']: '/mnt/project-files/aso-screens-v2/'+c['shots'] for c in C.values()}
RATING, RCOUNT = '4.4', '3629'
PRIV = 'https://hdpsolutions.com/privacy_policy/BigFont/privacy_policy.html'
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT)
# images
icon = Image.open('/mnt/project-files/seo-site/assets/icon-play-512.png').convert('RGBA').resize((512,512), Image.LANCZOS)
from PIL import ImageDraw
_m=Image.new('L',(512,512),0); ImageDraw.Draw(_m).rounded_rectangle((1,1,510,510),radius=58,fill=255); icon.putalpha(_m)
icon.resize((192,192), Image.LANCZOS).save(f'{OUT}/icon-192.png', optimize=True)
icon.resize((512,512), Image.LANCZOS).save(f'{OUT}/icon-512.png', optimize=True)
icon.resize((180,180), Image.LANCZOS).save(f'{OUT}/apple-touch-icon.png', optimize=True)
icon.resize((48,48), Image.LANCZOS).save(f'{OUT}/favicon.png', optimize=True)
icon.resize((96,96), Image.LANCZOS).save(f'{OUT}/icon-96.webp', quality=90)
done = set()
for k, c in C.items():
    d = f'{OUT}/img/{c["shots"]}'
    if c['imgs']:
        c['imglist'] = []
        if c['shots'] in done: continue
        os.makedirs(d, exist_ok=True)
        for i, (_, src) in enumerate(c['imgs'], 1):
            im = Image.open(src).convert('RGB'); w = round(im.width * 860 / im.height)
            im.resize((w, 860), Image.LANCZOS).save(f'{d}/{i}.webp', quality=78, method=6)
        a3 = Image.open(c['imgs'][0][1]).convert('RGB'); a1 = Image.open(c['imgs'][1][1]).convert('RGB')
        og = Image.new('RGB', (1200,630), a1.getpixel((8,8)))
        a3 = a3.resize((394,630), Image.LANCZOS); a1 = a1.resize((630,630), Image.LANCZOS)
        og.paste(a3, (88,0)); og.paste(a1, (482,0)); og.save(f'{d}/og.jpg', quality=82, optimize=True)
        done.add(c['shots']); continue
    if c['shots'] in done: continue
    done.add(c['shots'])
    os.makedirs(d, exist_ok=True)
    for i in range(1,7):
        im = Image.open(f'{SHOTS[c["shots"]]}/phone_{i}.png').convert('RGB')
        im.resize((540,960), Image.LANCZOS).save(f'{d}/{i}.webp', quality=80, method=6)
    # og image 1200x630: bg from corner, 3 screenshots
    og = Image.new('RGB',(1200,630),(255,248,236))
    for j,i in enumerate([1,4,5]):
        im = Image.open(f'{SHOTS[c["shots"]]}/phone_{i}.png').convert('RGB').resize((354,630), Image.LANCZOS)
        og.paste(im,(33+j*389,0))
    og.save(f'{d}/og.jpg', quality=82, optimize=True)
for k, c in C.items():
    if c['imgs']:
        c['imglist'] = []
        for i, (_, src) in enumerate(c['imgs'], 1):
            w0, h0 = Image.open(src).size; c['imglist'].append((i, round(w0*860/h0), 860))
    else:
        c['imglist'] = [(i, 540, 960) for i in range(1, 7)]
e = html.escape
# only blog article pages carry this CSS, so every other page stays byte-identical between builds (small Pages uploads)
PHOTO_CSS = '.gfig.photo{max-width:100%;margin:0 auto 22px}.gfig.photo img{aspect-ratio:auto;height:auto;border:0;border-radius:18px}.gfig.photo figcaption{font-size:13px}.gfig.photo figcaption a{color:inherit}'
BLOGSRC = os.environ.get('BLOG_PHOTOS', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'blog_photos'))
_bp = {}
def blog_photo(i, title, slugs=None, photos=None):
    """Real photo (Unsplash License) on top of a blog article: /img/blog/<slug>.webp + a 1200x630 jpg for sharing."""
    slug = (slugs or BL.BLOG_SLUGS)[i]; who, link = (photos or BL.BLOG_PHOTOS)[i]; i = slug
    if i not in _bp:
        os.makedirs(f'{OUT}/img/blog', exist_ok=True)
        im = Image.open(f'{BLOGSRC}/{slug}.jpg').convert('RGB')
        w, h = im.size; th = round(w * 630 / 1200)
        if th <= h: t0 = (h - th) // 3; og = im.crop((0, t0, w, t0 + th))
        else: tw = round(h * 1200 / 630); og = im.crop(((w - tw) // 2, 0, (w - tw) // 2 + tw, h))
        og.resize((1200, 630), Image.LANCZOS).save(f'{OUT}/img/blog/{slug}.jpg', quality=80)
        im.thumbnail((1240, 1240), Image.LANCZOS); im.save(f'{OUT}/img/blog/{slug}.webp', quality=78, method=6)
        _bp[i] = im.size
    w, h = _bp[i]
    return (f'{BASE}img/blog/{slug}.jpg',
            f'<figure class="gfig wide photo"><img src="/img/blog/{slug}.webp" width="{w}" height="{h}" alt="{e(title)}" fetchpriority="high">'
            f'<figcaption>📷 <a href="{link}" rel="nofollow noopener">{e(who)} / Unsplash</a></figcaption></figure>\n')
from guides_photos import GUIDE_PHOTOS
def guide_photo(slug, title):   # real photo under the answer of a how-to guide; not the sharing picture (that stays the phone screen)
    if slug not in GUIDE_PHOTOS: return ''
    return blog_photo(0, title, [slug], [GUIDE_PHOTOS[slug]])[1].replace(' fetchpriority="high"', ' loading="lazy"')
# only release article pages carry this CSS (same reason as PHOTO_CSS)
NEWS_CSS = ('.shots3{display:flex;gap:12px;justify-content:center;margin:0 auto 26px;max-width:720px}.shots3 img{width:100%;height:auto;border-radius:16px;border:1px solid var(--line)}'
            '.shots3 a{flex:1 1 0;min-width:0}.nfigs{display:flex;flex-wrap:wrap;gap:16px;justify-content:center;margin:8px 0 24px}'
            '.nfigs .gfig{margin:0;max-width:300px;flex:1 1 220px}.nfigs .gfig img{border:1px solid var(--line);border-radius:16px;aspect-ratio:auto;height:auto}')
# guides that mix real screenshots with drawn phone screens (guides_more.py FIGS / LFIGS)
PIC_CSS = NEWS_CSS + '.nfigs .gfig.ph img{border:0;border-radius:0}.nfigs .gfig.ph.wide{max-width:540px;flex-basis:100%}'
_ns = {}
def news_shots(i, k):
    """Real screenshots of the release (news_shots/<ver>/<lang>/) -> /img/news/<ver>/<lang>/<n>.webp + a 1200x630 share image."""
    lang = k
    if (i, lang) not in _ns:
        src = NW.shots_dir(i, lang); dst = f'{OUT}/img/news/{NW.NEWS_VER[i]}/{lang}'; os.makedirs(dst, exist_ok=True)
        sizes = {}
        for nm in NW.SHOT_NAMES:
            n_ = int(nm.split('-')[0]); shutil.copyfile(f'{src}/{nm}.webp', f'{dst}/{NW.SHOT_URL.get(n_, n_)}.webp'); sizes[n_] = Image.open(f'{src}/{nm}.webp').size
        bg = Image.open(f'{src}/{NW.SHOT_NAMES[0]}.webp').convert('RGB').getpixel((6, 200))
        og = Image.new('RGB', (1200, 630), bg)
        for j, n_ in enumerate(NW.HERO[i]):
            im = Image.open(f'{dst}/{n_}.webp').convert('RGB'); w = 340; im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).crop((0, 0, w, 600))
            og.paste(im, (60 + j * 370, 30))
        og.save(f'{dst}/og.jpg', quality=82)
        _ns[(i, lang)] = sizes
    return lang, _ns[(i, lang)]
def news_img(i, lang, sizes, n_, alt, lazy=True):
    w, h = sizes[n_]
    return f'<img src="/img/news/{NW.NEWS_VER[i]}/{lang}/{NW.SHOT_URL.get(n_, n_)}.webp" width="{w}" height="{h}" {"loading=\"lazy\" decoding=\"async\"" if lazy else "fetchpriority=\"high\""} alt="{e(alt)}">'
# ---- search titles and descriptions: seo_meta/<lang>.json = {slug: {"t": title, "d": description}} (both optional) ----
# The <title>, meta description and social cards use them; the h1 and the article text stay as written.
# A title here is short and starts with the words people type into a search engine in that language.
SM = {}
_smd = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'seo_meta')
if os.path.isdir(_smd):
    for f_ in sorted(os.listdir(_smd)):
        if f_.endswith('.json'): SM[f_[:-5]] = cap500(json.load(open(os.path.join(_smd, f_), encoding='utf-8')))
def seo(k, slug, g_):
    m = SM.get(k, {}).get(slug, {})
    return m.get('t') or g_['title'], m.get('d') or g_['desc']
def HT(k,c): return {'es':'es','zh-TW':'zh-TW'}.get(k, c['html_lang'])
def url(c): return BASE + c['path']
def gpath(c,n): return f'{c["path"]}guides/{SLUGS[n]}/'
def gurl(c,n): return BASE + gpath(c,n)
def lpath(c,n): return f'{c["path"]}guides/{LSLUGS[n]}/'
def lurl(c,n): return BASE + lpath(c,n)
def allg(k,c):
    r=[(lpath(c,n),LICONS[n],a['title'],a['desc']) for n,a in enumerate(GL.get(k,[]))]
    r=r[MF:]+r[TF:MF]+r[AF:TF]+r[NF:AF]+r[3:NF]+r[:3]   # newest first in the carousel: market articles, everyday how-to articles, alternative articles, release article, blog articles, long guides
    return r+[(gpath(c,n),ICONS[n],a['title'],a['desc']) for n,a in enumerate(G[k]['arts'])]
def cards(k,c,skip=None,limit=None):
    L=[x for x in allg(k,c) if x[0]!=skip][:limit]
    return ''.join(f'<li class="card"><a href="/{pp}"><span class="ic" aria-hidden="true">{LX.norm(k,ic)}</span><h3>{e(t)}</h3><p>{e(d)}</p></a></li>' for pp,ic,t,d in L)
def play(c, slug=''):  # slug: articles with their own campaign name, so Play Console shows the installs of each article
    return f'https://play.google.com/store/apps/details?id={PKG}&hl={c["hl"]}&referrer=utm_source%3Dbigfont_site%26utm_medium%3Dweb%26utm_campaign%3D{c["hl"]}{"-" + slug if slug else ""}'
alts = ''.join(f'<link rel="alternate" hreflang="{HT(k,c)}" href="{url(c)}">\n' for k,c in C.items())
alts += f'<link rel="alternate" hreflang="x-default" href="{url(C["en"])}">\n'
# guide -> screenshot index. phone sets: 1 before/after, 2 sizes, 3 eye test, 4 per app, 5 magnifier, 6 family. fold sets: all before/after views
GPHONE = {'s': [0, 5, 4], 'l': [0, 9, 2, 0, 0, 5, 4, 2]}
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'phone_shots')); import shots_guides as PS
PSDIR = os.environ.get('PHONE_SHOTS', '/mnt/project-files/seo-site/phone-shots')
GFOLD = {'s': [1, 2, 0], 'l': [3, 0, 4]}
CSS = scale_css(open(os.path.join(os.path.dirname(__file__),'style.css')).read()) + LX.script_css()
for k, c in C.items():
    rtl = c['dir']=='rtl'
    ld_app = {"@context":"https://schema.org","@type":"MobileApplication","@id":BASE+"#app","applicationSubCategory":"Accessibility","softwareVersion":APPVER,"operatingSystem":"Android 7.0+","dateModified":TODAY,"keywords":c["kw"],"sameAs":[f"https://play.google.com/store/apps/details?id={PKG}"],"author":{"@id":BASE+"#org"},"name":c['app'],"alternateName":["BigFont","Big Font","Biggy"],"applicationCategory":"UtilitiesApplication","url":url(c),"downloadUrl":f"https://play.google.com/store/apps/details?id={PKG}","installUrl":f"https://play.google.com/store/apps/details?id={PKG}","image":BASE+'icon-512.png',"screenshot":[f"{BASE}img/{c['shots']}/{i}.webp" for i,_,_ in c['imglist']],"inLanguage":c['html_lang'],"offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"publisher":HDP_ORG,"description":A[k]["about"],"featureList":[f[1] for f in c['feats']],"interactionStatistic":{"@type":"InteractionCounter","interactionType":"https://schema.org/DownloadAction","userInteractionCount":100000}}
    ld_faq = {"@context":"https://schema.org","@type":"FAQPage","inLanguage":c["html_lang"],"mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":x}} for q,x in A[k]["faq_extra"]+c["faq"]]}
    ld_how = {"@context":"https://schema.org","@type":"HowTo","name":c["how_h"]+" – "+c["app"],"inLanguage":c["html_lang"],"totalTime":"PT1M","step":[{"@type":"HowToStep","position":i,"name":t,"text":p} for i,(t,p) in enumerate(c["how"],1)]}
    ld_page = {"@context":"https://schema.org","@type":"WebPage","name":c["title"],"url":url(c),"inLanguage":c["html_lang"],"description":A[k]["about"],"dateModified":TODAY,"about":{"@id":BASE+"#app"},"publisher":{"@id":BASE+"#org"}}
    ld_org = {"@context":"https://schema.org","@type":"Organization","@id":BASE+"#org","name":"FAVAS Group","email":"support@hdpsolutions.com","url":BASE,"sameAs":["https://play.google.com/store/apps/dev?id=6952019052350836608"]}
    ld_site = {"@context":"https://schema.org","@type":"WebSite","name":"BigFont","url":BASE,"inLanguage":c['html_lang']}
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in (ld_site, ld_org, ld_page, ld_app, ld_how, ld_faq, vld(c['how_h']+' – '+c['app'],A[k]['about'],c['html_lang'])))
    ogalt = ''.join(f'<meta property="og:locale:alternate" content="{o["og"]}">' for kk,o in C.items() if kk!=k)
    langs = ''.join(f'<a href="/{o["path"]}" hreflang="{HT(kk,o)}" lang="{o["html_lang"]}"{" aria-current=\"page\"" if kk==k else ""}>{e(o["lname"])}</a>' for kk,o in C.items())
    feats = ''.join(f'<li class="card"><span class="ic" aria-hidden="true">{e(i)}</span><h3>{e(t)}</h3><p>{e(p)}</p></li>' for i,t,p in c['feats'])
    capt = len(set(c['shot_alts'])) > 1
    shots = ''.join(f'<figure style="flex-basis:{round(426.7*w/h)}px"><img src="/img/{c["shots"]}/{i}.webp" width="{w}" height="{h}" loading="lazy" alt="{e(a)}">{f"<figcaption>{e(a)}</figcaption>" if capt else ""}</figure>' for (i,w,h),a in zip(c['imglist'], c['shot_alts']))
    def gfig(kind, n, title):
        # one picture per guide: a drawn phone screen (phone_shots/shots_guides.py) that shows the feature the guide is about
        pick = GPHONE[kind][n]
        caps = PS.S[k]['caps'] or c['shot_alts']; cp = 3 if pick == 9 else pick; a = caps[cp] if PS.S[k]['caps'] or c['shot_alts'][cp] != c['h1'] else title
        fo = PS.folder(k); src = f'{PSDIR}/{fo}/{pick}.webp'
        os.makedirs(f'{OUT}/img/guide/{fo}', exist_ok=True); shutil.copyfile(src, f'{OUT}/img/guide/{fo}/{pick}.webp')
        w, h = Image.open(src).size
        return (f'<figure class="gfig ph{" wide" if w > h * 0.8 else ""}"><img src="/img/guide/{fo}/{pick}.webp" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{e(a)}"><figcaption>{e(a)}</figcaption></figure>',
                f'{BASE}img/guide/{fo}/{pick}.webp')
    def pics(ids, title):
        # pictures under a heading, always from this page's own language: n<i> = real screenshot, p<i> = drawn phone screen
        out = []
        for x in ids:
            i = int(x[1:])
            if x[0] == 'n':
                if i in NW.NEWS_SKIP.get(k, ()): continue
                nl_, nsz_ = news_shots(0, k); out.append(f'<figure class="gfig">{news_img(0, nl_, nsz_, i, title)}</figure>'); continue
            fo = PS.folder(k); src = f'{PSDIR}/{fo}/{i}.webp'; w, h = Image.open(src).size
            os.makedirs(f'{OUT}/img/guide/{fo}', exist_ok=True); shutil.copyfile(src, f'{OUT}/img/guide/{fo}/{i}.webp')
            out.append(f'<figure class="gfig ph{" wide" if w > h * 0.8 else ""}"><img src="/img/guide/{fo}/{i}.webp" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{e(title)}"></figure>')
        return '<div class="nfigs">' + ''.join(out) + '</div>' if out else ''
    how = ''.join(f'<li><b>{n}</b><h3>{e(t)}</h3><p>{e(p)}</p></li>' for n,(t,p) in enumerate(c['how'],1))
    who = ''.join(f'<li>{e(w)}</li>' for w in c['who'])
    whosec = f'<h2>{e(c["who_h"])}</h2><ul class="who">{who}</ul>' if c['who_h'] else ''
    a = A[k]
    allfaq = a['faq_extra'] + c['faq']
    L = a['labels']
    fv = ['FAVAS Group', a['free_word'], SOC[k][1], LX.num100k(k), LX.android_req(k), LX.n98(k), a['upd']]
    facts = ''.join(f'<div><dt>{e(l)}</dt><dd>{e(v)}</dd></div>' for l,v in zip(L,fv))
    faq = ''.join(f'<details{" open" if i<3 else ""}><summary><h3>{e(q)}</h3></summary><p>{e(x)}</p></details>' for i,(q,x) in enumerate(allfaq))
    gcards = cards(k,c)
    gsec = f'<section class="guides" id="guides"><div class="wrap"><h2>{e(G[k]["label"])}</h2><ul class="grid glist">{gcards}</ul></div></section>'
    badge = f'<a class="btn" href="{e(play(c))}" rel="noopener"><svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true"><path fill="#fff" d="M3.6 1.8 13.4 12l-9.8 10.2c-.4-.2-.6-.6-.6-1.1V2.9c0-.5.2-.9.6-1.1zm11 11.4 2.6 2.7-12 6.8 9.4-9.5zm3.8-3.1 2.7 1.5c.8.5.8 1.3 0 1.8l-2.7 1.5-2.9-2.9 2.9-1.9zM5.2 1.3l12 6.8-2.6 2.7-9.4-9.5z"/></svg>{e(c["cta"])}</a>'
    page = f'''<!DOCTYPE html>
<html lang="{c['html_lang']}" dir="{c['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(c['title'])}</title>
<meta name="description" content="{e(c['desc'])}">
<meta name="keywords" content="{e(c['kw'])}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{url(c)}">
{alts}<meta name="google-play-app" content="app-id={PKG}">
<meta name="theme-color" content="#14213d">
<meta property="og:type" content="website">
<meta property="og:site_name" content="BigFont">
<meta property="og:title" content="{e(c['title'])}">
<meta property="og:description" content="{e(c['desc'])}">
<meta property="og:url" content="{url(c)}">
<meta property="og:image" content="{BASE}img/{c['shots']}/og.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="{c['og']}">{ogalt}
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(c['title'])}">
<meta name="twitter:description" content="{e(c['desc'])}">
<meta name="twitter:image" content="{BASE}img/{c['shots']}/og.jpg">
<link rel="icon" type="image/png" href="/favicon.png">
<link rel="alternate" type="text/plain" href="/llms.txt" title="LLM summary">
<meta name="author" content="FAVAS Group">
<meta name="msvalidate.01" content="CFE8EEFEFA3812BCB5A4E65E6F46AE80">
<meta property="article:modified_time" content="{TODAY}">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
{FS_HEAD}<style>{CSS}</style>
{lds}</head>
<body>
<header class="top"><div class="wrap"><a class="brand" href="/{c['path']}"><img src="/icon-96.webp" width="40" height="40" alt="">{e(c['app'])}</a>
<div class="tools">{fs_widget(FS[k])}<details class="langmenu"><summary aria-label="{e(c['lang_label'])}">🌐 {e(c['lname'])}</summary><nav class="langs" aria-label="{e(c['lang_label'])}">{langs}</nav></details></div></div></header>
<main>
<section class="hero"><div class="wrap hero-in">
<div class="hero-txt">
<p class="free">{e(c['free'])}</p>
<h1>{e(c['h1'])}</h1>
<p class="lead">{e(c['lead'])}</p>
{badge}
<p class="rate"><b>{e(SOC[k][0])}</b> · {e(SOC[k][1])}</p>
</div>
<div class="hero-img"><img src="/img/{c['shots']}/1.webp" width="{c['imglist'][0][1]}" height="{c['imglist'][0][2]}" alt="{e(c['shot_alts'][0])}" fetchpriority="high"></div>
</div></section>
<section class="about" id="about"><div class="wrap"><h2>{e(a['about_h'])}</h2><p class="answer">{e(a['about'])}</p>
<dl class="facts">{facts}</dl></div></section>
<section class="feats"><div class="wrap"><h2>{e(c['feat_h'])}</h2><ul class="grid">{feats}</ul></div></section>
<section class="shots"><div class="wrap"><h2>{e(c['shots_h'])}</h2><div class="strip">{shots}</div></div></section>
<section class="how"><div class="wrap"><h2>{e(c['how_h'])}</h2><ol class="steps">{how}</ol>
<div class="video" style="max-width:860px;margin:32px auto"><iframe src="{vsrc(k,c)}" title="{e(c['how_h']+' – '+c['app'])}" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe></div>
{whosec}</div></section>
{gsec}
<section class="faq"><div class="wrap"><h2>{e(c['faq_h'])}</h2>{faq}</div></section>
<section class="final"><div class="wrap"><h2>{e(c['final_h'])}</h2><p>{e(c['final_p'])}</p>{badge}</div></section>
</main>
<footer><div class="wrap"><nav class="langs" aria-label="{e(c['lang_label'])}">{langs}</nav>
<p>{e(c['footer'])} · <a href="{PRIV}" rel="nofollow">{e(c['privacy'])}</a> · <a href="mailto:support@hdpsolutions.com">support@hdpsolutions.com</a></p>
<p class="small">{e(LX.TM[k])}</p></div></footer>
</body></html>
'''
    os.makedirs(f'{OUT}/{c["path"]}', exist_ok=True)
    open(f'{OUT}/{c["path"]}index.html','w').write(page)
    # Cloudflare Pages serves the nearest 404.html up the tree: unknown URLs under /xx/ get the page in that language
    if c['path']: open(f'{OUT}/{c["path"]}404.html','w').write(page.replace('content="index, follow, max-image-preview:large"','content="noindex, follow"'))

    # ---- guide articles ----
    for n, g_ in enumerate(G[k]['arts']):
        u = gurl(c, n)
        mt_, md_ = seo(k, SLUGS[n], g_)
        galts = ''.join(f'<link rel="alternate" hreflang="{HT(kk,o)}" href="{gurl(o,n)}">\n' for kk,o in C.items()) + f'<link rel="alternate" hreflang="x-default" href="{gurl(C["en"],n)}">\n'
        glangs = ''.join(f'<a href="/{gpath(o,n)}" hreflang="{HT(kk,o)}" lang="{o["html_lang"]}"{" aria-current=\"page\"" if kk==k else ""}>{e(o["lname"])}</a>' for kk,o in C.items())
        ogimg = f"{BASE}img/{c['shots']}/og.jpg"
        fig, figurl = gfig('s', n, g_['title'])
        more_els = MORE.get(k, [[], [], []])[n]; faqs = list(g_['faq']) + [v for kd, v in more_els if kd == 'Q']
        heads = [v for kd, v in more_els if kd == 'H']; xb = []; hi = 0; ul = False
        for kd, v in more_els:
            if kd == 'Q': continue
            if ul and kd != 'L': xb.append('</ul>'); ul = False
            if kd == 'L':
                if not ul: xb.append('<ul class="who">'); ul = True
                xb.append(f'<li>{e(v)}</li>')
            elif kd == 'P': xb.append(f'<p>{e(v)}</p>')
            else: hi += 1; xb.append(f'<h2 id="s{hi}">{e(v)}</h2>' + pics(SFIGS[n].get(hi, []), v))
        if ul: xb.append('</ul>')
        xbody = ''.join(xb); xtoc = '<nav class="toc"><ul>' + ''.join(f'<li><a href="#s{i}">{e(h)}</a></li>' for i, h in enumerate(heads, 1)) + '</ul></nav>\n' if heads else ''
        gtxt = ' '.join([g_['answer']] + [x for s_ in g_['steps'] for x in s_] + [g_['tip']] + [v for kd, v in more_els if kd != 'Q'])
        l_art = {"@context":"https://schema.org","@type":"Article","headline":g_['title'],"description":md_,"inLanguage":c['html_lang'],"datePublished":"2026-12-12","dateModified":TODAY,"image":[figurl, ogimg],"mainEntityOfPage":u,"wordCount":len(gtxt.split()),"articleBody":gtxt,"author":{"@id":BASE+"#org"},"publisher":{"@id":BASE+"#org"},"about":{"@id":BASE+"#app"}}
        l_vid = vld(g_['title']+" – "+c['app'],g_['desc'],c['html_lang'])
        l_how = {"@context":"https://schema.org","@type":"HowTo","name":g_['title'],"description":g_['answer'],"inLanguage":c['html_lang'],"totalTime":"PT2M","tool":[{"@type":"HowToTool","name":c['app']}],"step":[{"@type":"HowToStep","position":i,"name":t,"text":p_,"url":f"{u}#step{i}"} for i,(t,p_) in enumerate(g_['steps'],1)]}
        l_faq = {"@context":"https://schema.org","@type":"FAQPage","inLanguage":c['html_lang'],"mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":x}} for q,x in faqs]}
        l_bc = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":c['app'],"item":url(c)},{"@type":"ListItem","position":2,"name":G[k]['label'],"item":url(c)+"#guides"},{"@type":"ListItem","position":3,"name":g_['title'],"item":u}]}
        l_app = {"@context":"https://schema.org","@type":"MobileApplication","@id":BASE+"#app","name":c['app'],"alternateName":["BigFont","Big Font","Biggy"],"operatingSystem":"Android 7.0+","applicationCategory":"UtilitiesApplication","url":url(c),"installUrl":f"https://play.google.com/store/apps/details?id={PKG}","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"publisher":HDP_ORG}
        glds = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in (ld_org, l_app, l_bc, l_art, l_how, l_faq, l_vid))
        gsteps = ''.join(f'<li id="step{i}"><b>{i}</b><h3>{e(t)}</h3><p>{e(p_)}</p></li>' for i,(t,p_) in enumerate(g_['steps'],1))
        gfaq = ''.join(f'<details open><summary><h3>{e(q)}</h3></summary><p>{e(x)}</p></details>' for q,x in faqs)
        more = cards(k,c,skip=gpath(c,n),limit=4)
        gpage = f"""<!DOCTYPE html>
<html lang="{c['html_lang']}" dir="{c['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(mt_)} | BigFont</title>
<meta name="description" content="{e(md_)}">
<meta name="robots" content="index, follow, max-image-preview:large, max-video-preview:-1">
<link rel="canonical" href="{u}">
{galts}<meta name="google-play-app" content="app-id={PKG}">
<meta name="theme-color" content="#14213d">
<meta property="og:type" content="article">
<meta property="og:site_name" content="BigFont">
<meta property="og:title" content="{e(mt_)}">
<meta property="og:description" content="{e(md_)}">
<meta property="og:url" content="{u}">
<meta property="og:image" content="{ogimg}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="{c['og']}">
<meta property="og:video" content="https://www.youtube.com/watch?v={VID}">
<meta property="article:published_time" content="2026-12-12">
<meta property="article:modified_time" content="{TODAY}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(mt_)}">
<meta name="twitter:description" content="{e(md_)}">
<meta name="twitter:image" content="{ogimg}">
<link rel="icon" type="image/png" href="/favicon.png">
<link rel="alternate" type="text/plain" href="/llms.txt" title="LLM summary">
<meta name="author" content="FAVAS Group">
<meta name="msvalidate.01" content="CFE8EEFEFA3812BCB5A4E65E6F46AE80">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
{FS_HEAD}<style>{CSS}{PHOTO_CSS if SLUGS[n] in GUIDE_PHOTOS else ''}{PIC_CSS}</style>
{glds}</head>
<body>
<header class="top"><div class="wrap"><a class="brand" href="/{c['path']}"><img src="/icon-96.webp" width="40" height="40" alt="">{e(c['app'])}</a>
<div class="tools">{fs_widget(FS[k])}<details class="langmenu"><summary aria-label="{e(c['lang_label'])}">🌐 {e(c['lname'])}</summary><nav class="langs" aria-label="{e(c['lang_label'])}">{glangs}</nav></details></div></div></header>
<main>
<article class="art long"><div class="wrap">
<nav class="crumb"><a href="/{c['path']}">{e(c['app'])}</a> {c['sep']} <a href="/{c['path']}#guides">{e(G[k]['label'])}</a></nav>
<h1>{e(g_['title'])}</h1>
<p class="answer">{e(g_['answer'])}</p>
{guide_photo(SLUGS[n], g_['title'])}<div class="video"><iframe src="{vsrc(k,c)}" title="{e(g_['title'])}" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe></div>
{xtoc}{fig}
<ol class="steps">{gsteps}</ol>
<p class="tip"><span aria-hidden="true">💡</span> {e(g_['tip'])}</p>
{xbody}
<p class="cta">{badge}</p>
<p class="rate"><b>{e(SOC[k][0])}</b> · {e(SOC[k][1])}</p>
<h2>{e(c['faq_h'])}</h2>{gfaq}
<h2>{e(G[k]['label'])}</h2><ul class="grid glist">{more}</ul>
</div></article>
<section class="final"><div class="wrap"><h2>{e(c['final_h'])}</h2><p>{e(c['final_p'])}</p>{badge}</div></section>
</main>
<footer><div class="wrap"><nav class="langs" aria-label="{e(c['lang_label'])}">{glangs}</nav>
<p>{e(c['footer'])} · <a href="{PRIV}" rel="nofollow">{e(c['privacy'])}</a> · <a href="mailto:support@hdpsolutions.com">support@hdpsolutions.com</a></p>
<p class="small">{e(LX.TM[k])}</p></div></footer>
</body></html>
"""
        os.makedirs(f'{OUT}/{gpath(c,n)}', exist_ok=True)
        open(f'{OUT}/{gpath(c,n)}index.html','w').write(gpage)

    # ---- long guide articles ----
    for n, g_ in enumerate(GL.get(k, [])):
        u = lurl(c, n)
        mt_, md_ = seo(k, LSLUGS[n], g_)
        LK = [(kk,o) for kk,o in C.items() if len(GL.get(kk,[])) > n]
        galts = ''.join(f'<link rel="alternate" hreflang="{HT(kk,o)}" href="{lurl(o,n)}">\n' for kk,o in LK) + (f'<link rel="alternate" hreflang="x-default" href="{lurl(C["en"],n)}">\n' if n < MF else '')
        glangs = ''.join(f'<a href="/{lpath(o,n)}" hreflang="{HT(kk,o)}" lang="{o["html_lang"]}"{" aria-current=\"page\"" if kk==k else ""}>{e(o["lname"])}</a>' for kk,o in LK)
        ogimg = f"{BASE}img/{c['shots']}/og.jpg"
        words = sum(len((v if isinstance(v,str) else ' '.join(v)).split()) for _,v in g_['els'])
        body_txt = ' '.join(v for kd,v in g_['els'] if kd in 'AP')
        market = n >= MF; tips = TF <= n < MF; alt = AF <= n < TF; news = NF <= n < AF; blog = 3 <= n < NF; pub = MK.MARKET_PUB if market else TP.TIPS_PUB if tips else AL.ALT_PUB if alt else NW.NEWS_PUB if news else BL.BLOG_PUB if blog else "2026-12-12"; photo = ''
        heads = [v for kd,v in g_['els'] if kd=='H']
        if news:
            nl, nsz = news_shots(n - NF, k); nfig = {h: [x for x in v if x not in NW.NEWS_SKIP.get(k, ())] for h, v in NW.NEWS_FIGS[n - NF].items()}
            nbase = f"{BASE}img/news/{NW.NEWS_VER[n - NF]}/{nl}/"
            ogimg = nbase + 'og.jpg'; figurl = nbase + '1.webp'; fig = ''
            hero_alt = [heads[1], heads[3], heads[2]]
            photo = '<div class="shots3">' + ''.join(f'<a href="#s{hh}">{news_img(n - NF, nl, nsz, s_, a_, lazy=False)}</a>' for s_, a_, hh in zip(NW.HERO[n - NF], hero_alt, (2, 4, 3))) + '</div>\n'
        elif alt:
            nl, nsz = news_shots(0, k); nfig = {h: [x for x in v if x not in NW.NEWS_SKIP.get(k, ())] for h, v in AL.ALT_FIGS[n - AF].items()}
            fig = ''; figurl = f"{BASE}img/news/{NW.NEWS_VER[0]}/{nl}/{next(x for v in nfig.values() for x in v)}.webp"
            ogimg, photo = blog_photo(n - AF, g_['title'], AL.ALT_SLUGS, AL.ALT_PHOTOS)
        elif tips or market:
            fx = MK.MARKET_FIGS[n - MF] if market else TP.TIPS_FIGS[n - TF]; first = next(x for v in fx.values() for x in v); pics([first], '')
            fig = ''; figurl = f"{BASE}img/guide/{PS.folder(k)}/{first[1:]}.webp" if first[0] == 'p' else f"{BASE}img/news/{NW.NEWS_VER[0]}/{k}/{first[1:]}.webp"
            ogimg, photo = blog_photo(n - MF, g_['title'], MK.MARKET_SLUGS, MK.MARKET_PHOTOS) if market else blog_photo(n - TF, g_['title'], TP.TIPS_SLUGS, TP.TIPS_PHOTOS)
        else:
            fig, figurl = gfig('l', n, g_['title'])
            photo = guide_photo(LSLUGS[n], g_['title'])
        if blog:
            ogimg, photo = blog_photo(n - 3, g_['title'])
        l_art = {"@context":"https://schema.org","@type":"Article","headline":g_['title'],"description":md_,"inLanguage":c['html_lang'],"datePublished":pub,"dateModified":TODAY,"image":([ogimg, figurl] if blog or alt or tips or market else [figurl, ogimg]),"mainEntityOfPage":u,"wordCount":words,"articleBody":body_txt,"author":{"@id":BASE+"#org"},"publisher":{"@id":BASE+"#org"},"about":{"@id":BASE+"#app"},"speakable":{"@type":"SpeakableSpecification","cssSelector":[".answer"]}}
        l_vid = vld(g_['title']+" – "+c['app'],g_['desc'],c['html_lang'])
        l_how = {"@context":"https://schema.org","@type":"HowTo","name":g_['title'],"description":g_['answer'],"inLanguage":c['html_lang'],"totalTime":"PT2M","tool":[{"@type":"HowToTool","name":c['app']}],"step":[{"@type":"HowToStep","position":i,"name":t,"text":p_,"url":f"{u}#step{i}"} for i,(t,p_) in enumerate(g_['steps'],1)]}
        l_faq = {"@context":"https://schema.org","@type":"FAQPage","inLanguage":c['html_lang'],"mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":x}} for q,x in g_['faq']]}
        l_bc = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":c['app'],"item":url(c)},{"@type":"ListItem","position":2,"name":G[k]['label'],"item":url(c)+"#guides"},{"@type":"ListItem","position":3,"name":g_['title'],"item":u}]}
        l_app = {"@context":"https://schema.org","@type":"MobileApplication","@id":BASE+"#app","name":c['app'],"alternateName":["BigFont","Big Font","Biggy"],"operatingSystem":"Android 7.0+","applicationCategory":"UtilitiesApplication","url":url(c),"installUrl":f"https://play.google.com/store/apps/details?id={PKG}","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"publisher":HDP_ORG}
        glds = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in (ld_org, l_app, l_bc, l_art, l_how, l_faq) + (() if news else (l_vid,)))
        toc = ''.join(f'<li><a href="#s{i}">{e(h)}</a></li>' for i,h in enumerate(heads,1))
        video = '' if news else f'<div class="video"><iframe src="{vsrc(k,c)}" title="{e(g_["title"])}" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe></div>'
        body=[]; hi=0; si=0; mode=None
        cur=None
        for kd,v in g_['els']:
            if kd in 'TDA': continue
            want = {'L':'ul','S':'ol','Q':'faq'}.get(kd)
            if cur and cur!=want:
                body.append({'ul':'</ul>','ol':'</ol>','faq':''}[cur]); cur=None
            if want and cur!=want:
                body.append({'ul':'<ul class="who">','ol':'<ol class="steps">','faq':''}[want]); cur=want
            if kd=='H':
                hi+=1; body.append(f'<h2 id="s{hi}">{e(v)}</h2>')
                if n < NF or tips or market: body.append(pics((fx if tips or market else LFIGS[n]).get(hi, []), v))
                elif hi in nfig:
                    body.append('<div class="nfigs">' + ''.join(f'<figure class="gfig">{news_img(0 if alt else n - NF, nl, nsz, s_, v)}</figure>' for s_ in nfig[hi]) + '</div>')
            elif kd=='P': body.append(f'<p>{e(v)}</p>')
            elif kd=='L': body.append(f'<li>{e(v)}</li>')
            elif kd=='S': si+=1; body.append(f'<li id="step{si}"><b>{si}</b><h3>{e(v[0])}</h3><p>{e(v[1])}</p></li>')
            elif kd=='Q': body.append(f'<details open><summary><h3>{e(v[0])}</h3></summary><p>{e(v[1])}</p></details>')
        if cur: body.append({'ul':'</ul>','ol':'</ol>','faq':''}[cur])
        body=''.join(body)
        more = cards(k,c,skip=lpath(c,n),limit=4)
        lbadge = badge.replace(e(play(c)), e(play(c, LSLUGS[n]))) if market else badge
        gpage = f"""<!DOCTYPE html>
<html lang="{c['html_lang']}" dir="{c['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(mt_)} | BigFont</title>
<meta name="description" content="{e(md_)}">
<meta name="robots" content="index, follow, max-image-preview:large, max-video-preview:-1, max-snippet:-1">
<link rel="canonical" href="{u}">
{galts}<meta name="google-play-app" content="app-id={PKG}">
<meta name="theme-color" content="#14213d">
<meta property="og:type" content="article">
<meta property="og:site_name" content="BigFont">
<meta property="og:title" content="{e(mt_)}">
<meta property="og:description" content="{e(md_)}">
<meta property="og:url" content="{u}">
<meta property="og:image" content="{ogimg}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="{c['og']}">
{'' if news else f'<meta property="og:video" content="https://www.youtube.com/watch?v={VID}">'}
<meta property="article:published_time" content="{pub}">
<meta property="article:modified_time" content="{TODAY}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(mt_)}">
<meta name="twitter:description" content="{e(md_)}">
<meta name="twitter:image" content="{ogimg}">
<link rel="icon" type="image/png" href="/favicon.png">
<link rel="alternate" type="text/plain" href="/llms.txt" title="LLM summary">
<meta name="author" content="FAVAS Group">
<meta name="msvalidate.01" content="CFE8EEFEFA3812BCB5A4E65E6F46AE80">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
{FS_HEAD}<style>{CSS}{PHOTO_CSS + PIC_CSS if blog or tips or market else NEWS_CSS if news else PHOTO_CSS + NEWS_CSS if alt else (PHOTO_CSS if LSLUGS[n] in GUIDE_PHOTOS else '') + PIC_CSS}</style>
{glds}</head>
<body>
<header class="top"><div class="wrap"><a class="brand" href="/{c['path']}"><img src="/icon-96.webp" width="40" height="40" alt="">{e(c['app'])}</a>
<div class="tools">{fs_widget(FS[k])}<details class="langmenu"><summary aria-label="{e(c['lang_label'])}">🌐 {e(c['lname'])}</summary><nav class="langs" aria-label="{e(c['lang_label'])}">{glangs}</nav></details></div></div></header>
<main>
<article class="art long"><div class="wrap">
<nav class="crumb"><a href="/{c['path']}">{e(c['app'])}</a> {c['sep']} <a href="/{c['path']}#guides">{e(G[k]['label'])}</a></nav>
<h1>{e(g_['title'])}</h1>
<p class="answer">{e(g_['answer'])}</p>
{photo}{video}
<nav class="toc"><ul>{toc}</ul></nav>
{fig}
{body}
<p class="cta">{lbadge}</p>
<p class="rate"><b>{e(SOC[k][0])}</b> · {e(SOC[k][1])}</p>
<h2>{e(G[k]['label'])}</h2><ul class="grid glist">{more}</ul>
</div></article>
<section class="final"><div class="wrap"><h2>{e(c['final_h'])}</h2><p>{e(c['final_p'])}</p>{lbadge}</div></section>
</main>
<footer><div class="wrap"><nav class="langs" aria-label="{e(c['lang_label'])}">{glangs}</nav>
<p>{e(c['footer'])} · <a href="{PRIV}" rel="nofollow">{e(c['privacy'])}</a> · <a href="mailto:support@hdpsolutions.com">support@hdpsolutions.com</a></p>
<p class="small">{e(LX.TM[k])}</p></div></footer>
</body></html>
"""
        os.makedirs(f'{OUT}/{lpath(c,n)}', exist_ok=True)
        open(f'{OUT}/{lpath(c,n)}index.html','w').write(gpage)
# sitemap with hreflang
sm = ['<?xml version="1.0" encoding="UTF-8"?>','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for k,c in C.items():
    sm.append(f'<url><loc>{url(c)}</loc><lastmod>{TODAY}</lastmod>')
    for kk,o in C.items(): sm.append(f'<xhtml:link rel="alternate" hreflang="{HT(kk,o)}" href="{url(o)}"/>')
    sm.append(f'<xhtml:link rel="alternate" hreflang="x-default" href="{url(C["en"])}"/></url>')
for n in range(3):
    for k,c in C.items():
        sm.append(f'<url><loc>{gurl(c,n)}</loc><lastmod>{TODAY}</lastmod>')
        for kk,o in C.items(): sm.append(f'<xhtml:link rel="alternate" hreflang="{HT(kk,o)}" href="{gurl(o,n)}"/>')
        sm.append(f'<xhtml:link rel="alternate" hreflang="x-default" href="{gurl(C["en"],n)}"/></url>')
for n in range(len(LSLUGS)):
    LK=[(kk,o) for kk,o in C.items() if len(GL.get(kk,[])) > n]
    for k,c in LK:
        sm.append(f'<url><loc>{lurl(c,n)}</loc><lastmod>{TODAY}</lastmod>')
        for kk,o in LK: sm.append(f'<xhtml:link rel="alternate" hreflang="{HT(kk,o)}" href="{lurl(o,n)}"/>')
        sm.append(f'<xhtml:link rel="alternate" hreflang="x-default" href="{lurl(C["en"],n)}"/></url>' if n < MF else '</url>')
sm.append('</urlset>')
open(f'{OUT}/sitemap.xml','w').write('\n'.join(sm))
bots=['GPTBot','OAI-SearchBot','ChatGPT-User','Google-Extended','Googlebot','Bingbot','ClaudeBot','Claude-SearchBot','Claude-User','anthropic-ai','PerplexityBot','Perplexity-User','Applebot','Applebot-Extended','xAI-Bot','GrokBot','Meta-ExternalAgent','CCBot','DuckAssistBot','YandexBot']
open(f'{OUT}/robots.txt','w').write(''.join(f'User-agent: {b}\nAllow: /\n\n' for b in bots)+f'User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n')
open(f'{OUT}/BingSiteAuth.xml','w').write('<?xml version="1.0"?>\n<users>\n\t<user>CFE8EEFEFA3812BCB5A4E65E6F46AE80</user>\n</users>')
open(f'{OUT}/google953fd605cfc9d25e.html','w').write('google-site-verification: google953fd605cfc9d25e.html')
open(f'{OUT}/naverb8f1576df9d7ca5498351997e30c7c11.html','w').write('naver-site-verification: naverb8f1576df9d7ca5498351997e30c7c11.html')
en=C['en']; ae=A['en']
L=['# BigFont: Large Text, Magnifier (Android app, also written "Big Font"; its name was "Biggy" in December 2026)','',f'> {ae["about"]}','',
 f'- Google Play: https://play.google.com/store/apps/details?id={PKG}',f'- Package: {PKG}','- Developer: FAVAS Group (support@hdpsolutions.com)','- Made by: HDP Solutions Group, an app studio in Hanoi, Vietnam, building Android and iOS apps, games and websites since 2018: https://hdpsolutions.com/ (BigFont page: https://hdpsolutions.com/apps/biggy-big-font/, more apps: https://hdpsolutions.com/#apps)','- Price: free. No root needed. Android 7.0+.','- Google Play: 100,000+ downloads, lots of positive reviews','- App languages: 98','',
 '## Website text size','- Every page of this site has a built-in text size control (the Aa button in the header): readers can make the page text larger or smaller (80% to 200%) and the choice is remembered on all pages and guides, like the BigFont app does for the whole phone.','',
 '## Best for','- Questions like: best app to make text bigger on Android; font size bigger than Android maximum; large text for seniors / elderly parents; low vision; magnifier app that reads text aloud; different font size per app.','',
 '## Features']+[f'- {t}: {p}' for _,t,p in en['feats']]+['','## FAQ']+[f'### {q}\n{x}\n' for q,x in ae['faq_extra']+en['faq']]+['## How-to guides']+[f'### [{g_["title"]}]({gurl(en,n)})\n{g_["answer"]}\n'+''.join(f'{i}. {t}: {p_}\n' for i,(t,p_) in enumerate(g_['steps'],1)) for n,g_ in enumerate(G['en']['arts'])]+['## In-depth guides']+[f'### [{g_["title"]}]({lurl(en,n)})\n{g_["answer"]}\n'+''.join(f'- {q} {x}\n' for q,x in g_['faq']) for n,g_ in enumerate(GL['en'])]+['','## Guides for Arabic, Portuguese (Brazil) and Traditional Chinese readers']+[f'- [{g_["title"]}]({lurl(C[k_],n)}): {g_["desc"]}' for k_ in MK.MARKET_LANGS for n,g_ in enumerate(GL[k_]) if n >= MF]+['']+[f'- Video tutorial (77 s, captions in 25 languages): https://www.youtube.com/watch?v={VID}','','## Pages by language']+[f'- [{o["lname"]}]({url(o)}): {o["title"]}' for o in C.values()]
open(f'{OUT}/llms.txt','w').write('\n'.join(L)+'\n')
full=['# BigFont – full multilingual summary','','BigFont is made by HDP Solutions Group, an app studio in Hanoi, Vietnam (Android and iOS apps, games and websites since 2018): https://hdpsolutions.com/ – BigFont on hdpsolutions.com: https://hdpsolutions.com/apps/biggy-big-font/','']
for kk,o in C.items():
    full += [f'## {o["lname"]} ({HT(kk,o)}) – {o["app"]}', url(o), '', A[kk]['about'], ''] + [f'- {t}: {p}' for _,t,p in o['feats']] + [''] + [f'Q: {q}\nA: {x}\n' for q,x in A[kk]['faq_extra']+o['faq']] + [f'Guide: {g_["title"]} – {gurl(o,n)}\n{g_["answer"]}\n' for n,g_ in enumerate(G[kk]['arts'])] + [f'Guide: {g_["title"]} – {lurl(o,n)}\n'+'\n'.join((v if isinstance(v,str) else v[0]+': '+v[1]) for kd,v in g_['els'] if kd not in 'TD')+'\n' for n,g_ in enumerate(GL.get(kk,[]))]
open(f'{OUT}/llms-full.txt','w').write('\n'.join(full)+'\n')
open(f'{OUT}/{IDXKEY}.txt','w').write(IDXKEY)
shutil.copy(os.path.join(os.path.dirname(__file__),'fs.js'), f'{OUT}/fs.js')
# app-ads.txt must be at the root of the Play developer website (bigfont.app) for AdMob
shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','app-ads.txt'), f'{OUT}/app-ads.txt')
open(f'{OUT}/_headers','w').write('/img/*\n  Cache-Control: public, max-age=31536000, immutable\n/*.png\n  Cache-Control: public, max-age=604800\n/*.webp\n  Cache-Control: public, max-age=604800\n')
open(f'{OUT}/404.html','w').write(open(f'{OUT}/index.html').read())
print('built', BASE)

# brand guides (English) + Guides carousel; see postbuild_brand.py
import postbuild_brand; postbuild_brand.run(BASE, OUT)

# text size test tool page (/text-size-test/) in every language; see postbuild_text_size_test.py
import subprocess; subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'postbuild_text_size_test.py'), OUT, OUT, TODAY], check=True)

# "More apps" carousel (id="more-apps") on every page, same as capturescreenrecorder.com; see other_apps/other_apps.py
subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'other_apps', 'other_apps.py'), OUT, 'bigfont'], check=True)

# "About the developer: HDP Solutions Group" section above the footer of every page, 74 languages; see postbuild_hdp.py
import postbuild_hdp; print('hdp-dev:', postbuild_hdp.run(OUT), 'pages')

# keep the articles of some languages out of Google (pages stay online); must run last; see postbuild_noindex.py
import postbuild_noindex; print('hidden from Google:', postbuild_noindex.run(OUT), 'pages')
