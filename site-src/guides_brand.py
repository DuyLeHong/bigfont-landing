# -*- coding: utf-8 -*-
# Brand guides (English only for now): how to make text bigger on each phone brand.
# Same line format as guides_long.py:
#  T: title   D: meta description   A: direct answer (lead)
#  H: section heading   P: paragraph   L: bullet   S: step title :: step text   Q: question :: answer
#  I: picture :: caption  (phone screenshot /img/guide/en/<picture>.webp, drawn by phone_shots/gen.js)
# Menu names were checked against the makers' own help pages in Dec 2026 (Samsung, Xiaomi, Google)
# and techbone for OPPO; vivo menus vary by system version, so that guide leans on the Settings search.
BSLUGS = ['bigger-text-samsung-galaxy', 'bigger-text-xiaomi-redmi-poco', 'bigger-text-oppo-realme', 'bigger-text-vivo-iqoo', 'bigger-text-google-pixel']
BICONS = ['S', 'Mi', 'O', 'v', 'G']

_SAMSUNG = """
T: How to make text bigger on a Samsung Galaxy phone
D: Step-by-step: change the font size on a Samsung Galaxy (One UI), turn on bold font and Screen zoom, and what to do when the largest size is still too small.
A: On a Samsung Galaxy, open Settings, tap Display, then Font size and style, and drag the Font size slider to the right. Turn on Bold font for clearer letters and raise Screen zoom if buttons are also small. If the largest size is still not enough, the free Big Font app can set the font size up to 1000%.
H: Change the font size in Samsung settings
S: Open Settings :: Tap the gear icon, or swipe down and tap the gear in the quick panel.
S: Tap Display, then Font size and style :: You can also type Font size in the search bar at the top of Settings.
I: samsung-1 :: Samsung Settings, Display: tap Font size and style.
S: Drag the Font size slider :: Move it to the right until the preview text is easy to read. The change applies right away.
S: Turn on Bold font :: On the same screen, switch on Bold font. Thicker letters are much easier to read, especially outdoors.
I: samsung-2 :: Font size and style: Bold font on and the Font size slider at the largest step.
H: Make buttons and icons bigger with Screen zoom
P: Font size only changes text. If icons and buttons are also hard to tap, go to Settings, Display, Screen zoom and move that slider to the right. Screen zoom makes the whole layout bigger, so less fits on the screen and you scroll more.
I: samsung-3 :: Screen zoom makes text, icons and buttons bigger together.
H: More Samsung settings that help
L: High contrast fonts: in Settings, Accessibility, Vision enhancements (called Visibility enhancements on older One UI versions), turn on High contrast fonts for darker text with an outline.
L: Magnification: on the same screen, turn on Magnification to zoom in on a small detail with a shortcut.
L: Easy mode: in Settings, Display, Easy mode gives a simpler home screen with larger icons.
H: The limit of the built-in setting
P: Samsung's slider stops at a fixed top step. Samsung says the largest option only works in some apps, and other apps fall back to a smaller size. For many people with weak eyesight that is still too small, and there is no way to use a bigger size for just one app.
H: How Big Font goes further
P: Big Font is a free Android app that sets the system font size to any value from 100% to 1000%, works in all apps that follow the system font size and needs no root. You can also give each app its own size, for example very large text in your messaging app and normal text in maps.
S: Install Big Font :: Download it free from Google Play and open it.
S: Allow it to change system settings :: Android asks once. Turn on the switch and return to the app.
S: Pick a size and tap Apply :: Choose a size or type your own percentage, check the preview, then tap Apply.
I: samsung-4 :: Big Font: pick 300% and tap Apply. Each app can also have its own size.
H: Frequently asked questions
Q: Why did my Samsung font size go back to normal? :: Some updates and theme changes reset the font size. Open Settings, Display, Font size and style and set it again, or reapply your size in Big Font.
Q: Does a bigger font change my home screen layout? :: Font size changes only text. Labels under icons can be cut off at very large sizes. Screen zoom is the setting that makes the whole layout bigger.
Q: Can I make the font bigger than Huge on Samsung? :: Not in Samsung settings. Big Font can set the system font size above the largest Samsung step, up to 1000%.
"""

