const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage({userAgent:'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'});
 await p.goto('https://www.ancestry.com/search/collections/7602/?name=Sidney_Hancock&birth=1899_montana-usa_',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(8000);
 console.log('URL',p.url()); console.log((await p.locator('body').innerText()).slice(0,3500));
 await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
