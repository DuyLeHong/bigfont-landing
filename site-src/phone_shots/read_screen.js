// Renames the app inside the real "Read screen" screenshots (news_shots/5.50/<lang>/5-readscreen.webp): redraws the two texts
// below the switch with the words of the current app version. Line height and position are fitted to the original picture.
// cd <dir with npm i @fontsource/roboto @fontsource/noto-...>; node read_screen.js read_screen.json <png dir of originals> <out dir> <old name> [langs]
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const [spec, src, out, OLD, only] = process.argv.slice(2);
const T = JSON.parse(fs.readFileSync(spec)), FS = path.resolve('node_modules/@fontsource');
const F = { ar: 'noto-naskh-arabic', fa: 'noto-naskh-arabic', ur: 'noto-naskh-arabic', he: 'noto-sans-hebrew', hi: 'noto-sans-devanagari', mr: 'noto-sans-devanagari', ne: 'noto-sans-devanagari',
  bn: 'noto-sans-bengali', gu: 'noto-sans-gujarati', pa: 'noto-sans-gurmukhi', ta: 'noto-sans-tamil', te: 'noto-sans-telugu', kn: 'noto-sans-kannada', ml: 'noto-sans-malayalam', si: 'noto-sans-sinhala',
  th: 'noto-sans-thai', lo: 'noto-sans-lao', km: 'noto-sans-khmer', my: 'noto-sans-myanmar', am: 'noto-sans-ethiopic', hy: 'noto-sans-armenian', ka: 'noto-sans-georgian',
  ja: 'noto-sans-jp', ko: 'noto-sans-kr', 'zh-TW': 'noto-sans-tc', 'zh-HK': 'noto-sans-hk', 'zh-CN': 'noto-sans-sc' };
