const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const term = process.argv[2] || 'Schönberger';
  const outBase = process.argv[3] || 'research/schonberger/evidence_fredi_europe/arolsen_q';
  const b = await chromium.launch({ headless: true });
  const ctx = await b.newContext({ locale: 'en', userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36' });
  const p = await ctx.newPage();
  const reqs = [];
  p.on('request', r => { if (/api|search|graphql|query/i.test(r.url()) && !/\.(js|css|png|jpe?g|svg|woff2?|ico)/.test(r.url())) reqs.push({ m: r.method(), u: r.url().slice(0, 300), d: (r.postData() || '').slice(0, 1500) }); });
  const resps = [];
  p.on('response', async r => {
    const u = r.url(); const ct = r.headers()['content-type'] || '';
    if (/api|graphql|search/i.test(u) && /json/.test(ct)) { const t = await r.text().catch(() => ''); resps.push({ s: r.status(), u: u.slice(0, 300), b: t.slice(0, 20000) }); }
  });
  await p.goto('https://collections.arolsen-archives.org/en/search/', { waitUntil: 'domcontentloaded', timeout: 90000 });
  await p.waitForTimeout(9000);
  const inputs = await p.locator('input').evaluateAll(els => els.map(e => ({ id: e.id, name: e.name, ph: e.placeholder, type: e.type, aria: e.getAttribute('aria-label'), cls: (e.className || '').slice(0, 80) })));
  console.log('INPUTS', JSON.stringify(inputs).slice(0, 1500));
  // try filling main visible input
  const vis = p.locator('input:visible').first();
  await vis.click().catch(() => { });
  await vis.fill(term).catch(e => console.log('fillerr', e.message));
  await p.waitForTimeout(500);
  await p.keyboard.press('Enter');
  await p.waitForTimeout(12000);
  console.log('URL', p.url());
  const body = await p.locator('body').innerText();
  console.log(body.slice(0, 4000));
  fs.writeFileSync(outBase + '.txt', body.slice(0, 300000));
  fs.writeFileSync(outBase + '.reqs.json', JSON.stringify(reqs, null, 1).slice(0, 500000));
  fs.writeFileSync(outBase + '.resps.json', JSON.stringify(resps, null, 1).slice(0, 2000000));
  await p.screenshot({ path: outBase + '.png' }).catch(() => { });
  await b.close();
})().catch(e => { console.error('ERR', e.message); process.exit(1); });