_XIAOMI = """
T: How to make text bigger on a Xiaomi, Redmi or POCO phone
D: Change the text size on Xiaomi, Redmi and POCO phones with HyperOS or MIUI, make letters bolder, and what to do when the largest size is still too small.
A: On a Xiaomi, Redmi or POCO phone, open Settings, tap Display and brightness and look for Font settings or Text size, then pick a larger size. The exact menu name depends on your HyperOS or MIUI version, so the fastest way is to type Text size in the Settings search bar. If the largest size is still too small, the free Big Font app can raise it up to 1000%.
H: Change the text size in Xiaomi settings
S: Open Settings :: Tap the gear icon on the home screen.
S: Search for Text size :: Type Text size or Font in the search bar at the top. On many HyperOS phones it is under Display and brightness, Font settings.
S: Choose a bigger size :: Drag the slider or tap a larger step and look at the preview. Tap Apply if your phone shows that button.
I: xiaomi-1 :: Xiaomi Settings, Display and brightness: open Font settings.
S: Make letters bolder if you can :: Some HyperOS versions offer a font weight slider on the same screen. A heavier weight makes thin letters clearer.
I: xiaomi-2 :: Font settings: Text size at the largest step and a heavier font weight.
H: Make everything bigger with display size
P: Text size only changes the letters. If you also tap the wrong buttons, search Settings for Display size and choose a larger step. Everything gets bigger, including icons and the keyboard, so less fits on the screen.
H: More Xiaomi settings that help
L: Magnification: in Settings, Additional settings, Accessibility, Vision, turn on Magnification to zoom in with a shortcut.
L: High contrast text: on the same Vision screen, turn on high contrast text for darker letters.
L: Elderly mode: some models have a simple mode with bigger icons. Search Settings for Elderly mode or Simple mode.
H: The limit of the built-in setting
P: Xiaomi offers a fixed number of text size steps, and the largest one is still too small for many older people and people with low vision. You also cannot set a different size for each app.
H: How Big Font goes further
P: Big Font is a free Android app that sets the system font size to any value from 100% to 1000% in all apps that follow the system size. It needs no root, and you can give each app its own size.
S: Install Big Font :: Download it free from Google Play and open it.
S: Allow it to change system settings :: Android asks once. Turn on the switch and return to the app.
S: Pick a size and tap Apply :: Choose a size or type your own percentage, check the preview, then tap Apply.
I: xiaomi-3 :: Big Font: pick 300% and tap Apply. Each app can also have its own size.
H: Frequently asked questions
Q: Why does my Xiaomi theme change the font size? :: Some themes come with their own font. If text looks smaller after a theme change, set the text size again in Settings or in Big Font.
Q: Is HyperOS different from MIUI for text size? :: The menus moved a little, but both have a text size setting. The Settings search finds it on either system.
Q: Can a single app have bigger text on Xiaomi? :: Not with the built-in setting, which applies to the whole phone. Big Font can give each app its own size.
"""

