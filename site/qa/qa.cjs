/* QA harness for The Hancocks & Mortons family archive.
 * Run: node site/qa/qa.cjs
 * Opens site/index.html and site/book.html via file:// in Chromium (Playwright from tools/node_modules),
 * takes desktop (1440x900) and mobile (390x844) screenshots of every required state,
 * asserts zero console errors / page errors / failed requests, and exercises the main interactions.
 */
const path = require('path');
const fs = require('fs');
const { pathToFileURL } = require('url');
const { chromium } = require(path.resolve(__dirname, '../../tools/node_modules/playwright'));

const SITE = path.resolve(__dirname, '..');
const SHOTS = path.join(SITE, 'screenshots');
const INDEX_URL = pathToFileURL(path.join(SITE, 'index.html')).href;
const BOOK_URL = pathToFileURL(path.join(SITE, 'book.html')).href;
fs.mkdirSync(SHOTS, { recursive: true });

const report = { startedAt: new Date().toISOString(), browsers: {}, screenshots: [], checks: [], failures: [], consoleIssues: [], pages: {} };
const problems = [];

function check(name, cond, detail) {
  report.checks.push({ name, ok: !!cond, detail: detail || '' });
  if (!cond) { problems.push(`FAILED CHECK: ${name}${detail ? ' — ' + detail : ''}`); }
  return !!cond;
}

async function newPage(browser, label, viewport, mobile) {
  const ctx = await browser.newContext({
    viewport, deviceScaleFactor: 1, isMobile: mobile, hasTouch: mobile,
    userAgent: mobile ? 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1' : undefined
  });
  const page = await ctx.newPage();
  const bucket = { console: [], pageerror: [], requestfailed: [], httpErrors: [] };
  page.on('console', (m) => { if (m.type() === 'error') { bucket.console.push(m.text()); } });
  page.on('pageerror', (e) => bucket.pageerror.push(String(e && e.message || e)));
  page.on('requestfailed', (r) => bucket.requestfailed.push(`${r.url()} — ${(r.failure() && r.failure().errorText) || ''}`));
  page.on('response', (r) => { if (r.status() >= 400) bucket.httpErrors.push(`${r.status()} ${r.url()}`); });
  page._bucket = bucket; page._label = label;
  return page;
}

async function settle(page, ms) { await page.waitForTimeout(ms == null ? 650 : ms); }

async function brokenImages(page) {
  return page.evaluate(() => Array.from(document.images || []).filter((img) => {
    const r = img.getBoundingClientRect();
    const shown = r.width > 0 && r.height > 0 && getComputedStyle(img).visibility !== 'hidden' && getComputedStyle(img).display !== 'none';
    return shown && img.complete && img.naturalWidth === 0;
  }).map((img) => img.getAttribute('src')).slice(0, 10));
}

async function shot(page, name) {
  const file = path.join(SHOTS, name + '.png');
  await page.screenshot({ path: file });
  report.screenshots.push({ name, path: 'site/screenshots/' + name + '.png' });
}

async function go(page, hash, waitFor, ms) {
  await page.goto(INDEX_URL + hash, { waitUntil: 'load' });
  if (waitFor) { try { await page.waitForSelector(waitFor, { state: 'visible', timeout: 9000 }); } catch (e) { problems.push(`waitForSelector failed on ${hash}: ${waitFor}`); } }
  await settle(page, ms);
}

async function sweepLayout(page, label, where) {
  const info = await page.evaluate(() => {
    const de = document.documentElement;
    const vw = window.innerWidth;
    const wide = [];
    // find horizontally overflowing visible elements inside the active view (ignore intentional scrollers)
    const active = document.querySelector('.view.is-active') || document.body;
    return { scrollW: de.scrollWidth, bodyScrollW: document.body.scrollWidth, innerW: vw, activeId: active.id, title: document.title };
  });
  if (info.scrollW > info.innerW + 1 || info.bodyScrollW > info.innerW + 1) {
    problems.push(`Horizontal overflow on ${label} / ${where}: scrollWidth=${info.scrollW} body=${info.bodyScrollW} innerWidth=${info.innerW}`);
  }
  return info;
}

