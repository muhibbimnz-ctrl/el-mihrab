# DEVAM: Kafvü'l-eser fî safvi ulûmi'l-eser (anahtar `kafv`, raf `hadis`, dal `claude/sira-kafv`)

Radıyyüddîn İbnü'l-Hanbelî el-Halebî el-Hanefî, ö. 971/1563. Sahibinin tam komutu: `KOMUT-KAFV.md`. Kitap yarımken yayınlanmaz.

## Durum
- Metin kuruldu, plan çıktı: 27 ünite, 8485 kelime.
- **Sahibi ilk ünite yazılırken izin verdi (30 Aralık 2026): "Birinci üniteyi yazdıktan sonra bana gönder ve devam et."** Kalan üniteler durmadan yazılır; ara rapor verilmez, onay sorulmaz. Yanlış bildirirse düzeltilir.
- Yazılan ünite: 27 / 27.
- Mukaddime yazıldı, kitap kaydı açıldı, birinci ve ikinci okuma yapıldı. Bütün PDF sayfalarına (326) ve 27 ünitenin telefon görüntüsüne bakıldı. `dene.py kafv`: kitaba ait sorun yok; `kontrol.py`: sorun yok.
- **Yayınlandı: v1259 (30 Aralık 2026), canlı site kontrol edildi. Kalan iş yok; hoca görmedi.**

## Plan
| Ünite | Bahis | Kelime | Baskı sayfası |
|---|---|---|---|
| 1 | Dîbâce (1): er-Râmehürmüzî’den İbn Hacer’e hadis usûlü kitapları | 346 | 35–42 |
| 2 | Dîbâce (2): Nuhbe’nin şerhi, hâşiyeleri ve bu kitabın yazılması | 266 | 42–46 |
| 3 | Mütevâtir, meşhur, azîz ve garîb hadis | 379 | 46–48 |
| 4 | Âhâd haber: makbul ve merdud, bildirdiği bilgi; sahih ve hasen | 318 | 48–50 |
| 5 | Sahih ve hasenin dereceleri (1): Buhârî ile Müslim | 335 | 50–52 |
| 6 | Sahih ve hasenin dereceleri (2): yedi kısım | 349 | 52–59 |
| 7 | “Hasen sahih” sözü; güvenilir râvinin ziyadesi | 416 | 59–63 |
| 8 | Mahfûz, şâz, ma‘rûf, münker; i‘tibar, mütâbaat ve şâhid | 314 | 63–65 |
| 9 | Muhkem, muhtelifü’l-hadîs, nâsih ve mensuh; muallak ve mürsel | 376 | 65–69 |
| 10 | Mu‘dal, munkatı‘, tedlîs ve gizli irsâl | 319 | 69–73 |
| 11 | Râviye ta‘n (1): mevzû, metrûk, münker ve muallel | 281 | 73–75 |
| 12 | Râviye ta‘n (2): müdrec, maklûb, mezîd, muztarib, musahhaf ve muharref | 349 | 75–82 |
| 13 | Râviye ta‘n (3): ihtisar, mânâ ile rivayet, garîb lafızlar ve mübhem | 328 | 82–85 |
| 14 | Râviye ta‘n (4): mechul, mestûr ve bid‘at | 317 | 85–88 |
| 15 | Merfû, mevkuf, maktû‘; sahâbînin tarifi | 328 | 88–91 |
| 16 | Tâbiî ve muhadramlar; merfûun açık misalleri | 236 | 91–92 |
| 17 | Hükmen merfû, “şöyle yapardık” ve “sünnettendir” sözleri; müsned | 303 | 92–99 |
| 18 | Âlî ve nâzil isnad | 334 | 99–102 |
| 19 | Akranın birbirinden, büyüklerin küçüklerden rivayeti; sâbık ve lâhık | 220 | 102–104 |
| 20 | Mühmel, şeyhin rivayetini inkârı ve müselsel | 275 | 104–109 |
| 21 | Hadisi alma yolları | 325 | 109–111 |
| 22 | Edâ sîgaları ve an‘ane | 273 | 111–113 |
| 23 | Müttefik-müfterik, mü’telif-muhtelif, müteşâbih; tabakalar | 297 | 113–115 |
| 24 | Cerh ve ta‘dîl | 252 | 115–117 |
| 25 | Künyeler, isimler, lakaplar ve nisbeler | 326 | 117–119 |
| 26 | Mevâlî, kardeşler, şeyh ile talebenin edebi, yaş ve yazım | 263 | 119–121 |
| 27 | Mukabele, semâ‘, rihle, tasnif ve hadisin sebebi | 360 | 121–123 |

