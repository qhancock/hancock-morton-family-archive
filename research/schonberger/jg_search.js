const { chromium } = require('C:/Users/Quinn/HancockFamilyHistory/tools/node_modules/playwright');
const fs = require('fs');
(async()=>{
 const terms = JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
 const outPrefix = process.argv[3] || 'jg';
 const b = await chromium.launch({headless:true});
 for(let ti=0; ti<terms.length; ti++){
  const term = terms[ti];
  const p = await b.newPage();
  try{
   await p.goto('https://www.jewishgen.org/databases/Hungary/',{waitUntil:'domcontentloaded',timeout:60000});
   await p.waitForTimeout(3000);
   await p.locator('#SRCH1').fill(term);
   await p.locator('#SearchButton').click();
   await p.waitForTimeout(7000);
   const txt = await p.locator('body').innerText();
   fs.writeFileSync(`${outPrefix}_${ti}.txt`, 'TERM: '+term+'\nURL: '+p.url()+'\n\n'+txt, 'utf8');
   console.log('\n### TERM '+term+' url='+p.url()+' len='+txt.length);
   // print compact lines with matches
   const lines = txt.split('\n').map(s=>s.trim()).filter(s=>s.length>2);
   console.log(lines.slice(0,70).join('\n').slice(0,3500));
  }catch(e){ console.log('ERR', term, e.message.slice(0,150)); }
  await p.close();
 }
 await b.close();
})();
