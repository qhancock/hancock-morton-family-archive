const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch({ channel: 'chrome', headless: false, args: ['--disable-blink-features=AutomationControlled', '--no-first-run', '--no-default-browser-check', '--window-position=-2000,-2000'] });
  const ctx = await b.newContext({ locale: 'en-US', viewport: { width: 1280, height: 900 } });
  await ctx.addInitScript(() => { Object.defineProperty(navigator, 'webdriver', { get: () => undefined }); });
  const p = await ctx.newPage();
  await p.goto('https://hungarianrecords.com/name-index/schonberger/', { waitUntil: 'domcontentloaded', timeout: 90000 });
  await p.waitForTimeout(3000);
  if ((await p.locator('body').innerText()).includes('opens only in a web browser')) { await p.reload({ waitUntil: 'domcontentloaded' }); await p.waitForTimeout(3000); }
  const links = await p.locator('a').evaluateAll(els => els.map(e => ({ t: (e.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 80), h: e.getAttribute('href') })).filter(x => x.h && /nagyvarad|oradea|nagyv|name-index|filter|given/i.test(x.h + x.t)));
  console.log('LINKS', JSON.stringify(links.slice(0, 60)).slice(0, 5000));
  const inputs = await p.locator('input,select').evaluateAll(els => els.map(e => ({ tag: e.tagName, name: e.name, id: e.id, ph: e.placeholder, type: e.type })));
  console.log('INPUTS', JSON.stringify(inputs).slice(0, 2000));
  // find link/button for Nagyvárad
  const nv = p.locator('a,button,summary,label').filter({ hasText: /^Nagyvárad/ }).first();
  console.log('NV count', await p.locator('text=Nagyvárad (Oradea)').count());
  // print hrefs for Oradea
  const oradeaHrefs = await p.locator('a').evaluateAll(els => els.filter(e => /Nagyvárad|Oradea/i.test(e.innerText || '') || /nagyvarad|oradea/i.test(e.getAttribute('href') || '')).map(e => ({ t: (e.innerText || '').trim().slice(0, 80), h: e.getAttribute('href') })));
  console.log('ORADEA LINKS', JSON.stringify(oradeaHrefs).slice(0, 3000));
  await b.close();
})().catch(e => { console.error('ERR', e.message); process.exit(1); });
