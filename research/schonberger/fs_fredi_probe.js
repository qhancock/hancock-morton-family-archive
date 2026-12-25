const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch({ headless: true });
  const ctx = await b.newContext({ locale: 'en-US' });
  const p = await ctx.newPage();
  const url = process.argv[2];
  let api = [];
  p.on('response', async r => {
    const u = r.url();
    if (/search|record|api/i.test(u) && /json|search/i.test(u) && !/\.js|\.css|\.png|\.jpg|\.woff/.test(u)) {
      api.push({ status: r.status(), u, body: (await r.text().catch(() => '')).slice(0, 6000) });
    }
  });
  await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 90000 });
  await p.waitForTimeout(12000);
  const body = await p.locator('body').innerText();
  console.log('URL', p.url());
  console.log('TITLE', await p.title());
  console.log('BODY\n' + body.slice(0, 6000));
  fs.writeFileSync('research/schonberger/evidence_fredi_europe/fs_probe_body.txt', body.slice(0, 60000));
  fs.writeFileSync('research/schonberger/evidence_fredi_europe/fs_probe_api.json', JSON.stringify(api, null, 1));
  await b.close();
})().catch(e => { console.error('ERR', e.message); process.exit(1); });
