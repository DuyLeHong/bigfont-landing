# -*- coding: utf-8 -*-
# Everyday how-to articles (22/12/2026): 5 questions people search for, with a real photo on top (Unsplash License) and
# pictures of the page's own language under the headings. Same line format as guides_long.py:
#  T: title   D: meta description   A: direct answer (lead)
#  H: section heading   P: paragraph   L: bullet   S: step title :: step text   Q: question :: answer
# Translations live in gtips_<lang>.py, call gt('<lang>', art1..art5) and must keep the English sequence of prefixes.
# They are localized: chat apps and examples follow the market of the language, Android and BigFont names are the ones
# shown on the phone in that language. A language is built only when it has a gtips file.
# Facts checked 22/12/2026: WhatsApp font size (Settings > Chats > Font size: small/medium/large), Chrome page zoom
# (support.google.com/accessibility/android/answer/13532420), Select to Speak (…/answer/7349565), light and dark mode
# reading studies (nngroup.com/articles/dark-mode).
import glob, os
TIPS_SLUGS = ['make-whatsapp-text-bigger', 'make-web-pages-bigger-android-browser', 'android-read-text-aloud',
              'phone-text-size-changed-by-itself-reset', 'dark-mode-or-light-mode-for-eyes']
TIPS_ICONS = ['💬', '🌐', '🔊', '↩', '🌓']
TIPS_PUB = '2026-12-22'
TIPS_PHOTOS = [
    ('Ali Mkumbwa', 'https://unsplash.com/photos/a-man-and-woman-sitting-next-to-each-other-on-a-bench-YJCU26w-iaA'),
    ('Vitaly Gariev', 'https://unsplash.com/photos/elderly-woman-holding-credit-card-and-smartphone-KEBUtOS3yFc'),
    ('Centre for Ageing Better', 'https://unsplash.com/photos/a-woman-on-her-phone-while-sitting-at-a-table-with-a-laptop-gT6u3vEVSUg'),
    ('Vitaly Gariev', 'https://unsplash.com/photos/elderly-couple-looking-at-a-smartphone-together-BM3aFI-qv64'),
    ('Becca Tapert', 'https://unsplash.com/photos/QofjUnxy9LY'),
]
# heading number (1-based) -> pictures: 'n<i>' real screenshot, 'p<i>' drawn phone screen (see guides_more.py)
TIPS_FIGS = [{2: ['p0'], 3: ['n2', 'n3'], 4: ['p9']}, {3: ['p8'], 4: ['n1', 'n2'], 5: ['n5']}, {3: ['n4', 'n5'], 4: ['p4']},
             {2: ['p0'], 3: ['n1'], 4: ['n6'], 5: ['p8']}, {2: ['p7'], 4: ['n1', 'n7'], 5: ['n6']}]
GTIPS = {}

def load(parse, first):
    def gt(key, *arts):
        assert len(arts) == len(TIPS_SLUGS), key
        parsed = [parse(key, first + n, a) for n, a in enumerate(arts)]
        if 'en' in GTIPS:
            for n, a in enumerate(parsed):
                want = ''.join(k for k, _ in GTIPS['en'][n]['els']); got = ''.join(k for k, _ in a)
                assert want == got, (key, n, want, got)
        res = []
        for a in parsed:
            d = dict(els=a)
            d['title'] = next(v for k, v in a if k == 'T'); d['desc'] = next(v for k, v in a if k == 'D'); d['answer'] = next(v for k, v in a if k == 'A')
            d['steps'] = [v for k, v in a if k == 'S']; d['faq'] = [v for k, v in a if k == 'Q']
            res.append(d)
        GTIPS[key] = res
    gt('en', *EN)
    here = os.path.dirname(os.path.abspath(__file__))
    for f in sorted(glob.glob(os.path.join(here, 'gtips_*.py'))):
        exec(compile(open(f, encoding='utf-8').read(), f, 'exec'), {'gt': gt})
    return GTIPS

