const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 await p.goto('https://www.freecen.org.uk/',{waitUntil:'domcontentloaded',timeout:45000}); await p.waitForTimeout(2500);
 console.log('URL',p.url()); console.log((await p.locator('body').innerText()).slice(0,1000));
 console.log('LINKS', await p.locator('a').evaluateAll(as=>as.map(a=>({t:a.innerText.trim(),h:a.href})).filter(x=>/search|Search|census|Census/.test(x.t+' '+x.h)).slice(0,15)));
 await b.close();
})();
