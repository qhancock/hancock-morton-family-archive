const { chromium } = require('playwright');
(async () => {
  const root = 'C:/Users/Quinn/HancockFamilyHistory';
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  const errors = [], failed = [];
  page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  page.on('pageerror', e => errors.push('PAGEERROR: ' + e.message));
  page.on('requestfailed', r => failed.push(r.url() + ' :: ' + (r.failure()?.errorText || '')));
  const failures = [];
  let total = 0;
  const check = (cond, msg) => { total++; if (!cond) failures.push(msg); console.log((cond ? 'PASS ' : 'FAIL ') + msg); };
  await page.goto('file:///' + root + '/site/index.html', { waitUntil: 'load' });
  await page.waitForTimeout(1800);

  // stats on tree page (25 Dec follow-up counts)
  const treeText = await page.locator('body').innerText();
  check(/PEOPLE\s+188/i.test(treeText), 'tree stats show 188 people');
  check(/SOURCES\s+149/i.test(treeText), 'tree stats show 149 sources');
  check(/PLACES\s+21/i.test(treeText), 'tree stats show 21 places');
  check(/GENERATIONS\s+14/i.test(treeText), 'tree stats show 14 generations');
  await page.screenshot({ path: root + '/site/screenshots/final-tree.png' });

  // Carl's drawer via deep link
  await page.goto('file:///' + root + '/site/index.html#person=I004', { waitUntil: 'load' });
  await page.waitForTimeout(1600);
  let t = await page.locator('body').innerText();
  check(/Dr\. David G\. Morton/.test(t) && /Goldie Jakubowitz Morton/.test(t), 'Carl drawer names parents David and Goldie');
  check(/Marian/.test(t) && /Hannah/.test(t), 'Carl drawer names sisters Marian and Hannah');
  check(/Goldstein/.test(t), 'Carl drawer mentions Goldstein surname');
  await page.screenshot({ path: root + '/site/screenshots/final-drawer.png' });
  const famTab = page.getByRole('button', { name: /^Family/ }).first();
  if (await famTab.count()) {
    await famTab.click(); await page.waitForTimeout(700);
    t = await page.locator('body').innerText();
    check(/Marian Morton/.test(t) && /Hannah Morton/.test(t), 'Carl Family tab lists Marian and Hannah');
    await page.screenshot({ path: root + '/site/screenshots/final-drawer-family.png' });
  }

  // John A. Hancock drawer (follow-up)
  await page.goto('file:///' + root + '/site/index.html#person=H_John', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/Thomas Tyley Hancock/.test(t) && /Maria Catherine Salsman/.test(t), 'John A. Hancock drawer names probable Nova Scotia parents');
  check(/Boston/.test(t) && /Nova Scotia/.test(t), 'John drawer keeps Boston vs Nova Scotia birthplace conflict visible');
  check(/MURDERED|murdered/.test(t) && /Forestvale|Forest Vale|Forest Vale/i.test(t), 'John drawer records murder and Forestvale burial');

  // Clara Ahnfeldt drawer (follow-up)
  await page.goto('file:///' + root + '/site/index.html#person=H_Clarabell', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/Riseberga/.test(t) && /probable/i.test(t), 'Clara drawer keeps Riseberga birth labelled probable');
  check(/Carl Ahnfeldt/.test(t) && /Anna Anderson/.test(t) && /Lindquist/.test(t), 'Clara drawer gives Carl Ahnfeldt and Anna Anderson and corrects Lindquist');
  check(/Steinbock/.test(t) && /Bellingham/.test(t), 'Clara drawer records Steinbock marriages and Bellingham remarriage');

  // David Morton drawer (follow-up)
  await page.goto('file:///' + root + '/site/index.html#person=M_David', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/S\.S\. Finland/.test(t) && /Mordka/.test(t), 'David drawer records 1921 S.S. Finland arrival as Mordka');
  check(/Morton David Goldstein/.test(t) && /Windsor/.test(t), 'David drawer records 1926 naturalization name and 1932 Windsor marriage');
  check(/first cousins/i.test(t) && /probable|probably/i.test(t), 'David drawer labels first-cousin link probable');

  // Hannah Goldstein drawer (probable sibling)
  await page.goto('file:///' + root + '/site/index.html#person=M_HannahG', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/Mordechai David/.test(t) && /Abraham/.test(t) && /probable|probably/i.test(t), 'Hannah drawer names Mordechai David and probable brother Abraham');
  await page.goto('file:///' + root + '/site/index.html#person=M_Dora', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/Yisrael Baruch/.test(t) && /unlinked/.test(t), 'Dora drawer names Yisrael Baruch and keeps Holocaust candidates unlinked only');

  // Lipscombe drawers
  await page.goto('file:///' + root + '/site/index.html#person=H_Charles', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/Bromes Lipscombe/.test(t) && /Frederick George Lipscomb/.test(t) && /Mary Ann Wild Law/.test(t), 'Charles Lipscombe drawer names parents');
  check(/Bromer/.test(t) && /1953/.test(t), 'Charles Lipscombe drawer records 1953 death and Bromer/Bromes variant');
  await page.goto('file:///' + root + '/site/index.html#person=H_Sarah', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/William Burgess/.test(t) && /Edith Short/.test(t) && /William Dawe/.test(t), 'Sarah Burgess drawer keeps William Henry vs William Dawe conflict');
  await page.goto('file:///' + root + '/site/index.html#person=H_Winifred', { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  t = await page.locator('body').innerText();
  check(/Leo Fix/.test(t) && /Charles Lipscombe/.test(t) && /Sarah Anne Lipscombe/.test(t), 'Winifred drawer records Leo Fix marriage with parents as witnesses');

  // New artifact viewers — 1950 census and Clara death certificate (existing) plus follow-up artifacts
  await page.goto('file:///' + root + '/site/index.html#artifact=a_1950_morton_census', { waitUntil: 'load' });
  await page.waitForTimeout(1800);
  t = await page.locator('body').innerText();
  check(/1950 census of the David Morton household/.test(t), 'artifact viewer opens the 1950 Morton census');
  check(/18317 Sorrento/.test(t) && /physician/i.test(t), 'census artifact shows transcription details');
  await page.screenshot({ path: root + '/site/screenshots/final-artifact-viewer.png' });
  await page.keyboard.press('Escape'); await page.waitForTimeout(500);

  await page.goto('file:///' + root + '/site/index.html#artifact=a_clara_steinbock_death', { waitUntil: 'load' });
  await page.waitForTimeout(1800);
  t = await page.locator('body').innerText();
  check(/Steinbock/.test(t) && /1876/.test(t) && /TRANSCRIPTION/i.test(t), 'Clara Steinbock death certificate artifact opens');
  await page.screenshot({ path: root + '/site/screenshots/final-artifact-clara.png' });
  await page.keyboard.press('Escape'); await page.waitForTimeout(400);

  const artifactCases = [
    ['a_john_hancock_death_1909', [/John A\. Hancock/, /Boston/, /Miner/, /TRANSCRIPTION/i], 'John A. Hancock 1909 death certificate'],
    ['a_john_hancock_headstone', [/DEC\. 14, 1860/, /JAN\. 16, 1909/, /Lakeside 64/i], 'John A. Hancock headstone'],
    ['a_hancock_kings_county_clipping', [/Kings County Man/, /Greenwich/, /White Rock/, /decoy/i], 'Kings County 1909 newspaper clipping'],
    ['a_hancock_ahnfeldt_marriage_1898', [/John A\. Hancock/, /Clara Ahnfeldt/, /Anna Anderson/, /8 June 1898|June 1898/i], '1898 Silver Bow marriage record'],
    ['a_steinbock_hancock_marriage_1909', [/Carl Ahnfeldt/, /Anna Anderson/, /17 August 1909|18 September 1909/], '1909 Lewis and Clark Steinbock marriage record'],
    ['a_steinbock_remarriage_1918', [/Harry C\. Steinbock/, /Clara Belle Hancock/, /17 June 1918/], '1918 Whatcom remarriage certificate'],
    ['a_charles_lipscombe_death_1953', [/Sewing Machine Mechanic/, /Mary Ann Law/, /30 August 1869/], 'Charles Lipscombe 1953 death certificate'],
    ['a_sarah_lipscombe_death_1945', [/Sarah Ann Lipscombe/, /Edith Short/, /22 August 1870/], 'Sarah Lipscombe 1945 death certificate'],
    ['a_winifred_lipscombe_fix_marriage_1926', [/Winifred Geraldine Lipscombe/, /Sarah Anne Lipscombe/, /97094/], 'Winifred Lipscombe–Leo Fix 1926 marriage certificate'],
    ['a_israel_goldstein_gravestone', [/ISRAEL GOLDSTEIN/, /Moshe Aharon/, /AGE 70/], 'Israel Goldstein gravestone'],
    ['a_hannah_goldstein_gravestone', [/HANNAH GOLDSTEIN/, /Mordechai David/, /AGE 62/], 'Hannah Goldstein gravestone'],
    ['a_abraham_dora_jakubowitz_gravestone', [/ABRAHAM/, /DORA/, /Mordechai David/, /Yisrael Baruch/], 'Abraham and Dora Jakubowitz gravestone'],
  ];
  for (const [aid, res, label] of artifactCases) {
    await page.goto('file:///' + root + '/site/index.html#artifact=' + aid, { waitUntil: 'load' });
    await page.waitForTimeout(1300);
    t = await page.locator('body').innerText();
    check(res.every(rx => rx.test(t)), 'artifact viewer opens ' + label);
    if (aid === 'a_john_hancock_death_1909') await page.screenshot({ path: root + '/site/screenshots/final-artifact-hancock.png' });
    if (aid === 'a_abraham_dora_jakubowitz_gravestone') await page.screenshot({ path: root + '/site/screenshots/final-artifact-gravestones.png' });
    await page.keyboard.press('Escape'); await page.waitForTimeout(350);
  }

  // Timeline sorted ascending
  await page.goto('file:///' + root + '/site/index.html#timeline', { waitUntil: 'load' });
  await page.waitForTimeout(1600);
  const years = await page.locator('.t-year, .t-ghost, .t-event').evaluateAll(els => els.map(e => (e.innerText || '').match(/\b(1[5-9]\d\d|20\d\d)\b/)?.[1]).filter(Boolean).map(Number));
  const sorted = years.every((v, i, a) => i === 0 || a[i - 1] <= v);
  check(years.length >= 40, 'timeline renders many events (' + years.length + ')');
  check(sorted, 'timeline events are in ascending year order');
  t = await page.locator('body').innerText();
  check(/The Mortons at 18317 Sorrento, Detroit/.test(t), 'timeline contains the 1950 Morton census event');
  check(/John A\. Hancock is murdered in Helena/.test(t), 'timeline contains the 1909 Hancock murder event');
  check(/Hannah Goldstein and eight children arrive/.test(t), 'timeline contains the 1921 S.S. Finland arrival event');
  check(/David Morton marries Goldye Jakubowitz in Windsor/.test(t), 'timeline contains the 1932 Windsor marriage event');
  await page.screenshot({ path: root + '/site/screenshots/final-timeline.png', fullPage: false });

  // Story chapters
  await page.goto('file:///' + root + '/site/index.html#story/ch1', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  check(/Riseberga/.test(t) && /Thomas Tyley Hancock/.test(t), 'story chapter 1 carries Nova Scotia and Riseberga evidence');
  check(/Charles Bromes Lipscombe/.test(t) && /White Rock/.test(t), 'story chapter 1 carries Lipscombe parents and 1909 newspaper clue');
  check(!/the marriage details remain a lead/.test(t), 'story chapter 1 drops the old derivative-only marriage statement');
  await page.screenshot({ path: root + '/site/screenshots/final-story-ch1.png' });

  await page.goto('file:///' + root + '/site/index.html#story/ch5', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  check(/Goldie Jakubowitz Morton/.test(t) && /Częstochowa/.test(t), 'story chapter 5 carries the Goldstein/Jakubowitz narrative');
  check(/S\.S\. Finland/.test(t) && /Mordka/.test(t) && /Morton David Goldstein/.test(t), 'story chapter 5 carries 1921 arrival, Mordka and 1926 declaration');
  check(/16 August 1932/.test(t) && /Windsor/.test(t), 'story chapter 5 carries 1932 Windsor marriage');
  check(/first cousins/.test(t) && /medium-high/.test(t), 'story chapter 5 labels David-Goldie as probably first cousins');
  check(/unlinked leads only/.test(t) && /not as family members/.test(t), 'story chapter 5 keeps Holocaust candidates unlinked');
  await page.screenshot({ path: root + '/site/screenshots/final-story-ch5.png' });

  await page.goto('file:///' + root + '/site/index.html#story/ch7', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  check(/Riseberga/.test(t) && /Mordechai David/.test(t) && /Windsor/.test(t), 'story chapter 7 names Riseberga, Mordechai David and Windsor');
  check(/Portland, Maine/.test(t) && /S\.S\. Finland/.test(t), 'story chapter 7 carries the Lipscombe and Goldstein crossings');

  await page.goto('file:///' + root + '/site/index.html#story/ch8', { waitUntil: 'load' });
  await page.waitForTimeout(1700);
  t = await page.locator('body').innerText();
  check(/unlinked leads only/.test(t) && /DDSS/.test(t), 'story chapter 8 explains new sources and unlinked Holocaust leads');
  check(!/when David arrived and naturalized/.test(t), 'story chapter 8 drops the resolved arrival/naturalization question');

  // Places: new places present in the list/panel
  await page.goto('file:///' + root + '/site/index.html#places', { waitUntil: 'load' });
  await page.waitForTimeout(1600);
  t = await page.locator('body').innerText();
  check(/Częstochowa/.test(t) && /Toronto/.test(t), 'places view includes Częstochowa and Toronto');
  check(/Wolfville/.test(t) && /Riseberga/.test(t) && /Windsor/.test(t), 'places view includes Wolfville, Riseberga and Windsor');
  await page.screenshot({ path: root + '/site/screenshots/final-places.png' });

  // Evidence panel counts
  await page.locator('#evidenceOpen').click(); await page.waitForTimeout(900);
  t = await page.locator('body').innerText();
  check(/Sources/.test(t) && /\b149\b/.test(t), 'Sources panel shows 149 sources');
  check(/X88|Yad Vashem searches and unlinked Holocaust candidate clusters/.test(t), 'Sources panel lists the new follow-up sources');
  await page.keyboard.press('Escape'); await page.waitForTimeout(400);

  // book.html
  const bp = await browser.newPage({ viewport: { width: 1200, height: 900 } });
  const berr = [];
  bp.on('console', m => { if (m.type() === 'error') berr.push(m.text()); });
  bp.on('pageerror', e => berr.push('PAGEERROR: ' + e.message));
  await bp.goto('file:///' + root + '/site/book.html', { waitUntil: 'load' });
  await bp.waitForTimeout(1500);
  const bt = await bp.locator('body').innerText();
  check(/Goldie Jakubowitz Morton/.test(bt) && /Częstochowa/.test(bt), 'book.html includes the Morton/Goldstein story');
  check(/Riseberga/.test(bt) && /S\.S\. Finland/.test(bt) && /Windsor/.test(bt), 'book.html includes the follow-up evidence');
  check(berr.length === 0, 'book.html has zero console/page errors');
  await bp.close();

  // Mobile smoke
  const mp = await browser.newPage({ viewport: { width: 390, height: 844 } });
  const merr = [];
  mp.on('pageerror', e => merr.push(e.message));
  mp.on('console', m => { if (m.type() === 'error') merr.push(m.text()); });
  await mp.goto('file:///' + root + '/site/index.html', { waitUntil: 'load' });
  await mp.waitForTimeout(1500);
  const overflow = await mp.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
  check(overflow <= 1, 'mobile has no horizontal overflow (' + overflow + ')');
  await mp.screenshot({ path: root + '/site/screenshots/final-m-tree.png' });
  await mp.close();

  check(errors.length === 0, 'desktop zero console/page errors: ' + JSON.stringify(errors.slice(0, 3)));
  check(failed.length === 0, 'desktop zero failed requests: ' + JSON.stringify(failed.slice(0, 3)));
  check(merr.length === 0, 'mobile zero console/page errors');
  console.log('EXTRA QA CHECKS:', total, 'FAILURES:', failures.length);
  if (failures.length) console.log(JSON.stringify(failures, null, 2));
  await browser.close();
  process.exit(failures.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
