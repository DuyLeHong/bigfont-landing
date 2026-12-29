# -*- coding: utf-8 -*-
"""Post-build step for bigfont.app.
1. Turns every Guides list into a horizontal carousel (CSS added to each page's <style>, skipped when style.css already has it).
2. Writes the English brand guides from guides_brand.py, using the built English long guide as the page shell,
   and adds them to the English home page, sitemap.xml, llms.txt and llms-full.txt.
Usage: python3 postbuild_brand.py <BASE> <OUT>   (build.py also calls run() at the end)
Safe to run more than once on the same OUT folder."""
import sys, os, re, json, html, datetime, glob, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guides_brand import GB, BSLUGS, BICONS

MARK = '/*guides-carousel*/'
CAROUSEL = (MARK + '.glist{display:flex;grid-template-columns:none;overflow-x:auto;overscroll-behavior-x:contain;'
            'scroll-snap-type:x mandatory;gap:16px;padding:4px 2px 16px;scrollbar-width:thin}'
            '.glist>li{flex:0 0 min(300px,82%);scroll-snap-align:start}'
            '@media (min-width:1000px){.glist>li{flex-basis:calc((100% - 32px)/3)}}')
PUB = '2026-12-15'
TPL = 'guides/font-size-vs-display-size-android/'
# phone screenshots drawn by phone_shots/gen.js (see phone_shots/README.md); copied to /img/guide/en/
SHOTS = os.environ.get('PHONE_SHOTS', '/mnt/project-files/seo-site/phone-shots')
# /img/* is cached for one year: these pictures changed (app name, 29/12/2026), so they have a new address
def purl(n): return n + 'b' if n in ('samsung-4', 'xiaomi-3', 'oppo-3', 'vivo-3', 'pixel-3') else n
HERO_ALT = 'The same chat before and after: normal text, then 300% text with BigFont'
e = html.escape

def carousel(OUT):
    n = 0
    for f in glob.glob(f'{OUT}/**/*.html', recursive=True):
        s = open(f, encoding='utf-8').read()
        if MARK in s or '.glist' not in s: continue
        i = s.find('</style>', s.find('.glist'))
        if i < 0: continue
        open(f, 'w', encoding='utf-8').write(s[:i] + CAROUSEL + s[i:]); n += 1
    return n

def card(slug, ic, title, desc):
    return (f'<li class="card"><a href="/guides/{slug}/"><span class="ic" aria-hidden="true">{e(ic)}</span>'
            f'<h3>{e(title)}</h3><p>{e(desc)}</p></a></li>')

def cut(s, a, b, start=0):
    i = s.index(a, start); j = s.index(b, i)
    return s[i:j]

def shot(OUT, name, cap, cls='gfig ph'):
    from PIL import Image
    src = f'{SHOTS}/en/{name}.webp'
    os.makedirs(f'{OUT}/img/guide/en', exist_ok=True); shutil.copyfile(src, f'{OUT}/img/guide/en/{purl(name)}.webp')
    w, h = Image.open(src).size
    return (f'<figure class="{cls}{" wide" if w > h * 0.8 else ""}"><img src="/img/guide/en/{purl(name)}.webp" width="{w}" height="{h}" '
            f'loading="lazy" decoding="async" alt="{e(cap)}"><figcaption>{e(cap)}</figcaption></figure>')

