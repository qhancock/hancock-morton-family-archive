/* ═══════════════════════════════════════════════════════════════
   03 · STATE & ROUTER
   ═══════════════════════════════════════════════════════════════ */

const VIEWS = ['tree', 'artifacts', 'timeline', 'places', 'story'];

function generationOptions() {
  const opts = [5, 7, 10, 12].filter(n => n <= MAX_GEN);
  if (!opts.length) opts.push(MAX_GEN);
  return opts.concat(['all']);
}
function effectiveGens() {
  if (state.gens === 'all') return MAX_GEN;
  const n = parseInt(state.gens, 10);
  return Math.min(MAX_GEN, Number.isFinite(n) ? n : MAX_GEN);
}

const state = {
  view: 'tree', baseView: 'tree',
  gens: (MAX_GEN >= 7 ? '7' : (MAX_GEN === 5 || MAX_GEN === 7 || MAX_GEN === 10 || MAX_GEN === 12 ? String(MAX_GEN) : 'all')),
  layout: 'fan',
  treeZoom: 1, treePanX: 0, treePanY: 0, treeUserMoved: false, treeBaseW: 1100, treeBaseH: 1100,
  focusedLine: null, fanHoverPerson: null, treeLocated: null, treeLocatedTimer: null,
  timelineLine: 'all', timelineEvent: null,
  artKind: 'All', artLine: 'all', artPerson: 'all',
  placesZoom: 1, placesPanX: 0, placesPanY: 0, placesFitted: false, placesSelected: null, mapClusters: [], mapViewW: 0, mapViewH: 0,
  storyChapter: CHAPTERS.length ? CHAPTERS[0].id : null, storyProgress: 0, tocOpen: false,
  personId: null, personTab: 'story', personBaseView: 'tree',
  artifactId: null, artZoom: 1, artTx: 0, artTy: 0, artTab: 'transcription', artZoomDragging: false,
  evidenceOpen: false, evidenceScrollTo: null,
  searchOpen: false, searchQuery: '', searchIndex: -1, searchResults: [],
  citeOpen: null,
  booted: false
};

function safeDecode(s) { try { return decodeURIComponent(s); } catch (e) { return s; } }
function encodeHash(s) { return encodeURIComponent(s); }

function hashFor(view, extra = {}) {
  switch (view) {
    case 'tree': return state.layout === 'pedigree' ? '#tree/pedigree' : '#tree';
    case 'artifacts': return '#artifacts';
    case 'timeline': return extra.eventId ? '#timeline/event=' + encodeHash(extra.eventId) : '#timeline';
    case 'places': return state.placesSelected ? '#places/place=' + encodeHash(state.placesSelected) : '#places';
    case 'story': return '#story/' + encodeHash(state.storyChapter || (CHAPTERS[0] && CHAPTERS[0].id) || 'cover');
    default: return '#' + view;
  }
}
let routingHash = null;
function setHash(hash, mode = 'replace') {
  if (!hash) return;
  routingHash = hash;
  if (location.hash === hash) return;
  try {
    if (mode === 'push') history.pushState({ hash }, '', hash);
    else history.replaceState({ hash }, '', hash);
  } catch (e) { location.hash = hash; }
}

function closeTransient() {
  closeSearch && closeSearch();
  closeCitePop && closeCitePop();
  if (state.artifactId) closeArtifact({ updateHash: false });
  if (state.personId) closePerson({ updateHash: false });
  if (state.evidenceOpen) closeEvidence({ updateHash: false });
  closeStoryToc && closeStoryToc();
}

function activateView(view, opts = {}) {
  if (!VIEWS.includes(view)) view = 'tree';
  const changed = state.view !== view || opts.force;
  state.view = view; state.baseView = view;
  document.body.dataset.view = view;
  $$('.view').forEach(el => el.classList.toggle('is-active', el.dataset.view === view));
  $$('.nav-btn').forEach(btn => {
    const on = btn.dataset.go === view;
    btn.classList.toggle('is-active', on);
    if (on) btn.setAttribute('aria-current', 'page'); else btn.removeAttribute('aria-current');
  });
  if (opts.hash !== false) setHash(opts.hash || hashFor(view, opts), opts.push ? 'push' : 'replace');
  if (view === 'tree') onTreeActivated({ changed });
  else if (view === 'artifacts') onArtifactsActivated({ changed });
  else if (view === 'timeline') onTimelineActivated({ changed });
  else if (view === 'places') onPlacesActivated({ changed });
  else if (view === 'story') onStoryActivated({ changed });
}

