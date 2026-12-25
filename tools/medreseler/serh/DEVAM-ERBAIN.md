# Kırk Hadis (el-Erbaûn): devam çizelgesi (dal: erbain)

## Nerede kalındı (25 Aralık 2026)
Metin tamam: `../kaynak/erbain.txt` (M1–M5 mukaddime, 1–42, N37 müellifin notu, H1 hâtime; hepsi harekeli, iki nüshayla karşılaştırıldı).
İlk 10 ünite (`../kaynak/erbain-unite/00–09.txt`): mukaddime · 1, 37 · 2–3 · 4 · 5, 28, 41 · 6, 10, 11, 30 · 7, 13, 35 · 9, 39 · 8, 14 · 12, 15, 29.

### Durum (25 Aralık 2026)
**18 ünitenin 18’i yazıldı**, 12 ve 30. hadislerin sened notu eklendi. `kayit.py`, `KELSIZ`, PDF (qpdf), `?v=` ve `sw.js` (v1148), README bu dalda hazır; ekran denemesi yapıldı.
**Kalan tek iş:** kullanıcı onayından sonra `main`’e almak (dal `main`’in önünde; `main` ilerlediyse önce birleştir, `sw.js` sürümünü yükselt).

## Usul
1. `git checkout erbain`. Oku: `KOMUT.md`, `KOMUT-AKAID-FIKIH.md`, `DEVAM-BULUG.md` “Konu üniteleri”; üslup için `../kaynak/erbain-unite/05.txt` ve `07.txt`.
2. Kaynak: `python3 tools/medreseler/kaynak/bulug-indir.py /home/claude/kay erb erb2 dak cam hid red` (1 dk).
3. Sayfa oku: `python3 tools/medreseler/kaynak/erbain-oku.py dak 70-74` · ara: `erbain-ara.py cam "regex"`.
4. Üniteyi `kaynak/erbain-unite/NN.txt` olarak yaz (p: #16; dipnot `[[dak 70]]`, öbek sonunda `N dak 70 | ne alındı | o sayfadaki Arapça ibare`). Her ünitede 5 oz, 5 al, 6 s.
5. `python3 tools/medreseler/kaynak/erbain-kur.py` (hata 0 olmalı) → `SERH_N=3 python3 tools/medreseler/serh.py erbain`.

## Kitap bitince
`serh.py erbain`, `dipnot.py erbain`; `medreseler.js` → `KELSIZ` kümesine `'erbain'` (kelime adımı yok, kullanıcı kararı); `kayit.py erbain hadiskitap ar "Kırk Hadis (el-Erbaûn)" "الأربعون النووية"` (`medreseler-veri.js`’te eski `erbain` kaydı var, çakışmasın); `pdf_serh.py` (İzah kutusu `k=='bulug'` şartına bağlı, erbain’i de ekle) → `qpdf` ile sıkıştır; `dene.py`; README, `sw.js`, `?v=`. **main’e ancak kullanıcı onayıyla.**

## Kullanıcı kararları
Şerh geniş, güzel, dipnotlu olsun; aldı bittiye gelmesin. Kelimeler (w:) yok. Tercümeler tam. Durmadan bitirilsin; “devam” yazdırılmasın, zamanlanmış hatırlatıcı konmasın. Uzun sessizlik olmasın: arada kısa haber verilsin. Kısa kitap istendiği için bu seçildi; seçim bitti, yeniden seçilmez.
