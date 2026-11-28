'use strict';
const make = (tag, className, text) => {
  const element = document.createElement(tag);
  if (className) element.className = className;
  if (text !== undefined) element.textContent = text;
  return element;
};
const dialog = document.getElementById('lightbox');
const fullPhoto = document.getElementById('lightbox-photo');
let gallery = [], activeImage = 0, currentTitle = '';
function showImage(index) {
  activeImage = (index + gallery.length) % gallery.length;
  fullPhoto.src = gallery[activeImage];
  fullPhoto.alt = `${currentTitle} — photograph ${activeImage + 1}`;
  document.getElementById('lightbox-count').textContent = `${activeImage + 1} / ${gallery.length}`;
}
function closeViewer() { dialog.close(); }
document.getElementById('close-lightbox').addEventListener('click', closeViewer);
dialog.addEventListener('close', () => { document.body.classList.remove('body-locked'); fullPhoto.removeAttribute('src'); });
document.getElementById('previous-image').addEventListener('click', () => showImage(activeImage - 1));
document.getElementById('next-image').addEventListener('click', () => showImage(activeImage + 1));
dialog.addEventListener('keydown', event => {
  if (event.key === 'ArrowLeft') { event.preventDefault(); showImage(activeImage - 1); }
  if (event.key === 'ArrowRight') { event.preventDefault(); showImage(activeImage + 1); }
});
async function renderProject() {
  const slug = new URLSearchParams(location.search).get('slug');
  const response = await fetch('content/projects.json?v=r09a');
  if (!response.ok) throw new Error('Project collection unavailable');
  const projects = await response.json();
  const project = projects.find(item => item.slug === slug);
  if (!project) {
    document.title = 'Project not found — Kerim Arslan';
    document.getElementById('project-title').textContent = 'Project not found';
    document.getElementById('project-description').textContent = 'Please return to selected work to choose a project.';
    return;
  }
  currentTitle = project.title;
  window.setCollectionSection?.(project.section);
  const sectionLink = document.querySelector(`[data-section-link="${project.section}"]`);
  const sectionLabel = sectionLink?.dataset.sectionLabel || project.section;
  const sectionHref = sectionLink?.getAttribute('href') || `./?section=${project.section.toLowerCase()}`;
  document.querySelector('.project-intro > .text-link').href = sectionHref;
  document.querySelector('.project-intro > .text-link').textContent = 'Back';
  document.querySelector('.project-intro > .text-link').setAttribute('data-back', '');
  document.querySelector('.project-footer > a').href = sectionHref;
  document.querySelector('.project-footer > a').textContent = `All ${sectionLabel.toLowerCase()} projects`;
  document.title = `${project.title} — Kerim Arslan`;
  document.querySelector('meta[name="description"]').content = project.description;
  document.getElementById('project-title').textContent = project.title;
  document.getElementById('project-meta').textContent = [sectionLabel, project.year].filter(Boolean).join(' / ');
  document.getElementById('project-description').textContent = project.description;
  const credits = document.getElementById('project-credits');
  const addCredit = (label, value, href) => {
    if (!value) return;
    const row = make('div'); row.append(make('dt', '', label));
    const entry = make('dd');
    if (href) { const link = make('a', '', value); link.href = href; link.target = '_blank'; link.rel = 'noopener noreferrer'; entry.append(link); }
    else entry.textContent = value;
    row.append(entry); credits.append(row);
  };
  addCredit('Client', project.client, project.client_url);
  addCredit('Project / product', project.product);
  addCredit('Work', project.services?.join(' · '));
  addCredit('Agency', project.agency);
  const media = document.getElementById('project-media');
  for (const id of project.films) {
    const player = make('div', 'project-film');
    const poster = make('img'); poster.src = project.cover; poster.alt = `${project.title} film poster`; player.append(poster);
    const button = make('button', 'play-film', 'Play film'); button.type = 'button';
    button.addEventListener('click', () => {
      const frame = make('iframe'); frame.src = `https://player.vimeo.com/video/${encodeURIComponent(id)}?title=0&byline=0&portrait=0&autoplay=1`;
      frame.title = `${project.title} — film`; frame.allow = 'autoplay; fullscreen; picture-in-picture'; frame.allowFullscreen = true;
      player.replaceChildren(frame); frame.focus();
    });
    player.append(button); media.append(player);
    const fallback = make('p', 'film-fallback', 'Playback provided by Vimeo. ');
    const videoLink = make('a', 'text-link', 'Open film on Vimeo'); videoLink.href = `https://vimeo.com/${id}`; videoLink.target = '_blank'; videoLink.rel = 'noopener noreferrer';
    fallback.append(videoLink); media.append(fallback);
  }
  gallery = project.gallery;
  const items = gallery.length ? gallery : project.films.length ? [] : [project.cover];
  for (const [index, src] of items.entries()) {
    const figure = make('figure', 'gallery-item' + (index === 0 ? ' wide' : ''));
    const button = make('button', 'gallery-open'); button.type = 'button'; button.setAttribute('aria-label', `Enlarge photograph ${index + 1} from ${project.title}`);
    const image = make('img'); image.src = src; image.alt = `${project.title} — photograph ${index + 1}`; image.loading = index === 0 ? 'eager' : 'lazy'; image.decoding = 'async';
    image.addEventListener('load', () => { if (image.naturalWidth / image.naturalHeight > 1.7) figure.classList.add('wide'); });
    button.append(image);
    button.addEventListener('click', () => { if (!gallery.length) gallery = items; showImage(index); dialog.showModal(); document.body.classList.add('body-locked'); });
    figure.append(button); media.append(figure);
  }
  const details = document.getElementById('project-details');
  details.append(make('p', '', `Selected from ${project.category.toLowerCase()} work.`));
  const original = make('a', '', 'View original project'); original.href = project.source; original.target = '_blank'; original.rel = 'noopener noreferrer';
  const originalText = make('p'); originalText.append(original); details.append(originalText);
  const sectionProjects = projects.filter(item => item.section === project.section && item.in_collection !== false);
  const next = sectionProjects[(sectionProjects.indexOf(project) + 1) % sectionProjects.length];
  const nextArea = document.getElementById('next-project'); nextArea.append(make('p', '', 'Next project'));
  const nextLink = make('a', '', next.title); nextLink.href = `project.html?slug=${encodeURIComponent(next.slug)}`; nextArea.append(nextLink);
  window.portfolioHistory.decorateLinks();
  window.portfolioHistory.restoreScroll();
}
renderProject().catch(() => {
  document.getElementById('project-description').textContent = 'This project could not be loaded. Please refresh, or return to selected work.';
});
