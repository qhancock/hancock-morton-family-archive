/* ═══════════════════════════════════════════════════════════════
   40 · PLACES — offline world outline, projected markers, clusters, panel
   ═══════════════════════════════════════════════════════════════ */

const MAPW = 1000, MAPH = 500;
const NEUTRAL_TONE = { id: 'neutral', name: 'Research note', label: 'Research note', color: '#978873', deep: '#5f5648', soft: '#ece4d6' };
let placesInitDone = false;

function mapXY(lat, lng) { return [(lng + 180) / 360 * MAPW, (90 - lat) / 180 * MAPH]; }
function placeTone(pl) {
  if (pl.tone && LINE[pl.tone]) return LINE[pl.tone];
  return NEUTRAL_TONE;
}
function placeWeight(pl) { return (pl.personIds ? pl.personIds.length : 0) + (pl.eventIds ? pl.eventIds.length : 0); }
function markerSizeForWeight(w) { return clamp(13 + Math.sqrt(w) * 3, 17, 33); }

function initPlaces() {
  if (placesInitDone) return; placesInitDone = true;
  // world outline, drawn at build time from Natural Earth 110m (public domain)
  let g = '';
  // graticule every 15° longitude, 15° latitude
  for (let lon = -165; lon < 180; lon += 15) { const x = (lon + 180) / 360 * MAPW; g += `<line x1="${x.toFixed(1)}" y1="0" x2="${x.toFixed(1)}" y2="${MAPH}" stroke="#7c6f5b" stroke-width=".35" opacity="${lon === 0 ? '.3' : '.15'}"/>`; }
  for (let lat = -75; lat <= 75; lat += 15) { const y = (90 - lat) / 180 * MAPH; g += `<line x1="0" y1="${y.toFixed(1)}" x2="${MAPW}" y2="${y.toFixed(1)}" stroke="#7c6f5b" stroke-width=".35" opacity="${lat === 0 ? '.32' : '.15'}"/>`; }
  const lands = WORLD.map(c => `<path class="land" d="${c.d}"/>`).join('');
  $('#worldSvg').innerHTML = `<rect x="0.5" y="0.5" width="${MAPW - 1}" height="${MAPH - 1}" fill="none" stroke="#b6a78d" stroke-width="1" opacity=".45"/>${g}${lands}`;

  // legend
  $('#mapLegend').innerHTML = LINES.map(l => `<span class="lg-item"><span class="lg-dot" style="--lc:${l.color};--ls:${l.soft}"></span>${esc(l.id === 'boyer' ? 'Boyer & Nunnold' : l.name)}</span>`).join('') +
    `<span class="lg-item"><span class="lg-dot" style="--lc:#978873;--ls:#ece4d6"></span>Research note</span>
     <span class="lg-note">Circle size = linked people and events.</span>`;

  // markers events
  const markers = $('#mapMarkers');
  markers.addEventListener('click', e => {
    const m = e.target.closest('.map-marker'); if (!m) return;
    if (m.dataset.cluster !== undefined) {
      const cl = state.mapClusters[+m.dataset.cluster];
      if (cl) zoomIntoCluster(cl);
    } else if (m.dataset.place) {
      selectPlace(m.dataset.place);
    }
  });
  markers.addEventListener('mouseover', e => {
    const m = e.target.closest('.map-marker'); if (!m) return;
    showMarkerTip(m);
  });
  markers.addEventListener('mousemove', e => { if ($('#mapTip').classList.contains('is-visible')) moveMarkerTip(e.clientX, e.clientY); });
  markers.addEventListener('mouseout', e => {
    const m = e.target.closest('.map-marker'); if (!m) return;
    if (e.relatedTarget && m.contains(e.relatedTarget)) return;
    hideMarkerTip();
  });
  markers.addEventListener('focusin', e => { const m = e.target.closest('.map-marker'); if (m) showMarkerTip(m, true); });
  markers.addEventListener('focusout', () => hideMarkerTip());

  // panel clicks
  $('#placePanel').addEventListener('click', e => {
    const row = e.target.closest('.place-row'); if (row) { selectPlace(row.dataset.place); return; }
    const back = e.target.closest('.pd-back'); if (back) { deselectPlace(); return; }
    const person = e.target.closest('[data-person]'); if (person) { openPerson(person.dataset.person); return; }
    const ev = e.target.closest('.pd-event'); if (ev) { goToEvent(ev.dataset.event); return; }
    const rect = e.target.closest('[data-place-rect]'); if (rect) { selectPlace(rect.dataset.placeRect); return; }
  });

  // map dragging
  const wrap = $('#mapWrap');
  let drag = null;
  const vp = $('#mapViewport');
  vp.addEventListener('pointerdown', e => {
    if (e.pointerType === 'mouse' && e.button !== 0) return;
    drag = { id: e.pointerId, sx: e.clientX, sy: e.clientY, px: state.placesPanX, py: state.placesPanY, moved: false };
    try { vp.setPointerCapture(e.pointerId); } catch (err) {}
  });
  vp.addEventListener('pointermove', e => {
    if (!drag || e.pointerId !== drag.id) return;
    const dx = e.clientX - drag.sx, dy = e.clientY - drag.sy;
    if (!drag.moved && Math.hypot(dx, dy) > 4) { drag.moved = true; vp.classList.add('is-dragging'); hideMarkerTip(); }
    if (drag.moved) {
      state.placesPanX = drag.px + dx; state.placesPanY = drag.py + dy;
      state.placesUserMoved = true; clampMapPan(); applyMapTransform();
    }
  });
  const end = e => {
    if (!drag || e.pointerId !== drag.id) return;
    drag = null; vp.classList.remove('is-dragging');
    try { vp.releasePointerCapture(e.pointerId); } catch (err) {}
  };
  vp.addEventListener('pointerup', end); vp.addEventListener('pointercancel', end);
  vp.addEventListener('dblclick', e => { zoomMapAt(e.clientX, e.clientY, e.shiftKey ? .8 : 1.5); });

  wrap.addEventListener('wheel', e => {
    if (state.view !== 'places') return;
    const target = e.target;
    if (target.closest && target.closest('.place-panel')) return;
    e.preventDefault();
    zoomMapAt(e.clientX, e.clientY, Math.exp(-e.deltaY * 0.0015));
  }, { passive: false });

  // controls
  $('#mapZoomIn').addEventListener('click', () => { const r = vp.getBoundingClientRect(); zoomMapAt(r.left + r.width / 2, r.top + r.height / 2, 1.3); });
  $('#mapZoomOut').addEventListener('click', () => { const r = vp.getBoundingClientRect(); zoomMapAt(r.left + r.width / 2, r.top + r.height / 2, 1 / 1.3); });
  $('#mapFitBtn').addEventListener('click', () => fitPlaces());
  $('#mapWorldBtn').addEventListener('click', () => showWholeWorld());

  if ('ResizeObserver' in window) {
    let raf = 0;
    const ro = new ResizeObserver(() => {
      if (state.view !== 'places') return;
      cancelAnimationFrame(raf);
      raf = requestAnimationFrame(() => {
        if (state.view !== 'places') return;
        if (!state.placesUserMoved) fitPlaces(); else { clampMapPan(); applyMapTransform(); }
      });
    });
    ro.observe(vp);
  }
}

