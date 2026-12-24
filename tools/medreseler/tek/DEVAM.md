# Tek kitap: kalan iş (24 Aralık 2026, sabah)

Her şey `tek-kitap` dalındadır; `main`'e hiçbir şey konmadı, yayın için kullanıcının onayı beklenir. Biten işi yeniden yapma, ekranı ve aracı yeniden yazma.

## Biten
- Birleştirici, okuma ekranı, eski etkinliklerin Alıştır/Sına karşılığı, eski adresler, eski kayıt aktarımı, parça parça indirme, PDF üreticisi, otomatik denetim (`denetle.py`, `dene.py`), README ve KOMUT notları.
- Ünite sonunda küçük “Kelime ›” ve büyük “Sonraki ünite ›” düğmesi; Metin / Tercüme / Kelimeler / Şerh adları (renk yalnız bu on iki kitapta ve sonrakilerde).
- Giriş, özet, kelime ve düzeltmeler: İzhâr dışındaki on bir kitapta her ünitede var.

## Kalan (sırayla)
1. **İzhâr** ünite 22, 23, 24: g, oz, w (24 yalnız oz). `tek/izhar.txt`; kurallar `tek/KOMUT.md`.
2. **2. kontrol (hoca gözü)**, `tek/KOMUT.md` > “2. kontrol”. Hiçbir kitapta bitmedi.
   - katr: yarım; bulunanlar `kaynak/katr-denetim-1.txt` dosyasında, kaldığı yer son satırdan anlaşılır. Öncelik yeni konulan hareke.
   - ajurrumiyye (yeni hareke), birgivi (3.1, 6.4, 6.7, 6.9, 1.11 nisbet düzeltmeleri kaynağından), kavaid, avamil, zuruf, emsile, bina, maksud, izzi, kafiye, izhar.
   - Limit az yesin: aynı anda en çok iki çalışan; otomatik üretilen “tahlil”, “Âmili bulun” temrinleri tek tek okunmaz (şerhteki i‘râbın aynısıdır), `--et` yalnız gerekince.
   - Emsile, Binâ, Maksûd, İzzî, Kâfiye ve İzhâr'ın 1. kontrol raporu limit yüzünden alınamadı; bu kitaplarda okunmamış ünite kalmış olabilir, 2. kontrol hepsini okusun.
3. `python3 tools/medreseler/birlestir.py hepsi --veri`: satırlarda `!!` veya “YENİDE BULUNMAYAN” çıkmamalı. Sonra `denetle.py hepsi`, `denetle.py emsile bina maksud izzi --cekim` (رأى ve انج satırları doğrudur, motor onları üretmez), `dene.py` (önce `python3 -m http.server 8123`).
4. `bash tools/medreseler/tek/pdf.sh` (önce Amiri: `/tmp/amiri` içinde `npm pack @fontsource/amiri` ve aç). Her PDF 25 MB altında kalmalı. Depodaki bina, kafiye, izhar, zuruf PDF'leri DENEMEDİR, yeniden basılır. PDF sayfalarına gözle bak.
5. Son `main`'i al, birleştir, `?v=` ve `sw.js` sürümünü yükselt, dala gönder.
6. Kullanıcıya özet: kitap başına ünite, şerh, tablo, temrin, soru (eski ve yeni yan yana, `birlestir.py` yazar), PDF sayfası, düzeltilen yanlışlar, yeni yazılan yerler, hocaya sorulacaklar. Sonra yayın onayı iste.

## Hocaya sorulacaklar (şimdiye kadar)
- Katr: 1.1 «محذوفين», 11.8 «بثنة» (matbu nüsha); rivayet farkı 7.8 هزة, 7.9 نضت, 11.6 أتاك, 2.12 الخور; 0.13 “وجزم في فعل” ibaresi.
- Kavâid: 12.2 «فهلا» kıraati (Übey, İbn Mes‘ûd); 11.0, 13.3, 14.4, 15.4 nüsha ve nisbet notları.
- Birgivî (yazma nüshaya bakılmalı): 1.12, 3.17–3.22, 4.7, 4.9, 5.8, 7.11, 7.12, 7.13 «لَمْ يَتَّصِلْ».
- Âcurrûmiyye 13.0: “mansûblar on beştir”, sayılan on dört. Avâmil 9.7: Mü’minûn 36'daki lâm.
- Eski şerh “siz”, yeni giriş ve özetler “sen” diyor; birleştirilsin mi, kullanıcıya sor.
