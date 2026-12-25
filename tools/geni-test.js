const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 await p.goto('https://www.geni.com/people/Magda-Justus/6000000007466071310',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(7000);
 console.log((await p.locator('body').innerText()).slice(0,4500));
 await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
