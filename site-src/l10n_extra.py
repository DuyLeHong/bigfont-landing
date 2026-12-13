# -*- coding: utf-8 -*-
"""Per-language localisation data and text normalisers used by build.py.

TM      footer trademark line (74 langs)
LANGW   the word "Language" for the language menu label (langs that had only an emoji)
num100k / n98   locale number formats for the facts block
norm()  percent-sign style, native digits (fa, bn) per language
"""
import re

TM = {
'en':'Google Play and the Google Play logo are trademarks of Google LLC.',
'zh-TW':'Google Play 和 Google Play 標誌是 Google LLC 的商標。',
'zh-HK':'Google Play 和 Google Play 標誌是 Google LLC 的商標。',
'zh-CN':'Google Play 和 Google Play 徽标是 Google LLC 的商标。',
'pt-BR':'Google Play e o logotipo do Google Play são marcas registradas da Google LLC.',
'pt-PT':'Google Play e o logótipo do Google Play são marcas comerciais da Google LLC.',
'th':'Google Play และโลโก้ Google Play เป็นเครื่องหมายการค้าของ Google LLC',
'ar':'Google Play وشعار Google Play هما علامتان تجاريتان لشركة Google LLC.',
'es':'Google Play y el logotipo de Google Play son marcas comerciales de Google LLC.',
'vi':'Google Play và biểu trưng Google Play là các nhãn hiệu của Google LLC.',
'ko':'Google Play 및 Google Play 로고는 Google LLC의 상표입니다.',
'ja':'Google Play および Google Play ロゴは Google LLC の商標です。',
'ru':'Google Play и логотип Google Play являются товарными знаками корпорации Google LLC.',
'id':'Google Play dan logo Google Play adalah merek dagang Google LLC.',
'ms':'Google Play dan logo Google Play ialah tanda dagangan Google LLC.',
'he':'Google Play והלוגו של Google Play הם סימנים מסחריים של Google LLC.',
'hi':'Google Play और Google Play लोगो, Google LLC के ट्रेडमार्क हैं।',
'tr':'Google Play ve Google Play logosu, Google LLC’nin ticari markalarıdır.',
'it':'Google Play e il logo di Google Play sono marchi di Google LLC.',
'uk':'Google Play і логотип Google Play є торговельними марками компанії Google LLC.',
'sr':'Google Play и логотип Google Play су заштићени знакови компаније Google LLC.',
'kk':'Google Play және Google Play логотипі — Google LLC компаниясының сауда белгілері.',
'ky':'Google Play жана Google Play логотиби — Google LLC компаниясынын соода белгилери.',
'mn':'Google Play болон Google Play-н лого нь Google LLC-н барааны тэмдэг юм.',
'ka':'Google Play და Google Play-ს ლოგო Google LLC-ის სავაჭრო ნიშნებია.',
'gl':'Google Play e o logotipo de Google Play son marcas comerciais de Google LLC.',
'is':'Google Play og Google Play merkið eru vörumerki Google LLC.',
'rm':'Google Play ed il logo da Google Play èn marcas da Google LLC.',
'zu':'I-Google Play nelogo ye-Google Play yizimpawu zokuhweba ze-Google LLC.',
'ur':'Google Play اور Google Play کا لوگو Google LLC کے ٹریڈ مارکس ہیں۔',
'mr':'Google Play आणि Google Play लोगो हे Google LLC चे ट्रेडमार्क आहेत.',
'ne':'Google Play र Google Play लोगो Google LLC का ट्रेडमार्क हुन्।',
'gu':'Google Play અને Google Play લોગો Google LLC ના ટ્રેડમાર્ક છે.',
'pa':'Google Play ਅਤੇ Google Play ਲੋਗੋ Google LLC ਦੇ ਟ੍ਰੇਡਮਾਰਕ ਹਨ।',
'ta':'Google Play மற்றும் Google Play லோகோ ஆகியவை Google LLC நிறுவனத்தின் வர்த்தக முத்திரைகள்.',
'te':'Google Play మరియు Google Play లోగో అనేవి Google LLC ట్రేడ్‌మార్క్‌లు.',
'kn':'Google Play ಮತ್ತು Google Play ಲೋಗೋ Google LLC ನ ಟ್ರೇಡ್‌ಮಾರ್ಕ್‌ಗಳಾಗಿವೆ.',
'ml':'Google Play, Google Play ലോഗോ എന്നിവ Google LLC-യുടെ വ്യാപാരമുദ്രകളാണ്.',
'si':'Google Play සහ Google Play ලාංඡනය Google LLC හි වෙළඳ ලකුණු වේ.',
'my':'Google Play နှင့် Google Play လိုဂိုတို့သည် Google LLC ၏ ကုန်အမှတ်တံဆိပ်များ ဖြစ်သည်။',
'km':'Google Play និងនិមិត្តសញ្ញា Google Play គឺជាពាណិជ្ជសញ្ញារបស់ Google LLC។',
'lo':'Google Play ແລະ ໂລໂກ້ Google Play ເປັນເຄື່ອງໝາຍການຄ້າຂອງ Google LLC.',
'fr':'Google Play et le logo Google Play sont des marques de Google LLC.',
'de':'Google Play und das Google Play-Logo sind Marken von Google LLC.',
'nl':'Google Play en het Google Play-logo zijn handelsmerken van Google LLC.',
'pl':'Google Play i logo Google Play są znakami towarowymi firmy Google LLC.',
'sv':'Google Play och Google Play-logotypen är varumärken som tillhör Google LLC.',
'da':'Google Play og Google Play-logoet er varemærker tilhørende Google LLC.',
'no':'Google Play og Google Play-logoen er varemerker for Google LLC.',
'fi':'Google Play ja Google Play ‑logo ovat Google LLC:n tavaramerkkejä.',
'ca':'Google Play i el logotip de Google Play són marques comercials de Google LLC.',
'cs':'Google Play a logo Google Play jsou ochranné známky společnosti Google LLC.',
'sk':'Google Play a logo Google Play sú ochranné známky spoločnosti Google LLC.',
'hu':'A Google Play és a Google Play-logó a Google LLC védjegyei.',
'ro':'Google Play și sigla Google Play sunt mărci comerciale ale Google LLC.',
'hr':'Google Play i logotip Google Play zaštitni su znakovi tvrtke Google LLC.',
'sl':'Google Play in logotip Google Play sta blagovni znamki družbe Google LLC.',
'bg':'Google Play и логото на Google Play са търговски марки на Google LLC.',
'be':'Google Play і лагатып Google Play з’яўляюцца таварнымі знакамі кампаніі Google LLC.',
'mk':'Google Play и логото на Google Play се трговски марки на Google LLC.',
'el':'Το Google Play και το λογότυπο Google Play είναι εμπορικά σήματα της Google LLC.',
'lt':'„Google Play“ ir „Google Play“ logotipas yra „Google LLC“ prekių ženklai.',
'lv':'Google Play un Google Play logotips ir uzņēmuma Google LLC preču zīmes.',
'fa':'Google Play و نشان‌واره Google Play علامت‌های تجاری Google LLC هستند.',
'af':'Google Play en die Google Play-logo is handelsmerke van Google LLC.',
'sw':'Google Play na nembo ya Google Play ni chapa za biashara za Google LLC.',
'fil':'Ang Google Play at ang logo ng Google Play ay mga trademark ng Google LLC.',
'et':'Google Play ja Google Play logo on ettevõtte Google LLC kaubamärgid.',
'sq':'Google Play dhe logoja e Google Play janë marka tregtare të Google LLC.',
'az':'Google Play və Google Play loqosu Google LLC şirkətinin ticarət nişanlarıdır.',
'eu':'Google Play eta Google Play-ren logotipoa Google LLC-ren marka komertzialak dira.',
'hy':'Google Play-ը և Google Play-ի լոգոն Google LLC-ի ապրանքային նշաններն են։',
'bn':'Google Play এবং Google Play লোগো হলো Google LLC-এর ট্রেডমার্ক।',
'am':'Google Play እና የGoogle Play አርማ የGoogle LLC የንግድ ምልክቶች ናቸው።',
}

