const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 await p.goto('https://digitalarchives.wa.gov/Search',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(2500);
 await p.locator('#RecordSeries').selectOption('4'); await p.waitForTimeout(2500);
 await p.locator('#LastName').fill('Hancock');
 await p.waitForTimeout(500);
 const btns=await p.locator('button, input[type=submit]').evaluateAll(els=>els.map(e=>({tag:e.tagName,text:e.innerText||e.value,id:e.id,cls:e.className})).slice(0,20)); console.log(btns);
 // click visible button containing Search
 const btn=p.locator('button:visible, input[type=submit]:visible').filter({hasText:/Search/i}).first();
 console.log('btncount',await btn.count()); if(await btn.count()) await btn.click(); else await p.locator('#btnSearch').click().catch(()=>{});
 await p.waitForTimeout(5000);
 console.log('URL',p.url()); console.log((await p.locator('body').innerText()).slice(0,5000));
 await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
