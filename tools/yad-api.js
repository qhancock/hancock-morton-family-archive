const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 p.on('request', r=>{ if(r.url().includes('GetDataResults')) console.log('REQ',r.method(),r.url(),r.postData()?.slice(0,1500)); });
 p.on('response', async r=>{ if(r.url().includes('GetDataResults')){ const t=await r.text(); console.log('RESP',t.slice(0,1500)); }});
 await p.goto('https://collections.yadvashem.org/en/names',{waitUntil:'domcontentloaded',timeout:60000});
 await p.waitForTimeout(5000);
 // find inputs
 console.log('INPUTS', await p.locator('input').evaluateAll(els=>els.slice(0,15).map(e=>({name:e.name,id:e.id,ph:e.placeholder,type:e.type,cls:e.className}))));
 await p.locator('input').first().fill('Schonberger');
 await p.waitForTimeout(500);
 await p.locator('button').filter({hasText:/Search/i}).first().click().catch(e=>console.log('clickerr',e.message));
 await p.waitForTimeout(5000);
 console.log((await p.locator('body').innerText()).slice(0,2500));
 await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
