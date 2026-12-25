const { chromium } = require('C:/Users/Quinn/HancockFamilyHistory/tools/node_modules/playwright');
const fs = require('fs');
(async()=>{
 const b = await chromium.launch({headless:true});
 const p = await b.newPage({viewport:{width:1280,height:900}});
 const targets = [
  ['https://mrs-justus.muchloved.com','captures/muchloved_home.txt'],
  ['https://mrs-justus.muchloved.com/lifestories','captures/muchloved_lifestories.txt'],
  ['https://mrs-justus.muchloved.com/timeline','captures/muchloved_timeline.txt'],
  ['https://www.legacy.com/us/obituaries/tribnet/name/madeleine-justus-obituary?id=21065498','captures/legacy_madeleine_obit.txt'],
  ['https://www.findagrave.com/memorial/173752386/madeleine-joan-justus','captures/findagrave_madeleine.txt']
 ];
 for(const [url,out] of targets){
  try{
   await p.goto(url,{waitUntil:'domcontentloaded',timeout:60000});
   await p.waitForTimeout(4500);
   // scroll for lazy content
   for(let i=0;i<6;i++){ await p.mouse.wheel(0,1500); await p.waitForTimeout(700); }
   const txt = await p.locator('body').innerText();
   fs.writeFileSync(out, 'URL: '+p.url()+'\nTITLE: '+await p.title()+'\n\n'+txt, 'utf8');
   console.log('OK', url, txt.length, '->', out);
  }catch(e){ console.log('ERR', url, e.message.slice(0,150)); }
 }
 await b.close();
})();
