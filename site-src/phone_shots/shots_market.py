# -*- coding: utf-8 -*-
"""Localized Samsung screens for the market articles (guides_market.py): 10 Display list, 11 font size, 12 screen zoom.
python3 -I shots_market.py > market.json ; node gen.js market.json <out> ; python3 -I webp.py <out> <phone-shots dir>"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shots_guides as G
# display | light | dark | brightness | eye comfort | font size and style | screen zoom | timeout | easy mode | font style | default | bold font | font size | 30 s | off
T = {
 'ar': 'الشاشة|الوضع الفاتح|الوضع الداكن|السطوع التكيفي|راحة العين|حجم الخط ونمطه|تكبير الشاشة|مهلة الشاشة|الوضع السهل|نمط الخط|افتراضي|الخط الغامق|حجم الخط|30 ثانية|متوقف',
 'pt-BR': 'Tela|Modo claro|Modo escuro|Brilho adaptável|Conforto ocular|Tamanho e estilo da fonte|Zoom da tela|Tempo limite da tela|Modo fácil|Estilo da fonte|Padrão|Fonte em negrito|Tamanho da fonte|30 segundos|Desativado',
 'zh-TW': '顯示螢幕|淺色模式|深色模式|自動調整亮度|護眼模式|字體大小與樣式|螢幕縮放|螢幕逾時|簡易模式|字體樣式|預設|粗體字體|字體大小|30 秒|關閉',
}
T['zh-HK'] = T['zh-TW'].replace('顯示螢幕', '顯示')
out = []
for k, v in T.items():
    disp, light, dark, bri, eye, fs, zoom, tout, easy, style, dflt, bold, size, s30, off = v.split('|'); s = G.S[k]
    base = {a: b for a, b in G.specs(k)[0].items() if a in ('dir', 'lang', 'fontPkgs', 'font')}; base['theme'] = 'oneui'; p = G.folder(k) + '__'
    R = lambda t, sub=None, **kw: dict(t=t, **({'s': sub} if sub else {}), **kw)
    out += [
        dict(base, file=p + '10', screen=dict(type='list', title=disp, big=True, back=True, groups=[
            dict(rows=[R(light), R(dark)]), dict(rows=[R(bri, toggle=True), R(eye, off)]),
            dict(rows=[R(fs, hl=True), R(zoom)]), dict(rows=[R(tout, s30), R(easy, off)])])),
        dict(base, file=p + '11', screen=dict(type='font', title=fs, back=True, preview=s['m1'] + ' ' + s['m2'], pvSize=30, pvBold=True, items=[
            R(style, dflt), R(bold, toggle=True), dict(slider=True, label=size, steps=8, val=1, hl=True)])),
        dict(base, file=p + '12', screen=dict(type='zoom', rtl=base['dir'] == 'rtl', title=zoom, back=True, zoom=1.35, sample=[s['m1'], s['m2'], s['m3']], slider=dict(steps=4, val=1, hl=True))),
    ]
print(json.dumps(out, ensure_ascii=False))