EN = ['''
T: How to make WhatsApp text bigger on Android (and every other chat app)
D: WhatsApp messages too small to read? Change the font size inside WhatsApp, then make the whole app bigger with the Android text size or the free BigFont app, up to 500%. Steps, sizes and fixes.
A: To make WhatsApp text bigger, open WhatsApp, tap the three dots, then Settings, Chats, Font size and choose Large. This changes only the messages. To enlarge the chat list, names and menus too, raise the text size of the phone. When the largest Android size is still too small, the free BigFont app goes up to 500%.
H: Change the font size inside WhatsApp
P: WhatsApp has its own font size with three choices: Small, Medium and Large. It takes effect at once in all chats and nobody else sees the change.
L: Open WhatsApp and tap the three dots at the top right.
L: Tap Settings, then Chats.
L: Tap Font size and choose Large.
P: Large is only a little bigger than Medium. The list of chats, the names, the menus and the keyboard stay as they were, so for many people this step alone is not enough.
H: Make everything in WhatsApp bigger
P: WhatsApp follows the text size of the phone. When you raise it, the messages, the chat list, contact names and settings grow together. On most phones the slider is in Settings, under Display, then Font size or Display size and text. Android 14 and later goes up to 200%, older versions stop at about 130%.
P: Set the font size in WhatsApp back to Medium first. Both settings add up, and it is easier to find a comfortable size when you change only one of them.
H: Go beyond the Android maximum with BigFont
P: If you still hold the phone close to your face to read a message, the text is too small for you. BigFont sets the text size of the phone from 50% to 500%, free and without root.
S: Install BigFont :: Download it free from Google Play with the button on this page.
S: Open Custom size :: Move the slider and watch the sample chat. It shows how large your messages will be.
S: Tap Apply :: Allow BigFont to change system settings once. The new size appears in all apps.
S: Open a real chat :: Read a long message. If the size is not right, tap Undo in BigFont and try the next one.
H: Large chats, normal size everywhere else
P: Maybe you want large letters only for chatting. Open Per-app sizes in the Tools tab of BigFont, choose WhatsApp and give it its own size from 100% to 200%. BigFont switches when you open the chat and switches back when you leave. This works for Messenger, Telegram, Viber and your SMS app in the same way.
H: Other small things that make chatting easier
L: Ask family to send voice messages when your eyes are tired.
L: Tap the microphone on the keyboard and speak instead of typing.
L: Tap a photo to open it, then spread two fingers to zoom in.
L: Turn off the chat wallpaper or choose a plain one. Letters are easier to see on a calm background.
L: Pin the three most important chats so they stay at the top.
H: Frequently asked questions
Q: Why is my WhatsApp text suddenly small? :: Usually the text size of the phone was reset after an update or a restart, or someone changed the font size in WhatsApp. Check both. Keep my text size in BigFont puts your size back by itself.
Q: Do other people see my large text? :: No. The size changes only on your phone. Your contacts see your messages in their own size.
Q: Can I make only the message I am reading bigger? :: Not in WhatsApp itself. You can use the magnification gesture in the Android accessibility settings to enlarge a part of the screen for a moment.
Q: Some words are cut off at a large size. What can I do? :: Go one step smaller, or keep the phone at your size and give only that app a smaller one with Per-app sizes.
''', '''
T: How to make web pages bigger on an Android phone: Chrome and other browsers
D: Websites with tiny text? Learn how to zoom one page, set a larger size for all websites in Chrome on Android, use reading mode, and what to do when a page still will not grow.
A: In Chrome on Android, open a page, tap the three dots, then Zoom and move the slider. The text gets bigger and the lines still fit the screen. To make all websites bigger, open Settings, then Accessibility in Chrome and raise the default zoom. For large text in the other apps too, change the text size of the phone or use the free BigFont app, up to 500%.
H: Zoom one page or all pages in Chrome
P: Spreading two fingers makes a page larger, but then you have to push it left and right to read each line. The zoom in the Chrome menu is better for reading, because the text is laid out again to fit the width of the screen.
L: One website: tap the three dots, then Zoom, and move the slider. Chrome remembers the size for that site.
L: All websites: tap the three dots, then Settings, then Accessibility, and raise the default zoom.
L: If you do not see Zoom in the menu, turn on the option to show zoom on the same Accessibility page.
H: Other browsers
P: Samsung Internet, Firefox, Opera, Edge and most other browsers have a similar setting. Open the settings of the browser and look for Accessibility, Text size or Zoom. In Firefox, open Accessibility and turn off automatic font sizing. After that you can move the slider yourself.
H: When a page refuses to grow
P: Some websites block zooming, and some show text as a picture. These tricks usually help:
L: Turn on the option to force zoom in the Accessibility settings of the browser.
L: Use reading mode if the browser offers it. It hides menus and shows only the article in clear text.
L: Turn the phone sideways. The lines get longer and the letters often larger.
L: Use the Android magnification gesture for pictures, tables and maps.
H: Make the whole phone match
P: It is tiring when the website is large but the address bar, the messages and the settings stay small. Raise the text size of the phone first, then fine-tune the browser. Android stops at 200% on version 14 and later and at about 130% on older versions. BigFont goes from 50% to 500%.
S: Install BigFont :: Download it free from Google Play.
S: Choose a size :: Tap Apply next to a size on the list, or open Custom size.
S: Open your favourite website :: Read a few lines at your normal distance. If the page is now too large, lower the zoom in the browser.
S: Give the browser its own size :: If only websites need another size, set it in Per-app sizes in the Tools tab.
H: Let the phone read long articles to you
P: A long article is hard work at any size. Turn on Read screen in BigFont and a round button stays on top of your apps. Tap it and the phone reads the words on the screen aloud. Tap again to stop. It works in the browser, in news apps and in messages.
H: Frequently asked questions
Q: Why are some websites still small after I changed the text size of my phone? :: Some browsers and websites use their own size and ignore the setting of the phone. Raise the zoom in the browser as well.
Q: How do I go back to the normal size? :: Move the zoom slider in the browser back to 100%. In BigFont, tap Undo or choose 100% on the list.
Q: Does zooming use more mobile data? :: No. The page is already on your phone. Only the way it is shown changes.
Q: Is there a quick way for one small word? :: Yes. Spread two fingers on the page to look closer, then pinch them together to go back.
''', '''
T: How to make your Android phone read text aloud: messages, web pages and letters
D: Let your phone read to you. How to use Select to Speak on Android, choose the voice and speed, and read messages, web pages, letters and medicine boxes aloud with the free BigFont app.
A: Android can read the screen aloud with Select to Speak: open Settings, then Accessibility, then Select to Speak, and turn on its shortcut. The free BigFont app makes it simpler with one round button that reads any screen, and it also reads paper letters, bills and medicine boxes aloud with the camera.
H: Select to Speak, the built-in reader
P: Select to Speak reads only when you ask it to, so the phone works as usual the rest of the time. If you cannot find it, install or update Android Accessibility Suite from Google Play.
L: Open Settings, tap Accessibility, then Select to Speak, and turn on the shortcut.
L: Open a message or a web page and use the shortcut, for example the Accessibility button or a swipe up with two fingers.
L: Tap a paragraph to hear it, or tap Play to hear the whole screen.
L: To keep listening while you use another app, turn on Read in background in the settings of Select to Speak.
P: Do not confuse it with TalkBack. TalkBack is a full screen reader for blind people and changes how you tap and swipe. If you turn it on by mistake, the phone seems to behave strangely until you turn it off again.
H: Choose a voice and a speed you like
P: All reading apps use the voice of your phone. Open Settings, then Accessibility, then Text-to-speech output. There you can choose the language, install a better voice and make the speech slower. A slightly slower voice is much easier to follow, above all for names, numbers and addresses.
H: One round button instead of gestures
P: Gestures with two fingers are not easy for everyone. BigFont puts one round button on top of your apps. Tap it and the phone reads the screen aloud, tap it again and it stops. You can drag the button to any place where it does not disturb you.
S: Install BigFont :: Download it free from Google Play with the button on this page.
S: Open Read screen :: Tap the Tools tab at the bottom, then Read screen.
S: Turn on the round button :: Android asks for permission to use the Accessibility service. BigFont reads only when you tap, skips passwords and saves or sends nothing.
S: Try it on a message :: Open a chat and tap the button. Adjust the volume with the keys on the side of the phone.
H: Read letters, bills and medicine boxes aloud
P: Not everything you need to read is on the screen. Open Read papers in the Tools tab, take a picture of the page and BigFont shows the words in large text and reads them aloud. Good light and a flat page give the best result. Always compare the dose of a medicine with the box or ask your pharmacist.
H: When listening is better than reading
L: In the evening, when your eyes are tired.
L: In the kitchen or in the garden, when your hands are busy.
L: For long news articles and long messages from the family.
L: When your glasses are in another room.
L: When you learn a language and want to hear how a word sounds.
H: Frequently asked questions
Q: Does reading aloud need the internet? :: Usually not. Once the voice of your language is on the phone, it speaks without a connection. Read papers may download a small text module the first time.
Q: Which languages can the phone read? :: Read screen speaks every language that has a voice on your phone. Read papers recognizes printed text in Latin letters, Chinese, Japanese, Korean and Devanagari.
Q: Can other people hear it? :: Yes, the sound comes from the speaker. Use headphones for private messages.
Q: Why does the phone read with the wrong accent? :: The voice is set to another language. Change the language in Text-to-speech output in the Android settings.
''', '''
T: Phone text size changed by itself? How to get the normal size back
D: The letters on your phone are suddenly huge or tiny? Find out why the text size changed, reset it to normal in a minute, and keep your size after updates and restarts.
A: If the text on your phone is suddenly too big or too small, open Settings, then Display, then Font size or Display size and text, and move the slider back to the middle or tap Reset. If the whole screen looks zoomed in, turn off magnification in the Accessibility settings. To stop the size from changing again, the free BigFont app can put your size back after every restart.
H: Why the text size changes
P: A phone does not change the text size without a reason. These are the usual ones:
L: A system update or a restart reset the setting.
L: Someone moved the slider by accident, often a child playing with the phone.
L: Another app that changes the font size is installed.
L: A simple or easy mode was turned on or off. It uses its own text and icon size.
L: Magnification was started with a quick triple tap or a shortcut, so the whole screen is enlarged.
H: Reset the text size in Android
P: The names differ a little between brands, but the way is almost the same on Samsung, Xiaomi, OPPO, vivo, Motorola and Pixel phones.
L: Open Settings and tap Display. On some phones the item is under Accessibility.
L: Tap Font size, or Display size and text.
L: Move the font size slider to the default position. On many phones it is the second or third step.
L: Check the display size slider below it too. It changes the size of icons and buttons.
P: If the letters are so large that you cannot reach the slider, turn the phone sideways or use the search box at the top of Settings and type font.
H: Reset it with BigFont in three taps
P: BigFont shows the size you use now at the top of the first screen, so you see at once what is wrong. Choose 100% on the list for the normal look, or any other size from 50% to 500%.
S: Open BigFont :: Install it free from Google Play if you do not have it yet.
S: Find 100% on the list :: The sample line next to each size shows how large the letters will be.
S: Tap Apply :: The whole phone changes at once.
S: Tap Undo if you change your mind :: One tap brings back the size you had before.
H: Keep your size after a restart
P: Some phones lose the text size every time they restart. Open the settings of BigFont and turn on Keep my text size. When the phone starts again and the size is gone, BigFont sets it for you. There you can also add a button to Quick Settings that switches between normal and large text.
P: If you use two apps that change the font size, remove one of them. Otherwise each app undoes the work of the other.
H: When the whole screen is zoomed in
P: If you see only a part of the screen and have to push it around, the text size is not the problem. Magnification is on. Tap the screen three times quickly, or pinch two fingers together until everything fits again. Then open Settings, Accessibility, Magnification and turn off the shortcut.
H: Frequently asked questions
Q: What is the normal text size on a phone? :: The default is 100%. In the Android settings it is usually marked as Default. If you read it only with effort, 130% or 150% is a good first try.
Q: Will I lose anything if I reset the size? :: No. Photos, messages and apps stay as they are. Only the size of the letters changes.
Q: Why is only one app too large? :: That app has its own text size. Look in its settings first, for example under Chats or Appearance, or check Per-app sizes in BigFont.
Q: Why did only the icons get bigger? :: That is the display size, not the font size. Move the second slider on the same settings page back to the default.
''', '''
T: Dark mode or light mode: which one is better for your eyes?
D: Is dark mode really better for your eyes? What reading studies show, when dark mode helps, when light mode is easier to read, and how to set up both on an Android phone.
A: For most people light mode, dark letters on a light background, is easier to read, above all with small text and in daylight. Dark mode is more comfortable in a dark room, and some people with cataract or sensitivity to light read better with it. Neither damages healthy eyes. The size of the letters matters more than the colour, and with the free BigFont app you can make them up to 500% larger.
H: What the studies say
P: Researchers have compared both modes for decades. People with normal eyesight, young and old, usually read faster and make fewer mistakes with dark letters on a light background. A bright background makes the pupil smaller, and a small pupil gives a sharper picture. The smaller the text, the larger the advantage.
P: In the same studies people often did not notice the difference. That is why someone can like dark mode and still read a little slower with it. Eye tiredness was about the same in both modes.
H: Who may read better with which mode
L: Astigmatism: light letters on black often seem to glow or blur. Try light mode first.
L: Cataract or cloudy eyes: a bright background can dazzle. Many people find dark mode easier.
L: Sensitivity to light or migraine: dark mode with low brightness is often more comfortable.
L: Reading outdoors in the sun: light mode is clearly easier to see.
L: Normal eyesight: use light mode during the day and choose what you like in the evening.
P: These are only starting points. If your vision changes suddenly or gets cloudy, see an eye doctor.
H: Dark mode at night
P: In a dark room a white screen is far brighter than everything around it and dazzles. Dark mode helps here, but low brightness helps just as much. Pure white letters on pure black can be tiring too, so many apps use light grey on dark grey. Do not expect dark mode to help you fall asleep. Putting the phone away earlier works better.
H: Letter size matters more than colour
P: Small thin letters are hard to read in every colour. In dark mode they are even harder, because the bright strokes seem to spread. If you like dark mode, make the text one step larger and turn on bold text.
S: Install BigFont :: Download it free from Google Play.
S: Take the eye check :: Hold the phone at your normal distance and find the smallest line you can read comfortably.
S: Tap Apply :: The size from 50% to 500% works in all apps, in light mode and in dark mode.
S: Compare both modes :: Read the same message in light mode and in dark mode and keep the one that needs less effort.
H: Set it up on Android
L: Open Settings, then Display, and turn Dark theme on or off.
L: Many phones have a schedule there: light during the day, dark from sunset to sunrise.
L: Turn on adaptive brightness so the screen matches the room.
L: Turn on high contrast text in the Accessibility settings if grey letters are hard to see.
L: BigFont has its own choice in its settings: automatic, light or dark colours.
H: Frequently asked questions
Q: Does dark mode protect the eyes from damage? :: There is no good evidence for that. Screens do not damage healthy adult eyes. Dark mode is a question of comfort.
Q: Does dark mode save battery? :: Yes, on phones with an OLED screen, because black pixels are off. The saving is large at high brightness and small at low brightness. On LCD screens there is almost none.
Q: Which mode is best for older people? :: Studies show an advantage for light mode in older readers too. With cataract or strong glare, dark mode can be better. Let the person try both with large text.
Q: Is grey text on a white background a problem? :: Yes, low contrast is tiring. High contrast text in the Android settings makes such letters darker.
''']
