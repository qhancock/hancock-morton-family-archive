const { chromium } = require('playwright');
async function search(opts){
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 await p.goto('https://www.freebmd.org.uk/cgi/search.pl',{waitUntil:'domcontentloaded',timeout:45000}); await p.waitForTimeout(2000);
 await p.locator('#type'+opts.type).check();
 await p.locator('input[name="surname"]').fill(opts.surname);
 if(opts.given) await p.locator('input[name="given"]').fill(opts.given);
 if(opts.ssurname) await p.locator('input[name="s_surname"]').fill(opts.ssurname);
 await p.locator('input[name="start"]').fill(String(opts.start));
 await p.locator('input[name="end"]').fill(String(opts.end));
 await p.locator('input[name="find"]').first().click();
 await p.waitForTimeout(4500);
 const t=await p.locator('body').innerText(); const i=t.indexOf('Search for'); console.log('\n### '+JSON.stringify(opts)+'\n'+t.slice(i,i+1800));
 await b.close();
}
(async()=>{
 await search({type:'Marriages',surname:'Lipscombe',ssurname:'Burgess',start:1880,end:1895});
 await search({type:'Births',surname:'Lipscombe',given:'Winifred',start:1880,end:1895});
})();

