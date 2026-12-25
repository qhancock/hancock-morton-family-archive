const { chromium } = require('C:/Users/Quinn/HancockFamilyHistory/tools/node_modules/playwright');
(async()=>{
 const queries = JSON.parse(require('fs').readFileSync(process.argv[2],'utf8'));
 const b = await chromium.launch({headless:true});
 for(const q of queries){
  const p = await b.newPage();
  try{
   await p.goto('https://www.bing.com/search?q='+encodeURIComponent(q)+'&setlang=en&count=20',{waitUntil:'domcontentloaded',timeout:60000});
   await p.waitForTimeout(2500);
   const items = await p.locator('li.b_algo').evaluateAll(els=>els.slice(0,12).map(e=>({title:e.querySelector('h2')?.innerText||'',url:e.querySelector('h2 a')?.href||'',snip:(e.innerText||'').replace(/\s+/g,' ').slice(0,450)})));
   console.log('\n### '+q);
   for(const it of items) console.log('- '+it.title+' | '+it.url+'\n    '+it.snip);
  }catch(e){ console.log('\n### '+q+'\nERR '+e.message.slice(0,150)); }
  await p.close();
 }
 await b.close();
})();
