/* ═══════════════════════════════════════════════════════════════
   10 · TREE — fan chart (SVG), Ahnentafel card grid, pan/zoom, tooltip
   ═══════════════════════════════════════════════════════════════ */

const TREE = {
  cx: 550, cy: 550, R: 510, R0: 69,
  labelSizes: [22, 17.5, 14, 12, 10.6, 9.6, 8.8, 8.4, 8, 7.6, 7.2, 6.8],
  pedigree: { W: 1060, LEFT: 58, CONTENT_W: 1000, CARD_W: 166, GAP: 12, ROW_H: 90, CARD_H: 64, TOP: 74 }
};

function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }
function polar(r, deg, cx = TREE.cx, cy = TREE.cy) {
  const a = deg * Math.PI / 180;
  return [cx + r * Math.sin(a), cy - r * Math.cos(a)];
}
function arcPath(rIn, rOut, a0, a1, cx = TREE.cx, cy = TREE.cy) {
  const [x0, y0] = polar(rOut, a0, cx, cy), [x1, y1] = polar(rOut, a1, cx, cy);
  const [x2, y2] = polar(rIn, a1, cx, cy), [x3, y3] = polar(rIn, a0, cx, cy);
  const large = (a1 - a0) > 180 ? 1 : 0;
  return `M${x0.toFixed(2)} ${y0.toFixed(2)} A${rOut} ${rOut} 0 ${large} 1 ${x1.toFixed(2)} ${y1.toFixed(2)} L${x2.toFixed(2)} ${y2.toFixed(2)} A${rIn} ${rIn} 0 ${large} 0 ${x3.toFixed(2)} ${y3.toFixed(2)} Z`;
}

