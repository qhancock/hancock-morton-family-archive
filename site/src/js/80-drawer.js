/* ═══════════════════════════════════════════════════════════════
   80 · PERSON DRAWER — story, family, sources, gallery tabs
   ═══════════════════════════════════════════════════════════════ */

let drawerInitDone = false, drawerReturnFocus = null;

function initDrawer() {
  if (drawerInitDone) return; drawerInitDone = true;
  $('#personDrawer').addEventListener('click', e => {
    if (e.target.closest('[data-drawer-close]')) { closePerson(); return; }
    const tab = e.target.closest('[data-ptab]');
    if (tab) { state.personTab = tab.dataset.ptab; renderPersonDrawer({ keepScroll: false }); return; }
    const rel = e.target.closest('.rel-card[data-person]');
    if (rel) { openPerson(rel.dataset.person, { tab: 'story' }); return; }
    const gal = e.target.closest('.gal-item[data-artifact]');
    if (gal) { const id = gal.dataset.artifact; openArtifact(id); return; }
    if (e.target.closest('[data-view-tree]')) { if (state.personId) viewPersonInTree(state.personId); return; }
    if (e.target.closest('[data-drawer-evidence]')) { openEvidence(); return; }
    const srcLink = e.target.closest('[data-drawer-goto-source]');
    if (srcLink) { openEvidence(srcLink.dataset.drawerGotoSource); return; }
  });
}

function relAvatar(p) {
  const l = LINE[p.line] || LINE.hancock;
  return `<span class="rel-avatar" style="--ps:${l.soft};--pd:${l.deep}" aria-hidden="true">${esc(initials(p))}</span>`;
}
function confWord(c) { return (CONF[c] || CONF.family).label; }

function relPersonCard(id, meta, note, conf, role) {
  const p = PERSON[id]; if (!p) return '';
  const l = LINE[p.line] || LINE.hancock;
  const metaLine = meta || `${lifeString(p)}${p.birth && p.birth.place ? ' · ' + p.birth.place : ''}`;
  return `<button type="button" class="rel-card" data-person="${esc(p.id)}" style="--pc:${l.color}" aria-label="Open ${esc(p.displayName)} — ${esc(role || 'relative')}">
    ${relAvatar(p)}
    <span class="rel-main"><span class="rel-name">${esc(p.displayName)}</span><span class="rel-meta">${esc(metaLine)}</span>${note ? `<span class="rel-note">${esc(note)}</span>` : ''}</span>
    <span class="rel-right">${conf ? `<span class="rel-mini-conf c-${esc((CONF[conf] || CONF.family).cls)}">${esc(confWord(conf))}</span>` : ''}<span class="rel-arrow">${MINI.arrowR}</span></span>
  </button>`;
}
function relStaticCard({ name, meta, note, conf, missing, role }) {
  return `<div class="rel-card${missing ? ' is-missing' : ''}" role="group" aria-label="${attr(name)}${role ? ' — ' + attr(role) : ''}">
    <span class="rel-avatar" aria-hidden="true">${missing ? '?' : '·'}</span>
    <span class="rel-main"><span class="rel-name">${esc(name)}</span>${meta ? `<span class="rel-meta">${esc(meta)}</span>` : ''}${note ? `<span class="rel-note">${esc(note)}</span>` : ''}</span>
    <span class="rel-right">${conf ? `<span class="rel-mini-conf c-${esc((CONF[conf] || CONF.family).cls)}">${esc(confWord(conf))}</span>` : ''}</span>
  </div>`;
}