LANGW = {
'uk':'Мова','sr':'Језик','kk':'Тіл','ky':'Тил','mn':'Хэл','ka':'ენა','gl':'Idioma','is':'Tungumál','rm':'Lingua','zu':'Ulimi',
'ur':'زبان','mr':'भाषा','ne':'भाषा','gu':'ભાષા','pa':'ਭਾਸ਼ਾ','ta':'மொழி','te':'భాష','kn':'ಭಾಷೆ','ml':'ഭാഷ','si':'භාෂාව',
'my':'ဘာသာစကား','km':'ភាសា','lo':'ພາສາ','fr':'Langue','de':'Sprache','nl':'Taal','pl':'Język','pt-PT':'Idioma','sv':'Språk',
'da':'Sprog','no':'Språk','fi':'Kieli','ca':'Idioma','cs':'Jazyk','sk':'Jazyk','hu':'Nyelv','ro':'Limbă','hr':'Jezik','sl':'Jezik',
'bg':'Език','be':'Мова','mk':'Јазик','el':'Γλώσσα','lt':'Kalba','lv':'Valoda','zh-CN':'语言','fa':'زبان','af':'Taal','sw':'Lugha',
'fil':'Wika','et':'Keel','sq':'Gjuha','az':'Dil','eu':'Hizkuntza','hy':'Լեզու','bn':'ভাষা','am':'ቋንቋ',
}

