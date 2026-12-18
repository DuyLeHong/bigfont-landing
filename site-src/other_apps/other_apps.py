"""Add a "More apps" carousel (id="more-apps") to every built HTML page of one of the developer's sites.

Same section as on capturescreenrecorder.com: one card per other app, text in the page's language, each card
linking that app's own site in the matching language. Data: other_apps.json next to this file (built from the
Capture Screen site's content/apps/*.json). The page language comes from <html lang>; the section goes just
before the page's last <footer>, or before </body>. Pages that already have it are left alone.

Run after the build:  python3 other_apps.py <output folder> <this site's app id>
App ids: bg bigfont pip textart ipic chigon love waktu onze russdict ru fr ja ko cs
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = json.load(open(os.path.join(HERE, "other_apps.json"), encoding="utf-8"))
LANG_RE = re.compile(r'<html[^>]*?\slang="([^"]+)"', re.I)


def lang_key(lang):
    l = (lang or "en").strip().lower()
    l = DATA["alias"].get(l, l)
    if l in DATA["langs"]:
        return l
    p = l.split("-")[0]
    p = DATA["alias"].get(p, p)
    return p if p in DATA["langs"] else "en"


def block(lang, site_app):
    L = DATA["langs"][lang_key(lang)]
    cards = "".join(L["c"][a] for a in DATA["order"] if a != site_app)
    return DATA["pre"] + L["h"] + DATA["mid"] + cards + DATA["post"]


def patch(html, site_app):
    """Returns the page with the section added, or None when the page is left as it is."""
    if 'id="more-apps"' in html:
        return None
    m = LANG_RE.search(html)
    i = html.rfind("<footer")
    if i < 0:
        i = html.rfind("</body>")
    if i < 0:
        return None
    return html[:i] + block(m.group(1) if m else "en", site_app) + "\n" + html[i:]


def run(out, site_app):
    n = 0
    for root, _, files in os.walk(out):
        for f in files:
            if f.endswith(".html"):
                p = os.path.join(root, f)
                s = open(p, encoding="utf-8").read()
                t = patch(s, site_app)
                if t is not None:
                    open(p, "w", encoding="utf-8").write(t)
                    n += 1
    print(f"other_apps: {n} pages")


if __name__ == "__main__":
    run(sys.argv[1], sys.argv[2])
