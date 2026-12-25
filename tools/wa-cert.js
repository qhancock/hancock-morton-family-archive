const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 p.on('response', async r=>{ const u=r.url(); if(/Download|Document|pdf|image/i.test(u)) console.log(r.status(),u.slice(0,250)); });
 await p.goto('https://digitalarchives.wa.gov/Record/View/6DC8C64D6613650EF3CF947C03A73EDC',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(8000);
 console.log((await p.locator('body').innerText()).slice(-1200));
 console.log('links', await p.locator('a').evaluateAll(as=>as.filter(a=>/Download|PDF|View/.test(a.innerText)).map(a=>({t:a.innerText.trim(),h:a.href}))).slice(-10));
 await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
