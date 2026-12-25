const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage({viewport:{width:1440,height:900}});
 await p.goto('file:///C:/Users/Quinn/HancockFamilyHistory/site/index.html',{waitUntil:'load'}); await p.waitForTimeout(1500);
 console.log(JSON.stringify(await p.evaluate(()=>{const gs=[...document.querySelectorAll('.fan-label')]; return {n:gs.length, shown:gs.filter(g=>g.style.display!=='none').length, sample:gs.slice(0,6).map(g=>({disp:g.style.display,arc:g.getAttribute('data-arc'),fs:g.getAttribute('data-fs'),tr:g.getAttribute('transform'),html:g.outerHTML.slice(0,260)}))};}),null,2));
 await b.close();
})();
