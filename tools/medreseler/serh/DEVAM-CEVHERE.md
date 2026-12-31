# Cevhere, İthâf, Tuhfe: devam notu

Komutun tamamı: `KOMUT-CEVHERE.md`. Dal: `claude/sira-cevhere`.

## Durum (31 Aralık 2026)
- Plan: `../kaynak/cevhere-plan.md` (63 ünite, 144 beyit).
- Biten: 1.–63. ünite, üç kitapta. Hata 0, metin farkı 0.
- Sahibi 1. üniteyi gördü, “Devam et” dedi. Üç kitap bitene kadar sürer; her konuda sıra Cevhere, İthâf, Tuhfe.
- Yalnız biten ünitelerin düz Arapça metni hazırdır (`cevhere.txt`, `ithafmurid.txt`, `tuhfemurid.txt`); `cevhere-beyit.txt` 144 beytin hepsidir. Sonraki ünitelerin şerh metni ünite sırası gelince asıl baskıdan çıkarılıp karşılaştırılır.
- Üç mukaddime yazıldı (00.txt). KOMUT 13. maddedeyiz. Vezin (306 mısra) okundu. Cevhere: birinci ve ikinci okuma tamam. İthâf ve Tuhfe: birinci okuma tamam (1–63). İthâf ve Tuhfe ikinci okuma tamam (0–63). Dipnotlar: 6218 kaynak yerinin hepsi sayfasında bulundu; ibareyi cümleyle yan yana okuma tamam (1–63). PDF: 442 + 914 + 1486 sayfa, hepsine bakıldı (düzen için); üçü de tek cilt. Site denemesi: üç genişlikte 63 × 3 ünite açıldı, hata ve taşma yok; `kontrol.py` “sorun yok”. origin/main (v1283) dala alındı. Kalan: yayın (main için önce sahibinden onay), canlı sitede kontrol, rapor. Yayında: `cevhere-site.py`, üç kitap için `kayit.py … akaid ar`, `node tools/medrese/ana-veri.mjs`, `medreseler.html` içindeki `?v=` sayıları, `sw.js` sürümü, README; ders sayfaları `tools/arama/uret.js`.

## Çalışma sırası (`tools/medreseler/kaynak` içinden)
1. `<kitap>-unite/NN.txt` yazılır (harekeli metin, tercüme, izah); `cevhere-duz.py <kitap> <ünite> "بيت …"` düz metni çıkarır; `cevhere-kars.py` baskılarla karşılaştırır.
2. `python3 cevhere-sayfa.py <kitap> <ünite>`: `[[kısaltma ?|ne alındı|Arapça ibare]]` sayfalarını doldurur. İbarenin geçtiği yer okunmadan dipnot yazılmaz (`cevhere-ara.py "kısaltma|ibare|adet|önce|sonra"`).
3. `python3 cevhere-kj.py`, sonra `bash cevhere-der.sh`: hata 0 olmalı.
4. PDF (depo kökünden, önce `cevhere-site.py`, yoksa rumuz yerine “Metin, Tercüme” adları çıkar): `CHROME=/opt/pw-browsers/chromium python3 tools/medreseler/kaynak/cevhere-pdf.py <kitap>`. /tmp/amiri/package/files içinde Amiri gerekir.
5. Site denemesi: `cevhere-site.py`, `kayit.py`, `cevhere-goruntu.py`. Sonra medreseler.js, medreseler-veri.js, calismalar.js geri alınır; yayına kadar kaydedilmez.
6. Commit `[CF-Pages-Skip]` ile başlar.

## Kaynaklar
Taramalar depoda değil, `/home/user/cevhere-kaynak` altındadır; oturum kapanırsa silinir. `cevhere-indir.py` ve `cevhere-pk.py` ile yeniden kurulur; kısaltma ve archive.org kimlikleri `cevhere-indir.py` içindedir. Rumuzlar: `cevhere-rumuz.json`. Metin notları: `cevhere-notlar.txt`. Terimler: `cevhere-terim.txt`.
Basılı sayfa ile PDF sayfası farkı: hid değişir (cevhere-pk.py içindeki HID), em2 −1, sen +21, uch +5, tuh13 −1; em56 ve mel aynı, til +1 (basılı = PDF + 1).
