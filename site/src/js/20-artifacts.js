/* ═══════════════════════════════════════════════════════════════
   20 · ARTIFACTS — cabinet gallery, filters, cinematic viewer
   ═══════════════════════════════════════════════════════════════ */

let artifactsInitDone = false;
let artViewerOpen = false;
let artLastFocus = null;

function initArtifacts() {
  if (artifactsInitDone) return; artifactsInitDone = true;
  // kind chips
  const kinds = ['All', 'Photograph', 'Document'];
  const labels = { All: 'All', Photograph: 'Photographs', Document: 'Documents' };
  $('#artKindChips').innerHTML = kinds.map(k => {
    const n = k === 'All' ? ARTIFACTS.length : ARTIFACTS.filter(a => a.kind === k).length;
    return `<button type="button" class="chip" data-kind="${k}" aria-pressed="false">${labels[k]} <span class="chip-count">${n}</span></button>`;
  }).join('');
  // line chips
  $('#artLineChips').innerHTML = `<button type="button" class="chip chip-line" data-artline="all" aria-pressed="false">All lines</button>` +
    LINES.map(l => {
      const n = ARTIFACTS.filter(a => artifactLines(a).includes(l.id)).length;
      return `<button type="button" class="chip chip-line" data-artline="${l.id}" style="--lc:${l.color};--ls:${l.soft}" aria-pressed="false"><span class="chip-dot"></span>${esc(l.id === 'boyer' ? 'Boyer' : l.name)} <span class="chip-count">${n}</span></button>`;
    }).join('');
  // person options: only people with linked artifacts
  const peopleWith = PEOPLE.filter(p => ARTIFACTS.some(a => (a.personIds || []).includes(p.id)))
    .sort((a, b) => a.generation - b.generation || a.displayName.localeCompare(b.displayName));
  $('#artPerson').innerHTML = `<option value="all">All people</option>` + peopleWith.map(p => {
    const n = ARTIFACTS.filter(a => (a.personIds || []).includes(p.id)).length;
    return `<option value="${esc(p.id)}">${esc(p.displayName)} (${n})</option>`;
  }).join('');

  // Events
  $('#artKindChips').addEventListener('click', e => { const b = e.target.closest('[data-kind]'); if (!b) return; state.artKind = b.dataset.kind; renderArtifactGrid(); });
  $('#artLineChips').addEventListener('click', e => { const b = e.target.closest('[data-artline]'); if (!b) return; state.artLine = b.dataset.artline; renderArtifactGrid(); });
  $('#artPerson').addEventListener('change', e => { state.artPerson = e.target.value; renderArtifactGrid(); });
  const reset = () => { state.artKind = 'All'; state.artLine = 'all'; state.artPerson = 'all'; renderArtifactGrid(); };
  $('#artReset').addEventListener('click', reset);
  $('#artifactEmpty').addEventListener('click', e => { if (e.target.closest('[data-art-reset]')) reset(); });
  $('#artifactGrid').addEventListener('click', e => {
    const btn = e.target.closest('[data-artifact]'); if (!btn) return;
    openArtifact(btn.dataset.artifact);
  });

  // Viewer controls
  $$('[data-artifact-close]').forEach(el => el.addEventListener('click', () => closeArtifact()));
  $('#amPrev').addEventListener('click', () => stepArtifact(-1));
  $('#amNext').addEventListener('click', () => stepArtifact(1));
  $('#amZoomIn').addEventListener('click', () => setArtZoom(state.artZoom * 1.35));
  $('#amZoomOut').addEventListener('click', () => setArtZoom(state.artZoom / 1.35));
  $('#amZoomReset').addEventListener('click', () => resetArtZoom());
  $('#amInfo').addEventListener('click', e => {
    const person = e.target.closest('[data-person]');
    if (person) { const id = person.dataset.person; closeArtifact({ updateHash: false }); openPerson(id); return; }
    const src = e.target.closest('[data-am-source]');
    if (src) { const sid = src.dataset.amSource; closeArtifact({ updateHash: false }); openEvidence(sid); return; }
    const tab = e.target.closest('[data-am-tab]');
    if (tab) { state.artTab = tab.dataset.amTab; renderArtifactTabs(); }
  });
  // image zoom / pan
  const wrap = $('#amImageWrap');
  wrap.addEventListener('click', e => {
    if (state.artZoomMoved) { state.artZoomMoved = false; return; }
    if (state.artZoom <= 1.01) setArtZoom(2.15);
    else resetArtZoom();
  });
  let imgDrag = null;
  wrap.addEventListener('pointerdown', e => {
    if (state.artZoom <= 1.01 || e.button !== 0) return;
    imgDrag = { id: e.pointerId, sx: e.clientX, sy: e.clientY, tx: state.artTx, ty: state.artTy, moved: false };
    wrap.classList.add('is-panning');
    try { wrap.setPointerCapture(e.pointerId); } catch (err) {}
  });
  wrap.addEventListener('pointermove', e => {
    if (!imgDrag || e.pointerId !== imgDrag.id) return;
    const dx = e.clientX - imgDrag.sx, dy = e.clientY - imgDrag.sy;
    if (Math.hypot(dx, dy) > 3) { imgDrag.moved = true; state.artZoomMoved = true; }
    if (imgDrag.moved) { state.artTx = imgDrag.tx + dx; state.artTy = imgDrag.ty + dy; clampArtPan(); applyArtTransform(false); }
  });
  const endImgDrag = e => {
    if (!imgDrag || e.pointerId !== imgDrag.id) return;
    wrap.classList.remove('is-panning');
    try { wrap.releasePointerCapture(e.pointerId); } catch (err) {}
    if (imgDrag.moved) setTimeout(() => { state.artZoomMoved = false; }, 60);
    imgDrag = null;
  };
  wrap.addEventListener('pointerup', endImgDrag);
  wrap.addEventListener('pointercancel', endImgDrag);
  $('#amStage').addEventListener('wheel', e => {
    if (!state.artifactId) return;
    e.preventDefault();
    setArtZoom(state.artZoom * Math.exp(-e.deltaY * 0.0016));
  }, { passive: false });
}

