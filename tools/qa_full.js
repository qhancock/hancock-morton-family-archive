const { chromium } = require('playwright');
(async()=>{
  const root='C:/Users/Quinn/HancockFamilyHistory';
  const browser=await chromium.launch({headless:true});
  const page=await browser.newPage({viewport:{width:1440,height:900}, deviceScaleFactor:1});
  const errors=[]; const failed=[];
  page.on('console', m=>{ if(m.type()==='error') errors.push(m.text()); });
  page.on('pageerror', e=>errors.push('PAGEERROR: '+e.message));
  page.on('requestfailed', r=>failed.push(r.url()+' :: '+(r.failure()?.errorText||'')));
  await page.goto('file:///'+root+'/site/index.html',{waitUntil:'load'});
  await page.waitForTimeout(1500);
  const shot=async n=>{ await page.waitForTimeout(700); await page.screenshot({path:root+'/site/screenshots/'+n+'.png'}); console.log('shot',n); };
  const clickNav=async label=>{ await page.locator('.nav-btn').filter({hasText:label}).first().click(); await page.waitForTimeout(700); };
  // Tree
  await shot('v-tree');
  // click a person on tree
  await page.locator('#treeViewport [data-person="I002"]').first().click({force:true}).catch(async()=>{ await page.locator('#treeViewport [data-person="I002"]').first().dispatchEvent('click'); });
  await page.waitForTimeout(900); await shot('v-person-drawer');
  await page.keyboard.press('Escape'); await page.waitForTimeout(500);
  // Artifacts
  await clickNav('Artifacts'); await shot('v-artifacts');
  const card=page.locator('#artifactGrid .artifact-card, .artifact-grid .artifact-card, [data-artifact]').first();
  console.log('cards', await page.locator('[data-artifact]').count());
  if(await page.locator('.artifact-card').count()) await page.locator('.artifact-card').first().click(); else await page.locator('[data-artifact]').first().click();
  await page.waitForTimeout(900); await shot('v-artifact-viewer');
  await page.keyboard.press('Escape'); await page.waitForTimeout(400);
  // Timeline
  await clickNav('Timeline'); await shot('v-timeline');
  // Places
  await clickNav('Places'); await shot('v-places');
  const mk=page.locator('.map-marker').first(); if(await mk.count()){ await mk.click({force:true}); await page.waitForTimeout(700); await shot('v-place-panel'); }
  // Story
  await clickNav('Story'); await shot('v-story');
  // Evidence
  await page.locator('#evidenceOpen').click(); await page.waitForTimeout(700); await shot('v-evidence');
  await page.keyboard.press('Escape'); await page.waitForTimeout(400);
  // Search
  await page.locator('#searchOpen').click(); await page.waitForTimeout(400); await page.locator('#searchInput').fill('Madeleine'); await page.waitForTimeout(700); await shot('v-search');
  await page.keyboard.press('Escape'); await page.waitForTimeout(300);
  console.log('errors',JSON.stringify(errors));
  console.log('failed',JSON.stringify(failed));
  // Mobile
  const mp=await browser.newPage({viewport:{width:390,height:844}, deviceScaleFactor:1});
  const merr=[]; mp.on('pageerror',e=>merr.push(e.message)); mp.on('console',m=>{if(m.type()==='error')merr.push(m.text())});
  await mp.goto('file:///'+root+'/site/index.html',{waitUntil:'load'}); await mp.waitForTimeout(1200); await mp.screenshot({path:root+'/site/screenshots/m-tree.png'});
  await mp.locator('.nav-btn').filter({hasText:'Artifacts'}).first().click(); await mp.waitForTimeout(700); await mp.screenshot({path:root+'/site/screenshots/m-artifacts.png'});
  await mp.locator('.nav-btn').filter({hasText:'Story'}).first().click(); await mp.waitForTimeout(700); await mp.screenshot({path:root+'/site/screenshots/m-story.png'});
  console.log('mobile errors',JSON.stringify(merr));
  await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});
