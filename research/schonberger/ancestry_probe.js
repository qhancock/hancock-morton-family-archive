const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const url = process.argv[2];
  const outBase = process.argv[3] || 'research/schonberger/evidence_fredi_europe/ancestry_probe';
  const b = await chromium.launch({ headless: true });
  const ctx = await b.newContext({ locale: 'en-US', userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36' });
  const p = await ctx.newPage();
  const net = [];
  p.on('response', async r => {
    const u = r.url(); const ct = r.headers()['content-type'] || '';
    if (/ancestry|search|record/i.test(u) && /json|javascript/.test(ct) && !/\.js(\?|$)/.test(u)) {
      const t = await r.text().catch(() => '');
      if (t.length > 30) net.push({ s: r.status(), u: u.slice(0, 350), ct, b: t.slice(0, 200000) });
    }
    if (/9800\/records|records\/\d+|/i.test(u) && /html/.test(ct)) { net.push({ s: r.status(), u: u.slice(0, 300), ct, b: '(html skipped)' }); }
  });
  const resp = await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 90000 }).catch(e => { console.log('GOTOERR', e.message); return null; });
  await p.waitForTimeout(9000);
  console.log('STATUS', resp && resp.status(), 'URL', p.url(), 'TITLE', await p.title());
  const body = await p.locator('body').innerText();
  fs.writeFileSync(outBase + '.txt', body.slice(0, 300000));
  const html = await p.content();
  fs.writeFileSync(outBase + '.html', html.slice(0, 1500000));
  // inputs
  const ins = await p.locator('input').evaluateAll(els => els.slice(0, 40).map(e => ({ name: e.name, id: e.id, ph: e.placeholder, type: e.type, val: (e.value || '').slice(0, 40) })));
  console.log('INPUTS', JSON.stringify(ins).slice(0, 3000));
  // links of record rows
  const links = await p.locator('a[href*="/records/"]').evaluateAll(els => [...new Set(els.map(e => e.getAttribute('href')))].slice(0, 60));
  console.log('RECORDLINKS', JSON.stringify(links).slice(0, 5000));
  fs.writeFileSync(outBase + '.net.json', JSON.stringify(net, null, 1).slice(0, 5000000));
  console.log('NET', net.map(x => x.s + ' ' + x.u + ' ' + x.b.length).join('\n'));
  await p.screenshot({ path: outBase + '.png', fullPage: false }).catch(() => { });
  await b.close();
})().catch(e => { console.error('ERR', e.message); process.exit(1); });