function showView(view) {
  closeTransient();
  if (view === 'places') state.placesSelected = null;
  if (view === 'story' && !CHAPTER[state.storyChapter]) state.storyChapter = CHAPTERS[0].id;
  activateView(view, { push: true });
  if (view === 'story') {
    // landing on Story from the pill opens at the top of the current chapter
    const reader = $('#storyReader'); if (reader) reader.scrollTop = 0;
  }
}

function goToPerson(id) { HOOKS.openPerson && HOOKS.openPerson(id); }
function goToPlace(placeId) { HOOKS.goPlace && HOOKS.goPlace(placeId); }
function goToEvent(eventId) { HOOKS.goEvent && HOOKS.goEvent(eventId); }

/* Parse a hash route into state + UI. Used on load and on history navigation. */
function parseHash() {
  const raw = safeDecode(location.hash.replace(/^#/, ''));
  // Person deep link (#person=id) — tree behind, drawer open.
  if (raw.startsWith('person=')) {
    const id = raw.slice(7).split('&')[0];
    closeTransient();
    activateView('tree', { hash: false });
    if (PERSON[id]) openPerson(id, { fromRoute: true });
    else setHash('#tree');
    return;
  }
  // Artifact deep link (#artifact=id) — artifacts view behind, viewer open.
  if (raw.startsWith('artifact=')) {
    const id = raw.slice(9).split('&')[0];
    closeTransient();
    activateView('artifacts', { hash: false });
    if (ARTIFACT[id]) openArtifact(id, { fromRoute: true, push: false });
    else setHash('#artifacts');
    return;
  }
  if (raw === 'evidence') {
    closeTransient();
    if (!state.view) activateView('tree', { hash: false });
    openEvidence({ fromRoute: true });
    return;
  }
  if (raw.startsWith('story')) {
    closeTransient();
    const id = raw.includes('/') ? raw.split('/')[1] : (raw.indexOf('story=') === 0 ? raw.slice(6).split('&')[0] : '');
    if (CHAPTER[id]) state.storyChapter = id;
    else if (!CHAPTER[state.storyChapter]) state.storyChapter = CHAPTERS[0].id;
    activateView('story', { hash: false });
    showChapter(state.storyChapter, { fromRoute: true, scrollTop: true, updateHash: false });
    if (!id) setHash(hashFor('story'));
    return;
  }
  if (raw.startsWith('timeline')) {
    closeTransient();
    activateView('timeline', { hash: false });
    const m = raw.match(/event=(.+)$/);
    if (m && EVENT[safeDecode(m[1])]) highlightEvent(safeDecode(m[1]), { scroll: true, updateHash: false });
    else if (raw !== 'timeline') setHash('#timeline');
    return;
  }
  if (raw.startsWith('places')) {
    closeTransient();
    activateView('places', { hash: false });
    const m = raw.match(/place=(.+)$/);
    const id = m ? safeDecode(m[1]) : null;
    if (id && PLACE[id]) selectPlace(id, { fromRoute: true, updateHash: false });
    else { state.placesSelected = null; renderPlacePanel(); if (raw !== 'places') setHash('#places'); }
    return;
  }
  if (raw.startsWith('tree')) {
    closeTransient();
    if (raw.includes('pedigree')) state.layout = 'pedigree'; else state.layout = 'fan';
    activateView('tree', { hash: false });
    if (raw !== 'tree' && raw !== 'tree/pedigree') setHash(hashFor('tree'));
    return;
  }
  if (raw === 'artifacts') {
    closeTransient(); activateView('artifacts', { hash: false }); return;
  }
  if (raw === '' || raw === '/') {
    closeTransient(); activateView('tree', { hash: false }); setHash('#tree'); return;
  }
  // Unknown hash: fall back home.
  closeTransient(); activateView('tree', { hash: false }); setHash('#tree');
}
