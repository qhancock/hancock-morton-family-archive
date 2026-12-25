const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage({viewport:{width:1400,height:1000}});
 const hits=[];
 p.on('response', async r=>{ try{ const ct=r.headers()['content-type']||''; if(/json|javascript/.test(ct) && /ancestry|search/i.test(r.url())){ const t=await r.text(); if(/Ahnfeldt|900191389|Montana/.test(t)){ hits.push({url:r.url(),status:r.status(),len:t.length,t:t.slice(0,20000)}); } } }catch(e){} });
 await p.goto('https://www.ancestry.com/search/?name=Clara_Ahnfeldt',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(8000);
 fs.writeFileSync('C:/Users/Quinn/AppData/Local/Temp/opencode/hancock-extra/ancestry_net.json', JSON.stringify(hits,null,1));
 console.log('hits',hits.length); for(const h of hits.slice(0,10)) console.log(h.url,h.len);
 await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
