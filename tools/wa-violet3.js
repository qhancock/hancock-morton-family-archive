const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 await p.goto('https://digitalarchives.wa.gov/Record/View/1C602F45DBF8F35CF9A25EB05A130967',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(7000);
 const txt=(await p.locator('body').innerText());
 console.log(txt.slice(txt.indexOf('Department of Health, Death'), txt.indexOf('Department of Health, Death')+2500));
 const as=await p.locator('a').evaluateAll(as=>as.filter(a=>/Download/.test(a.innerText)).map(a=>({t:a.innerText.trim(),h:a.href})));
 console.log(as);
 await b.close();
})();
