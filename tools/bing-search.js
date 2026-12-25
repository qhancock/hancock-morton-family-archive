const { chromium } = require('playwright');
async function search(q){
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 await p.goto('https://www.bing.com/search?q='+encodeURIComponent(q),{waitUntil:'domcontentloaded',timeout:60000});
 await p.waitForTimeout(2500);
 const items=await p.locator('li.b_algo').evaluateAll(els=>els.slice(0,8).map(e=>({title:e.querySelector('h2')?.innerText,url:e.querySelector('h2 a')?.href,snip:e.innerText.slice(0,600)})));
 await b.close(); return items;
}
(async()=>{
 for(const q of ['"Madeleine Justus: Conflict and Compromise During the Holocaust"','"Madeleine Krausz" Justus','"Magdalena Schonberger" Oradea','"Madeleine Krausz" Oradea','"Justus, Madeleine or Magda"']){
  console.log('\n### '+q); console.log(JSON.stringify(await search(q),null,2));
 }
})().catch(e=>{console.error(e);process.exit(1)});
