const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 await p.goto('https://www.freebmd.org.uk/cgi/search.pl',{waitUntil:'domcontentloaded',timeout:45000}); await p.waitForTimeout(2000);
 const forms=await p.locator('form').evaluateAll(fs=>fs.map(f=>({action:f.action,method:f.method,id:f.id})));
 console.log('FORMS', forms);
 const inputs=await p.locator('input:visible, select:visible').evaluateAll(els=>els.slice(0,35).map(e=>({tag:e.tagName,type:e.type,name:e.name,id:e.id,value:e.value,checked:e.checked})));
 console.log('INPUTS', inputs);
 await b.close();
})();