function onArtifactsActivated() {
  initArtifacts();
  renderArtifactGrid();
}

function artifactFilterActive() {
  return state.artKind !== 'All' || state.artLine !== 'all' || state.artPerson !== 'all';
}
function filteredArtifacts() {
  return ARTIFACTS.filter(a => {
    if (state.artKind !== 'All' && a.kind !== state.artKind) return false;
    if (state.artLine !== 'all' && !artifactLines(a).includes(state.artLine)) return false;
    if (state.artPerson !== 'all' && !(a.personIds || []).includes(state.artPerson)) return false;
    return true;
  });
}

function renderArtifactGrid() {
  const list = filteredArtifacts();
  // chips state
  $$('#artKindChips [data-kind]').forEach(b => { const on = b.dataset.kind === state.artKind; b.classList.toggle('is-active', on); b.setAttribute('aria-pressed', on ? 'true' : 'false'); });
  $$('#artLineChips [data-artline]').forEach(b => { const on = b.dataset.artline === state.artLine; b.classList.toggle('is-active', on); b.setAttribute('aria-pressed', on ? 'true' : 'false'); });
  const sel = $('#artPerson');
  if (sel.value !== state.artPerson) sel.value = state.artPerson;
  // counts
  const countEl = $('#artifactCount');
  countEl.textContent = artifactFilterActive() ? `${list.length} of ${ARTIFACTS.length}` : `${ARTIFACTS.length} items`;
  const dock = $('#dockArtifactNote'); if (dock) dock.innerHTML = `${list.length} of ${ARTIFACTS.length}`;
  $('#artReset').hidden = !artifactFilterActive();
  const grid = $('#artifactGrid'), empty = $('#artifactEmpty');
  if (!list.length) { grid.innerHTML = ''; empty.hidden = false; return; }
  empty.hidden = true;
  grid.innerHTML = list.map(a => {
    const lines = artifactLines(a).map(id => LINE[id]).filter(Boolean);
    const l = lines[0] || LINE.hancock;
    const ppl = artifactPeople(a);
    let sub = '';
    if (ppl.length) {
      sub = ppl.slice(0, 2).map(p => `<span><span class="mini-dot" style="--lc:${LINE[p.line].color};--ls:${LINE[p.line].soft};display:inline-block;vertical-align:middle;margin-right:5px"></span>${esc(p.displayName)}</span>`).join('<span class="a-sep" style="width:3px;height:3px;border-radius:50%;background:var(--brass);opacity:.7"></span>');
      if (ppl.length > 2) sub += `<span>+${ppl.length - 2} more</span>`;
    } else if (lines.length) {
      sub = `<span><span class="mini-dot" style="--lc:${l.color};--ls:${l.soft};display:inline-block;vertical-align:middle;margin-right:5px"></span>${esc(l.label)} line</span>`;
    }
    return `<article class="artifact-card kind-${kindClass(a.kind)}" data-artifact-card="${esc(a.id)}">
      <button class="artifact-open" type="button" data-artifact="${esc(a.id)}" aria-label="Open ${esc(a.kind.toLowerCase())}: ${esc(a.title)}">
        <span class="artifact-mat"><img src="${esc(a.thumb)}" alt="${esc(a.title)}" loading="lazy" decoding="async"></span>
        <span class="artifact-meta">
          <span class="artifact-kicker"><span class="a-kind">${esc(a.kind === 'Document' ? (a.subtype || 'Document') : (a.subtype || a.kind))}</span><span class="a-sep"></span><span>${esc(a.date)}</span></span>
          <span class="artifact-title">${esc(a.title)}</span>
          <span class="artifact-sub">${sub}</span>
          <span class="a-view">View</span>
        </span>
      </button>
    </article>`;
  }).join('');
}

