'use strict';
// Keep old preview links usable after returning to the original page hierarchy.
const section = new URLSearchParams(location.search).get('section');
if (section && ['studio','field','art','practice','about'].includes(section.toLowerCase())) location.replace(`${section.toLowerCase()==='practice'?'art':section.toLowerCase()}.html`);
const mobileNav=document.querySelector('.js-responsive-nav');
const menuOpen=document.querySelector('.hamburger-click-area');
const menuClose=document.querySelector('.close-responsive-click-area');
function setMenu(open){document.body.classList.toggle('show-responsive-nav',open);mobileNav?.setAttribute('aria-hidden',String(!open));menuOpen?.setAttribute('aria-expanded',String(open));if(open)menuClose?.focus();else menuOpen?.focus();}
mobileNav?.setAttribute('aria-hidden','true');
for(const [el,open] of [[menuOpen,true],[menuClose,false]])if(el){el.addEventListener('click',()=>setMenu(open));el.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();setMenu(open);}});}
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&document.body.classList.contains('show-responsive-nav'))setMenu(false);if(e.key==='Tab'&&document.body.classList.contains('show-responsive-nav')){const items=[...mobileNav.querySelectorAll('a,[tabindex="0"]')];const first=items[0],last=items.at(-1);if(e.shiftKey&&document.activeElement===first){e.preventDefault();last.focus();}else if(!e.shiftKey&&document.activeElement===last){e.preventDefault();first.focus();}}});
for(const a of document.querySelectorAll('.back-to-top a,.js-back-to-top'))a.addEventListener('click',e=>{e.preventDefault();window.scrollTo({top:0,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth'});});
const contact=document.querySelector('form.contact-form');
contact?.addEventListener('submit',e=>{e.preventDefault();if(!contact.reportValidity())return;const fields=new FormData(contact);const name=fields.get('field1'),email=fields.get('email'),message=fields.get('field2');location.href=`mailto:mail@kerimarslan.com.tr?subject=${encodeURIComponent('Website enquiry — '+name)}&body=${encodeURIComponent(message+'\n\n'+name+'\n'+email)}`;});
const film=document.querySelector('.patek-motion');
if(film&&!matchMedia('(prefers-reduced-motion: reduce)').matches){
 const cover=film.closest('.project-cover');let visible=false,paused=false;const control=document.createElement('button');control.type='button';control.className='motion-pause';control.textContent='Pause';control.setAttribute('aria-label','Pause Patek Philippe cover');control.hidden=true;cover.append(control);
 const sync=()=>{if(!visible||document.hidden||paused){film.pause();return;}if(!film.src)film.src=innerWidth<=650?film.dataset.mobile:film.dataset.desktop;film.muted=true;film.play().then(()=>{film.classList.add('is-playing');control.hidden=false;}).catch(()=>{control.hidden=false;control.textContent='Play';paused=true;});};
 control.addEventListener('click',e=>{e.preventDefault();e.stopPropagation();paused=!paused;control.textContent=paused?'Play':'Pause';control.setAttribute('aria-label',(paused?'Play':'Pause')+' Patek Philippe cover');sync();});
 new IntersectionObserver(entries=>{visible=entries[0].isIntersecting;sync();},{threshold:.05}).observe(film);document.addEventListener('visibilitychange',sync);
}
// The original image-viewer behavior, without the Adobe application runtime.
const photos=[...document.querySelectorAll('.project-module .js-lightbox[data-src]')].filter(x=>x.querySelector('img'));
if(photos.length){
 const viewer=document.createElement('dialog');viewer.className='photo-viewer';viewer.setAttribute('aria-label','Photograph viewer');const bar=document.createElement('div');bar.className='photo-viewer-bar';const count=document.createElement('p'),close=document.createElement('button');close.type='button';close.textContent='Close';bar.append(count,close);const img=document.createElement('img');img.alt='';const prev=document.createElement('button'),next=document.createElement('button');prev.type=next.type='button';prev.textContent='Previous';next.textContent='Next';const buttons=document.createElement('div');buttons.className='photo-viewer-actions';buttons.append(prev,next);viewer.append(bar,img,buttons);document.body.append(viewer);let position=0;
 const show=index=>{position=(index+photos.length)%photos.length;img.src=photos[position].dataset.src;img.alt=document.querySelector('h1')?.textContent.trim()+' — '+(position+1);count.textContent=(position+1)+' / '+photos.length;};
 photos.forEach((p,i)=>{p.setAttribute('role','button');p.tabIndex=0;p.setAttribute('aria-label','View photograph '+(i+1));const open=()=>{show(i);viewer.showModal();};p.addEventListener('click',open);p.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();open();}});});close.addEventListener('click',()=>viewer.close());prev.addEventListener('click',()=>show(position-1));next.addEventListener('click',()=>show(position+1));viewer.addEventListener('keydown',e=>{if(e.key==='ArrowLeft'){e.preventDefault();show(position-1);}if(e.key==='ArrowRight'){e.preventDefault();show(position+1);}});viewer.addEventListener('close',()=>img.removeAttribute('src'));
}
