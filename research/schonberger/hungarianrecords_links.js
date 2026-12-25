const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch({ channel: 'chrome', headless: false, args: ['--disable-blink-features=AutomationControlled', '--no-first-run', '--no-default-browser-check', '--window-position=-2000,-2000'] });
  const ctx = await b.newContext({ locale: 'en-US', viewport: { width: 1280, height: 1000 } });
  await ctx.addInitScript(() => { Object.defineProperty(navigator, 'webdriver', { get: () => undefined }); });
  const p = await ctx.newPage();
  const url = 'https://hungarianrecords.com/name-index/?q=Sch%C3%B6nberger&t=Nagyv%C3%A1rad&sp=exact';
  await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 90000 });
  await p.waitForTimeout(2500);
  if ((await p.locator('body').innerText()).includes('opens only in a web browser')) { await p.reload({ waitUntil: 'domcontentloaded' }); await p.waitForTimeout(3000); }
  const rows = await p.evaluate(() => {
    const out = [];
    const trs = document.querySelectorAll('tr');
    for (const tr of trs) {
      const t = tr.innerText.replace(/\s+/g, ' ').trim();
      if (!t) continue;
      const links = Array.from(tr.querySelectorAll('a')).map(a => ({ text: a.innerText.replace(/\s+/g, ' ').trim().slice(0, 40), href: a.href }));
      out.push({ t: t.slice(0, 300), links });
    }
    return out;
  });
  console.log('rows', rows.length);
  const interesting = rows.filter(r => /Jeno|Gabriella|Magdolna|Andar|Kalman|Ianka|Sandor/i.test(r.t));
  for (const r of rows) {
    if (/Jeno|Gabriella|Magdolna|Andar|Kalman|Schonberger Sandor/i.test(r.t)) console.log(JSON.stringify(r).slice(0, 1200));
  }
  fs.writeFileSync('research/schonberger/evidence_fredi_europe/hungarianrecords_nagyvarad_rows.json', JSON.stringify(rows, null, 1));
  await b.close();
})().catch(e => { console.error('ERR', e.message); process.exit(1); });
