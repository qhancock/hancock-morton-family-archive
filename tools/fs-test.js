const { chromium } = require('playwright');
(async()=>{
  const b = await chromium.launch({headless:true});
  const p = await b.newPage();
  await p.goto('https://ancestors.familysearch.org/en/L1LP-74H/lajos-justus-1889-1944',{waitUntil:'domcontentloaded',timeout:60000});
  await p.waitForTimeout(8000);
  console.log((await p.locator('body').innerText()).slice(0,5000));
  await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
