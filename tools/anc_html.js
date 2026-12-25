const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage({viewport:{width:1400,height:1000}});
 await p.goto('https://www.ancestry.com/search/?name=Clara_Ahnfeldt',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(8000);
 const html=await p.content(); fs.writeFileSync('C:/Users/Quinn/AppData/Local/Temp/opencode/hancock-extra/ancestry_clara.html',html);
 console.log('len',html.length,'idx',html.indexOf('900191389'));
 const idx=html.indexOf('900191389'); console.log(html.slice(Math.max(0,idx-1500),idx+3000));
 await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
