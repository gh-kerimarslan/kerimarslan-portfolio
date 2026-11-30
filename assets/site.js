'use strict';
const links = [...document.querySelectorAll('[data-section-link]')];
const cards = [...document.querySelectorAll('.work-card')];
const work = document.getElementById('work');
const about = document.getElementById('about');
function readSection() {
  if (location.hash === '#about') return 'About';
  const value = new URLSearchParams(location.search).get('section')?.toLowerCase();
  return links.find(link => link.dataset.sectionSlug === value || link.dataset.sectionLink.toLowerCase() === value)?.dataset.sectionLink || 'Field';
}
function showSection(section) {
  const label = links.find(link => link.dataset.sectionLink === section)?.dataset.sectionLabel || section;
  window.setCollectionSection?.(section);
  work.hidden = section === 'About';
  about.hidden = section !== 'About';
  work.setAttribute('aria-label', `${label} collection`);
  for (const card of cards) card.hidden = card.dataset.section !== section;
  document.getElementById('collection-status').textContent = section === 'About' ? 'About Kerim Arslan' : `${label} collection`;
  document.title = `${label} — Kerim Arslan`;
  window.portfolioMotion?.update();
}
for (const link of [...links, ...document.querySelectorAll('[data-home]')]) {
  link.addEventListener('click', event => {
    if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    window.portfolioHistory.push(link.href);
    showSection(link.dataset.sectionLink || 'Field');
    window.scrollTo({ top: 0, behavior: 'instant' });
    window.portfolioHistory.saveScroll();
  });
}
window.addEventListener('popstate', () => { showSection(readSection()); window.portfolioHistory.restoreScroll(); });
showSection(readSection());
window.portfolioHistory.restoreScroll();