function treeInitUI() {
  if (treeInitUI._done) return; treeInitUI._done = true;
  // Stats
  const s = META.stats || {};
  $('#treeStats').innerHTML = [
    ['Generations', s.generations != null ? s.generations : MAX_GEN],
    ['People', s.people || PEOPLE.length],
    ['Places', s.places || PLACES.length],
    ['Sources', s.sources || SOURCES.length]
  ].map(([k, v]) => `<div><dt>${esc(k)}</dt><dd>${esc(v)}</dd></div>`).join('');

  // Legend
  $('#treeLegend').innerHTML = LINES.map(l => {
    const count = PEOPLE.filter(p => p.id !== ROOT_ID && p.line === l.id && AHN.has(p.id)).length;
    return `<button class="legend-btn" type="button" data-line="${esc(l.id)}" style="--lc:${l.color};--ls:${l.soft}" aria-pressed="false" title="${esc(l.blurb)}">
      <span class="legend-swatch"></span><span class="legend-name">${esc(l.id === 'boyer' ? 'Boyer & Nunnold' : l.name)}</span><span class="legend-count">${count}</span>
    </button>`;
  }).join('');

  // Generations selector
  const seg = $('#genSeg');
  const opts = generationOptions();
  $('#genSeg').innerHTML = '<span class="dock-label">Generations</span>' + opts.map(g =>
    `<button type="button" class="gen-btn" data-gens="${g}" aria-pressed="false">${g === 'all' ? 'All' : g}</button>`).join('');

  // Legend interactions
  const legend = $('#treeLegend');
  legend.addEventListener('click', e => {
    const btn = e.target.closest('.legend-btn'); if (!btn) return;
    const id = btn.dataset.line;
    state.focusedLine = state.focusedLine === id ? null : id;
    updateLegendState();
    if (state.layout === 'fan') applyFanEmphasis({});
    if (state.layout === 'pedigree') applyPedigreeEmphasis(state.focusedLine ? { lineId: state.focusedLine } : {});
    updateTreeReadout();
  });
  legend.addEventListener('mouseover', e => {
    const btn = e.target.closest('.legend-btn'); if (!btn) return;
    if (state.layout === 'fan') applyFanEmphasis({ lineId: btn.dataset.line });
    else applyPedigreeEmphasis({ lineId: btn.dataset.line });
  });
  legend.addEventListener('mouseout', e => {
    const btn = e.target.closest('.legend-btn'); if (!btn) return;
    if (state.layout === 'fan') applyFanEmphasis({});
    else applyPedigreeEmphasis({});
  });
  legend.addEventListener('focusin', e => {
    const btn = e.target.closest('.legend-btn'); if (!btn) return;
    if (state.layout === 'fan') applyFanEmphasis({ lineId: btn.dataset.line });
    else applyPedigreeEmphasis({ lineId: btn.dataset.line });
  });
  legend.addEventListener('focusout', () => {
    if (state.layout === 'fan') applyFanEmphasis({});
    else applyPedigreeEmphasis({});
  });

  // Generation selector
  seg.addEventListener('click', e => {
    const btn = e.target.closest('.gen-btn'); if (!btn || btn.dataset.gens === state.gens) return;
    state.gens = btn.dataset.gens;
    updateGenUI();
    renderTree();
    fitTree();
  });

  // Layout toggle
  $('#treeLayoutToggle').addEventListener('click', () => {
    state.layout = state.layout === 'fan' ? 'pedigree' : 'fan';
    updateLayoutUI();
    renderTree();
    fitTree();
    if (state.view === 'tree') setHash(hashFor('tree'));
  });

  // Zoom controls
  $('#treeZoomIn').addEventListener('click', () => {
    const r = $('#treeViewport').getBoundingClientRect();
    zoomTreeAt(r.left + r.width / 2, r.top + r.height / 2, 1.25);
  });
  $('#treeZoomOut').addEventListener('click', () => {
    const r = $('#treeViewport').getBoundingClientRect();
    zoomTreeAt(r.left + r.width / 2, r.top + r.height / 2, 0.8);
  });
  $('#treeFit').addEventListener('click', () => { state.focusedLine = null; updateLegendState(); fitTree(); });

  // Fan chart interactions
  const svg = $('#fanSvg');
  svg.addEventListener('mouseover', e => {
    const node = e.target.closest('.fan-arc, .fan-hub'); if (!node) return;
    enterFanNode(node, e);
  });
  svg.addEventListener('mousemove', e => {
    const node = e.target.closest('.fan-arc, .fan-hub'); if (!node) return;
    moveFanTip(e.clientX, e.clientY);
  });
  svg.addEventListener('mouseout', e => {
    const node = e.target.closest('.fan-arc, .fan-hub'); if (!node) return;
    if (e.relatedTarget && node.contains(e.relatedTarget)) return;
    leaveFanNode(node);
  });
  svg.addEventListener('focusin', e => {
    const node = e.target.closest('.fan-arc, .fan-hub'); if (!node) return;
    enterFanNode(node, null);
  });
  svg.addEventListener('focusout', e => {
    const node = e.target.closest('.fan-arc, .fan-hub'); if (!node) return;
    leaveFanNode(node);
  });
  svg.addEventListener('click', e => {
    if (state.suppressClick) return;
    const node = e.target.closest('.fan-arc.is-known, .fan-hub'); if (!node) return;
    const id = node.dataset.person; if (id) openPerson(id);
  });
  svg.addEventListener('keydown', e => {
    if (e.key !== 'Enter' && e.key !== ' ') return;
    const node = e.target.closest('.fan-arc.is-known, .fan-hub'); if (!node) return;
    e.preventDefault();
    if (node.dataset.person) openPerson(node.dataset.person);
  });

  const viewport = $('#treeViewport');
  viewport.addEventListener('wheel', e => {
    if (state.view !== 'tree') return;
    e.preventDefault();
    const factor = Math.exp(-e.deltaY * (e.ctrlKey ? 0.0045 : 0.0015));
    zoomTreeAt(e.clientX, e.clientY, factor);
  }, { passive: false });
  viewport.addEventListener('dblclick', e => {
    if (e.target.closest('.fan-arc, .fan-hub, .p-card')) return;
    const factor = e.shiftKey ? 0.8 : 1.25;
    zoomTreeAt(e.clientX, e.clientY, factor);
  });
  setupTreePan();

  // Pedigree interactions (delegated on wrap)
  const ped = $('#pedigreeWrap');
  ped.addEventListener('mouseover', e => {
    const card = e.target.closest('.p-card'); if (!card) return;
    applyPedigreeEmphasis({ personId: card.dataset.person });
  });
  ped.addEventListener('mouseout', e => {
    const card = e.target.closest('.p-card'); if (!card) return;
    if (e.relatedTarget && card.contains(e.relatedTarget)) return;
    applyPedigreeEmphasis({});
  });
  ped.addEventListener('focusin', e => {
    const card = e.target.closest('.p-card'); if (card) applyPedigreeEmphasis({ personId: card.dataset.person });
  });
  ped.addEventListener('focusout', () => applyPedigreeEmphasis({}));
  ped.addEventListener('click', e => {
    if (state.suppressClick) return;
    const card = e.target.closest('.p-card'); if (card) openPerson(card.dataset.person);
  });

  if ('ResizeObserver' in window) {
    let raf = 0;
    const ro = new ResizeObserver(() => {
      if (state.view !== 'tree') return;
      cancelAnimationFrame(raf);
      raf = requestAnimationFrame(() => {
        if (state.view !== 'tree') return;
        if (!state.treeUserMoved || state.pendingTreeFit) { fitTree(); state.pendingTreeFit = false; }
        else applyTreeTransform();
      });
    });
    ro.observe(viewport);
  }
}

function setupTreePan() {
  const viewport = $('#treeViewport');
  let drag = null;
  viewport.addEventListener('pointerdown', e => {
    if (e.pointerType === 'mouse' && e.button !== 0) return;
    drag = { id: e.pointerId, startX: e.clientX, startY: e.clientY, panX: state.treePanX, panY: state.treePanY, moved: false };
    // Capture only once a drag actually begins; capturing on pointerdown would retarget clicks away from arcs and cards.
  });
  viewport.addEventListener('pointermove', e => {
    if (!drag || e.pointerId !== drag.id) return;
    const dx = e.clientX - drag.startX, dy = e.clientY - drag.startY;
    if (!drag.moved && Math.hypot(dx, dy) > 4) {
      drag.moved = true; state.suppressClick = true;
      viewport.classList.add('is-dragging');
      hideFanTip();
      try { viewport.setPointerCapture(e.pointerId); } catch (err) {}
    }
    if (drag.moved) {
      state.treePanX = drag.panX + dx; state.treePanY = drag.panY + dy;
      state.treeUserMoved = true;
      applyTreeTransform();
    }
  });
  const end = e => {
    if (!drag || e.pointerId !== drag.id) return;
    const moved = drag.moved;
    drag = null; viewport.classList.remove('is-dragging');
    try { viewport.releasePointerCapture(e.pointerId); } catch (err) {}
    if (moved) setTimeout(() => { state.suppressClick = false; }, 80);
  };
  viewport.addEventListener('pointerup', end);
  viewport.addEventListener('pointercancel', end);
  viewport.addEventListener('click', e => {
    if (state.suppressClick) {
      e.stopPropagation(); e.preventDefault();
      state.suppressClick = false;
    }
  }, true);
  viewport.addEventListener('mouseleave', () => {
    if (!drag) { hideFanTip(); if (state.layout === 'fan') applyFanEmphasis({}); }
  });
}

