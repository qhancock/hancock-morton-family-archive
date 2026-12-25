const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 p.on('response', async r=>{ const u=r.url(); if(/images|image|photo|arch1|yadvashem/i.test(u) && !/\.(js|css|svg|woff|ico)/.test(u)) console.log(r.status(),u.slice(0,250)); });
 await p.goto('https://collections.yadvashem.org/en/names/3916937',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(7000);
 // list img srcs
 console.log(await p.locator('img').evaluateAll(imgs=>imgs.map(i=>({src:i.src,alt:i.alt})).filter(x=>!x.src.includes('logo')&&!x.src.includes('icon'))));
 await b.close();
})();
