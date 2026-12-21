# -*- coding: utf-8 -*-
# "Alternative to <market leader>" articles (21/12/2026). Each one presents Biggy as the better choice for one
# well-known app, with a real photo on top (Unsplash License) and REAL screenshots of Biggy under some headings
# (the 5.50 release screenshots in news_shots/5.50/<lang>/). No pictures of the other apps.
# Same line format as guides_long.py:
#  T: title   D: meta description   A: direct answer (lead)
#  H: section heading   P: paragraph   L: bullet   S: step title :: step text   Q: question :: answer
# Translations live in galt_<lang>.py, call ga('<lang>', art1, art2, art3) and must keep the English sequence of
# prefixes. They are localized, not word for word: the other app is named as Google Play shows it in that language,
# and examples (phone brands, chat apps) follow the market of that language.
# Facts about the other apps come from their Google Play pages (en-US, 21/12/2026):
#  Big Font (change font size), AZSoft, com.a0soft.gphone.bfont, 5M+: 25%-500%, 251% and above + no ads need PRO.
#  Magnifier & Microscope [Cozy], HANTORM, com.hantor.CozyMag, 10M+: magnifier, x2/x4 microscope, LED, freeze,
#   color filters, macro camera; ads + in-app purchases; no read-aloud in its description.
#  BIG Launcher for Seniors, name.kunes.android.launcher.demo, 1M+: replaces the home screen; free version limited
#   (right column only, 5 extra screens, no settings password, reminders to buy); paid full version / suite.
# The articles are appended to GL[lang] after the release article, only for languages that have a galt file and
# release screenshots (they reuse them).
import glob, os
ALT_SLUGS = ['big-font-change-font-size-alternative', 'magnifier-app-alternative-reads-aloud', 'big-launcher-alternative-seniors']
ALT_ICONS = ['🔁', '🔎', '🏠']
ALT_PUB = '2026-12-21'
# real photos (Unsplash License): seo-site/assets/blog/<slug>.jpg + blog_photos/<slug>.jpg, (photographer, photo page)
ALT_PHOTOS = [
    ('Vitaly Gariev', 'https://unsplash.com/photos/cHbyGVOQspk'),
    ('Vitaly Gariev', 'https://unsplash.com/photos/elderly-couple-looking-at-bills-and-phone-_nl1owGBorc'),
    ('Georg Pflueger', 'https://unsplash.com/photos/woman-in-brown-button-up-shirt-holding-white-smartphone-TeWwYARfcM4'),
]
# heading number (1-based, id="s<N>") -> Biggy 5.50 screenshots (1 home, 2 custom, 3 result, 4 tools, 5 read screen,
# 6 settings, 7 dark) shown under that heading
ALT_FIGS = [{2: [2, 3], 4: [4], 5: [6]}, {2: [4], 4: [5], 5: [1]}, {2: [1], 3: [4], 5: [7]}]
GALT = {}

def load(parse, first):
    def ga(key, *arts):
        assert len(arts) == len(ALT_SLUGS), key
        parsed = [parse(key, first + n, a) for n, a in enumerate(arts)]
        if 'en' in GALT:
            for n, a in enumerate(parsed):
                want = ''.join(k for k, _ in GALT['en'][n]['els']); got = ''.join(k for k, _ in a)
                assert want == got, (key, n, want, got)
        res = []
        for a in parsed:
            d = dict(els=a)
            d['title'] = next(v for k, v in a if k == 'T'); d['desc'] = next(v for k, v in a if k == 'D'); d['answer'] = next(v for k, v in a if k == 'A')
            d['steps'] = [v for k, v in a if k == 'S']; d['faq'] = [v for k, v in a if k == 'Q']
            res.append(d)
        GALT[key] = res
    ga('en', *EN)
    here = os.path.dirname(os.path.abspath(__file__))
    for f in sorted(glob.glob(os.path.join(here, 'galt_*.py'))):
        exec(compile(open(f, encoding='utf-8').read(), f, 'exec'), {'ga': ga})
    if 'zh-TW' in GALT and 'zh-HK' not in GALT: GALT['zh-HK'] = GALT['zh-TW']
    return GALT

