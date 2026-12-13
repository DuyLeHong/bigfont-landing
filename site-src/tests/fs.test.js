// Unit tests for fs.js logic. Run: node --test tests/fs.test.js
const test = require('node:test');
const assert = require('node:assert');
const FS = require('../fs.js');
function mem(init) { const m = new Map(Object.entries(init || {})); return { getItem: k => m.has(k) ? m.get(k) : null, setItem: (k, v) => m.set(k, String(v)), m }; }

test('clamp keeps 80%..200% and rounds to 10%', () => {
  assert.strictEqual(FS.clamp(1), 1);
  assert.strictEqual(FS.clamp(0.1), 0.8);
  assert.strictEqual(FS.clamp(5), 2);
  assert.strictEqual(FS.clamp(1.26), 1.3);
  assert.strictEqual(FS.clamp(NaN), 1);
  assert.strictEqual(FS.clamp('abc'), 1);
});
test('next steps by 10% and stops at the limits', () => {
  assert.strictEqual(FS.next(1, 1), 1.1);
  assert.strictEqual(FS.next(1, -1), 0.9);
  assert.strictEqual(FS.next(2, 1), 2);
  assert.strictEqual(FS.next(0.8, -1), 0.8);
  let v = 1; for (let i = 0; i < 10; i++) v = FS.next(v, 1);
  assert.strictEqual(v, 2); // no float drift
});
test('pct formats percentage', () => {
  assert.strictEqual(FS.pct(1), '100%');
  assert.strictEqual(FS.pct(1.5), '150%');
  assert.strictEqual(FS.pct(9), '200%');
});
test('load/save round-trip and survive bad storage', () => {
  const s = mem();
  assert.strictEqual(FS.load(s), 1);
  FS.save(s, 1.7); assert.strictEqual(s.m.get('bf-fs'), '1.7'); assert.strictEqual(FS.load(s), 1.7);
  FS.save(s, 99); assert.strictEqual(FS.load(s), 2);
  assert.strictEqual(FS.load(mem({ 'bf-fs': 'junk' })), 1);
  const broken = { getItem() { throw new Error('denied'); }, setItem() { throw new Error('denied'); } };
  assert.strictEqual(FS.load(broken), 1);
  assert.doesNotThrow(() => FS.save(broken, 1.2));
});
