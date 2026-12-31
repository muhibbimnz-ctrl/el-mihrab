# DEVAM: Meşâriku'l-envâri'n-nebeviyye (anahtar `mesarik`, raf `hadis`, dal `claude/sira-mesarik`)

Radıyyüddîn es-Sâgānî, ö. 650/1252. Komut ve sahibinin sonraki sözleri: `KOMUT-MESARIK.md`. Kitap yarımken yayınlanmaz.

## Durum
- Plan: 150 ünite, 2269 hadis (`kaynak/mesarik-plan.txt`). Sahibi 99 üniteyi az buldu: 150 ünite, ünitede 10-15 hadis.
- Yazılan ünite: 150 / 150 (hata 0, fark 0). İlk ünite onaylandı ("Devam böyle güzel olmuş."); kitap bitene kadar durmadan yazılır.

- KİTAP BİTTİ: iki okuma, baskıyla karşılaştırma, iki kontrol, mukaddime, PDF (1628 sayfa) ve telefon görüntüsü tamam. Site kaydı işlendi, sw v1266 ile yayınlanır.

## Dosyalar
- Sahibinin dosyaları (depoya KONMAZ, yalnız okunur): `14_Yayinevi_Baskisi.docx` (tahkikli Arapça), `Kesfu-l-Mesarik-Okuyucu-Cilt-1..5.docx`. Kopyaları `/home/user/mesarik-kaynak` (KAY).
- KAY/js/H.json: hadis kutuları (2269); kes.json: kutunun Keşf sayfası; ar.json: tahkikli metnin paragrafları; kpdf/cN.t: ciltlerin sayfa sayfa metni (LibreOffice ile dizildi, sayfalar içindekilerle tutuyor); ia/mes.pdf: Meşârik baskısı (PDF sayfası = basılı + 1); ia/mub1..3: İbn Melek. `KAY/oku.py ILK SON` şerhi basar. KAY kaybolursa docx'ler yeniden istenir.

## Usul (depo kökünden)
1. `KAY=… mesarik-numara.py ILK SON` → doğrulanan numaralar `mesarik-numara.txt`; baskı yeri görüntüden `mesarik-baski.txt`; düzeltmeler `mesarik-notlar.txt`.
2. `mesarik-metin.py` → `mesarik.txt`; şerh `mesarik-unite/NN.txt` (yalnız `@no`, `k:`, `oz:`); `mesarik-kur.py` (hata 0) → `mesarik-serh.py --fark` (fark 0).
3. `mesarik-pdf.py`; telefon `mesarik-yardim/tel.py`; yayında `mesarik-site.py` son main'in medreseler.js'ine işler (Oku ve Ezber kalır, soru yoktur).
- Şerh yalnız gereken yerde ve kısa; mânası açık hadise konmaz.

## Bulgular
- Bütün kitabın metni hazır: 2269 hadis (kutu 435 ve 1280 mükerrer olduğu için çıkarıldı; dosyada kutu dışında kalan iki hadis, 1902 ve 1972'den sonra, eklendi). Hadislerin eksik devamı `mesarik-kuyruk.txt`de. `@no` sıra numarasıdır, ikinci değer kutu numarasıdır (435'ten sonra bir, 1280'den sonra iki eksik; notlar kutu numarasıyla yazılır).
- 60 kelimeyi geçen hadislerin bölme yerleri `mesarik-bol.txt`de makinece önerilmiştir; ünite okunurken Arapça ile Türkçesi karşılaştırılıp düzeltilir.
- Buhârî-Müslim numaraları: şüpheli olanlar `gor.py` çıktısında "?" ile görünür, metni okunup `mesarik-numara-elle.txt`ye yazılır (`yap` sırası: elle.py, metin.py, kur.py, serh.py --fark).
- Atûfî'nin metninde hiç bulunmayıp baskıda olan hadisler (baskı no): 596, 874 (zübâb), 931 (neseme), 1573 (Ammâr), 1947 (gattû'l-inâ, ikinci rivayet). Metin ve tercüme yalnız sahibinin dosyalarından alındığı için eklenmedi; raporda ve notlarda bildirilir. 1561, 2039, 2218 bizde önceki hadisin devamındadır.
- Baskıda son numara 2272, Keşfü'z-zunûn 2246 yazar.
- Hadis metnine karışan şârih sözleri çıkarılır, notlara yazılır.

## Ünite yazma
1. `python3 …/mesarik-yardim/gor.py N N+1 -c 95 | python3 …/bolk.py` → /tmp/g.1, g.2 … okunur (gramer cümleleri elenmiş şerh özeti; tamamı `oku.py`).
2. `mesarik-unite/NN.txt`: şerh yalnız gereken yerde, kısa; sonda 3-6 `oz:`.
3. Hata 0, fark 0 olunca kaydedilir, dala gönderilir.
