const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 await p.goto('https://collections.yadvashem.org/en/names',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(3500);
 // inspect the spouse field labels
 const fields=await p.locator('input[formcontrolname="value"]').evaluateAll(els=>els.map((e,i)=>({i,id:e.id,label:(document.querySelector('label[for="'+e.id+'"]')?.innerText||'').trim()})));
 console.log(fields);
 // spouse first name index 10? label
 const spouseFirst=fields.find(f=>/Spouse's First Name/.test(f.label));
 const spouseLast=fields.find(f=>/Spouse's Last Name/.test(f.label));
 if(spouseFirst) await p.locator('#'+spouseFirst.id).fill('Magda');
 if(spouseLast) await p.locator('#'+spouseLast.id).fill('Krausz');
 await p.locator('input[formcontrolname="place"]').fill('Oradea');
 await p.waitForTimeout(500);
 await p.getByRole('button',{name:'Search',exact:true}).first().click(); await p.waitForTimeout(5000);
 console.log((await p.locator('body').innerText()).match(/Results Regarding[^\n]*/g));
 console.log((await p.locator('body').innerText()).slice(-3500));
 await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
