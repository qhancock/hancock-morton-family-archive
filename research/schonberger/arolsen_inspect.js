const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ headless: true });
  const p = await b.newPage({ userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36' });
  await p.goto('https://collections.arolsen-archives.org/en/search', { waitUntil: 'domcontentloaded', timeout: 90000 });
  await p.waitForTimeout(8000);
  const inp = p.locator('input[placeholder*="search term"]').first();
  console.log('count', await p.locator('input[placeholder*="search term"]').count());
  const html = await inp.evaluate(e => { let x = e; for (let i = 0; i < 4; i++) { x = x.parentElement; } return x.outerHTML.slice(0, 5000); });
  console.log(html);
  const btns = await p.locator('button').evaluateAll(els => els.slice(0, 40).map(e => ({ t: (e.innerText || '').trim().slice(0, 40), aria: e.getAttribute('aria-label'), cls: (e.className || '').slice(0, 100) })));
  console.log(JSON.stringify(btns).slice(0, 3000));
  // Try typing
  await inp.click();
  await inp.pressSequentially('Schönberger', { delay: 80 });
  await p.waitForTimeout(4000);
  const body1 = await p.locator('body').innerText();
  console.log('AFTER TYPE:\n' + body1.slice(0, 1500));
  // list visible buttons after typing
  const btns2 = await p.locator('button:visible').evaluateAll(els => els.map(e => ({ t: (e.innerText || '').trim().slice(0, 40), aria: e.getAttribute('aria-label'), cls: (e.className || '').slice(0, 100) })));
  console.log('VISIBLE BTNS', JSON.stringify(btns2).slice(0, 2000));
  await p.screenshot({ path: 'research/schonberger/evidence_fredi_europe/arolsen_type.png' });
  await b.close();
})().catch(e => { console.error('ERR', e.message); process.exit(1); });
