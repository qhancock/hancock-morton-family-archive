const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 p.on('request', r=>{ if(r.url().includes('GetDataResults')) console.log('REQ',r.url(),r.postData()?.slice(0,1000)); });
 p.on('response', async r=>{ if(r.url().includes('GetDataResults')){ const t=await r.text(); console.log('RESP',t.slice(0,2500)); }});
 await p.goto('https://collections.yadvashem.org/en/names',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(4000);
 await p.locator('input[formcontrolname="last_name"]').fill('Schonberger');
 await p.getByRole('button',{name:'Search',exact:true}).first().click();
 await p.waitForTimeout(6000);
 console.log((await p.locator('body').innerText()).slice(-4000));
 await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
