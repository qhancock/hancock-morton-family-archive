/* ═══════════════════════════════════════════════════════════════
   30 · TIMELINE — eras, alternating cards, line filters, deep links
   ═══════════════════════════════════════════════════════════════ */

let timelineInitDone = false, timelineRendered = false;

function eventLines(e) {
  const set = new Set();
  if (e.line && LINE[e.line]) set.add(e.line);
  (e.personIds || []).forEach(id => { const p = PERSON[id]; if (p) set.add(p.line); });
  if (!set.size) set.add('hancock');
  return Array.from(set);
}
function eventPrimaryLine(e) {
  if (e.line && LINE[e.line]) return LINE[e.line];
  const id = (e.personIds || []).find(pid => PERSON[pid]);
  return id ? LINE[PERSON[id].line] : { id: 'all', name: 'Family', label: 'Family', color: '#b08a4a', deep: '#6b5329', soft: '#f2e6cf' };
}

function initTimeline() {
  if (timelineInitDone) return; timelineInitDone = true;
  const chips = $('#timelineLineChips');
  chips.innerHTML = `<button type="button" class="chip chip-line" data-tl-line="all" aria-pressed="true">All <span class="chip-count">${EVENTS.length}</span></button>` +
    LINES.map(l => {
      const n = EVENTS.filter(e => eventLines(e).includes(l.id)).length;
      return `<button type="button" class="chip chip-line" data-tl-line="${l.id}" style="--lc:${l.color};--ls:${l.soft}" aria-pressed="false"><span class="chip-dot"></span>${esc(l.id === 'boyer' ? 'Boyer & Nunnold' : l.label)} <span class="chip-count">${n}</span></button>`;
    }).join('');
  chips.addEventListener('click', e => {
    const b = e.target.closest('[data-tl-line]'); if (!b) return;
    state.timelineLine = b.dataset.tlLine; state.timelineEvent = null;
    applyTimelineFilter();
    setHash('#timeline');
  });
  const list = $('#timelineList');
  list.addEventListener('click', e => {
    const person = e.target.closest('[data-person]');
    if (person) { openPerson(person.dataset.person); return; }
    const place = e.target.closest('[data-place]');
    if (place) { goToPlace(place.dataset.place); return; }
    const cite = e.target.closest('[data-source]');
    if (cite) { openEvidence(cite.dataset.source); return; }
  });
}

function renderTimeline() {
  if (timelineRendered) return; timelineRendered = true;
  const byEra = Object.fromEntries(ERAS.map(er => [er.id, []]));
  EVENTS.slice().sort((a, b) => String(a.sortDate || a.year).localeCompare(String(b.sortDate || b.year))).forEach(e => {
    if (!byEra[e.era]) byEra[e.era] = [];
    byEra[e.era].push(e);
  });
  let html = '';
  ERAS.forEach(era => {
    const evs = byEra[era.id] || [];
    html += `<section class="era-block" data-era="${esc(era.id)}" aria-label="Era ${esc(era.number)}: ${esc(era.label)}">
      <header class="era-head">
        <div class="era-num" aria-hidden="true">${esc(era.number)}</div>
        <div class="era-main"><p class="era-kicker">${esc(era.range)}</p><h2>${esc(era.label)}</h2></div>
      </header>
      <div class="era-events">${evs.map(e => eventCardHTML(e)).join('')}</div>
    </section>`;
  });
  $('#timelineList').innerHTML = html;
}

