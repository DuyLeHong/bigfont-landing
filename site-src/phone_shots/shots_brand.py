# -*- coding: utf-8 -*-
"""Phone screenshot specs for the English brand guides (guides_brand.py).
python3 shots_brand.py > brand.json ; node gen.js brand.json <out>
Menu names follow the text of each guide, so picture and steps match."""
import json

def app(theme='app', sel='300%', val=.22, pv=44):
    return dict(theme='app', screen=dict(type='app', app='Big Font', title='Font size', preview='Big text is easy to read',
                pvSize=pv, val=val, chips=['100%', '140%', '200%', '300%', '500%', '1000%'], sel=sel, tapApply=True,
                apply='Apply', note='Works in all apps that follow the system font size',
                per=dict(title='Different size for each app', rows=[['Messages', '300%', '#3E7BFA'], ['Email', '200%', '#E5484D'], ['News', '160%', '#F59E0B'], ['Maps', '100%', '#10B981']])))

def chat(size, theme='oneui'):
    return dict(theme=theme, screen=dict(type='chat', who='Mom', size=size, msgs=[
        'Hi Mom! Are you coming for dinner on Sunday?', 'Yes! I can read your messages easily now.',
        'Great! See you at 6 pm.', 'I will bring the cake.', 'Perfect, thank you!']))

def R(t, s=None, **k):
    d = dict(t=t, **k)
    if s: d['s'] = s
    return d

PREVIEW = 'Hi Mom! Are you coming for dinner on Sunday? I can read your messages easily now.'
SHOTS = {
 'samsung': [
  dict(theme='oneui', screen=dict(type='list', title='Display', big=True, back=True, groups=[
    dict(rows=[R('Light mode'), R('Dark mode settings', 'Turn on as scheduled')]),
    dict(rows=[R('Adaptive brightness', toggle=True), R('Eye comfort shield', 'Off'), R('Screen mode', 'Vivid')]),
    dict(rows=[R('Font size and style', hl=True), R('Screen zoom'), R('Full screen apps')]),
    dict(rows=[R('Screen timeout', '30 seconds'), R('Easy mode', 'Off')])])),
  dict(theme='oneui', screen=dict(type='font', title='Font size and style', back=True, preview=PREVIEW, pvSize=28, pvBold=True, items=[
    R('Font style', 'Default'), R('Bold font', toggle=True),
    dict(slider=True, label='Font size', steps=8, val=1, hl=True)], tapX=None)),
  dict(theme='oneui', screen=dict(type='zoom', title='Screen zoom', back=True, zoom=1.35,
    sample=['Hi Mom! Are you coming for dinner on Sunday?', 'Yes! I can read your messages easily now.', 'Great! See you at 6 pm.', 'Bring your glasses for the menu!'],
    slider=dict(steps=4, val=1, hl=True))),
  app()],
 'xiaomi': [
  dict(theme='hyperos', screen=dict(type='list', title='Display and brightness', back=True, groups=[
    dict(head='Brightness', rows=[R('Brightness level'), R('Automatic brightness', toggle=True)]),
    dict(head='Appearance', rows=[R('Dark mode', toggle=False), R('Reading mode', 'Off'), R('Color scheme')]),
    dict(head='System', rows=[R('Font settings', 'Text size, font weight', hl=True), R('Refresh rate', '120 Hz'), R('Display size')])])),
  dict(theme='hyperos', screen=dict(type='font', title='Font settings', back=True, preview=PREVIEW, pvSize=28, items=[
    dict(slider=True, label='Text size', steps=7, val=1, hl=True, marks=['Small', 'Largest']),
    dict(slider=True, label='Font weight', steps=0, val=.75),
    R('Font', 'System font')])),
  app()],
 'oppo': [
  dict(theme='coloros', screen=dict(type='list', title='Display and brightness', back=True, groups=[
    dict(rows=[R('Brightness'), R('Auto brightness', toggle=True)]),
    dict(rows=[R('Dark mode', toggle=False), R('Eye comfort', 'Off'), R('Screen colour mode', 'Vivid')]),
    dict(rows=[R('Font and display size', hl=True), R('Screen refresh rate', 'Auto')]),
    dict(rows=[R('Auto screen-off', '30 seconds')])])),
  dict(theme='coloros', screen=dict(type='font', title='Font and display size', back=True, preview=PREVIEW, pvSize=28, items=[
    dict(slider=True, label='Font size', steps=6, val=1, hl=True),
    dict(slider=True, label='Display size', steps=4, val=.34),
    R('Bold text', toggle=True)])),
  app()],
 'vivo': [
  dict(theme='originos', screen=dict(type='list', searchBox='Font size', back=True, groups=[
    dict(head='Settings', rows=[R('Font size', 'Display and brightness', ic='text', col='#456FFF', hl=True),
                                R('Font size and display size', 'Display and brightness', ic='sun', col='#FF8A00'),
                                R('Font style', 'Display and brightness', ic='brush', col='#7A5CFF')]),
    dict(head='Accessibility', rows=[R('Magnification', 'Accessibility', ic='zoom', col='#00B386'),
                                     R('High contrast text', 'Accessibility', ic='eye', col='#3BA0FF')])])),
  dict(theme='originos', screen=dict(type='font', title='Font size', back=True, preview=PREVIEW, pvSize=28, items=[
    dict(slider=True, label='Font size', steps=6, val=1, hl=True),
    R('Font weight', 'Medium'), R('Font style', 'Default')])),
  app()],
 'pixel': [
  dict(theme='pixel', screen=dict(type='list', title='Display', back=True, search=True, groups=[
    dict(head='Brightness', rows=[R('Brightness level', '72%'), R('Adaptive brightness', toggle=True)]),
    dict(head='Appearance', rows=[R('Dark theme', 'Off'), R('Display size and text', hl=True), R('Night Light', 'Off')]),
    dict(head='Other display controls', rows=[R('Screen timeout', 'After 30 seconds of inactivity'), R('Auto-rotate screen', 'Off')])])),
  dict(theme='pixel', screen=dict(type='font', title='Display size and text', back=True, preview=PREVIEW, pvSize=30, pvBold=True, items=[
    dict(slider=True, label='Font size', plusminus=True, val=1, value='200%', hl=True),
    dict(slider=True, label='Display size', plusminus=True, val=.4),
    R('Bold text', toggle=True), R('High contrast text', toggle=False)])),
  app()],
}

if __name__ == '__main__':
    out = []
    for brand, lst in SHOTS.items():
        for i, sp in enumerate(lst, 1):
            out.append(dict(file=f'{brand}-{i}', **sp))
    out += [dict(file='chat-100', **chat(16)), dict(file='chat-300', **chat(34)),
            dict(file='hero', compose=dict(imgs=['chat-100', 'chat-300'], labels=['Before', 'After']))]
    print(json.dumps(out, ensure_ascii=False))
