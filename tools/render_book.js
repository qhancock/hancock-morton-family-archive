const { chromium } = require('playwright');
const path = require('path');
(async()=>{
  const root = 'C:/Users/Quinn/HancockFamilyHistory';
  const browser = await chromium.launch({headless:true});
  const page = await browser.newPage();
  await page.goto('file:///' + root + '/site/book.html', {waitUntil:'load'});
  await page.waitForTimeout(1200);
  await page.pdf({path: root + '/Hancock_Morton_Family_History.pdf', format:'Letter', printBackground:true, preferCSSPageSize:false, margin:{top:'0',right:'0',bottom:'0',left:'0'}});
  await browser.close();
  console.log('PDF written');
})().catch(e=>{console.error(e);process.exit(1)});
