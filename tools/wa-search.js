const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 await p.goto('https://digitalarchives.wa.gov/Search?q=Robert%20Sidney%20Hancock',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(6000);
 console.log('URL',p.url()); console.log((await p.locator('body').innerText()).slice(0,3500));
 await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
