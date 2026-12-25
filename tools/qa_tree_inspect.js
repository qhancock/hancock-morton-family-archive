const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage({viewport:{width:1440,height:900}});
 await p.goto('file:///C:/Users/Quinn/HancockFamilyHistory/site/index.html',{waitUntil:'load'}); await p.waitForTimeout(1800);
 console.log('arcs',await p.locator('#treeViewport path').count(),'texts',await p.locator('#treeViewport text').count(),'labels',await p.locator('.fan-label').count());
 console.log(JSON.stringify(await p.evaluate(()=>{const r=e=>{if(!e)return null;const b=e.getBoundingClientRect();return {x:Math.round(b.x),y:Math.round(b.y),w:Math.round(b.width),h:Math.round(b.height)}}; const s=document.querySelector('#treeSvg'); const vp=s?.parentElement; return {svg:r(s),parent:r(vp),wrap:r(document.querySelector('#treeCanvas')),labels:[...document.querySelectorAll('.fan-label')].slice(0,8).map(t=>({t:t.textContent.slice(0,40),r:r(t),html:t.outerHTML.slice(0,200)}))};}),null,2));
 await b.close();
})();
