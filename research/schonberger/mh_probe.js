const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch({ headless: true });
  const ctx = await b.newContext({ locale: 'en-US', userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36' });
  const p = await ctx.newPage();
  const url = process.argv[2] || 'https://www.myheritage.com/research/collection-11005/brazil-sao-paulo-immigration-cards';
  const resp = await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 90000 }).catch(e => { console.log('goto err', e.message); return null; });
  await p.waitForTimeout(9000);
  console.log('STATUS', resp && resp.status(), 'URL', p.url(), 'TITLE', await p.title());
  const body = await p.locator('body').innerText();
  console.log(body.slice(0, 4000));
  const ins = await p.locator('input').evaluateAll(els => els.slice(0, 20).map(e => ({ id: e.id, name: e.name, ph: e.placeholder, type: e.type, aria: e.getAttribute('aria-label') })));
  console.log('INPUTS', JSON.stringify(ins).slice(0, 3000));
  fs.writeFileSync('research/schonberger/evidence_fredi_europe/myheritage_probe.txt', body.slice(0, 100000));
  await p.screenshot({ path: 'research/schonberger/evidence_fredi_europe/myheritage_probe.png' }).catch(() => { });
  await b.close();
})().catch(e => { console.error('ERR', e.message); process.exit(1); });
