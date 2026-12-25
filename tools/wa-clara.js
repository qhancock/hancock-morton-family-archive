const { chromium } = require('playwright');
async function search(series, form){
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 await p.goto('https://digitalarchives.wa.gov/Search',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(1800);
 await p.locator('#RecordSeries').selectOption(series); await p.waitForTimeout(1800);
 for(const [k,v] of Object.entries(form)){ const loc=p.locator('#'+k); if(await loc.count()) await loc.fill(v); }
 await p.locator('button:visible').filter({hasText:/^Search$/}).first().click(); await p.waitForTimeout(4500);
 const rows=await p.locator('table tr').evaluateAll(els=>els.map(e=>{const a=e.querySelector('td a');return {t:e.innerText.replace(/\s+/g,' ').trim(),h:a?.href}}).filter(x=>x.t && !/LastName FirstName/.test(x.t)));
 console.log('\n### '+series+' '+JSON.stringify(form)+' rows='+rows.length+'\n'+JSON.stringify(rows.slice(0,15),null,2));
 await b.close();
}
(async()=>{
 await search('4',{LastName:'Hancock',FirstName:'Clarabell'});
 await search('4',{LastName:'Hancock',FirstName:'Clara'});
 await search('1',{BrideLastName:'Ahnsefeldt'});
 await search('1',{GroomLastName:'Hancock',BrideFirstName:'Clara'});
})();