function updateGenUI() {
  $$('#genSeg .gen-btn').forEach(b => {
    const on = b.dataset.gens === state.gens;
    b.classList.toggle('is-active', on);
    b.setAttribute('aria-pressed', on ? 'true' : 'false');
  });
}
function updateLayoutUI() {
  const fan = state.layout === 'fan';
  $('#fanWrap').hidden = !fan;
  const pw = $('#pedigreeWrap');
  pw.hidden = fan; pw.classList.toggle('is-visible', !fan);
  $('#treeLayoutLabel').textContent = fan ? 'Fan' : 'Pedigree';
  $('#treeLayoutToggle').setAttribute('aria-label', fan ? 'Layout: fan chart. Switch to pedigree grid' : 'Layout: pedigree grid. Switch to fan chart');
}
function updateLegendState() {
  $$('#treeLegend .legend-btn').forEach(b => {
    const on = b.dataset.line === state.focusedLine;
    b.classList.toggle('is-active', on);
    b.setAttribute('aria-pressed', on ? 'true' : 'false');
  });
}

function buildAncestorNodes(gens) {
  const nodes = new Map();
  if (ROOT) nodes.set(1, ROOT_ID);
  for (let g = 0; g < gens; g++) {
    const entries = Array.from(nodes.entries()).filter(([ahn]) => Math.floor(Math.log2(ahn)) === g);
    for (const [ahn, id] of entries) {
      const p = PERSON[id]; if (!p) continue;
      if (p.father && PERSON[p.father]) nodes.set(ahn * 2, p.father);
      if (p.mother && PERSON[p.mother]) nodes.set(ahn * 2 + 1, p.mother);
    }
  }
  return nodes;
}
function quadrantLineId(ahn, g) {
  if (g === 1) return ahn === 2 ? 'hancock' : 'morton';
  return LINES[((ahn >> (g - 2)) & 3)] ? LINES[((ahn >> (g - 2)) & 3)].id : 'hancock';
}
function isChordMidBottom(mid) { return mid > 90 && mid < 270; }

