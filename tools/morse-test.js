const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 for(const u of ['https://stevemorse.org/census/unified.html?year=1940','https://www.stevemorse.org/census/1940.html']){
  try{ await p.goto(u,{waitUntil:'domcontentloaded',timeout:45000}); await p.waitForTimeout(4000); console.log('\n### '+u+' URL='+p.url()+'\n'+(await p.locator('body').innerText()).slice(0,1500)); }catch(e){console.log('ERR',u,e.message.slice(0,100));}
 }
 await b.close();
})();
