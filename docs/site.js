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
  }, 6500);

  // Ziyaretçi ölçümü: önce sorar, yalnız izin verene yükler. Vazgeçen için çerezleri siler.
  const olcum = kok.dataset.olcum;
  if (olcum) {
    const tr = kok.lang === 'tr'; let karar = null;
    try { karar = localStorage.olcum; } catch {}
    const yukle = () => {
      if (window.clarity) return;
      window.clarity = function () { (window.clarity.q = window.clarity.q || []).push(arguments); };
      window.clarity('consentv2', { ad_Storage: 'denied', analytics_Storage: 'granted' });
      const b = document.createElement('script'); b.async = true; b.src = 'https://www.clarity.ms/tag/' + olcum; document.head.append(b);
    };
    const sor = () => {
      document.querySelector('.olcum-not')?.remove();
      const kutu = document.createElement('div');
      kutu.className = 'isik-not olcum-not'; kutu.setAttribute('role', 'region'); kutu.setAttribute('aria-label', tr ? 'Çerez izni' : 'Cookie choice');
      kutu.innerHTML = tr ? '<span>Nereye baktığınızdan öğrenmek isterim. Çerez kullanır, kim olduğunuzu söylemez. <a href="privacy">Ayrıntı</a></span><span class="secim"><button type="button">Olur</button><button type="button">Hayır, teşekkürler</button></span>'
        : '<span>May I learn from what you look at? It uses cookies and never tells me who you are. <a href="privacy">Details</a></span><span class="secim"><button type="button">Yes, of course</button><button type="button">No, thank you</button></span>';
      document.body.append(kutu);
      const [evet, hayir] = kutu.querySelectorAll('button');
      const bitir = k => { try { localStorage.olcum = k; } catch {} kutu.classList.add('gidiyor'); setTimeout(() => kutu.remove(), 600); };
      evet.onclick = () => { bitir('evet'); yukle(); };
      hayir.onclick = () => {
        bitir('hayir');
        if (window.clarity) { window.clarity('consentv2', { ad_Storage: 'denied', analytics_Storage: 'denied' }); window.clarity('consent', false); }
        for (const c of ['_clck', '_clsk']) for (const d of ['', ';domain=.' + location.hostname]) document.cookie = c + '=;path=/;max-age=0' + d;
      };
    };
    if (karar === 'evet') yukle();
    else if (!karar) { const bekle = () => document.querySelector('.isik-not') ? setTimeout(bekle, 1500) : sor(); setTimeout(bekle, document.querySelector('.karsilama') ? 9000 : 2500); }
    document.querySelector('.olcum-sor')?.addEventListener('click', sor);
  }

  // Ana sayfa: gelenin ilgisine göre işler (selam kur.py içinde).
  const isler = [...document.querySelectorAll('.is')];
  if (document.querySelector('.karsilama')) {
    const dugmeler = [...document.querySelectorAll('[data-sec]')], ilkTam = isler.map(i => i.classList.contains('tam'));
    const sec = tur => {
      const hepsi = tur === 'all', acik = isler.filter(i => hepsi ? !('gizli' in i.dataset) : i.dataset.tur === tur);
      isler.forEach((i, n) => {
        i.hidden = !acik.includes(i);
        i.classList.toggle('tam', hepsi ? ilkTam[n] : acik.length % 2 === 1 && i === acik[0]);
      });
      document.querySelector('.akis').hidden = !hepsi;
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

  // Ana sayfanın filmi: kareler iki saniyede bir doğrudan geçer; sekme arkadayken, ekranda değilken ya da durdurulunca bekler.
  const akis = document.querySelector('.akis');
  if (akis) {
    const kare = [...akis.querySelectorAll('a')], git = [...akis.querySelectorAll('[data-git]')], dur = akis.querySelector('.dur');
    let n = 0, saat = 0, gorunur = false, durdu = matchMedia('(prefers-reduced-motion:reduce)').matches;
    const resim = i => kare[i].querySelector('img');
    const hazirla = i => { kare[i].hidden = false; resim(i).loading = 'eager'; };
    const goster = i => {
      hazirla(i); n = i;
      kare.forEach((k, j) => { k.classList.toggle('su-an', j === i); k.tabIndex = j === i ? 0 : -1; k.setAttribute('aria-hidden', j !== i); });
      git.forEach(g => g.setAttribute('aria-pressed', g.dataset.git === kare[i].dataset.bolum));
      akis.classList.toggle('son', !kare[i].dataset.bolum);
      if (!durdu) hazirla((i + 1) % kare.length);
    };
    const kur = () => {
      clearTimeout(saat);
      akis.classList.toggle('bekler', durdu); dur.setAttribute('aria-label', durdu ? 'Play' : 'Pause');
      if (durdu || !gorunur || document.hidden) return;
      saat = setTimeout(async () => {
        const s = (n + 1) % kare.length; hazirla(s);
        try { await resim(s).decode(); } catch {}
        if (!durdu && gorunur && !document.hidden) goster(s);
        kur();
      }, kare[n].dataset.bolum ? 2000 : 4000);
    };
    git.forEach(g => g.addEventListener('click', () => { goster(kare.findIndex(k => k.dataset.bolum === g.dataset.git)); kur(); }));
    dur.addEventListener('click', () => { durdu = !durdu; if (!durdu) hazirla((n + 1) % kare.length); kur(); });
    document.addEventListener('visibilitychange', kur);
    goster(0);
    new IntersectionObserver(([g]) => { gorunur = g.isIntersecting; kur(); }, { threshold: .2 }).observe(akis);
  }

  // Açılış sahnesi: aşağı kaydırdıkça söz stadyumun arkasına batar.
  const soz = document.querySelector('.sahne p');
  if (soz && !matchMedia('(prefers-reduced-motion:reduce)').matches) addEventListener('scroll', () => {
    if (scrollY < innerHeight * 1.5) soz.style.setProperty('--in', (scrollY * .3).toFixed(1));
  }, { passive: true });

  // Süzülen sahne (IM Production): kaydırdıkça her kare kendi derinliğinde ileri ya da geri gider, yan döner; fare bakış açısını hafifçe değiştirir.
  const uzay = document.querySelector('.uzay');
  if (uzay && !matchMedia('(prefers-reduced-motion:reduce)').matches) {
    const taslar = [...uzay.querySelectorAll('.kare')].map(el => ({ el, d: +el.dataset.d, yon: +el.dataset.yon, soz: el.classList.contains('soz') }));
    let H, W, dar, y = scrollY, fx = 0, fy = 0, hx = 0, hy = 0, calisiyor = false, gorunur = false;
    const olc = () => {
      H = innerHeight; W = innerWidth; dar = W < 933 ? .55 : 1;
      const ust = uzay.firstElementChild.getBoundingClientRect().top + scrollY;
      taslar.forEach(t => {
        t.orta = ust + t.el.offsetTop + t.el.offsetHeight / 2; t.yari = t.el.offsetHeight / 2;
        t.yan = Math.max(-1, Math.min(1, (t.el.offsetLeft + t.el.offsetWidth / 2 - W / 2) / (W / 2)));
      });
    };
    const ciz = () => {
      y += (scrollY - y) * .13; fx += (hx - fx) * .07; fy += (hy - fy) * .07;
      const dur = Math.abs(scrollY - y) < .3 && Math.abs(hx - fx) + Math.abs(hy - fy) < .004; if (dur) y = scrollY;
      for (const t of taslar) {
        const p = Math.max(-1.25, Math.min(1.25, (y + H / 2 - t.orta) / (H / 2 + t.yari)));
        if (Math.abs(p) === 1.25 && p === t.p) continue;
        t.p = p;
        // p: -1 alttan girerken, 0 ortada, 1 üstten çıkarken. z: gözden uzaklık.
        const z = t.soz ? p * 420 - 60 : p * t.yon * 330 + t.d * 60, g = t.soz ? 1.4 : t.d;
        t.el.style.transform = `perspective(1100px) translate3d(${(-fx * (g + .7) * 26 * dar).toFixed(1)}px,${(-p * t.d * H * .2 * dar - fy * (g + .7) * 18 * dar).toFixed(1)}px,${(z * dar).toFixed(1)}px) rotateX(${(p * 7 * dar).toFixed(2)}deg) rotateY(${((t.soz ? 0 : -t.yan * p * 24) * dar + fx * 2.5).toFixed(2)}deg)`;
        t.el.style.opacity = t.soz ? Math.max(0, Math.min(1, 1.9 - Math.abs(p) * 2.1)).toFixed(3) : t.d < 0 ? Math.min(1, 1.35 - Math.abs(p) * .75).toFixed(3) : 1;
      }
      if (dur || !gorunur) calisiyor = false; else requestAnimationFrame(ciz);
    };
    const basla = () => { if (!calisiyor && gorunur) { calisiyor = true; requestAnimationFrame(ciz); } };
    new IntersectionObserver(([g]) => { gorunur = g.isIntersecting; uzay.classList.toggle('canli', gorunur); y = scrollY; basla(); }, { rootMargin: '30% 0px' }).observe(uzay);
    addEventListener('scroll', basla, { passive: true });
    if (matchMedia('(hover:hover)').matches) uzay.addEventListener('pointermove', o => { hx = o.clientX / W * 2 - 1; hy = o.clientY / H * 2 - 1; basla(); }, { passive: true });
    addEventListener('resize', () => { olc(); taslar.forEach(t => { t.p = null; }); basla(); });
    addEventListener('load', () => { olc(); basla(); });
    document.fonts?.ready.then(() => { olc(); basla(); });
    olc();
  }

  // Sergi duvarı (Nelumbo): bilgisayarda sayfa aşağı kaydıkça duvar sağa yürür, yıllar kısa yoldur.
  const duvar = document.querySelector('.duvar');
  if (duvar) {
    const genis = matchMedia('(min-width:933px) and (min-height:600px) and (prefers-reduced-motion:no-preference)');
    const oda = duvar.firstElementChild, serit = oda.firstElementChild, HIZ = 1.6;
    const yillar = [...oda.querySelectorAll('.yillar a')].map(a => ({ a, el: document.getElementById(a.hash.slice(1)) }));
    let yol = 0, x = 0, calisiyor = false;
    const ust = () => duvar.getBoundingClientRect().top + scrollY - parseFloat(getComputedStyle(oda).top);
    const yakin = () => serit.querySelectorAll('img[loading=lazy]').forEach(r => {
      const k = r.getBoundingClientRect(); if (k.left < innerWidth * 2.5 && k.right > -innerWidth && Math.abs(k.top) < innerHeight * 2) r.loading = 'eager';
    });
    const ciz = () => {
      const h = Math.max(0, Math.min(yol, (scrollY - ust()) * HIZ));
      x += (h - x) * .14; const dur = Math.abs(h - x) < .4; if (dur) x = h;
      serit.style.transform = `translate3d(${-x.toFixed(1)}px,0,0)`;
      let son = null; yillar.forEach(y => { if (y.el.offsetLeft - x < innerWidth * .6) son = y; });
      yillar.forEach(y => y.a.classList.toggle('su-an', y === son && x > 0));
      yakin();
      if (dur || !genis.matches) calisiyor = false; else requestAnimationFrame(ciz);
    };
    const basla = () => { if (!calisiyor && genis.matches) { calisiyor = true; requestAnimationFrame(ciz); } };
    const git = sol => scrollTo({ top: ust() + Math.min(yol, Math.max(0, sol)) / HIZ, behavior: 'smooth' });
    const olc = () => {
      duvar.classList.toggle('yatay', genis.matches);
      if (!genis.matches) { duvar.style.height = serit.style.transform = ''; return; }
      yol = serit.offsetWidth - innerWidth; duvar.style.height = oda.offsetHeight + yol / HIZ + 'px'; basla();
    };
    yillar.forEach(y => y.a.addEventListener('click', o => { if (genis.matches) { o.preventDefault(); git(y.el.offsetLeft - innerWidth * .06); } }));
    duvar.addEventListener('wheel', o => { if (genis.matches && Math.abs(o.deltaX) > Math.abs(o.deltaY)) { o.preventDefault(); scrollBy({ top: o.deltaX / HIZ, behavior: 'instant' }); } }, { passive: false });
    // Klavyeyle gezerken odağın olduğu sergi görünür kalsın.
    serit.addEventListener('focusin', o => { oda.scrollLeft = 0; if (genis.matches && o.target.matches(':focus-visible')) git(o.target.closest('.sergi').offsetLeft - innerWidth * .1); });
    addEventListener('scroll', basla, { passive: true }); addEventListener('resize', olc); addEventListener('load', olc);
    document.fonts?.ready.then(olc); olc();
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
