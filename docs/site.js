(() => {
  const kok = document.documentElement, ust = document.querySelector('.ust');
  const ac = document.querySelector('.menu-ac'), yukari = document.querySelector('.yukari');
  const menu = durum => { kok.classList.toggle('acik', durum); ac.setAttribute('aria-expanded', durum); };
  ac.addEventListener('click', () => menu(!kok.classList.contains('acik')));
  addEventListener('keydown', e => { if (e.key === 'Escape') menu(false); });
  addEventListener('pageshow', () => menu(false));
  const kaydi = () => {
    ust.classList.toggle('kucuk', scrollY > 120);
    yukari.classList.toggle('var', scrollY > 900);
  };
  addEventListener('scroll', kaydi, { passive: true }); kaydi();
  yukari.addEventListener('click', () => scrollTo({ top: 0 }));

  // Gece görünümü: önce ziyaretçinin seçimi, yoksa cihazının koyu ayarı ya da saati (kur.py, head).
  const isik = gece => {
    if (gece) kok.dataset.isik = 'gece'; else delete kok.dataset.isik;
    document.querySelector('[name=theme-color]').content = gece ? '#131413' : '#ffffff';
  };
  const secilen = gece => { isik(gece); try { localStorage.isik = gece ? 'gece' : 'gunduz'; } catch {} };
  document.querySelector('.isik-dugme').addEventListener('click', () => {
    secilen(kok.dataset.isik !== 'gece');
    document.querySelector('.isik-not')?.remove();
  });
  // Koyu açıldığını bir kez, kısaca haber verir ve kendiliğinden kaybolur.
  let bilgi = true;
  try { bilgi = !localStorage.isik && !localStorage.isikNot; } catch {}
  if (bilgi && kok.dataset.isik === 'gece') setTimeout(() => {
    if (kok.dataset.isik !== 'gece') return;
    const tr = kok.lang === 'tr', kutu = document.createElement('div');
    kutu.className = 'isik-not'; kutu.setAttribute('role', 'status');
    kutu.innerHTML = tr ? '<span>Gözünüz yorulmasın diye gece görünümü.</span><button type="button">Aydınlığa geç</button>' : '<span>Night view, easy on your eyes.</span><button type="button">Switch to light</button>';
    document.body.append(kutu);
    try { localStorage.isikNot = 1; } catch {}
    kutu.querySelector('button').onclick = () => { secilen(false); kutu.remove(); };
    const git = () => {
      if (kutu.matches(':hover,:focus-within')) return setTimeout(git, 2000);
      kutu.classList.add('gidiyor'); setTimeout(() => kutu.remove(), 700);
    };
    setTimeout(git, 7000);
  }, 1200);

  // Ana sayfa: gelenin saatine göre selam, ilgisine göre işler.
  const isler = [...document.querySelectorAll('.is')];
  if (document.querySelector('.karsilama')) {
    const s = new Date().getHours();
    document.querySelector('[data-selam]').textContent = s < 5 || s >= 22 ? 'Good night, and welcome.' : s < 12 ? 'Good morning.' : s < 18 ? 'Good afternoon.' : 'Good evening.';
    const dugmeler = [...document.querySelectorAll('[data-sec]')], ilkTam = isler.map(i => i.classList.contains('tam'));
    const sec = tur => {
      const hepsi = tur === 'all', acik = isler.filter(i => hepsi ? !('gizli' in i.dataset) : i.dataset.tur === tur);
      isler.forEach((i, n) => {
        i.hidden = !acik.includes(i);
        i.classList.toggle('tam', hepsi ? ilkTam[n] : acik.length % 2 === 1 && i === acik[0]);
      });
      dugmeler.forEach(d => d.setAttribute('aria-pressed', d.dataset.sec === tur));
      document.querySelectorAll('[data-not]').forEach(p => { p.hidden = p.dataset.not !== tur; });
    };
    const gecerli = () => { const h = location.hash.slice(1); return dugmeler.some(d => d.dataset.sec === h) ? h : 'all'; };
    dugmeler.forEach(d => d.addEventListener('click', () => {
      const t = d.dataset.sec;
      history.replaceState(null, '', t === 'all' ? location.pathname : '#' + t);
      if (document.startViewTransition && !matchMedia('(prefers-reduced-motion:reduce)').matches) document.startViewTransition(() => sec(t)); else sec(t);
    }));
    addEventListener('hashchange', () => sec(gecerli()));
    if (gecerli() !== 'all') sec(gecerli());
  }

  const kareler = [...document.querySelectorAll('.buyut')];
  if (kareler.length && window.HTMLDialogElement) {
    const kutu = document.createElement('dialog');
    kutu.className = 'isik'; kutu.setAttribute('aria-label', 'Enlarged image');
    kutu.innerHTML = '<img alt=""><button class="geri" aria-label="Previous">‹</button><button class="ileri" aria-label="Next">›</button><button class="kapat" aria-label="Close">×</button>';
    document.body.append(kutu);
    const resim = kutu.querySelector('img'); let sira = 0, x0 = null;
    const goster = i => {
      sira = (i + kareler.length) % kareler.length;
      resim.src = kareler[sira].dataset.buyuk; resim.alt = kareler[sira].querySelector('img').alt;
    };
    kareler.forEach((k, i) => k.addEventListener('click', () => { goster(i); kutu.showModal(); }));
    kutu.querySelector('.geri').onclick = () => goster(sira - 1);
    kutu.querySelector('.ileri').onclick = () => goster(sira + 1);
    kutu.querySelector('.kapat').onclick = () => kutu.close();
    resim.onclick = () => kutu.close();
    kutu.addEventListener('keydown', e => {
      if (e.key === 'ArrowLeft') goster(sira - 1);
      if (e.key === 'ArrowRight') goster(sira + 1);
    });
    kutu.addEventListener('touchstart', e => { x0 = e.touches.length === 1 ? e.touches[0].clientX : null; }, { passive: true });
    kutu.addEventListener('touchend', e => {
      if (x0 === null) return;
      const fark = e.changedTouches[0].clientX - x0;
      if (Math.abs(fark) > 50) goster(sira + (fark < 0 ? 1 : -1));
    });
  }

  const form = document.querySelector('form.iletisim');
  if (form) form.addEventListener('submit', e => {
    e.preventDefault();
    const v = new FormData(form);
    location.href = 'mailto:' + form.dataset.adres + '?subject=' + encodeURIComponent('From the website: ' + v.get('ad')) + '&body=' + encodeURIComponent(v.get('mesaj') + '\n\n' + v.get('ad'));
  });
})();
