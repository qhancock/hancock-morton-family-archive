/* ═══════════════════════════════════════════════════════════════
   90 · INIT — global bindings, shortcuts, first route
   ═══════════════════════════════════════════════════════════════ */

function routeFromLocation() {
  const h = location.hash || '';
  if (h === routingHash) return;
  routingHash = h;
  parseHash();
  routingHash = location.hash || '';
}

function bootSite() {
  // persistent controls
  initDrawer();
  initEvidence();
  initStory();
  const isMac = /Mac|iPhone|iPad|iPod/i.test(navigator.platform || navigator.userAgent || '');
  const kbd = $('#searchKbd'); if (kbd) kbd.textContent = isMac ? '⌘ K' : 'Ctrl K';

  $('#searchOpen').addEventListener('click', () => openSearch());
  $('#evidenceOpen').addEventListener('click', () => openEvidence());
  document.addEventListener('click', e => {
    const go = e.target.closest('[data-go]');
    if (go) { e.preventDefault(); showView(go.dataset.go); }
  });
  const skip = $('.skip-link');
  if (skip) skip.addEventListener('click', e => { e.preventDefault(); const main = $('#main'); if (main) { main.setAttribute('tabindex', '-1'); main.focus({ preventScroll: true }); } });

  // Global keyboard
  document.addEventListener('keydown', e => {
    const key = e.key;
    const typing = e.target && (e.target.tagName === 'INPUT' || e.target.tagName === 'TEXTAREA' || e.target.tagName === 'SELECT' || e.target.isContentEditable);
    if ((e.metaKey || e.ctrlKey) && key.toLowerCase() === 'k') {
      e.preventDefault();
      if (state.searchOpen) closeSearch(); else openSearch();
      return;
    }
    if (key === 'Escape') {
      if (state.citeOpen) { e.preventDefault(); closeCitePop(); return; }
      if (state.searchOpen) { e.preventDefault(); closeSearch(); return; }
      if (state.artifactId) { return; /* artifact viewer owns its Esc */ }
      if (state.evidenceOpen) { e.preventDefault(); closeEvidence(); return; }
      if (state.personId) { e.preventDefault(); closePerson(); return; }
      if (state.tocOpen) { e.preventDefault(); closeStoryToc(); return; }
    }
    if (key === '/' && !typing && !state.searchOpen && !state.artifactId && !state.evidenceOpen && !state.personId) {
      e.preventDefault(); openSearch();
    }
  });

  // Trailing slash / empty hash normalisation + initial route
  window.addEventListener('popstate', routeFromLocation);
  window.addEventListener('hashchange', routeFromLocation);
  if (!location.hash) {
    routingHash = '#tree';
    parseHash();
    routingHash = location.hash || '#tree';
  } else {
    routeFromLocation();
  }
}

bootSite();
