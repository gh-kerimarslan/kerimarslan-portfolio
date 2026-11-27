'use strict';

const playButton = document.getElementById('play-film');
playButton?.addEventListener('click', () => {
  const frame = document.createElement('iframe');
  frame.src = 'https://player.vimeo.com/video/109235446?title=0&byline=0&portrait=0&autoplay=1';
  frame.title = 'F A L L — Kerim Arslan, 2014';
  frame.allow = 'autoplay; fullscreen; picture-in-picture';
  frame.allowFullscreen = true;
  document.getElementById('film-player').replaceChildren(frame);
  frame.focus();
});
