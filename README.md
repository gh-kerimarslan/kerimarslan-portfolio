# kerimarslan.com.tr

Kerim Arslan'ın kişisel sitesi. Sunucu, veritabanı veya dış font gerektirmez.

- `icerik/site.json`: sayfalar, başlıklar, metinler, görsel sırası ve görsel açıklamaları
- `icerik/hakkimda.html`: biyografi, sanatçı beyanı, küratörlük, sergiler. Türkçesi `icerik/tr.html`
- Ana sayfa: `icerik/site.json` içindeki `index`. `#brands`, `#documentary`, `#art`, `#curating` adresleri o seçimi doğrudan açar
- Practice (`art`): kendi işleri, küratörlükleri, yazıları. Yeni yazı `site.json` içindeki `art` altında `yazilar` listesine eklenir
- Gece görünümü: ziyaretçinin seçimi, yoksa cihazının koyu ayarı ya da saat 20.00-06.00
- `docs/`: yayınlanan site. HTML dosyaları elle değiştirilmez, `kur.py` üretir. `site.css` ve `site.js` elle düzenlenir.

Değişiklikten sonra: `SITE_EPOSTA=<iletişim adresi> python3 kur.py` (adres verilmezse iletişim formu çıkmaz)

Yayın: GitHub, Settings, Pages, Branch `yeni-site`, klasör `/docs`. Alan adı bağlanırken aynı sayfada Custom domain alanına `kerimarslan.com.tr` yazılır.

Font: Jost (SIL Open Font License, `docs/font/LISANS.txt`). Fotoğraflar © Kerim Arslan, tüm hakları saklıdır.
