const { chromium } = require('playwright');
const ids=process.argv.slice(2);
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 for(const id of ids){
  await p.goto('https://collections.yadvashem.org/en/names/'+id,{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(4500);
  const txt=(await p.locator('body').innerText()).replace(/\n{3,}/g,'\n\n');
  console.log('\n\n========== '+id+' ==========\n'+txt.slice(0,6000));
 }
 await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
