# -*- coding: utf-8 -*-
# Release articles (20/12/2026): "what is new in version X" with REAL screenshots of the app (captured on an emulator,
# one set per language in news_shots/<version>/<lang>/<n>-<name>.webp). Same line format as guides_long.py:
#  T: title   D: meta description   A: direct answer (lead)
#  H: section heading   P: paragraph   L: bullet   S: step title :: step text   Q: question :: answer
# Translations live in gnews_<lang>.py, call gn('<lang>', art) and must keep the English sequence of prefixes.
# The article is appended to GL[lang] after the 3 long guides and the 5 blog articles (index 8), only for languages
# that have a gnews file AND a screenshot folder.
import glob, os
NEWS_SLUGS = ['biggy-5-50-new-design-read-aloud-call-family']
NEWS_ICONS = ['🎉']
NEWS_PUB = '2026-12-20'
NEWS_VER = ['5.50']
# screenshots: files in news_shots/5.50/<lang>/
SHOT_NAMES = ['1-home', '2-custom', '3-result', '4-tools', '5-readscreen', '6-settings', '7-dark']
# heading number (1-based, as in the page: id="s<N>") -> screenshots shown right under that heading
NEWS_FIGS = [{2: [1], 3: [2, 3], 4: [4], 5: [5], 7: [6, 7]}]
# shots left out of the article for a language (app preview clips its third chat bubble there in 5.50)
NEWS_SKIP = {l: (2,) for l in ('ta', 'te', 'ml', 'my', 'km', 'ka')}
# /img/* is cached for one year: a changed picture needs a new address (5b: app name Biggy -> Big Font, 29/12/2026)
SHOT_URL = {5: '5b'}
HERO = [[1, 4, 3]]     # three shots side by side on top of the article and in the share image
GNEWS = {}

def shots_dir(i, lang):
    base = os.environ.get('NEWS_SHOTS', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'news_shots'))
    return os.path.join(base, NEWS_VER[i], lang)

def load(parse, first):
    def gn(key, *arts):
        assert len(arts) == len(NEWS_SLUGS), key
        parsed = [parse(key, first + n, a) for n, a in enumerate(arts)]
        if 'en' in GNEWS:
            for n, a in enumerate(parsed):
                want = ''.join(k for k, _ in GNEWS['en'][n]['els']); got = ''.join(k for k, _ in a)
                assert want == got, (key, n, want, got)
        res = []
        for a in parsed:
            d = dict(els=a)
            d['title'] = next(v for k, v in a if k == 'T'); d['desc'] = next(v for k, v in a if k == 'D'); d['answer'] = next(v for k, v in a if k == 'A')
            d['steps'] = [v for k, v in a if k == 'S']; d['faq'] = [v for k, v in a if k == 'Q']
            res.append(d)
        GNEWS[key] = res
    gn('en', *EN)
    here = os.path.dirname(os.path.abspath(__file__))
    for f in sorted(glob.glob(os.path.join(here, 'gnews_*.py'))):
        exec(compile(open(f, encoding='utf-8').read(), f, 'exec'), {'gn': gn})
    if 'zh-TW' in GNEWS and 'zh-HK' not in GNEWS: GNEWS['zh-HK'] = GNEWS['zh-TW']
    return GNEWS

EN = ['''
T: BigFont 5.50: a new look, text up to 500%, and a phone that reads aloud
D: BigFont 5.50 for Android brings a simpler design with big buttons, text sizes from 50% to 500% with one-tap Undo, and three new tools: Read papers, Read screen and Call family. See real screenshots of the new version.
A: BigFont 5.50 is the biggest update of the app so far. It has a new, simpler design with large buttons, sets the text size of the whole phone anywhere from 50% to 500%, and undoes a change with one tap. Three new tools make every day easier: Read papers reads letters and bills aloud, Read screen reads any screen aloud, and Call family calls the people you love with one tap. The update is free on Google Play.
H: What is new in BigFont 5.50
L: A new design: big buttons, simple screens, light or dark colors.
L: Text sizes from 50% to 500%, with a preview and an Undo button.
L: Read papers: the camera reads a letter, a bill or a medicine box aloud.
L: Read screen: a round button reads the words on any screen aloud.
L: Call family: one tap calls the people you call most.
L: Keep my text size: your size comes back after the phone restarts.
H: A simpler screen with big buttons
P: BigFont now has only two tabs. Text size shows the size you use now and a list of ready sizes, each with a sample line, so you see how big it is before you tap Apply. Tools holds everything else. The buttons are large, the words are short, and the app stays easy to use even when the text of the phone is very large.
H: Any size from 50% to 500%, and one tap to undo
P: On the Custom size screen you move a slider or tap plus and minus, and a sample chat shows the result at once. Android itself stops at 200% on new phones and at about 130% on older ones. BigFont goes up to 500% in all apps that follow the system text size, and it needs no root.
P: After you apply a size, BigFont tells you the new size and shows an Undo button. If the text is too big or too small, one tap brings back the size you had before. Above 200% some apps may cut off words, so the app warns you first, and you can always go back to the normal size.
H: Read papers: letters, bills and medicine boxes read aloud
P: Small print on paper is often harder to read than the phone. Open Read papers, point the camera at a letter, a bill or a medicine box and take a picture. BigFont finds the words, shows them in large text and reads them aloud. You can also choose a photo that is already on the phone.
H: Read screen: a round button that reads any screen aloud
P: Turn on Read screen and a round button stays on top of your apps. Tap it and BigFont reads the words on the screen aloud, in a message, a news article or a web page. Tap again to stop, and drag the button to move it. BigFont reads only when you tap the button, skips passwords, and saves or sends nothing.
H: Call family with one tap
P: Add the people you call most, by typing a name and number or by choosing from your contacts. After that, one tap calls them, with no searching in a long contact list. It is a kind thing to set up for parents and grandparents who find a normal phone book hard to use.
H: Light or dark colors, and a size that stays
P: In Settings you choose light colors, dark colors or automatic. Keep my text size sets your size again if the phone loses it after a restart, which happens on some brands. The Quick Settings button, the home screen widget, the magnifier, the eye check and a different text size for each app are all still there.
H: How to get the update
S: Open Google Play :: Search for BigFont, or use the Google Play button on this page.
S: Tap Update :: If you see Open instead of Update, you already have the new version, or it will reach your phone in a few days.
S: Choose your size :: Open BigFont, pick a size on the list or use Custom size, and tap Apply.
S: Try the new tools :: Open the Tools tab and try Read papers, Read screen and Call family.
H: Frequently asked questions
Q: Is BigFont 5.50 free? :: Yes. BigFont is free to download and use.
Q: What is the largest text size in BigFont 5.50? :: 500% of the normal size, and the smallest is 50%. Sizes above 200% are very large, so try 150% or 200% first.
Q: Does Read screen see my passwords? :: No. BigFont reads only when you tap the round button, skips password fields, and does not save or send what is on the screen.
Q: Which phones get the update? :: Android phones and tablets with Android 7.0 or later, including Samsung, Xiaomi, OPPO, vivo and Pixel phones and foldables.
Q: Will I lose my text size after the update? :: No. The size you use now stays the same after the update.
''']
