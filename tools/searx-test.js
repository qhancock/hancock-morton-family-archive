const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true});
 const urls=['https://searx.be/search?q=%22Robert+Sidney+Hancock%22+Seattle','https://search.inetol.net/search?q=%22Robert+Sidney+Hancock%22+Seattle','https://priv.au/search?q=%22Robert+Sidney+Hancock%22+Seattle','https://opnxng.com/search?q=%22Robert+Sidney+Hancock%22+Seattle','https://search.rhscz.eu/search?q=%22Robert+Sidney+Hancock%22+Seattle'];
 for(const u of urls){ const p=await b.newPage(); try{await p.goto(u,{waitUntil:'domcontentloaded',timeout:30000}); await p.waitForTimeout(3000); console.log('\n### '+u+' TITLE='+await p.title()+'\n'+(await p.locator('body').innerText()).slice(0,900));}catch(e){console.log('ERR',u,e.message.slice(0,80));} await p.close(); }
 await b.close();
})();
