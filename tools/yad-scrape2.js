const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch({headless:true}); const p=await b.newPage();
 await p.goto('https://collections.yadvashem.org/en/names',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(4000);
 await p.locator('input[formcontrolname="last_name"]').fill('Schonberger');
 await p.locator('input[formcontrolname="place"]').fill('Oradea'); await p.waitForTimeout(1000);
 await p.getByRole('button',{name:'Search',exact:true}).first().click(); await p.waitForTimeout(5000);
 for(let page=1;page<=2;page++){
  const rows=await p.locator('table tbody tr').evaluateAll(els=>els.map(e=>{const a=e.querySelector('a[href*="/names/"]'); return {text:e.innerText.replace(/\s+/g,' ').trim(),href:a?.getAttribute('href')};}));
  console.log('PAGE',page,JSON.stringify(rows,null,2));
  const next=p.locator('button.mat-mdc-paginator-navigation-next, button[aria-label*="Next"]').first();
  if(await next.count() && await next.isEnabled()){ await next.click(); await p.waitForTimeout(3500); } else break;
 }
 await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
