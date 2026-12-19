# Phone screenshots for the guide articles

Drawn, not captured: realistic Android screens (phone frame, status bar, each brand's Settings look, a tap ring on the item to press)
and the Big Font app screen. Output goes to /mnt/project-files/seo-site/phone-shots/<lang>/<name>.webp and the build copies it
to /img/guide/<lang>/ (env PHONE_SHOTS overrides the folder).

    mkdir /tmp/phgen && cd /tmp/phgen && npm i playwright @fontsource/roboto @fontsource/noto-sans
    python3 -I <repo>/site-src/phone_shots/shots_brand.py > brand.json
    APPICON=/mnt/project-files/seo-site/assets/icon-play-512.png node <repo>/site-src/phone_shots/gen.js brand.json out
    python3 -I <repo>/site-src/phone_shots/webp.py out /mnt/project-files/seo-site/phone-shots/en

Themes in gen.js: oneui (Samsung), hyperos (Xiaomi), coloros (OPPO/realme), originos (vivo), pixel, app (Big Font).
Screen types: list, font, zoom, app, chat; {compose} puts two finished pictures side by side with Before/After pills.
Brand guides place pictures with `I: <name> :: <caption>` lines in guides_brand.py.
