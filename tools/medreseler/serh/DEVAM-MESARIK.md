# DEVAM: Meşâriku'l-envâri'n-nebeviyye (anahtar `mesarik`, raf `hadis`, dal `claude/sira-mesarik`)

Radıyyüddîn es-Sâgānî, ö. 650/1252. Komut ve sahibinin sonraki sözleri: `KOMUT-MESARIK.md`. Kitap yarımken yayınlanmaz.

## Durum
- Plan: 150 ünite, 2269 hadis (`kaynak/mesarik-plan.txt`). Sahibi 99 üniteyi az buldu: 150 ünite, ünitede 10-15 hadis.
- Yazılan ünite: 1 / 150 (hata 0, fark 0). İlk ünite gösterildi; sahibi "o sırada sen devam et" dedi, onay beklenmez.

## Dosyalar
- Sahibinin dosyaları (depoya KONMAZ, yalnız okunur): `14_Yayinevi_Baskisi.docx` (tahkikli Arapça), `Kesfu-l-Mesarik-Okuyucu-Cilt-1..5.docx`. Kopyaları `/home/user/mesarik-kaynak` (KAY).
- KAY/js/H.json: hadis kutuları (2269); kes.json: kutunun Keşf sayfası; ar.json: tahkikli metnin paragrafları; kpdf/cN.t: ciltlerin sayfa sayfa metni (LibreOffice ile dizildi, sayfalar içindekilerle tutuyor); ia/mes.pdf: Meşârik baskısı (PDF sayfası = basılı + 1); ia/mub1..3: İbn Melek. `KAY/oku.py ILK SON` şerhi basar. KAY kaybolursa docx'ler yeniden istenir.

## Usul (depo kökünden)
1. `KAY=… mesarik-numara.py ILK SON` → doğrulanan numaralar `mesarik-numara.txt`; baskı yeri görüntüden `mesarik-baski.txt`; düzeltmeler `mesarik-notlar.txt`.
2. `mesarik-metin.py` → `mesarik.txt`; şerh `mesarik-unite/NN.txt` (yalnız `@no`, `k:`, `oz:`); `mesarik-kur.py` (hata 0) → `mesarik-serh.py --fark` (fark 0).
3. `mesarik-pdf.py`; telefon `mesarik-yardim/tel.py`; yayında `mesarik-site.py` son main'in medreseler.js'ine işler (Oku ve Ezber kalır, soru yoktur).
- Şerh yalnız gereken yerde ve kısa; mânası açık hadise konmaz.

## Bulgular
- Kutularda bulunmayıp baskıda olan hadisler eklenecek (baskı no): 596, ~874, ~936, 1561, 1573, ~1904, ~1947, ~1976, 2039, 2218; 2101–2215 arasında bir fark daha aranacak. Mükerrer: 1280 = 1282.
- Baskıda son numara 2272, Keşfü'z-zunûn 2246 yazar.
- Hadis metnine karışan şârih sözleri ("Buhârî ve Müslim ondan rivayet etmiştir", "الحديث" / "Hadisin devamı vardır") çıkarılır, notlara yazılır.
