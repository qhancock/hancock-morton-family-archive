const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 await p.goto('https://www.freecen.org.uk/',{waitUntil:'domcontentloaded',timeout:45000}); await p.waitForTimeout(3000);
 const ins=await p.locator('input,select,button').evaluateAll(els=>els.slice(0,30).map(e=>({tag:e.tagName,type:e.type,name:e.name,id:e.id,value:e.value,text:(e.innerText||'').trim().slice(0,40)})));
 console.log(ins);
 await b.close();
})();
