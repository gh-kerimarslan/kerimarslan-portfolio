(() => {
  'use strict';
  const pendingKey = 'kerim:pending-navigation';
  const version = 'r09b';
  function decorateLinks() {
    for (const link of document.querySelectorAll('a[href]')) {
      const raw = link.getAttribute('href');
      if (!raw || raw.startsWith('#')) continue;
      const url = new URL(link.href, location.href);
      if (url.origin !== location.origin) continue;
      url.searchParams.set('v', version);
      link.href = url.href;
    }
  }
  let scrollTimer;
  const entryId = () => `${Date.now().toString(36)}-${Math.random().toString(36).slice(2)}`;
  const sameSite = value => { try { return new URL(value, location.href).origin === location.origin; } catch { return false; } };
  const state = () => history.state || {};
  const replace = patch => history.replaceState({ ...state(), ...patch }, '', location.href);
  function update() {
    for (const button of document.querySelectorAll('[data-history-back]')) button.hidden = !sameSite(state().portfolioBack || 'https://invalid.example');
  }
  function saveScroll() { clearTimeout(scrollTimer); replace({ portfolioScroll: scrollY }); }
  function restoreScroll() {
    const top = Number(state().portfolioScroll) || 0;
    requestAnimationFrame(() => requestAnimationFrame(() => window.scrollTo({ top, behavior: 'instant' })));
    update();
  }
  if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
  if (!state().portfolioEntry) replace({ portfolioEntry: entryId(), portfolioScroll: 0 });
  try {
    const pending = JSON.parse(sessionStorage.getItem(pendingKey) || 'null');
    if (pending && pending.to === location.href && sameSite(pending.from) && Date.now() - pending.at < 120000) {
      replace({ portfolioEntry: entryId(), portfolioBack: pending.from, portfolioScroll: 0 });
      sessionStorage.removeItem(pendingKey);
    }
  } catch {}
  function push(url) {
    saveScroll();
    if (new URL(url, location.href).href === location.href) return;
    const from = location.href;
    history.pushState({ portfolioEntry: entryId(), portfolioBack: from, portfolioScroll: 0 }, '', url);
    update();
  }
  function back(fallback = './') {
    saveScroll();
    if (state().portfolioBack && sameSite(state().portfolioBack) && history.length > 1) history.back();
    else location.assign(sameSite(fallback) ? fallback : './');
  }
  document.addEventListener('click', event => {
    if (event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    const returnControl = event.target.closest('[data-back], [data-history-back]');
    if (returnControl) { event.preventDefault(); back(returnControl.getAttribute('href') || './'); return; }
    const link = event.target.closest('a[href]');
    if (!link || link.target === '_blank' || link.hasAttribute('download')) return;
    const url = new URL(link.href, location.href);
    if (url.origin !== location.origin || (url.pathname === location.pathname && url.search === location.search)) return;
    saveScroll();
    try { sessionStorage.setItem(pendingKey, JSON.stringify({ from: location.href, to: url.href, at: Date.now() })); } catch {}
  });
  window.addEventListener('scroll', () => { clearTimeout(scrollTimer); scrollTimer = setTimeout(saveScroll, 150); }, { passive: true });
  window.addEventListener('pagehide', saveScroll);
  window.addEventListener('pageshow', event => { if (event.persisted) restoreScroll(); });
  window.addEventListener('popstate', () => { clearTimeout(scrollTimer); update(); });
  window.portfolioHistory = { push, back, saveScroll, restoreScroll, update, decorateLinks };
  decorateLinks();
  update();
})();