function mapViewportSize() {
  const vp = $('#mapViewport'); return { W: vp.clientWidth, H: vp.clientHeight };
}
function updateMapReadout() {
  const el = $('#mapReadout'); if (!el) return;
  el.textContent = `${PLACES.length} places`;
}
function applyMapTransform() {
  const stage = $('#mapStage'); if (!stage) return;
  stage.style.transform = `translate(calc(-50% + ${state.placesPanX.toFixed(1)}px), calc(-50% + ${state.placesPanY.toFixed(1)}px)) scale(${state.placesZoom.toFixed(4)})`;
  renderMapMarkers();
  updateMapReadout();
}
function clampMapPan() {
  const { W, H } = mapViewportSize();
  const z = state.placesZoom;
  state.placesPanX = clamp(state.placesPanX, -500 * z, 500 * z);
  state.placesPanY = clamp(state.placesPanY, -250 * z, 250 * z);
}
function zoomMapAt(clientX, clientY, factor) {
  const vp = $('#mapViewport'), rect = vp.getBoundingClientRect();
  const W = rect.width, H = rect.height;
  const px = clientX - rect.left - W / 2, py = clientY - rect.top - H / 2;
  const z0 = state.placesZoom, z1 = clamp(z0 * factor, 0.45, 10.5);
  if (Math.abs(z1 - z0) < .0001) return;
  const worldX = (px - state.placesPanX) / z0, worldY = (py - state.placesPanY) / z0;
  state.placesPanX = px - worldX * z1; state.placesPanY = py - worldY * z1;
  state.placesZoom = z1; state.placesUserMoved = true;
  clampMapPan(); applyMapTransform();
}
function fitBoundsToMap(x0, x1, y0, y1, opts = {}) {
  const { W, H } = mapViewportSize();
  if (W < 20 || H < 20) return false;
  const dx = Math.max(1, x1 - x0), dy = Math.max(1, y1 - y0);
  const padX = W < 600 ? 36 : 76, padT = H < 380 ? 44 : 86, padB = H < 380 ? 44 : 84;
  let z = Math.min((W - padX * 2) / dx, (H - padT - padB) / dy);
  z = clamp(z, opts.minZoom || 0.45, opts.maxZoom || 2.4);
  state.placesZoom = z;
  const cx = (x0 + x1) / 2, cy = (y0 + y1) / 2;
  state.placesPanX = -(cx - MAPW / 2) * z;
  state.placesPanY = -(cy - MAPH / 2) * z;
  if (opts.shiftY) state.placesPanY += opts.shiftY;
  clampMapPan();
  return true;
}
function fitPlaces() {
  const pts = PLACES.map(pl => mapXY(pl.lat, pl.lng));
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  const x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
  state.placesUserMoved = false;
  if (!fitBoundsToMap(x0, x1, y0, y1, { minZoom: 0.55, maxZoom: 2.4, shiftY: 0 })) { state.mapPendingFit = true; return; }
  state.placesFitted = true; state.mapPendingFit = false;
  applyMapTransform();
}
function showWholeWorld() {
  const { W, H } = mapViewportSize(); if (W < 20) return;
  state.placesZoom = clamp(Math.min(W / MAPW, H / MAPH) * .94, 0.45, 4);
  state.placesPanX = 0; state.placesPanY = 0; state.placesUserMoved = true;
  applyMapTransform();
}

