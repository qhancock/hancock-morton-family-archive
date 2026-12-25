/* ═══════════════════════════════════════════════════════════════
   01 · CORE — data indexes, formatting, token rendering, shared cards
   ═══════════════════════════════════════════════════════════════ */
'use strict';

const DATA = window.__DATA__;
const WORLD = window.__WORLD__ || [];
const PEOPLE = DATA.people, SOURCES = DATA.sources, ARTIFACTS = DATA.artifacts,
      EVENTS = DATA.events, PLACES = DATA.places, CHAPTERS = DATA.chapters,
      ERAS = DATA.eras, LINES = DATA.lines, DOWNLOADS = DATA.downloads || [];
const META = DATA.meta;

const PERSON = Object.fromEntries(PEOPLE.map(p => [p.id, p]));
const SOURCE = Object.fromEntries(SOURCES.map(s => [s.id, s]));
const ARTIFACT = Object.fromEntries(ARTIFACTS.map(a => [a.id, a]));
const EVENT = Object.fromEntries(EVENTS.map(e => [e.id, e]));
const PLACE = Object.fromEntries(PLACES.map(p => [p.id, p]));
const CHAPTER = Object.fromEntries(CHAPTERS.map(c => [c.id, c]));
const LINE = Object.fromEntries(LINES.map(l => [l.id, l]));
const SOURCE_NUM = new Map(SOURCES.map((s, i) => [s.id, i + 1]));
const ARTIFACT_NUM = new Map(ARTIFACTS.map((a, i) => [a.id, i + 1]));
const ROOT_ID = META.rootPersonId;
const ROOT = PERSON[ROOT_ID];
const MAX_GEN = Math.max(...PEOPLE.map(p => p.generation));

const CONF = {
  documented: { label: 'Documented', cls: 'documented', blurb: 'A record or testimony states it.' },
  family: { label: 'Family-reported', cls: 'family', blurb: 'Family memory.' },
  lead: { label: 'Lead', cls: 'lead', blurb: 'A clue, not proof.' },
  unknown: { label: 'Unknown', cls: 'unknown', blurb: 'No source found.' }
};

const MINI = {
  external: '<svg viewBox="0 0 24 24" width="13" height="13" aria-hidden="true"><path d="M9 5H5v14h14v-4M13.5 4.5H19.5V10.5M19 5 10.5 13.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
  arrowR: '<svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true"><path d="M4 12h15M13.5 6.5 19 12l-5.5 5.5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>',
  arrowL: '<svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true"><path d="M20 12H5M10.5 6.5 5 12l5.5 5.5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>',
  pin: '<svg viewBox="0 0 24 24" width="12" height="12" aria-hidden="true"><path d="M12 21s6.2-5.6 6.2-10.4A6.2 6.2 0 0 0 5.8 10.6C5.8 15.4 12 21 12 21Z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><circle cx="12" cy="10.4" r="2.1" fill="none" stroke="currentColor" stroke-width="1.4"/></svg>',
  close: '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="m6 6 12 12M18 6 6 18" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>',
  book: '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M4.5 5.7c2.6-1 5.2-.7 7.5.8 2.3-1.5 4.9-1.8 7.5-.8v13.1c-2.6-1-5.2-.7-7.5.8-2.3-1.5-4.9-1.8-7.5-.8zM12 6.5v13.1" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/></svg>',
  data: '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M5 6.5c0-1.4 3.1-2.5 7-2.5s7 1.1 7 2.5-3.1 2.5-7 2.5-7-1.1-7-2.5Zm0 0v5.5c0 1.4 3.1 2.5 7 2.5s7-1.1 7-2.5V6.5m-14 5.5V18c0 1.4 3.1 2.5 7 2.5s7-1.1 7-2.5v-6" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>',
  doc: '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M6 3.8h8.4L18 7.4v12.8H6zM14 3.8v4h4M9 11.5h6M9 15h4" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/></svg>',
  search: '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><circle cx="10.8" cy="10.8" r="6.2" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>',
  clock: '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><circle cx="12" cy="12" r="8.2" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M12 7.5V12l3.1 2" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
  image: '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><rect x="4" y="5.5" width="16" height="13" rx="1.3" fill="none" stroke="currentColor" stroke-width="1.5"/><circle cx="9" cy="10.2" r="1.5" fill="none" stroke="currentColor" stroke-width="1.3"/><path d="m5.5 17 4.2-4.2 2.9 2.7 2.7-2.8 3.2 3.1" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/></svg>',
  pinBig: '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M12 21s6.2-5.6 6.2-10.4A6.2 6.2 0 0 0 5.8 10.6C5.8 15.4 12 21 12 21Z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/><circle cx="12" cy="10.4" r="2.1" fill="none" stroke="currentColor" stroke-width="1.4"/></svg>',
  person: '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><circle cx="12" cy="8.2" r="3.4" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M5.2 19.4c.7-3.2 3.5-5 6.8-5s6.1 1.8 6.8 5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>',
  info: '<svg viewBox="0 0 24 24" width="17" height="17" aria-hidden="true"><circle cx="12" cy="12" r="8.4" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M12 10.8v5.1M12 7.7v.2" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>'
};

