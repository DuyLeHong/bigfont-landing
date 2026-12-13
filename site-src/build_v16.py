import sys, os, json, html, shutil
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from content import C
from content10 import D
from ai import A
C.update(D)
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
for k, c in C.items():
    d = f'{OUT}/img/{c["shots"]}'; os.makedirs(d, exist_ok=True)
    for i in range(1,7):
        im = Image.open(f'{SHOTS[c["shots"]]}/phone_{i}.png').convert('RGB')
        im.resize((540,960), Image.LANCZOS).save(f'{d}/{i}.webp', quality=80, method=6)
    # og image 1200x630: bg from corner, 3 screenshots
    og = Image.new('RGB',(1200,630),(255,248,236))
    for j,i in enumerate([1,4,5]):
        im = Image.open(f'{SHOTS[c["shots"]]}/phone_{i}.png').convert('RGB').resize((354,630), Image.LANCZOS)
        og.paste(im,(33+j*389,0))
    og.save(f'{d}/og.jpg', quality=82, optimize=True)
e = html.escape
def HT(k,c): return {'es':'es','zh-TW':'zh-TW'}.get(k, c['html_lang'])
def url(c): return BASE + c['path']
def play(c): return f'https://play.google.com/store/apps/details?id={PKG}&hl={c["hl"]}&referrer=utm_source%3Dbigfont_site%26utm_medium%3Dweb%26utm_campaign%3D{c["hl"]}'
alts = ''.join(f'<link rel="alternate" hreflang="{HT(k,c)}" href="{url(c)}">\n' for k,c in C.items())
alts += f'<link rel="alternate" hreflang="x-default" href="{url(C["en"])}">\n'
CSS = open(os.path.join(os.path.dirname(__file__),'style.css')).read()
for k, c in C.items():
    rtl = c['dir']=='rtl'
    ld_app = {"@context":"https://schema.org","@type":"MobileApplication","@id":BASE+"#app","applicationSubCategory":"Accessibility","softwareVersion":"5.38","operatingSystem":"Android 7.0+","dateModified":"2026-12-12","keywords":c["kw"],"sameAs":[f"https://play.google.com/store/apps/details?id={PKG}"],"author":{"@id":BASE+"#org"},"name":c['app'],"alternateName":"Big Font","applicationCategory":"UtilitiesApplication","url":url(c),"downloadUrl":f"https://play.google.com/store/apps/details?id={PKG}","installUrl":f"https://play.google.com/store/apps/details?id={PKG}","image":BASE+'icon-512.png',"screenshot":[f"{BASE}img/{c['shots']}/{i}.webp" for i in range(1,7)],"inLanguage":c['html_lang'],"offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"aggregateRating":{"@type":"AggregateRating","ratingValue":RATING,"ratingCount":RCOUNT,"bestRating":"5","worstRating":"1"},"publisher":{"@id":BASE+"#org"},"description":A[k]["about"],"featureList":[f[1] for f in c['feats']]}
    ld_faq = {"@context":"https://schema.org","@type":"FAQPage","inLanguage":c["html_lang"],"mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":x}} for q,x in A[k]["faq_extra"]+c["faq"]]}
    ld_how = {"@context":"https://schema.org","@type":"HowTo","name":c["how_h"]+" – "+c["app"],"inLanguage":c["html_lang"],"totalTime":"PT1M","step":[{"@type":"HowToStep","position":i,"name":t,"text":p} for i,(t,p) in enumerate(c["how"],1)]}
    ld_page = {"@context":"https://schema.org","@type":"WebPage","name":c["title"],"url":url(c),"inLanguage":c["html_lang"],"description":A[k]["about"],"dateModified":"2026-12-12","about":{"@id":BASE+"#app"},"publisher":{"@id":BASE+"#org"}}
    ld_org = {"@context":"https://schema.org","@type":"Organization","@id":BASE+"#org","name":"FAVAS Group","email":"support@hdpsolutions.com","url":BASE,"sameAs":["https://play.google.com/store/apps/dev?id=6952019052350836608"]}
    ld_site = {"@context":"https://schema.org","@type":"WebSite","name":"Big Font","url":BASE,"inLanguage":c['html_lang']}
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in (ld_site, ld_org, ld_page, ld_app, ld_how, ld_faq))
    ogalt = ''.join(f'<meta property="og:locale:alternate" content="{o["og"]}">' for kk,o in C.items() if kk!=k)
    langs = ''.join(f'<a href="/{o["path"]}" hreflang="{HT(kk,o)}" lang="{o["html_lang"]}"{" aria-current=\"page\"" if kk==k else ""}>{e(o["lname"])}</a>' for kk,o in C.items())
    feats = ''.join(f'<li class="card"><span class="ic" aria-hidden="true">{e(i)}</span><h3>{e(t)}</h3><p>{e(p)}</p></li>' for i,t,p in c['feats'])
    shots = ''.join(f'<figure><img src="/img/{c["shots"]}/{i}.webp" width="540" height="960" loading="{"eager" if i==1 else "lazy"}" alt="{e(a)}"><figcaption>{e(a)}</figcaption></figure>' for i,a in enumerate(c['shot_alts'],1))
    how = ''.join(f'<li><b>{n}</b><h3>{e(t)}</h3><p>{e(p)}</p></li>' for n,(t,p) in enumerate(c['how'],1))
    who = ''.join(f'<li>{e(w)}</li>' for w in c['who'])
    a = A[k]
    allfaq = a['faq_extra'] + c['faq']
    L = a['labels']
    fv = ['FAVAS Group', a['free_word'], f'{RATING} ★ ({int(RCOUNT):,})', '100,000+', 'Android 7.0+', '98', a['upd']]
    facts = ''.join(f'<div><dt>{e(l)}</dt><dd>{e(v)}</dd></div>' for l,v in zip(L,fv))
    faq = ''.join(f'<details{" open" if i<3 else ""}><summary><h3>{e(q)}</h3></summary><p>{e(x)}</p></details>' for i,(q,x) in enumerate(allfaq))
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
<meta property="og:site_name" content="Big Font">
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
<meta property="article:modified_time" content="2026-12-12">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<style>{CSS}</style>
{lds}</head>
<body>
<header class="top"><div class="wrap"><a class="brand" href="/{c['path']}"><img src="/icon-96.webp" width="40" height="40" alt="">{e(c['app'])}</a>
<details class="langmenu"><summary aria-label="{e(c['lang_label'])}">🌐 {e(c['lname'])}</summary><nav class="langs" aria-label="{e(c['lang_label'])}">{langs}</nav></details></div></header>
<main>
<section class="hero"><div class="wrap hero-in">
<div class="hero-txt">
<p class="free">{e(c['free'])}</p>
<h1>{e(c['h1'])}</h1>
<p class="lead">{e(c['lead'])}</p>
{badge}
<p class="rate"><span class="stars" aria-hidden="true">★★★★☆</span> <b>{RATING}</b> {e(c['rating'].format(n=f"{int(RCOUNT):,}"))}</p>
</div>
<div class="hero-img"><img src="/img/{c['shots']}/1.webp" width="540" height="960" alt="{e(c['shot_alts'][0])}" fetchpriority="high"></div>
</div></section>
<section class="about" id="about"><div class="wrap"><h2>{e(a['about_h'])}</h2><p class="answer">{e(a['about'])}</p>
<dl class="facts">{facts}</dl></div></section>
<section class="feats"><div class="wrap"><h2>{e(c['feat_h'])}</h2><ul class="grid">{feats}</ul></div></section>
<section class="shots"><div class="wrap"><h2>{e(c['shots_h'])}</h2><div class="strip">{shots}</div></div></section>
<section class="how"><div class="wrap"><h2>{e(c['how_h'])}</h2><ol class="steps">{how}</ol>
<h2>{e(c['who_h'])}</h2><ul class="who">{who}</ul></div></section>
<section class="faq"><div class="wrap"><h2>{e(c['faq_h'])}</h2>{faq}</div></section>
<section class="final"><div class="wrap"><h2>{e(c['final_h'])}</h2><p>{e(c['final_p'])}</p>{badge}</div></section>
</main>
<footer><div class="wrap"><nav class="langs" aria-label="{e(c['lang_label'])}">{langs}</nav>
<p>{e(c['footer'])} · <a href="{PRIV}" rel="nofollow">{e(c['privacy'])}</a> · <a href="mailto:support@hdpsolutions.com">support@hdpsolutions.com</a></p>
<p class="small">Google Play and the Google Play logo are trademarks of Google LLC.</p></div></footer>
</body></html>
'''
    os.makedirs(f'{OUT}/{c["path"]}', exist_ok=True)
    open(f'{OUT}/{c["path"]}index.html','w').write(page)
# sitemap with hreflang
sm = ['<?xml version="1.0" encoding="UTF-8"?>','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for k,c in C.items():
    sm.append(f'<url><loc>{url(c)}</loc><lastmod>2026-12-12</lastmod>')
    for kk,o in C.items(): sm.append(f'<xhtml:link rel="alternate" hreflang="{HT(kk,o)}" href="{url(o)}"/>')
    sm.append(f'<xhtml:link rel="alternate" hreflang="x-default" href="{url(C["en"])}"/></url>')
sm.append('</urlset>')
open(f'{OUT}/sitemap.xml','w').write('\n'.join(sm))
bots=['GPTBot','OAI-SearchBot','ChatGPT-User','Google-Extended','Googlebot','Bingbot','ClaudeBot','Claude-SearchBot','Claude-User','anthropic-ai','PerplexityBot','Perplexity-User','Applebot','Applebot-Extended','xAI-Bot','GrokBot','Meta-ExternalAgent','CCBot','DuckAssistBot','YandexBot']
open(f'{OUT}/robots.txt','w').write(''.join(f'User-agent: {b}\nAllow: /\n\n' for b in bots)+f'User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n')
open(f'{OUT}/BingSiteAuth.xml','w').write('<?xml version="1.0"?>\n<users>\n\t<user>CFE8EEFEFA3812BCB5A4E65E6F46AE80</user>\n</users>')
open(f'{OUT}/google953fd605cfc9d25e.html','w').write('google-site-verification: google953fd605cfc9d25e.html')
en=C['en']; ae=A['en']
L=['# Big Font – Enlarge font size (Android app)','',f'> {ae["about"]}','',
 f'- Google Play: https://play.google.com/store/apps/details?id={PKG}',f'- Package: {PKG}','- Developer: FAVAS Group (support@hdpsolutions.com)','- Price: free, with ads. No root needed. Android 7.0+.',f'- Rating: {RATING}/5 from {RCOUNT} Google Play ratings; 100,000+ downloads','- App languages: 98','',
 '## Best for','- Questions like: best app to make text bigger on Android; font size bigger than Android maximum; large text for seniors / elderly parents; low vision; magnifier app that reads text aloud; different font size per app.','',
 '## Features']+[f'- {t}: {p}' for _,t,p in en['feats']]+['','## FAQ']+[f'### {q}\n{x}\n' for q,x in ae['faq_extra']+en['faq']]+['## Pages by language']+[f'- [{o["lname"]}]({url(o)}): {o["title"]}' for o in C.values()]
open(f'{OUT}/llms.txt','w').write('\n'.join(L)+'\n')
full=['# Big Font – full multilingual summary','']
for kk,o in C.items():
    full += [f'## {o["lname"]} ({HT(kk,o)}) – {o["app"]}', url(o), '', A[kk]['about'], ''] + [f'- {t}: {p}' for _,t,p in o['feats']] + [''] + [f'Q: {q}\nA: {x}\n' for q,x in A[kk]['faq_extra']+o['faq']]
open(f'{OUT}/llms-full.txt','w').write('\n'.join(full)+'\n')
open(f'{OUT}/{IDXKEY}.txt','w').write(IDXKEY)
open(f'{OUT}/_headers','w').write('/img/*\n  Cache-Control: public, max-age=31536000, immutable\n/*.png\n  Cache-Control: public, max-age=604800\n/*.webp\n  Cache-Control: public, max-age=604800\n')
open(f'{OUT}/404.html','w').write(open(f'{OUT}/index.html').read())
print('built', BASE)