function openPerson(id, opts = {}) {
  const p = PERSON[id]; if (!p) return;
  if (state.searchOpen) closeSearch({ restoreFocus: false });
  closeCitePop();
  if (state.evidenceOpen) closeEvidence({ updateHash: false });
  if (state.artifactId) closeArtifact({ updateHash: false });
  closeStoryToc && closeStoryToc();
  const wasOpen = !!state.personId;
  if (!wasOpen) {
    drawerReturnFocus = document.activeElement;
    state.personBaseView = state.view;
  }
  state.personId = id;
  state.personTab = opts.tab || 'story';
  renderPersonDrawer({ keepScroll: false });
  const drawer = $('#personDrawer');
  drawer.classList.add('is-open');
  drawer.setAttribute('aria-hidden', 'false');
  drawer.setAttribute('aria-label', p.displayName + ' — person record');
  updateScrim();
  if (!opts.fromRoute) setHash('#person=' + encodeURIComponent(id));
  setTimeout(() => { const close = $('.drawer-close', drawer); if (close) close.focus({ preventScroll: true }); }, 60);
}

function closePerson(opts = {}) {
  if (!state.personId) return;
  state.personId = null;
  const drawer = $('#personDrawer');
  drawer.classList.remove('is-open'); drawer.setAttribute('aria-hidden', 'true');
  updateScrim();
  if (opts.updateHash !== false) setHash(hashFor(state.view || 'tree'));
  const prev = drawerReturnFocus; drawerReturnFocus = null;
  if (opts.restoreFocus !== false && opts.keepFocus !== true && prev && document.contains(prev) && prev.offsetParent !== null) {
    setTimeout(() => { try { prev.focus({ preventScroll: true }); } catch (e) {} }, 40);
  }
}

