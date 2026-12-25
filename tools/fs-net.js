const { chromium } = require('playwright');
(async()=>{
  const b = await chromium.launch({headless:true});
  const p = await b.newPage();
  p.on('response', async r => {
    const u=r.url();
    if(/api|service|tree|person|ancestor|graphql|json/i.test(u)) console.log(r.status(), u.slice(0,250));
  });
  await p.goto('https://ancestors.familysearch.org/en/L1LP-WRB/george-justus-1913-1995',{waitUntil:'domcontentloaded',timeout:60000});
  await p.waitForTimeout(8000);
  console.log('TEXT\n'+(await p.locator('body').innerText()).slice(0,7000));
  await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
