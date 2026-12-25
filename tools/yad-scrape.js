const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 await p.goto('https://collections.yadvashem.org/en/names',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(4000);
 await p.locator('input[formcontrolname="last_name"]').fill('Schonberger');
 await p.locator('input[formcontrolname="place"]').fill('Oradea'); await p.waitForTimeout(1000);
 await p.getByRole('button',{name:'Search',exact:true}).first().click(); await p.waitForTimeout(5000);
 for(const sel of ['table tr','mat-row','.mat-mdc-row','.result-row','tbody tr']){
  console.log(sel, await p.locator(sel).count());
 }
 const trs=await p.locator('table tr').evaluateAll(els=>els.map(e=>e.innerText.replace(/\s+/g,' ').trim()).filter(Boolean));
 console.log(JSON.stringify(trs.slice(0,30),null,2));
 await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