function eventCardHTML(e) {
  const l = eventPrimaryLine(e);
  const lines = eventLines(e).join(' ');
  const conf = CONF[e.confidence] || CONF.documented;
  const people = (e.personIds || []).map(id => PERSON[id]).filter(Boolean);
  const peopleHTML = people.map(p => {
    const pl = LINE[p.line]; return `<button type="button" class="t-chip t-person" data-person="${esc(p.id)}" style="--pc:${pl.color}" title="Open ${esc(p.displayName)}"><span class="dot"></span>${esc(p.displayName)}</button>`;
  }).join('');
  let placeHTML = '';
  if (e.placeId && PLACE[e.placeId]) {
    placeHTML = `<button type="button" class="t-chip t-place" data-place="${esc(e.placeId)}" title="Open place: ${esc(PLACE[e.placeId].name)}">${MINI.pin}<span>${esc(e.placeText || PLACE[e.placeId].name)}</span></button>`;
  } else if (e.placeText) {
    placeHTML = `<span class="t-chip t-place is-static">${MINI.pin}<span>${esc(e.placeText)}</span></span>`;
  }
  const srcs = (e.sourceIds || []).filter(id => SOURCE[id]);
  const sourcesHTML = srcs.length ? `<span class="t-sources"><span class="t-sources-label">Sources</span>${srcs.map(id => `<button type="button" class="cite" data-source="${esc(id)}" aria-label="Source ${sourceNum(id)}: ${esc(SOURCE[id].shortTitle)}" title="${esc(SOURCE[id].shortTitle)}">${sourceNum(id)}</button>`).join('')}</span>` : '';
  const ghost = e.date && /^\d{4}/.test(e.date) ? e.date.slice(0, 4) : (e.year ? String(e.year) : '·');
  return `<article class="t-event" id="event-${esc(e.id)}" data-event="${esc(e.id)}" data-id="${esc(e.id)}" data-lines="${esc(lines)}" style="--lc:${l.color};--ld:${l.deep};--ls:${l.soft}">
    <div class="t-ghost" aria-hidden="true">${esc(ghost)}</div>
    <span class="t-dot" aria-hidden="true"></span>
    <div class="t-card">
      <div class="t-top">
        <span class="t-date">${esc(e.date)}</span><span class="t-date-sep" aria-hidden="true"></span>
        <span class="t-conf conf-${conf.cls}">${esc(conf.label)}</span>
      </div>
      <h3 class="t-title">${esc(e.title)}</h3>
      ${e.image ? `<div class="t-image"><img src="${esc(e.image)}" alt="${esc(e.title)}" loading="lazy" decoding="async"></div>` : ''}
      <p class="t-body">${esc(e.body)}</p>
      <div class="t-links">${peopleHTML}${placeHTML}${sourcesHTML}</div>
    </div>
  </article>`;
}

function applyTimelineFilter() {
  const line = state.timelineLine || 'all';
  let visibleCount = 0, erasVisible = 0;
  $$('#timelineList .era-block').forEach(block => {
    let idx = 0, count = 0;
    $$('.t-event', block).forEach(ev => {
      const evLines = (ev.dataset.lines || '').split(' ');
      const show = line === 'all' || evLines.includes(line);
      ev.classList.toggle('is-hidden', !show);
      ev.classList.toggle('t-left', show && idx % 2 === 0);
      ev.classList.toggle('t-right', show && idx % 2 === 1);
      if (show) { idx++; count++; }
    });
    block.classList.toggle('is-hidden', count === 0);
    if (count) { erasVisible++; visibleCount += count; }
  });
  $$('#timelineLineChips [data-tl-line]').forEach(b => {
    const on = b.dataset.tlLine === line;
    b.classList.toggle('is-active', on); b.setAttribute('aria-pressed', on ? 'true' : 'false');
  });
  const summary = $('#timelineSummary');
  if (summary) {
    if (line === 'all') summary.textContent = `${EVENTS.length} events across ${erasVisible} eras`;
    else summary.textContent = `${LINE[line].label} line: ${visibleCount} event${visibleCount === 1 ? '' : 's'}`;
  }
  const dock = $('#dockTimelineNote');
  if (dock) dock.innerHTML = `${visibleCount} of ${EVENTS.length}`;
}

function onTimelineActivated() {
  initTimeline();
  renderTimeline();
  applyTimelineFilter();
}

function highlightEvent(id, opts = {}) {
  const e = EVENT[id]; if (!e) return;
  if (state.view !== 'timeline') { closeTransient(); activateView('timeline', { hash: false }); }
  renderTimeline();
  // Make sure the event is visible under the active line filter.
  if (state.timelineLine !== 'all' && !eventLines(e).includes(state.timelineLine)) {
    state.timelineLine = 'all';
  }
  applyTimelineFilter();
  const el = document.getElementById('event-' + id);
  if (!el) return;
  state.timelineEvent = id;
  $$('.t-event.is-highlighted').forEach(x => x.classList.remove('is-highlighted'));
  // restart animation
  void el.offsetWidth;
  el.classList.add('is-highlighted');
  if (opts.scroll !== false) {
    requestAnimationFrame(() => {
      try { el.scrollIntoView({ behavior: 'smooth', block: 'center', inline: 'nearest' }); } catch (err) { el.scrollIntoView(); }
    });
  }
  clearTimeout(highlightEvent._t);
  highlightEvent._t = setTimeout(() => { el.classList.remove('is-highlighted'); }, 2800);
  if (opts.updateHash !== false) setHash('#timeline/event=' + encodeURIComponent(id));
}

HOOKS.goEvent = function (id) {
  closeTransient();
  if (state.view === 'timeline') highlightEvent(id, { scroll: true, updateHash: true });
  else { activateView('timeline', { hash: false }); highlightEvent(id, { scroll: true, updateHash: true }); }
};
