const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 await p.goto('https://www.freebmd.org.uk/cgi/search.pl',{waitUntil:'domcontentloaded',timeout:45000}); await p.waitForTimeout(2000);
 await p.locator('#typeBirths').check();
 await p.locator('input[name="surname"]').fill('Lipscombe');
 await p.locator('input[name="given"]').fill('Violet');
 await p.locator('input[name="start"]').fill('1898');
 await p.locator('input[name="end"]').fill('1898');
 await p.locator('input[name="find"]').first().click().catch(async()=>{ await p.locator('form').evaluate(f=>f.submit()); });
 await p.waitForTimeout(5000);
 console.log('URL',p.url()); console.log((await p.locator('body').innerText()).slice(-4000));
 await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
