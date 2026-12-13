"""Website text-size feature: CSS scaling, header widget HTML, early head script."""
import re, html
_FONT_SIZE = re.compile(r'font-size:(\d+(?:\.\d+)?px|clamp\([^)]*\))')
_FONT_SHORT = re.compile(r'font:(\d+(?:\.\d+)?px)(/)')

def scale_css(css):
    """Multiply every font size by var(--fs) so only text grows (layout stays)."""
    css = _FONT_SIZE.sub(lambda m: f'font-size:calc({m.group(1)}*var(--fs,1))', css)
    css = _FONT_SHORT.sub(lambda m: f'font:calc({m.group(1)}*var(--fs,1)){m.group(2)}', css)
    return css + WIDGET_CSS

WIDGET_CSS = (
 'body{overflow-wrap:break-word}footer p,.facts dd{overflow-wrap:anywhere}.hero-in>*,.grid>*,.steps>*{min-width:0}'
 '.top details{border:0;background:none;padding:0;margin:0;border-radius:0}'
 '.tools{display:flex;align-items:center;gap:8px;margin-inline-start:auto}'
 '.fsmenu{position:relative;display:none}.js .fsmenu{display:block}'
 '.fsmenu summary{list-style:none;cursor:pointer;display:flex;align-items:center;gap:6px;padding:6px 14px;border:2px solid var(--green);border-radius:999px;background:#fff;font-size:15px;font-weight:700;min-height:40px}'
 '.fsmenu summary::-webkit-details-marker{display:none}'
 '.fsmenu .aa{font-weight:900;color:#137a2a;letter-spacing:-1px}.fsmenu .aa b{font-size:1.35em}'
 '.fspanel{position:absolute;inset-inline-end:0;top:calc(100% + 8px);background:#fff;border:1px solid var(--line);border-radius:16px;padding:14px;width:min(320px,92vw);box-shadow:0 12px 30px rgba(20,33,61,.15);display:grid;grid-template-columns:auto 1fr auto;gap:10px;align-items:center;z-index:6}'
 '.fspanel button{font:inherit;font-weight:900;min-width:48px;min-height:48px;border-radius:12px;border:1px solid var(--line);background:#e3f6e7;color:#137a2a;cursor:pointer;font-size:20px}'
 '.fspanel button:disabled{opacity:.4;cursor:default}'
 '.fspanel input[type=range]{width:100%;accent-color:var(--green);min-height:32px}'
 '.fspanel output{grid-column:1/-1;text-align:center;font-weight:800;font-size:18px}'
 '.fspanel .fsreset{grid-column:1/-1;font-size:16px;background:#fff;color:var(--navy)}'
 '.fsmenu summary:focus-visible,.fspanel :focus-visible{outline:3px solid #f5a623;outline-offset:2px}'
 '@media (max-width:640px){.top{-webkit-backdrop-filter:none;backdrop-filter:none;background:#fff8ec}.fspanel{position:fixed;left:10px;right:10px;bottom:10px;top:auto;width:auto;box-shadow:0 -8px 40px rgba(20,33,61,.3)}}'
 '@media (max-width:380px){.fsmenu .lbl{display:none}}'
)

FS_HEAD = ('<script>if(/\\.pages\\.dev$/.test(location.hostname))location.replace("https://bigfont.app"+location.pathname+location.search+location.hash)</script>\n'
           '<script>(function(d){d.classList.add("js");try{var v=parseFloat(localStorage.getItem("bf-fs"));'
           'if(v>=0.8&&v<=2)d.style.setProperty("--fs",String(Math.round(v*10)/10))}catch(e){}})(document.documentElement)</script>\n'
           '<script src="/fs.js" defer></script>\n')

def fs_widget(t):
    e = html.escape
    return (f'<details class="fsmenu"><summary aria-label="{e(t["label"])}" title="{e(t["label"])}">'
            f'<span class="aa" aria-hidden="true">A<b>A</b></span><span class="lbl">{e(t["label"])}</span></summary>'
            f'<div class="fspanel" role="group" aria-label="{e(t["label"])}">'
            f'<button type="button" data-fs="-1" aria-label="{e(t["smaller"])}" title="{e(t["smaller"])}">A−</button>'
            f'<input type="range" min="80" max="200" step="10" value="100" aria-label="{e(t["label"])}">'
            f'<button type="button" data-fs="1" aria-label="{e(t["larger"])}" title="{e(t["larger"])}">A+</button>'
            f'<output aria-live="polite">100%</output>'
            f'<button type="button" class="fsreset" data-fs="0">{e(t["reset"])}</button></div></details>')