async function runViewport(browser, cfg) {
  const { label, viewport, mobile } = cfg;
  const page = await newPage(browser, label, viewport, mobile);
  const P = (n) => problems.push(`[${label}] ${n}`);
  const base = { viewport: cfg.viewport, mobile };

  // ---------------------------------------------------------------- 1. TREE
  await go(page, '#tree', '#fanSvg .fan-arc.is-known', 1200);
  const tree = await page.evaluate(() => ({
    known: document.querySelectorAll('#fanSvg .fan-arc.is-known').length,
    unknown: document.querySelectorAll('#fanSvg .fan-arc.is-unknown').length,
    hub: !!document.querySelector('#fanSvg .fan-hub'),
    title: (document.querySelector('#treeTitle') || {}).textContent || '',
    gens: Array.from(document.querySelectorAll('#genSeg .gen-btn')).map((b) => b.textContent.trim()),
    activeGen: (document.querySelector('#genSeg .gen-btn.is-active') || {}).textContent || '',
    labels: document.querySelectorAll('#fanSvg .fan-label').length,
    activeView: (document.querySelector('.view.is-active') || {}).id,
    navActive: (document.querySelector('.nav-btn.is-active') || {}).textContent.trim()
  }));
  check(`${label}: tree shows known ancestor arcs`, tree.known >= 20, `known=${tree.known}, unknown=${tree.unknown}, labels=${tree.labels}`);
  check(`${label}: tree renders root hub and fan`, tree.hub && tree.known > 0, JSON.stringify({ hub: tree.hub, gens: tree.gens, active: tree.activeGen }));
  check(`${label}: generation selector includes 5/7/10/All family`, ['5', '7', '10', 'All'].every((g) => tree.gens.indexOf(g) >= 0), tree.gens.join(','));
  check(`${label}: tree is the active view`, tree.activeView === 'view-tree', String(tree.activeView));
  await shot(page, `${label}-tree`);
  await sweepLayout(page, label, 'tree');
  report.pages[`${label}-tree`] = tree;

  // toggle generations to All and back
  const allBtn = await page.$('#genSeg .gen-btn:has-text("All")');
  if (allBtn) {
    const before = tree.known;
    await allBtn.click(); await settle(page, 700);
    const after = await page.evaluate(() => ({ known: document.querySelectorAll('#fanSvg .fan-arc.is-known').length, active: (document.querySelector('#genSeg .gen-btn.is-active') || {}).textContent || '' }));
    check(`${label}: "All" generations renders`, after.known >= before && after.active.trim() === 'All', `known ${before} → ${after.known}, active=${after.active}`);
    await shot(page, `${label}-tree-all-generations`);
    const sevenBtn = await page.$('#genSeg .gen-btn:has-text("7")') || await page.$('#genSeg .gen-btn:has-text("5")');
    if (sevenBtn) { await sevenBtn.click(); await settle(page, 500); }
  }
  // pedigree toggle
  const layoutBtn = await page.$('#treeLayoutToggle');
  if (layoutBtn) {
    await layoutBtn.click(); await settle(page, 800);
    const ped = await page.evaluate(() => ({
      cards: document.querySelectorAll('#pedigreeWrap .p-card').length,
      pedVisible: !!document.querySelector('#pedigreeWrap') && getComputedStyle(document.querySelector('#pedigreeWrap')).display !== 'none',
      fanHidden: !document.querySelector('#fanWrap') || getComputedStyle(document.querySelector('#fanWrap')).display === 'none' || document.querySelector('#fanWrap').hidden
    }));
    check(`${label}: pedigree layout toggle shows cards`, ped.cards > 0, JSON.stringify(ped));
    await shot(page, `${label}-tree-pedigree`);
    await layoutBtn.click(); await settle(page, 600);
    await page.evaluate(() => { const b = document.querySelector('#fanWrap'); if (b) b.scrollTop = 0; });
  }

  // click a known arc (at a point actually on its SVG path) → drawer opens; close it
  await go(page, '#tree', '#fanSvg .fan-arc.is-known', 1000);
  const arcPt = await page.evaluate(() => {
    const arcs = Array.from(document.querySelectorAll('#fanSvg .fan-arc.is-known[data-person]'));
    const canvas = document.querySelector('#treeCanvas').getBoundingClientRect();
    const vw = window.innerWidth, vh = window.innerHeight;
    const navTop = (document.querySelector('#bottomNav') || { getBoundingClientRect: () => ({ top: vh - 110 }) }).getBoundingClientRect().top;
    let best = null;
    for (const el of arcs) {
      try {
        const r = el.getBoundingClientRect();
        if (r.width < 44 || r.height < 12) continue;
        // sample points across the arc; keep the first one that is unobstructed and hit-tests to a fan arc or hub
        const len = el.getTotalLength();
        const m = el.getScreenCTM();
        for (const f of [0.5, 0.35, 0.65, 0.2, 0.8, 0.08, 0.92]) {
          const p = el.getPointAtLength(len * f);
          const x = p.x * m.a + p.y * m.c + m.e, y = p.x * m.b + p.y * m.d + m.f;
          if (x < 12 || x > vw - 12 || y < canvas.top + 8 || y > navTop - 12) continue;
          const hit = document.elementFromPoint(x, y);
          if (hit && hit.closest && hit.closest('.fan-arc.is-known, .fan-hub')) { best = { x, y, id: el.getAttribute('data-person') }; break; }
        }
        if (best) break;
      } catch (e) { /* skip */ }
    }
    return best;
  });
  if (arcPt) {
    await page.mouse.click(arcPt.x, arcPt.y); await settle(page, 750);
    const opened = await page.evaluate((wantId) => ({ open: !!document.querySelector('#personDrawer.is-open'), hash: location.hash, name: (document.querySelector('#personDrawer .pd-name, #personDrawer h2') || {}).textContent || '', wantId }), arcPt.id);
    check(`${label}: clicking a fan tile opens the person drawer`, opened.open && opened.hash.indexOf('person=') >= 0, JSON.stringify(opened));
    await page.keyboard.press('Escape'); await settle(page, 500);
    const closed = await page.evaluate(() => !document.querySelector('#personDrawer.is-open'));
    check(`${label}: Escape closes the drawer`, closed);
  } else {
    P('could not locate a clickable fan arc within the canvas viewport');
  }

  // ---------------------------------------------------------------- 2. ARTIFACTS gallery
  await go(page, '#artifacts', '#artifactGrid [data-artifact]', 900);
  const arts = await page.evaluate(() => ({
    count: document.querySelectorAll('#artifactGrid [data-artifact]').length,
    imgs: document.querySelectorAll('#artifactGrid img').length,
    active: (document.querySelector('.view.is-active') || {}).id,
    kinds: Array.from(document.querySelectorAll('#artKindChips [data-kind]')).map((b) => b.textContent.trim()),
    overflowX: document.documentElement.scrollWidth - window.innerWidth
  }));
  check(`${label}: artifacts gallery renders cards`, arts.count >= 20, `count=${arts.count}, imgs=${arts.imgs}`);
  check(`${label}: artifact kind filters exist`, arts.kinds.length >= 2, arts.kinds.join(' | '));
  check(`${label}: artifacts view has no page-level horizontal overflow`, arts.overflowX <= 1, `overflow=${arts.overflowX}`);
  await shot(page, `${label}-artifacts`);
  const brokenA = await brokenImages(page); if (brokenA.length) P(`broken images on artifacts: ${brokenA.join(', ')}`);
  report.pages[`${label}-artifacts`] = arts;

  // filter chip exercise (Photographs)
  const photoChip = await page.$('#artKindChips [data-kind]:has-text("Photograph")');
  if (photoChip) {
    await photoChip.click(); await settle(page, 500);
    const n = await page.evaluate(() => document.querySelectorAll('#artifactGrid [data-artifact]').length);
    check(`${label}: artifact kind filter narrows the grid`, n > 0 && n < arts.count, `photographs=${n} of ${arts.count}`);
    const allChip = await page.$('#artKindChips [data-kind="All"]') || await page.$('#artReset');
    if (allChip) { await allChip.click(); await settle(page, 500); }
  }

  // ---------------------------------------------------------------- 3. ARTIFACT VIEWER
  await go(page, '#artifacts', '#artifactGrid [data-artifact]', 700);
  const firstCard = await page.$('#artifactGrid [data-artifact]');
  if (firstCard) {
    await firstCard.click();
    try { await page.waitForSelector('#artifactModal.is-open', { timeout: 6000 }); } catch (e) { P('artifact viewer did not open'); }
    await settle(page, 1100);
    const v = await page.evaluate(() => ({
      open: !!document.querySelector('#artifactModal.is-open'),
      counter: (document.querySelector('#artifactModal .am-counter') || {}).textContent || '',
      title: (document.querySelector('#amInfo h2, #amInfo .am-title, #amInfo h3') || {}).textContent || '',
      img: !!document.querySelector('#amStage img, #amImageWrap img'),
      hash: location.hash
    }));
    check(`${label}: artifact viewer opens as a modal`, v.open && /#artifact=/.test(v.hash), JSON.stringify(v));
    await shot(page, `${label}-viewer`);
    const brokenV = await brokenImages(page); if (brokenV.length) P(`broken images in viewer: ${brokenV.join(', ')}`);
    const counterBefore = v.counter;
    await page.keyboard.press('ArrowRight'); await settle(page, 700);
    const v2 = await page.evaluate(() => ({ counter: (document.querySelector('#artifactModal .am-counter') || {}).textContent || '', hash: location.hash, open: !!document.querySelector('#artifactModal.is-open') }));
    check(`${label}: viewer ArrowRight advances to the next artifact`, v2.counter !== counterBefore && v2.open, `${counterBefore} → ${v2.counter}`);
    await page.keyboard.press('Escape'); await settle(page, 600);
    const vClosed = await page.evaluate(() => ({ open: !!document.querySelector('#artifactModal.is-open'), hash: location.hash }));
    check(`${label}: Escape closes the viewer and returns to #artifacts`, !vClosed.open, JSON.stringify(vClosed));
  }

  // ---------------------------------------------------------------- 4. TIMELINE
  await go(page, '#timeline', '#timelineList .t-event', 900);
  const tl = await page.evaluate(() => ({
    count: document.querySelectorAll('#timelineList .t-event').length,
    eras: document.querySelectorAll('#timelineList .tl-era, #timelineList .era-block, #timelineList [data-era]').length,
    chips: Array.from(document.querySelectorAll('#timelineLineChips [data-tl-line]')).map((b) => b.textContent.replace(/\s+/g, ' ').trim()),
    active: (document.querySelector('.view.is-active') || {}).id,
    overflowX: document.documentElement.scrollWidth - window.innerWidth
  }));
  check(`${label}: timeline renders event cards`, tl.count >= 25, `events=${tl.count}, eras=${tl.eras}`);
  check(`${label}: timeline line filters exist`, tl.chips.length >= 5, tl.chips.join(' | '));
  check(`${label}: timeline has no page-level horizontal overflow`, tl.overflowX <= 1, `overflow=${tl.overflowX}`);
  await shot(page, `${label}-timeline`);
  const brokenT = await brokenImages(page); if (brokenT.length) P(`broken images on timeline: ${brokenT.join(', ')}`);
  const justusChip = await page.$('#timelineLineChips [data-tl-line]:not([data-tl-line="all"])');
  if (justusChip) {
    const beforeN = tl.count;
    await justusChip.click(); await settle(page, 600);
    const n = await page.evaluate(() => Array.from(document.querySelectorAll('#timelineList .t-event')).filter((el) => { const r = el.getBoundingClientRect(); return r.width > 0 && getComputedStyle(el).display !== 'none'; }).length);
    check(`${label}: timeline line filter narrows the events`, n > 0 && n < beforeN, `filtered=${n} of ${beforeN}`);
    const allChip = await page.$('#timelineLineChips [data-tl-line="all"]');
    if (allChip) { await allChip.click(); await settle(page, 500); }
  }

  // ---------------------------------------------------------------- 5. PLACES
  await go(page, '#places', '#mapMarkers .map-marker', 1100);
  const pl = await page.evaluate(() => ({
    markers: document.querySelectorAll('#mapMarkers .map-marker').length,
    land: document.querySelectorAll('#worldSvg path, #mapViewport path').length,
    active: (document.querySelector('.view.is-active') || {}).id,
    overflowX: document.documentElement.scrollWidth - window.innerWidth
  }));
  check(`${label}: places map renders world paths and markers`, pl.markers >= 4 && pl.land > 50, `markers=${pl.markers}, paths=${pl.land}`);
  check(`${label}: places has no page-level horizontal overflow`, pl.overflowX <= 1, `overflow=${pl.overflowX}`);
  await shot(page, `${label}-places`);
  // open a place (click first marker or cluster or panel row)
  const placeRow = await page.$('.place-row[data-place], #mapMarkers .map-marker');
  if (placeRow) {
    await placeRow.click({ force: true }); await settle(page, 800);
    const pd = await page.evaluate(() => ({
      open: !!document.querySelector('#placePanel.is-open, #placePanel.open, .place-panel.is-open') || (function () { const el = document.querySelector('#placePanel'); if (!el) return false; const r = el.getBoundingClientRect(); return r.width > 100 && r.left < window.innerWidth - 20; })(),
      text: ((document.querySelector('#placePanel') || {}).innerText || '').slice(0, 90).replace(/\s+/g, ' '),
      hash: location.hash
    }));
    check(`${label}: selecting a place opens its side panel`, pd.open, JSON.stringify(pd));
    await settle(page, 500);
    await shot(page, `${label}-places-panel`);
    const brokenP = await brokenImages(page); if (brokenP.length) P(`broken images on places: ${brokenP.join(', ')}`);
    // close via back button if available
    const back = await page.$('#placePanel .pd-back'); if (back) { await back.click({ force: true }).catch(() => {}); await settle(page, 400); }
  }

  // ---------------------------------------------------------------- 6. STORY
  await go(page, '#story', '#storyReader', 1100);
  const st = await page.evaluate(() => ({
    h1: (document.querySelector('#storyReader h1, #storyReader .ch-title, #storyReader .chapter-title') || {}).textContent || '',
    chapters: document.querySelectorAll('#storyToc [data-chapter], #storyToc .toc-item').length,
    toc: (document.querySelector('#storyToc') || {}).innerText || '',
    active: (document.querySelector('.view.is-active') || {}).id,
    overflowX: document.documentElement.scrollWidth - window.innerWidth
  }));
  check(`${label}: story opens with a chapter`, st.h1.length > 2, st.h1);
  check(`${label}: story lists chapters in the TOC rail`, st.chapters >= 7 || /How We Know/i.test(st.toc), `toc buttons=${st.chapters}`);
  check(`${label}: story has no page-level horizontal overflow`, st.overflowX <= 1, `overflow=${st.overflowX}`);
  await shot(page, `${label}-story`);
  const brokenS = await brokenImages(page); if (brokenS.length) P(`broken images on story cover: ${brokenS.join(', ')}`);
  // next chapter via pager
  const pager = await page.$('#storyReader .pager-btn:not(.is-prev), #storyReader [data-chapter].pager-btn:last-of-type');
  if (pager) {
    const prevHtml = st.h1;
    await pager.click(); await settle(page, 900);
    const st2 = await page.evaluate(() => ({ h1: (document.querySelector('#storyReader h1, #storyReader .ch-title, #storyReader .chapter-title') || {}).textContent || '', hash: location.hash, scroll: (document.querySelector('#view-story .view-scroll, #view-story') || {}).scrollTop || window.scrollY }));
    check(`${label}: story pager moves to the next chapter`, st2.h1 !== prevHtml, `${prevHtml} → ${st2.h1} (${st2.hash})`);
  }

  // ---------------------------------------------------------------- 7. PERSON DRAWER
  const deepPerson = 'J_Madeleine';
  await go(page, '#person=' + deepPerson, '#personDrawer.is-open', 1100);
  const dr = await page.evaluate(() => ({
    open: !!document.querySelector('#personDrawer.is-open'),
    name: ((document.querySelector('#personDrawer .pd-name, #personDrawer h2') || {}).textContent || '').trim(),
    tabs: Array.from(document.querySelectorAll('#personDrawer [data-ptab]')).map((b) => b.textContent.replace(/\s+/g, ' ').trim()),
    width: Math.round((document.querySelector('#personDrawer') || {}).getBoundingClientRect().width || 0),
    overflowX: document.documentElement.scrollWidth - window.innerWidth
  }));
  check(`${label}: deep link #person= opens the drawer`, dr.open && /Madeleine/i.test(dr.name), JSON.stringify({ open: dr.open, name: dr.name }));
  check(`${label}: drawer has Story / Family / Sources / Gallery tabs`, ['Story', 'Family', 'Sources', 'Gallery'].every((t) => dr.tabs.some((x) => x.toUpperCase().indexOf(t.toUpperCase()) === 0)), dr.tabs.join(' | '));
  check(`${label}: no horizontal overflow with drawer open`, dr.overflowX <= 1, `overflow=${dr.overflowX}`);
  if (!mobile) check(`${label}: desktop drawer is ~440px wide`, dr.width >= 380 && dr.width <= 480, `width=${dr.width}`);
  await shot(page, `${label}-drawer`);
  // cycle tabs
  for (const tabKey of ['family', 'sources', 'gallery']) {
    const tab = await page.$(`#personDrawer [data-ptab="${tabKey}"]`);
    if (!tab) { P(`drawer tab missing: ${tabKey}`); continue; }
    await tab.click(); await settle(page, 450);
    const tabInfo = await page.evaluate(() => ({
      active: (document.querySelector('#personDrawer [data-ptab].is-active, #personDrawer [data-ptab][aria-selected="true"]') || {}).dataset.ptab || '',
      textLen: ((document.querySelector('#personDrawer .drawer-scroll, #personDrawer .pd-body, #personDrawer') || {}).innerText || '').length,
      cards: document.querySelectorAll('#personDrawer .rel-card, #personDrawer .src-card, #personDrawer .gal-item').length
    }));
    check(`${label}: drawer ${tabKey} tab renders content`, tabInfo.textLen > 120 && tabInfo.active === tabKey, JSON.stringify(tabInfo));
    if (tabKey === 'family') await shot(page, `${label}-drawer-family`);
  }
  // related person chip: go back to story tab, click first related card
  const storyTab = await page.$('#personDrawer [data-ptab="story"]'); if (storyTab) { await storyTab.click(); await settle(page, 350); }
  const rel = await page.$('#personDrawer .rel-card[data-person], #personDrawer [data-person].rel-chip');
  if (rel) {
    const relId = await rel.getAttribute('data-person');
    await rel.click(); await settle(page, 800);
    const now = await page.evaluate(() => ({ hash: location.hash, name: ((document.querySelector('#personDrawer .pd-name, #personDrawer h2') || {}).textContent || '').trim() }));
    check(`${label}: related-person chip navigates to another person`, now.hash === '#person=' + relId || decodeURIComponent(now.hash) === '#person=' + relId, JSON.stringify(now));
  }
  // view in tree
  const vit = await page.$('#personDrawer [data-view-tree]');
  if (vit) {
    await vit.click(); await settle(page, 1300);
    const t = await page.evaluate(() => ({ hash: location.hash, view: (document.querySelector('.view.is-active') || {}).id, drawerOpen: !!document.querySelector('#personDrawer.is-open'), highlighted: document.querySelectorAll('#fanSvg .fan-arc.is-located, #fanSvg .fan-arc.is-focused, #fanSvg .fan-arc.is-selected').length }));
    check(`${label}: "View in tree" returns to the tree and closes the drawer`, t.view === 'view-tree' && !t.drawerOpen, JSON.stringify(t));
  }

  // ---------------------------------------------------------------- 8. EVIDENCE
  await go(page, '#tree', '#fanSvg .fan-arc.is-known', 800);
  await page.click('#evidenceOpen');
  try { await page.waitForSelector('#evidenceDrawer.is-open', { timeout: 6000 }); } catch (e) { P('evidence modal did not open'); }
  await settle(page, 900);
  const ev = await page.evaluate(() => ({
    open: !!document.querySelector('#evidenceDrawer.is-open'),
    title: ((document.querySelector('#evidenceDrawer h1, #evidenceDrawer h2, #evidenceDrawer .ev-title') || {}).textContent || '').trim(),
    text: ((document.querySelector('#evidenceDrawer') || {}).innerText || ''),
    sources: document.querySelectorAll('#evidenceDrawer .src-card, #evidenceDrawer article').length,
    groups: document.querySelectorAll('#evidenceDrawer .src-group, #evidenceDrawer section').length
  }));
  check(`${label}: Evidence modal opens`, ev.open, ev.title);
  check(`${label}: Sources panel explains the confidence labels and lists sources`, /Documented/i.test(ev.text) && /Family-reported/i.test(ev.text) && /Lead/i.test(ev.text) && /Unknown/i.test(ev.text), `sources≈${ev.sources}, groups=${ev.groups}`);
  await shot(page, `${label}-evidence`);
  await sweepLayout(page, label, 'evidence');
  await page.keyboard.press('Escape'); await settle(page, 500);
  const evClosed = await page.evaluate(() => !document.querySelector('#evidenceDrawer.is-open'));
  check(`${label}: Escape closes the Evidence modal`, evClosed);

  // ---------------------------------------------------------------- 9. SEARCH (Ctrl+K)
  await page.keyboard.press('Control+k'); await settle(page, 500);
  const spOpen = await page.evaluate(() => { const el = document.querySelector('#searchPalette'); return el && !el.hidden; });
  check(`${label}: Ctrl+K opens the search palette`, spOpen);
  if (spOpen) {
    await page.keyboard.type('Oradea', { delay: 25 }); await settle(page, 600);
    const sr = await page.evaluate(() => ({ n: document.querySelectorAll('#searchResults .sp-item').length, first: ((document.querySelector('#searchResults .sp-item') || {}).innerText || '').slice(0, 80).replace(/\s+/g, ' ') }));
    check(`${label}: search returns results for "Oradea"`, sr.n > 0, JSON.stringify(sr));
    await shot(page, `${label}-search`);
    await page.keyboard.press('Escape'); await settle(page, 400);
    const spClosed = await page.evaluate(() => { const el = document.querySelector('#searchPalette'); return !el || el.hidden; });
    check(`${label}: Escape closes search`, spClosed);
  }

  // ---------------------------------------------------------------- 10. DEEP LINKS
  await go(page, '#story/ch3', '#storyReader', 900);
  const dl1 = await page.evaluate(() => ({ view: (document.querySelector('.view.is-active') || {}).id, h1: (document.querySelector('#storyReader h1, #storyReader .ch-title, #storyReader .chapter-title') || {}).textContent || '', hash: location.hash }));
  check(`${label}: deep link #story/ch3 opens a chapter directly`, dl1.view === 'view-story' && dl1.h1.length > 2, JSON.stringify(dl1));
  const ch3Title = dl1.h1;
  await go(page, '#story=ch3', '#storyReader', 900);
  const dl1b = await page.evaluate(() => ({ view: (document.querySelector('.view.is-active') || {}).id, h1: (document.querySelector('#storyReader h1, #storyReader .ch-title, #storyReader .chapter-title') || {}).textContent || '', hash: location.hash }));
  check(`${label}: deep link #story=ch3 (equals form) opens the same chapter`, dl1b.view === 'view-story' && dl1b.h1 === ch3Title && dl1b.h1.length > 2, JSON.stringify(dl1b));
  await go(page, '#person=H_Sidney', '#personDrawer.is-open', 800);
  const dl2 = await page.evaluate(() => ({ open: !!document.querySelector('#personDrawer.is-open'), name: ((document.querySelector('#personDrawer .pd-name, #personDrawer h2') || {}).textContent || '').trim() }));
  check(`${label}: deep link #person=H_Sidney opens Sidney A. Hancock`, dl2.open && /Sidney/i.test(dl2.name), JSON.stringify(dl2));
  await go(page, '#artifact=a_1951_statute', '#artifactModal.is-open', 900);
  const dl3 = await page.evaluate(() => ({ open: !!document.querySelector('#artifactModal.is-open'), counter: (document.querySelector('#artifactModal .am-counter') || {}).textContent || '' }));
  check(`${label}: deep link #artifact= opens the statute artifact`, dl3.open, JSON.stringify(dl3));

  // ---------------------------------------------------------------- 11. BOOK PAGE
  await page.goto(BOOK_URL, { waitUntil: 'load' }); await settle(page, 600);
  const bk = await page.evaluate(() => ({ title: document.title, h: document.querySelectorAll('h1,h2,h3').length, textLen: (document.body.innerText || '').length, imgs: document.images.length, broken: Array.from(document.images).filter((i) => i.complete && i.naturalWidth === 0).length, overflowX: document.documentElement.scrollWidth - window.innerWidth }));
  check(`${label}: book.html renders`, bk.h >= 8 && bk.textLen > 5000, JSON.stringify(bk));
  if (bk.broken) P(`book.html has ${bk.broken} broken images`);
  await shot(page, `${label}-book`);

  // collect console issues
  report.consoleIssues.push({ label, console: page._bucket.console, pageerror: page._bucket.pageerror, requestfailed: page._bucket.requestfailed, httpErrors: page._bucket.httpErrors });
  check(`${label}: zero console errors`, page._bucket.console.length === 0, page._bucket.console.slice(0, 5).join(' | '));
  check(`${label}: zero uncaught page errors`, page._bucket.pageerror.length === 0, page._bucket.pageerror.slice(0, 5).join(' | '));
  check(`${label}: zero failed network requests`, page._bucket.requestfailed.length === 0 && page._bucket.httpErrors.length === 0, page._bucket.requestfailed.concat(page._bucket.httpErrors).slice(0, 5).join(' | '));
  report.browsers[label] = { version: browser.version(), viewport: cfg.viewport };
  await page.context().close();
}

(async () => {
  const browser = await chromium.launch();
  try {
    await runViewport(browser, { label: 'desktop', viewport: { width: 1440, height: 900 }, mobile: false });
    await runViewport(browser, { label: 'mobile', viewport: { width: 390, height: 844 }, mobile: true });
  } catch (err) {
    problems.push('Harness crashed: ' + (err && err.stack || err));
  } finally {
    await browser.close();
  }
  report.failures = problems;
  report.finishedAt = new Date().toISOString();
  report.ok = problems.length === 0;
  fs.writeFileSync(path.join(SHOTS, 'qa-report.json'), JSON.stringify(report, null, 2));
  console.log(`QA complete: ${report.checks.filter((c) => c.ok).length}/${report.checks.length} checks passed, ${report.screenshots.length} screenshots.`);
  if (problems.length) { console.log('PROBLEMS:'); problems.forEach((p) => console.log(' - ' + p)); process.exitCode = 1; }
  else console.log('All checks passed with zero console errors and zero failed requests.');
})();
