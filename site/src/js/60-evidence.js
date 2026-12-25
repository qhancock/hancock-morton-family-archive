/* ═══════════════════════════════════════════════════════════════
   60 · EVIDENCE — confidence scale, grouped source register, downloads
   ═══════════════════════════════════════════════════════════════ */

let evidenceInitDone = false, evidenceRendered = false;
let evidencePrevFocus = null;

function updateScrim() {
  const scrim = $('#scrim'); if (!scrim) return;
  const on = !!(state.personId || state.evidenceOpen);
  if (on) {
    scrim.hidden = false;
    requestAnimationFrame(() => { if (state.personId || state.evidenceOpen) scrim.classList.add('is-visible'); });
  } else {
    scrim.classList.remove('is-visible');
    setTimeout(() => { if (!state.personId && !state.evidenceOpen) scrim.hidden = true; }, 320);
  }
}

function initEvidence() {
  if (evidenceInitDone) return; evidenceInitDone = true;
  $('#evidenceInner').addEventListener('click', e => {
    if (e.target.closest('[data-ev-close]')) closeEvidence();
  });
  const scrim = $('#scrim');
  if (scrim) scrim.addEventListener('click', () => {
    if (state.evidenceOpen) closeEvidence();
    if (state.personId) closePerson();
  });
}

function renderEvidence() {
  if (evidenceRendered) return; evidenceRendered = true;
  const counts = { documented: 0, family: 0, lead: 0, unknown: 0 };
  PEOPLE.forEach(p => { counts[p.confidence] = (counts[p.confidence] || 0) + 1; });
  const totalSlots = Math.pow(2, MAX_GEN + 1) - 2;
  const knownAncestors = PEOPLE.filter(p => p.id !== ROOT_ID).length;
  const openArcs = Math.max(0, totalSlots - knownAncestors);
  counts.unknown = openArcs;
  const countLabel = { documented: `${counts.documented} people`, family: `${counts.family} people`, lead: `${counts.lead} people`, unknown: 'left open' };
  const descriptions = {
    documented: 'A record or testimony states it.',
    family: 'Family memory.',
    lead: 'A clue, not proof.',
    unknown: 'No source found.'
  };
  const order = ['documented', 'family', 'lead', 'unknown'];
  const typeOrder = ['Civil & public records', 'Obituaries', 'Cemetery memorials', 'Holocaust testimony & memorial books', 'Public & community trees', 'Secondary & reference', 'Family archive & photographs', 'Project dossier & method', 'Film & community', 'Transcriptions', 'Community & forum'];
  const types = typeOrder.filter(t => SOURCES.some(s => s.type === t)).concat(Array.from(new Set(SOURCES.map(s => s.type))).filter(t => !typeOrder.includes(t)));
  const groups = types.map(t => {
    const list = SOURCES.filter(s => s.type === t);
    return `<section class="ev-group" aria-label="${attr(t)} sources">
      <h4 class="ev-group-title">${esc(t)} <em>${list.length} ${list.length === 1 ? 'entry' : 'entries'}</em></h4>
      ${list.map(s => sourceCardHTML(s)).join('')}
    </section>`;
  }).join('');
  const dlIcon = kind => kind === 'book' ? MINI.book : kind === 'data' ? MINI.data : MINI.doc;
  const dl = DOWNLOADS.map(d => `<a class="ev-download" href="${esc(d.href)}" target="_blank" rel="noopener">
      <span class="ev-download-icon">${dlIcon(d.kind)}</span>
      <span class="ev-download-main"><span class="ev-download-label">${esc(d.label)}</span><span class="ev-download-desc">${esc(d.description)}</span></span>
      <span class="ev-download-arrow">${MINI.external}</span>
    </a>`).join('');

  $('#evidenceInner').innerHTML = `
    <div class="ev-top">
      <span class="ev-top-label">Evidence</span>
      <button type="button" class="ev-close" data-ev-close aria-label="Close sources">${MINI.close}</button>
    </div>
    <div class="ev-body">
      <h2 class="ev-title">Sources</h2>

      <div class="ev-section-head"><h3>Confidence labels</h3></div>
      <div class="conf-grid">
        ${order.map(k => `<div class="conf-card c-${k}"><div class="conf-card-top"><span class="conf-card-name">${esc(CONF[k].label)}</span><span class="conf-card-count">${esc(countLabel[k])}</span></div><p>${esc(descriptions[k])}</p></div>`).join('')}
      </div>

      <div class="ev-section-head"><h3>Sources</h3><span>${SOURCES.length}</span></div>
      ${groups}

      <div class="ev-section-head"><h3>Downloads</h3></div>
      <div class="ev-downloads">${dl}</div>
    </div>`;
}

function openEvidence(opts = {}) {
  let sourceId = null;
  if (typeof opts === 'string') sourceId = opts; else if (opts && opts.sourceId) sourceId = opts.sourceId;
  const fromRoute = !!(opts && opts.fromRoute);
  initEvidence(); renderEvidence();
  // close anything that would sit behind or conflict
  if (state.personId) closePerson({ updateHash: false });
  if (state.artifactId) closeArtifact({ updateHash: false });
  if (state.searchOpen) closeSearch();
  closeCitePop();
  closeStoryToc();
  if (!state.evidenceOpen) evidencePrevFocus = document.activeElement;
  state.evidenceOpen = true; state.evidenceScrollTo = sourceId;
  const drawer = $('#evidenceDrawer');
  drawer.classList.add('is-open'); drawer.setAttribute('aria-hidden', 'false');
  updateScrim();
  if (!fromRoute) setHash('#evidence', 'push');
  // scroll to source if requested
  requestAnimationFrame(() => {
    const inner = $('#evidenceInner');
    $$('#evidenceInner .src-card.is-target').forEach(el => el.classList.remove('is-target'));
    if (sourceId) {
      const el = document.getElementById('source-' + sourceId);
      if (el && inner) {
        el.classList.add('is-target');
        const ir = inner.getBoundingClientRect(), er = el.getBoundingClientRect();
        inner.scrollTop = Math.max(0, inner.scrollTop + (er.top - ir.top) - 78);
      }
    } else if (inner) inner.scrollTop = 0;
    const closeBtn = $('.ev-close', drawer);
    if (closeBtn) closeBtn.focus({ preventScroll: true });
  });
}

function closeEvidence(opts = {}) {
  if (!state.evidenceOpen) return;
  state.evidenceOpen = false; state.evidenceScrollTo = null;
  const drawer = $('#evidenceDrawer');
  drawer.classList.remove('is-open'); drawer.setAttribute('aria-hidden', 'true');
  updateScrim();
  if (opts.updateHash !== false) setHash(hashFor(state.baseView || state.view || 'tree'));
  const prev = evidencePrevFocus; evidencePrevFocus = null;
  if (opts.restoreFocus !== false && prev && document.contains(prev) && prev.offsetParent !== null) {
    setTimeout(() => { try { prev.focus({ preventScroll: true }); } catch (e) {} }, 40);
  }
}
