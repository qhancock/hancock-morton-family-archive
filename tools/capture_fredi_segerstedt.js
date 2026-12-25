// Capture the live Segerstedt page for Alfredo Schönberger, with living children's names/years redacted.
// Run: node tools/capture_fredi_segerstedt.js
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const root = 'C:/Users/Quinn/HancockFamilyHistory';
  const out = path.join(root, 'research', 'schonberger', 'evidence_fredi_brazil', 'segerstedt_live_ps01_275_redacted_2026-12-25.png');
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport: { width: 900, height: 720 }, deviceScaleFactor: 2 });
  const resp = await page.goto('http://segerstedt.nu/ps01_275.htm', { waitUntil: 'load', timeout: 30000 });
  console.log('HTTP', resp && resp.status(), 'title', await page.title());
  const changed = await page.evaluate(() => {
    let n = 0;
    document.querySelectorAll('a').forEach(a => {
      const href = a.getAttribute('href') || '';
      if (/ps01_(276|277|278)\.htm/i.test(href)) {
        const cell = a.parentElement;
        if (cell && !cell.dataset.redacted) {
          cell.dataset.redacted = '1';
          cell.textContent = 'child (living; name and year withheld)';
          n++;
        }
      }
    });
    return n;
  });
  console.log('redacted child cells:', changed);
  await page.screenshot({ path: out, fullPage: true });
  const bodyText = await page.locator('body').innerText();
  console.log('contains Krister/Suzanne/Curt?', /Krister|Suzanne|Curt/i.test(bodyText));
  await browser.close();
  console.log('WROTE', out);
})().catch(e => { console.error(e); process.exit(1); });
