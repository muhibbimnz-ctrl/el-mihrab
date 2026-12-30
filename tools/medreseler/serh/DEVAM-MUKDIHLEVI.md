# DEVAM: Mukaddime fî usûli'l-hadîs (anahtar `mukdihlevi`, raf `hadis`, dal `claude/sira-mukdihlevi`)

Abdülhak ed-Dihlevî, ö. 1052/1642. Sahibinin tam komutu: `KOMUT-MUKDIHLEVI.md`. Kitap yarımken yayınlanmaz.

## Durum
- Metin kuruldu, plan çıktı: 13 ünite, 4040 kelime.
- Yazılan ünite: 13 / 13 (hata 0, fark 0). 1. ünitenin PDF'ine ve telefonda Oku, Alıştır, Ezber, Sına ekranlarına bakıldı; ötekilere toplu bakılacak.
- **Sahibi ilk üniteyi onayladı (30 Aralık 2026): "Devam et bitir".** Kalan üniteler durmadan yazılır, ara rapor verilmez, onay sorulmaz.
- Kalan: iki okuma, görüntü kontrolleri, mukaddime (`00.txt` şimdi geçicidir, yalnız rumuz cetveli), KELSIZ, RUMUZLU, PDF, dene.py, kontrol.py, README, main'e yayın, canlı kontrol, rapor, Twitter görseli.

## Plan
| Ünite | Bahis | Kelime | Baskı sayfası |
|---|---|---|---|
| 1 | Hadis, eser ve haber; merfû, mevkuf ve maktû‘; ref‘in kısımları | 413 | 33–40 |
| 2 | Sened ve metin; muttasıl, muallak ve mürsel | 311 | 40–44 |
| 3 | Mu‘dal, munkatı‘ ve tedlîs | 328 | 44–49 |
| 4 | Muztarib, müdrec, mânâ ile rivayet, an‘ane ve müsned | 254 | 49–53 |
| 5 | Şâz, münker ve muallel; mütâbi‘, şâhid ve i‘tibar | 347 | 53–58 |
| 6 | Sahih, hasen ve zayıf; adâlet ve zabt | 223 | 58–63 |
| 7 | Adâlete dair ta‘n | 334 | 63–66 |
| 8 | Bid‘at; zabta dair ta‘n (1) | 265 | 66–70 |
| 9 | Zabta dair ta‘n (2); garîb, azîz, meşhur ve mütevâtir | 386 | 70–78 |
| 10 | Zayıfın kısımları, sahihin dereceleri, Tirmizî’nin ıstılahları | 292 | 78–83 |
| 11 | Hadisle delil getirmek; Buhârî ile Müslim | 251 | 83–87 |
| 12 | Sahihin yedi derecesi, şart, el-Müstedrek | 292 | 87–91 |
| 13 | Öteki sahih kitapları ve Kütüb-i Sitte | 344 | 91–104 |

