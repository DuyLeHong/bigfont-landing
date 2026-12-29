// Draws realistic phone screenshots (Android Settings of each brand + the BigFont app) for the guide articles.
// Usage: node gen.js <specs.json> <outdir>    (needs: npm i playwright @fontsource/roboto @fontsource/noto-sans [+ noto-sans-<script>] in NODE_PATH dir)
// specs.json: [{ "file": "samsung-1", "theme": "oneui", "dir": "ltr", "font": "...", "screen": {...} }, ...]
// Screen types: list, font, app, zoom, chat. See shots_en.py for examples.
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const FONTDIR = process.env.FONTDIR || path.join(process.cwd(), 'node_modules/@fontsource');
const e = s => String(s ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

const THEMES = {
  oneui:  { bg: '#F2F2F2', card: '#FFFFFF', ink: '#111', sub: '#7A7A7A', acc: '#3E91FF', round: 26, bigTitle: 'center', icons: true },
  hyperos:{ bg: '#FFFFFF', card: '#FFFFFF', ink: '#000', sub: '#8C8C8C', acc: '#0D84FF', round: 0,  bigTitle: 'left',   icons: true, flat: true },
  coloros:{ bg: '#F3F3F3', card: '#FFFFFF', ink: '#121212', sub: '#8A8A8A', acc: '#2D7CF6', round: 20, bigTitle: 'left', icons: true },
  originos:{bg: '#F4F5F7', card: '#FFFFFF', ink: '#111', sub: '#8E9099', acc: '#456FFF', round: 18, bigTitle: 'left',   icons: true },
  pixel:  { bg: '#F7F9FF', card: '#FFFFFF', ink: '#1A1C1E', sub: '#5E6166', acc: '#3D5BA9', round: 24, bigTitle: 'left', icons: true, m3: true },
  app:    { bg: '#FFFFFF', card: '#FFFFFF', ink: '#13203B', sub: '#5A6478', acc: '#22B521', round: 18, bigTitle: 'left', icons: false },
};

const ICON = {
  // simple glyphs drawn inside a colored circle
  wifi: '<path d="M2 9a15 15 0 0 1 20 0M5.5 12.5a10 10 0 0 1 13 0M9 16a5 5 0 0 1 6 0" /><circle cx="12" cy="19.3" r="1.3" fill="currentColor" stroke="none"/>',
  link: '<rect x="3" y="6" width="8" height="12" rx="2"/><rect x="13" y="6" width="8" height="12" rx="2"/>',
  sound: '<path d="M4 10v4h4l5 4V6L8 10z"/><path d="M16 9a4 4 0 0 1 0 6"/>',
  bell: '<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4z"/><path d="M10 20a2 2 0 0 0 4 0"/>',
  sun: '<circle cx="12" cy="12" r="4"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M5 19l2-2M17 7l2-2"/>',
  brush: '<path d="M14 4l6 6-8 8H6v-6z"/>',
  home: '<path d="M4 11l8-7 8 7v9H4z"/>',
  lock: '<rect x="5" y="10" width="14" height="10" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
  person: '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
  battery: '<rect x="7" y="4" width="10" height="17" rx="2"/><path d="M10 2h4"/>',
  apps: '<rect x="4" y="4" width="6" height="6" rx="1"/><rect x="14" y="4" width="6" height="6" rx="1"/><rect x="4" y="14" width="6" height="6" rx="1"/><rect x="14" y="14" width="6" height="6" rx="1"/>',
  access: '<circle cx="12" cy="4.5" r="2"/><path d="M5 8l7 1.5L19 8M12 9.5V15l-3 6M12 15l3 6"/>',
  text: '<path d="M4 19L9 5l5 14M6 14h6M15 19l3-8 3 8M16 16.5h4"/>',
  zoom: '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5M8.5 11h5M11 8.5v5"/>',
  eye: '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
  moon: '<path d="M20 15A8 8 0 1 1 9 4a6 6 0 0 0 11 11z"/>',
  gear: '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M5 19l2-2M17 7l2-2"/>',
  grid: '<rect x="4" y="4" width="16" height="16" rx="3"/><path d="M4 12h16M12 4v16"/>',
  shield: '<path d="M12 3l8 3v6c0 5-4 8-8 9-4-1-8-4-8-9V6z"/>',
  timer: '<circle cx="12" cy="13" r="8"/><path d="M12 9v4l3 2M9 2h6"/>',
  star: '<path d="M12 3l2.7 6 6.3.5-4.8 4.2 1.5 6.3L12 16.8 6.3 20l1.5-6.3L3 9.5 9.3 9z"/>',
  camera: '<rect x="3" y="7" width="18" height="13" rx="2"/><circle cx="12" cy="13.5" r="3.5"/><path d="M8 7l2-3h4l2 3"/>',
};
const ic = (name, col, t) => !t.icons || !name ? '' :
  `<span class="ic" style="background:${t.flat ? 'transparent' : col};color:${t.flat ? col : '#fff'}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${ICON[name] || ''}</svg></span>`;

function statusBar(s) {
  return `<div class="sbar"><span>${e(s.time || '10:24')}</span><span class="sicons">
  <svg viewBox="0 0 24 24" width="17" height="17"><path d="M2 20h3v-4H2zM7 20h3v-8H7zM12 20h3V8h-3zM17 20h3V3h-3z" fill="currentColor"/></svg>
  <svg viewBox="0 0 24 24" width="17" height="17"><path d="M12 20l-11-12a16 16 0 0 1 22 0z" fill="currentColor"/></svg>
  <span class="bat"><i></i></span><span class="pct">${e(s.battery || '86%')}</span></span></div>`;
}
const toggle = on => `<span class="tg${on ? ' on' : ''}"><i></i></span>`;
const tap = () => `<span class="tap"></span>`;
const chev = '<svg class="chev" viewBox="0 0 24 24" width="18" height="18"><path d="M9 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>';

function header(s, t) {
  const back = s.back ? `<svg class="back" viewBox="0 0 24 24" width="26" height="26"><path d="M15 4l-8 8 8 8" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>` : '';
  if (s.searchBox)
    return `<div class="hdr-bar">${back}<div class="sbox"><svg viewBox="0 0 24 24" width="20" height="20"><circle cx="11" cy="11" r="7" fill="none" stroke="currentColor" stroke-width="2"/><path d="M16 16l5 5" stroke="currentColor" stroke-width="2"/></svg><span>${e(s.searchBox)}</span><i class="caret"></i></div></div><div style="height:10px"></div>`;
  if (t.bigTitle === 'center' && s.big)
    return `<div class="hdr-big c"><div class="ttl">${e(s.title)}</div></div><div class="hdr-bar">${back}<span></span><svg viewBox="0 0 24 24" width="24" height="24"><circle cx="11" cy="11" r="7" fill="none" stroke="currentColor" stroke-width="2"/><path d="M16 16l5 5" stroke="currentColor" stroke-width="2"/></svg></div>`;
  return `<div class="hdr-bar">${back}<span></span>${s.search ? '<svg viewBox="0 0 24 24" width="24" height="24"><circle cx="11" cy="11" r="7" fill="none" stroke="currentColor" stroke-width="2"/><path d="M16 16l5 5" stroke="currentColor" stroke-width="2"/></svg>' : ''}</div><div class="hdr-big"><div class="ttl">${e(s.title)}</div></div>`;
}

function rowHtml(r, t) {
  const right = r.toggle !== undefined ? toggle(r.toggle) : (r.value ? `<span class="val">${e(r.value)}</span>` : (r.chev !== false && t.flat ? chev : ''));
  return `<div class="row${r.hl ? ' hl' : ''}${r.dim ? ' dim' : ''}">${ic(r.ic, r.col || t.acc, t)}<div class="rt"><div class="rtt">${e(r.t)}</div>${r.s ? `<div class="rs">${e(r.s)}</div>` : ''}</div>${right}${r.hl ? tap() : ''}</div>`;
}
function groups(gs, t) {
  return gs.map(g => `${g.head ? `<div class="ghead">${e(g.head)}</div>` : ''}<div class="grp">${g.rows.map(r => rowHtml(r, t)).join('')}</div>`).join('');
}
function slider(r, t) {
  const n = r.steps || 0, v = r.val ?? 1; // val 0..1
  const ticks = n ? Array.from({ length: n }, (_, i) => `<i style="left:${i / (n - 1) * 100}%"></i>`).join('') : '';
  const ends = r.plusminus ? ['<b class="pm">−</b>', '<b class="pm">+</b>'] : [`<b class="a1">A</b>`, `<b class="a2">A</b>`];
  return `<div class="sl${r.hl ? ' hl' : ''}">${r.label ? `<div class="sll"><span>${e(r.label)}</span>${r.value ? `<span class="slv">${e(r.value)}</span>` : ''}</div>` : ''}
  <div class="slr">${ends[0]}<div class="trk"><div class="fill" style="width:${v * 100}%"></div>${ticks}<div class="thumb" style="left:${v * 100}%">${r.hl ? tap() : ''}</div></div>${ends[1]}</div>${r.marks ? `<div class="slm"><span>${e(r.marks[0])}</span><span>${e(r.marks[1])}</span></div>` : ''}</div>`;
}
function fontScreen(s, t) {
  const pv = s.preview ? `<div class="pv" style="font-size:${s.pvSize || 22}px${s.pvBold ? ';font-weight:700' : ''}">${e(s.preview)}</div>` : '';
  const items = s.items.map(it => it.slider ? `<div class="grp">${slider(it, t)}</div>` : `<div class="grp">${rowHtml(it, t)}</div>`).join('');
  return header(s, t) + `<div class="body">${pv}${items}</div>`;
}
function appScreen(s, t) {
  const chips = s.chips.map(c => `<span class="chip${c === s.sel ? ' sel' : ''}">${e(c)}${c === s.sel && s.tapChip ? tap() : ''}</span>`).join('');
  return `<div class="abar"><img src="ICON" alt=""><span>${e(s.app)}</span></div>
  <div class="body app"><div class="atl">${e(s.title)}</div>
  <div class="pv big" style="font-size:${s.pvSize || 34}px">${e(s.preview)}</div>
  ${slider({ val: s.val, steps: 0 }, t)}
  <div class="chips">${chips}</div>
  <div class="apply${s.tapApply ? ' hl' : ''}">${e(s.apply)}${s.tapApply ? tap() : ''}</div>
  ${s.note ? `<div class="anote">${e(s.note)}</div>` : ''}
  ${s.per ? `<div class="atl">${e(s.per.title)}</div><div class="per">${s.per.rows.map(([n, v, c]) => `<div class="pr"><span class="pi" style="background:${c}">${e(n[0])}</span><span class="pn">${e(n)}</span><span class="pval">${e(v)}</span></div>`).join('')}</div>` : ''}</div>`;
}
function zoomScreen(s, t) {
  const z = s.zoom || 1.25;
  return header(s, t) + `<div class="body"><div class="zpv"><div style="transform:scale(${z});transform-origin:top ${s.rtl ? 'right' : 'left'};width:${100 / z}%">
  ${s.sample.map((m, i) => `<div class="zb ${i % 2 ? 'me' : ''}">${e(m)}</div>`).join('')}</div></div>
  <div class="grp">${slider({ ...s.slider, plusminus: true }, t)}</div></div>`;
}
function bar(s) {
  return `<div class="hdr-bar"><svg class="back" viewBox="0 0 24 24" width="26" height="26"><path d="M15 4l-8 8 8 8" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="bt">${e(s.title)}</span><span></span></div>`;
}
function eyeScreen(s, t) {
  const sz = [11, 13, 15, 18, 22, 27, 33];
  return bar(s) + `<div class="body app"><div class="eq">${e(s.q)}</div>${sz.map((z, i) => `<div class="el${i === s.pick ? ' hl' : ''}" style="font-size:${z}px">${e(s.line)}${i === s.pick ? tap() : ''}</div>`).join('')}
  <div class="res"><b>✓</b>${e(s.result)}</div></div>`;
}
function perScreen(s, t) {
  return bar(s) + `<div class="body app"><div class="per big">${s.rows.map(([n, v, c], i) => `<div class="pr${i === s.hl ? ' hl' : ''}"><span class="pi" style="background:${c}">${e([...n][0])}</span><span class="pn">${e(n)}</span><span class="pval">${e(v)}</span>${i === s.hl ? tap() : ''}</div>`).join('')}</div></div>`;
}
function magScreen(s, t) {
  return `<div class="cam-bg"><div class="paper"><div class="lb1">${e(s.lbl)}</div><div class="lb2">${e(s.lbl2)}</div></div>
  <i class="fc a"></i><i class="fc b"></i><i class="fc c"></i><i class="fc d"></i></div>
  <div class="tools">${s.tools.map((x, i) => `<div class="tl"><span class="tb${i === 0 ? ' on' : ''}">${i === 0 ? '8x' : `<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">${[
  '', ICON.sun, '<path d="M8 5v14M16 5v14" stroke-width="3.2"/>', '<circle cx="12" cy="12" r="8"/><path d="M12 4a8 8 0 0 1 0 16z" fill="currentColor"/>'][i]}</svg>`}</span><span>${e(x)}</span></div>`).join('')}</div>`;
}
function contactsScreen(s, t) {
  const cols = ['#3E7BFA', '#10B981', '#E5484D', '#F59E0B', '#8B5CF6', '#14B8A6'];
  return bar(s) + `<div class="body app">${s.pill ? `<div class="okpill"><b>✓</b>${e(s.pill)}</div>` : ''}${s.names.map((n, i) => `<div class="ct"><span class="cav" style="background:${cols[i % 6]}">${e([...n][0])}</span><span>${e(n)}</span></div>`).join('')}</div>`;
}
function chatScreen(s, t) {
  return `<div class="cbar"><svg viewBox="0 0 24 24" width="24" height="24"><path d="M15 4l-8 8 8 8" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg><span class="av">${e(s.who[0])}</span><span>${e(s.who)}</span></div>
  <div class="chat" style="font-size:${s.size || 17}px">${s.msgs.map((m, i) => `<div class="msg ${i % 2 ? 'me' : ''}">${e(m)}</div>`).join('')}</div>`;
}

function page(sp, fontsCss, iconData) {
  const t = THEMES[sp.theme], s = sp.screen;
  let inner = s.type === 'list' ? header(s, t) + `<div class="body">${groups(s.groups, t)}</div>`
    : s.type === 'font' ? fontScreen(s, t) : s.type === 'app' ? appScreen(s, t) : s.type === 'zoom' ? zoomScreen(s, t) : s.type === 'eye' ? eyeScreen(s, t)
    : s.type === 'perapp' ? perScreen(s, t) : s.type === 'mag' ? magScreen(s, t) : s.type === 'contacts' ? contactsScreen(s, t) : chatScreen(s, t);
  inner = inner.replace('src="ICON"', `src="${iconData}"`);
  const F = sp.font || "'Roboto','Noto Sans'";
  return `<!DOCTYPE html><html dir="${sp.dir || 'ltr'}" lang="${sp.lang || 'en'}"><head><meta charset="utf-8"><style>${fontsCss}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:transparent}
body{width:${W + 2 * M}px;height:${H + 2 * M}px;font-family:${F},sans-serif;-webkit-font-smoothing:antialiased}
.dev{position:absolute;left:${M}px;top:${M}px;width:${W}px;height:${H}px;border-radius:56px;background:linear-gradient(145deg,#2b2d33,#0c0d10 55%,#25272c);padding:11px;box-shadow:0 22px 40px rgba(15,23,42,.28),0 4px 10px rgba(15,23,42,.18),inset 0 0 0 2px #45474f,inset 0 0 0 4px #101114}
.btn{position:absolute;width:4px;border-radius:2px;background:#33353b}
[dir=ltr] .btn,[dir=rtl] .btn{right:${M - 3}px}
.scr{position:relative;width:100%;height:100%;border-radius:46px;overflow:hidden;background:${t.bg};color:${t.ink}}
.cam{position:absolute;top:${M + 22}px;left:50%;width:13px;height:13px;margin-left:-6.5px;border-radius:50%;background:radial-gradient(circle at 40% 40%,#334 0,#0a0a12 60%);z-index:20}
.sbar{height:44px;display:flex;align-items:center;justify-content:space-between;padding:8px 28px 0 32px;font-size:15px;font-weight:500;letter-spacing:.2px;direction:ltr}
.sicons{display:flex;align-items:center;gap:5px}
.bat{width:24px;height:12px;border:1.6px solid currentColor;border-radius:3.5px;padding:1.4px;position:relative}.bat i{display:block;height:100%;width:80%;background:currentColor;border-radius:1px}
.pct{font-size:13px}
.gest{position:absolute;bottom:9px;left:50%;width:120px;height:5px;margin-left:-60px;border-radius:3px;background:${s.type === 'mag' ? '#fff' : (s.type === 'app' || s.type === 'chat' ? '#1b1b1b' : t.ink)};opacity:.55;z-index:4}
.hdr-big{padding:${t.bigTitle === 'center' ? '86px 24px 64px' : '6px 24px 18px'};text-align:${t.bigTitle === 'center' ? 'center' : 'start'}}
.hdr-big .ttl{font-size:${t.bigTitle === 'center' ? 34 : (t.m3 ? 34 : 32)}px;font-weight:${t.m3 ? 400 : 700};line-height:1.15}
.hdr-bar{height:52px;display:flex;align-items:center;justify-content:space-between;padding:0 18px;color:${t.ink}}
.hdr-big.c+.hdr-bar{margin-top:-24px}
[dir=rtl] .back,[dir=rtl] .chev{transform:scaleX(-1)}
.body{padding:0 ${t.flat ? 0 : 14}px 40px}
.ghead{font-size:13.5px;color:${t.flat ? t.sub : t.acc};font-weight:600;padding:16px ${t.flat ? 24 : 14}px 8px}
.grp{background:${t.card};border-radius:${t.round}px;margin-bottom:${t.flat ? 4 : 14}px;overflow:hidden;position:relative}
.row{display:flex;align-items:center;gap:16px;padding:${t.flat ? '15px 24px' : '15px 18px'};min-height:${t.flat ? 64 : 68}px;position:relative}
.grp .row+.row{${t.flat || t.m3 ? '' : `border-top:1px solid #EDEDED;`}}
.row.hl{background:${t.flat ? '#F2F4F7' : 'rgba(0,0,0,.055)'}}
.row.dim{opacity:.55}
.ic{flex:none;width:${t.flat ? 26 : 34}px;height:${t.flat ? 26 : 34}px;border-radius:${t.theme === 'pixel' ? '50%' : '50%'};display:flex;align-items:center;justify-content:center}
.ic svg{width:${t.flat ? 24 : 19}px;height:${t.flat ? 24 : 19}px}
.rt{flex:1;min-width:0}.rtt{font-size:17.5px;font-weight:${t.m3 ? 400 : 500};line-height:1.25}.rs{font-size:13.5px;color:${t.sub};margin-top:3px;line-height:1.3}
.val{color:${t.acc};font-size:14.5px;font-weight:500}
.chev{color:#B4B4B4;flex:none}
.tg{flex:none;width:${t.m3 ? 52 : 46}px;height:${t.m3 ? 32 : 26}px;border-radius:20px;background:${t.m3 ? '#E0E2EC' : '#BDBDBD'};position:relative;${t.m3 ? 'border:2px solid #74777F' : ''}}
.tg i{position:absolute;top:${t.m3 ? 6 : 3}px;left:${t.m3 ? 6 : 3}px;width:${t.m3 ? 16 : 20}px;height:${t.m3 ? 16 : 20}px;border-radius:50%;background:${t.m3 ? '#74777F' : '#fff'}}
.tg.on{background:${t.acc};${t.m3 ? `border-color:${t.acc}` : ''}}.tg.on i{left:auto;right:${t.m3 ? 4 : 3}px;${t.m3 ? 'width:24px;height:24px;top:2px;' : ''}background:#fff}
.tap{position:absolute;right:${s.tapX ?? 62}px;top:50%;width:46px;height:46px;margin-top:-23px;border-radius:50%;background:rgba(255,255,255,.35);border:3px solid rgba(255,255,255,.95);box-shadow:0 0 0 3px rgba(30,30,30,.45),0 0 0 12px rgba(30,30,30,.12);z-index:5}
[dir=rtl] .tap{right:auto;left:${s.tapX ?? 62}px}
.thumb .tap,.chip .tap{right:auto;left:50%;margin-left:-23px;width:40px;height:40px;margin-top:-20px}.thumb .tap{margin-left:-20px}.apply .tap{right:18%;left:auto}[dir=rtl] .apply .tap{right:auto;left:18%}
.pv{background:${t.card};border-radius:${t.round}px;padding:22px 20px;margin:4px 0 14px;line-height:1.35;color:${t.ink}${t.flat ? ';margin:6px 24px 18px;background:#F5F6F8' : ''}}
.sl{padding:16px 18px 18px;position:relative}${t.flat ? '.sl{padding:16px 24px 18px}' : ''}
.sll{display:flex;justify-content:space-between;font-size:17px;font-weight:500;margin-bottom:12px}.slv{color:${t.acc}}
.slr{display:flex;align-items:center;gap:22px}
.a1{font-size:14px;font-weight:600}.a2{font-size:26px;font-weight:600}
.pm{font-size:26px;font-weight:400;width:36px;height:36px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:${t.m3 ? '#E1E2EC' : '#ECECEC'};flex:none}
.trk{flex:1;height:${t.m3 ? 14 : 6}px;border-radius:8px;background:${t.m3 ? '#DCE1FF' : '#DADADA'};position:relative}
.trk .fill{position:absolute;left:0;top:0;bottom:0;border-radius:8px;background:${t.acc}}
[dir=rtl] .trk .fill{left:auto;right:0}
.trk>i{position:absolute;top:50%;width:6px;height:6px;margin:-3px 0 0 -3px;border-radius:50%;background:#fff;opacity:.9}
.thumb{position:absolute;top:50%;width:${t.m3 ? 6 : 24}px;height:${t.m3 ? 34 : 24}px;margin:${t.m3 ? '-17px 0 0 -3px' : '-12px 0 0 -12px'};border-radius:${t.m3 ? 3 : 50}${t.m3 ? 'px' : '%'};background:${t.m3 ? t.acc : '#fff'};box-shadow:${t.m3 ? 'none' : `0 1px 4px rgba(0,0,0,.35),inset 0 0 0 2px ${t.acc}`}}
[dir=rtl] .thumb{margin-left:0;margin-right:${t.m3 ? -3 : -12}px;left:auto!important;right:var(--v)}
.slm{display:flex;justify-content:space-between;font-size:12.5px;color:${t.sub};margin-top:10px}
.abar{display:flex;align-items:center;gap:12px;padding:8px 20px 12px;font-size:20px;font-weight:700;border-bottom:1px solid #EEF0F3}
.abar img{width:34px;height:34px;border-radius:9px}
.app{padding:0 18px}.atl{font-size:15px;font-weight:600;color:${t.sub};margin:18px 2px 10px;text-transform:none}
.pv.big{background:#F3F7F2;border:1.5px solid #DDEBDB;font-weight:600;margin:0 0 20px;min-height:180px}
.app .sl{padding:6px 2px 18px}
.chips{display:flex;flex-wrap:wrap;gap:10px;margin:4px 0 22px}
.chip{position:relative;padding:11px 0;width:calc((100% - 20px)/3);text-align:center;border-radius:12px;background:#F1F3F6;font-size:16.5px;font-weight:600;color:#3A4459}
.chip.sel{background:${t.acc};color:#fff}
.apply{position:relative;background:${t.acc};color:#fff;text-align:center;font-size:19px;font-weight:700;padding:16px;border-radius:16px;box-shadow:0 6px 14px rgba(34,181,33,.3)}
.per{border:1.5px solid #EEF0F3;border-radius:16px;overflow:hidden}.pr{display:flex;align-items:center;gap:12px;padding:11px 14px;font-size:16px;font-weight:600}.pr+.pr{border-top:1px solid #EEF0F3}.pi{width:32px;height:32px;border-radius:9px;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700}.pn{flex:1}.pval{color:#178a16;background:#E8F7E7;border-radius:8px;padding:4px 9px;font-size:14.5px}
.anote{font-size:13.5px;color:${t.sub};text-align:center;margin-top:14px;line-height:1.4}
.zpv{background:${t.card};border-radius:${t.round}px;padding:16px;margin:4px 0 14px;height:330px;overflow:hidden}
.zb{background:#EEF0F4;border-radius:16px;padding:10px 14px;margin:0 30% 10px 0;font-size:14.5px;line-height:1.35}
.zb.me{background:${t.acc};color:#fff;margin:0 0 10px 30%}
[dir=rtl] .zb{margin:0 0 10px 30%}[dir=rtl] .zb.me{margin:0 30% 10px 0}
.cbar{display:flex;align-items:center;gap:12px;padding:6px 16px 12px;font-size:19px;font-weight:600;border-bottom:1px solid #EEE;background:#fff}
.av{width:36px;height:36px;border-radius:50%;background:#FF9F1C;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700}
.chat{padding:14px;background:#F4F5F7;height:100%}
.msg{background:#fff;border-radius:20px;padding:12px 16px;margin:0 12% 12px 0;line-height:1.3;box-shadow:0 1px 1px rgba(0,0,0,.05)}
.msg.me{background:#DCF8C6;margin:0 0 12px 12%}
[dir=rtl] .msg{margin:0 0 12px 12%}[dir=rtl] .msg.me{margin:0 12% 12px 0}
.sbox{flex:1;margin-inline-start:12px;height:44px;border-radius:22px;background:#E9EBEF;display:flex;align-items:center;gap:10px;padding:0 16px;font-size:17px;color:${t.ink}}
.sbox svg{color:${t.sub};flex:none}.caret{width:2px;height:22px;background:${t.acc};margin-inline-start:-8px}
.rtt mark{background:none;color:${t.acc};font-weight:700}
.bt{flex:1;font-size:20px;font-weight:700;margin-inline-start:14px}
.eq{font-size:15px;color:${t.sub};margin:8px 2px 14px;line-height:1.35}
.el{position:relative;padding:10px 14px;border-radius:12px;margin-bottom:6px;line-height:1.2;color:${t.ink};white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.el .tap{right:14px}[dir=rtl] .el .tap{right:auto;left:14px}
.el.hl{border:2px solid ${t.acc};background:#F1FAF0;overflow:visible}
.res{margin-top:16px;display:inline-flex;gap:10px;align-items:center;background:#fff;border-radius:22px;padding:10px 18px;font-weight:700;font-size:16px;box-shadow:0 4px 14px rgba(0,0,0,.12)}
.res b,.okpill b{width:24px;height:24px;border-radius:50%;background:${t.acc};color:#fff;display:inline-flex;align-items:center;justify-content:center;font-size:14px}
.per.big .pr{padding:15px 14px;font-size:17.5px;position:relative}.per.big .pr.hl{background:#F1FAF0}.per.big .pi{width:38px;height:38px;font-size:18px}
.pr .tap{right:96px}[dir=rtl] .pr .tap{right:auto;left:96px}
.cam-bg{position:absolute;left:0;right:0;top:0;bottom:0;background:radial-gradient(ellipse at 50% 40%,#5b5348 0,#2a2622 60%,#141210 100%)}
.paper{position:absolute;left:34px;right:30px;top:170px;background:#FBFAF6;border-radius:6px;padding:28px 24px 34px;transform:rotate(-3deg);box-shadow:0 18px 40px rgba(0,0,0,.45)}
.lb1{font-size:34px;font-weight:800;color:#C62828;line-height:1.1;margin-bottom:14px}.lb2{font-size:22px;font-weight:500;color:#1a1a1a;line-height:1.35}
.fc{position:absolute;width:38px;height:38px;border:4px solid rgba(255,255,255,.85)}.fc.a{left:20px;top:140px;border-right:0;border-bottom:0}.fc.b{right:18px;top:140px;border-left:0;border-bottom:0}
.fc.c{left:20px;top:560px;border-right:0;border-top:0}.fc.d{right:18px;top:560px;border-left:0;border-top:0}
.tools{position:absolute;left:0;right:0;bottom:0;height:150px;background:rgba(10,10,10,.82);display:flex;justify-content:space-around;align-items:flex-start;padding-top:22px;color:#fff;font-size:14px}
.tl{display:flex;flex-direction:column;align-items:center;gap:8px;width:25%;text-align:center}.tb{width:56px;height:56px;border-radius:50%;background:rgba(255,255,255,.16);display:flex;align-items:center;justify-content:center;font-size:20px;font-weight:800}.tb.on{background:#FFC83D;color:#13203B}
.okpill{display:inline-flex;gap:10px;align-items:center;background:#F1FAF0;border:1.5px solid #CDEBCB;border-radius:22px;padding:8px 16px;font-weight:700;font-size:15px;margin:6px 0 12px}
.ct{display:flex;align-items:center;gap:16px;padding:14px 4px;font-size:24px;font-weight:500;border-bottom:1px solid #EEF0F3}.cav{flex:none;width:50px;height:50px;border-radius:50%;color:#fff;display:flex;align-items:center;justify-content:center;font-size:22px;font-weight:700}
${sp.css || ''}
</style></head><body><div class="btn" style="top:${M + 170}px;height:70px"></div><div class="btn" style="top:${M + 260}px;height:44px"></div>
<div class="dev"><div class="scr">${s.type === 'mag' ? statusBar(s).replace('class="sbar"', 'class="sbar" style="position:relative;z-index:3;color:#fff"') : statusBar(s)}${inner}<div class="gest"></div></div></div><div class="cam"></div></body></html>`;
}
const W = 412, H = 880, M = 28;

(async () => {
  const [specFile, out] = process.argv.slice(2);
  const specs = JSON.parse(fs.readFileSync(specFile, 'utf8'));
  fs.mkdirSync(out, { recursive: true });
  const css = (pkgs) => pkgs.flatMap(([p, ws]) => ws.map(w => {
    const f = path.join(FONTDIR, p, `${w}.css`);
    return fs.existsSync(f) ? fs.readFileSync(f, 'utf8').replace(/url\(\.\/files\//g, `url(file://${path.join(FONTDIR, p, 'files')}/`) : '';
  })).join('\n');
  const icon = 'data:image/png;base64,' + fs.readFileSync(process.env.APPICON).toString('base64');
  const browser = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome' });
  const ctx = await browser.newContext({ viewport: { width: W + 2 * M, height: H + 2 * M }, deviceScaleFactor: 2 });
  const pg = await ctx.newPage();
  for (const sp of specs) {
    if (sp.compose) {  // two finished phone pictures side by side with a label pill over each
      const c = sp.compose, fonts = css([['roboto', ['700']], ['noto-sans', ['700']], ...(sp.fontPkgs || []).map(p => [p, ['700']])]);
      const img = f => 'data:image/png;base64,' + fs.readFileSync(path.join(out, f + '.png')).toString('base64');
      const cw = 2 * (W + 2 * M) - 40, ch = H + 2 * M + 30;
      const html = `<!DOCTYPE html><html dir="${sp.dir || 'ltr'}"><head><meta charset="utf-8"><style>${fonts}*{margin:0;padding:0;box-sizing:border-box}html,body{background:transparent}
body{width:${cw}px;height:${ch}px;position:relative;font-family:${sp.font || "'Roboto','Noto Sans'"},sans-serif}
img{position:absolute;top:30px;width:${W + 2 * M}px;height:${H + 2 * M}px}.p{position:absolute;top:8px;z-index:3;font-weight:700;font-size:22px;color:#fff;padding:9px 22px;border-radius:24px;box-shadow:0 6px 14px rgba(0,0,0,.18)}
</style></head><body><img src="${img(c.imgs[0])}" style="left:0"><img src="${img(c.imgs[1])}" style="left:${W + 2 * M - 40}px">
<span class="p" style="left:${(W + 2 * M) / 2 - 70}px;background:#7B8494">${e(c.labels[0])}</span><span class="p" style="left:${(W + 2 * M) * 1.5 - 110}px;background:#22B521">${e(c.labels[1])}</span></body></html>`;
      const p2 = await browser.newPage({ viewport: { width: cw, height: ch }, deviceScaleFactor: 2 });
      const tmp = path.join(out, `_${sp.file}.html`); fs.writeFileSync(tmp, html);
      await p2.goto('file://' + tmp); await p2.evaluate(() => document.fonts.ready);
      await p2.screenshot({ path: path.join(out, `${sp.file}.png`), omitBackground: true }); await p2.close();
      if (!process.env.KEEP_HTML) fs.unlinkSync(tmp);
      process.stdout.write('+'); continue;
    }
    const fonts = css([['roboto', ['400', '500', '700']], ['noto-sans', ['400', '500', '600', '700']], ...(sp.fontPkgs || []).map(p => [p, ['400', '500', '600', '700']])]);
    const html = page(sp, fonts, icon);
    const tmp = path.join(out, `_${sp.file}.html`);
    fs.writeFileSync(tmp, html);
    await pg.goto('file://' + tmp);
    await pg.evaluate(() => document.fonts.ready);
    // RTL sliders: thumb position from the right
    await pg.evaluate(() => { if (document.dir === 'rtl') document.querySelectorAll('.thumb').forEach(t => { t.style.setProperty('--v', t.style.left); }); });
    await pg.screenshot({ path: path.join(out, `${sp.file}.png`), omitBackground: true });
    if (!process.env.KEEP_HTML) fs.unlinkSync(tmp);
    process.stdout.write('.');
  }
  await browser.close();
  console.log(' done', specs.length);
})();
