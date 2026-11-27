'use strict';
const links = [...document.querySelectorAll('[data-section-link]')];
const cards = [...document.querySelectorAll('.work-card')];
const title = document.getElementById('work-title');
const count = document.getElementById('work-count');
const validSections = ['Studio', 'Field', 'Art'];
function readSection() {
  const value = new URLSearchParams(location.search).get('section')?.toLowerCase();
  return validSections.find(section => section.toLowerCase() === value) || 'Field';
}
function showSection(section) {
  for (const card of cards) card.hidden = card.dataset.section !== section;
  for (const link of links) {
    if (link.dataset.sectionLink === section) link.setAttribute('aria-current', 'page');
    else link.removeAttribute('aria-current');
  }
  title.textContent = section.toUpperCase();
  const n = cards.filter(card => !card.hidden).length;
  count.textContent = `${n} ${n === 1 ? 'project' : 'projects'}`;
}
for (const link of links) {
  link.addEventListener('click', event => {
    event.preventDefault();
    history.pushState({}, '', link.href);
    showSection(link.dataset.sectionLink);
    document.getElementById('work').scrollIntoView();
  });
}
window.addEventListener('popstate', () => showSection(readSection()));
showSection(readSection());
