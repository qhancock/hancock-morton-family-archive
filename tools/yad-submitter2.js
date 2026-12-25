const { chromium } = require('playwright');
async function run(first,last){
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 await p.goto('https://collections.yadvashem.org/en/names',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(3000);
 await p.locator('input[aria-label="Submitter Last Name"], input#mat-input-serverApp15').fill(last).catch(async()=>{ await p.locator('input').nth(14).fill(last); });
 await p.locator('input#mat-input-serverApp16').fill(first);
 await p.waitForTimeout(500);
 await p.getByRole('button',{name:'Search',exact:true}).first().click(); await p.waitForTimeout(5000);
 console.log('\n### '+first+' '+last);
 console.log((await p.locator('body').innerText()).match(/Results Regarding[^\n]*/g));
 const has=await p.locator('text=Results Regarding Data Submitters').count();
 if(has){ await p.locator('text=Results Regarding Data Submitters').first().click(); await p.waitForTimeout(3000); const rows=await p.locator('table tbody tr').evaluateAll(els=>els.map(e=>e.innerText.replace(/\s+/g,' ').trim())); console.log(rows.slice(0,20).join('\n')); }
 await b.close();
}
(async()=>{ await run('Madeleine','Justus'); await run('Magda','Justus'); await run('Madeleine','Schonberger'); })();
