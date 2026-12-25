const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const term = process.argv[2] || 'Schönberger';
  const outBase = process.argv[3] || 'research/schonberger/evidence_fredi_europe/arolsen_s';
  const b = await chromium.launch({ headless: true });
  const ctx = await b.newContext({ locale: 'en', userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36' });
  const p = await ctx.newPage();
  const resps = [];
  p.on('response', async r => {
    const u = r.url(); const ct = r.headers()['content-type'] || '';
    if (/arolsen/.test(u) && /json/.test(ct)) { const t = await r.text().catch(() => ''); resps.push({ s: r.status(), u: u.slice(0, 300), b: t.slice(0, 40000) }); }
  });
  // block heavy trackers
  await ctx.route(/optimonk|fullstory|google-analytics|ccm19|doubleclick/, r => r.abort());
  await p.goto('https://collections.arolsen-archives.org/en/search', { waitUntil: 'domcontentloaded', timeout: 90000 });
  await p.waitForTimeout(7000);
  const inp = p.locator('input[placeholder*="search term"]').first();
  await inp.click();
  await inp.fill(term);
  await p.waitForTimeout(800);
  await p.locator('button.search-btn').first().click();
  await p.waitForTimeout(12000);
  console.log('URL', p.url());
  const body = await p.locator('body').innerText();
  // print from "records found" onward
  const i = body.indexOf('Search for topics');
  console.log(body.slice(i, i + 6000));
  fs.writeFileSync(outBase + '.txt', body.slice(0, 400000));
  fs.writeFileSync(outBase + '.net.json', JSON.stringify(resps, null, 1).slice(0, 3000000));
  await p.screenshot({ path: outBase + '.png' }).catch(() => { });
  await b.close();
})().catch(e => { console.error('ERR', e.message); process.exit(1); });
