'use strict';
const links = [...document.querySelectorAll('[data-section-link]')];
const cards = [...document.querySelectorAll('.work-card')];
const title = document.getElementById('work-title');
const validSections = ['Studio', 'Field', 'Art'];
function readSection() {
  const value = new URLSearchParams(location.search).get('section')?.toLowerCase();
  return validSections.find(section => section.toLowerCase() === value) || 'Field';
}
function showSection(section) {
  window.setCollectionSection?.(section);
  for (const card of cards) card.hidden = card.dataset.section !== section;
  for (const link of links) {
    if (link.dataset.sectionLink === section) link.setAttribute('aria-current', 'page');
    else link.removeAttribute('aria-current');
  }
  title.textContent = section.toUpperCase();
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
