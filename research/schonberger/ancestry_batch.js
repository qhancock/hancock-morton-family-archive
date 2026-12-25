const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const queries = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const outFile = process.argv[3];
  const b = await chromium.launch({ headless: true });
  const ctx = await b.newContext({ locale: 'en-US', userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36' });
  const p = await ctx.newPage();
  // block trackers/ads to speed up
  await ctx.route(/doubleclick|googletagmanager|google-analytics|googleadservices|facebook\.net|demdex|qualtrics|pinterest|nr-data|optimonk|fullstory/, r => r.abort());
  const all = [];
  for (const q of queries) {
    const url = q.url;
    let rec = { q, url };
    try {
      const resp = await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 90000 });
      await p.waitForTimeout(q.wait || 5000);
      rec.status = resp ? resp.status() : null;
      rec.finalUrl = p.url();
      const data = await p.evaluate(() => {
        try {
          const s = window.__PRELOADED_STATE__;
          if (!s) return null;
          const rs = s.results && s.results.results;
          return { hitCount: rs && rs.hitCount, items: (rs && rs.items || []).map(it => ({ recordId: it.recordId, collectionId: it.collectionId, collectionTitle: it.collectionTitle, fields: (it.fields || []).map(f => ({ label: f.label, text: f.text, unveiled: f.unVeiledCharacters || null, alt: f.alternateValues || [] })) })) };
        } catch (e) { return { err: String(e) }; }
      });
      rec.data = data;
      if (!data) {
        const body = await p.locator('body').innerText();
        rec.bodyStart = body.slice(0, 1200);
      }
      // handle pagination if requested
      rec.title = await p.title();
    } catch (e) { rec.error = e.message; }
    all.push(rec);
    console.log('=== ' + q.label + ' | ' + (rec.data && rec.data.hitCount) + ' hits | items=' + (rec.data && rec.data.items ? rec.data.items.length : 0) + (rec.error ? ' ERR ' + rec.error : ''));
    if (rec.data && rec.data.items) {
      for (const it of rec.data.items) {
        const f = it.fields;
        const g = l => { const x = f.find(y => y.label === l); return x ? (x.unveiled || x.text || '') : ''; };
        console.log('  ' + it.recordId + ' | ' + g('Name') + ' | b=' + g('Birth Date') + ' | bp=' + g('Birth Place') + ' | arr=' + g('Arrival Date') + ' | rel=' + g('Relative(s)'));
      }
    } else if (rec.bodyStart) {
      console.log('  BODY: ' + rec.bodyStart.replace(/\s+/g, ' ').slice(0, 500));
    }
    await p.waitForTimeout(1200);
  }
  fs.writeFileSync(outFile, JSON.stringify(all, null, 1));
  await b.close();
})().catch(e => { console.error('ERR', e.message); process.exit(1); });