## Çalışma yolu (depo kökünden)
1. `export KAY=<klasör>`; `mukdihlevi-indir.py` kaynakları indirir. `sad` (Sa'dî hâşiyeli neşir) archive.org'daki .rar'ın .bok dosyasındandır; `ia803104.us.archive.org` izinlidir. Bu metinde Fars kâfı (ک) vardır: arama ibaresinde kâf bulunmayan kelimeler seçilir.
2. `mukdihlevi-metin.py plan kur`: `mukdihlevi-duzelt.txt` + plan → `mukdihlevi.txt`.
3. `mukdihlevi-ara.py "kar|ibare|adet|önce|sonra"` arar, `"seh|s 1/136-139"` sayfa okur. Şâmile'de açılıp okunan tek sayfalar `mukdihlevi-el-kaynak.txt`dedir (kvk).
4. `mukdihlevi-kur.py` (hata 0), `mukdihlevi-serh.py --fark` (fark 0), sonra `mukdihlevi-serh.py`.
5. PDF: `CHROME=/opt/pw-browsers/chromium python3 -W ignore tools/medreseler/mukdihlevi-pdf.py mukdihlevi "Mukaddime fî usûli’l-hadîs" "مُقَدِّمَةٌ فِي أُصُولِ الْحَدِيثِ" "Abdülhak ed-Dihlevî"` (pip: playwright pikepdf pymupdf pillow; /tmp/amiri: `isarat-yardim/hazirla.sh`).
6. Telefon: `isarat-yardim/tel.py`nin kopyası (`#o-mukdihlevi-0`), sahte medreseler.js (KELSIZ ve RUMUZLU'ya `mukdihlevi`), ek.js `OKU.mukdihlevi=N;SERH.mukdihlevi=…;`. Alıştır, Ezber, Sına: `#a-`, `#e-`, `#s-`.

## Düzen
- Konu başına 1–2 soru; `oz:` 3–8; `al:`, `or:`, `hd:`, mesele ve kelime listesi yoktur. Istılah yalnız gerekirse.
- Alıştır, metnin 3–7 kelimelik noktalanmış parçalarından ve 240 harften kısa tercümelerden kurulur; her ünitede metin buna yetecek kadar noktalanır.
- Dört sütunlu cetvelde hücre 2–3 kelimeyi geçmez; geçerse telefonda sağdan taşar.
- Soru, önceki soruya bağlanmaz (Sına'da sıra karışır).

## Nüzhe'ye gönderme (el-Mihrâb'daki 60 ders)
1 hutbe, ilk kitaplar · 2 Nuhbe niçin · 3 haber · 4 mütevâtir · 5 zarûrî/nazarî · 6 meşhur · 7 azîz · 8 garîb, âhâd · 9 karîneli haber · 10 ferd · 11 sahih · 12 dereceler · 13 Buhârî-Müslim · 14 yedi mertebe · 15 hasen · 16 hasen sahih · 17 ziyade · 18 mahfûz · 19 mütâbi‘ · 20 muhkem · 21 nâsih · 22 tercih · 23 muallak · 24 mürsel · 25 mu‘dal · 26 müdelles · 27 ta‘n · 28–29 mevzû · 30 metrûk, muallel · 31 müdrec · 32 maklûb · 33 yazı hatası, mânâ ile rivayet · 34 garîb · 35 bilinmeyen râvi · 36 bid‘at · 37 kötü hâfıza · 38 merfû · 39 sünnettendir · 40 mevkuf · 41 maktû · 42 müsned · 43 âlî · 44 akrân · 45 sâbık, mühmel · 46 inkâr, müselsel · 47–48 edâ · 49 kitap elden · 50 icâzet · 51 müttefik · 52 müteşâbih · 53 tabakalar · 54–55 cerh · 56 künye · 57 isimler · 58 lakap, mevâlî · 59 edep, yaş · 60 yazım…sebep.

## Sahibine ve rapora yazılacaklar
- Komutta 14–16 ünite beklenmişti; metin istinsah kaydı çıkınca 4040 kelimedir, ünite başına 311 kelimeyle 13 ünite çıktı.
- Tehzîbü'l-âsâr: 5988'deki “Taberânî” düzeltilip “Taberî” yazıldı (Lemeât 1/99, Bereketî s. 34, Sehâvî 1/138).
- Merfû, mevkuf ve maktû‘un lugat mânâsı komuttaki kaynaklarda açıkça bulunamadı; Muhammed Emîn el-Hererî'nin el-Kevkebü'l-vehhâc'ından (1/505) alındı.
- Yayında: Oku sayfasının dibindeki ortak “Âyetler mushaftan, hadisler uygulamadaki hadis kitaplarından alındı” yazısı bu kitaba uymaz; PDF'te çıkarıldı, telefondaki ortak dosyadadır, sahibine söylendi.
- Hoca görmedi.

## Durum (30 Aralık 2026)
- 13 ünite, 435 dipnot, 125 soru; hata 0, fark 0. İki okuma yapıldı, mukaddime (`00.txt`) yazıldı, kitap kaydı (KELSIZ, RUMUZLU, SERH, OKU, KEL) yapıldı, PDF kuruldu (185 sayfa).
- Bütün PDF sayfalarına ve 13 ünitenin telefon ekranlarına (Oku, Alıştır, Ezber, Sına) bakıldı. dene.py bu kitaba ait bozukluk göstermedi, kontrol.py temiz.
- Telefonda bütün sayfanın görüntüsü alınırken `*{content-visibility:visible!important}` eklenir; yoksa bölümler boş görünür.
- Okunduğu sınıf iki kurumun kendi programından doğrulandı: Deobend 7. yıl (Nisab-Darul-Uloom-2020.pdf, s. 261), Nedve âliye 1 (aliya-syllabus-2026.pdf, s. 4).
- README yazıldı; v1263 ile main'e yayınlanır.
