const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage({viewport:{width:1440,height:900}});
 const errs=[]; p.on('pageerror',e=>errs.push(e.message));
 await p.goto('file:///C:/Users/Quinn/HancockFamilyHistory/site/index.html'); await p.waitForTimeout(1000);
 await p.evaluate(()=>{const el=document.querySelector('#treeViewport .fan-arc[data-person="I002"]'); const r=el.getBoundingClientRect(); el.dispatchEvent(new MouseEvent('click',{bubbles:true,clientX:r.x+r.width/2,clientY:r.y+r.height/2}));});
 await p.waitForTimeout(1000);
 console.log('hash',await p.evaluate(()=>location.hash)); console.log('drawer',await p.locator('.person-drawer.open, .drawer.open, #personDrawer.open, [class*="drawer"].is-open').count()); console.log('body end', (await p.locator('body').innerText()).slice(-500));
 await p.screenshot({path:'C:/Users/Quinn/HancockFamilyHistory/site/screenshots/qa-drawer3.png'});
 console.log('errs',errs);
 await b.close();
})();