/* ───────── Fan chart ───────── */
function renderFan() {
  const gens = effectiveGens();
  const nodes = buildAncestorNodes(gens);
  const { cx, cy, R, R0 } = TREE;
  const ringW = (R - R0) / gens;
  const defs = [];
  let arcs = '';
  let guides = '';
  let labels = '';
  const starAngles = [];

  // subtle outer ticks
  let ticks = '';
  for (let i = 0; i < 180; i++) {
    const deg = i * 2; const major = i % 5 === 0;
    const [x0, y0] = polar(R + (major ? 7 : 8.5), deg);
    const [x1, y1] = polar(R + (major ? 15 : 12), deg);
    ticks += `<line x1="${x0.toFixed(1)}" y1="${y0.toFixed(1)}" x2="${x1.toFixed(1)}" y2="${y1.toFixed(1)}" stroke="#8f8574" stroke-width="${major ? 1 : .6}" opacity="${major ? .42 : .25}"/>`;
  }

  // concentric guides (drawn under arcs? drawn as subtle separators over gaps)
  let ringLines = '';
  for (let g = 1; g <= gens; g++) {
    const rr = R0 + g * ringW;
    ringLines += `<circle cx="${cx}" cy="${cy}" r="${Math.min(R, rr).toFixed(2)}" fill="none" stroke="rgba(31,28,24,.16)" stroke-width="${g === gens ? 1 : .7}" pointer-events="none"/>`;
  }
  ringLines += `<circle cx="${cx}" cy="${cy}" r="${(R + 24).toFixed(1)}" fill="none" stroke="rgba(176,138,74,.34)" stroke-width=".8" pointer-events="none"/>`;
  ringLines += `<circle cx="${cx}" cy="${cy}" r="${(R + 25.5).toFixed(1)}" fill="none" stroke="rgba(31,28,24,.07)" stroke-width=".6" pointer-events="none"/>`;

  const knownByGen = new Map();
  for (const [ahn, id] of nodes.entries()) {
    const g = Math.floor(Math.log2(ahn));
    if (g >= 10) { if (!knownByGen.has(g)) knownByGen.set(g, []); knownByGen.get(g).push(ahn); }
  }
  let labelIndex = 0;
  for (let g = 1; g <= gens; g++) {
    const span = 360 / (1 << g);
    const rIn = R0 + (g - 1) * ringW + 1.55;
    const rOut = R0 + g * ringW - 1.55;
    const labelR = (rIn + rOut) / 2;
    const fs = TREE.labelSizes[g - 1] || 8;
    const count = 1 << g;
    const deep = g >= 10;
    // For very deep generations the slots are too fine to draw one by one:
    // draw four soft quadrant bands (empty slots) and overlay only the known arcs.
    if (deep) {
      for (let q = 0; q < 4; q++) {
        const lq = LINES[q] || LINE.hancock;
        const qa0 = q * 90 + 0.5, qa1 = (q + 1) * 90 - 0.5;
        const dq = arcPath(rIn, rOut, qa0, qa1);
        arcs += `<path class="fan-arc is-unknown line-${esc(lq.id)}" data-ahn="band" data-unknown="1" data-line="${esc(lq.id)}" data-gen="${g}" d="${dq}" fill="${lq.soft}" opacity=".85"/>`;
        arcs += `<path class="fan-arc is-unknown line-${esc(lq.id)}" data-ahn="band" data-unknown="1" data-line="${esc(lq.id)}" data-gen="${g}" d="${dq}" fill="url(#fanEmptyPattern)" opacity=".55" pointer-events="none"/>`;
      }
    }
    const knownAhns = deep ? (knownByGen.get(g) || []).slice().sort((x, y) => x - y) : null;
    const iterCount = deep ? knownAhns.length : count;
    for (let k = 0; k < iterCount; k++) {
      const i = deep ? knownAhns[k] - count : k;
      const ahn = count + i;
      const a0 = i * span, a1 = (i + 1) * span, mid = (a0 + a1) / 2;
      const gap = Math.min(span * 0.11, 1.15);
      const s0 = a0 + gap / 2, s1 = a1 - gap / 2;
      const d = arcPath(rIn, rOut, s0, s1);
      const id = nodes.get(ahn);
      const p = id ? PERSON[id] : null;
      if (p) {
        const l = LINE[p.line] || LINE.hancock;
        const desc = `${p.displayName}, ${lifeString(p)}. ${CONF[p.confidence].label}. Open person record.`;
        arcs += `<path class="fan-arc is-known line-${esc(p.line)}" data-ahn="${ahn}" data-person="${esc(p.id)}" data-line="${esc(p.line)}" d="${d}" fill="${l.color}" tabindex="0" role="button" aria-label="${esc(desc)}"/>`;
        if (g <= 5) {
          const spanAvailDeg = (s1 - s0);
          const arcLen = labelR * spanAvailDeg * Math.PI / 180;
          const maxChars = Math.floor((arcLen - 8) / (fs * 0.585));
          if (maxChars >= 4 && arcLen >= 34) {
            const given1 = (p.given || '').split(/\s+/)[0] || '';
            const candidates = [p.displayName, given1 && p.surname ? `${given1} ${p.surname}` : '', p.surname, given1].filter(Boolean);
            const text = candidates.find(c => c.length <= maxChars);
            if (text) {
              const reverse = isChordMidBottom(mid);
              const [sx, sy] = polar(labelR, reverse ? s1 : s0);
              const [ex, ey] = polar(labelR, reverse ? s0 : s1);
              const pid = `fanLabelPath${labelIndex++}`;
              defs.push(`<path id="${pid}" d="M${sx.toFixed(2)} ${sy.toFixed(2)} A${labelR.toFixed(2)} ${labelR.toFixed(2)} 0 0 ${reverse ? 0 : 1} ${ex.toFixed(2)} ${ey.toFixed(2)}" fill="none"/>`);
              labels += `<text class="fan-label" data-ahn="${ahn}" data-person="${esc(p.id)}" data-line="${esc(p.line)}" data-fs="${fs}" font-size="${fs}" font-weight="${g <= 2 ? 600 : 700}" fill="#1d1a16"><textPath href="#${pid}" startOffset="50%" text-anchor="middle" dy="0.34em">${esc(text)}</textPath></text>`;
            }
          }
        }
      } else if (!deep) {
        const lid = quadrantLineId(ahn, g);
        const l = LINE[lid] || LINE.hancock;
        arcs += `<path class="fan-arc is-unknown line-${esc(lid)}" data-ahn="${ahn}" data-unknown="1" data-line="${esc(lid)}" data-gen="${g}" d="${d}" fill="${l.soft}" opacity=".9"/>`;
        arcs += `<path class="fan-arc is-unknown line-${esc(lid)}" data-ahn="${ahn}" data-unknown="1" data-line="${esc(lid)}" data-gen="${g}" d="${d}" fill="url(#fanEmptyPattern)" opacity=".82" pointer-events="none"/>`;
      }
    }
  }

  // outer quadrant labels
  const quadCenters = [45, 135, 225, 315];
  const quadLabels = LINES.slice(0, 4).map((l, i) => {
    const deg = quadCenters[i], r = R + 31;
    const [x, y] = polar(r, deg);
    const [x0, y0] = polar(R + 22, deg);
    return `<g class="fan-quadrant-label" data-line="${l.id}" pointer-events="none">
      <circle cx="${x0.toFixed(1)}" cy="${y0.toFixed(1)}" r="2.6" fill="${l.deep}" opacity=".85"/>
      <text x="${x.toFixed(1)}" y="${y.toFixed(1)}" text-anchor="middle" dominant-baseline="middle" fill="${l.deep}">${esc((l.id === 'boyer' ? 'BOYER' : l.name).toUpperCase())}</text>
    </g>`;
  }).join('');

  // hub
  const hubDots = LINES.slice(0, 4).map((l, i) => {
    const [x, y] = polar(60, 45 + i * 90, 0, 0);
    return `<circle cx="${x.toFixed(2)}" cy="${y.toFixed(2)}" r="2.3" fill="${l.color}" stroke="#223d31" stroke-width=".8"/>`;
  }).join('');
  const hub = `<g class="fan-hub" data-person="${esc(ROOT_ID)}" tabindex="0" role="button" aria-label="${esc(ROOT.displayName)}, the root of this tree. Open person record.">
    <circle cx="${cx}" cy="${cy}" r="71" fill="none" stroke="rgba(176,138,74,.55)" stroke-width=".9"/>
    <circle cx="${cx}" cy="${cy}" r="66" fill="#223d31" class="hub-disc"/>
    <circle cx="${cx}" cy="${cy}" r="59" fill="none" stroke="rgba(251,247,238,.2)" stroke-width=".8" class="hub-ring"/>
    <g transform="translate(${cx} ${cy})">
      ${hubDots}
      <text x="0" y="-25" text-anchor="middle" font-family="Manrope, sans-serif" font-weight="700" font-size="6.2" letter-spacing="1.7" fill="rgba(243,234,216,.62)">THE ROOT</text>
      <text x="0" y="-1" text-anchor="middle" font-family="'Cormorant Garamond', Georgia, serif" font-weight="500" font-size="35" fill="#fbf7ee">Quinn</text>
      <line x1="-21" y1="8" x2="21" y2="8" stroke="#d7bc8d" stroke-width=".8" opacity=".85"/>
      <text x="0" y="22" text-anchor="middle" font-family="Manrope, sans-serif" font-weight="700" font-size="6.8" letter-spacing="1.45" fill="#f0e5cf">MORTON HANCOCK</text>
    </g>
  </g>`;

  const svg = $('#fanSvg');
  svg.innerHTML = `<defs>
      <pattern id="fanEmptyPattern" width="5.5" height="5.5" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><line x1="0" y1="0" x2="0" y2="5.5" stroke="#8f8068" stroke-width=".9" opacity=".32"/></pattern>
      ${defs.join('')}
    </defs>
    <g class="fan-guide">${ticks}${ringLines}</g>
    <g class="fan-arcs">${arcs}</g>
    <g class="fan-labels">${labels}</g>
    <g class="fan-quads">${quadLabels}</g>
    ${hub}`;
  state.treeBaseW = 1100; state.treeBaseH = 1100;
  applyFanEmphasis({});
  updateTreeReadout(nodes.size);
  $('#treeReadout').textContent = readoutText();
}

