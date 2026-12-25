const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 await p.goto('https://digitalarchives.wa.gov/Search',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(2500);
 await p.locator('#RecordSeries').selectOption('4'); await p.waitForTimeout(3000);
 console.log('INPUTS', await p.locator('form input, form select').evaluateAll(els=>els.map(e=>({tag:e.tagName,id:e.id,name:e.name,type:e.type,val:e.value}))));
 console.log((await p.locator('#detailSearchGrid').innerText()).slice(0,2500));
 await b.close();
})();
