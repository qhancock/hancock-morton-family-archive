const { chromium } = require('playwright');
(async()=>{
  const b = await chromium.launch({headless:true});
  const p = await b.newPage();
  p.on('response', async r => {
    const u=r.url();
    if(u.includes('ancestors.familysearch.org/service/')) {
      console.log('RESP',r.status(), u);
      try { const t=await r.text(); console.log(t.slice(0,1200)); } catch(e){}
    }
  });
  await p.goto('https://ancestors.familysearch.org/en/L1LP-74H/lajos-justus-1889-1944',{waitUntil:'domcontentloaded',timeout:60000});
  await p.waitForTimeout(8000);
  await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
