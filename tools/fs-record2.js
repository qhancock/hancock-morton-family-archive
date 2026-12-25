const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true});
 const p=await b.newPage({userAgent:'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'});
 p.on('response', async r=>{ if(/search|record|tree/.test(r.url()) && !/\.(js|css|png|jpg|svg|woff|ico)/.test(r.url())) console.log(r.status(),r.url().slice(0,200)); });
 await p.goto('https://www.familysearch.org/search/record/results?q.surname=Hancock&q.givenName=Robert&q.birthLikeDate.from=1933&q.birthLikeDate.to=1934&q.birthLikePlace=Seattle%2C%20Washington',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(15000);
 console.log('URL',p.url()); console.log((await p.locator('body').innerText()).slice(0,4000));
 await p.screenshot({path:'fs-record.png',fullPage:false});
 await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
