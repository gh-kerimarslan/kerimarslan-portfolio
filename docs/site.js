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