function fanTipContentForPerson(p) {
  const l = LINE[p.line] || LINE.hancock;
  const place = p.birth && p.birth.place && !/^Dates not yet/i.test(p.birth.place) ? p.birth.place : '';
  return `<div class="tip-top"><span class="tip-dot"></span>${esc(l.label)} line<span class="tip-gen">${esc(generationName(p.generation))}</span></div>
    <div class="tip-name">${esc(p.displayName)}</div>
    <div class="tip-dates">${esc(lifeString(p))}</div>
    ${place ? `<div class="tip-place">${esc(place)}</div>` : ''}`;
}
function fanTipContentUnknown(lineId, g) {
  const l = LINE[lineId] || LINE.hancock;
  return `<div class="tip-top"><span class="tip-dot"></span>${esc(l.label)} line<span class="tip-gen">${esc(generationName(g))}</span></div>
    <div class="tip-name">Unknown ancestor</div>`;
}
function showFanTipHTML(html, lineColor, clientX, clientY) {
  const tip = $('#fanTip');
  tip.style.setProperty('--tip-line', lineColor || 'var(--brass)');
  tip.innerHTML = html;
  tip.classList.add('is-visible');
  moveFanTip(clientX, clientY);
}
function moveFanTip(clientX, clientY) {
  const tip = $('#fanTip'), vp = $('#treeViewport');
  if (!tip.classList.contains('is-visible')) return;
  const rect = vp.getBoundingClientRect();
  const tw = tip.offsetWidth, th = tip.offsetHeight;
  let x = clientX - rect.left + 20;
  let y = clientY - rect.top + 20;
  if (x + tw > rect.width - 12) x = clientX - rect.left - tw - 18;
  if (y + th > rect.height - 14) y = clientY - rect.top - th - 18;
  x = Math.max(10, Math.min(x, rect.width - tw - 10));
  y = Math.max(10, Math.min(y, rect.height - th - 10));
  tip.style.left = x + 'px'; tip.style.top = y + 'px';
}
function hideFanTip() { const tip = $('#fanTip'); if (tip) tip.classList.remove('is-visible'); }