const NAME = f => f.split('-').map(w => ({ jp: 'JP', kr: 'KR', tc: 'TC', hk: 'HK', sc: 'SC' }[w] || w[0].toUpperCase() + w.slice(1))).join(' ');
// text width tweaks (px) where the web font wraps one word differently from the phone
const TW = { az: [-7, -7], fr: [-7, 0], nl: [-7, 0], lt: [0, -7], eu: [0, 14], mn: [7, 0] };
const RTL = ['ar', 'fa', 'he', 'ur'];
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(), pg = await b.newPage({ viewport: { width: 720, height: 1558 } });
  for (const l of only ? only.split(',') : Object.keys(T)) {
    const f = F[l], W = TW[l] || [], css = ['roboto', 'noto-sans', ...(f ? [f] : [])].map(x => `<link rel="stylesheet" href="file://${FS}/${x}/400.css">`).join('');
    const html = `<!DOCTYPE html><html lang="${l}" dir="${RTL.includes(l) ? 'rtl' : 'ltr'}"><meta charset="utf-8">${css}<style>*{box-sizing:border-box;margin:0}body{width:720px;height:1558px;position:relative;overflow:hidden;background:#fff}
      img{position:absolute;left:0;top:0}#bg{position:absolute;left:0;top:354px;width:720px;height:1204px}#card{position:absolute;left:25px;width:670px;top:364px;background:#fff;border:2px solid #8593a8;border-radius:36px}
      p{position:absolute;font-family:Roboto${f ? `,"${NAME(f)}"` : ''},"Noto Sans";white-space:normal;overflow-wrap:break-word}#a{left:53px;width:${614 + (W[0] || 0)}px;font-size:33.28px;color:#14181f}#c{left:31.5px;width:${657 + (W[1] || 0)}px;font-size:29.78px;color:#3f4856}</style>
      <img src="data:image/png;base64,${fs.readFileSync(path.join(src, l + ".png")).toString("base64")}"><div id="bg"></div><div id="card"></div><p id="a"></p><p id="c"></p>`;
    const tmp = path.resolve(out, l + '.html'); fs.writeFileSync(tmp, html);
    await pg.goto('file://' + tmp); await pg.evaluate(() => document.fonts.ready);
    const r = await pg.evaluate(async ([t, OLD]) => {
      const $ = i => document.getElementById(i), im = document.querySelector('img'); await im.decode();
      const cv = document.createElement('canvas'); cv.width = 720; cv.height = 1558; const x = cv.getContext('2d', { willReadFrequently: true }); x.drawImage(im, 0, 0);
      const D = x.getImageData(0, 0, 720, 1558).data, lum = (X, Y) => { const i = (Y * 720 + X) * 4; return D[i] * .3 + D[i + 1] * .59 + D[i + 2] * .11; };
      const at = (X, Y) => `rgb(${[0, 1, 2].map(k => D[(Y * 720 + X) * 4 + k])})`;
      $('bg').style.background = at(10, 1200);
      const edge = [];   // rows that are dark all the way = card borders; the last two are the upper and lower border of the text card
      for (let y = 330; y < 1100; y++) { let ok = true; for (let X = 100; X < 620 && ok; X += 3) ok = lum(X, y) < 215; if (ok && (!edge.length || y > edge[edge.length - 1][1] + 1)) edge.push([y, y]); else if (ok) edge[edge.length - 1][1] = y; }
      const ct = edge[edge.length - 2][0], bot = edge[edge.length - 1][1] + 1;
      const rows = (y0, y1, x0, x1) => { let a = -1, z = -1; for (let y = y0; y < y1; y++) for (let X = x0; X < x1; X++) if (lum(X, y) < 150) { if (a < 0) a = y; z = y; break; } return [a, z]; };
      $('bg').style.top = (ct - 8) + 'px'; $('card').style.top = ct + 'px';
      return { bot, ct, a: rows(ct + 8, bot - 8, 45, 675), c: rows(bot + 4, 1300, 26, 694), old: t.map(s => s.split('Big Font').join(OLD)) };
    }, [T[l], OLD]);
    const set = (i, s, top, lh) => pg.evaluate(async ([i, s, top, lh]) => { const e = document.getElementById(i); e.textContent = s; e.style.top = top + 'px'; e.style.lineHeight = lh + 'px'; await document.fonts.ready; return Math.round(e.offsetHeight / lh); }, [i, s, top, lh]);
    const ink = async i => {   // ink rows of one text alone on white
      const shot = await pg.evaluate(i => { for (const k of ['a', 'c', 'card', 'bg']) document.getElementById(k).style.visibility = k === i ? 'visible' : 'hidden'; document.querySelector('img').style.visibility = 'hidden'; }, i).then(() => pg.screenshot());
      return pg.evaluate(async u => { const im = new Image(); im.src = u; await im.decode(); const cv = document.createElement('canvas'); cv.width = 720; cv.height = 1558; const x = cv.getContext('2d'); x.drawImage(im, 0, 0); const D = x.getImageData(0, 0, 720, 1558).data;
        let a = -1, z = -1; for (let y = 0; y < 1558; y++) for (let X = 0; X < 720; X++) if (D[(y * 720 + X) * 4 + 1] < 150) { if (a < 0) a = y; z = y; break; } return [a, z]; }, 'data:image/png;base64,' + shot.toString('base64'));
    };
    const fit = async (i, s, o) => { const g = 50, n = await set(i, s, 400, g), k = await ink(i); const lh = n > 1 ? g + ((o[1] - o[0]) - (k[1] - k[0])) / (n - 1) : g;
      await set(i, s, 400, lh); const k2 = await ink(i); return { n, lh, top: 400 + o[0] - k2[0] }; };
    const A = await fit('a', r.old[0], r.a), C = await fit('c', r.old[1], r.c);
    const draw = async (ta, tc, file) => { const na = await set('a', ta, A.top, A.lh), grow = (na - A.n) * A.lh, nc = await set('c', tc, C.top + grow, C.lh);
      await pg.evaluate(h => { document.getElementById('card').style.height = h + 'px'; for (const e of document.querySelectorAll('img,p,#bg,#card')) e.style.visibility = 'visible'; }, r.bot - r.ct + grow);
      await pg.screenshot({ path: file }); return [na, nc]; };
    await draw(r.old[0], r.old[1], path.join(out, l + '.check.png'));   // same words as the original: must look like it
    const n = await draw(T[l][0], T[l][1], path.join(out, l + '.png')); fs.unlinkSync(tmp);
    console.log(l, 'bot', r.bot, 'lh', A.lh.toFixed(1), C.lh.toFixed(1), 'top', A.top.toFixed(0), C.top.toFixed(0), 'lines', A.n, C.n, '->', n.join(' '));
  }
  await b.close();
})();
