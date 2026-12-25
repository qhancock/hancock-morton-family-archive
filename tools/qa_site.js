const { chromium } = require('playwright');
const path = require('path');
(async()=>{
  const root='C:/Users/Quinn/HancockFamilyHistory';
  const browser=await chromium.launch({headless:true});
  const page=await browser.newPage({viewport:{width:1440,height:900}, deviceScaleFactor:1});
  const errors=[]; const failed=[];
  page.on('console', m=>{ if(m.type()==='error') errors.push(m.text()); });
  page.on('pageerror', e=>errors.push('PAGEERROR: '+e.message));
  page.on('requestfailed', r=>failed.push(r.url()+' :: '+(r.failure()?.errorText||'')));
  await page.goto('file:///'+root+'/site/index.html',{waitUntil:'load'});
  await page.waitForTimeout(2500);
  await page.screenshot({path:root+'/site/screenshots/qa-tree.png'});
  console.log('title',await page.title());
  console.log('errors',JSON.stringify(errors));
  console.log('failed',JSON.stringify(failed));
  console.log('body', (await page.locator('body').innerText()).slice(0,700));
  await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});
