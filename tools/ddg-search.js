const { chromium } = require('playwright');
async function d(q){
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 await p.goto('https://html.duckduckgo.com/html/?q='+encodeURIComponent(q),{waitUntil:'domcontentloaded',timeout:60000});
 await p.waitForTimeout(1800);
 console.log('TITLE', await p.title());
 const items=await p.locator('.result').evaluateAll(els=>els.slice(0,10).map(e=>({title:e.querySelector('.result__a')?.innerText,url:e.querySelector('.result__a')?.href,snip:e.querySelector('.result__snippet')?.innerText})));
 console.log(JSON.stringify(items,null,2));
 await b.close();
}
d(process.argv[2]);