const $ = (sel, root = document) => root.querySelector(sel);
const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));

function esc(v) {
  return String(v == null ? '' : v)
    .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
}
function attr(v) { return esc(v); }
function lineVar(l) {
  return `--lc:${l.color};--ld:${l.deep};--ls:${l.soft};`;
}
function personLine(p) { return LINE[p.line] || LINE.hancock; }
function lineOfPersonId(id) { const p = PERSON[id]; return p ? LINE[p.line] : null; }
function slugToClass(s) { return String(s || '').replace(/[^a-z0-9]+/gi, '-').toLowerCase(); }

/* Ahnentafel numbers derived from father/mother links, rooted at Quinn. */
function computeAhnentafel() {
  const map = new Map();
  if (!ROOT) return map;
  const queue = [[ROOT.id, 1]];
  map.set(ROOT.id, 1);
  while (queue.length) {
    const [id, n] = queue.shift();
    const p = PERSON[id]; if (!p) continue;
    if (p.father && PERSON[p.father] && !map.has(p.father)) { map.set(p.father, n * 2); queue.push([p.father, n * 2]); }
    if (p.mother && PERSON[p.mother] && !map.has(p.mother)) { map.set(p.mother, n * 2 + 1); queue.push([p.mother, n * 2 + 1]); }
  }
  return map;
}
const AHN = computeAhnentafel();
const PERSON_BY_AHN = new Map(Array.from(AHN.entries()).map(([id, n]) => [n, id]));

/* Parent → children lookup, for family tab and lineage paths. */
const PARENT_OF = {};
PEOPLE.forEach(p => {
  if (p.father) (PARENT_OF[p.id] ||= []).push(p.father);
  if (p.mother) (PARENT_OF[p.id] ||= []).push(p.mother);
});
function ancestorsPathToRoot(id) {
  const out = [];
  let cur = id, guard = 0;
  while (cur && guard++ < 30) {
    out.push(cur);
    const p = PERSON[cur];
    if (!p) break;
    if (cur === ROOT_ID) break;
    const parentId = (p.father && PERSON[p.father] && AHN.get(p.father) && (p.mother ? true : true)) ? null : null;
    // Choose the parent that lies on the direct path to root.
    let next = null;
    if (p.father && PERSON[p.father]) {
      if (isAncestorOf(p.father, ROOT_ID)) next = p.father;
      else if (p.mother && PERSON[p.mother] && isAncestorOf(p.mother, ROOT_ID)) next = p.mother;
    } else if (p.mother && PERSON[p.mother]) next = p.mother;
    if (!next) break;
    cur = next;
  }
  return out;
}
function isAncestorOf(ancestorId, descendantId) {
  if (!ancestorId || !descendantId) return false;
  const seen = new Set(); const stack = [descendantId];
  while (stack.length) {
    const id = stack.pop(); if (seen.has(id)) continue; seen.add(id);
    const p = PERSON[id]; if (!p) continue;
    if (p.father === ancestorId || p.mother === ancestorId) return true;
    if (p.father) stack.push(p.father);
    if (p.mother) stack.push(p.mother);
  }
  return false;
}
function descendantsOf(id) {
  const out = new Set([id]);
  let added = true;
  while (added) {
    added = false;
    PEOPLE.forEach(p => {
      if (!out.has(p.id) && ((p.father && out.has(p.father)) || (p.mother && out.has(p.mother)))) { out.add(p.id); added = true; }
    });
  }
  return out;
}

