const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 await p.goto('https://digitalarchives.wa.gov/Search',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(2000);
 await p.locator('#RecordSeries').selectOption('4'); await p.waitForTimeout(2000);
 await p.locator('#LastName').fill('Hancock'); await p.locator('#FirstName').fill('Violet'); await p.waitForTimeout(300);
 await p.locator('button:visible').filter({hasText:/^Search$/}).first().click(); await p.waitForTimeout(4500);
 const rows=await p.locator('table tr').evaluateAll(els=>els.map(e=>{const as=[...e.querySelectorAll('a')].map(a=>a.href);return {t:e.innerText.replace(/\s+/g,' ').trim(),h:[...new Set(as)]};}).filter(x=>/VIOLET/i.test(x.t)));
 console.log(JSON.stringify(rows,null,2));
 await b.close();
})();