def run(BASE, OUT):
    BASE = BASE.rstrip('/') + '/'
    today = __import__('os').environ.get('BUILD_DATE') or datetime.date.today().isoformat()
    n_css = carousel(OUT)
    T = open(f'{OUT}/{TPL}index.html', encoding='utf-8').read()
    head_static = cut(T, '<link rel="icon"', '<script type="application/ld+json">')
    lds = re.findall(r'<script type="application/ld\+json">.*?</script>', T, flags=re.S)
    ld_org, ld_app = lds[0], lds[1]
    def relang(x):  # language menu on an English-only page: each language goes to its own home page
        x = re.sub(r'href="/([a-z]{2,3}(?:-[a-z]{2})?)/' + re.escape(TPL) + '"', r'href="/\1/"', x)
        return x.replace(f'href="/{TPL}"', 'href="/"')
    header = relang(cut(T, '<body>', '<main>'))
    footer = relang(T[T.index('<footer'):])
    cta = cut(T, '<p class="cta">', '<h2>', T.index('<p class="cta">'))
    final = cut(T, '<section class="final">', '</main>')
    label = re.search(r'<a href="/#guides">(.*?)</a>', T).group(1)
    app = re.search(r'<a class="brand" href="/"><img[^>]*>(.*?)</a>', T).group(1)
    arts = GB['en']
    gen = re.findall(r'<li class="card"><a href="/guides/[^"]+/">.*?</li>', T, flags=re.S)  # general guides shown on the template
    for n, g in enumerate(arts):
        slug = BSLUGS[n]; u = f'{BASE}guides/{slug}/'
        heads = [v for k, v in g['els'] if k == 'H']
        toc = ''.join(f'<li><a href="#s{i}">{e(h)}</a></li>' for i, h in enumerate(heads, 1))
        body = []; cur = None; hi = si = 0
        for kd, v in g['els']:
            if kd in 'TDA': continue
            want = {'L': 'ul', 'S': 'ol', 'Q': 'faq'}.get(kd)
            if cur and cur != want: body.append({'ul': '</ul>', 'ol': '</ol>', 'faq': ''}[cur]); cur = None
            if want and cur != want: body.append({'ul': '<ul class="who">', 'ol': '<ol class="steps">', 'faq': ''}[want]); cur = want
            if kd == 'H': hi += 1; body.append(f'<h2 id="s{hi}">{e(v)}</h2>')
            elif kd == 'P': body.append(f'<p>{e(v)}</p>')
            elif kd == 'L': body.append(f'<li>{e(v)}</li>')
            elif kd == 'S': si += 1; body.append(f'<li id="step{si}"><b>{si}</b><h3>{e(v[0])}</h3><p>{e(v[1])}</p></li>')
            elif kd == 'I': body.append(shot(OUT, v[0], v[1]))
            elif kd == 'Q': body.append(f'<details open><summary><h3>{e(v[0])}</h3></summary><p>{e(v[1])}</p></details>')
        if cur: body.append({'ul': '</ul>', 'ol': '</ol>', 'faq': ''}[cur])
        words = sum(len((v if isinstance(v, str) else ' '.join(v)).split()) for k, v in g['els'] if k != 'I')
        hero = shot(OUT, 'hero', HERO_ALT)
        stepimg = {}; si2 = 0  # a picture right after a step belongs to that step (HowTo image)
        for kd, v in g['els']:
            if kd == 'S': si2 += 1
            elif kd == 'I' and si2 and si2 not in stepimg: stepimg[si2] = f'{BASE}img/guide/en/{purl(v[0])}.webp'
        imgs = [BASE + 'img/guide/en/hero.webp'] + [f'{BASE}img/guide/en/{purl(n_)}.webp' for n_, _ in g['imgs']]
        ld = [
            {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": html.unescape(app), "item": BASE},
                {"@type": "ListItem", "position": 2, "name": html.unescape(label), "item": BASE + "#guides"},
                {"@type": "ListItem", "position": 3, "name": g['title'], "item": u}]},
            {"@context": "https://schema.org", "@type": "Article", "headline": g['title'], "description": g['desc'], "inLanguage": "en",
             "datePublished": PUB, "dateModified": today, "image": imgs + [BASE + "img/en-US/og.jpg"],
             "mainEntityOfPage": u, "wordCount": words, "articleBody": ' '.join(v for k, v in g['els'] if k in 'AP'),
             "author": {"@id": BASE + "#org"}, "publisher": {"@id": BASE + "#org"}, "about": {"@id": BASE + "#app"},
             "speakable": {"@type": "SpeakableSpecification", "cssSelector": [".answer"]}},
            {"@context": "https://schema.org", "@type": "HowTo", "name": g['title'], "description": g['answer'], "inLanguage": "en",
             "totalTime": "PT2M", "image": imgs[0], "step": [dict({"@type": "HowToStep", "position": i, "name": t, "text": p, "url": f"{u}#step{i}"},
                                           **({"image": stepimg[i]} if i in stepimg else {})) for i, (t, p) in enumerate(g['steps'], 1)]},
            {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": "en", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g['faq']]}]
        glds = ld_org + '\n' + ld_app + '\n' + ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in ld)
        more = ''.join(card(BSLUGS[m], BICONS[m], arts[m]['title'], arts[m]['desc']) for m in range(len(arts)) if m != n) + ''.join(gen[:2])
        page = f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(g['title'])} | BigFont</title>
