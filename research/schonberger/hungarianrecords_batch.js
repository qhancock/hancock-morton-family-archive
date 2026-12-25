const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const queries = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const outFile = process.argv[3];
  const b = await chromium.launch({ channel: 'chrome', headless: false, args: ['--disable-blink-features=AutomationControlled', '--no-first-run', '--no-default-browser-check', '--window-position=-2000,-2000'] });
  const ctx = await b.newContext({ locale: 'en-US', viewport: { width: 1280, height: 1000 } });
  await ctx.addInitScript(() => { Object.defineProperty(navigator, 'webdriver', { get: () => undefined }); });
  const p = await ctx.newPage();
  const out = [];
  for (const q of queries) {
    let rec = { q };
    try {
      let resp = await p.goto(q.url, { waitUntil: 'domcontentloaded', timeout: 90000 });
      await p.waitForTimeout(2500);
      let body = await p.locator('body').innerText();
      if (body.includes('opens only in a web browser') || body.length < 200) {
        await p.reload({ waitUntil: 'domcontentloaded', timeout: 90000 });
        await p.waitForTimeout(3000);
        body = await p.locator('body').innerText();
      }
      rec.status = resp ? resp.status() : null;
      rec.url = p.url();
      rec.title = await p.title();
      rec.body = body;
      console.log('\n##### ' + q.label + ' | ' + rec.title + ' | len=' + body.length);
      console.log(body.slice(0, q.max || 3500));
    } catch (e) { rec.error = e.message; console.log('ERR ' + q.label + ' ' + e.message); }
    out.push(rec);
    await p.waitForTimeout(800);
  }
  fs.writeFileSync(outFile, JSON.stringify(out, null, 1));
  await b.close();
})().catch(e => { console.error('ERR', e.message); process.exit(1); });
