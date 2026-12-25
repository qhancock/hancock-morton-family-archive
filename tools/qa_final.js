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
  await page.waitForTimeout(1600);
  const shot=async n=>{ await page.waitForTimeout(700); await page.screenshot({path:root+'/site/screenshots/'+n+'.png'}); console.log('shot',n); };
  const clickNav=async label=>{ await page.locator('.nav-btn').filter({hasText:label}).first().click(); await page.waitForTimeout(800); };
  await shot('final-tree');
  // open Gregory via direct dispatch
  await page.evaluate(()=>{const el=document.querySelector('#treeViewport .fan-arc[data-person="I002"]'); const r=el.getBoundingClientRect(); el.dispatchEvent(new MouseEvent('click',{bubbles:true,clientX:r.x+40,clientY:r.y+80}));});
  await page.waitForTimeout(900); await shot('final-drawer');
  await page.keyboard.press('Escape'); await page.waitForTimeout(400);
  // Artifacts
  await clickNav('Artifacts'); await shot('final-artifacts');
  await page.locator('[data-artifact]').first().click(); await page.waitForTimeout(900); await shot('final-artifact-viewer');
  await page.keyboard.press('Escape'); await page.waitForTimeout(400);
  // Timeline
  await clickNav('Timeline'); await shot('final-timeline');
  // Places
  await clickNav('Places'); await shot('final-places');
  // Story
  await clickNav('Story'); await shot('final-story-cover');
  const ch2=page.locator('#storyToc [data-chapter="ch2"], .toc-item[data-chapter="ch2"]').first();
  if(await ch2.count()){ await ch2.click(); await page.waitForTimeout(800); await shot('final-story-ch2'); }
  console.log('story dock:', (await page.locator('body').innerText()).match(/(?:Cover|Ch\.)[^\n]*chapters/)?.[0]);
  // Evidence
  await page.locator('#evidenceOpen').click(); await page.waitForTimeout(800); await shot('final-evidence');
  await page.keyboard.press('Escape'); await page.waitForTimeout(400);
  // Search
  await page.locator('#searchOpen').click(); await page.waitForTimeout(400); await page.locator('#searchInput').fill('Madeleine'); await page.waitForTimeout(800); await shot('final-search');
  await page.keyboard.press('Escape'); await page.waitForTimeout(300);
  console.log('errors',JSON.stringify(errors));
  console.log('failed',JSON.stringify(failed));
  // Mobile
  const mp=await browser.newPage({viewport:{width:390,height:844}, deviceScaleFactor:1});
  const merr=[]; mp.on('pageerror',e=>merr.push(e.message)); mp.on('console',m=>{if(m.type()==='error')merr.push(m.text())});
  await mp.goto('file:///'+root+'/site/index.html',{waitUntil:'load'}); await mp.waitForTimeout(1400); await mp.screenshot({path:root+'/site/screenshots/final-m-tree.png'});
  await mp.locator('.nav-btn').filter({hasText:'Artifacts'}).first().click(); await mp.waitForTimeout(700); await mp.screenshot({path:root+'/site/screenshots/final-m-artifacts.png'});
  await mp.locator('.nav-btn').filter({hasText:'Story'}).first().click(); await mp.waitForTimeout(800); await mp.screenshot({path:root+'/site/screenshots/final-m-story.png'});
  console.log('mobile errors',JSON.stringify(merr));
  await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});
