const { chromium } = require('C:/Users/Quinn/HancockFamilyHistory/tools/node_modules/playwright');
(async()=>{
 const b = await chromium.launch({headless:true});
 const p = await b.newPage();
 await p.goto('https://www.jewishgen.org/databases/Hungary/',{waitUntil:'domcontentloaded',timeout:60000});
 await p.waitForTimeout(4000);
 const info = await p.evaluate(()=>Array.from(document.querySelectorAll('form input, form select, form button')).map(e=>({tag:e.tagName,type:e.type,id:e.id,name:e.name,value:e.value,placeholder:e.placeholder,text:(e.innerText||'').slice(0,40)})));
 console.log(JSON.stringify(info,null,1).slice(0,5000));
 await b.close();
})();