function buildClusters() {
  const { W, H } = mapViewportSize();
  const z = state.placesZoom;
  const pts = PLACES.map(pl => {
    const [mx, my] = mapXY(pl.lat, pl.lng);
    const w = placeWeight(pl), size = markerSizeForWeight(w), r = size / 2;
    return { id: pl.id, pl, mx, my, w, size, r, sx: W / 2 + state.placesPanX + (mx - MAPW / 2) * z, sy: H / 2 + state.placesPanY + (my - MAPH / 2) * z };
  });
  const parent = pts.map((_, i) => i);
  const find = i => { while (parent[i] !== i) { parent[i] = parent[parent[i]]; i = parent[i]; } return i; };
  const union = (a, b) => { const ra = find(a), rb = find(b); if (ra !== rb) parent[rb] = ra; };
  for (let i = 0; i < pts.length; i++) for (let j = i + 1; j < pts.length; j++) {
    const d = Math.hypot(pts[i].sx - pts[j].sx, pts[i].sy - pts[j].sy);
    if (d < pts[i].r + pts[j].r + 1.5) union(i, j);
  }
  const groups = new Map();
  pts.forEach((p, i) => { const r = find(i); if (!groups.has(r)) groups.set(r, []); groups.get(r).push(p); });
  return Array.from(groups.values()).map(members => {
    const w = members.reduce((s, m) => s + m.w, 0);
    const isCluster = members.length > 1;
    const sx = members.reduce((s, m) => s + m.sx, 0) / members.length;
    const sy = members.reduce((s, m) => s + m.sy, 0) / members.length;
    return { members, w, isCluster, sx, sy, size: isCluster ? clamp(16 + Math.sqrt(w) * 3.2, 22, 36) : members[0].size };
  });
}

