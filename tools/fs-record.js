const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 await p.goto('https://www.familysearch.org/search/record/results?q.surname=Hancock&q.givenName=Robert&q.birthLikeDate.from=1933&q.birthLikeDate.to=1934&q.birthLikePlace=Seattle%2C%20Washington',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(8000);
 console.log('URL',p.url()); console.log((await p.locator('body').innerText()).slice(0,3500));
 await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
