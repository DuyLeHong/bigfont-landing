"""BigFont: add the text size test page (/text-size-test/) in every language, link it from
home + guide carousels and guide articles, update sitemap + llms.
build.py runs it on its output: python3 postbuild_text_size_test.py OUT OUT [DATE]
Or BASE OUT DATE: copies BASE to OUT first and writes OUT/../changed.txt.
Strings for every language are in text_size_test/<code>.json."""
import json, re, os, sys, shutil, html, hashlib
BASE, OUT = sys.argv[1], sys.argv[2]
import datetime
DATE = sys.argv[3] if len(sys.argv) > 3 else datetime.date.today().isoformat()  # build date (rule: lastmod = build date)
INPLACE = os.path.abspath(BASE) == os.path.abspath(OUT)
W = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'text_size_test')
LANGS = json.load(open(f'{W}/langs.json'))['bigfont']
SLUG = 'text-size-test'
SHELL = 'guides/bigger-text-than-android-maximum'
E = html.escape
if not INPLACE:
    if os.path.exists(OUT): shutil.rmtree(OUT)
    shutil.copytree(BASE, OUT)
changed = set()
# the app sets 50%-500% since 5.50: no page text, slider or chip goes past 500%
_K = re.compile(r'(?<!\d)1[\u00a0\u202f .,]?000(?!\d)|(?<!\d)১০০০(?!\d)|(?<!\d)۱۰۰۰(?!\d)|(?<!\d)١٠٠٠(?!\d)|(?<!\d)१०००(?!\d)')
_R = {'1':'500','১':'৫০০','۱':'۵۰۰','١':'٥٠٠','१':'५००'}
def cap500(v):
    if isinstance(v, str): return _K.sub(lambda m: _R[m.group()[0]], v)
    if isinstance(v, dict): return {a: cap500(b) for a, b in v.items()}
    if isinstance(v, list): return [cap500(b) for b in v]
    return v
def rd(p): return open(os.path.join(OUT, p), encoding='utf-8').read()
def wr(p, s):
    full = os.path.join(OUT, p); os.makedirs(os.path.dirname(full), exist_ok=True)
    old = open(full, encoding='utf-8').read() if os.path.exists(full) else None
    if old != s:
        open(full, 'w', encoding='utf-8').write(s); changed.add(p)
def pre(code): return '' if code == 'en' else code + '/'

def pctfmt(t):
    blob = ' '.join(t.values())
    if re.search(r'%200', blob): return '%{v}'
    if re.search(r'%[\u00a0 ]200', blob): return '%\u00a0{v}'
    if re.search(r'200[\u00a0 \u202f]%', blob): return '{v}\u00a0%'
    return '{v}%'

