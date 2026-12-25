const { chromium } = require('playwright');
const queries=JSON.parse(require('fs').readFileSync(process.argv[2],'utf8').replace(/^\uFEFF/,''));
(async()=>{
 const b=await chromium.launch({headless:true});
 for(const q of queries){
  const p=await b.newPage();
  await p.goto('https://collections.yadvashem.org/en/names',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(3500);
  if(q.first) await p.locator('input[formcontrolname="first_name"]').fill(q.first);
  if(q.last) await p.locator('input[formcontrolname="last_name"]').fill(q.last);
  if(q.place) await p.locator('input[formcontrolname="place"]').fill(q.place);
  await p.waitForTimeout(800);
  await p.getByRole('button',{name:'Search',exact:true}).first().click(); await p.waitForTimeout(4500);
  console.log('\n### QUERY '+JSON.stringify(q));
  const summary=(await p.locator('body').innerText()).match(/\d+ Results[\s\S]{0,150}/); console.log(summary?summary[0].split('\n').slice(0,3).join(' '):'no summary');
  for(let page=1;page<=3;page++){
   const rows=await p.locator('table tbody tr').evaluateAll(els=>els.map(e=>{const a=e.querySelector('a[href*="/names/"]');return {t:e.innerText.replace(/\s+/g,' ').trim().replace(' add_circle_outline',''),u:a?.getAttribute('href')};}));
   for(const r of rows) console.log(r.t+' | '+r.u);
   const next=p.locator('button.mat-mdc-paginator-navigation-next').first();
   if(await next.count() && await next.isEnabled()){await next.click(); await p.waitForTimeout(2500);} else break;
  }
  await p.close();
 }
 await b.close();
})().catch(e=>{console.error(e);process.exit(1)});

