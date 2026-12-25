const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 await p.goto('https://digitalarchives.wa.gov/Search',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(2500);
 await p.locator('#RecordSeries').selectOption('4'); await p.waitForTimeout(2500);
 await p.locator('#LastName').fill('Hancock');
 if(await p.locator('#StartYear').count()) await p.locator('#StartYear').fill('1960');
 await p.locator('form').first().evaluate(f=>f.submit());
 await p.waitForTimeout(7000);
 console.log('URL',p.url()); console.log((await p.locator('body').innerText()).slice(0,5000));
 await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
