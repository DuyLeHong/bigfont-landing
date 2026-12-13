module.exports = { testDir: '.', testMatch: 'ui.spec.js', timeout: 30000, workers: 2,
  use: { baseURL: process.env.BASE_URL || 'http://127.0.0.1:8765', channel: 'chrome', headless: true },
  projects: [{ name: 'desktop', use: { viewport: { width: 1280, height: 800 } } }, { name: 'mobile', use: { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true } }] };
