const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 p.on('response', async r=>{ const u=r.url(); if(u.includes('ancestors.familysearch.org/service/') && !u.includes('chef') && !u.includes('oats')){ const t=await r.text().catch(()=>''); console.log(r.status(),u.slice(0,230),'\n',t.slice(0,800)); }});
 await p.goto('https://ancestors.familysearch.org/en/search',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(4000);
 const ins=await p.locator('input').evaluateAll(els=>els.slice(0,4).map(e=>({fc:e.getAttribute('formcontrolname'),id:e.id,name:e.name})));
 console.log(ins);
 await p.locator('input').nth(0).fill('Robert Sidney');
 await p.locator('input').nth(1).fill('Hancock');
 await p.getByTestId('search-button').click();
 await p.waitForTimeout(6000);
 console.log((await p.locator('body').innerText()).slice(0,3500));
 await b.close();
})().catch(e=>{console.error(e);process.exit(1)});