function enterFanNode(node, evt) {
  const vpRect = $('#treeViewport').getBoundingClientRect();
  let cx, cy;
  if (evt) { cx = evt.clientX; cy = evt.clientY; }
  else { const r = node.getBoundingClientRect(); cx = r.left + r.width / 2; cy = r.top + Math.min(r.height / 2, 120); }
  if (node.classList.contains('fan-hub')) {
    const p = ROOT;
    applyFanEmphasis({ personId: p.id });
    showFanTipHTML(fanTipContentForPerson(p), LINE[p.line].color, cx, cy);
  } else if (node.dataset.person) {
    const p = PERSON[node.dataset.person]; if (!p) return;
    applyFanEmphasis({ personId: p.id });
    showFanTipHTML(fanTipContentForPerson(p), LINE[p.line].color, cx, cy);
  } else if (node.dataset.unknown) {
    const lid = node.dataset.line || 'hancock', g = parseInt(node.dataset.gen, 10) || 1;
    applyFanEmphasis({ lineId: lid });
    showFanTipHTML(fanTipContentUnknown(lid, g), LINE[lid].color, cx, cy);
  }
}
function leaveFanNode(node) {
  hideFanTip();
  if (state.layout === 'fan') applyFanEmphasis({});
}

function applyFanEmphasis(opts = {}) {
  const svg = $('#fanSvg'); if (!svg) return;
  let emberIds = null, lineId = null;
  if (opts.personId) emberIds = new Set(lineageChain(opts.personId));
  else if (opts.lineId) lineId = opts.lineId;
  else if (state.focusedLine) lineId = state.focusedLine;
  const active = !!(emberIds || lineId);
  svg.classList.toggle('has-emphasis', active);
  $$('.fan-arc.is-known', svg).forEach(el => {
    const on = emberIds ? emberIds.has(el.dataset.person) : (lineId ? el.dataset.line === lineId : false);
    el.classList.toggle('is-ember', on);
  });
  $$('.fan-label', svg).forEach(el => {
    const on = emberIds ? emberIds.has(el.dataset.person) : (lineId ? el.dataset.line === lineId : false);
    el.classList.toggle('is-ember', on);
  });
  $$('.fan-quadrant-label', svg).forEach(el => {
    el.style.opacity = active ? (emberIds ? (el.dataset.line === (ROOT.line || 'hancock') ? .9 : .35) : (el.dataset.line === lineId ? 1 : .3)) : .9;
  });
  const hub = $('.fan-hub', svg);
  if (hub) hub.classList.toggle('is-ember', emberIds ? emberIds.has(ROOT_ID) : false);
}

/* ───────── Pedigree / Ahnentafel grid ───────── */
function renderPedigree() {
  const gens = effectiveGens();
  const nodes = buildAncestorNodes(gens);
  const P = TREE.pedigree;
  const byGen = Array.from({ length: gens + 1 }, () => []);
  for (const [ahn, id] of nodes.entries()) {
    const g = Math.floor(Math.log2(ahn));
    if (g <= gens) byGen[g].push([ahn, id]);
  }
  byGen.forEach(row => row.sort((a, b) => a[0] - b[0]));
  const baseW = P.W;
  const H = P.TOP + gens * P.ROW_H + P.CARD_H + 40;

  const pos = new Map(); // ahn -> {x,y,w,h,id}
  byGen.forEach((row, g) => {
    const n = row.length; if (!n) return;
    const rowW = n * P.CARD_W + (n - 1) * P.GAP;
    const startX = P.LEFT + (P.CONTENT_W - rowW) / 2;
    row.forEach(([ahn, id], i) => {
      pos.set(ahn, { x: startX + i * (P.CARD_W + P.GAP), y: P.TOP + g * P.ROW_H, w: P.CARD_W, h: P.CARD_H, id, g });
    });
  });

  // connectors
  let links = '';
  for (const [ahn, pc] of pos.entries()) {
    if (ahn === 1) continue;
    const parentAhn = Math.floor(ahn / 2);
    const ch = pos.get(parentAhn); if (!ch) continue;
    // verify relationship in data (avoid drawing through an unnamed assumption)
    const isFather = ahn % 2 === 0;
    const childPerson = PERSON[ch.id];
    if (!childPerson) continue;
    const linked = isFather ? childPerson.father === pc.id : childPerson.mother === pc.id;
    if (!linked) continue;
    const pcenter = pc.x + pc.w / 2, ccenter = ch.x + ch.w / 2;
    const cBottom = ch.y + ch.h;
    const pTop = pc.y;
    const midY = cBottom + (pTop - cBottom) / 2;
    const l = LINE[PERSON[pc.id].line] || LINE.hancock;
    links += `<path class="poly-line" data-child="${parentAhn}" data-parent="${ahn}" d="M${ccenter.toFixed(1)} ${cBottom} L${ccenter.toFixed(1)} ${midY.toFixed(1)} L${pcenter.toFixed(1)} ${midY.toFixed(1)} L${pcenter.toFixed(1)} ${pTop}" stroke="${l.deep}"/>`;
  }

  let cards = '';
  byGen.forEach((row, g) => {
    row.forEach(([ahn, id]) => {
      const p = PERSON[id], c = pos.get(ahn), l = LINE[p.line] || LINE.hancock;
      const isRoot = ahn === 1;
      const life = isRoot ? 'The root · living' : shortDatesForList(p);
      const name = p.displayName || p.name;
      cards += `<button type="button" class="p-card line-${esc(p.line)}${isRoot ? ' is-root' : ''}" data-ahn="${ahn}" data-person="${esc(p.id)}" data-line="${esc(p.line)}" style="left:${c.x.toFixed(1)}px;top:${c.y.toFixed(1)}px;width:${c.w}px;height:${c.h}px;--pc:${l.color};--ps:${l.soft};--pd:${l.deep}" aria-label="${esc(name)}, ${esc(life)}. ${isRoot ? 'Root. ' : ''}Open person record.">
        <span class="p-avatar" aria-hidden="true">${esc(initials(p))}</span>
        <span class="p-text"><span class="p-name">${esc(name)}</span><span class="p-life">${esc(life)}</span></span>
      </button>`;
    });
  });

  let rowLabels = '';
  byGen.forEach((row, g) => {
    const y = P.TOP + g * P.ROW_H + P.CARD_H / 2;
    rowLabels += `<span class="pedigree-row-label" style="top:${y}px">${g === 0 ? 'Root' : ROMAN[g] || g}</span>`;
  });

  const wrap = $('#pedigreeWrap');
  wrap.style.width = baseW + 'px'; wrap.style.height = H + 'px';
  wrap.innerHTML = `<div class="pedigree-grid" id="pedigreeGrid" style="width:${baseW}px;height:${H}px">
    <svg class="pedigree-links" width="${baseW}" height="${H}" viewBox="0 0 ${baseW} ${H}" aria-hidden="true">${links}</svg>
    ${rowLabels}
    ${cards}
  </div>`;
  state.treeBaseW = baseW; state.treeBaseH = H;
  applyPedigreeEmphasis({});
  updateTreeReadout(nodes.size);
}

