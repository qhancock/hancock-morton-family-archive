const { chromium } = require('playwright');
const fs = require('fs');
const queries = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
(async () => {
  const b = await chromium.launch({ headless: true });
  const out = [];
  for (const q of queries) {
    const p = await b.newPage();
    let rows = [];
    try {
      await p.goto('https://collections.yadvashem.org/en/names', { waitUntil: 'domcontentloaded', timeout: 60000 });
      await p.waitForTimeout(3500);
      if (q.first) await p.locator('input[formcontrolname="first_name"]').fill(q.first);
      if (q.last) await p.locator('input[formcontrolname="last_name"]').fill(q.last);
      if (q.place) await p.locator('input[formcontrolname="place"]').fill(q.place);
      await p.waitForTimeout(700);
      await p.getByRole('button', { name: 'Search', exact: true }).first().click();
      await p.waitForTimeout(5000);
      const body = await p.locator('body').innerText();
      const summary = (body.match(/\d+ Results[\s\S]{0,100}/) || ['no summary'])[0].split('\n').slice(0, 2).join(' ');
      for (let page = 1; page <= 3; page++) {
        const r = await p.locator('table tbody tr').evaluateAll(els => els.map(e => {
          const a = e.querySelector('a[href*="/names/"]');
          return { t: e.innerText.replace(/\s+/g, ' ').trim().replace(' add_circle_outline', ''), u: a ? a.getAttribute('href') : null };
        }));
        rows = rows.concat(r);
        const next = p.locator('button.mat-mdc-paginator-navigation-next').first();
        if (await next.count() && await next.isEnabled()) { await next.click(); await p.waitForTimeout(2500); } else break;
      }
      console.log('\n### QUERY ' + JSON.stringify(q) + ' | ' + summary + ' | rows=' + rows.length);
      for (const r of rows) console.log(r.t + ' | ' + r.u);
      out.push({ q, summary, rows });
    } catch (e) {
      console.log('ERR ' + JSON.stringify(q) + ' ' + e.message);
      out.push({ q, error: e.message });
    }
    await p.close();
  }
  fs.writeFileSync('research/schonberger/evidence_fredi_europe/yadvm_fredi_queries.json', JSON.stringify(out, null, 1));
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
