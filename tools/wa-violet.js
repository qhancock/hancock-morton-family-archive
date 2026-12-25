const { chromium } = require('playwright');
async function death(first,last){
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 await p.goto('https://digitalarchives.wa.gov/Search',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(2000);
 await p.locator('#RecordSeries').selectOption('4'); await p.waitForTimeout(2000);
 await p.locator('#LastName').fill(last); await p.locator('#FirstName').fill(first); await p.waitForTimeout(300);
 await p.locator('button:visible').filter({hasText:/^Search$/}).first().click(); await p.waitForTimeout(4500);
 const rows=await p.locator('table tr').evaluateAll(els=>els.map(e=>({t:e.innerText.replace(/\s+/g,' ').trim(),h:e.querySelector('td a')?.href})).filter(x=>/hancock|lipscombe/i.test(x.t)));
 console.log('\n### '+first+' '+last+' rows='+rows.length+'\n'+JSON.stringify(rows.slice(0,20),null,2));
 await b.close();
}
(async()=>{await death('Violet','Hancock'); await death('Violet','Lipscombe');})();