function applyPedigreeEmphasis(opts = {}) {
  const grid = $('#pedigreeGrid'); if (!grid) return;
  let emberIds = null, lineId = null;
  if (opts.personId) emberIds = new Set(lineageChain(opts.personId));
  else if (opts.lineId) lineId = opts.lineId;
  else if (state.focusedLine) lineId = state.focusedLine;
  const active = !!(emberIds || lineId);
  grid.classList.toggle('has-emphasis', active);
  $$('.p-card', grid).forEach(el => {
    const on = emberIds ? emberIds.has(el.dataset.person) : (lineId ? el.dataset.line === lineId : false);
    el.classList.toggle('is-ember', on); el.classList.toggle('is-dim', active && !on);
  });
  $$('.poly-line', grid).forEach(el => {
    const on = emberIds ? (emberIds.has(PERSON_BY_AHN.get(+el.dataset.child) || '') && emberIds.has(PERSON_BY_AHN.get(+el.dataset.parent) || '')) : (lineId ? (PERSON[PERSON_BY_AHN.get(+el.dataset.parent)] || {}).line === lineId : false);
    el.style.opacity = active ? (on ? '.95' : '.1') : '.55';
    el.setAttribute('stroke-width', on ? '2.1' : '1.35');
  });
  $$('.pedigree-row-label', grid).forEach(el => { el.style.opacity = active ? .35 : 1; });
}

/* ───────── Render orchestration & transforms ───────── */
function updateTreeReadout(count) {
  if (typeof count !== 'number') count = buildAncestorNodes(effectiveGens()).size;
  const el = $('#treeReadout'); if (!el) return;
  el.textContent = readoutText(count);
}
function readoutText(count) {
  const n = typeof count === 'number' ? count : buildAncestorNodes(effectiveGens()).size;
  if (state.treeLocated && PERSON[state.treeLocated]) return `Located · ${PERSON[state.treeLocated].displayName}`;
  if (state.focusedLine && LINE[state.focusedLine]) {
    const c = PEOPLE.filter(p => p.id !== ROOT_ID && p.line === state.focusedLine && AHN.has(p.id)).length;
    return `${LINE[state.focusedLine].name} line · ${c} ancestor${c === 1 ? '' : 's'}`;
  }
  return `${effectiveGens()} generations · ${n} ${n === 1 ? 'person' : 'people'}`;
}
function renderTree() {
  updateLayoutUI();
  if (state.layout === 'fan') renderFan(); else renderPedigree();
  updateTreeReadout();
}