RTL = {'ar', 'he', 'fa', 'ur'}
_DOT = set('pt-BR es vi id tr it sr gl is de nl da ca ro hr sl mk el eu'.split())
_SPACE = set('ru uk kk ky ka rm fr pl pt-PT sv no fi cs sk hu bg be lt lv af et sq az hy'.split())
_LAKH = set('hi mr ne gu pa ta te kn ml si ur'.split())
LRM = '\u200e'

def num100k(k):
    """'100,000+' written the way the language groups thousands."""
    if k == 'fa': s = '۱۰۰٬۰۰۰+'
    elif k == 'bn': s = '১,০০,০০০+'
    elif k in _LAKH: s = '1,00,000+'
    elif k in _DOT: s = '100.000+'
    elif k in _SPACE: s = '100\u00a0000+'
    else: s = '100,000+'
    return s + (LRM if k in RTL else '')

def n98(k):
    return {'fa': '۹۸', 'bn': '৯৮'}.get(k, '98')

def android_req(k):
    # the trailing "+" would jump to the left of the text in a right-to-left paragraph
    return 'Android 7.0+' + (LRM if k in RTL else '')

# ---- percent sign style -------------------------------------------------
PCT_SPACE = set('fr de sv da no fi cs sk sl hr lt lv gl ca bg'.split())   # 200 %
PCT_TIGHT = set('es sr be mk et'.split())                                  # 200%
PCT_BEFORE = {'tr': '%', 'eu': '%\u00a0'}                                  # %200 / % 200
_SP = '[ \u00a0\u202f]'

def _pct(k, s):
    if k in PCT_SPACE:
        return re.sub(r'(\d)' + _SP + r'?%', '\\1\u00a0%', s)
    if k in PCT_TIGHT:
        return re.sub(r'(\d)' + _SP + r'%', r'\1%', s)
    if k in PCT_BEFORE:
        s = re.sub(r'(?<![\d%])(\d+(?:[.,]\d+)?)' + _SP + r'?%', lambda m: PCT_BEFORE[k] + m.group(1), s)
        return re.sub(r'%' + _SP + r'?(\d)', lambda m: PCT_BEFORE[k] + m.group(1), s)
    return s