function renderPersonDrawer(opts = {}) {
  const p = PERSON[state.personId]; if (!p) return;
  const l = LINE[p.line] || LINE.hancock;
  const conf = CONF[p.confidence] || CONF.family;
  const confDisplay = conf.label + (p.confidenceLevel ? ' · ' + p.confidenceLevel : '');
  const eyebrow = p.generation >= 0 ? `${generationName(p.generation)}` : 'Relative';
  const scrollEl = $('#drawerScroll');
  const prevTop = scrollEl ? scrollEl.scrollTop : 0;
  const keep = opts.keepScroll && scrollEl && scrollEl.dataset.person === p.id && scrollEl.dataset.tab === state.personTab;
  const tab = state.personTab || 'story';
  const peopleArtifacts = ARTIFACTS.filter(a => (a.personIds || []).includes(p.id));
  const pSources = (p.sources || []).filter(id => SOURCE[id]);
  const relCount = countRelations(p);

  // portrait / monogram
  let portraitHTML;
  if (p.portrait && p.portrait.src) {
    portraitHTML = `<div class="pd-portrait-wrap"><div class="pd-portrait"><img src="${esc(p.portrait.src)}" alt="${esc(p.portrait.alt || ('Portrait of ' + p.displayName))}"></div><span class="pd-portrait-credit">${esc((p.portrait.credit || '').replace('MuchLoved memorial for Madeleine Justus', 'MuchLoved memorial'))}</span></div>`;
  } else {
    portraitHTML = `<div class="pd-portrait-wrap"><div class="pd-portrait"><div class="pd-monogram" style="--soft:${l.soft};--deep:${l.deep};--color:${l.color}"><span class="mono-initials">${esc(initials(p))}</span><span class="mono-rule"></span></div></div><span class="pd-portrait-credit">No portrait</span></div>`;
  }
  const birthplace = p.birth && p.birth.place && !/^Dates not yet|^Living$/i.test(p.birth.place) ? p.birth.place : (p.birth && p.birth.placeId && PLACE[p.birth.placeId] ? PLACE[p.birth.placeId].name : 'Birthplace not yet recorded');
  const life = lifeString(p);
  const lineDots = LINES.map(x => `<circle cx="${(12 + LINES.indexOf(x) * 7)}" cy="8" r="2.4" fill="${x.color}"/>`).join('');

  let panelHTML = '';
  if (tab === 'family') panelHTML = personFamilyHTML(p);
  else if (tab === 'sources') panelHTML = personSourcesHTML(p, pSources);
  else if (tab === 'gallery') panelHTML = personGalleryHTML(peopleArtifacts);
  else panelHTML = `<div class="dp-story">${(p.story || []).map(t => `<p>${fmtSegment(t)}</p>`).join('')}${personFactsHTML(p)}</div>`;

  const tabBtn = (key, label, n) => `<button type="button" class="ptab${tab === key ? ' is-active' : ''}" role="tab" aria-selected="${tab === key}" data-ptab="${key}">${label}${n != null ? ` <span class="ptab-n">${n}</span>` : ''}</button>`;

  $('#personDrawerInner').innerHTML = `
    <div class="drawer-top">
      <span class="drawer-eyebrow">${esc(eyebrow)}</span>
      <button type="button" class="drawer-close" data-drawer-close aria-label="Close person">${MINI.close}</button>
    </div>
    <div class="drawer-scroll" id="drawerScroll" data-person="${esc(p.id)}" data-tab="${esc(tab)}">
      <header class="pd-head">
        ${portraitHTML}
        <div class="pd-intro">
          <div class="pd-badges">
            <span class="line-badge" style="--lc:${l.color};--ls:${l.soft}"><span class="dot"></span>${esc(l.label)} line</span>
            <span class="conf-badge conf-${conf.cls}" title="${attr(conf.blurb)}">${esc(confDisplay)}</span>
            ${p.living === true ? `<span class="conf-badge conf-unknown">Living</span>` : ''}
          </div>
          <h2 class="person-name" id="personDrawerTitle">${esc(p.displayName)}</h2>
          <p class="person-life">${esc(life)}</p>
          <p class="person-origin">${MINI.pin}<span>${esc(birthplace)}</span></p>
        </div>
      </header>
      <p class="person-summary">${esc(p.summary)}</p>
      <div class="drawer-tabs" role="tablist" aria-label="Person sections">
        ${tabBtn('story', 'Story')}
        ${tabBtn('family', 'Family', relCount)}
        ${tabBtn('sources', 'Sources', pSources.length)}
        ${tabBtn('gallery', 'Gallery', peopleArtifacts.length)}
      </div>
      <div class="drawer-panel" role="tabpanel" aria-label="${esc(tab)} tab">${panelHTML}</div>
    </div>
    <div class="drawer-foot">
      <button type="button" class="btn btn-dark btn-arrow" data-view-tree>
        <span>View in tree</span>
        <svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path d="M4 12h15M13.5 6.5 19 12l-5.5 5.5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>
      </button>
      <button type="button" class="drawer-conf-btn" data-drawer-evidence>Sources</button>
    </div>`;
  if (keep) {
    const sc = $('#drawerScroll'); if (sc) sc.scrollTop = prevTop;
  }
}

function countRelations(p) {
  let n = 0;
  if (p.father && PERSON[p.father]) n++;
  if (p.mother && PERSON[p.mother]) n++;
  n += (p.parentNotes || []).length;
  n += (p.spouses || []).length;
  n += (p.children || []).length;
  n += (p.siblings || []).length;
  return n;
}
function personFactsHTML(p) {
  if (!p.facts || !p.facts.length) return '';
  return `<div class="facts-box"><div class="facts-title">Facts</div><dl>${p.facts.map(f => `<div class="fact-row"><dt>${esc(f.label)}</dt><dd>${esc(f.value)}</dd></div>`).join('')}</dl></div>`;
}