/* ───────── Viewer ───────── */
function openArtifact(id, opts = {}) {
  const a = ARTIFACT[id]; if (!a) return;
  initArtifacts();
  if (state.personId) closePerson({ updateHash: false, keepFocus: true });
  if (state.evidenceOpen) closeEvidence({ updateHash: false });
  if (state.view !== 'artifacts') activateView('artifacts', { hash: false });
  const wasOpen = !!state.artifactId;
  if (!wasOpen) artLastFocus = document.activeElement;
  state.artifactId = id; state.artZoom = 1; state.artTx = 0; state.artTy = 0; state.artTab = 'transcription'; state.artZoomMoved = false;
  artViewerOpen = true;
  const modal = $('#artifactModal');
  modal.hidden = false;
  requestAnimationFrame(() => modal.classList.add('is-open'));
  document.body.classList.add('modal-open');
  renderArtifactViewer();
  if (!opts.fromRoute) setHash('#artifact=' + encodeURIComponent(id));
  if (!wasOpen) {
    const closeBtn = $('.am-close', modal);
    if (closeBtn) setTimeout(() => closeBtn.focus({ preventScroll: true }), 50);
  }
}
function closeArtifact(opts = {}) {
  if (!state.artifactId && !artViewerOpen) return;
  const modal = $('#artifactModal');
  state.artifactId = null; artViewerOpen = false;
  modal.classList.remove('is-open');
  document.body.classList.remove('modal-open');
  setTimeout(() => { if (!state.artifactId) modal.hidden = true; }, 280);
  if (opts.updateHash !== false) setHash(hashFor(state.view || 'artifacts'));
  if (opts.keepFocus !== true) {
    const prev = artLastFocus;
    if (prev && document.contains(prev) && prev.offsetParent !== null) setTimeout(() => { try { prev.focus({ preventScroll: true }); } catch (e) {} }, 30);
  }
  artLastFocus = null;
}
function stepArtifact(dir) {
  if (!state.artifactId) return;
  const i = ARTIFACTS.findIndex(a => a.id === state.artifactId);
  const next = ARTIFACTS[(i + dir + ARTIFACTS.length) % ARTIFACTS.length];
  openArtifact(next.id, { fromRoute: true });
  setHash('#artifact=' + encodeURIComponent(next.id));
}
function resetArtZoom() { state.artZoom = 1; state.artTx = 0; state.artTy = 0; applyArtTransform(true); }
function setArtZoom(z) {
  const nz = clamp(z, 1, 4);
  if (nz === state.artZoom) return;
  const ratio = nz / state.artZoom;
  // zoom around image center; keep existing pan proportionally, then clamp
  state.artTx *= ratio; state.artTy *= ratio;
  state.artZoom = nz;
  if (nz <= 1.001) { state.artTx = 0; state.artTy = 0; }
  clampArtPan(); applyArtTransform(true);
}
function clampArtPan() {
  const img = $('#amImage'), wrap = $('#amImageWrap');
  if (!img || !wrap) return;
  const z = state.artZoom;
  const maxX = Math.max(0, (img.clientWidth * (z - 1)) / 2 + 4);
  const maxY = Math.max(0, (img.clientHeight * (z - 1)) / 2 + 4);
  state.artTx = clamp(state.artTx, -Math.max(0, maxX - 18), Math.max(0, maxX - 18));
  state.artTy = clamp(state.artTy, -Math.max(0, maxY - 18), Math.max(0, maxY - 18));
}
function applyArtTransform(animate) {
  const wrap = $('#amImageWrap'), img = $('#amImage'), lbl = $('#amZoomLabel');
  if (!wrap || !img) return;
  wrap.classList.toggle('is-zoomed', state.artZoom > 1.01);
  wrap.classList.toggle('is-dragging', !animate);
  img.style.transform = `translate(${state.artTx.toFixed(1)}px, ${state.artTy.toFixed(1)}px) scale(${state.artZoom.toFixed(3)})`;
  if (lbl) lbl.textContent = Math.round(state.artZoom * 100) + '%';
  const zo = $('#amZoomOut'), zi = $('#amZoomIn');
  if (zo) zo.disabled = state.artZoom <= 1.001;
  if (zi) zi.disabled = state.artZoom >= 3.999;
  const hint = $('#amHint');
  if (hint) hint.textContent = state.artZoom > 1.01 ? 'Drag to pan · 0 to reset' : 'Click to zoom';
}