function labelRectFor(cl, side, L, h) {
  const gap = 8, r = cl.size / 2;
  if (side === 'left') return { x: cl.sx - r - gap - L, y: cl.sy - h / 2, w: L, h };
  if (side === 'top') return { x: cl.sx - L / 2, y: cl.sy - r - gap - h, w: L, h };
  if (side === 'bottom') return { x: cl.sx - L / 2, y: cl.sy + r + gap, w: L, h };
  return { x: cl.sx + r + gap, y: cl.sy - h / 2, w: L, h };
}
function rectsOverlap(a, b, pad = 2) {
  return a.x < b.x + b.w + pad && a.x + a.w + pad > b.x && a.y < b.y + b.h + pad && a.y + a.h + pad > b.y;
}
function chooseMarkerLabelSides(clusters, W, H) {
  const boxes = clusters.map(cl => ({ x: cl.sx - cl.size / 2, y: cl.sy - cl.size / 2, w: cl.size, h: cl.size }));
  const placed = [];
  const order = clusters.map((_, i) => i).sort((a, b) => clusters[b].w - clusters[a].w);
  for (const idx of order) {
    const cl = clusters[idx];
    if (!cl.labelText) { cl.side = 'right'; continue; }
    const L = Math.max(36, cl.labelText.length * 6.4 + 22), h = 19;
    const nearRight = cl.sx > W - Math.min(Math.max(W * 0.24, 150), 210);
    const pref = nearRight ? ['left', 'top', 'bottom', 'right'] : ['right', 'top', 'bottom', 'left'];
    let pick = null;
    for (const side of pref) {
      const rect = labelRectFor(cl, side, L, h);
      if (rect.x < 5 || rect.x + L > W - 5 || rect.y < 5 || rect.y + h > H - 5) continue;
      let bad = false;
      for (let j = 0; j < clusters.length; j++) {
        if (j !== idx && rectsOverlap(rect, boxes[j], 2)) { bad = true; break; }
      }
      if (!bad) for (const r of placed) { if (rectsOverlap(rect, r, 2)) { bad = true; break; } }
      if (!bad) { pick = { side, rect }; break; }
    }
    if (!pick) {
      const side = pref[0];
      pick = { side, rect: labelRectFor(cl, side, L, h) };
    }
    cl.side = pick.side;
    placed.push({ x: pick.rect.x, y: pick.rect.y, w: L, h });
  }
}

