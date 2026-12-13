# -*- coding: utf-8 -*-
# How-to guide articles. G[lang] = {'label': 'Guides', 'arts': [dict x3]}
# Each article is '|'-packed, 16 fields:
# title|desc|answer|s1t|s1p|s2t|s2p|s3t|s3p|s4t|s4p|tip|q1|a1|q2|a2
import glob, os, importlib
SLUGS = ['bigger-text-than-android-maximum', 'set-up-phone-for-elderly-parents', 'phone-camera-magnifier-read-aloud']
ICONS = ['1000%', '♥', '🔍']
G = {}
def g(key, label, *arts):
    assert len(arts) == 3, key
    out = []
    for n, a in enumerate(arts):
        f = [x.strip() for x in ' '.join(a.split()).split('|')]
        assert len(f) == 16 and all(f), (key, n, len(f))
        out.append(dict(title=f[0], desc=f[1], answer=f[2], steps=[(f[3],f[4]),(f[5],f[6]),(f[7],f[8]),(f[9],f[10])], tip=f[11], faq=[(f[12],f[13]),(f[14],f[15])]))
    G[key] = dict(label=label, arts=out)

g('en', 'Guides',
'''How to make text bigger than Android's maximum font size
|Android's font size slider stops too early? Here is how to go up to 1000% in every app with the free Big Font app, no root needed.
|Android's own settings stop at a fixed maximum: 200% on Android 14 and later, less on older phones. To go further, install the free Big Font app: it raises the font size up to 1000% in all apps, without root.
|Install Big Font|Download it free from Google Play on the phone or tablet.
|Allow it to change system settings|Android asks once. Turn on the switch and go back to the app.
|Choose a size|Take the 30-second eye test, pick a size from 100% to 1000%, or type your own percentage. A preview shows how the text will look.
|Tap Apply|Bigger text appears right away in messages, contacts, settings and all other apps.
|Very large sizes can cut off text in some apps. Give those apps their own smaller size with the per-app setting, or go back to 100% with one tap.
|What is the maximum font size on Android?|In Android's settings it is 200% on Android 14 and later and about 130% on older versions. With Big Font you can go up to 1000%.
|Do I need to root the phone?|No. Big Font only needs the permission to change system settings, which you grant with one switch.''',
'''How to set up a phone for elderly parents: big text that is easy to read
|A simple 4-step setup for a parent's or grandparent's Android phone: bigger text in every app, the right size for each app and a magnifier for small print.
|The quickest way to make an Android phone easy to read for a parent or grandparent is to enlarge the text in all apps. With the free Big Font app you can do it on their phone in a minute, or choose the size on your own phone and send it to them as a link or QR code.
|Install Big Font on their phone|It is free on Google Play and works on Android 7.0 and later.
|Find the size that suits their eyes|Let them take the 30-second eye test: they tap the smallest line they can read comfortably and the app suggests a size.
|Or set it up from a distance|In Big Font on your own phone, choose the option to set up for a relative, pick a size and send the link or QR code. The size is ready the moment they open the app.
|Adjust the apps they use most|Give the messaging app or the browser its own size, and add the widget to the home screen so they can change the size with one tap.
|Show them the camera magnifier too: it enlarges medicine labels, bills and menus and can read the text aloud.
|What is the best font size for seniors?|There is no single size: it depends on their eyesight and the screen. Start with the eye test in Big Font, then go one step bigger if they still have to squint.
|Can I do it without having their phone in my hands?|Yes. Send them the link or QR code from Big Font. When they install and open the app, the size you chose is ready.''',
'''How to use your phone as a magnifying glass that reads text aloud
|Turn an Android phone into a magnifier: zoom up to 8x on medicine labels, menus and bills, add light and contrast, and have the text read aloud.
|You can use the camera of an Android phone as a magnifying glass. The magnifier in the free Big Font app zooms up to 8x, lights the page with the flashlight, freezes the image and reads the text aloud.
|Open the magnifier|Install Big Font from Google Play, open it and tap the magnifier. Allow camera access when Android asks.
|Point and zoom|Hold the phone over the text and zoom in up to 8x. Turn on the flashlight in dim light.
|Freeze the image|Freeze the picture so you can read without holding the phone still, and switch on high contrast if the print is faint.
|Listen to the text|Tap the read-aloud button and the phone speaks the text it sees.
|Handy for medicine labels, restaurant menus, bills, price tags and instructions in small print.
|Does Android have a built-in magnifier?|Some phones include one, for example recent Pixel and Samsung models, but many do not, and it does not always read text aloud. Big Font works on any phone with Android 7.0 or later.
|Is the magnifier free?|Yes. It is part of Big Font, which is free to download and is supported by ads.''')

_here = os.path.dirname(os.path.abspath(__file__))
for _f in sorted(glob.glob(os.path.join(_here, 'guides_t*.py'))):
    exec(compile(open(_f, encoding='utf-8').read(), _f, 'exec'), {'g': g})
if 'zh-TW' in G and 'zh-HK' not in G: G['zh-HK'] = G['zh-TW']