<meta name="description" content="{e(g['desc'])}">
<meta name="robots" content="index, follow, max-image-preview:large, max-video-preview:-1, max-snippet:-1">
<link rel="canonical" href="{u}">
<link rel="alternate" hreflang="en" href="{u}">
<link rel="alternate" hreflang="x-default" href="{u}">
<meta name="google-play-app" content="app-id=com.hdpsolutions.bigfont">
<meta name="theme-color" content="#14213d">
<meta property="og:type" content="article">
<meta property="og:site_name" content="BigFont">
<meta property="og:title" content="{e(g['title'])}">
<meta property="og:description" content="{e(g['desc'])}">
<meta property="og:url" content="{u}">
<meta property="og:image" content="{BASE}img/en-US/og.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="en_US">
<meta property="article:published_time" content="{PUB}">
<meta property="article:modified_time" content="{today}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(g['title'])}">
<meta name="twitter:description" content="{e(g['desc'])}">
<meta name="twitter:image" content="{BASE}img/en-US/og.jpg">
{head_static}{glds}</head>
{header}<main>
<article class="art long"><div class="wrap">
<nav class="crumb"><a href="/">{app}</a> › <a href="/#guides">{label}</a></nav>
<h1>{e(g['title'])}</h1>
<p class="answer">{e(g['answer'])}</p>
<nav class="toc"><ul>{toc}</ul></nav>
{hero}{''.join(body)}
{cta}<h2>{label}</h2><ul class="grid glist">{more}</ul>
</div></article>
{final}</main>
{footer}"""
        if MARK not in page:
            i = page.find('</style>', page.find('.glist')); page = page[:i] + CAROUSEL + page[i:]
        os.makedirs(f'{OUT}/guides/{slug}', exist_ok=True)
        open(f'{OUT}/guides/{slug}/index.html', 'w', encoding='utf-8').write(page)
    # English home page: add the brand guides to the Guides carousel
    hp = f'{OUT}/index.html'; s = open(hp, encoding='utf-8').read()
    if f'/guides/{BSLUGS[0]}/' not in s:
        i = s.index('<ul class="grid glist">', s.index('id="guides"')); j = s.index('</ul>', i)
        s = s[:j] + ''.join(card(BSLUGS[m], BICONS[m], a['title'], a['desc']) for m, a in enumerate(arts)) + s[j:]
        open(hp, 'w', encoding='utf-8').write(s)
    # sitemap
    sp = f'{OUT}/sitemap.xml'; s = open(sp, encoding='utf-8').read()
    for slug in BSLUGS:
        u = f'{BASE}guides/{slug}/'
        s = re.sub(r'<url><loc>' + re.escape(u) + r'</loc>.*?</url>\n?', '', s, flags=re.S)
        s = s.replace('</urlset>', f'<url><loc>{u}</loc><lastmod>{today}</lastmod>\n<xhtml:link rel="alternate" hreflang="en" href="{u}"/>\n'
                                   f'<xhtml:link rel="alternate" hreflang="x-default" href="{u}"/>\n</url>\n</urlset>')
    open(sp, 'w', encoding='utf-8').write(s)
    # llms.txt / llms-full.txt
    for name, full in (('llms.txt', False), ('llms-full.txt', True)):
        p = f'{OUT}/{name}'
        if not os.path.exists(p): continue
        s = open(p, encoding='utf-8').read()
        s = s.split('\n## Guides by phone brand\n')[0].rstrip('\n') + '\n\n## Guides by phone brand\n'
        for n, a in enumerate(arts):
            s += f'### [{a["title"]}]({BASE}guides/{BSLUGS[n]}/)\n{a["answer"]}\n'
            if full: s += ''.join(f'{i}. {t}: {x}\n' for i, (t, x) in enumerate(a['steps'], 1)) + ''.join(f'- {q} {x}\n' for q, x in a['faq'])
        open(p, 'w', encoding='utf-8').write(s)
    return n_css, len(arts)

if __name__ == '__main__':
    print(run(sys.argv[1], sys.argv[2]))
