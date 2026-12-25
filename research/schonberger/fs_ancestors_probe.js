const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch({ headless: true });
  const p = await b.newPage({ userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36' });
  const api = [];
  p.on('response', async r => {
    const u = r.url();
    if (u.includes('ancestors.familysearch.org/service/') || u.includes('/service/search') || u.includes('/api/')) {
      const t = await r.text().catch(() => '');
      if (!u.includes('chef') && !u.includes('oats')) api.push({ s: r.status(), u: u.slice(0, 200), b: t.slice(0, 5000) });
    }
  });
  await p.goto('https://ancestors.familysearch.org/en/search', { waitUntil: 'domcontentloaded', timeout: 60000 });
  await p.waitForTimeout(5000);
  console.log('TITLE', await p.title());
  console.log((await p.locator('body').innerText()).slice(0, 600));
  const ins = await p.locator('input').evaluateAll(els => els.slice(0, 8).map(e => ({ fc: e.getAttribute('formcontrolname'), id: e.id, name: e.name, ph: e.placeholder, testid: e.getAttribute('data-testid') })));
  console.log(JSON.stringify(ins));
  fs.writeFileSync('research/schonberger/evidence_fredi_europe/fs_ancestors_inputs.json', JSON.stringify(ins));
  // try fill
  const args = process.argv.slice(2);
  if (args.length >= 2) {
    try {
      await p.locator('input').nth(0).fill(args[0]);
      await p.locator('input').nth(1).fill(args[1]);
      await p.getByTestId('search-button').click();
      await p.waitForTimeout(10000);
      console.log('URL', p.url());
      console.log((await p.locator('body').innerText()).slice(0, 5000));
    } catch (e) { console.log('FILLERR', e.message); }
  }
  fs.writeFileSync('research/schonberger/evidence_fredi_europe/fs_ancestors_api.json', JSON.stringify(api, null, 1));
  await b.close();
})().catch(e => { console.error('ERR', e.message); process.exit(1); });
