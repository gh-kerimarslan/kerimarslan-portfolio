# kerimarslan.com.tr

Kerim Arslan'ın kişisel sitesi. Sunucu, veritabanı veya dış font gerektirmez.

- `icerik/site.json`: sayfalar, başlıklar, metinler, görsel sırası ve görsel açıklamaları
- `icerik/hakkimda.html`: biyografi, sergiler, yayınlar
- `docs/`: yayınlanan site. HTML dosyaları elle değiştirilmez, `kur.py` üretir. `site.css` ve `site.js` elle düzenlenir.

Değişiklikten sonra: `python3 kur.py`

Yayın: GitHub, Settings, Pages, Branch `yeni-site`, klasör `/docs`. Alan adı bağlanırken aynı sayfada Custom domain alanına `kerimarslan.com.tr` yazılır.

Font: Jost (SIL Open Font License, `docs/font/LISANS.txt`). Fotoğraflar © Kerim Arslan, tüm hakları saklıdır.
