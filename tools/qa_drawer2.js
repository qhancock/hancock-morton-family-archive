const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage({viewport:{width:1440,height:900}});
 const errs=[]; p.on('pageerror',e=>errs.push(e.message));
 await p.goto('file:///C:/Users/Quinn/HancockFamilyHistory/site/index.html',{waitUntil:'load'}); await p.waitForTimeout(1000);
 console.log('arcs',await p.locator('.fan-arc[data-person]').count(), 'I002', await p.locator('.fan-arc[data-person="I002"]').count());
 await p.locator('.fan-arc[data-person="I002"]').first().click({force:true});
 await p.waitForTimeout(1200); await p.screenshot({path:'C:/Users/Quinn/HancockFamilyHistory/site/screenshots/qa-drawer2.png'});
 console.log('drawer visible',await p.locator('.drawer, #personDrawer, [class*=drawer]').count(), 'errs',errs);
 console.log((await p.locator('body').innerText()).slice(-1200));
 await b.close();
})();
