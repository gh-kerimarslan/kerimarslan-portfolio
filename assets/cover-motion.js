(() => {
  'use strict';
  const mobile = matchMedia('(max-width: 650px)');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const connection = navigator.connection;
  const records = [...document.querySelectorAll('[data-cover-motion]')].map(video => ({
    video, card: video.closest('.work-card'), button: video.closest('.work-image').querySelector('.cover-motion-toggle'),
    visible: false, manualPaused: false, optedIn: false, blocked: false, pending: false, source: ''
  }));
  function controls(record) {
    const paused = record.video.paused;
    record.button.hidden = reduced.matches || !record.visible;
    record.button.textContent = paused ? 'Play' : 'Pause';
    record.button.setAttribute('aria-label', `${paused ? 'Play' : 'Pause'} motion for ${record.video.dataset.title}`);
  }
  function sync(record) {
    const { video, card } = record;
    const rect = card.querySelector('.work-image').getBoundingClientRect();
    record.visible = !card.hidden && rect.bottom > 0 && rect.top < innerHeight;
    const allowed = !reduced.matches && (!connection?.saveData || record.optedIn);
    if (!record.visible || card.hidden || document.hidden || !allowed || record.manualPaused || record.blocked) {
      video.pause(); controls(record); return;
    }
    const source = mobile.matches ? video.dataset.mobileSrc : video.dataset.desktopSrc;
    if (record.source !== source) {
      video.pause(); video.classList.remove('has-frame');
      record.source = source; video.src = source; video.load();
    }
    if (video.paused && !record.pending) {
      record.pending = true;
      video.muted = true;
      const attemptSource = record.source;
      const attempt = video.play();
      if (attempt) attempt.catch(error => {
        if (error.name !== 'AbortError') record.blocked = true;
      }).finally(() => {
        record.pending = false; controls(record);
        if (record.source !== attemptSource) sync(record);
      });
      else record.pending = false;
    }
    controls(record);
  }
  function update() {
    for (const record of records) {
      const rect = record.card.querySelector('.work-image').getBoundingClientRect();
      record.visible = !record.card.hidden && rect.bottom > 0 && rect.top < innerHeight;
      sync(record);
    }
  }
  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) {
      const record = records.find(item => item.video === entry.target);
      record.visible = entry.isIntersecting && !record.card.hidden;
      sync(record);
    }
  }, { threshold: 0.05 });
  for (const record of records) {
    const { video, button } = record;
    video.muted = true;
    button.addEventListener('click', () => {
      if (!video.paused) { record.manualPaused = true; video.pause(); }
      else { record.manualPaused = false; record.optedIn = true; record.blocked = false; sync(record); }
      controls(record);
    });
    video.addEventListener('loadeddata', () => video.classList.add('has-frame'));
    video.addEventListener('playing', () => {
      video.classList.add('has-frame');
      if (record.card.hidden || document.hidden || !record.visible || reduced.matches || record.manualPaused) video.pause();
      controls(record);
    });
    video.addEventListener('pause', () => controls(record));
    video.addEventListener('error', () => { video.classList.remove('has-frame'); record.blocked = true; controls(record); });
    observer.observe(video);
  }
  let scrollFrame = 0;
  window.addEventListener('scroll', () => {
    if (!scrollFrame) scrollFrame = requestAnimationFrame(() => { scrollFrame = 0; update(); });
  }, { passive: true });
  window.addEventListener('resize', update);
  mobile.addEventListener('change', update);
  reduced.addEventListener('change', update);
  connection?.addEventListener('change', update);
  document.addEventListener('visibilitychange', update);
  window.addEventListener('pagehide', () => records.forEach(record => record.video.pause()));
  window.addEventListener('pageshow', update);
  window.portfolioMotion = { update };
  update();
})();
