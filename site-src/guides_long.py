# -*- coding: utf-8 -*-
# Long-form guide articles. One element per line, prefix says what it is:
#  T: title   D: meta description   A: direct answer (lead)
#  H: section heading   P: paragraph   L: bullet   S: step title :: step text   Q: question :: answer
# A translation must keep exactly the same sequence of prefixes as English.
import glob, os
LSLUGS = ['font-size-vs-display-size-android', 'different-font-size-for-each-app-android', 'make-android-phone-easier-to-read']
LICONS = ['Aa', '▦', '👁']
GL = {}
def _parse(key, n, txt):
    out = []
    for ln in txt.strip().split('\n'):
        ln = ln.strip()
        if not ln: continue
        assert len(ln) > 2 and ln[1] == ':' and ln[0] in 'TDAHPLSQ', (key, n, ln[:40])
        k, v = ln[0], ln[2:].strip()
        if k in 'SQ':
            assert v.count('::') == 1, (key, n, ln[:60])
            v = tuple(x.strip() for x in v.split('::'))
        assert v, (key, n)
        out.append((k, v))
    return out
def gl(key, *arts):
    assert len(arts) == 3, key
    parsed = [_parse(key, n, a) for n, a in enumerate(arts)]
    if 'en' in GL:
        for n, a in enumerate(parsed):
            want = ''.join(k for k, _ in GL['en'][n]['els']); got = ''.join(k for k, _ in a)
            assert want == got, (key, n, want, got)
    res = []
    for a in parsed:
        d = dict(els=a)
        d['title'] = next(v for k, v in a if k == 'T'); d['desc'] = next(v for k, v in a if k == 'D'); d['answer'] = next(v for k, v in a if k == 'A')
        d['steps'] = [v for k, v in a if k == 'S']; d['faq'] = [v for k, v in a if k == 'Q']
        res.append(d)
    GL[key] = res

