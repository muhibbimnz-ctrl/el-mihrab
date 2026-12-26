# Tefsîrü'n-Nesefî (Medârik): tam tercüme ve izah

Dal `claude/sira-nesefi`. Anahtar `nesefi`, raf `tefsir`. **Yayında değil; hiçbir cilt bitmedi.** Dil: `SERH-DILI.md`; düzen Celâleyn'inki, metin parça parça, iki renk.

## Kalınan yer
- [x] Müellifin mukaddimesi, Fâtiha (yazıldı, kullanıcıya gösterildi) · [x] Bakara 1–39 (1. cildin metni tamam)
- [ ] **Sıradaki: 1. cildin iki okuması, PDF, ekran, yayın; sonra Bakara 40** (`metin/002.txt` 2:40'tan itibaren tashih edilmedi, `002.fark.txt`'ye bakılır)
- İkinci okuma: hiçbir bölüm için yapılmadı.

## Ciltler (`nesefi_pdf.py` > `CILT`; biten cilt oradaki sıraya göre eklenir)
1. Mukaddime, Fâtiha – Bakara 39 (Arapça ~15.700 kelime) · 2. Bakara 40–141 · 3. Bakara 142–286 · 4. Âl-i İmrân · 5. Nisâ – Mâide · sonrası En‘âm'dan itibaren ~25–30 bin kelimelik ciltlere bölünecek.

## Bir bölüm nasıl yazılır
1. `python3 tools/medreseler/kaynak/nesefi-ara.py indir` (kaynaklar `/home/claude/kay`), yeni sûrede `metin-kur.py <sûre> --yaz`.
2. `metin/SSS.txt` okunur, `SSS.fark.txt` ve el-İklîl ile düzeltilir, tashih `notlar.txt`'ye yazılır. Beyit `¦a … b¦`.
3. `unite/SSS-NNN.txt`: her satır bir parçanın tercümesi, `k:` izah. Kaynak araması: `nesefi-ara.py "ksf|ibare|adet|önce|sonra"`, sayfa: `"ksf|s 1/39"`. el-İklîl: `iklil.js`.
4. `python3 tools/medreseler/kaynak/nesefi/kur.py` (0 hata olmalı; el-İklîl ibareleri `/tmp/iklil-bekleyen.json`'dan tarayıcıda denetlenir, sonra `dogrulanan.json`'a eklenir).
5. Ekran: `/tmp/sahte/ek.js` içine `OKU.nesefi=N;SERH.nesefi=90;TEF.nesefi=["…"];` → `dene.py nesefi --sahte /tmp/sahte`. PDF: `CIKTI=/tmp CHROME=/opt/pw-browsers/chromium python3 tools/medreseler/nesefi_pdf.py 1`.

## Yayında yapılacaklar (cilt bitince)
İkinci okuma → son `main` → `medreseler-veri.js`: `OKU`, `SERH`, `TEF`, `KEL`, kitap açıklaması · `medrese.js` tefsir rafı · `indirK` ve `ders/` (`uret.js`) · sürümler · `dene.py nesefi celaleyn sasi`, `kontrol.py` · README.
**Karar gerekli:** uygulamadaki `nesefi` şimdi 475 bölümlük tam Arapça metindir. 1. cilt aynı anahtarla yayınlanınca kalan sûrelerin Arapçası ekrandan kalkar. Öneri: eski metin, kitap bitene kadar "Arapça metin" olarak ayrı bir anahtarda (`nesefiar`) dursun.
