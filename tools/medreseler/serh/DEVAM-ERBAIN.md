# Kırk Hadis (el-Erbaûn): devam çizelgesi (dal: erbain)

## Nerede kalındı (25 Aralık 2026)
Metin tamam: `../kaynak/erbain.txt` (M1–M5 mukaddime, 1–42, N37 müellifin notu, H1 hâtime; hepsi harekeli, iki nüshayla karşılaştırıldı).
**18 ünitenin 10’u yazıldı ve denetlendi** (`../kaynak/erbain-unite/00–09.txt`): mukaddime · 1, 37 · 2–3 · 4 · 5, 28, 41 · 6, 10, 11, 30 · 7, 13, 35 · 9, 39 · 8, 14 · 12, 15, 29.

### Kalan 8 ünite (dosya adı: hadisler; İbn Dakīk sayfaları)
- 10: öfke, hayâ, güzel ahlâk: 16, 18, 20, 27 (dak 70–71, 73–74, 78–79, 94–95; cam 404–405, 410 öfkenin tarifi, 597 hayâ iki tür, 739 “fetva verseler de”; red 3/244 öfkeliyken boşama)
- 11: ihsan ve merhamet: 17 (dak 72; cam 428, 448; hid 4/350 bıçağı hayvanın önünde bilememek)
- 12: Allah’a güven, zühd, yolculuk: 19, 31, 40 (dak 75–77, 104–105, 132–133; cam 562, 857–858, 863, 1124)
- 13: istikamet ve cennet yolu: 21, 22, 23 (dak 80–81, 82–83, 84–86; cam 608; erb lafız notları 23)
- 14: kudsî hadis, zulüm yasağı: 24 (dak 87–90; cam 662; erb notları 24)
- 15: her iyilik sadaka: 25, 26, 36 (dak 91–93, 119–121; cam 684, 1004, 1028)
- 16: zarar yok, delil-yemin, kötülüğü değiştirmek: 32, 33, 34 (dak 106–108, 109–110, 111–115; cam 911, 952; hid 3/155 yemin davacıya döndürülmez)
- 17: Allah dostları, bağışlanma, hâtime: 38, 42 + H1 (dak 127–129, 137–139; cam 1157, 1167, 1175). Son ünitede kitap kapanışı ve sıradaki kitap.

**Tamamlanacak küçük iş:** 12. hadisin mürsel sayıldığı (05 değil 09. ünite) ve 30. hadisin senedindeki kopukluk (05. ünite) şerhe birer dipnotlu cümleyle eklenmeli; önce `cam`’daki sayfası bulunacak.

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
