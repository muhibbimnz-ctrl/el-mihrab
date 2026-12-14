# Osmanlıca dersleri — çalışma notları
Çalışıyor: yok. Sayfa `osmanlica-unite.html`; üretmek için `python3 tools/osmanlica/kur.py`. 2026-12-14: kullanıcı onayıyla main’e alındı.

## Kural
Hiçbir yazım hafızadan yazılmaz; kaynaktan kontrol edilir. Doğrulanamayan «kontrol edilecek» diye işaretlenir.

## Düzen (2026-12-14, kullanıcı: «Selîka gibi olsun, kaidesi olsun»)
Sayfa `arapca-unite.html`den üretilir (`tools/osmanlica/kur.py`); ünite kaynağı `tools/osmanlica/a1_01.py`. Selîka'nın 5 sekmesi ve aynı veri biçimi. Yeni ünite için kur.py'deki tek ünite varsayımı genişletilecek.
## Ünite 1 kaynakları
- Kaideler: https://www.kevserhavuzu.com/documents/1-osmanli-turkcesi-185.pdf (İÜ ders kitabı; özet araçla okundu)
- Kelimeler kısmen: https://osmanlicacalisma.blogspot.com/2019/03/osmanlca-okutucu-harflerin-kurallar.html
- **Kontrol edilecek:** diyaloglar, okuma, hikâye, alıştırmalar ve kelimelerin çoğu özgün; yazımları Claude kaynaksız yazdı. Kaide metni de ders kitabıyla tek tek karşılaştırılacak.
## Durum (2026-12-14)
Ünite 1–3 yayında; sıradaki Ünite 4 «He: e ve a». Her ünite `tools/osmanlica/a1_NN.py` (yardımcılar ve denetim `ortak.py`), sonra `python3 tools/osmanlica/kur.py`, sw.js sürümünü artır. Mevcut bir ünitenin verisi değişirse kur.py'deki `?v=` sayısını artır.
- **Kontrol edilecek:** Ünite 2 ve 3'ün kaideleri, metinleri ve yazımlarının tamamı kaynaksız yazıldı.
## Sıra (MEB programı)
https://mufredat.meb.gov.tr/Dosyalar/2019930144419862-Osmalı%20Türkçesi%20döp.pdf
