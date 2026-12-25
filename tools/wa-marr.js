const { chromium } = require('playwright');
async function run(first,last,role='Groom'){
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 await p.goto('https://digitalarchives.wa.gov/Search',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(2000);
 await p.locator('#RecordSeries').selectOption('1'); await p.waitForTimeout(2500);
 await p.locator('#'+role+'LastName').fill(last);
 await p.locator('#'+role+'FirstName').fill(first);
 await p.waitForTimeout(300);
 await p.locator('button:visible').filter({hasText:/^Search$/}).first().click(); await p.waitForTimeout(4500);
 const rows=await p.locator('table tr').evaluateAll(els=>els.map(e=>{const a=e.querySelector('td a');return {t:e.innerText.replace(/\s+/g,' ').trim(),h:a?.href}}).filter(x=>/Hancock/i.test(x.t)));
 console.log('\n### '+role+' '+first+' '+last+' rows='+rows.length+'\n'+JSON.stringify(rows.slice(0,25),null,2));
 await b.close();
}
(async()=>{await run('Sidney','Hancock'); await run('Robert','Hancock');})();
