const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 await p.goto('https://collections.yadvashem.org/en/names',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(3500);
 const ins=await p.locator('input[formcontrolname], select[formcontrolname]').evaluateAll(els=>els.map(e=>({fc:e.getAttribute('formcontrolname'),tag:e.tagName,id:e.id,label:(document.querySelector('label[for="'+e.id+'"]')?.innerText||'').trim()})));
 console.log(JSON.stringify(ins,null,2));
 await b.close();
})();
