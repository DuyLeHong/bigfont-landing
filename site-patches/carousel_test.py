import glob,re,os
from bs4 import BeautifulSoup
S=[('bigfont','/home/claude/bfnew','.glist','.glist>li'),('bg-eraser-ai','/home/claude/prep/bg-eraser-ai','.guides .cards','.guides .cards>li'),
   ('text-art-name-art','/home/claude/prep/text-art-name-art','#blog .posts','#blog .posts>a'),('demngayyeu','/home/claude/testsites/demngayyeu','#guides .grid','#guides .grid>li')]
for n,root,cont,child in S:
    pages=withsec=okp=0; bad=[]; items=[]
    for f in glob.glob(root+'/**/*.html',recursive=True):
        s=open(f,encoding='utf-8').read()
        if 'guides-carousel' not in s: 
            continue
        pages+=1
        soup=BeautifulSoup(s,'html.parser')
        c=soup.select(cont)
        if not c: bad.append(('no container',os.path.relpath(f,root))); continue
        k=len(soup.select(child)); items.append(k)
        css=''.join(st.get_text() for st in soup.find_all('style'))
        after=css.split('guides-carousel*/',1)[1]
        # later override of display on the same container after the carousel block?
        tail=after.split('}',3)[-1]
        over=re.search(re.escape(cont)+r'\s*\{[^}]*display\s*:',tail)
        inline=[e for e in c if e.get('style') and 'display' in e.get('style')]
        if k<2 or over or inline: bad.append(('items<2' if k<2 else 'override',os.path.relpath(f,root))); continue
        okp+=1
    print(n,'pages',pages,'ok',okp,'items/page',min(items) if items else 0,'-',max(items) if items else 0,'problems',bad[:4],len(bad))
