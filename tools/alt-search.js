const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true});
 for(const u of ['https://lite.duckduckgo.com/lite/?q=%22Robert+Sidney+Hancock%22+Seattle','https://search.brave.com/search?q=%22Robert+Sidney+Hancock%22+Seattle','https://www.startpage.com/sp/search?query=%22Robert+Sidney+Hancock%22+Seattle&cat=web']){
  const p=await b.newPage();
  try{
   await p.goto(u,{waitUntil:'domcontentloaded',timeout:45000}); await p.waitForTimeout(5000);
   console.log('\n### '+u+'\nTITLE: '+await p.title()+'\n'+(await p.locator('body').innerText()).slice(0,1800));
  }catch(e){console.log('ERR',u,e.message.slice(0,100));}
  await p.close();
 }
 await b.close();
})();
