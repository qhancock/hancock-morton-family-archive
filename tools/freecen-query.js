const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 await p.goto('https://www.freecen.org.uk/',{waitUntil:'domcontentloaded',timeout:45000}); await p.waitForTimeout(2500);
 await p.locator('#last_name').fill('Lipscombe');
 await p.locator('#first_name').fill('Violet');
 await p.locator('#start_year').fill('1898');
 await p.locator('#end_year').fill('1902');
 await p.locator('button[type=submit]:visible').first().click();
 await p.waitForTimeout(6000);
 console.log('URL',p.url()); console.log((await p.locator('body').innerText()).slice(0,4000));
 await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
