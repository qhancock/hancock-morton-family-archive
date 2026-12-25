const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 await p.goto('https://collections.yadvashem.org/en/names',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(3500);
 await p.locator('input[formcontrolname="last_name"]').fill('Schonberger');
 await p.locator('input[formcontrolname="place"]').fill('Oradea'); await p.waitForTimeout(800);
 await p.getByRole('button',{name:'Search',exact:true}).first().click(); await p.waitForTimeout(5000);
 console.log((await p.locator('body').innerText()).match(/Results Regarding[^\n]*/g));
 // click second tab "Results Regarding Data Submitters (16)"
 const tabs=await p.locator('text=Results Regarding Data Submitters').count(); console.log('tabs',tabs);
 await p.locator('text=Results Regarding Data Submitters').first().click().catch(e=>console.log('clickerr',e.message.slice(0,100)));
 await p.waitForTimeout(3500);
 const rows=await p.locator('table tbody tr').evaluateAll(els=>els.map(e=>e.innerText.replace(/\s+/g,' ').trim()));
 console.log(rows.slice(0,30).join('\n'));
 await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