function renderArtifactViewer() {
  const a = ARTIFACT[state.artifactId]; if (!a) return;
  const idx = ARTIFACTS.findIndex(x => x.id === a.id);
  $('#amIndex').textContent = String(idx + 1).padStart(2, '0');
  $('#amTotal').textContent = String(ARTIFACTS.length).padStart(2, '0');
  $('#amKind').textContent = a.kind + (a.subtype ? ' · ' + a.subtype : '');
  const img = $('#amImage'), wrap = $('#amImageWrap');
  wrap.classList.add('is-loading');
  img.onload = () => { wrap.classList.remove('is-loading'); clampArtPan(); applyArtTransform(false); };
  img.onerror = () => { wrap.classList.remove('is-loading'); };
  img.src = a.image; img.alt = a.title + ' — ' + a.date;
  applyArtTransform(false);

  const lines = artifactLines(a).map(id => LINE[id]).filter(Boolean);
  const l = lines[0] || LINE.hancock;
  const ppl = artifactPeople(a);
  const src = a.sourceId ? SOURCE[a.sourceId] : null;
  const hasTrans = !!(a.transcription || a.translation);
  const strippedSource = src ? src.fullTitle.replace(/\s+/g, ' ').slice(0, 110) + (src.fullTitle.length > 110 ? '…' : '') : '';
  const info = $('#amInfo');
  info.innerHTML = `
    <div class="am-eyebrow" style="--am-line:${l.color}"><span class="dot"></span>${esc(a.kind)}${a.subtype ? ' · ' + esc(a.subtype) : ''}</div>
    <h2 class="am-title">${esc(a.title)}</h2>
    <p class="am-sub">${esc(a.date)}${a.place ? ' · ' + esc(a.place) : ''}</p>
    <hr class="am-rule">
    <p class="am-context">${esc(a.context)}</p>
    ${ppl.length ? `<div class="am-people">${ppl.map(p => `<button type="button" class="am-person" data-person="${esc(p.id)}" style="--lc:${LINE[p.line].color}"><span class="dot"></span>${esc(p.displayName)}</button>`).join('')}</div>` : (lines.length ? `<div class="am-people">${lines.map(ln => `<span class="am-person" style="pointer-events:none;--lc:${ln.color}"><span class="dot"></span>${esc(ln.label)} line · context</span>`).join('')}</div>` : '')}
    ${src ? `<div class="am-block">
      <div class="am-block-title">Source</div>
      <button type="button" class="am-source" data-am-source="${esc(src.id)}">
        <span class="am-source-top"><span class="am-source-num">${String(sourceNum(src.id)).padStart(2, '0')}</span><span><span class="am-source-title">${esc(src.shortTitle)}</span><span class="am-source-meta">${esc(src.publisher)}${src.date ? ' · ' + esc(src.date) : ''}<br>Reliability: ${esc(src.reliability)}</span></span></span>
        <span class="am-source-go">Open source ${MINI.arrowR}</span>
      </button>
    </div>` : ''}
    ${hasTrans ? `<div class="am-trans" id="amTrans">
      <div class="am-tabs" role="tablist" aria-label="Transcription and translation" id="amTabs"></div>
      <div class="am-trans-body" id="amTransBody" role="tabpanel"></div>
    </div>` : ''}
    <div class="am-credit"><b>Credit</b>${esc(a.credit)}</div>
    ${a.tags && a.tags.length ? `<p class="am-footnote">Tags: ${esc(a.tags.join(' · '))}</p>` : ''}`;
  info.scrollTop = 0;
  if (hasTrans) renderArtifactTabs();
}