gl('en',
'''
T: Font size vs display size on Android: what is the difference and which one should you change?
D: Font size, display size, bold text and magnification all make an Android phone easier to read, but they do different things. Here is what each one changes, when to use it and how to go beyond the built-in limit.
A: Font size changes only the text. Display size makes everything bigger: text, icons, buttons and images. Magnification zooms into part of the screen for a moment. If words are hard to read, raise the font size first. If buttons are also hard to tap, raise the display size too. If the largest font size is still too small, the free BigFont app lifts it up to 1000%.
H: What font size changes
P: Font size is the setting most people need. It scales the letters in messages, contacts, email, settings and every app that follows the system setting, while icons and pictures stay the same. Because only the words grow, you keep the normal layout of your apps and simply read them more comfortably.
P: You find it in Settings under Display, usually called Font size or Font size and style. The slider stops at a maximum fixed by Android: 200% on Android 14 and later and about 130% on older versions. Some brands add one or two extra steps, but the ceiling is still low for many people with weak eyesight.
H: What display size changes
P: Display size, called Screen zoom on Samsung phones, enlarges the whole interface. Text gets bigger, and so do icons, buttons, keyboards and images. It helps when small touch targets are the problem, for example when you often tap the wrong key.
P: The price is space. With a large display size less content fits on the screen, so you scroll more, and some apps switch to a cramped layout. Most phones offer only three or four steps, so it cannot replace a much larger font.
H: What bold text and high contrast do
P: Bold text thickens every letter, and high contrast text draws an outline or a darker colour around words. Neither makes text bigger, but both make thin grey letters much clearer, especially outdoors. They cost no screen space, so they are worth switching on together with a larger font.
H: What magnification does
P: Magnification is a temporary zoom. After you turn it on in Settings under Accessibility, you tap a shortcut or triple-tap the screen and the phone zooms in like a magnifying glass, then you pan with two fingers. It is ideal for an occasional tiny detail such as a photo caption or a map label.
P: It is tiring for everyday reading, because you must move the screen around to follow each line. If you use magnification all day, your font size is too small.
H: Which setting should you change?
L: Words are too small but buttons are fine: raise the font size.
L: Words and buttons are both too small: raise the font size and the display size.
L: Letters look thin or pale: turn on bold text and high contrast text.
L: Only a small detail needs a closer look: use magnification.
L: The maximum font size is still not enough: use BigFont to go beyond it.
H: How to go beyond the maximum font size
P: BigFont is a free Android app that sets the system font size to any value from 100% to 1000%. It works in all apps, needs no root and shows a preview before you apply. It also includes a 30-second eye test that suggests a comfortable size.
S: Install BigFont :: Download it free from Google Play and open it.
S: Allow it to change system settings :: Android asks once. Turn on the switch and return to the app.
S: Pick a size :: Take the eye test, choose a size on the list or type your own percentage, then check the preview.
S: Tap Apply :: The new size appears right away in all apps that follow the system font size.
P: Start with a moderate step such as 150% or 200% and live with it for a day. Very large sizes can cut off words in some apps, so raise the size gradually and give those apps their own smaller size.
H: Frequently asked questions
Q: Is font size the same as display size? :: No. Font size scales only text. Display size scales the whole interface, including icons and buttons.
Q: Why do some apps ignore my font size? :: A few apps, mostly games and apps with their own design, use fixed text sizes and do not follow the system setting. Display size or magnification still works in them.
Q: Will a bigger font slow down my phone or use more battery? :: No. Font size is only a display setting. It has no effect on speed or battery life.
Q: Can I undo the change? :: Yes. Move the slider back in Settings, or tap reset in BigFont to return to 100% at once.
''',
'''
T: How to set a different font size for each app on Android
D: Android has one font size for the whole phone. Here is how to give each app its own text size, for example bigger text in your chat app and normal text in maps, with the free BigFont app.
A: Android itself cannot set a font size per app: its font size setting applies to the whole phone. To use a different size in each app, install the free BigFont app, turn on its per-app text size and choose a percentage for every app you want. BigFont then switches the size automatically each time you open one of those apps.
H: Why one size does not fit every app
P: Apps are designed very differently. A chat app is mostly text, so large letters make it pleasant to read. A banking app, a map or a shopping app packs many numbers and buttons into one screen, and the same large size can push words off the edge or hide a button.
P: People who need large text therefore often live with a compromise: a size that is too small for reading messages, because anything bigger breaks one or two other apps. A separate size for each app removes that compromise.
H: What Android offers on its own
P: In Settings you can change the font size and the display size, but both apply everywhere. Recent Android versions let you choose a language for each app, yet there is no such option for text size. Some apps have their own setting, for example the font size option inside WhatsApp or the text zoom in the Chrome browser, but each one works only inside that app and you have to set them one by one.
H: How to set a font size for each app with BigFont
S: Install BigFont :: Download it free from Google Play. It works on Android 7.0 and later and needs no root.
S: Choose your general size :: Pick the size you want for the phone as a whole and tap Apply. Allow the app to change system settings when Android asks.
S: Turn on the per-app text size :: Open the per-app feature and enable the BigFont accessibility service when asked. The app uses it only to see which app is open.
S: Pick the apps and their sizes :: Choose an app on the list and give it its own percentage. Repeat for each app that needs a different size.
S: Use your phone as usual :: When you open one of those apps, the text changes to its size. When you leave, the general size comes back.
H: Sizes that work well in practice
P: There is no perfect number, because eyesight and screens differ, but these starting points help. Adjust them after a day of use.
L: Chat and messaging apps: a large size, for example 160% to 200%, because they are almost all text.
L: Email and news apps: a medium to large size, for example 140% to 160%.
L: Browser: a medium size, for example 120% to 140%, because web pages also have their own zoom.
L: Banking, maps and shopping apps: a smaller size, for example 100% to 120%, so that tables and buttons still fit.
H: Why BigFont asks for the accessibility service
P: To change the size at the right moment, BigFont has to know which app is in front. On Android, the reliable way to learn that is an accessibility service. BigFont uses the service only for this optional feature. It does not collect or share what you see or type, and you can switch the service off at any time in Settings under Accessibility. Everything else in the app works without it.
H: Tips and troubleshooting
L: If the size does not change when you open an app, check that the accessibility service is still on. Some phones turn it off after an update or a restart.
L: On phones with aggressive battery saving, allow BigFont to run in the background so the switch stays instant.
L: If one screen of an app looks broken, lower the size for that app only and keep the others as they are.
L: To go back to a single size, turn the per-app feature off. Your general size stays in place.
H: Frequently asked questions
Q: Can Android set a font size per app without an extra app? :: No. The system font size applies to all apps. Only some apps have their own text setting.
Q: Is the per-app text size free? :: Yes. It is part of BigFont, which is free to download.
Q: Does it work on Samsung, Xiaomi, OPPO and other brands? :: Yes. It works on Android phones and tablets from the main brands, including foldables, with Android 7.0 or later.
Q: Is it safe to enable the accessibility service? :: BigFont uses it only to detect the open app for this feature and does not collect or share screen content. You can turn it off whenever you like.
''',
'''
T: Phone text too small? 9 ways to make an Android phone easier to read
D: A complete guide to making an Android phone easier on the eyes: bigger and bolder text, larger buttons, better contrast, dark theme, zoom, read-aloud and a magnifier for printed small print.
A: To make an Android phone easier to read, raise the font size first, then add bold text and high contrast, enlarge the display size if buttons are hard to tap, and use dark theme and comfortable brightness to reduce glare. If the largest built-in font is still too small, the free BigFont app raises it up to 1000% and adds a camera magnifier that reads printed text aloud.
H: 1. Raise the font size
P: This is the change that helps most. Open Settings, go to Display and move the Font size slider to the right. Text in messages, contacts, email and most apps grows at once. Android stops at 200% on version 14 and later and at about 130% on older versions.
H: 2. Go beyond the built-in maximum
P: If the last step of the slider is still not enough, install BigFont from Google Play. It sets the font size anywhere from 100% to 1000% in all apps, without root, and its 30-second eye test suggests a size that suits your eyes. Many older users and people with low vision find the built-in maximum too small, and this is the simplest way past it.
H: 3. Turn on bold text and high contrast
P: In the same Display or Accessibility menu, switch on Bold text and High contrast text. Letters become thicker and darker, which helps a lot with thin grey writing on a white background. These options take no extra space on the screen.
H: 4. Enlarge the display size
P: Display size, or Screen zoom on Samsung phones, makes icons, buttons and the keyboard bigger together with the text. Use it when you often miss the key or button you are aiming for. Go one step at a time, because less content fits on each screen.
H: 5. Reduce glare with dark theme and brightness
P: A bright white screen is tiring, especially in the evening. Dark theme shows light text on a dark background, and many people with sensitive eyes find it calmer. Keep automatic brightness on so the screen adapts to the room, and try the night light or eye comfort mode after sunset.
H: 6. Give each app its own size
P: A size that is perfect in your chat app may be too large for a map or a banking app. With the per-app text size in BigFont you can read messages at 180% and keep other apps at 120%. The app switches automatically when you open each one.
H: 7. Zoom in when you need a closer look
P: Turn on Magnification in Settings under Accessibility. A shortcut or a triple tap zooms into any part of the screen, which is useful for a photo, a map or an app that ignores the font size. In the browser you can also pinch with two fingers or raise the text zoom in its settings.
H: 8. Let the phone read to you
P: When your eyes are tired, listening is easier than reading. Select to Speak, in the Accessibility menu, reads aloud whatever you tap on the screen. TalkBack goes further and describes everything, which is helpful for people who can hardly see the screen.
H: 9. Use the camera as a magnifier for paper
P: Small print is not only on the phone. The magnifier in BigFont uses the camera to enlarge medicine labels, bills and menus up to 8x, with a flashlight, a freeze button and high contrast, and it can read the printed text aloud.
H: Quick setup in two minutes
S: Raise the font size :: In Settings under Display, move the font size slider up, or use BigFont if you need more than the maximum.
S: Switch on bold text :: In the same menu, turn on bold text and high contrast text.
S: Choose dark theme :: Turn on dark theme and automatic brightness.
S: Add a shortcut :: Put the BigFont widget or Quick Settings tile where you can reach it, so you can change the size with one tap.
H: Frequently asked questions
Q: What is the fastest way to make text bigger on Android? :: Open Settings, go to Display and raise the font size. For more than the maximum, install BigFont and choose a size up to 1000%.
Q: What font size is best for seniors? :: It depends on eyesight and screen size. Start with the eye test in BigFont and go one step bigger if reading still takes effort.
Q: Does dark theme really help the eyes? :: It reduces glare in dim rooms, and many people find it more comfortable. In bright daylight, dark text on a light background can be easier to read, so use what feels best.
Q: Do these settings work on every Android phone? :: Yes, although the menu names differ slightly between brands. Searching for font size in the Settings app takes you to the right place.
''')

