const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage({viewport:{width:1440,height:900}});
 await p.goto('file:///C:/Users/Quinn/HancockFamilyHistory/site/index.html',{waitUntil:'load'}); await p.waitForTimeout(1200);
 console.log('views',await p.locator('[data-view]').evaluateAll(els=>els.map(e=>({tag:e.tagName,id:e.id,cls:e.className,view:e.dataset.view,text:(e.innerText||'').slice(0,30)}))));
 console.log('navbtns',await p.locator('.pill-nav button, nav button').evaluateAll(els=>els.slice(0,12).map(e=>({id:e.id,cls:e.className,view:e.dataset.view,text:(e.innerText||'').trim().slice(0,20)}))));
 console.log('topbtns',await p.locator('header button, button.search-trigger, button.evidence-trigger, #evidenceOpen, #searchOpen').evaluateAll(els=>els.slice(0,10).map(e=>({id:e.id,cls:e.className,text:(e.innerText||'').trim().slice(0,30)}))));
 await b.close();
})();
