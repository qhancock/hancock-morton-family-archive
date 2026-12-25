const { chromium } = require('playwright');
const ids=process.argv.slice(2);
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 for(const id of ids){
  let found=[];
  const handler=r=>{if(r.url().includes('assets.yadvashem.org/image/upload/t_f_image')) found.push(r.url().split('?')[0]);};
  p.on('response',handler);
  await p.goto('https://collections.yadvashem.org/en/names/'+id,{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(6500);
  console.log(id, [...new Set(found)].join(' | '));
  p.off('response',handler);
 }
 await b.close();
})();
