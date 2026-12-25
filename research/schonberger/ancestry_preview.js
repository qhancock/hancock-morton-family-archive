const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch({ headless: true });
  const ctx = await b.newContext({ locale: 'en-US', userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36' });
  const p = await ctx.newPage();
  await ctx.route(/doubleclick|googletagmanager|google-analytics|googleadservices|facebook\.net|demdex|qualtrics|pinterest|nr-data|optimonk|fullstory/, r => r.abort());
  const net = [];
  p.on('response', async r => {
    const u = r.url(); const ct = r.headers()['content-type'] || '';
    if (/ancestry/.test(u) && /json/.test(ct) && !/\.js(\?|$)/.test(u)) { const t = await r.text().catch(() => ''); if (t.length < 500000) net.push({ s: r.status(), u: u.slice(0, 300), b: t.slice(0, 100000) }); }
  });
  await p.goto('https://www.ancestry.com/search/collections/9800?name=Alfredo_Schonberger', { waitUntil: 'domcontentloaded', timeout: 90000 });
  await p.waitForTimeout(6000);
  const btns = await p.locator('button:visible, a[role="button"]:visible').evaluateAll(els => els.slice(0, 60).map(e => ({ tag: e.tagName, t: (e.innerText || '').trim().slice(0, 50), aria: e.getAttribute('aria-label'), title: e.getAttribute('title'), testid: e.getAttribute('data-testid') })));
  console.log('BUTTONS', JSON.stringify(btns).slice(0, 4000));
  // Try clicking first row cell (Name cell) 
  const nameCell = p.locator('text=Alfred Schõnberger').first();
  await nameCell.click({ modifiers: ['Control'] }).catch(e => console.log('ctrlclick err', e.message));
  await p.waitForTimeout(3000);
  console.log('AFTER CTRLCLICK URL', p.url(), 'pages', ctx.pages().length);
  // Try Alt+P
  await p.keyboard.press('Alt+p');
  await p.waitForTimeout(6000);
  console.log('AFTER ALT+P URL', p.url());
  const body = await p.locator('body').innerText();
  console.log('BODY SNIP', body.slice(0, 2500));
  fs.writeFileSync('research/schonberger/evidence_fredi_europe/ancestry_preview_body.txt', body.slice(0, 200000));
  fs.writeFileSync('research/schonberger/evidence_fredi_europe/ancestry_preview_net.json', JSON.stringify(net, null, 1).slice(0, 3000000));
  await p.screenshot({ path: 'research/schonberger/evidence_fredi_europe/ancestry_preview.png' }).catch(() => { });
  await b.close();
})().catch(e => { console.error('ERR', e.message); process.exit(1); });
