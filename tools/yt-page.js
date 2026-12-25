const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 p.on('response', async r=>{ if(/timedtext|player|youtubei|watch/.test(r.url())) console.log(r.status(),r.url().slice(0,200)); });
 await p.goto('https://www.youtube.com/watch?v=knDKyQYpoz8',{waitUntil:'domcontentloaded',timeout:60000});
 await p.waitForTimeout(5000);
 console.log((await p.locator('body').innerText()).slice(0,5000));
 await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
