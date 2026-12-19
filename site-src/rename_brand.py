# -*- coding: utf-8 -*-
"""Rename the app brand in the site sources: "Big Font" -> BRAND, with per-language case endings."""
import re, sys, os, glob
BRAND = sys.argv[1]; ROOT = sys.argv[2]
END = r"(?=$|[\s.,?!:;\"'<|)(\\/。、，：？！）（“”’»«،؟។៖:])"
# suffix written with a hyphen
HY = {'-ը':'-ն',
 '-এর':'-র', '-এ':'-তে',
 '-u':'-ni', '-un':'-nin', '-a':'-yə', '-da':'-də', '-dan':'-dən', '-dakı':'-dəki',
 '-тағы':'-дегі', '-қа':'-ге', '-тың':'-дің', '-та':'-де', '-ты':'-ді',
 '-ын':'-ийн', '-ыг':'-г', '-оор':'-ээр', '-оос':'-ээс',
 '-у':'-ју', '-а':'-ја',
 '-ൽ':'-യിൽ', '-ലെ':'-യിലെ', '-ന്റെ':'-യുടെ', '-ന്':'-ക്ക്', '-നെ':'-യെ',
 '-en':'-n', '-ek':'-k', '-ekin':'-rekin'}
AP = {'u':'yi', 'un':'nin', 'ta':'de', 'taki':'deki', 'tan':'den',
 'тун':'нин', 'тогу':'деги', 'то':'де', 'ко':'ге', 'ту':'ни'}
# suffix glued to the word
GL = {'u':'', 'e':'', 'a':'', 's':'s', 'ot':'t', 'in':'n', 'issa':'ssä', 'illa':'llä', 'ia':'ä', 'ista':'stä',
 'ist':'st', 'iga':'ga', 'is':'s', 'il':'l', 'tal':'vel', 'nak':'nek', 'ban':'ben',
 'ek':'k', 'en':'n', 'ekin':'rekin'}
def run(path):
    s = open(path, encoding='utf-8').read(); o = s
    eu = os.path.basename(path).startswith(('glong_eu', 'eu.'))
    for k in sorted(HY, key=len, reverse=True):
        s = re.sub('Big Font' + re.escape(k) + END, BRAND + HY[k], s)
    for k in sorted(AP, key=len, reverse=True):
        s = re.sub("Big Font(['’])" + k + END, lambda m: BRAND + m.group(1) + AP[k], s)
    s = re.sub('Big Fonti' + END, BRAND + ('ri' if eu else ''), s)
    for k in sorted(GL, key=len, reverse=True):
        s = re.sub('Big Font' + k + END, BRAND + GL[k], s)
    s = s.replace('Big Font', BRAND).replace('BIG FONT', BRAND.upper())
    if s != o: open(path, 'w', encoding='utf-8').write(s)
    return s != o
n = 0
for p in glob.glob(ROOT + '/**/*', recursive=True):
    if os.path.isfile(p) and p.endswith(('.py', '.json', '.js', '.md', '.html', '.txt')) and '__pycache__' not in p and 'build_v16' not in p:
        n += run(p)
print('changed', n)
