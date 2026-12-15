/* Big Font web: text size control. Scales every font size on the page through the --fs CSS variable. */
(function (root) {
  var KEY = 'bf-fs', MIN = 0.8, MAX = 2, STEP = 0.1, DEF = 1;
  function clamp(v) {
    v = Number(v);
    if (!isFinite(v)) return DEF;
    v = Math.round(v * 10) / 10;
    return v < MIN ? MIN : v > MAX ? MAX : v;
  }
  function next(v, dir) { return clamp(clamp(v) + dir * STEP); }
  function pct(v) { return Math.round(clamp(v) * 100) + '%'; }
  function load(store) {
    try { var s = store.getItem(KEY); return s === null ? DEF : clamp(parseFloat(s)); } catch (e) { return DEF; }
  }
  function save(store, v) { try { store.setItem(KEY, String(clamp(v))); } catch (e) {} }
  var FS = { KEY: KEY, MIN: MIN, MAX: MAX, STEP: STEP, DEF: DEF, clamp: clamp, next: next, pct: pct, load: load, save: save };
  if (typeof module !== 'undefined' && module.exports) { module.exports = FS; return; }
  root.BigFontFS = FS;
  var doc = root.document, store = root.localStorage;
  function apply(v) {
    v = clamp(v);
    doc.documentElement.style.setProperty('--fs', String(v));
    var els = doc.querySelectorAll('.fsmenu');
    for (var i = 0; i < els.length; i++) {
      var m = els[i], r = m.querySelector('input[type=range]'), o = m.querySelector('output');
      if (r) { r.value = Math.round(v * 100); r.setAttribute('aria-valuetext', pct(v)); }
      if (o) o.textContent = pct(v);
      var dn = m.querySelector('[data-fs="-1"]'), up = m.querySelector('[data-fs="1"]');
      if (dn) dn.disabled = v <= MIN; if (up) up.disabled = v >= MAX;
    }
    return v;
  }
  function set(v) { v = apply(v); save(store, v); return v; }
  function init() {
    var cur = apply(load(store));
    doc.addEventListener('click', function (ev) {
      var b = ev.target.closest && ev.target.closest('.fsmenu [data-fs]');
      if (!b) return;
      var d = parseInt(b.getAttribute('data-fs'), 10);
      cur = set(d === 0 ? DEF : next(cur, d));
    });
    doc.addEventListener('input', function (ev) {
      var t = ev.target;
      if (t.matches && t.matches('.fsmenu input[type=range]')) cur = set(t.value / 100);
    });
    doc.addEventListener('keydown', function (ev) {
      if (ev.key === 'Escape') { var o = doc.querySelector('.fsmenu[open]'); if (o) { o.removeAttribute('open'); o.querySelector('summary').focus(); } }
    });
    doc.addEventListener('click', function (ev) {
      var o = doc.querySelectorAll('details.fsmenu[open],details.langmenu[open]');
      for (var i = 0; i < o.length; i++) if (!o[i].contains(ev.target)) o[i].removeAttribute('open');
    });
    root.addEventListener('storage', function (ev) { if (ev.key === KEY) cur = apply(load(store)); });
  }
  if (doc.readyState === 'loading') doc.addEventListener('DOMContentLoaded', init); else init();
})(this);
