# -*- coding: utf-8 -*-
"""In-depth part of the 3 first guides (guides.py), added 22/12/2026: they were ~200 words with one picture.
One element per line, like guides_long.py:  H: heading  P: paragraph  L: bullet  Q: question :: answer
Translations: gmore_<lang>.py calling gm('<lang>', art1, art2, art3), exact English line sequence.
FIGS puts pictures under a heading: 'n<k>' = real app screenshot k of news_shots, 'p<k>' = drawn phone screen k of phone_shots.
Every picture comes from the folder of the page's own language."""
import glob, os
MORE = {}
PICK = {}   # the 'choose a size' step: the app has no box to type a percentage any more
FIGS = [{1: ['n1', 'n2'], 2: ['n3'], 3: ['p9'], 4: ['n6']},
        {1: ['p0'], 2: ['p2', 'n2'], 3: ['n4'], 4: ['n5']},
        {1: ['n4'], 4: ['n5', 'n1']}]
# the same for the long guides and blog articles (guides_long.GL[0..7], English heading numbers)
LFIGS = [{1: ['n2'], 2: ['p6'], 3: ['p7'], 4: ['p8'], 6: ['n1', 'n3']},
         {1: ['p0'], 3: ['n4'], 4: ['n1', 'n2'], 6: ['n6']},
         {1: ['p0'], 2: ['n2'], 3: ['p7'], 4: ['p6'], 5: ['n7'], 6: ['p9'], 7: ['p8'], 8: ['n5'], 9: ['p4'], 10: ['n1']},
         {5: ['p7'], 6: ['n1', 'n2']},
         {5: ['p7', 'n7'], 6: ['n1', 'n2']},
         {3: ['p7'], 4: ['p0', 'n2']},
         {2: ['p0'], 3: ['p7'], 4: ['p6'], 5: ['p8'], 6: ['n7'], 12: ['n2', 'n4']},
         {2: ['p0'], 3: ['n1'], 5: ['p7'], 7: ['n2', 'n3']}]

def _parse(key, n, txt):
    out = []
    for ln in txt.strip().split('\n'):
        ln = ln.strip()
        if not ln: continue
        assert ln[1:2] == ':' and ln[0] in 'HPLQ', (key, n, ln[:40])
        k, v = ln[0], ln[2:].strip()
        if k == 'Q':
            assert v.count('::') == 1, (key, n, ln[:60])
            v = tuple(x.strip() for x in v.split('::'))
        assert v and all(v), (key, n)
        out.append((k, v))
    return out

def gm(key, pick, *arts):
    assert len(arts) == 3 and pick.strip(), key
    PICK[key] = pick.strip()
    parsed = [_parse(key, n, a) for n, a in enumerate(arts)]
    if 'en' in MORE:
        for n, a in enumerate(parsed):
            want = ''.join(k for k, _ in MORE['en'][n]); got = ''.join(k for k, _ in a)
            assert want == got, (key, n, want, got)
    MORE[key] = parsed

