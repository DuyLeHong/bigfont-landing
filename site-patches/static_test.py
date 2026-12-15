import os,sys,re,json,glob
from urllib.parse import urlparse,unquote
from html.parser import HTMLParser
CANON=open('/home/claude/bfnew/app-ads.txt','rb').read()
class P(HTMLParser):
    def __init__(s): super().__init__(); s.refs=[]; s.ids=set(); s.canon=None; s.alts=[]
    def handle_starttag(s,t,a):
        a=dict(a)
        if 'id' in a: s.ids.add(a['id'])
        for k in ('href','src'):
            if a.get(k): s.refs.append((t,k,a[k]))
        if a.get('srcset'):
            for part in a['srcset'].split(','):
                u=part.strip().split(' ')[0]
                if u: s.refs.append((t,'srcset',u))
        if t=='link' and a.get('rel')=='canonical': s.canon=a.get('href')
        if t=='link' and a.get('rel')=='alternate' and a.get('hreflang'): s.alts.append(a['href'])
def exists(root,path,keep):
    p=unquote(path).lstrip('/')
    if p in keep: return True
    full=os.path.join(root,p)
    if p=='' : return os.path.exists(os.path.join(root,'index.html'))
    if os.path.isfile(full): return True
    if os.path.isfile(os.path.join(full,'index.html')): return True
    if os.path.isfile(full+'.html'): return True
    return False
def run(name,root,keepfile=None):
    keep=set()
    if keepfile and os.path.exists(keepfile):
        k=json.load(open(keepfile)); keep=set(k if isinstance(k,list) else k.keys())
        keep={x.lstrip('/') for x in keep}
    r={'site':name}
    aa=os.path.join(root,'app-ads.txt')
    r['app_ads']='ok' if os.path.isfile(aa) and open(aa,'rb').read()==CANON else 'MISSING/DIFF'
    h=os.path.join(root,'_headers'); hs=open(h).read() if os.path.exists(h) else ''
    r['headers']='ok' if '/*.txt' in hs or '/app-ads.txt' in hs else ('present, no txt rule' if hs else 'MISSING')
    r['google_verify']=[os.path.basename(x) for x in glob.glob(root+'/google*.html')]
    r['bing_verify']=os.path.exists(root+'/BingSiteAuth.xml')
    r['indexnow_key']=[os.path.basename(x) for x in glob.glob(root+'/*.txt') if re.fullmatch(r'[0-9a-f]{32}\.txt',os.path.basename(x))]
    host=None
    s=open(os.path.join(root,'index.html'),encoding='utf-8').read()
    m=re.search(r'rel="canonical" href="([^"]+)"',s)
    if m: host=urlparse(m.group(1)).netloc
    r['host']=host
    broken={}; nhtml=0; nref=0; bad_canon=0; badparse=[]
    for f in glob.glob(root+'/**/*.html',recursive=True):
        rel=os.path.relpath(f,root); nhtml+=1
        try:
            p=P(); p.feed(open(f,encoding='utf-8').read())
        except Exception as e: badparse.append(rel); continue
        base='/'+os.path.dirname(rel)+'/' if os.path.dirname(rel) else '/'
        for t,k,u in p.refs:
            pu=urlparse(u)
            if pu.scheme in ('mailto','tel','javascript','data'): continue
            if pu.netloc and pu.netloc!=host: continue
            path=pu.path
            if not path: continue
            if not path.startswith('/'): path=os.path.normpath(base+path)+('/' if path.endswith('/') else '')
            nref+=1
            if not exists(root,path,keep): broken.setdefault(path,rel)
        for u in ([p.canon] if p.canon else [])+p.alts:
            pu=urlparse(u)
            if pu.netloc==host and not exists(root,pu.path,keep): bad_canon+=1
    sm=os.path.join(root,'sitemap.xml'); smbad=0; smn=0
    if os.path.exists(sm):
        for loc in re.findall(r'<loc>([^<]+)</loc>',open(sm).read()):
            pu=urlparse(loc); smn+=1
            if pu.netloc==host and not exists(root,pu.path,keep): smbad+=1
    r.update(html=nhtml,internal_refs=nref,broken_refs=len(broken),broken_sample=list(broken.items())[:5],bad_canonical_or_hreflang=bad_canon,sitemap_urls=smn,sitemap_missing=smbad,parse_errors=len(badparse))
    return r
sites=[('bigfont','/home/claude/bfnew',None)]+[(os.path.basename(d),d,None) for d in sorted(glob.glob('/home/claude/prep/*'))]+[('demngayyeu','/home/claude/testsites/demngayyeu',None),('russdict','/home/claude/testsites/russdict','/home/claude/src4/tmp-seo-country/russdict/keep.json')]
km={'hoc-tieng-nga-app':'hoc-tieng-nga','learn-french-words-grammar':'learn-french','learn-japanese-kana-kanji':'learn-japanese','learn-korean-hangul':'learn-korean'}
out=[]
for n,d,k in sites:
    if n in km: k=f'/home/claude/src4/tmp-seo-country/{km[n]}/keep.json'
    out.append(run(n,d,k)); print(json.dumps(out[-1],ensure_ascii=False))
json.dump(out,open('/home/claude/tests/static_results.json','w'),ensure_ascii=False,indent=1)