CSS = ('<style>/*tsz*/'
 '.tsz{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,360px);grid-template-areas:"ctl phone" "more phone";grid-template-rows:auto 1fr;gap:16px 28px;align-items:start;margin:24px 0}'
 '.tsz-ctl{grid-area:ctl}.tsz-more{grid-area:more;display:grid;gap:14px;background:#fff;border:1px solid var(--line);border-radius:20px;padding:20px}.tsz-more label{font-weight:800}.tsz-phone{grid-area:phone}'
 '.tsz-ctl{background:#fff;border:1px solid var(--line);border-radius:20px;padding:20px;display:grid;gap:14px}'
 '.tsz-ctl label{font-weight:800}.tsz-ctl output{color:#137a2a;font-weight:900}'
 '.tsz-ctl input[type=range]{width:100%;accent-color:var(--green);min-height:40px}'
 '.tsz-chips{display:flex;flex-wrap:wrap;gap:8px}'
 '.tsz-chips button{font:inherit;font-weight:700;min-height:44px;padding:6px 14px;border-radius:999px;border:1px solid var(--line);background:#fff8ec;color:var(--navy);cursor:pointer}'
 '.tsz-chips button[aria-pressed=true]{background:var(--navy);color:#fff;border-color:var(--navy)}'
 '.tsz-note{margin:0;padding:10px 14px;border-radius:12px;background:#e3f6e7;color:#0f5c20;font-weight:700}.tsz-note.big{background:#fff1d6;color:#7a4b00}'
 '.tsz-more input[type=text]{font:inherit;width:100%;min-height:48px;padding:10px 14px;border:1px solid var(--line);border-radius:12px}'
 '.tsz :focus-visible{outline:3px solid #f5a623;outline-offset:2px}'
 '.tsz-phone{background:#14213d;border-radius:40px;padding:14px;box-shadow:0 20px 50px rgba(20,33,61,.25);max-width:360px;width:100%;justify-self:center}'
 '.tsz-scr{--t:1;background:#f2f4f7;border-radius:28px;height:620px;overflow:auto;overscroll-behavior:contain;font-family:system-ui,-apple-system,Roboto,"Noto Sans",sans-serif;color:#1c1c1e;line-height:1.3;overflow-wrap:anywhere}'
 '.tsz-sb{display:flex;justify-content:space-between;padding:10px 18px 4px;font-size:12px;font-weight:700}'
 '.tsz-ntf{margin:8px 10px;background:#fff;border-radius:16px;padding:10px 12px;box-shadow:0 2px 6px rgba(0,0,0,.08);display:grid;gap:2px}'
 '.tsz-ntf b{font-size:calc(12px*var(--t));color:#5b6472}.tsz-ntf span{font-size:calc(14px*var(--t))}'
 '.tsz-hd{font-weight:800;font-size:calc(16px*var(--t));padding:10px 14px;background:#fff;border-bottom:1px solid #e3e6ea}'
 '.tsz-chat{display:flex;flex-direction:column;gap:8px;padding-bottom:10px}.tsz-chat .tsz-hd{align-self:stretch}'
 '.tsz-chat p{margin:0 10px;max-width:80%;padding:8px 12px;border-radius:18px;font-size:calc(14px*var(--t));background:#fff;align-self:flex-start}'
 '.tsz-chat p.out{background:#d9f2ff;align-self:flex-end}'
 '.tsz-set{background:#fff;margin-top:6px}.tsz-set p{margin:0;padding:12px 14px;border-top:1px solid #eef0f3;font-size:calc(15px*var(--t))}'
 '.tsz-cta{background:#fff;border:1px solid var(--line);border-radius:20px;padding:22px;margin:28px 0}.tsz-cta h2{margin:0 0 8px}'
 '.tsz-link{font-weight:700}'
 '@media (max-width:820px){.tsz{grid-template-columns:1fr;grid-template-areas:"ctl" "phone" "more";grid-template-rows:auto}.tsz-ctl{padding:14px;gap:10px}.tsz-scr{height:min(460px,60vh)}}'
 '</style>\n')

JS = r'''<script>(function(){var d=JSON.parse(document.getElementById('tsz-d').textContent),r=document.getElementById('tsz-r'),o=document.getElementById('tsz-o'),n=document.getElementById('tsz-n'),s=document.getElementById('tsz-s'),c=document.getElementById('tsz-ch'),i=document.getElementById('tsz-i'),m=document.getElementById('tsz-c3'),b=document.querySelectorAll('.tsz-chips button');function f(v){return d.fmt.replace('{v}',v)}function set(v){v=Math.max(100,Math.min(500,Math.round(v/10)*10));r.value=v;var p=f(v);o.textContent=p;r.setAttribute('aria-valuetext',p);s.style.setProperty('--t',v/100);n.textContent=v<=100?d.n100:v<=130?d.n130:v<=200?d.n200:d.nbig;n.className='tsz-note'+(v>200?' big':'');c.textContent=d.cta.replace('{n}',p);for(var k=0;k<b.length;k++)b[k].setAttribute('aria-pressed',String(+b[k].getAttribute('data-v')===v))}r.addEventListener('input',function(){set(+r.value)});for(var k=0;k<b.length;k++)b[k].addEventListener('click',function(){set(+this.getAttribute('data-v'))});i.addEventListener('input',function(){m.textContent=i.value.trim()||d.c3});set(100)})()</script>
'''

