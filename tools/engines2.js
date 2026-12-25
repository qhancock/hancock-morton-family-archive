const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true});
 const urls=['https://search.yahoo.com/search?p=%22Robert+Sidney+Hancock%22+Seattle','https://www.ecosia.org/search?q=%22Robert+Sidney+Hancock%22+Seattle','https://www.qwant.com/?q=%22Robert+Sidney+Hancock%22+Seattle','https://yandex.com/search/?text=%22Robert+Sidney+Hancock%22+Seattle','https://www.mojeek.com/search?q=%22Robert+Sidney+Hancock%22+Seattle'];
 for(const u of urls){ const p=await b.newPage(); try{await p.goto(u,{waitUntil:'domcontentloaded',timeout:30000}); await p.waitForTimeout(4000); console.log('\n### '+u+' TITLE='+await p.title()+'\n'+(await p.locator('body').innerText()).slice(0,1400));}catch(e){console.log('ERR',u,e.message.slice(0,80));} await p.close(); }
 await b.close();
})();
