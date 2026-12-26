# Tefsîrü'n-Nesefî (Medârik): tam tercüme ve izah

**Çalışma dalı `claude/busy-fermi-301rph`** (1. cilt `main`'de, sw v1171). Anahtar `nesefi`, raf `tefsir`. Dil: `SERH-DILI.md`; düzen Celâleyn'inki, metin parça parça, iki renk.

**Kullanıcının kararı: kitap bütünüyle bitmeden hiçbir yeni cilt yayınlanmaz, `main`'e gönderilmez.** Commit başlığı `[CF-Pages-Skip]` ile başlar.

## Kalınan yer
Hangi bölümün bittiği dosyalardan anlaşılır: `python3 tools/medreseler/kaynak/nesefi/kur.py <sûre>` (yazmadan denetler) ve `unite/` klasörü. Bakara 40–141 eski sohbetin kabında kalıp kaybolduğu için yeniden yazılmaktadır.
**Kullanıcının kararı: işi tek sohbet, tek başına yapar; yardımcı ajan açılmaz.** Bağlayıcı kılavuz `YAZIM.md`. Büyük sûrelerin metni parçalara bölünmüştür (`metin/SSS-NNN.txt`). Sûre notları ve hocaya sorular: `notlar/SSS.txt` (`SORU:` satırları).
Argümansız `kur.py`, `data/` dosyalarını yazar; ancak bütün kitap bitince çalıştırılır.

## Ciltler (`nesefi_pdf.py` > `CILT`; biten cilt oradaki sıraya göre eklenir)
1. Mukaddime, Fâtiha – Bakara 39 (Arapça ~15.700 kelime) · 2. Bakara 40–141 · 3. Bakara 142–286 · 4. Âl-i İmrân · 5. Nisâ – Mâide · sonrası En‘âm'dan itibaren ~25–30 bin kelimelik ciltlere bölünecek.

## Bir bölüm nasıl yazılır
1. `python3 tools/medreseler/kaynak/nesefi-ara.py indir` (kaynaklar `$KAY`), yeni sûrede `metin-kur.py <sûre> --yaz`.
2. `metin/SSS.txt` okunur, `SSS.fark.txt` ve el-İklîl ile düzeltilir, tashih `notlar.txt`'ye yazılır. Beyit `¦a … b¦`.
3. `unite/SSS-NNN.txt`: her satır bir parçanın tercümesi, `k:` izah. Kaynak araması: `nesefi-ara.py "ksf|ibare|adet|önce|sonra"`, sayfa: `"ksf|s 1/39"`. el-İklîl: `iklil.js`.
4. `python3 tools/medreseler/kaynak/nesefi/kur.py` (0 hata olmalı; el-İklîl ibareleri `/tmp/iklil-bekleyen.json`'dan tarayıcıda denetlenir, sonra `dogrulanan.json`'a eklenir).
5. Ekran: `/tmp/sahte/ek.js` içine `OKU.nesefi=N;SERH.nesefi=90;TEF.nesefi=["…"];` → `dene.py nesefi --sahte /tmp/sahte`. PDF: `CIKTI=/tmp CHROME=/opt/pw-browsers/chromium python3 tools/medreseler/nesefi_pdf.py 1`.

## Yayında yapılacaklar (cilt bitince)
İkinci okuma → son `main` → `medreseler-veri.js`: `OKU`, `SERH`, `TEF`, `KEL`, kitap açıklaması · `medrese.js` tefsir rafı · `indirK` ve `ders/` (`uret.js`) · sürümler · `dene.py nesefi celaleyn sasi`, `kontrol.py` · README.
Eski Arapça metin `nesefiar` anahtarındadır; son cilt çıkınca kaldırılır.
Ekran denemesinde kabuk Google Fonts'a erişemez, âyetlerde harf eksik görünür; Amiri yerelden verilerek bakılır (npm `@fontsource/amiri`).
