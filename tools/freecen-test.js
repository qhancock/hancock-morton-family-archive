const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 for(const u of ['https://www.freecen.org.uk/search_records','https://www.freebmd.org.uk/cgi/search.pl','https://www.freebmd.org.uk/']){
  try{ await p.goto(u,{waitUntil:'domcontentloaded',timeout:45000}); await p.waitForTimeout(3500); console.log('\n### '+u+' TITLE='+await p.title()+'\n'+(await p.locator('body').innerText()).slice(0,1200)); }catch(e){console.log('ERR',u,e.message.slice(0,100));}
 }
 await b.close();
})();
