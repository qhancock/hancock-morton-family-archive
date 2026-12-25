const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch({
    channel: 'chrome', headless: false,
    args: ['--disable-blink-features=AutomationControlled', '--no-first-run', '--no-default-browser-check', '--window-position=-2000,-2000']
  });
  const ctx = await b.newContext({ locale: 'en-US', viewport: { width: 1280, height: 900 } });
  await ctx.addInitScript(() => { Object.defineProperty(navigator, 'webdriver', { get: () => undefined }); });
  const p = await ctx.newPage();
  const url = process.argv[2];
  await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 90000 });
  await p.waitForTimeout(15000);
  console.log('URL', p.url());
  console.log('TITLE', await p.title());
  const body = await p.locator('body').innerText();
  console.log(body.slice(0, 4000));
  fs.writeFileSync('research/schonberger/evidence_fredi_europe/fs_chrome_body.txt', body.slice(0, 100000));
  await p.screenshot({ path: 'research/schonberger/evidence_fredi_europe/fs_chrome.png', fullPage: false }).catch(() => {});
  await b.close();
})().catch(e => { console.error('ERR', e.message); process.exit(1); });
