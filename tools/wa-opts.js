const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 await p.goto('https://digitalarchives.wa.gov/Search',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(2000);
 console.log(await p.locator('#RecordSeries option').evaluateAll(os=>os.map(o=>({v:o.value,t:o.textContent.trim()})).filter(x=>/Marriage|Birth|Census|Cemetery/.test(x.t))));
 await b.close();
})();
