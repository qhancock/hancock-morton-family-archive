/* ═══════════════════════════════════════════════════════════════
   70 · SEARCH — one index across people, events, artifacts, places, chapters
   ═══════════════════════════════════════════════════════════════ */

let searchInitDone = false, searchIndex = [], searchPrevFocus = null;

function normText(s) {
  return String(s == null ? '' : s).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[’']/g, "'");
}
function stripTokens(s) { return String(s || '').replace(/\[\[.+?\]\]/g, ' '); }

function buildSearchIndex() {
  if (searchIndex.length) return searchIndex;
  const idx = [];
  PEOPLE.forEach(p => {
    const l = LINE[p.line];
    const hay = [p.displayName, p.name, p.given, p.surname, ...(p.altNames || []), p.summary, ...(p.story || []), ...(p.tags || []), p.birth && p.birth.place, p.death && p.death.place, p.facts ? p.facts.map(f => f.label + ' ' + f.value).join(' ') : '', l ? l.label : ''].join(' ');
    idx.push({ type: 'person', id: p.id, item: p, title: p.displayName, meta: `${lifeString(p)} / ${p.generation >= 0 ? generationName(p.generation) + ' / ' : ''}${l ? l.label : ''} line`, tag: 'Person', hay: normText(hay), line: p.line });
  });
  EVENTS.forEach(e => {
    const placeText = e.placeText || (e.placeId && PLACE[e.placeId] ? PLACE[e.placeId].name : '');
    idx.push({ type: 'event', id: e.id, item: e, title: e.title, meta: `${e.date}${placeText ? ' · ' + placeText : ''}`, tag: 'Event', hay: normText([e.title, e.date, placeText, e.body].join(' ')) });
  });
  ARTIFACTS.forEach(a => {
    const ppl = artifactPeople(a).map(p => p.displayName).join(' ');
    const lines = artifactLines(a).map(id => LINE[id] ? LINE[id].label : '').join(' ');
    idx.push({ type: 'artifact', id: a.id, item: a, title: a.title, meta: `${a.kind}${a.subtype ? ' · ' + a.subtype : ''} · ${a.date}`, tag: 'Artifact', hay: normText([a.title, a.date, a.place, a.subtype, a.context, a.credit, ...(a.tags || []), ppl, lines].join(' ')) });
  });
  PLACES.forEach(pl => {
    idx.push({ type: 'place', id: pl.id, item: pl, title: pl.name, meta: `${pl.country}${pl.region ? ' · ' + pl.region : ''} · ${placeWeight(pl)} links`, tag: 'Place', hay: normText([pl.name, pl.modernName, pl.historicNames, pl.country, pl.region, pl.summary, ...(pl.history || []), pl.dates].join(' ')) });
  });
  CHAPTERS.forEach(ch => {
    idx.push({ type: 'chapter', id: ch.id, item: ch, title: ch.cover ? 'Cover' : ch.title, meta: ch.cover ? 'Cover' : `Chapter ${parseInt(ch.number, 10) || ch.number}`, tag: 'Chapter', hay: normText([ch.title, ch.subtitle, ch.kicker, ...(ch.paragraphs || [])].map(stripTokens).join(' ')) });
  });
  searchIndex = idx;
  return idx;
}

const SEARCH_SUGGESTIONS = ['quinn-hancock', 'madeleine-justus', 'art-marriage-1956', 'marta-justus', 'place-oradea', 'hancock-name', 'art-wedding-2003', 'justus-road'];

function initSearch() {
  if (searchInitDone) return; searchInitDone = true;
  buildSearchIndex();
  const input = $('#searchInput');
  input.addEventListener('input', () => {
    state.searchQuery = input.value;
    state.searchIndex = 0;
    $('#searchClear').hidden = !input.value;
    renderSearchResults();
  });
  input.addEventListener('keydown', e => {
    if (e.key === 'ArrowDown') { e.preventDefault(); moveSearchSel(1); }
    else if (e.key === 'ArrowUp') { e.preventDefault(); moveSearchSel(-1); }
    else if (e.key === 'Enter') { e.preventDefault(); const cur = activeSearchResult(); if (cur) chooseSearchResult(cur); }
    else if (e.key === 'Escape') { e.preventDefault(); closeSearch(); }
  });
  $('#searchClear').addEventListener('click', () => {
    input.value = ''; state.searchQuery = ''; state.searchIndex = 0; $('#searchClear').hidden = true; renderSearchResults(); input.focus();
  });
  $('#searchPalette').addEventListener('click', e => {
    if (e.target.closest('[data-search-close]')) { closeSearch(); return; }
    const item = e.target.closest('.sp-item');
    if (item) { const idx = +item.dataset.spIndex; if (searchCurrent[idx]) chooseSearchResult(searchCurrent[idx]); }
  });
  $('#searchResults').addEventListener('mousemove', e => {
    const item = e.target.closest('.sp-item'); if (!item) return;
    const idx = +item.dataset.spIndex;
    if (idx !== state.searchIndex) { state.searchIndex = idx; updateSearchActive(); }
  });
}

let searchCurrent = [];

function computeSearchResults(q) {
  const idx = buildSearchIndex();
  const query = normText(q).trim();
  if (!query) {
    const picks = [];
    ['person:quinn-hancock', 'person:madeleine-justus', 'artifact:art-marriage-1956', 'person:marta-justus', 'place:oradea', 'chapter:hancock-name', 'artifact:art-wedding-2003', 'chapter:justus-road'].forEach(key => {
      const [type, id] = key.split(':');
      const r = idx.find(x => x.type === type && x.id === id);
      if (r) picks.push(r);
    });
    return picks;
  }
  const words = query.split(/\s+/).filter(Boolean);
  const scored = [];
  for (const r of idx) {
    const title = normText(r.title), meta = normText(r.meta);
    let score = 0, all = true;
    for (const w of words) {
      const inTitle = title.includes(w), inHay = r.hay.includes(w);
      if (!inHay && !inTitle) { all = false; break; }
      if (title === w) score += 22;
      else if (title.startsWith(w)) score += 14;
      else if (title.includes(w)) score += 10;
      else if (meta.includes(w)) score += 4;
      else score += 2;
      if (/\d{4}/.test(w) && normText(r.meta).includes(w)) score += 2;
    }
    if (!all) continue;
    if (query.length >= 3 && title.includes(query)) score += 7;
    // gentle priority: people and artifacts over events for loose matches
    if (r.type === 'person') score += 1.2;
    if (r.type === 'artifact') score += 0.8;
    scored.push({ r, score });
  }
  scored.sort((a, b) => b.score - a.score || a.r.title.localeCompare(b.r.title));
  return scored.slice(0, 26).map(x => x.r);
}

function searchTypeIcon(type) {
  if (type === 'person') return MINI.person;
  if (type === 'event') return MINI.clock;
  if (type === 'artifact') return MINI.image;
  if (type === 'place') return MINI.pinBig;
  return MINI.book;
}
function searchTypeLabel(type) {
  return { person: 'People', event: 'Events', artifact: 'Artifacts', place: 'Places', chapter: 'Chapters' }[type] || 'Results';
}
const SEARCH_GROUP_ORDER = ['person', 'event', 'artifact', 'place', 'chapter'];

function highlightQuery(text, q) {
  const raw = String(text || '');
  const query = String(q || '').trim();
  if (!query) return esc(raw);
  const words = query.split(/\s+/).filter(w => w.length >= 2).map(w => w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'));
  if (!words.length) return esc(raw);
  // normalize-fold matching while keeping original characters for display
  const folded = normText(raw);
  const ranges = [];
  const re = new RegExp(words.join('|'), 'gi');
  let m;
  while ((m = re.exec(folded)) && ranges.length < 40) {
    if (m.index === m.index) ranges.push([m.index, m.index + m[0].length]);
    if (m.index === re.lastIndex) re.lastIndex++;
  }
  if (!ranges.length) return esc(raw);
  let out = '', pos = 0;
  for (const [a, b] of ranges) {
    if (a < pos) continue;
    out += esc(raw.slice(pos, a)) + '<mark>' + esc(raw.slice(a, b)) + '</mark>';
    pos = b;
  }
  out += esc(raw.slice(pos));
  return out;
}

function renderSearchResults() {
  const q = state.searchQuery || '';
  const results = computeSearchResults(q);
  searchCurrent = results;
  const box = $('#searchResults');
  if (!results.length) {
    box.innerHTML = `<div class="sp-empty"><b>No matches.</b><span>Try a name, place, or year.</span></div>`;
    return;
  }
  if (state.searchIndex >= results.length) state.searchIndex = 0;
  if (state.searchIndex < 0) state.searchIndex = results.length - 1;
  let html = '';
  let lastType = null, globalIdx = 0;
  SEARCH_GROUP_ORDER.forEach(type => {
    const group = results.filter(r => r.type === type);
    if (!group.length) return;
    html += `<div class="sp-group-label">${esc(searchTypeLabel(type))}</div>`;
    group.forEach(r => {
      const gi = globalIdx++;
      const style = r.type === 'person' ? ` style="--ls:${LINE[r.item.line].soft};--ld:${LINE[r.item.line].deep}"` : '';
      html += `<button type="button" class="sp-item${gi === state.searchIndex ? ' is-active' : ''}" role="option" id="sp-opt-${gi}" data-sp-index="${gi}" data-type="${r.type}" data-id="${attr(r.id)}"${style} aria-selected="${gi === state.searchIndex}">
        <span class="sp-ico" aria-hidden="true">${searchTypeIcon(r.type)}</span>
        <span class="sp-text"><span class="sp-title">${highlightQuery(r.title, q)}</span><span class="sp-meta">${esc(r.meta)}</span></span>
        <span class="sp-tag">${esc(r.tag)}</span>
      </button>`;
    });
  });
  box.innerHTML = html;
  $('#searchInput').setAttribute('aria-activedescendant', 'sp-opt-' + state.searchIndex);
}
function updateSearchActive() {
  $$('#searchResults .sp-item').forEach(el => {
    const on = +el.dataset.spIndex === state.searchIndex;
    el.classList.toggle('is-active', on); el.setAttribute('aria-selected', on ? 'true' : 'false');
  });
  const cur = $('#searchResults .sp-item.is-active');
  if (cur) cur.scrollIntoView({ block: 'nearest' });
  $('#searchInput').setAttribute('aria-activedescendant', 'sp-opt-' + state.searchIndex);
}
function moveSearchSel(dir) {
  if (!searchCurrent.length) return;
  state.searchIndex = (state.searchIndex + dir + searchCurrent.length) % searchCurrent.length;
  updateSearchActive();
}
function activeSearchResult() { return searchCurrent[state.searchIndex] || null; }

function openSearch(initialQuery) {
  if (state.searchOpen) { $('#searchInput').focus(); return; }
  closeTransient();
  initSearch();
  state.searchOpen = true; state.searchQuery = initialQuery || ''; state.searchIndex = 0;
  searchPrevFocus = document.activeElement;
  const pal = $('#searchPalette'), input = $('#searchInput');
  pal.hidden = false;
  input.value = state.searchQuery;
  $('#searchClear').hidden = !state.searchQuery;
  renderSearchResults();
  requestAnimationFrame(() => { pal.classList.add('is-open'); input.focus({ preventScroll: true }); });
}
function closeSearch(opts = {}) {
  if (!state.searchOpen) return;
  state.searchOpen = false;
  const pal = $('#searchPalette');
  pal.classList.remove('is-open');
  setTimeout(() => { if (!state.searchOpen) pal.hidden = true; }, 230);
  const prev = searchPrevFocus; searchPrevFocus = null;
  if (opts.restoreFocus !== false && prev && document.contains(prev) && prev.offsetParent !== null) {
    setTimeout(() => { try { prev.focus({ preventScroll: true }); } catch (e) {} }, 30);
  }
}
function chooseSearchResult(r) {
  if (!r) return;
  closeSearch({ restoreFocus: false });
  if (r.type === 'person') openPerson(r.id);
  else if (r.type === 'event') goToEvent(r.id);
  else if (r.type === 'artifact') openArtifact(r.id);
  else if (r.type === 'place') goToPlace(r.id);
  else if (r.type === 'chapter') { if (HOOKS.goChapter) HOOKS.goChapter(r.id); }
}
