'use strict';
const filterButtons = [...document.querySelectorAll('[data-filter]')];
const cards = [...document.querySelectorAll('.work-card')];
const grid = document.getElementById('work-grid');
const count = document.getElementById('work-count');
for (const button of filterButtons) {
  button.addEventListener('click', () => {
    const category = button.dataset.filter;
    for (const other of filterButtons) other.setAttribute('aria-pressed', String(other === button));
    for (const card of cards) card.hidden = category !== 'All' && card.dataset.category !== category;
    grid.classList.toggle('is-filtered', category !== 'All');
    const n = cards.filter(card => !card.hidden).length;
    count.textContent = `${n} ${n === 1 ? 'project' : 'projects'}`;
  });
}
