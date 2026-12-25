const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const url = process.argv[2];
  const outBase = process.argv[3] || 'page_out';
  const wait = parseInt(process.argv[4] || '9000');
  const b = await chromium.launch({ headless: true });
  const ctx = await b.newContext({ locale: 'en-US', userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36' });
  const p = await ctx.newPage();
  const net = [];
  p.on('response', async r => {
    const u = r.url();
    if (!/\.(js|css|png|jpe?g|svg|woff2?|ico|gif|webp|map)(\?|$)/i.test(u)) {
      const ct = r.headers()['content-type'] || '';
      if (/json|text\/html|xml/.test(ct)) {
        const t = await r.text().catch(() => '');
        net.push({ s: r.status(), u: u.slice(0, 300), b: t.slice(0, 12000) });
      }
    }
  });
  let status = 'ok';
  try {
    const resp = await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 90000 });
    status = resp ? resp.status() : 'none';
  } catch (e) { status = 'ERR ' + e.message; }
  await p.waitForTimeout(wait);
  const body = await p.locator('body').innerText().catch(() => '');
  console.log('STATUS', status, 'URL', p.url(), 'TITLE', await p.title());
  console.log(body.slice(0, 5000));
  fs.writeFileSync(outBase + '.txt', body.slice(0, 300000));
  fs.writeFileSync(outBase + '.net.json', JSON.stringify(net, null, 1).slice(0, 3000000));
  await p.screenshot({ path: outBase + '.png', fullPage: false }).catch(() => { });
  await b.close();
})().catch(e => { console.error('ERR', e.message); process.exit(1); });