_OPPO = """
T: How to make text bigger on an OPPO or realme phone
D: Change the font size on OPPO (ColorOS) and realme (realme UI) phones, make the display bigger, and what to do when the largest size is still too small.
A: On an OPPO phone, open Settings, tap Display and brightness, then Font and display size, and move the font size slider to the right. realme phones use a very similar menu. If the largest font size is still too small, the free Big Font app can raise it up to 1000%.
H: Change the font size in OPPO settings
S: Open Settings :: Tap the gear icon on the home screen.
S: Tap Display and brightness :: On some versions the menu is called Display.
S: Tap Font and display size :: If you do not see it, type Font size in the Settings search bar.
I: oppo-1 :: OPPO Settings, Display and brightness: tap Font and display size.
S: Move the font size slider :: Drag it to the right and check the preview text, then confirm if your phone asks.
I: oppo-2 :: Font and display size: the Font size slider moved to the largest step.
H: Make buttons and icons bigger
P: The same Font and display size screen also has a display size setting. It makes the whole interface bigger, including icons, buttons and the keyboard. Use it when small touch targets are the problem, and keep in mind that less fits on the screen.
H: More OPPO and realme settings that help
L: Bold text: some ColorOS versions offer bold or heavier text on the font screen. Thicker letters are easier to read.
L: High contrast text: look under Settings, Accessibility, Vision for high contrast text.
L: Simple mode: many models have a simple mode with large icons and text. Search Settings for Simple mode.
H: The limit of the built-in setting
P: The font size slider has a fixed top step, and many people with weak eyesight still find it too small. You also cannot give a single app a bigger size than the rest of the phone.
H: How Big Font goes further
P: Big Font is a free Android app that sets the system font size to any value from 100% to 1000% in all apps that follow the system size. It needs no root, and you can give each app its own size.
S: Install Big Font :: Download it free from Google Play and open it.
S: Allow it to change system settings :: Android asks once. Turn on the switch and return to the app.
S: Pick a size and tap Apply :: Choose a size or type your own percentage, check the preview, then tap Apply.
I: oppo-3 :: Big Font: pick 300% and tap Apply. Each app can also have its own size.
H: Frequently asked questions
Q: Is realme the same as OPPO for font size? :: realme UI is built on the same base as ColorOS, so the font size setting sits in a similar place. Use the Settings search if the menu name differs.
Q: Why are some words cut off after I made the font bigger? :: Some apps do not have room for very large text. Pick a slightly smaller size, or use Big Font to give that app its own smaller size.
Q: Does a bigger font use more battery? :: No. Font size does not change battery use.
"""

_VIVO = """
T: How to make text bigger on a vivo or iQOO phone
D: Find the font size setting on vivo and iQOO phones (Funtouch OS and OriginOS), make letters clearer, and what to do when the largest size is still too small.
A: On a vivo or iQOO phone, open Settings and type Font size in the search bar, then pick a larger size. On most recent versions it sits under Display and brightness, and on some older phones it is in the iTheme app under Local font. If the largest size is still too small, the free Big Font app can raise it up to 1000%.
H: Change the font size on vivo
S: Open Settings :: Tap the gear icon on the home screen.
S: Search for Font size :: Type Font size in the search bar at the top of Settings. On many phones it is under Display and brightness.
I: vivo-1 :: vivo Settings search: type Font size and tap the first result.
S: Choose a bigger size :: Drag the slider or tap a larger step and check the preview text.
I: vivo-2 :: Font size screen on vivo with the slider at the largest step.
S: Older phones: use iTheme :: On some older Funtouch OS versions, open the iTheme app, tap Local, then Local font, and choose the Font size tab.
H: Make everything bigger
P: If buttons and icons are also small, search Settings for Display size. A larger display size makes the whole interface bigger, so you scroll more but tap the right button more often.
H: More vivo settings that help
L: Bold or heavier font: some versions let you choose a thicker font on the font screen. Thicker letters are easier to read.
L: Magnification: search Settings for Magnification to zoom in on small details with a shortcut.
L: High contrast text: search Settings for High contrast text for darker letters.
H: The limit of the built-in setting
P: vivo offers a fixed number of font size steps, and the largest one is still too small for many people with low vision. The setting also applies to the whole phone, so you cannot give one app a bigger size.
H: How Big Font goes further
P: Big Font is a free Android app that sets the system font size to any value from 100% to 1000% in all apps that follow the system size. It needs no root, and you can give each app its own size.
S: Install Big Font :: Download it free from Google Play and open it.
S: Allow it to change system settings :: Android asks once. Turn on the switch and return to the app.
S: Pick a size and tap Apply :: Choose a size or type your own percentage, check the preview, then tap Apply.
I: vivo-3 :: Big Font: pick 300% and tap Apply. Each app can also have its own size.
H: Frequently asked questions
Q: I cannot find Font size on my vivo phone. What now? :: Use the search bar at the top of Settings. Menu names change between Funtouch OS and OriginOS versions, but the search always finds the setting.
Q: Does a downloaded font change the size? :: Fonts from the theme store change the style of the letters, and some look smaller than others. Set the size again after you change the font.
Q: Can I make only WhatsApp text bigger? :: The built-in setting is for the whole phone. Big Font can give each app its own size.
"""

