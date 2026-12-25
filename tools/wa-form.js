const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 await p.goto('https://digitalarchives.wa.gov/Search',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(3000);
 console.log(await p.locator('form').evaluateAll(fs=>fs.slice(0,5).map(f=>({action:f.action,method:f.method,id:f.id,html:f.innerHTML.slice(0,1200)}))));
 await b.close();
})();
