# How to Make Text Bigger on Android Than the Settings Allow: The Complete Guide

*By the developer of Biggy: Big Font & Magnifier · Updated December 2026*

![The same chat at Android's largest built-in size (left) and at a larger custom size (right)](https://bigfont.app/img/guide/en/hero.webp)

If you have turned the font size on your Android phone all the way up and the text is still too small, you are not alone. The largest size Android offers was designed as a sensible maximum for most people, not for someone with low vision, cataracts, presbyopia after 40, or simply tired eyes at the end of the day. This guide explains where Android's limit comes from, every built-in setting worth changing first, and how to go beyond the maximum safely, without rooting your phone.

## Why the biggest Android font is still too small for some people

Android stores text size as a single number called the *font scale*. A value of 1.0 is the default size, and the slider in Settings simply moves that number up or down. On many phones that slider stops at about 1.3 (130%). Phones running Android 14 or newer can usually go to 2.0 (200%), and some manufacturers add one or two extra steps of their own.

For many readers that is enough. For others it is not, for three reasons:

1. **The limit is fixed by the manufacturer, not by your eyes.** A person reading without glasses, or with macular degeneration, may need text three or four times bigger than the default.
2. **Apps shrink large text again.** Since Android 14, very large font scales are applied non-linearly: big headings grow less than small body text so layouts do not break. That helps designers but means the extra size you asked for is not always what you see.
3. **One size does not fit every app.** A messaging app with short lines is comfortable at a huge size. A browser or email app at the same size may show only three words per line.

## Step 1: Use every built-in setting first

Before installing anything, set up what Android already gives you. The menu names below differ slightly by brand, but every Android phone has these options.

![Display settings on a Samsung phone, with Font size and style highlighted](https://bigfont.app/img/guide/en/samsung-1.webp)

| Setting | What it does | Where to find it |
| --- | --- | --- |
| Font size | Makes text larger in apps that respect it (most do) | Settings > Display > Font size (Samsung: Display > Font size and style) |
| Display size / Screen zoom | Makes everything bigger: icons, buttons and text | Settings > Display > Display size (Samsung: Screen zoom) |
| Bold text | Thicker letters, easier to read in low contrast | Settings > Accessibility > Display size and text |
| High-contrast text | Adds an outline around text | Settings > Accessibility |
| Magnification | Triple-tap or a shortcut zooms any part of the screen | Settings > Accessibility > Magnification |
| Dark theme | Reduces glare; some people find it easier, some harder | Settings > Display > Dark theme |

**Font size versus display size.** These two are often confused. Font size changes only text. Display size changes the whole interface, so buttons and icons grow too and fewer items fit on the screen. A good starting point for most people is display size one step above default and font size at maximum. If you want to understand the difference in detail, see [font size vs display size on Android](https://bigfont.app/guides/font-size-vs-display-size-android/).

**Magnification is not the same as bigger text.** The magnifier zooms a part of the screen like a lens. It is excellent for a quick look at a small detail, but tiring for reading a whole conversation because you have to pan left and right.

## Step 2: Go beyond the maximum, safely

The font scale value itself can go much higher than the slider allows. Android does not show a larger option, but it accepts a larger number when an app with the right permission writes it. This is how text-size apps work, and it is the same setting the slider changes, so it is completely reversible.

There are two ways to do it.

### Option A: with a computer (free, technical)

If you are comfortable with developer tools, you can enable USB debugging and run:

```
adb shell settings put system font_scale 2.5
```

Replace 2.5 with the size you want. To reset, run the same command with 1.0. The downside is that you need a computer every time you want to change it, and setting a value that is far too large can make the Settings app hard to use, which is difficult to fix without the computer.

### Option B: with an app (no computer)

A text-size app asks Android for the *Modify system settings* permission, which is a single switch, and then sets the font scale for you with a normal slider. [Biggy: Big Font & Magnifier](https://bigfont.app/) is one such app (I am its developer). It lets you pick a size far above Android's own maximum, preview it before applying, and go back with one tap.

![Choosing a custom text size in Biggy](https://bigfont.app/img/guide/en/1.webp)

Whatever tool you use, follow three safety rules:

1. **Increase in steps.** Go from 130% to 160%, then 200%, and live with each for a day.
2. **Check the apps you use most.** Open your messaging app, phone dialer, banking app and browser. If a button disappears off the screen, step back one size.
3. **Know how to undo it.** Keep the app's reset button or the adb command at hand. A good app also falls back to the last working size automatically if something goes wrong.

For a full walkthrough with pictures for each phone brand, read [how to make text bigger than the Android maximum](https://bigfont.app/guides/bigger-text-than-android-maximum/).

## Step 3: Use a different text size for each app

The most common complaint after making text very large is that some apps become awkward. WhatsApp looks great at 200%, but the browser shows only a few words per line and the banking app cuts off its buttons.

Android has no built-in per-app font size. Two workarounds exist:

- **In-app settings.** Chrome (Settings > Accessibility > Text scaling), WhatsApp (Settings > Chats > Font size), Gmail and many e-book readers have their own zoom. Use them to fine-tune a single app.
- **Automatic switching.** An app with the Accessibility Service permission can detect which app is open and change the font scale when you switch. In Biggy this is the optional *per-app text size*: for example Messages at 300%, WhatsApp at 200%, the browser at 120%.

![Per-app text sizes: Messages 300%, WhatsApp 200%, Email 160%, Browser 120%](https://bigfont.app/img/guide/en/3.webp)

A word about the Accessibility permission: it is powerful, so only grant it to apps you trust, and check the Play Store privacy section. A text-size app needs it only to know *which* app is in front, never to read what you see or type. More detail in [a different font size for each app on Android](https://bigfont.app/guides/different-font-size-for-each-app-android/).

## Step 4: When text on paper is the problem, use the camera

Bigger screen text does not help with a medicine label, a restaurant menu or a utility bill. For that, your phone camera can act as a magnifier:

- **Built in:** many Samsung and Pixel phones include a *Magnifier* app or a camera zoom shortcut in Accessibility settings. Google Lens can also read text aloud.
- **Dedicated magnifier apps** add a steady freeze-frame, a light toggle, high-contrast filters and text-to-speech. Biggy includes one that can read printed text aloud.

## Comparison: five ways to make Android easier to read

| Method | Size range | Works in every app | Needs a computer | Easy to undo |
| --- | --- | --- | --- | --- |
| Built-in font size | Up to 130–200% | Most apps | No | Yes |
| Display size / screen zoom | A few steps | Yes | No | Yes |
| Magnification gesture | Very high, part of the screen | Yes | No | Yes |
| adb font_scale | Any value | Most apps | Yes | Only with the computer |
| Text-size app (e.g. Biggy) | Far above the maximum, per app | Most apps | No | Yes, one tap |

## Frequently asked questions

**Does making text bigger damage my phone or void the warranty?**
No. The font scale is a normal system setting, the same one the Settings slider changes. Nothing is installed at system level and no root is needed.

**Why do some apps not get bigger?**
A few apps, often games and some banking apps, use fixed text sizes and ignore the system font scale. For those, use the magnification gesture or the app's own zoom.

**What is the best font size for seniors?**
There is no single answer, because it depends on eyesight, screen size and reading distance. A quick way to find it is to read lines of decreasing size and choose the smallest you can read comfortably without squinting. Biggy has a 30-second eye test that does exactly this and suggests a size.

**Will my settings survive a phone restart or system update?**
Yes. The font scale is saved by Android. After a major system update it is worth checking once, because some manufacturers reset accessibility settings.

## Summary

Start with Android's own font size, display size and bold text. If the largest size is still too small, raise the font scale beyond the slider, either with adb or with a text-size app, in small steps and with a reset at hand. Use a separate size for apps that do not cope with huge text, and the camera for anything printed on paper.

If you want all of this in one place, [Biggy: Big Font & Magnifier](https://bigfont.app/) is free on [Google Play](https://play.google.com/store/apps/details?id=com.hdpsolutions.bigfont) and has a short [video tutorial](https://youtu.be/ktGEbeFkSC8). More step-by-step guides in 74 languages are at [bigfont.app](https://bigfont.app/).
