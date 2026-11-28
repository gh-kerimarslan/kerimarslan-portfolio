'use strict';
const collectionMenus = [...document.querySelectorAll('.collection-menu')];
function closeCollectionMenus(except) {
  for (const menu of collectionMenus) {
    if (menu === except) continue;
    menu.classList.remove('is-open');
    menu.querySelector('.menu-toggle').setAttribute('aria-expanded', 'false');
    menu.querySelector('.menu-panel').hidden = true;
  }
}
for (const menu of collectionMenus) {
  const toggle = menu.querySelector('.menu-toggle');
  const panel = menu.querySelector('.menu-panel');
  toggle.addEventListener('click', () => {
    const open = toggle.getAttribute('aria-expanded') !== 'true';
    closeCollectionMenus();
    if (open) { menu.classList.add('is-open'); toggle.setAttribute('aria-expanded', 'true'); panel.hidden = false; }
  });
  menu.querySelectorAll('a').forEach(link => link.addEventListener('click', () => closeCollectionMenus()));
}
document.addEventListener('click', event => { if (!event.target.closest('.collection-menu')) closeCollectionMenus(); });
document.addEventListener('focusin', event => closeCollectionMenus(event.target.closest('.collection-menu')));
document.addEventListener('keydown', event => {
  if (event.key !== 'Escape') return;
  const menu = collectionMenus.find(item => item.classList.contains('is-open'));
  if (menu) { event.preventDefault(); closeCollectionMenus(); menu.querySelector('.menu-toggle').focus(); }
});
window.setCollectionSection = section => {
  for (const menu of collectionMenus) menu.classList.toggle('is-current', menu.dataset.collection === section);
  for (const link of document.querySelectorAll('[data-section-link]')) {
    if (link.dataset.sectionLink === section) link.setAttribute('aria-current', document.body.classList.contains('project-page') ? 'location' : 'page');
    else link.removeAttribute('aria-current');
  }
};
