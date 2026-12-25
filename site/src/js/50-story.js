/* ═══════════════════════════════════════════════════════════════
   50 · STORY — book rail, TOC, chapter renderer, citation popover
   ═══════════════════════════════════════════════════════════════ */

let storyInitDone = false, storyHasRendered = false;

function chapterReadMinutes(ch) {
  const words = (ch.paragraphs || []).join(' ').replace(/\[\[.+?\]\]/g, '').split(/\s+/).filter(Boolean).length;
  return Math.max(2, Math.round(words / 190));
}
function figureClassFor(src) {
  if (!src) return '';
  if (/\/docs\//.test(src) || /\.svg$/i.test(src)) return 'is-contain';
  if (/madeleine_portrait|carl_morton_portrait|sharon_morton_portrait|marta_justus_foldi_portrait|marta_nano_1948|greg_goldie_wedding/i.test(src)) return 'is-portrait';
  return '';
}

function initStory() {
  if (storyInitDone) return; storyInitDone = true;
  const reader = $('#storyReader'), rail = $('#storyToc');
  reader.addEventListener('scroll', updateStoryProgress, { passive: true });
  reader.addEventListener('click', e => {
    const chapterBtn = e.target.closest('[data-chapter]');
    if (chapterBtn) { showChapter(chapterBtn.dataset.chapter, { scrollTop: true }); return; }
    const person = e.target.closest('[data-person]');
    if (person) { openPerson(person.dataset.person); return; }
    const place = e.target.closest('[data-place]');
    if (place) { goToPlace(place.dataset.place); return; }
    const cite = e.target.closest('[data-source]');
    if (cite) { openCitePop(cite.dataset.source, cite); return; }
  });
  rail.addEventListener('click', e => {
    const btn = e.target.closest('[data-chapter]'); if (!btn) return;
    closeStoryToc();
    showChapter(btn.dataset.chapter, { scrollTop: true });
  });
  $('#storyTocOpen').addEventListener('click', openStoryToc);
  $('#storyTocClose').addEventListener('click', closeStoryToc);
  $('#storyScrim').addEventListener('click', closeStoryToc);
  // cite popover
  $('#citePop').addEventListener('click', e => {
    if (e.target.closest('[data-cite-close]')) { closeCitePop(); return; }
    const evBtn = e.target.closest('[data-cite-evidence]');
    if (evBtn) { const sid = evBtn.dataset.citeEvidence; closeCitePop(); openEvidence(sid); }
  });
  document.addEventListener('pointerdown', e => {
    if (!state.citeOpen) return;
    if (e.target.closest('#citePop') || e.target.closest('[data-source]')) return;
    closeCitePop();
  });
  window.addEventListener('resize', () => { if (state.citeOpen) closeCitePop(); });
}

function openStoryToc() { state.tocOpen = true; $('#storyLayout').classList.add('toc-open'); }
function closeStoryToc() { state.tocOpen = false; const l = $('#storyLayout'); if (l) l.classList.remove('toc-open'); }

function onStoryActivated() {
  initStory();
  if (!CHAPTER[state.storyChapter]) state.storyChapter = CHAPTERS[0].id;
  renderStoryRail();
  if (!storyHasRendered || !$('#storyReader').innerHTML) {
    showChapter(state.storyChapter, { updateHash: false, scrollTop: false });
  } else {
    // ensure rail state matches the most recently rendered chapter
    syncTocActive();
    updateStoryProgress();
  }
}

function renderStoryRail() {
  const toc = $('#storyToc');
  toc.innerHTML = CHAPTERS.map((ch, i) => {
    const label = ch.cover ? 'Cover' : ch.title;
    return `<button type="button" class="toc-item" data-chapter="${esc(ch.id)}">
      <span class="toc-num">${ch.cover ? '✦' : String(ch.number).padStart(2, '0')}</span>
      <span class="toc-text"><span class="toc-label">${esc(label)}</span></span>
    </button>`;
  }).join('');
  syncTocActive();
}
function syncTocActive() {
  $$('#storyToc .toc-item').forEach(b => {
    const on = b.dataset.chapter === state.storyChapter;
    b.classList.toggle('is-active', on);
    if (on) b.setAttribute('aria-current', 'page'); else b.removeAttribute('aria-current');
  });
  const ch = CHAPTER[state.storyChapter];
  const dock = $('#dockStoryNote');
  if (dock && ch) dock.innerHTML = ch.cover ? `Cover <em>/ ${CHAPTERS.filter(c => !c.cover).length} chapters</em>` : `Ch. ${String(ch.number).padStart(2, '0')} <em>/ ${CHAPTERS.filter(c => !c.cover).length} chapters</em>`;
}

function showChapter(id, opts = {}) {
  initStory();
  if (!CHAPTER[id]) id = CHAPTERS[0].id;
  state.storyChapter = id;
  const idx = CHAPTERS.findIndex(c => c.id === id);
  const ch = CHAPTERS[idx];
  const reader = $('#storyReader');
  reader.innerHTML = chapterHTML(ch, idx);
  storyHasRendered = true;
  syncTocActive();
  if (opts.scrollTop !== false) reader.scrollTop = 0;
  requestAnimationFrame(updateStoryProgress);
  if (opts.updateHash !== false) setHash('#story/' + encodeURIComponent(id));
  closeStoryToc();
}

function chapterHTML(ch, idx) {
  const prev = CHAPTERS[idx - 1], next = CHAPTERS[idx + 1];
  const srcIds = chapterSourceIds(ch);
  const line = (ch.personIds || []).map(id => PERSON[id]).find(Boolean);
  const chLine = line ? LINE[line.line] : LINE.hancock;
  const pager = `<nav class="chapter-pager" aria-label="Chapter navigation">
      ${prev ? `<button type="button" class="pager-btn is-prev" data-chapter="${esc(prev.id)}"><span class="pager-dir">${MINI.arrowL} Previous</span><span class="pager-title">${esc(prev.cover ? 'Cover' : prev.title)}</span></button>` : `<span class="pager-btn is-prev is-empty" aria-hidden="true"></span>`}
      ${next ? `<button type="button" class="pager-btn is-next" data-chapter="${esc(next.id)}"><span class="pager-dir">Next ${MINI.arrowR}</span><span class="pager-title">${esc(next.title)}</span></button>` : `<span class="pager-btn is-next is-empty" aria-hidden="true"></span>`}
    </nav>`;
  const sourcesFooter = srcIds.length ? `<section class="chapter-sources" aria-label="Sources cited in this chapter">
      <div class="cs-head"><span class="cs-title">Sources</span><span class="cs-note">${srcIds.length}</span></div>
      <div class="cs-list">${srcIds.map(id => { const s = SOURCE[id]; return `<button type="button" class="cs-item" data-source="${esc(id)}"><span class="cite">${String(sourceNum(id)).padStart(2, '0')}</span><span class="cs-item-text"><span class="cs-item-title">${esc(s.shortTitle)}</span><span class="cs-item-type">${esc(s.type)} · ${esc(String(s.reliability).replace(' / lead', ' / lead'))}</span></span></button>`; }).join('')}</div>
    </section>` : '';
  const pullQuoteHTML = (cls = 'chapter-pull') => ch.pullQuote ? `<figure class="${cls}"><blockquote>“${esc(ch.pullQuote)}”</blockquote>${ch.pullQuoteAttribution ? `<figcaption>${esc(ch.pullQuoteAttribution)}</figcaption>` : ''}</figure>` : '';
  const figClass = figureClassFor(ch.image);
  const caption = ch.caption ? `<figcaption>${esc(ch.caption)}${ch.imageCredit ? `<span class="caption-credit">${esc(ch.imageCredit)}</span>` : ''}</figcaption>` : '';

  if (ch.cover) {
    const paras = (ch.paragraphs || []).map((p, i) => `<p class="${i === 0 ? 'has-dropcap' : ''}">${renderRich(p)}</p>`).join('');
    return `<div class="story-inner cover-inner"><article class="chapter chapter-cover" data-chapter-id="${esc(ch.id)}">
      <header class="cover-head">
        <h1 class="cover-title">For the Hancocks<br><em>&amp; the Mortons</em></h1>
        <p class="cover-sub">${esc(ch.subtitle)}</p>
      </header>
      ${ch.image ? `<figure class="chapter-figure cover-figure ${figClass}"><img src="${esc(ch.image)}" alt="${esc(ch.caption || ch.title)}" style="object-position:${esc(ch.imagePosition || 'center')}">${caption}</figure>` : ''}
      <div class="cover-letter">${paras}</div>
      ${sourcesFooter}
      ${pager}
    </article></div>`;
  }

  let body = '';
  (ch.paragraphs || []).forEach((p, i) => {
    body += `<p class="${i === 0 ? 'has-dropcap' : ''}">${renderRich(p)}</p>`;
  });

  return `<div class="story-inner"><article class="chapter" data-chapter-id="${esc(ch.id)}">
    <header class="chapter-head">
      <span class="ch-ghost" aria-hidden="true">${String(ch.number).padStart(2, '0')}</span>
      <h1 class="ch-title">${esc(ch.title)}</h1>
      ${ch.subtitle ? `<p class="ch-subtitle">${esc(ch.subtitle)}</p>` : ''}
    </header>
    ${ch.image ? `<figure class="chapter-figure ${figClass}"><img src="${esc(ch.image)}" alt="${esc(ch.caption || ch.title)}" style="object-position:${esc(ch.imagePosition || 'center')}">${caption}</figure>` : ''}
    <div class="chapter-body">${body}</div>
    ${sourcesFooter}
    ${pager}
  </article></div>`;
}

function updateStoryProgress() {
  const reader = $('#storyReader'); if (!reader) return;
  const max = reader.scrollHeight - reader.clientHeight;
  const p = max > 8 ? clamp(reader.scrollTop / max, 0, 1) : 0;
  state.storyProgress = p;
  const pct = Math.round(p * 100);
  const bar = $('#storyProgressBar'), rb = $('#readerProgressBar'), lbl = $('#storyProgressLabel');
  if (bar) bar.style.width = pct + '%';
  if (rb) rb.style.width = pct + '%';
  if (lbl) lbl.textContent = pct + '%';
}

/* ───────── Inline citation popover ───────── */
function openCitePop(sourceId, anchor) {
  const s = SOURCE[sourceId]; if (!s) return;
  state.citeOpen = sourceId;
  const pop = $('#citePop');
  pop.innerHTML = `<div class="cp-head">
      <span class="cp-num">${String(sourceNum(s.id)).padStart(2, '0')}</span>
      <span class="cp-type">${esc(s.type)} · ${esc(s.reliability)}</span>
      <button type="button" class="cp-close" data-cite-close aria-label="Close citation">${MINI.close}</button>
    </div>
    <div class="cp-title">${esc(s.shortTitle)}</div>
    <div class="cp-meta">${esc(s.publisher)}${s.date ? ' · ' + esc(s.date) : ''}</div>
    <blockquote class="cp-quote">${esc(s.quote)}</blockquote>
    ${s.note ? `<p class="cp-note">${esc(s.note)}</p>` : ''}
    <div class="cp-actions">${sourceLinkActions(s)}<button type="button" class="cp-evidence" data-cite-evidence="${esc(s.id)}">Full entry in Evidence ${MINI.arrowR}</button></div>`;
  pop.hidden = false;
  if (anchor && window.innerWidth > 760) {
    const r = anchor.getBoundingClientRect(), w = pop.offsetWidth, h = pop.offsetHeight;
    let left = clamp(r.left - 24, 12, window.innerWidth - w - 12);
    let top = r.bottom + 10;
    if (top + h > window.innerHeight - 14) top = Math.max(12, r.top - h - 10);
    pop.style.left = left + 'px'; pop.style.top = top + 'px';
  } else if (pop.style) { pop.style.left = ''; pop.style.top = ''; }
  const close = pop.querySelector('[data-cite-close]'); if (close) close.focus({ preventScroll: true });
}
function closeCitePop() {
  if (!state.citeOpen) return;
  state.citeOpen = null;
  const pop = $('#citePop'); if (pop) pop.hidden = true;
}

HOOKS.goChapter = function (id) {
  closeTransient();
  activateView('story', { hash: false });
  showChapter(id, { scrollTop: true, updateHash: true });
};
