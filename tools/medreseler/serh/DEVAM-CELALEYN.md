# Tefsîrü’l-Celâleyn: tam tercüme ve şerh

**Durum: YAYINDA (kullanıcı onayı, 25 Aralık 2026; `sw` v1151, `medreseler-veri.js?v=27`, `medreseler.js?v=30`).** Kitabın tamamı Arapça asılla ikinci defa okundu, 336 satır düzeltildi (`kaynak/celaleyn/notlar.txt`).

- 161 ünite (mukaddime, 114 sûre, 17. sûreden sonra Süyûtî’nin hâtimesi), 6236 âyet, 870 dipnot. PDF yedi cilt, 3776 sayfa.
- Bağlayıcı dil: `SERH-DILI.md`. Düzen: âyet → Elmalılı meali → Celâleyn metni (iki renk) → tercüme → gerekiyorsa şerh.
- **Yalnız** `tools/medreseler/kaynak/celaleyn/unite/SSS-NNN.txt` düzeltilir. Sonra depo kökünden:
  1. `python3 tools/medreseler/kaynak/celaleyn/kur.py` (yeni dipnot eklenecekse `KAY=<kaynak klasörü>`)
  2. `CHROME=/opt/pw-browsers/chromium python3 tools/medreseler/celaleyn_pdf.py [cilt…]` (`/tmp/amiri` içinde `npm pack @fontsource/amiri`)
  3. `CHROME=… python3 tools/medreseler/dene.py celaleyn --boy 360x740,1440x900 --gorunum acik,gece`
- Ekran: `medreseler.js` > `tefCiz`; hangi kitabın bu düzende olduğunu `medreseler-veri.js` > `TEF` söyler (PDF ciltlerinin adı da orada). Bu düzende yalnız Oku vardır; kelime, temrin, soru, deneme yoktur. Üniteler tek tek dosyadadır (`serh/celaleyn/<n>.json`), dizin `serh/celaleyn.json`.
- Eski 194 bölümlük Arapça metindeki okuma kaydı ilk açılışta yeni üniteye aktarılır (`D.cly`).
- Kaynaklar, nüshalar, denetim: `kaynak/celaleyn/notlar.txt` · terimler: `terimler.txt` · hocaya sorulacaklar: `hocaya-sorulacaklar.txt`.

## Yapılabilecek
Bir hocanın okuması (önce `hocaya-sorulacaklar.txt` 7. maddedeki dört yer), basılı nüshayla sûre başlıklarının doğrulanması.