## Çalışma yolu (depo kökünden)
1. `export KAY=<klasör>`; `python3 tools/medreseler/kaynak/kafv-indir.py` kaynakları indirir (kar mun zeb lkn ted ser kef sas nuz nuk kfs).
2. `kafv-metin.py plan kur`: `kafv-duzelt.txt` + plan → `kafv.txt`. Harekeli metin ünite dosyalarındadır.
3. `kafv-ara.py "kar|ibare|adet|önce|sonra"` arar, `"kar|s 136-138"` sayfa okur. Baskının dipnotu ve tek sayfasına bakılan eserler `kafv-el-kaynak.txt`de (yalnız gözle okunan sayfa).
4. `kafv-kur.py` (hata 0), `kafv-serh.py --fark` (fark 0). Yeni kaynak kullanılınca rumuzu `00.txt` cetveline eklenir. `kafv-coz.py N` dipnot sayfasını düzeltir.
5. PDF: `CHROME=/opt/pw-browsers/chromium python3 -W ignore tools/medreseler/kafv-pdf.py kafv "Kafvü’l-eser fî safvi ulûmi’l-eser" "قَفْوُ الْأَثَرِ فِي صَفْوِ عُلُومِ الْأَثَرِ" "Radıyyüddîn İbnü’l-Hanbelî el-Halebî"` (pikepdf, pymupdf ve /tmp/amiri gerekir: `isarat-yardim/hazirla.sh`).
6. Telefon: `isarat-yardim/tel.py`nin kopyası, sahte medreseler.js (KELSIZ ve RUMUZLU'ya `kafv`) ve ek.js ile scratchpad'de.
7. Beyit `b:` ile ayrı `bs:` öbeğinde yazılır. Ünitede Latin harfli okunuş yoktur; Arapça lafız «…» içinde Arap harfiyle verilir.

## Nüzhe'ye gönderme (el-Mihrâb'daki 60 ders)
1 hutbe, ilk kitaplar · 2 Nuhbe niçin · 3 haber · 4 mütevâtir · 5 zarûrî/nazarî · 6 meşhur · 7 azîz · 8 garîb, âhâd · 9 karîneli haber · 10 ferd · 11 sahih · 12 dereceler · 13 Buhârî-Müslim · 14 yedi mertebe · 15 hasen · 16 hasen sahih · 17 ziyade · 18 mahfûz · 19 mütâbi‘ · 20 muhkem · 21 nâsih · 22 tercih · 23 muallak · 24 mürsel · 25 mu‘dal · 26 müdelles · 27 ta‘n · 28–29 mevzû · 30 metrûk, muallel · 31 müdrec · 32 maklûb · 33 yazı hatası, mânâ ile rivayet · 34 garîb · 35 bilinmeyen râvi · 36 bid‘at · 37 kötü hâfıza · 38 merfû · 39 sünnettendir · 40 mevkuf · 41 maktû · 42 müsned · 43 âlî · 44 akrân · 45 sâbık, mühmel · 46 inkâr, müselsel · 47–48 edâ · 49 kitap elden · 50 icâzet · 51 müttefik · 52 müteşâbih · 53 tabakalar · 54–55 cerh · 56 künye · 57 isimler · 58 lakap, mevâlî · 59 edep, yaş · 60 yazım…sebep.

## Sahibine ve rapora yazılacaklar
- Fasıl sayısı 43 çıktı (komutta 42): Şâmile fihristinde mütevâtir faslı ayrı görünmüyor.
- OpenITI JK000989, Şâmile 1531 ile aynı dizgidir; ayrı nüsha sayılmaz. İki archive.org görüntüsü de aynı baskıdır.
- Bakılacak şüpheli yerler: s. 73 "عشرة أشياء" (metin 9 sayar), s. 77 "ومن زاد أيضًا ممن نقص", s. 100 "والأول القويم", s. 114 "زيد بن عبد الله".
