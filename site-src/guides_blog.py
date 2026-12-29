# -*- coding: utf-8 -*-
# Blog articles (19/12/2026): 5 long reads with a real photo on top. Same line format as guides_long.py:
#  T: title   D: meta description   A: direct answer (lead)
#  H: section heading   P: paragraph   L: bullet   S: step title :: step text   Q: question :: answer
# Translations live in gblog_<lang>.py, call gb('<lang>', art1..art5) and must keep the English sequence of prefixes.
# The articles are appended to GL[lang] (after the 3 long guides) by guides_long.py, so a language without a gblog file
# simply has no blog pages yet.
import glob, os
BLOG_SLUGS = ['why-phone-text-is-harder-to-read-after-40', 'phone-eye-strain-20-20-20-rule', 'read-phone-screen-in-sunlight',
              'android-accessibility-settings-for-low-vision', 'best-font-size-for-reading-on-phone']
BLOG_ICONS = ['👓', '⏱', '☀', '♿', '🔠']
BLOG_PUB = '2026-12-19'
# Real photos from Unsplash (free to use under the Unsplash License). File in seo-site/assets/blog/<slug>.jpg,
# (photographer, photo page). Shown with a credit under the picture.
BLOG_PHOTOS = [
    ('Vitaly Gariev', 'https://unsplash.com/photos/elderly-man-using-a-smartphone-on-a-couch-4M7HLn1r6ss'),
    ('Maxim Tolchinskiy', 'https://unsplash.com/photos/a-woman-looking-at-her-cell-phone-in-the-dark-zUM7SslDj14'),
    ('Julio Lopez', 'https://unsplash.com/photos/a-woman-standing-in-a-park-looking-at-her-cell-phone-eSFwqJFQYq4'),
    ('Vitaly Gariev', 'https://unsplash.com/photos/elderly-couple-looking-at-a-smartphone-together-on-couch-p4NlV4YvUeI'),
    ('Vitaly Gariev', 'https://unsplash.com/photos/a-woman-wearing-glasses-looking-at-her-cell-phone-Vb0zlBfE77U'),
]
GBLOG = {}

def load(parse):
    def gb(key, *arts):
        assert len(arts) == len(BLOG_SLUGS), key
        parsed = [parse(key, 3 + n, a) for n, a in enumerate(arts)]
        if 'en' in GBLOG:
            for n, a in enumerate(parsed):
                want = ''.join(k for k, _ in GBLOG['en'][n]['els']); got = ''.join(k for k, _ in a)
                assert want == got, (key, n, want, got)
        res = []
        for a in parsed:
            d = dict(els=a)
            d['title'] = next(v for k, v in a if k == 'T'); d['desc'] = next(v for k, v in a if k == 'D'); d['answer'] = next(v for k, v in a if k == 'A')
            d['steps'] = [v for k, v in a if k == 'S']; d['faq'] = [v for k, v in a if k == 'Q']
            res.append(d)
        GBLOG[key] = res
    gb('en', *EN)
    here = os.path.dirname(os.path.abspath(__file__))
    for f in sorted(glob.glob(os.path.join(here, 'gblog_*.py'))):
        exec(compile(open(f, encoding='utf-8').read(), f, 'exec'), {'gb': gb})
    if 'zh-TW' in GBLOG and 'zh-HK' not in GBLOG: GBLOG['zh-HK'] = GBLOG['zh-TW']
    return GBLOG

