const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 await p.goto('https://collections.yadvashem.org/en/names',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(5000);
 console.log(await p.locator('input').evaluateAll(els=>els.slice(0,5).map(e=>({id:e.id,aria:e.getAttribute('aria-label'),ph:e.placeholder,formctrl:e.getAttribute('formcontrolname'),outer:e.outerHTML.slice(0,500)}))));
 console.log('BUTTONS', await p.locator('button').evaluateAll(els=>els.slice(0,20).map(e=>e.innerText.trim()).filter(Boolean)));
 // interact with 2nd field? let's find label text
 const html=await p.locator('body').innerHTML();
 const idx=html.indexOf('Last name or maiden name'); console.log(html.slice(idx-1500,idx+1500));
 await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