EN = ['''
T: The best free alternative to Big Font (change font size): Biggy
D: Looking for an alternative to the Big Font (change font size) app? Biggy makes text bigger in all apps, from 50% to 500%, with every size free, one-tap Undo, a size for each app and a phone that reads aloud.
A: If you use Big Font (change font size) and want more, Biggy is the free alternative that does everything in one app. It sets the text size of the whole phone from 50% to 500%, and every size is free, with no PRO license to buy. You see a preview before you apply, you undo with one tap, and you can give each app its own size. Biggy also reads the screen and paper letters aloud, calls family with one tap, and can be set up for a parent from your own phone.
H: Why people look for an alternative
P: Big Font (change font size) is one of the oldest font apps on Google Play, and it does its main job well: it scales the system text from 25% to 500%. But according to its Google Play page, sizes of 251% and above, and use without ads, need a paid PRO license. Many people who need very big text are exactly the people who need those large sizes every day.
P: Others want more than a slider. They want to see the result before they change anything, to go back easily if the text is too big, and to have help for the moments when bigger text is not enough, like reading a bill or a medicine box.
H: Biggy: every size is free, and one tap undoes it
P: Open Biggy and the first screen shows the size you use now and a list of ready sizes, each with a sample line such as Hello, Mom. Tap Apply and the whole phone changes: WhatsApp, messages, settings, the browser and every app that follows the system text size. Custom size goes anywhere from 50% to 500% with a slider or plus and minus buttons, and a sample chat shows the result at once.
P: After you apply a size, Biggy shows the new size and an Undo button. If it is too big, one tap brings back the size you had before. Every size is part of the free app: there is no PRO version and nothing to unlock.
H: Biggy and Big Font (change font size) side by side
L: Text size: Biggy 50% to 500%, all free. Big Font: 25% to 500%, sizes from 251% need PRO.
L: Undo: Biggy shows an Undo button after every change.
L: A size for each app: Biggy can give chat apps big text and maps a normal size.
L: Eye check: Biggy suggests a size that suits your eyes in 30 seconds.
L: Read aloud: Biggy reads the screen and paper letters aloud. Big Font has a magnifier but no reading aloud.
L: Family: Biggy can be set up for a parent with a link or a QR code, and calls family with one tap.
L: Ads: both apps show ads. In Biggy a full-screen ad comes only after you finish a task, never in the middle of it.
P: Facts about the other app come from its Google Play page in December 2026 and may change.
H: More than a font slider
P: The Tools tab of Biggy holds everything that helps when the text alone is not enough. Per-app sizes gives each app its own size. Eye check tests your eyes at arm's length and suggests a size. Magnifier turns the camera into a magnifying glass with a light. Read papers takes a picture of a letter, a bill or a medicine box, shows the words in large text and reads them aloud. Read screen puts a round button on top of your apps that reads any screen aloud. Call family calls the people you love with one tap.
H: A size that stays, and a button in Quick Settings
P: Some phones lose the text size after a restart or an update. Keep my text size in Biggy sets your size again by itself. A Quick Settings button switches between normal and big text from the top of the screen, and a home screen widget has A- and A+ buttons, so you rarely need to open the app at all. Light, dark or automatic colors keep it easy on the eyes day and night.
H: How to switch to Biggy in two minutes
S: Install Biggy :: Download it free from Google Play with the button on this page.
S: Pick a size :: Tap Apply on a size in the list, or open Custom size and move the slider.
S: Allow the setting once :: Android asks once if Biggy may change system settings. Turn it on and go back.
S: Keep or undo :: Look at your messages. If the size is right, tap Done; if not, tap Undo.
P: You can keep both apps, but only one app should change the system font size, so the sizes do not fight each other. After you choose your size in Biggy, you can remove the old app if you no longer need it.
H: Frequently asked questions
Q: Is Biggy really free at 300%, 400% and 500%? :: Yes. Every size from 50% to 500% is free in Biggy. The app is supported by ads, and there is no PRO version to buy.
Q: Does Biggy work on Samsung, Xiaomi, OPPO and Pixel phones? :: Yes. Biggy works on Android 7.0 and later, on phones, tablets and foldables of all major brands, and it needs no root.
Q: Will my apps look broken at very large sizes? :: Some apps may cut off words above 200%, so Biggy warns you first. Try 150% or 200% first, and use Undo if a size is too big.
Q: Can I use Biggy and Big Font (change font size) together? :: You can install both, but let only one of them set the text size. Otherwise each app may change the size the other one set.
''', '''
T: A better magnifier app for small print: Biggy reads it aloud
D: Looking for an alternative to Magnifier & Microscope [Cozy] or other magnifier apps? Biggy magnifies small print with the camera and a light, and it also reads letters, bills and medicine boxes aloud, free.
A: Magnifier apps such as Magnifier & Microscope [Cozy] make small print bigger, but you still have to read it. Biggy is a free alternative that goes one step further: its camera magnifier zooms in with a light, and Read papers takes a picture of a letter, a bill or a medicine box, shows the words in large text and reads them aloud. Biggy also makes the text of the whole phone bigger, so one app helps with paper and with the screen.
H: When a magnifier is not enough
P: A magnifying glass, real or on the phone, makes letters bigger. That is enough for a price tag. It is not enough for a two-page letter from the bank, the small leaflet in a box of pills, or a menu in a dim restaurant. You move the phone line by line, the picture shakes, and after a few minutes your eyes are tired.
P: What most people really want is simple: point the phone at the paper and have the words in big, clear text, or just hear them.
H: Biggy reads small print aloud
P: In Biggy, open the Tools tab and tap Read papers. Point the camera at the paper and take a picture, or choose a photo that is already on the phone. Biggy finds the words, shows them in large text and reads them aloud. No more moving the phone line by line over the paper.
P: For a quick look there is also the Magnifier: it zooms in up to 10 times, turns on the light in the dark, freezes the picture so you can hold it still, and has a high contrast view with yellow letters on black for faded print.
H: Biggy and Magnifier & Microscope [Cozy] side by side
L: Magnifier with zoom, light and freeze: both apps. Biggy zooms up to 10 times.
L: Read printed text aloud: Biggy. Cozy's Google Play page lists no reading aloud.
L: Show the words of a paper in large text: Biggy.
L: Read the screen of the phone aloud: Biggy, with a round button on top of your apps.
L: Make the text of all apps bigger, from 50% to 500%: Biggy.
L: Microscope mode, color filters and macro photos: Cozy, if you need them for hobby work.
L: Price: Biggy is free, with ads. Cozy shows ads and sells in-app items.
P: Facts about the other app come from its Google Play page in December 2026 and may change.
H: It also reads the screen aloud
P: Small print is not only on paper. Turn on Read screen and a round button stays on top of your apps. Tap it and Biggy reads the words on the screen aloud, in a message, a news article or a web page. Tap again to stop, and drag the button wherever you like. Biggy reads only when you tap the button, skips passwords, and saves or sends nothing.
H: One app for paper and for the screen
P: A magnifier app helps only when you open it. Biggy also makes every app easier to read all day long: the text of the whole phone goes up to 500%, each app can have its own size, and an eye check suggests the right size in 30 seconds. One install replaces a magnifier, a reading app and a font app, and it is free.
H: How to read a letter aloud with Biggy
S: Install Biggy :: Download it free from Google Play with the button on this page.
S: Open Tools :: Tap the Tools tab at the bottom, then Read papers.
S: Take a picture :: Hold the phone over the paper with good light and take a picture. A photo from the gallery also works.
S: Listen :: Biggy shows the words in large text and reads them aloud. Tap stop when you are done.
H: Frequently asked questions
Q: Is Biggy a good alternative to a magnifier app? :: Yes. Biggy has a camera magnifier with zoom, light and freeze, and it also reads printed text aloud, which most magnifier apps cannot do.
Q: Which languages can Biggy read aloud? :: Biggy speaks with the voice of your Android phone, so Read screen reads in the languages your phone can speak. Read papers recognizes printed text in Latin letters, Chinese, Japanese, Korean and Devanagari.
Q: Does Read papers send my letters anywhere? :: No. Biggy finds the words on your phone with Google Play services and sends nothing. The first time, the phone may download a small text module.
Q: Is Biggy free? :: Yes. Biggy is free to download and use and is supported by ads. There are no paid features.
''', '''
T: An alternative to BIG Launcher: an easy phone for seniors without a new home screen
D: Looking for an alternative to BIG Launcher for Seniors? Biggy keeps the phone your parents already know and makes it easy: big text in all apps, one-tap calls to family, reading aloud, and setup from your own phone. Free.
A: BIG Launcher for Seniors replaces the home screen with large buttons. Biggy is a free alternative for families who would rather keep the phone their parents already know. It makes the text of every app bigger, from 50% to 500%, calls family with one tap, reads the screen and paper letters aloud, and you can set it up for a parent with a link or a QR code. Nothing new to learn, and no full version to buy.
H: Why many families do not want a new home screen
P: A senior launcher changes the whole look of the phone. For some people that is the right choice. For many others it is a big change: the icons they know are gone, the photos and WhatsApp are in a new place, and every family member who helps has to learn a new system too. When something goes wrong, nobody remembers how the launcher was set up.
P: Often the real problems are simpler: the letters are too small, the contact list is too long, and printed papers are hard to read. Biggy fixes exactly these problems and leaves everything else where it was.
H: Same phone, just bigger and simpler
P: Biggy does not replace the home screen. It changes the system text size, so every app the person already uses gets bigger: WhatsApp, messages, the phone app, settings and the browser. Pick a ready size such as 130% or 160%, or set any size up to 500%, and undo it with one tap if it is too much. Each app can also have its own size.
H: One-tap calls and reading aloud
P: Call family keeps the people your parent calls most on one screen. Add them by name and number or from the contacts, and after that one tap calls them, with no searching in a long list. Read screen adds a round button that reads any screen aloud, and Read papers reads letters, bills and medicine boxes aloud with the camera. A magnifier with a light helps with menus and price tags.
H: Biggy and BIG Launcher side by side
L: Home screen: Biggy keeps it. BIG Launcher replaces it with its own screen.
L: Big text in every app: Biggy, from 50% to 500%. BIG Launcher enlarges its own screens.
L: Calls to family with one tap: both.
L: Read the screen and paper letters aloud: Biggy.
L: Set up from your own phone with a link or a QR code: Biggy.
L: SOS button and a fully custom home screen: BIG Launcher, if you need them.
L: Price: Biggy is free, with ads. BIG Launcher has a limited free version and a paid full version.
P: Facts about the other app come from its Google Play page in December 2026 and may change.
H: Set it up for a parent, from your own phone
P: Choose the text size on your own phone, then send it as a link or show a QR code. When your parent opens Biggy from the link, the size is ready, with no settings to explain on the phone. Easy setup in the app also finds a good size in three simple steps. Keep my text size makes sure the size comes back after a restart, and light, dark or automatic colors keep it comfortable at night.
H: How to make a parent's phone easy in five minutes
S: Install Biggy on their phone :: Download it free from Google Play with the button on this page.
S: Choose the size together :: Use Easy setup or the list of sizes. Ask them to read a message at their usual distance.
S: Add family to Call family :: Open Tools, then Call family, and add the three or four people they call most.
S: Show the round button :: Turn on Read screen and show them how one tap reads a message aloud.
H: Frequently asked questions
Q: Is Biggy a launcher? :: No. Biggy keeps the normal home screen and makes the phone easier to read and use. You can use it together with a launcher if you want both.
Q: Does Biggy have an SOS button? :: No. Biggy focuses on reading, big text and one-tap calls to family. If an SOS button is essential, a senior launcher may be the right choice.
Q: Can I set up Biggy for my mother from far away? :: Yes. Choose the size on your phone and send it as a link. When she opens Biggy from the link, the size is ready.
Q: Is Biggy free? :: Yes. Biggy is free to download and use and is supported by ads. There are no paid features.
''']