EN = ['''
T: Why phone text gets harder to read after 40, and what to do about it
D: Small text on your phone suddenly looks blurry in your forties? That is presbyopia, a normal change of the eye. Here is why it happens, how to tell, and how to set up an Android phone so you can read comfortably again.
A: From about the age of 40 the lens inside the eye slowly loses its flexibility, so focusing on near things such as a phone screen gets harder. This is called presbyopia and it happens to almost everyone. Reading glasses correct it, and a larger, bolder font on your phone removes most of the daily effort. If the largest Android font size is still too small, the free BigFont app raises it up to 1000%.
H: What changes in your eyes after 40
P: To focus on something close, a small muscle inside the eye bends the lens into a rounder shape. In a young eye the lens is soft and this happens instantly. With age the lens becomes stiffer, so it can no longer bend enough, and the nearest point you can see clearly moves further away. Eye doctors call this presbyopia. It is not a disease, and it is not caused by using a phone.
P: Most people first notice it between 40 and 45. It keeps progressing slowly until about 65 and then settles. People who have had perfect eyesight all their life are often the most surprised, because they have never needed glasses before.
H: Signs that it is happening to you
L: You hold the phone further away to make the letters sharp.
L: Small text is harder in dim light, for example in a restaurant or in bed.
L: Your eyes feel tired or you get a headache after reading for a while.
L: You take off your distance glasses to read a message.
L: You need a moment to refocus when you look up from the phone.
H: Why a phone is harder than a book
P: Phone text is often smaller than print, and many apps use thin grey letters on a white background. We also hold a phone closer than a book, usually 30 to 40 centimetres from the eyes, which is exactly the distance where presbyopia shows first. Add a bright screen in a dark room and the eyes have to work at their limit.
H: See an eye doctor first
P: An eye test is the right first step. Reading glasses, bifocal or progressive lenses and contact lenses all correct presbyopia, and the examination also checks the health of your eyes. Have your eyes tested every one to two years after 40, and sooner if your vision changes suddenly, becomes cloudy or distorted, or if one eye sees much worse than the other. Those are not normal signs of presbyopia.
H: Set up your phone so reading is easy
P: Glasses are not always on your nose, and even with them, small text is tiring. A few settings make a big difference, and they take two minutes.
L: Raise the font size in Settings under Display. This helps the most.
L: Turn on bold text and high contrast text so letters are thicker and darker.
L: Increase the display size if buttons and keys are hard to hit.
L: Use enough light around you and avoid a bright screen in a dark room.
L: Hold the phone a little further away and blink often.
H: When the largest font size is not enough
P: The font size slider in Android stops at 200% on Android 14 and later and at about 130% on older versions. For many people over 50 that is still too small, especially without glasses. BigFont is a free Android app that sets the font size anywhere from 100% to 1000% in all apps, with no root.
S: Install BigFont :: Download it free from Google Play and open it.
S: Take the 30-second eye test :: Read the sample lines at arm's length and the app suggests a size that suits your eyes.
S: Check the preview :: See how messages and menus will look before you change anything.
S: Tap Apply :: Allow the app to change system settings once. The new size appears in all apps right away.
P: You can also give each app its own size, for example very large text for chat and a normal size for maps, and use the built-in camera magnifier for menus and medicine labels when your glasses are in another room.
H: Frequently asked questions
Q: At what age does presbyopia start? :: Usually between 40 and 45. It progresses slowly until about 65.
Q: Does using a phone cause presbyopia? :: No. It is a natural stiffening of the lens with age. Long screen time can make your eyes tired, but it does not cause presbyopia.
Q: Will a bigger font make my eyes weaker? :: No. A larger font only reduces the effort of reading. It does not change your eyes.
Q: What font size is good for people over 50? :: It depends on your eyesight and screen. Many people are comfortable between 130% and 200%. Take the eye test in BigFont and go one step bigger if reading still takes effort.
''',
'''
T: Tired eyes from your phone? The 20-20-20 rule and 8 settings that help
D: Dry, burning or tired eyes after a long time on the phone are signs of digital eye strain. Learn the 20-20-20 rule, the habits that protect your eyes and the Android settings that make reading less tiring.
A: Digital eye strain is the tiredness, dryness and blurred vision that come from looking at a screen for a long time. The simplest remedy is the 20-20-20 rule: every 20 minutes, look at something 20 feet (about 6 metres) away for 20 seconds. Blinking more, holding the phone further away and making the text bigger reduce the strain further. If the largest font on your Android phone is still small, the free BigFont app raises it up to 1000%.
H: What digital eye strain is
P: When you read on a phone, your eyes hold a close focus for a long time and you blink much less than usual, often about half as often. The surface of the eye dries out and the focusing muscles get tired. Doctors call the result digital eye strain or computer vision syndrome.
P: It is uncomfortable, but for most people it is temporary and goes away with rest. If the symptoms stay after you rest your eyes, see an eye doctor, because dry eye, an old glasses prescription or another condition may be the real cause.
H: Common symptoms
L: Dry, burning or itchy eyes.
L: Blurred vision that clears when you blink or look away.
L: Headache around the forehead or behind the eyes.
L: Trouble refocusing from near to far.
L: A stiff neck and shoulders from bending over the phone.
H: The 20-20-20 rule
P: The rule is easy to remember. Every 20 minutes, look away from the screen at something at least 20 feet, or about 6 metres, away and keep looking for 20 seconds. Distance vision relaxes the focusing muscle, and the pause gives you time to blink properly. Looking out of a window works well. A timer or the screen time reminders on your phone help until it becomes a habit.
H: Habits that protect your eyes
L: Blink fully and often, especially while reading long texts.
L: Hold the phone 35 to 40 centimetres away, not right in front of your face.
L: Keep the screen about as bright as the room. A bright screen in a dark room is the hardest for the eyes.
L: Avoid reading in a moving car or in direct glare from a window or lamp.
L: Take a longer break every hour and move your neck and shoulders.
H: 8 Android settings that reduce strain
P: Small text is one of the main reasons for eye strain, because it makes you bring the phone closer and squint. These settings are in the Settings app under Display or Accessibility.
L: Font size: raise it until you can read at arm's length without effort.
L: Bold text: thicker letters are easier to see.
L: High contrast text: removes pale grey writing.
L: Display size: makes buttons and keys bigger.
L: Adaptive brightness: matches the screen to the light around you.
L: Dark theme: less glare in the evening.
L: Night light or eye comfort: warmer colours after sunset.
L: Extra dim: lowers the brightness below the normal minimum for reading in bed.
H: Make the text as big as you need with BigFont
P: If you still lean towards the screen at the largest font size, the text is too small for you. BigFont sets the Android font size from 100% to 1000% in all apps, free and without root, so you can read with the phone at a relaxed distance.
S: Install BigFont :: Get it free from Google Play.
S: Find your size :: Take the 30-second eye test or pick a size from the list.
S: Apply :: Allow the change of system settings once and tap Apply.
S: Fine-tune each app :: Give reading apps a larger size and keep maps or banking apps smaller.
H: Frequently asked questions
Q: What is the 20-20-20 rule? :: Every 20 minutes, look at something 20 feet (about 6 metres) away for 20 seconds to relax your eyes.
Q: Does phone use damage the eyes permanently? :: For adults, eye strain from screens is usually temporary and passes with rest. If symptoms continue, have your eyes examined.
Q: Does dark mode reduce eye strain? :: It reduces glare in dim rooms and many people find it more comfortable. In bright light, dark text on a light background is often easier to read.
Q: Do bigger fonts help with eye strain? :: Yes. Larger text lets you hold the phone further away and read without squinting, which reduces the effort for your eyes.
''',
'''
T: How to read your phone screen in bright sunlight
D: Can't see your phone outdoors? Here are the settings and simple tricks that make an Android screen readable in direct sunlight: brightness, contrast, light theme, bigger and bolder text, and more.
A: To read a phone in bright sunlight, raise the brightness to the maximum or keep adaptive brightness on, switch to the light theme, turn on bold and high contrast text and make the font bigger. Then turn the screen away from the sun, find shade and clean the glass. Large, thick letters stay readable even when the screen looks washed out, and the free BigFont app enlarges Android text up to 1000%.
H: Why the screen fades in the sun
P: A phone screen makes its own light, and outdoors it has to compete with the sun. Direct sunlight is many times brighter than any phone display, and the glass also reflects the sky like a mirror. Both effects lower the contrast between the letters and the background, so thin, small text is the first thing to disappear.
H: Quick fixes that work everywhere
L: Turn your back to the sun or step into the shade, even the shade of your own body.
L: Tilt the phone until the reflection of the sky moves off the screen.
L: Wipe the screen. Fingerprints scatter the light and make the glare worse.
L: Take off polarised sunglasses if the screen looks dark or rainbow coloured, or rotate the phone.
L: A matte screen protector reduces reflections if you work outdoors a lot.
H: Settings to change
P: These options are in Settings under Display and Accessibility. The names differ a little between brands.
L: Brightness: drag the slider to the maximum, or keep Adaptive brightness on. Many phones only reach their highest outdoor brightness in automatic mode.
L: Extra brightness: Samsung and some other brands have a separate switch for it.
L: Light theme: dark text on a white background is easier to read in the sun than dark theme.
L: High contrast text and bold text: letters get darker and thicker.
L: Font size: bigger letters survive glare much better than small ones.
L: Screen timeout: a longer timeout stops the screen from dimming while you read.
H: Why big, bold text matters most outdoors
P: Glare takes away contrast, and the eye needs more contrast to recognise small details. That is why you can still read a headline in the sun but not the small print below it. Making the text larger and bolder is the one change that works on every phone, including older models with a weaker display.
P: Android stops at 200% font size on version 14 and later and at about 130% on older versions. BigFont goes up to 1000% in all apps, so you can prepare a large outdoor size and return to your normal size at home.
S: Install BigFont :: Download it free from Google Play.
S: Pick an outdoor size :: Try 150% to 200% first and check the preview.
S: Tap Apply :: Allow the app to change system settings once. The text grows in all apps.
S: Add the tile or widget :: Put the BigFont Quick Settings tile or widget within reach so you can switch size with one tap when you go outside.
H: Mind the heat and the battery
P: Full brightness uses much more battery, and a phone lying in the sun heats up quickly. When it gets too hot it lowers the brightness by itself to protect the screen and the battery. Keep the phone in the shade, lower the brightness again indoors and do not leave it on a car dashboard.
H: Frequently asked questions
Q: Why can't I see my phone screen in sunlight? :: Sunlight is far brighter than the display and the glass reflects it, so the contrast of the picture drops and small text fades.
Q: Is light or dark mode better in the sun? :: Light mode. Dark letters on a bright background keep more contrast outdoors.
Q: Why does my screen get dimmer in the sun? :: The phone is probably hot. It reduces brightness to cool down. Move it into the shade for a few minutes.
Q: Does a bigger font help outdoors? :: Yes. Large, bold letters remain readable with much less contrast than small ones.
''',
'''
T: Low vision and Android: 10 accessibility settings that make a phone usable again
D: A practical guide to Android for people with low vision, cataract, macular degeneration or glaucoma, and for their families: large text, magnification, contrast, colour options, read-aloud and voice control.
A: Android has strong tools for low vision: large and bold text, high contrast, magnification, colour correction, Select to Speak, the TalkBack screen reader and voice control with Google Assistant. Start with text size and contrast, then add magnification and read-aloud. When the built-in maximum font is too small, the free BigFont app raises it up to 1000% and adds a camera magnifier that reads printed text aloud.
H: What low vision means
P: Low vision is reduced eyesight that glasses, contact lenses or surgery cannot fully correct. Common causes are age-related macular degeneration, cataract, glaucoma and diabetic eye disease. Some people lose sharpness, others lose the centre or the edge of their view, and many are troubled by glare and weak contrast. That is why no single setting fits everyone, and it is worth trying each option below.
H: 1. Font size
P: In Settings under Display, raise the font size to the maximum. This enlarges text in messages, contacts, email and most apps. The limit is 200% on Android 14 and later and about 130% on older versions.
H: 2. Bold text and high contrast text
P: Thicker, darker letters help when contrast sensitivity is reduced, which is typical for cataract and macular degeneration. Both switches are in the Display or Accessibility menu.
H: 3. Display size
P: Display size enlarges icons, buttons and the keyboard along with the text, which makes the phone easier to operate when aiming is difficult.
H: 4. Magnification
P: Turn on Magnification in the Accessibility menu. A shortcut button or a triple tap zooms into the screen like a magnifying glass. You can magnify the whole screen or only a movable window, and recent Android versions can follow the text while you type.
H: 5. Dark theme and colour inversion
P: Many people with glare problems read more comfortably with light letters on a black background. Dark theme does this in apps that support it, and Colour inversion forces it everywhere.
H: 6. Colour correction
P: If you confuse certain colours, Colour correction shifts them so they are easier to tell apart. A greyscale mode is also available.
H: 7. Select to Speak
P: With Select to Speak you tap a text, or drag a frame around part of the screen, and the phone reads it aloud. It is ideal when you can still see the screen but long texts are tiring.
H: 8. TalkBack
P: TalkBack is the full screen reader of Android. It speaks everything under your finger and is controlled with gestures. It takes practice, and it gives people with very little sight complete access to the phone.
H: 9. Voice control
P: Google Assistant can call, send messages, set alarms and open apps by voice. Voice typing, the microphone key on the keyboard, replaces most typing.
H: 10. A simpler home screen
P: Remove the apps you do not use, keep one page of large icons and put the most important contacts on the home screen. Less clutter means less searching.
H: Go beyond the limits with BigFont
P: For many people with low vision the largest Android font is still far too small. BigFont sets it anywhere from 100% to 1000% in all apps, free and without root. Its magnifier uses the camera to enlarge letters, labels and bills up to 10x with a flashlight, a freeze button and high contrast, and it can read the printed text aloud.
S: Install BigFont :: Download it free from Google Play. A family member can also set it up for you.
S: Choose a size :: Take the 30-second eye test or pick a size on the list, then check the preview.
S: Tap Apply :: Allow the change of system settings once. All apps use the new size.
S: Open the magnifier :: Point the camera at printed text, zoom, freeze the picture or let the app read it aloud.
H: Tips for family members
L: Change one thing at a time and let the person use it for a day.
L: Write down what you changed, so it can be undone.
L: Add the accessibility shortcut so magnification is always one tap away.
L: Ask the eye doctor about low vision services. They also give advice on devices and lighting.
H: Frequently asked questions
Q: What is the best phone setting for low vision? :: Start with the largest font size, bold text and high contrast. Then add magnification and Select to Speak.
Q: Can a phone read text aloud for me? :: Yes. Select to Speak reads what you tap, TalkBack reads everything, and the BigFont magnifier reads printed text through the camera.
Q: Is there a font size bigger than the Android maximum? :: Yes. BigFont raises the system font size up to 1000% in all apps.
Q: Does this work on Samsung and Xiaomi phones? :: Yes. All Android brands have these options. The menu names differ slightly, so search for the name in Settings.
''',
'''
T: What is the best font size for reading on a phone?
D: How big should the text on your phone be? A simple test, recommended sizes by age and eyesight, and how to set the right font size on Android, even above the built-in maximum.
A: The best font size is the smallest one you can read easily with the phone at a relaxed distance of 35 to 40 centimetres, without squinting and without bringing the phone closer. For most adults under 40 that is the default or one step above. Many people over 45 are comfortable at 130% to 200%, and people with low vision may need 300% or more. Android stops at 200%, and the free BigFont app goes up to 1000%.
H: There is no single best size
P: Comfortable text depends on three things: your eyesight, the distance to the screen and the screen itself. A size that is perfect on a large phone held close is too small on a compact phone held at arm's length. Age matters most, because the eye focuses less easily at close range after 40 and needs more contrast and more light.
H: A simple test you can do now
L: Hold the phone where your arm is relaxed, about 35 to 40 centimetres from your eyes.
L: Open a long message or article and read for one minute.
L: If you squint, lean forward or bring the phone closer, the text is too small.
L: Raise the font size one step and repeat until reading feels effortless.
L: Test again in the evening, when eyes are tired and the light is weaker.
H: Recommended starting points
P: Use these values as a start and adjust with the test above. Percentages refer to the Android font size, where 100% is the default.
L: Under 40 with good eyesight: 100% to 115%.
L: 40 to 55, first signs of presbyopia: 115% to 150%.
L: 55 to 70: 130% to 200%.
L: Over 70, or reading without glasses: 150% to 300%.
L: Low vision: 300% and more, combined with bold text and high contrast.
H: Bigger is not always better
P: Very large text has a price. Fewer words fit on a line, so you scroll more, and some apps cut off labels or hide buttons. The aim is easy reading, not the largest number. If one app breaks at your preferred size, give that app a smaller size and keep the large one everywhere else.
H: Size is only part of legibility
L: Weight: bold text is easier to read than thin text at the same size.
L: Contrast: black on white or white on black beats grey on grey.
L: Light: match the screen brightness to the room.
L: Distance: a phone held too close tires the eyes even when the text is large.
H: How to change the font size on Android
P: Open Settings, go to Display and choose Font size, or Font size and style on Samsung phones. Move the slider and watch the sample text. The built-in range ends at 200% on Android 14 and later and at about 130% on older versions.
H: When you need more than the maximum
P: BigFont is a free Android app that sets the system font size from 100% to 1000% in all apps, without root. It suggests a size with a 30-second eye test and shows a preview before you apply.
S: Install BigFont :: Download it free from Google Play.
S: Take the eye test :: Hold the phone at your normal reading distance and choose the smallest line you read easily.
S: Preview and apply :: Check the preview, tap Apply and allow the change of system settings once.
S: Set per-app sizes :: Use a larger size for chat and reading apps and a smaller one for maps and banking.
H: Frequently asked questions
Q: What is the default font size on Android? :: The default is 100%. The slider in Settings goes up to 200% on Android 14 and later and to about 130% on older versions.
Q: What font size is best for seniors? :: Many seniors read comfortably between 130% and 200%, and some need more. Use the one-minute test or the eye test in BigFont to find your own size.
Q: Is a large font bad for the eyes? :: No. Larger text reduces effort. It does not weaken the eyes.
Q: Can I use different sizes in different apps? :: Android has one size for the whole phone. With the per-app text size in BigFont each app can have its own.
''']