# ---- native digits (Persian, Bengali) ------------------------------------
_DIG = {'fa': '۰۱۲۳۴۵۶۷۸۹', 'bn': '০১২৩৪৫৬৭৮৯'}
_NUM = re.compile(r'(?<![A-Za-z0-9.,/_#-])(?:[A-Za-z][A-Za-z.]*[ \u00a0])?\d+(?:[.,]\d+)*(?:[ \u00a0]?%)?(?![A-Za-z0-9_/-])')

def _digits(k, s):
    d = _DIG.get(k)
    if not d: return s
    def rep(m):
        t = m.group(0)
        if t[0].isalpha(): return t          # "Android 14", "Font 5.38": a number led by a Latin word stays Latin
        t = t.translate({48 + i: d[i] for i in range(10)})
        if k == 'fa': t = t.replace('%', '٪').replace(',', '٬').replace('.', '٫')
        return t
    return _NUM.sub(rep, s)

def norm(k, s):
    """Normalise one visible string for language k."""
    return _digits(k, _pct(k, s))

SKIP_KEYS = {'path', 'hl', 'html_lang', 'dir', 'og', 'shots', 'imgs', 'imglist', 'lname', 'footer'}

def norm_tree(k, o, key=None):
    if key in SKIP_KEYS: return o
    if isinstance(o, str): return norm(k, o)
    if isinstance(o, dict): return {kk: norm_tree(k, v, kk) for kk, v in o.items()}
    if isinstance(o, tuple): return tuple(norm_tree(k, v) for v in o)
    if isinstance(o, list): return [norm_tree(k, v) for v in o]
    return o

# ---- meta description for the languages that only had the short store line ----
_END = '.。!?؟।։።۔។။'
def first_sentence(s):
    for i, ch in enumerate(s):
        if ch in _END and (i + 1 == len(s) or s[i + 1] in ' \u00a0' or ch in '。') and not (ch == '.' and i + 1 < len(s) and s[i + 1:i + 2].isdigit()):
            return s[:i + 1]
    return s

def rich_desc(k, short, about):
    """Short store line + the answer-first sentence, so the snippet is a full, natural sentence pair."""
    fs = first_sentence(about)
    term = fs[-1] if fs and fs[-1] in _END else '.'
    joiner = '' if term == '。' else ' '
    short = short.rstrip(' .')
    return f'{short}{term}{joiner}{fs}'

# scripts with tall or joined glyphs: negative tracking breaks joins, 1.1 line height clips marks
TALL = set('th lo km my hi mr ne bn gu pa ta te kn ml si ar fa ur he am ka hy zh-TW zh-HK zh-CN ja ko'.split())

def _is(langs):
    return ':is(' + ','.join(f':lang({l})' for l in sorted(langs)) + ')'

def script_css():
    """Typography that depends on the script, appended after the scaled site CSS (no font sizes here)."""
    cjk = {'zh-TW', 'zh-HK', 'zh-CN', 'ja', 'ko', 'zh'}
    tall = (TALL - cjk) | set()
    body = set('th lo km my bn hi mr ne gu pa ta te kn ml si ar fa am'.split())
    return (
        f'{_is(TALL | {"zh"})} :is(h1,h2,h3,.brand){{letter-spacing:0}}'
        f'{_is(tall)} h1{{line-height:1.35}}{_is(tall)} h2{{line-height:1.4}}{_is(tall)} :is(.card h3,.steps h3){{line-height:1.45}}'
        f'{_is(cjk)} h1{{line-height:1.25}}{_is(cjk)} h2{{line-height:1.3}}'
        f'{_is(body)} body{{line-height:1.75}}:lang(ur) body{{line-height:2}}:lang(ur) h1{{line-height:1.7}}:lang(ur) h2{{line-height:1.7}}'
        ':is(:lang(ja),:lang(zh)){line-break:strict}'
        '@media (max-width:480px){h1{-webkit-hyphens:auto;hyphens:auto}}'
        '[dir=rtl] .facts dd,[dir=rtl] output{unicode-bidi:plaintext}'
    )
