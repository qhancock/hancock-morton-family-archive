const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 p.on('response', async r=>{ if(/api|search|people/.test(r.url()) && !/\.(js|css|png|jpg|svg|woff|ico)/.test(r.url())){ const t=await r.text().catch(()=>''); if(t.length<4000) console.log(r.status(),r.url().slice(0,220),'\n',t.slice(0,800)); }});
 await p.goto('https://1950census.archives.gov/search/?name=Robert%20Hancock&state=Washington',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(7000);
 console.log((await p.locator('body').innerText()).slice(0,4000));
 await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
