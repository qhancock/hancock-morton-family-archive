const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage({userAgent:'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36'});
 for(const u of ['https://www.myheritage.com/names/clarabell_hancock','https://www.myheritage.com/names/sidney_hancock']){
  await p.goto(u,{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(7000);
  console.log('\n### '+u+' URL='+p.url()); console.log((await p.locator('body').innerText()).slice(0,3000));
 }
 await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
