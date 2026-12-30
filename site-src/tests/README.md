# Tests for the website text-size control

Build the site, serve it, then run (from site-src/):

    python3 -I build.py https://bigfont.app/ /tmp/site
    SITE=/tmp/site python3 -I tests/test_fs_build.py      # unit: translations (74 langs), CSS scaling, every page has the widget
    node --test tests/fs.test.js                          # unit: fs.js logic (limits, steps, storage)
    (cd /tmp/site && python3 -m http.server 8765 --bind 127.0.0.1) &
    npx playwright test -c tests/playwright.config.js     # UI: desktop + mobile, A+/A-, slider, memory across pages, RTL, keyboard, 200% on 360px

# Localisation tests

    SITE=/tmp/site python3 -I tests/test_l10n.py   # trademark line, number/percent/digit formats, a picture in every guide, no English screenshots, RTL, per-language 404

# Pages kept out of Google

    SITE=/tmp/site python3 -I tests/test_noindex.py   # googlebot noindex only on the articles of the languages in postbuild_noindex.py, sitemap + hreflang without them