_here = os.path.dirname(os.path.abspath(__file__))
for _f in sorted(glob.glob(os.path.join(_here, 'glong_*.py'))):
    exec(compile(open(_f, encoding='utf-8').read(), _f, 'exec'), {'gl': gl})
if 'zh-TW' in GL and 'zh-HK' not in GL: GL['zh-HK'] = GL['zh-TW']
# ---- blog articles (guides_blog.py): appended after the 3 long guides, only for languages that have them ----
import sys as _sys; _sys.path.insert(0, _here)
import guides_blog as _B
for _k, _v in _B.load(_parse).items():
    if _k in GL and len(GL[_k]) == 3: GL[_k] = GL[_k] + _v
LSLUGS += _B.BLOG_SLUGS; LICONS += _B.BLOG_ICONS
# ---- release articles (guides_news.py): appended after the blog articles, for languages with a text and screenshots ----
import guides_news as _N
NEWS_FIRST = len(LSLUGS)
for _k, _v in _N.load(_parse, NEWS_FIRST).items():
    if _k in GL and len(GL[_k]) == NEWS_FIRST and os.path.isdir(_N.shots_dir(0, _k)): GL[_k] = GL[_k] + _v
LSLUGS += _N.NEWS_SLUGS; LICONS += _N.NEWS_ICONS
# ---- "alternative to" articles (guides_alt.py): appended after the release article, for languages with a text and the release screenshots ----
import guides_alt as _ALT
ALT_FIRST = len(LSLUGS)
for _k, _v in _ALT.load(_parse, ALT_FIRST).items():
    if _k in GL and len(GL[_k]) == ALT_FIRST: GL[_k] = GL[_k] + _v
LSLUGS += _ALT.ALT_SLUGS; LICONS += _ALT.ALT_ICONS
# ---- everyday how-to articles (guides_tips.py): appended after the alternative articles ----
import guides_tips as _T
TIPS_FIRST = len(LSLUGS)
for _k, _v in _T.load(_parse, TIPS_FIRST).items():
    if _k in GL and len(GL[_k]) == TIPS_FIRST: GL[_k] = GL[_k] + _v
LSLUGS += _T.TIPS_SLUGS; LICONS += _T.TIPS_ICONS
# ---- market articles (guides_market.py): appended after the how-to articles, only for ar, pt-BR, zh-TW and zh-HK ----
import guides_market as _M
MARKET_FIRST = len(LSLUGS)
for _k, _v in _M.load(_parse, MARKET_FIRST).items():
    assert len(GL[_k]) == MARKET_FIRST, _k
    GL[_k] = GL[_k] + _v
LSLUGS += _M.MARKET_SLUGS; LICONS += _M.MARKET_ICONS
