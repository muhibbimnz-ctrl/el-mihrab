# Şerhu'l-Varakāt: kaldığımız yer

**Safha:** sahibi “devam” dedi (2 Ocak 2027); örneğin düzeni, 19 ünitelik plan, “âm” ve “ceza” yazılışı kabul edildi. Mahallî’nin şerhinin Arapçası her ünitede tam verilir. Kitap sonuna kadar durmadan yazılır. Komut: `KOMUT-VARAKAT.md`. Dal: `claude/sira-varakat`.

## Kararlar
- Esas neşir Taybe (1446/2024). Farklar ve açık meseleler `kaynak/varakat-notlar.txt`, terimler `varakat-terim.txt`, plan `varakat-plan.md` (19 ünite; 17 ile 18 birleşti).
- “âm” yazılır (cem esas).
- Derleyiciye uymayan `tb:` yalnız komutta sayılan cetveller için.

## Derleme (depo kökünden; KAY = Şâmile sayfalarının klasörü, oturumla silinir, `varakat-indir.py` ile yeniden iner)
`kaynak/varakat.txt` (harekeli esas metin) + `kaynak/varakat-unite/NN.txt` → `KAY=… python3 tools/medreseler/kaynak/varakat-kur.py`; sonra `varakat-nusha.py`, `varakat-serh.py --fark`, `varakat-site.py <deneme>`, `varakat-goruntu.py`, `varakat-pdf.py`; hepsi `CIKTI=<deneme>/data/medreseler` ile.
Basılı kitapların ibareleri `kaynak/varakat-el-kaynak.txt`'ye sayfa resminden elle yazılır. PDF sayfası − basılı sayfa: Taybe 1, Dekâik 1, Hattâb 2, Câvî 2, Abbâdî 3, Firkâh 0, Kâmiliyye 0.
Python için playwright, pillow, numpy, pikepdf, pymupdf ve `/tmp/amiri` (npm @fontsource/amiri) gerekir.

## Sıradaki
Komutun 14. maddesindeki 1–7 bitti: üç okuma, harekelerin baştan sona okunması, dipnotların yerinden denetimi, PDF (215 sayfa), 390/820/1440 denemesi, `uret.js` tanıtım cümlesi, son main’in alınması. Kitap siteye konmadı. Kalan: **sahibinden yayın onayı**, yayın, canlı kontrol, 15. maddedeki rapor ve iki görsel.
Main’deki yeni düzende Ezber · Alıştır · Sına her şerhli kitapta ünite sonunda durur; komutun 10. maddesi ise “yalnız Oku” der. Onayda sahibine sorulur.
