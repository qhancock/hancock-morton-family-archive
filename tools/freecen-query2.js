const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 await p.goto('https://www.freecen.org.uk/',{waitUntil:'domcontentloaded',timeout:45000}); await p.waitForTimeout(2500);
 await p.locator('#last_name').fill('Lipscombe');
 await p.locator('#first_name').fill('Charles');
 await p.locator('#start_year').fill('1855');
 await p.locator('#end_year').fill('1880');
 await p.locator('#search_query_record_type').selectOption({label:'1901'}).catch(()=>{});
 await p.locator('button[type=submit]:visible').first().click();
 await p.waitForTimeout(6000);
 const t=await p.locator('body').innerText(); console.log(t.slice(Math.max(0,t.indexOf('We found')),t.indexOf('We found')+3500));
 await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
