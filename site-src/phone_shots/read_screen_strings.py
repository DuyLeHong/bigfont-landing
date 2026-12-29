# Texts of the app's Read screen page (rs_desc, rs_access_msg) from the app's strings_v550.xml -> read_screen.json
# python3 -I read_screen_strings.py <app/src/main/res> > read_screen.json
import sys, re, json, html
RES = sys.argv[1]
SITE = {'en': '', 'fil': '-b+fil', 'he': '-iw', 'id': '-in', 'no': '-nb', 'pt-BR': '-pt-rBR', 'pt-PT': '-pt-rPT', 'zh-CN': '-zh-rCN', 'zh-HK': '-zh-rHK', 'zh-TW': '-zh-rTW'}
L = 'af am ar az be bg bn ca cs da de el en es et eu fa fi fil fr gl gu he hi hr hu hy id is it ja ka kk km kn ko ky lo lt lv mk ml mn mr ms my ne nl no pa pl pt-BR pt-PT rm ro ru si sk sl sq sr sv sw ta te th tr uk ur vi zh-CN zh-HK zh-TW zu'.split()
o = {}
for l in L:
    t = open(f'{RES}/values{SITE.get(l, "-" + l)}/strings_v550.xml', encoding='utf-8').read()
    o[l] = [html.unescape(re.search(r'<string name="%s"[^>]*>(.*?)</string>' % k, t, re.S).group(1)).replace("\\'", "'").replace('\\"', '"') for k in ('rs_desc', 'rs_access_msg')]
print(json.dumps(o, ensure_ascii=False, indent=0))