function renderMapMarkers() {
  const { W, H } = mapViewportSize();
  state.mapViewW = W; state.mapViewH = H;
  const clusters = buildClusters();
  // Larger clusters first for keyboard order and label priority.
  clusters.sort((a, b) => (b.isCluster - a.isCluster) || (b.w - a.w) || (a.sy - b.sy));
  clusters.forEach(cl => {
    const first = cl.members[0].pl;
    if (cl.isCluster) {
      cl.fullLabel = cl.members.length <= 2 ? cl.members.map(m => m.pl.name).join(' + ') : `${first.name} +${cl.members.length - 1} more`;
      cl.labelText = '';
    } else {
      cl.labelText = first.name;
    }
  });
  chooseMarkerLabelSides(clusters, W, H);
  state.mapClusters = clusters;
  const wrap = $('#mapMarkers');
  wrap.classList.toggle('labels-hidden', state.placesZoom < 0.95);
  let html = '';
  clusters.forEach((cl, idx) => {
    const first = cl.members[0].pl;
    let mc, ms;
    if (cl.isCluster) { mc = '#223d31'; ms = 'rgba(34,61,49,.19)'; }
    else { const tone = placeTone(first); mc = tone.color; ms = /^#/.test(tone.soft) ? hexToRgba(tone.soft, .75) : tone.soft; }
    const side = cl.side || 'right';
    const weight = cl.w;
    const hidden = cl.sx < -80 || cl.sx > W + 80 || cl.sy < -80 || cl.sy > H + 80;
    const selected = !cl.isCluster && state.placesSelected === first.id;
    const aria = cl.isCluster
      ? `${cl.members.map(m => m.pl.name).join(' and ')} · ${cl.members.length} places, ${weight} links. Click to zoom in.`
      : `${first.name}, ${first.modernName || first.country} · ${weight} links. Open place details.`;
    html += `<button type="button" class="map-marker${cl.isCluster ? ' is-cluster' : ''}${selected ? ' is-selected' : ''}" data-cluster="${idx}" data-place="${cl.isCluster ? '' : attr(first.id)}" data-side="${side}" style="left:${cl.sx.toFixed(1)}px;top:${cl.sy.toFixed(1)}px;width:${cl.size.toFixed(1)}px;height:${cl.size.toFixed(1)}px;--mc:${mc};--ms:${ms};${hidden ? 'display:none;' : ''}" aria-label="${attr(aria)}" ${selected ? 'aria-current="true"' : ''}>
      <span aria-hidden="true">${weight}</span>
      ${cl.labelText ? `<span class="marker-label" aria-hidden="true">${esc(cl.labelText)}</span>` : ''}
    </button>`;
  });
  wrap.innerHTML = html;
  wrap.classList.toggle('is-filtered', !!state.placesSelected);
  $$('.map-marker', wrap).forEach(m => {
    if (state.placesSelected) {
      const cl = state.mapClusters[+m.dataset.cluster];
      const hasSel = cl && cl.members.some(x => x.pl.id === state.placesSelected);
      if (!hasSel) m.classList.add('is-muted');
    }
  });
}

function hexToRgba(hex, a) {
  const h = hex.replace('#', '');
  const n = h.length === 3 ? h.split('').map(c => c + c).join('') : h;
  const r = parseInt(n.slice(0, 2), 16), g = parseInt(n.slice(2, 4), 16), b = parseInt(n.slice(4, 6), 16);
  return `rgba(${r},${g},${b},${a})`;
}

function showMarkerTip(marker, fromFocus) {
  const cl = state.mapClusters[+marker.dataset.cluster]; if (!cl) return;
  const tip = $('#mapTip');
  if (cl.isCluster) {
    tip.innerHTML = `<b>${esc(cl.members.map(m => m.pl.name).join(' + '))}</b><span>${cl.members.length} places · click to zoom</span>`;
  } else {
    const pl = cl.members[0].pl;
    tip.innerHTML = `<b>${esc(pl.name)}</b><span>${esc(pl.modernName || '')}${pl.dates ? ' · ' + esc(pl.dates) : ''}</span>`;
  }
  tip.classList.add('is-visible');
  if (fromFocus) {
    const wrap = $('#mapWrap').getBoundingClientRect(), r = marker.getBoundingClientRect();
    moveMarkerTip(r.left + r.width / 2, r.top + 10, wrap);
  }
}
function moveMarkerTip(clientX, clientY, wrapRect) {
  const tip = $('#mapTip'), wrap = $('#mapWrap');
  const wr = wrapRect || wrap.getBoundingClientRect();
  const tw = tip.offsetWidth, th = tip.offsetHeight;
  let x = clientX - wr.left + 16, y = clientY - wr.top + 18;
  if (x + tw > wr.width - 12) x = clientX - wr.left - tw - 14;
  if (y + th > wr.height - 12) y = clientY - wr.top - th - 16;
  x = Math.max(10, Math.min(x, wr.width - tw - 10)); y = Math.max(10, Math.min(y, wr.height - th - 10));
  tip.style.left = x + 'px'; tip.style.top = y + 'px';
}
function hideMarkerTip() { const t = $('#mapTip'); if (t) t.classList.remove('is-visible'); }

function zoomIntoCluster(cl) {
  if (!cl || cl.members.length < 2) return;
  const { W, H } = mapViewportSize();
  // Required zoom so the member circles no longer collide, plus a little breathing room.
  let targetZoom = state.placesZoom * 1.9;
  const pts = cl.members.map(m => {
    const [mx, my] = mapXY(m.pl.lat, m.pl.lng);
    return { mx, my, r: markerSizeForWeight(m.w) / 2 };
  });
  for (let i = 0; i < pts.length; i++) for (let j = i + 1; j < pts.length; j++) {
    const d = Math.hypot(pts[i].mx - pts[j].mx, pts[i].my - pts[j].my);
    if (d > 0.01) targetZoom = Math.max(targetZoom, (pts[i].r + pts[j].r + 2.5) / d);
  }
  targetZoom = clamp(targetZoom, state.placesZoom * 1.4, 10.5);
  // Center on the cluster centroid, allowing for the panel and header.
  const cx = pts.reduce((s, p) => s + p.mx, 0) / pts.length;
  const cy = pts.reduce((s, p) => s + p.my, 0) / pts.length;
  state.placesZoom = targetZoom;
  state.placesUserMoved = true;
  state.placesPanX = -(cx - MAPW / 2) * targetZoom;
  state.placesPanY = -(cy - MAPH / 2) * targetZoom;
  clampMapPan();
  applyMapTransform();
  hideMarkerTip();
  if (state.placesSelected) { /* keep panel untouched */ }
}

function onPlacesActivated() {
  initPlaces();
  const { W, H } = mapViewportSize();
  if (W > 20 && H > 20) {
    if (!state.placesFitted || state.mapPendingFit || !state.placesUserMoved && !state.placesZoomInitialised) {
      state.placesZoomInitialised = true;
      fitPlaces();
    } else {
      applyMapTransform();
    }
  } else {
    state.mapPendingFit = true;
  }
  renderPlacePanel();
}

function onPlaceSelectedFromRoute(id) { selectPlace(id, { fromRoute: true, updateHash: false }); }

function selectPlace(id, opts = {}) {
  const pl = PLACE[id]; if (!pl) return;
  state.placesSelected = id;
  if (!placesInitDone) initPlaces();
  // Ensure the marker is on screen at the current zoom; if not, recenter (do not change zoom).
  const { W, H } = mapViewportSize();
  if (W > 20 && !opts.noRecenter) {
    const [mx, my] = mapXY(pl.lat, pl.lng);
    const sx = W / 2 + state.placesPanX + (mx - MAPW / 2) * state.placesZoom;
    const sy = H / 2 + state.placesPanY + (my - MAPH / 2) * state.placesZoom;
    if (sx < 54 || sx > W - 54 || sy < 60 || sy > H - 60) {
      state.placesPanX = -(mx - MAPW / 2) * state.placesZoom;
      state.placesPanY = -(my - MAPH / 2) * state.placesZoom;
      clampMapPan();
    }
  }
  applyMapTransform();
  renderPlacePanel();
  if (opts.updateHash !== false) setHash('#places/place=' + encodeURIComponent(id));
  // on small screens, scroll panel into view inside its own area
  const panel = $('#placePanel'); if (panel) panel.scrollTop = 0;
}
function deselectPlace() {
  state.placesSelected = null;
  renderMapMarkers();
  renderPlacePanel();
  setHash('#places');
}

function renderPlacePanel() {
  const panel = $('#placePanel'); if (!panel) return;
  if (!state.placesSelected || !PLACE[state.placesSelected]) {
    panel.innerHTML = placeIndexHTML();
    return;
  }
  panel.innerHTML = placeDetailHTML(PLACE[state.placesSelected]);
}

function placeIndexHTML() {
  const rows = PLACES.map((pl, i) => {
    const t = placeTone(pl); const w = placeWeight(pl);
    return `<button type="button" class="place-row" data-place="${esc(pl.id)}" style="--lc:${t.color};--ls:${t.soft}">
      <span class="pr-num">${String(i + 1).padStart(2, '0')}</span>
      <span class="pr-main"><span class="pr-name"><span class="pr-dot"></span>${esc(pl.name)}</span><span class="pr-meta">${esc(pl.country)}${pl.region ? ' · ' + esc(pl.region) : ''}</span></span>
      <span class="pr-count" title="${w} linked people and moments">${w}</span>
    </button>`;
  }).join('');
  return `<div class="panel-head"><h2 class="panel-title">Places</h2><span class="panel-kicker">${PLACES.length}</span></div>
    <div class="place-list">${rows}</div>`;
}

function formatCoords(lat, lng) {
  const ns = lat >= 0 ? 'N' : 'S', ew = lng >= 0 ? 'E' : 'W';
  return `${Math.abs(lat).toFixed(2)}° ${ns} · ${Math.abs(lng).toFixed(2)}° ${ew}`;
}
function placeDetailHTML(pl) {
  const t = placeTone(pl);
  const people = (pl.personIds || []).map(id => PERSON[id]).filter(Boolean);
  const events = (pl.eventIds || []).map(id => EVENT[id]).filter(Boolean).sort((a, b) => String(a.sortDate || a.year).localeCompare(String(b.sortDate || b.year)));
  const peopleHTML = people.length ? `<div class="pd-chips">${people.map(p => `<button type="button" class="pd-chip" data-person="${esc(p.id)}" style="--pc:${LINE[p.line].color}"><span class="dot"></span>${esc(p.displayName)}</button>`).join('')}</div>` : `<p class="pd-empty">No people linked yet.</p>`;
  const eventsHTML = events.length ? events.map(e => `<button type="button" class="pd-event" data-event="${esc(e.id)}"><span class="pd-event-year">${esc(e.year || '·')}</span><span class="pd-event-title">${esc(e.title)}</span></button>`).join('') : `<p class="pd-empty">No events linked yet.</p>`;
  const toneLabel = pl.tone && LINE[pl.tone] ? `${LINE[pl.tone].label} line` : 'Research note';
  return `<button type="button" class="pd-back">${MINI.arrowL}<span>All places</span></button>
    <div class="pd-eyebrow"><span class="pd-dot" style="--lc:${t.color};--ls:${t.soft}"></span>${esc(toneLabel)} · ${esc(pl.country)}</div>
    <h2 class="pd-title">${esc(pl.name)}</h2>
    ${pl.modernName && pl.modernName !== pl.name ? `<p class="pd-modern">${esc(pl.modernName)}</p>` : ''}
    ${pl.historicNames ? `<p class="pd-historic">${esc(pl.historicNames)}</p>` : ''}
    ${pl.dates ? `<div class="pd-dates">${MINI.clock}<span>${esc(pl.dates)}</span></div>` : ''}
    <p class="pd-summary">${esc(pl.summary)}</p>
    <hr class="pd-rule">
    <div class="pd-history">${(pl.history || []).map(p => `<p>${esc(p)}</p>`).join('')}</div>
    <div class="pd-section">
      <div class="pd-section-title"><span>People</span><em>${people.length}</em></div>
      ${peopleHTML}
    </div>
    <div class="pd-section">
      <div class="pd-section-title"><span>Events</span><em>${events.length}</em></div>
      ${eventsHTML}
    </div>
    <p class="pd-coords">${formatCoords(pl.lat, pl.lng)} · ${esc(pl.region || '')}</p>`;
}

HOOKS.goPlace = function (placeId) {
  if (!PLACE[placeId]) return;
  closeTransient();
  activateView('places', { hash: false });
  onPlacesActivated();
  selectPlace(placeId, { fromRoute: false, updateHash: true });
};