home_html = {}
report = {}
for code, hl, name in LANGS:
    t = cap500(json.load(open(f'{W}/{code}.json', encoding='utf-8')))
    fmt = pctfmt(t)
    p = pre(code)
    shell = rd(f'{p}{SHELL}/index.html')
    home = rd(f'{p}index.html')
    url = f'https://bigfont.app/{p}{SLUG}/'
    # ---- head
    h = shell
    h = re.sub(r'<title>[^<]*</title>', f'<title>{E(t["title"])} | BigFont</title>', h, 1)
    for prop, val in [('name="description"', t['meta']), ('property="og:title"', t['title']), ('property="og:description"', t['meta']),
                      ('name="twitter:title"', t['title']), ('name="twitter:description"', t['meta']), ('property="og:url"', url)]:
        h, k = re.subn(rf'(<meta {prop} content=")[^"]*(">)', lambda m: m.group(1) + E(val) + m.group(2), h, 1); assert k == 1, (code, prop)
    h = h.replace('<meta property="og:type" content="article">', '<meta property="og:type" content="website">')
    h = re.sub(r'<meta property="(og:video|article:[a-z_]+)"[^>]*>\n?', '', h)
    h = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', h, 1)
    h = h.replace(f'{SHELL}/', f'{SLUG}/')   # hreflang alternates + language menu links
    h = re.sub(r'<script type="application/ld\+json">(?:(?!</script>).)*"@type": "(?:BreadcrumbList|Article|HowTo|FAQPage|VideoObject)"(?:(?!</script>).)*</script>\n?', '', h, flags=re.S)
    crumb = re.search(r'<nav class="crumb"><a href="([^"]*)">([^<]*)</a>', h)
    brand_href, brand = crumb.group(1), crumb.group(2)
    ld = [
     {"@context": "https://schema.org", "@type": "WebApplication", "name": t['title'], "url": url, "description": t['meta'],
      "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any", "browserRequirements": "Requires JavaScript",
      "isAccessibleForFree": True, "inLanguage": hl, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
      "publisher": {"@id": "https://bigfont.app/#org"}, "dateModified": DATE},
     {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
      {"@type": "ListItem", "position": 1, "name": brand, "item": f"https://bigfont.app/{p}"},
      {"@type": "ListItem", "position": 2, "name": t['crumb'], "item": url}]},
     {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": hl, "mainEntity": [
      {"@type": "Question", "name": t[f'q{i}'], "acceptedAnswer": {"@type": "Answer", "text": t[f'a{i}']}} for i in (1, 2, 3)]}]
    ldh = ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False).replace('</', '<\\/') + '</script>\n' for x in ld)
    h = h.replace('</head>', ldh + CSS + '</head>', 1)
    # ---- play links with utm_content
    def tag(m):
        u = m.group(0)
        return u.replace('%26utm_campaign%3D', '%26utm_content%3Dtext_size_test%26utm_campaign%3D') if 'utm_campaign' in u else u
    h = re.sub(r'href="https://play\.google\.com/store/apps/details\?id=com\.hdpsolutions\.bigfont[^"]*"', tag, h)
    # ---- article
    art = re.search(r'<article class="art(?: long)?">[\s\S]*?</article>', h).group(0)
    cta_p = re.search(r'<p class="cta">[\s\S]*?</p>', art).group(0)
    btn = re.search(r'<a class="btn"[\s\S]*?</a>', cta_p).group(0)
    rate = (re.search(r'<p class="rate">[\s\S]*?</p>', art) or re.search(r'x^', '')) 
    rate = rate.group(0) if rate else ''
    gsec = re.search(r'<section class="guides" id="guides"><div class="wrap"><h2>([^<]*)</h2>(<ul class="grid glist">[\s\S]*?</ul>)', home)
    g_h, g_ul = gsec.group(1), gsec.group(2)
    p100 = fmt.format(v=100)
    chips = ''.join(f'<button type="button" data-v="{v}" aria-pressed="{"true" if v == 100 else "false"}">' +
                    (E(t['chip_normal']) + ' ' if v == 100 else '') + E(fmt.format(v=v)) + '</button>' for v in (100, 130, 150, 200, 300, 500))
    data = {'fmt': fmt, 'n100': t['note_100'], 'n130': t['note_130'], 'n200': t['note_200'], 'nbig': t['note_big'], 'cta': t['cta_h'], 'c3': t['chat_3']}
    faq = ''.join(f'<details open><summary><h3>{E(t[f"q{i}"])}</h3></summary><p>{E(t[f"a{i}"])}</p></details>' for i in (1, 2, 3))
    new = (f'<article class="art"><div class="wrap">\n'
     f'<nav class="crumb"><a href="{brand_href}">{E(brand)}</a> › <span>{E(t["crumb"])}</span></nav>\n'
     f'<h1>{E(t["h1"])}</h1>\n<p class="answer">{E(t["answer"])}</p>\n'
     f'<div class="tsz"><div class="tsz-ctl">'
     f'<label for="tsz-r">{E(t["size_label"])}: <output id="tsz-o" for="tsz-r">{E(p100)}</output></label>'
     f'<input type="range" id="tsz-r" min="100" max="500" step="10" value="100" aria-valuetext="{E(p100)}">'
     f'<div class="tsz-chips" role="group" aria-label="{E(t["size_label"])}">{chips}</div>'
     f'</div><div class="tsz-more">'
     f'<p class="tsz-note" id="tsz-n" aria-live="polite">{E(t["note_100"])}</p>'
     f'<label for="tsz-i">{E(t["own_label"])}</label><input type="text" id="tsz-i" maxlength="140" placeholder="{E(t["own_ph"])}" autocomplete="off">'
     f'</div>'
     f'<div class="tsz-phone" role="region" aria-label="{E(t["phone_label"])}"><div class="tsz-scr" id="tsz-s">'
     f'<div class="tsz-sb" dir="ltr"><span>9:41</span><span>5G ▮</span></div>'
     f'<div class="tsz-ntf"><b>{E(t["notif_app"])}</b><span>{E(t["notif_text"])}</span></div>'
     f'<div class="tsz-chat"><div class="tsz-hd">{E(t["chat_name"])}</div><p>{E(t["chat_1"])}</p><p class="out">{E(t["chat_2"])}</p><p id="tsz-c3">{E(t["chat_3"])}</p></div>'
     f'<div class="tsz-set"><div class="tsz-hd">{E(t["set_title"])}</div><p>{E(t["set_1"])}</p><p>{E(t["set_2"])}</p><p>{E(t["set_3"])}</p></div>'
     f'</div></div></div>\n'
     f'<p class="tip"><span aria-hidden="true">💡</span> {E(t["tip"])}</p>\n'
     f'<div class="tsz-cta"><h2 id="tsz-ch">{E(t["cta_h"].replace("{n}", p100))}</h2><p>{E(t["cta_p"])}</p><p class="cta">{btn}</p>{rate}</div>\n'
     f'<h2>{E(t["faq_h"])}</h2>{faq}\n'
     f'<h2>{g_h}</h2>{g_ul}\n'
     f'<script type="application/json" id="tsz-d">{json.dumps(data, ensure_ascii=False).replace("</", "<\\/")}</script>\n{JS}'
     f'</div></article>')
    h = h.replace(art, new, 1)
    wr(f'{p}{SLUG}/index.html', h)
    report[code] = fmt
    # ---- card + guide link (homes and guide pages of this language)
    card = (f'<li class="card"><a href="/{p}{SLUG}/"><span class="ic" aria-hidden="true">🔍</span>'
            f'<h3>{E(t["card_title"])}</h3><p>{E(t["card_desc"])}</p></a></li>')
    link = f'<p class="tsz-link"><span aria-hidden="true">🔍</span> <a href="/{p}{SLUG}/">{E(t["guide_link"])}</a></p>\n'
    targets = [f'{p}index.html'] + [f'{p}guides/{g}/index.html' for g in sorted(os.listdir(os.path.join(OUT, p + 'guides')))
                                    if os.path.exists(os.path.join(OUT, p + 'guides', g, 'index.html'))]
    for tp in targets:
        s = rd(tp)
        if f'/{p}{SLUG}/' in s: continue
        s2 = s.replace('<ul class="grid glist">', '<ul class="grid glist">' + card, 1)
        if '/guides/' in tp:
            s2 = s2.replace('<p class="cta">', link + '<p class="cta">', 1)
            if '.tsz-link' not in s2: s2 = s2.replace('</head>', '<style>.tsz-link{font-weight:700}</style>\n</head>', 1)
        assert s2 != s, tp
        wr(tp, s2)

