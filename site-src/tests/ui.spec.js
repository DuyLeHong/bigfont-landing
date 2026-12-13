// UI tests (Playwright) for the text-size control on the built site. BASE_URL points at a static server of the build.
const { test, expect } = require('@playwright/test');
const fsize = (page, sel) => page.locator(sel).first().evaluate(el => parseFloat(getComputedStyle(el).fontSize));

test.beforeEach(async ({ page }) => { await page.goto('/'); await page.evaluate(() => localStorage.clear()); });

test('A+ enlarges text, A- shrinks, reset restores', async ({ page }) => {
  await page.goto('/');
  const p0 = await fsize(page, '.lead'), h0 = await fsize(page, 'h1');
  await page.locator('.fsmenu summary').click();
  await expect(page.locator('.fspanel')).toBeVisible();
  const up = page.getByRole('button', { name: 'Larger text' });
  for (let i = 0; i < 5; i++) await up.click();
  await expect(page.locator('.fsmenu output')).toHaveText('150%');
  expect(await fsize(page, '.lead')).toBeCloseTo(p0 * 1.5, 0);
  expect(await fsize(page, 'h1')).toBeCloseTo(h0 * 1.5, 0);
  await page.getByRole('button', { name: 'Smaller text' }).click();
  await expect(page.locator('.fsmenu output')).toHaveText('140%');
  await page.getByRole('button', { name: 'Reset' }).click();
  await expect(page.locator('.fsmenu output')).toHaveText('100%');
  expect(await fsize(page, '.lead')).toBeCloseTo(p0, 1);
});

test('limits disable buttons at 80% and 200%', async ({ page }) => {
  await page.goto('/');
  await page.locator('.fsmenu summary').click();
  const up = page.getByRole('button', { name: 'Larger text' }), dn = page.getByRole('button', { name: 'Smaller text' });
  for (let i = 0; i < 12; i++) if (await up.isEnabled()) await up.click();
  await expect(page.locator('.fsmenu output')).toHaveText('200%');
  await expect(up).toBeDisabled();
  for (let i = 0; i < 14; i++) if (await dn.isEnabled()) await dn.click();
  await expect(page.locator('.fsmenu output')).toHaveText('80%');
  await expect(dn).toBeDisabled();
});

test('slider sets size; choice is remembered across pages and guides', async ({ page }) => {
  await page.goto('/');
  await page.locator('.fsmenu summary').click();
  await page.locator('.fsmenu input[type=range]').fill('180');
  await expect(page.locator('.fsmenu output')).toHaveText('180%');
  const href = await page.locator('.glist a').first().getAttribute('href');
  await page.goto(href);
  expect(await page.evaluate(() => getComputedStyle(document.documentElement).getPropertyValue('--fs').trim())).toBe('1.8');
  await expect(page.locator('.fsmenu output')).toHaveText('180%');
  await page.goto('/vi/');
  await expect(page.locator('.fsmenu output')).toHaveText('180%');
  await page.reload();
  expect(await fsize(page, '.lead')).toBeGreaterThan(30);
});

test('translated labels and RTL layout (Arabic, Vietnamese)', async ({ page }) => {
  await page.goto('/ar/');
  await expect(page.locator('html')).toHaveAttribute('dir', 'rtl');
  await page.locator('.fsmenu summary').click();
  await page.getByRole('button', { name: 'تكبير النص' }).click();
  await expect(page.locator('.fsmenu output')).toHaveText('110%');
  const box = await page.locator('.fspanel').boundingBox(), vw = page.viewportSize().width;
  expect(box.x).toBeGreaterThanOrEqual(0); expect(box.x + box.width).toBeLessThanOrEqual(vw + 1);
  await page.goto('/vi/');
  await expect(page.locator('.fsmenu summary')).toHaveAttribute('aria-label', 'Cỡ chữ');
});

test('keyboard: open with Enter, close with Escape; outside click closes', async ({ page }) => {
  await page.goto('/');
  await page.locator('.fsmenu summary').focus();
  await page.keyboard.press('Enter');
  await expect(page.locator('.fspanel')).toBeVisible();
  await page.keyboard.press('Escape');
  await expect(page.locator('.fspanel')).toBeHidden();
  await page.locator('.fsmenu summary').click();
  await page.locator('h1').click();
  await expect(page.locator('.fspanel')).toBeHidden();
});

test('mobile at 200%: panel fits screen, no horizontal page scroll', async ({ page }) => {
  await page.setViewportSize({ width: 360, height: 760 });
  await page.goto('/');
  await page.evaluate(() => localStorage.setItem('bf-fs', '2'));
  for (const u of ['/', '/guides/font-size-vs-display-size-android/', '/de/', '/ta/']) {
    await page.goto(u);
    await page.locator('.fsmenu summary').click();
    const box = await page.locator('.fspanel').boundingBox();
    expect(box.x).toBeGreaterThanOrEqual(0); expect(box.x + box.width).toBeLessThanOrEqual(361);
    const over = await page.evaluate(() => document.documentElement.scrollWidth - innerWidth);
    expect(over, u).toBeLessThanOrEqual(1);
  }
});

test('no console errors and no layout flash (size applied before first paint)', async ({ page }) => {
  const errs = []; page.on('pageerror', e => errs.push(e.message)); page.on('console', m => m.type() === 'error' && errs.push(m.text()));
  await page.goto('/');
  await page.evaluate(() => localStorage.setItem('bf-fs', '1.5'));
  await page.route('**/fs.js', r => new Promise(res => setTimeout(() => res(r.continue()), 1500)));
  await page.goto('/', { waitUntil: 'commit' });
  await page.waitForSelector('.lead');
  expect(await page.evaluate(() => getComputedStyle(document.documentElement).getPropertyValue('--fs').trim())).toBe('1.5');
  expect(errs.filter(x => !/youtube|favicon/i.test(x))).toEqual([]);
});