/* The direct line from the root down to a person: root → … → person. */
function lineageChain(id) {
  if (!PERSON[id]) return [];
  const chain = [ROOT_ID];
  let cur = ROOT_ID, guard = 0;
  while (cur !== id && guard++ < 40) {
    const next = PEOPLE.find(p => (p.father === cur || p.mother === cur) && (p.id === id || isAncestorOf(p.id, id)));
    if (!next) break;
    chain.push(next.id); cur = next.id;
  }
  return chain;
}

function sourceNum(id) { return SOURCE_NUM.get(id) || '?'; }
function sourceById(id) { return SOURCE[id] || null; }
function lifeString(p) {
  if (!p) return '';
  const rawB = p.birth && p.birth.display ? p.birth.display : '';
  const b = p.birth && p.birth.date ? rawB : (/not yet|not recorded|^living$/i.test(rawB) ? '' : rawB.replace(/^About /, 'c. '));
  if (p.living === true) return b ? `Born ${b}` : 'Living';
  let d = '';
  if (p.death && p.death.date) d = p.death.display;
  else if (p.living === false && p.death && p.death.display && !/not yet/i.test(p.death.display)) {
    const dd = p.death.display;
    if (/^After 1873/.test(dd)) d = 'after 1873 (date unresolved)';
    else if (/^Not yet/i.test(dd)) d = '';
    else d = dd;
  } else if (p.living === null) {
    d = 'later life unrecorded';
  }
  if (b && d) return `${b} – ${d}`;
  if (b) return b;
  if (d) return d === 'later life unrecorded' ? d : `Died ${d}`;
  return 'Dates not yet found';
}
function shortDatesForList(p) {
  // compact life span used on small cards
  const s = lifeString(p);
  return s.replace(' – later life unrecorded', ' – later life unrecorded').replace(/^Born /, 'b. ');
}
const GEN_NAMES = ['Root', 'Parents', 'Grandparents', 'Great-grandparents', '2× great-grandparents', '3× great-grandparents', '4× great-grandparents', '5× great-grandparents', '6× great-grandparents', '7× great-grandparents'];
function generationName(gen) { return GEN_NAMES[gen] || `${gen - 2}× great-grandparents`; }
const ROMAN = ['0', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII'];
function generationRoman(gen) { if (gen < 0) return '\u2014'; return ROMAN[gen + 1] || String(gen + 1); }
function wordNumber(n) {
  return ['Zero', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Eleven', 'Twelve'][n] || String(n);
}

/* Person initials for monograms. */
function initials(p) {
  if (p.monogram) return p.monogram;
  const g = (p.given || '').split(/\s+/)[0] || p.displayName || '';
  const s = p.surname || '';
  return ((g[0] || '') + (s[0] || '')).toUpperCase() || '·';
}

/* ───────── Markup tokens: [[S8]] [[p:id|label]] [[place:id|label]] + **bold** *italic* ───────── */
function fmtSegment(seg) {
  let s = esc(seg);
  s = s.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');
  s = s.replace(/\*(.+?)\*/g, '<em>$1</em>');
  return s;
}
function renderRich(text, opts = {}) {
  const raw = String(text == null ? '' : text);
  const re = /\[\[(.+?)\]\]/g;
  let out = '', last = 0, m;
  while ((m = re.exec(raw))) {
    out += fmtSegment(raw.slice(last, m.index));
    const tok = m[1];
    if (/^S\d+$/.test(tok)) {
      const src = SOURCE[tok];
      const n = sourceNum(tok);
      out += `<button type="button" class="cite" data-source="${esc(tok)}" aria-label="Source ${n}${src ? ': ' + attr(src.shortTitle) : ''}" title="${src ? attr(src.shortTitle) : 'Source'}">${n}</button>`;
    } else if (tok.startsWith('p:')) {
      const [id, ...rest] = tok.slice(2).split('|');
      const label = rest.join('|') || (PERSON[id] ? PERSON[id].displayName : id);
      if (PERSON[id]) out += `<button type="button" class="inline-person" data-person="${esc(id)}">${esc(label)}</button>`;
      else out += esc(label);
    } else if (tok.startsWith('place:')) {
      const [id, ...rest] = tok.slice(6).split('|');
      const label = rest.join('|') || (PLACE[id] ? PLACE[id].name : id);
      if (PLACE[id]) out += `<button type="button" class="inline-place" data-place="${esc(id)}">${esc(label)}</button>`;
      else out += esc(label);
    } else {
      out += esc(tok);
    }
    last = re.lastIndex;
  }
  out += fmtSegment(raw.slice(last));
  return out;
}
const TOKEN_RE = /\[\[(.+?)\]\]/g;
function chapterSourceIds(ch) {
  const ids = new Set(ch.sourceIds || []);
  (ch.paragraphs || []).forEach(p => { for (const m of p.matchAll(TOKEN_RE)) if (/^S\d+$/.test(m[1]) && SOURCE[m[1]]) ids.add(m[1]); });
  return Array.from(ids).sort((a, b) => sourceNum(a) - sourceNum(b));
}

function sourceRelClass(rel) {
  const r = String(rel || '');
  if (['rel-high', 'rel-med', 'rel-low'].includes(r)) return r;
  if (/^High/.test(r) || /primary|with scan|well-sourced|near-contemporary/i.test(r)) return 'rel-high';
  if (/^Low/.test(r) || /lead only|not reviewed|probable sibling|unverified|secondary/i.test(r)) return 'rel-low';
  return 'rel-med';
}
function sourceLinkActions(s) {
  let html = '';
  if (s.url) html += `<a class="src-link" href="${esc(s.url)}" target="_blank" rel="noopener noreferrer">Open source ${MINI.external}</a>`;
  if (s.file) html += `<a class="src-link" href="${esc(s.file)}" target="_blank" rel="noopener">${s.file.endsWith('.pdf') ? 'View scan (PDF)' : 'View image'}</a>`;
  if (!s.url && !s.file) html += `<span class="src-onfile">No public link.</span>`;
  return html;
}
function sourceCardHTML(s, opts = {}) {
  if (!s) return '';
  const n = sourceNum(s.id);
  const body = opts.noQuote ? '' : `<blockquote class="src-quote">${esc(s.quote)}</blockquote>`;
  return `<article class="src-card" id="source-${esc(s.id)}" data-source-card="${esc(s.id)}">
    <div class="src-head">
      <span class="src-num">${String(n).padStart(2, '0')}</span>
      <div class="src-main">
        <h4 class="src-title">${esc(s.shortTitle)}</h4>
        <p class="src-meta">${esc(s.fullTitle)}<br>${esc(s.publisher)}${s.date ? ' · ' + esc(s.date) : ''}</p>
      </div>
      <span class="src-rel ${sourceRelClass(s.reliabilityBand || s.reliability)}">${esc(s.reliability || "Source")}</span>
    </div>
    ${body}
    ${s.note ? `<p class="src-note">${esc(s.note)}</p>` : ''}
    <div class="src-actions">${sourceLinkActions(s)}${opts.evidenceButton === false ? '' : ''}</div>
  </article>`;
}

/* artifact helpers */
function artifactLines(a) {
  if (a.lineIds && a.lineIds.length) return a.lineIds;
  const set = new Set();
  (a.personIds || []).forEach(id => { const p = PERSON[id]; if (p) set.add(p.line); });
  return Array.from(set);
}
function artifactPeople(a) { return (a.personIds || []).map(id => PERSON[id]).filter(Boolean); }
function kindClass(kind) { return kind === 'Document' ? 'doc' : 'photo'; }

function toast(message) {
  const el = $('#toast'); if (!el) return;
  el.textContent = message; el.classList.add('is-visible');
  clearTimeout(toast._t); toast._t = setTimeout(() => el.classList.remove('is-visible'), 2400);
}

/* delegated global hooks, populated by feature modules */
const HOOKS = { openPerson: null, openArtifact: null, openEvidence: null, goPlace: null, goChapter: null, goEvent: null, openSearch: null };