# ---- sitemap: add the tool URL set; bump lastmod of changed pages
sm = rd('sitemap.xml')
alts = ''.join(f'\n<xhtml:link rel="alternate" hreflang="{hl}" href="https://bigfont.app/{pre(c)}{SLUG}/"/>' for c, hl, n in LANGS)
alts += f'\n<xhtml:link rel="alternate" hreflang="x-default" href="https://bigfont.app/{SLUG}/"/>'
add = ''.join(f'<url><loc>https://bigfont.app/{pre(c)}{SLUG}/</loc><lastmod>{DATE}</lastmod>{alts}\n</url>\n' for c, hl, n in LANGS)
def bump(m):
    loc = m.group(1); path = loc.replace('https://bigfont.app/', '') + 'index.html'
    return m.group(0).replace(m.group(2), DATE) if path in changed else m.group(0)
sm = re.sub(r'<url><loc>([^<]*)</loc><lastmod>([^<]*)</lastmod>', bump, sm)
if f'/{SLUG}/</loc>' not in sm: sm = sm.replace('</urlset>', add + '</urlset>')
wr('sitemap.xml', sm)
# ---- llms
en = cap500(json.load(open(f'{W}/en.json')))
blk = (f'\n## Online text size test\n- https://bigfont.app/{SLUG}/ : {en["meta"]} '
       f'Available in {len(LANGS)} languages (e.g. https://bigfont.app/vi/{SLUG}/). The preview runs in the browser; nothing is uploaded.\n')
for f in ('llms.txt', 'llms-full.txt'):
    if os.path.exists(os.path.join(OUT, f)):
        s = rd(f)
        if SLUG not in s:
            s = s.replace('\n## Best for', blk + '\n## Best for', 1) if '\n## Best for' in s else s + blk
            wr(f, s)
if not INPLACE: open(os.path.join(OUT, '..', 'changed.txt'), 'w').write('\n'.join(sorted(changed)))
print('changed', len(changed)); print(json.dumps(report, ensure_ascii=False))