function treeAreaForFit() {
  const vp = $('#treeViewport');
  const w = vp.clientWidth, h = vp.clientHeight;
  const small = window.innerWidth <= 760;
  const px = small ? 12 : 30;
  const top = small ? 10 : 18;
  const bottom = small ? 76 : 86;
  return { w, h, availW: Math.max(80, w - px * 2), availH: Math.max(80, h - top - bottom), padX: px, top, bottom };
}
function fitTree() {
  if (!ROOT) return;
  if (state.layout === 'fan') { state.treeBaseW = 1100; state.treeBaseH = 1100; }
  else if (!$('#pedigreeWrap').innerHTML) { renderPedigree(); }
  const area = treeAreaForFit();
  if (area.w < 20 || area.h < 20) { state.pendingTreeFit = true; return; }
  const z = Math.min(area.availW / state.treeBaseW, area.availH / state.treeBaseH);
  state.treeZoom = clamp(z, 0.12, 4.5);
  state.treePanX = 0;
  state.treePanY = (area.top - area.bottom) / 2;
  state.treeUserMoved = false;
  state.pendingTreeFit = false;
  applyTreeTransform();
}
function updateFanLabelVisibility() {
  if (state.layout !== 'fan') return;
  const z = state.treeZoom || 1;
  $$('#fanSvg .fan-label').forEach(el => {
    const fs = parseFloat(el.dataset.fs || '12');
    el.classList.toggle('is-label-hidden', z * fs < 7.2);
  });
}
function applyTreeTransform() {
  const canvas = $('#treeCanvas'); if (!canvas) return;
  const w = state.layout === 'fan' ? 1100 : state.treeBaseW;
  const h = state.layout === 'fan' ? 1100 : state.treeBaseH;
  canvas.style.width = w + 'px'; canvas.style.height = h + 'px';
  $('#fanWrap').style.width = '1100px'; $('#fanWrap').style.height = '1100px';
  canvas.style.transform = `translate(calc(-50% + ${state.treePanX.toFixed(2)}px), calc(-50% + ${state.treePanY.toFixed(2)}px)) scale(${state.treeZoom.toFixed(4)})`;
  updateFanLabelVisibility();
}
function zoomTreeAt(clientX, clientY, factor) {
  const vp = $('#treeViewport'), rect = vp.getBoundingClientRect();
  const px = clientX - (rect.left + rect.width / 2);
  const py = clientY - (rect.top + rect.height / 2);
  const z0 = state.treeZoom, z1 = clamp(z0 * factor, 0.12, 4.5);
  if (Math.abs(z1 - z0) < 0.0001) return;
  const ux = (px - state.treePanX) / z0, uy = (py - state.treePanY) / z0;
  state.treePanX = px - ux * z1; state.treePanY = py - uy * z1;
  state.treeZoom = z1; state.treeUserMoved = true; state.pendingTreeFit = false;
  applyTreeTransform();
}

function onTreeActivated(opts = {}) {
  treeInitUI();
  updateGenUI(); updateLayoutUI(); updateLegendState();
  if (!renderTree._done) {
    renderTree._done = true;
    renderTree();
    state.pendingTreeFit = true;
  }
  requestAnimationFrame(() => {
    if (state.view !== 'tree') return;
    if (state.pendingTreeFit || opts.changed) {
      if (state.pendingTreeFit) fitTree();
      else if (state.layout === 'fan') { /* keep user position when returning */ applyTreeTransform(); }
      else applyTreeTransform();
    }
    state.pendingTreeFit = false;
  });
}

/* Called from the person drawer's "View in tree" button. */
function locatePersonInTree(id) {
  const p = PERSON[id]; if (!p) return;
  const ahn = AHN.get(id);
  if (!ahn) {
    state.layout = 'fan';
    updateLayoutUI(); renderTree(); fitTree();
    setHash(hashFor('tree'));
    toast(`${p.displayName} is collateral family, not on the direct ancestor fan.`);
    return;
  }
  const depth = Math.floor(Math.log2(ahn));
  // Make sure the person is within the selected generations.
  if (depth > effectiveGens()) {
    if (state.gens !== 'all') {
      const opts = generationOptions().filter(x => x !== 'all');
      const fit = opts.find(n => n >= depth);
      state.gens = fit ? String(fit) : 'all';
    }
  }
  state.layout = 'fan';
  renderTree(); updateGenUI(); updateLayoutUI();
  if (state.focusedLine) { state.focusedLine = null; updateLegendState(); }
  // First compute fit zoom, then center on the arc.
  const area = treeAreaForFit();
  const gens = effectiveGens();
  const ringW = (TREE.R - TREE.R0) / gens;
  const span = 360 / (1 << depth), idx = ahn - (1 << depth);
  const angle = (idx + 0.5) * span, r = TREE.R0 + (depth - 0.5) * ringW;
  const [x, y] = polar(r, angle);
  const zFit = Math.min(area.availW / 1100, area.availH / 1100);
  const z = clamp(Math.max(zFit * 1.32, Math.min(0.95, zFit * 1.6)), 0.2, 1.45);
  state.treeZoom = z;
  // center the arc in the usable viewport region (slightly above center)
  const vp = $('#treeViewport'), w = vp.clientWidth, h = vp.clientHeight;
  const usableCenterY = (area.top + (h - area.bottom)) / 2;
  state.treePanX = -(x - TREE.cx) * z;
  state.treePanY = usableCenterY - h / 2 - (y - TREE.cy) * z;
  state.treeUserMoved = true; state.pendingTreeFit = false;
  applyTreeTransform();
  // emphasis / pulse
  state.treeLocated = id;
  updateTreeReadout();
  $$('.fan-arc.is-located', $('#fanSvg')).forEach(el => el.classList.remove('is-located'));
  const arc = $(`.fan-arc[data-ahn="${ahn}"]`, $('#fanSvg'));
  if (arc) { arc.classList.add('is-located'); arc.focus({ preventScroll: true }); }
  applyFanEmphasis({ personId: id });
  clearTimeout(state.treeLocatedTimer);
  state.treeLocatedTimer = setTimeout(() => {
    state.treeLocated = null;
    $$('.fan-arc.is-located', $('#fanSvg')).forEach(el => el.classList.remove('is-located'));
    if (state.layout === 'fan') applyFanEmphasis({});
    updateTreeReadout();
  }, 3600);
}