_PIXEL = """
T: How to make text bigger on a Google Pixel phone
D: Change the font size and display size on a Google Pixel, turn on bold and high contrast text, and what to do when 200% is still too small.
A: On a Google Pixel, open Settings, tap Display, then Display size and text, and drag the Font size slider to the right. On Android 14 and later the slider goes up to 200%, and you can also turn on Bold text. If that is still too small, the free Big Font app can raise the font size up to 1000%.
H: Change the font size on a Pixel
S: Open Settings :: Swipe down twice and tap the gear, or open the Settings app.
S: Tap Display, then Display size and text :: You can also search Settings for Font size. The same screen is under Accessibility.
I: pixel-1 :: Pixel Settings, Display: tap Display size and text.
S: Drag the Font size slider :: Move it to the right and check the preview. On Android 14 and later it goes up to 200%.
S: Turn on Bold text :: On the same screen, switch on Bold text. Google notes that some apps ignore it.
I: pixel-2 :: Display size and text: Font size at 200% with Bold text on.
H: Make buttons and icons bigger with display size
P: On the same screen, the Display size slider makes everything bigger, not just text. It helps when buttons are hard to tap, but less content fits on the screen. To undo both sliders, tap Reset settings.
H: More Pixel settings that help
L: Font size tile: add the Font size tile to Quick Settings to change the size without opening Settings.
L: High contrast text: on the Display size and text screen, turn on high contrast text, or outline text on newer Android versions.
L: Magnification: in Settings, Accessibility, Magnification, set up a shortcut to zoom in on a small detail.
H: The limit of the built-in setting
P: Android 14 and later stops at 200%, and older versions stop much lower. For many people with low vision, 200% is still not enough, and the setting applies to every app the same way.
H: How Big Font goes further
P: Big Font is a free Android app that sets the system font size to any value from 100% to 1000% in all apps that follow the system size. It needs no root, and you can give each app its own size.
S: Install Big Font :: Download it free from Google Play and open it.
S: Allow it to change system settings :: Android asks once. Turn on the switch and return to the app.
S: Pick a size and tap Apply :: Choose a size or type your own percentage, check the preview, then tap Apply.
I: pixel-3 :: Big Font: pick 300% and tap Apply. Each app can also have its own size.
H: Frequently asked questions
Q: What is the largest font size on a Pixel? :: 200% on Android 14 and later. Big Font can go further, up to 1000%.
Q: Why does text not grow in some apps? :: Some apps use fixed text sizes and ignore the system setting. Display size or magnification still help there.
Q: Font size or display size, which should I change first? :: Change the font size first if only words are hard to read. Add display size when buttons are also too small.
"""

def _parse(txt):
    out = []
    for ln in txt.strip().split('\n'):
        ln = ln.strip()
        if not ln: continue
        assert len(ln) > 2 and ln[1] == ':' and ln[0] in 'TDAHPLSQI', ln[:40]
        k, v = ln[0], ln[2:].strip()
        if k in 'SQI':
            assert v.count('::') == 1, ln[:60]
            v = tuple(x.strip() for x in v.split('::'))
        out.append((k, v))
    d = dict(els=out)
    d['title'] = next(v for k, v in out if k == 'T'); d['desc'] = next(v for k, v in out if k == 'D'); d['answer'] = next(v for k, v in out if k == 'A')
    d['steps'] = [v for k, v in out if k == 'S']; d['imgs'] = [v for k, v in out if k == 'I']; d['faq'] = [v for k, v in out if k == 'Q']
    return d

GB = {'en': [_parse(t) for t in (_SAMSUNG, _XIAOMI, _OPPO, _VIVO, _PIXEL)]}
assert len(GB['en']) == len(BSLUGS) == len(BICONS)
