const { chromium } = require('playwright');
async function run(first){
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 await p.goto('https://digitalarchives.wa.gov/Search',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(2000);
 await p.locator('#RecordSeries').selectOption('4'); await p.waitForTimeout(2000);
 await p.locator('#LastName').fill('Hancock'); await p.locator('#FirstName').fill(first); await p.waitForTimeout(400);
 await p.locator('button:visible').filter({hasText:/^Search$/}).first().click(); await p.waitForTimeout(4500);
 const rows=await p.locator('table tr').evaluateAll(els=>els.map(e=>e.innerText.replace(/\s+/g,' ').trim()).filter(t=>t.includes('HANCOCK')));
 console.log('\n### '+first+'\n'+rows.join('\n'));
 await b.close();
}
(async()=>{for(const f of ['Robert','Sidney','Sidney Robert','Robert Sidney']){await run(f);}})();