gm('en', 'Take the 30-second eye test, pick a size on the list or use Custom size, then check the preview.', '''
H: Which size should you start with?
P: Most people need less than they expect. Go up in steps, read a few real messages at each size and stop when you no longer squint. These starting points work for most eyes:
L: 130% to 150%: you can read the phone, but your eyes get tired in the evening.
L: 180% to 200%: you hold the phone at arm's length or reach for your glasses to read a message.
L: 250% to 300%: you read with glasses and small letters are still blurred.
L: 400% to 500%: you have low vision and prefer a few very large words on the screen.
H: Check the preview, then apply
P: Open Custom size in Biggy and move the slider or tap plus and minus. A short sample chat grows and shrinks as you move, so you see the result before anything changes on the phone. After you tap Apply, an Undo button stays on the screen. If the text is too large, one tap brings back the size you had before.
H: What to do when one app looks wrong
P: Text that is three times larger needs three times more room, and not every app is ready for it. Buttons may be cut off or a line may end too early. You do not have to make the whole phone smaller for that. Open Per-app sizes in the Tools tab, choose the app and give it a smaller size. Biggy switches to it when you open that app and goes back to your large size when you leave.
H: Keep your size and switch it quickly
P: Some phones forget the text size after a restart or a system update. Turn on Keep my text size in the settings of Biggy and the app puts your size back. There you can also add a button to Quick Settings, which switches between normal and large text when you swipe down, and a home screen widget with A− and A+ buttons.
Q: Will very large text damage my phone or my apps? :: No. Biggy changes the same setting that Android uses for its own font size. Your photos, messages and apps stay as they are, and 100% brings back the normal look.
Q: Why does the text stay small in some apps? :: Some games and a few other apps draw text at a fixed size and ignore the Android setting. For those, use the magnification gesture in the Android accessibility settings.
Q: Is it better to raise the font size or the display size? :: Raise the font size first, because only the text grows. Raise the display size as well if buttons and icons are hard to tap.
''', '''
H: Before you start: watch how they use the phone
P: Ask your parent to open a message and read it to you. If they move the phone away, tilt it or guess words, the text is too small. Note the three or four apps they open every day. Those are the ones to get right, and the rest can wait for another visit.
H: Choose a size they can read without effort
P: Do the eye check together, in the light they normally sit in and with the glasses they normally wear. Take the size it suggests and open a real chat. A good size lets them read a whole message aloud without stopping. For many people over 70 that is between 150% and 250%. If they hesitate, go one step larger.
H: Put the family one tap away
P: A long contact list is hard to use for someone who sees poorly or forgets names. In the Tools tab of Biggy, open Call family and add the people they call most, by name and number or from the contacts. After that one tap makes the call. Put yourself first in the list.
H: Let the phone read to them
P: On days when the eyes are tired, listening is easier. Read screen adds a round button that stays on top of the apps: one tap reads the screen aloud, another tap stops it. Read papers does the same for letters, bills and medicine boxes with the camera. Show both once, slowly, and let your parent try them alone.
H: Checklist before you hand the phone back
L: The text size is set and Keep my text size is on.
L: Ringtone and call volume are loud enough to hear from the next room.
L: The screen stays on for at least one minute before it turns off.
L: The home screen holds only the apps they use, with the phone and messages at the bottom.
L: Your number is the first one in Call family.
P: Change only a few things on one day. New places for old buttons confuse people more than small text does. Come back after a week, ask what is still difficult and adjust one thing at a time.
Q: The text became small again on my mother's phone. What happened? :: Some phones reset the text size after a restart or an update. Open the settings of Biggy and turn on Keep my text size, and it will be put back.
Q: Can my parent change the size by accident? :: The size changes only when someone taps Apply or the widget. If that happens, Undo or a tap on the usual size in the list brings it back.
Q: Do I need a special phone for seniors? :: Usually not. A normal Android phone with large text, few icons and one-tap calls to the family is enough for most people, and they keep the apps the rest of the family uses.
''', '''
H: Magnifier, Read papers or Read screen: which one do you need?
P: Biggy has three tools for text that is hard to read. All of them are in the Tools tab.
L: Magnifier: for a quick look at a price tag, a menu or a serial number. You see the live picture, only larger.
L: Read papers: for a letter, a bill or a leaflet. It takes a picture, shows the words in large text and reads them aloud.
L: Read screen: for text that is already on the phone, such as a message or a news page.
H: How to get a sharp picture
L: Hold the phone 10 to 15 cm from the paper and move it away slowly until the letters are sharp.
L: Rest your elbows on the table, or freeze the picture and read it calmly.
L: Turn on the light, but tilt the phone a little on shiny paper so that the lamp does not reflect.
L: Wipe the camera lens. A fingerprint makes every letter look blurred.
L: Zoom only as far as you need. At a lower zoom you see whole words and lose the line less often.
H: Have a letter or a medicine box read aloud
P: Open Read papers, point the camera at the whole page and take a picture. You can also choose a photo that is already on the phone, for example one that a relative sent you. Biggy finds the words, shows them in large text and reads them aloud. It recognizes printed text in Latin letters, Chinese, Japanese, Korean and Devanagari. Handwriting is often not recognized. For medicines, always compare the dose with the box or ask your pharmacist.
H: When the small text is on the phone itself
P: A camera cannot magnify its own screen. Raise the text size of the whole phone on the first tab of Biggy, and turn on Read screen for long texts. A round button then stays on top of your apps. Tap it to listen and tap it again to stop.
Q: Does the magnifier need the internet? :: No, the magnifier works without a connection. Read papers may download a small text module the first time, so open it once while you have Wi-Fi.
Q: Are my letters and photos sent anywhere? :: No. Biggy finds the words on the phone itself and sends nothing.
Q: Is a phone as good as a real magnifying glass? :: For short texts it is often better, because it adds light, contrast and a voice. For reading a book for an hour, a magnifying glass with a stand or an e-reader is more comfortable.
''')

_here = os.path.dirname(os.path.abspath(__file__))
for _f in sorted(glob.glob(os.path.join(_here, 'gmore_*.py'))):
    exec(compile(open(_f, encoding='utf-8').read(), _f, 'exec'), {'gm': gm})
