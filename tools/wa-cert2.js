const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 await p.goto('https://digitalarchives.wa.gov/Record/View/6DC8C64D6613650EF3CF947C03A73EDC',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(7000);
 const as=await p.locator('a').evaluateAll(as=>as.filter(a=>/Download|PDF|View/.test(a.innerText)).map(a=>({t:a.innerText.trim(),h:a.href,onclick:a.getAttribute('onclick'),id:a.id})));
 console.log(JSON.stringify(as,null,2));
 // click View/Download PDF and capture popup/request
 p.on('popup', async pu=>{console.log('POPUP',pu.url()); await pu.waitForTimeout(3000); console.log('popupurl',pu.url());});
 p.on('response', r=>{if(/pdf|download/i.test(r.url())) console.log('RESP',r.status(),r.url());});
 const el=p.getByText('View / Download PDF',{exact:true}).first();
 console.log('count',await el.count());
 await el.click().catch(e=>console.log('clickerr',e.message.slice(0,200)));
 await p.waitForTimeout(5000);
 console.log('pages',b.contexts()[0].pages().map(x=>x.url()));
 await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
