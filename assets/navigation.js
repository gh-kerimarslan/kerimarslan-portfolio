'use strict';
const collectionMenus = [...document.querySelectorAll('.collection-menu')];
function closeCollectionMenus(except) {
  for (const menu of collectionMenus) if (menu !== except) menu.open = false;
}
for (const menu of collectionMenus) {
  menu.addEventListener('toggle', () => { if (menu.open) closeCollectionMenus(menu); });
  menu.querySelectorAll('a').forEach(link => link.addEventListener('click', () => { menu.open = false; }));
}
document.addEventListener('click', event => {
  if (!event.target.closest('.collection-menu')) closeCollectionMenus();
});
document.addEventListener('focusin', event => {
  closeCollectionMenus(event.target.closest('.collection-menu'));
});
document.addEventListener('keydown', event => {
  if (event.key !== 'Escape') return;
  const menu = collectionMenus.find(item => item.open);
  if (menu) { event.preventDefault(); menu.open = false; menu.querySelector('summary').focus(); }
});
window.setCollectionSection = section => {
  for (const menu of collectionMenus) menu.classList.toggle('is-current', menu.dataset.collection === section);
};
