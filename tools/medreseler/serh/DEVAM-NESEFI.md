# Tefsîrü'n-Nesefî (Medârik): tam tercüme ve izah

**Çalışma dalı `claude/busy-fermi-301rph`** (`main`'de yalnız 1. cilt var, sw v1171). Anahtar `nesefi`, raf `tefsir`. Dil: `SERH-DILI.md`; düzen Celâleyn'inki, metin parça parça, iki renk.

**Kullanıcının kararı: kitap bütünüyle bitmeden hiçbir yeni cilt yayınlanmaz, `main`'e gönderilmez.** Commit başlığı `[CF-Pages-Skip]` ile başlar.

## Kalınan yer
Bütün sûreler tercüme edildi: 502 ünite, 6236 âyet, 481.980 Arapça ve 544.968 tercüme kelimesi, 2495 dipnot, hata 0. Her ünitede kaynaklı izah vardır.
- Birinci okuma (Arapça–tercüme) bütün sûrelerde yapıldı; yalnız Bakara 1–22'nin Arapçasıyla karşılaştırılması bu çalışmada yapılmadı, Türkçesi okundu.
- **İkinci okuma (baştan sona yalnız Türkçe) Bakara 40'tan sonrası için yapılmadı.** Yerine bütün kitapta makine taramaları (imlâ, noktalama, eksik/kaymış parça) ve rastgele 165 paragrafın okunması yapıldı.
- 1–19. cüzlerin bir kısmının ilk tercümesi yardımcı ajanlarca yazıldı, sonra Arapçasıyla okunup düzeltildi. **Kullanıcının kararı: iş tek başına yapılır; yardımcı ajan açılmaz.**
- Site kaydı ve 17 PDF bu dalda hazırdır (sw v1187); `main`'e konmadı. Eski Arapça metin (`nesefiar`) kaldırıldı, okuma kaydı `medreseler.js` > `D.nsg` ile yeni ünitelere taşınır.
Hocaya sorular: `kaynak/nesefi/HOCAYA-SORULAR.md` (sûre notlarındaki `SORU:` satırlarından). Bağlayıcı kılavuz `YAZIM.md`. Bir hoca görmedi.
Bir ünite değişince: `KAY=… python3 tools/medreseler/kaynak/nesefi/kur.py` (veriyi yazar), sonra o cildin PDF'i.

## Ciltler (`nesefi_pdf.py` > `CILT`; `medreseler-veri.js` > `TEF.nesefi` ile aynı sıra)
17 cilt: Fâtiha–Bakara 39 · Bakara 40–141 · Bakara 142–286 · Âl-i İmrân · Nisâ–Mâide · En‘âm–A‘râf · Enfâl–Yûnus · Hûd–İbrâhim · Hicr–Kehf · Meryem–Hac · Mü’minûn–Şuarâ · Neml–Secde · Ahzâb–Sâffât · Sâd–Şûrâ · Zuhruf–Zâriyât · Tûr–Tahrîm · Mülk–Nâs.

## Bir bölüm nasıl yazılır
1. `python3 tools/medreseler/kaynak/nesefi-ara.py indir` (kaynaklar `$KAY`), yeni sûrede `metin-kur.py <sûre> --yaz`.
2. `metin/SSS.txt` okunur, `SSS.fark.txt` ve el-İklîl ile düzeltilir, tashih `notlar.txt`'ye yazılır. Beyit `¦a … b¦`.
3. `unite/SSS-NNN.txt`: her satır bir parçanın tercümesi, `k:` izah. Kaynak araması: `nesefi-ara.py "ksf|ibare|adet|önce|sonra"`, sayfa: `"ksf|s 1/39"`. el-İklîl: `iklil.js`.
4. `python3 tools/medreseler/kaynak/nesefi/kur.py` (0 hata olmalı; el-İklîl ibareleri `/tmp/iklil-bekleyen.json`'dan tarayıcıda denetlenir, sonra `dogrulanan.json`'a eklenir).
5. Ekran: `/tmp/sahte/ek.js` içine `OKU.nesefi=N;SERH.nesefi=90;TEF.nesefi=["…"];` → `dene.py nesefi --sahte /tmp/sahte`. PDF: `CIKTI=/tmp CHROME=/opt/pw-browsers/chromium python3 tools/medreseler/nesefi_pdf.py 1`.

## Yayında yapılacaklar (cilt bitince)
İkinci okuma → son `main` → `medreseler-veri.js`: `OKU`, `SERH`, `TEF`, `KEL`, kitap açıklaması · `medrese.js` tefsir rafı · `indirK` ve `ders/` (`uret.js`) · sürümler · `dene.py nesefi celaleyn sasi`, `kontrol.py` · README.
Ekran denemesinde kabuk Google Fonts'a erişemez, âyetlerde harf eksik görünür; Amiri yerelden verilerek bakılır (npm `@fontsource/amiri`).
