const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 p.on('response', async r=>{ if(/service|api|search/.test(r.url()) && !/\.(js|css|png|jpg|svg|woff|ico)/.test(r.url())){ const t=await r.text().catch(()=>''); console.log(r.status(),r.url().slice(0,220),'\n',t.slice(0,400)); }});
 await p.goto('https://ancestors.familysearch.org/en/search',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(6000);
 console.log((await p.locator('body').innerText()).slice(0,2500));
 await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
