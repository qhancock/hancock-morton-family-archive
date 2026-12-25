const { chromium } = require('playwright');
async function g(q){
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 await p.goto('https://www.google.com/search?q='+encodeURIComponent(q)+'&num=10',{waitUntil:'domcontentloaded',timeout:60000});
 await p.waitForTimeout(2000);
 console.log('TITLE', await p.title());
 console.log((await p.locator('body').innerText()).slice(0,3500));
 await b.close();
}
g(process.argv[2]);
