const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch({headless:true});const p=await b.newPage();await p.goto('file:///C:/Users/Quinn/HancockFamilyHistory/site/index.html');await p.waitForTimeout(800);console.log(JSON.stringify(await p.evaluate(()=>window.FAMILY_DATA?.lines),null,2));await b.close();})();