function renderArtifactTabs() {
  const a = ARTIFACT[state.artifactId]; if (!a) return;
  const tabs = $('#amTabs'), body = $('#amTransBody'); if (!tabs || !body) return;
  const hasTr = !!a.translation;
  const lang = a.language && a.language !== 'None' ? a.language : 'No inscribed text';
  tabs.innerHTML = `
    <button type="button" class="am-tab${state.artTab === 'transcription' ? ' is-active' : ''}" data-am-tab="transcription" role="tab" aria-selected="${state.artTab === 'transcription'}">Transcription</button>
    <button type="button" class="am-tab${state.artTab === 'translation' ? ' is-active' : ''}" data-am-tab="translation" role="tab" aria-selected="${state.artTab === 'translation'}">Translation</button>
    <span class="am-lang" title="Language of the original">${esc(lang)}</span>`;
  if (state.artTab === 'translation') {
    if (a.translation) { body.classList.remove('is-empty'); body.textContent = a.translation; }
    else {
      body.classList.add('is-empty');
      const lname = (a.language || 'English').replace(/\s*\(.*$/, '');
      body.textContent = /English/i.test(lname)
        ? 'The original is in English.'
        : `No English translation yet; see the transcription.`;
    }
  } else {
    if (a.transcription) { body.classList.remove('is-empty'); body.textContent = a.transcription; }
    else { body.classList.add('is-empty'); body.textContent = 'No transcription yet.'; }
  }
}

/* Keep viewer in sync if content hash changes externally */
window.addEventListener('keydown', e => {
  if (!state.artifactId) return;
  const tag = (e.target && e.target.tagName) || '';
  if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT') return;
  if (e.key === 'Escape') { e.preventDefault(); closeArtifact(); }
  else if (e.key === 'ArrowLeft') { e.preventDefault(); stepArtifact(-1); }
  else if (e.key === 'ArrowRight') { e.preventDefault(); stepArtifact(1); }
  else if (e.key === '+' || e.key === '=') { e.preventDefault(); setArtZoom(state.artZoom * 1.25); }
  else if (e.key === '-') { e.preventDefault(); setArtZoom(state.artZoom / 1.25); }
  else if (e.key === '0') { e.preventDefault(); resetArtZoom(); }
});