function personFamilyHTML(p) {
  let html = '';
  // Parents
  let parents = '';
  if (p.father && PERSON[p.father]) parents += relPersonCard(p.father, `${lifeString(PERSON[p.father])}`, 'Father', null, 'father');
  if (p.mother && PERSON[p.mother]) parents += relPersonCard(p.mother, `${lifeString(PERSON[p.mother])}`, 'Mother', null, 'mother');
  (p.parentNotes || []).forEach(note => {
    if (note.name && /not yet|unidentified/i.test(note.name)) {
      parents += relStaticCard({ name: 'Not yet identified', meta: note.role, note: note.note, conf: note.confidence || 'unknown', missing: true, role: note.role });
    } else {
      parents += relStaticCard({ name: note.name || (note.role + ' not yet identified'), meta: note.role, note: note.note, conf: note.confidence || 'family', missing: false, role: note.role });
    }
  });
  if (!parents) parents = relStaticCard({ name: 'Not yet identified', meta: 'Parents', note: 'No record found.', conf: 'unknown', missing: true, role: 'parents' });
  html += `<div class="rel-group"><div class="rel-title">Parents <em>${(p.father && PERSON[p.father] ? 1 : 0) + (p.mother && PERSON[p.mother] ? 1 : 0)}</em></div><div class="rel-list">${parents}</div></div>`;

  // Spouses / partners
  let spouses = '';
  (p.spouses || []).forEach(sp => {
    const metaBits = [sp.status, sp.date, sp.place].filter(Boolean).join(' · ');
    if (sp.id && PERSON[sp.id]) {
      spouses += relPersonCard(sp.id, `${lifeString(PERSON[sp.id])}${metaBits ? ' · ' + metaBits : ''}`, sp.note, sp.confidence, 'spouse');
    } else {
      spouses += relStaticCard({ name: sp.name || 'Partner', meta: metaBits, note: sp.note, conf: sp.confidence, role: 'spouse or partner' });
    }
  });
  if (spouses) html += `<div class="rel-group"><div class="rel-title">Spouses <em>${p.spouses.length}</em></div><div class="rel-list">${spouses}</div></div>`;

  // Children
  let children = '';
  (p.children || []).forEach(c => {
    if (c.id && PERSON[c.id]) {
      children += relPersonCard(c.id, lifeString(PERSON[c.id]), c.note, c.confidence, 'child');
    } else {
      children += relStaticCard({ name: c.name || 'Child', meta: 'Child', note: c.note, conf: c.confidence, role: 'child' });
    }
  });
  if (children) html += `<div class="rel-group"><div class="rel-title">Children <em>${p.children.length}</em></div><div class="rel-list">${children}</div></div>`;

  // Siblings
  let siblings = '';
  (p.siblings || []).forEach(s => {
    if (s.id && PERSON[s.id]) siblings += relPersonCard(s.id, lifeString(PERSON[s.id]), s.note, s.confidence, 'sibling');
    else siblings += relStaticCard({ name: s.name || 'Sibling', meta: 'Sibling', note: s.note, conf: s.confidence, role: 'sibling' });
  });
  if (siblings) {
    const shown = (p.siblings || []).length;
    html += `<div class="rel-group"><div class="rel-title">Siblings <em>${shown}</em></div><div class="rel-list">${siblings}</div></div>`;
  }
  return html;
}

function personSourcesHTML(p, ids) {
  if (!ids.length) return `<p class="dp-sources-head">No sources yet.</p>`;
  return `${ids.map(id => sourceCardHTML(SOURCE[id])).join('')}`;
}

function personGalleryHTML(items) {
  if (!items.length) return `<p class="gal-empty">No photographs or documents yet.</p>`;
  return `<div class="dp-gallery">${items.map(a => `<button type="button" class="gal-item${a.kind === 'Document' ? ' gal-doc' : ''}" data-artifact="${esc(a.id)}" aria-label="Open artifact: ${esc(a.title)}">
      <img src="${esc(a.thumb)}" alt="${esc(a.title)}" loading="lazy"><span class="gal-title">${esc(a.title)}</span><span class="gal-date">${esc(a.date)}</span>
    </button>`).join('')}</div>`;
}

function viewPersonInTree(id) {
  if (!PERSON[id]) return;
  closePerson({ updateHash: false, restoreFocus: false });
  if (state.view !== 'tree') activateView('tree', { hash: false });
  locatePersonInTree(id);
  setHash(hashFor('tree'));
}
