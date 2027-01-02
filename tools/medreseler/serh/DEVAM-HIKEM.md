# el-Hikemü'l-Atâiyye: kaldığımız yer
**Safha:** 290 ünitenin hepsi yazıldı (264 hikmet, mektuplar 265–274, münâcât 275–290). Şimdi komutun 12. bölümü (bitirme işleri) yapılıyor. Komut: `KOMUT-HIKEM.md`. Dal: `claude/sira-hikem`.
## Kararlar
- Sahibinin sözü (örnekten sonra): “Çok uzun olmuş. O kadar da uzun olmasın. Onun dışında devam et. Bitir.” Şerhler bu yüzden kısadır (çoğu 150–350 kelime).
- Esas metin teklifi: Halefullah neşri, 264 numara. Farklar, sayım ve açık meseleler `kaynak/hikem-notlar.txt`; terimler `hikem-terim.txt`; plan `hikem-plan.md` (290 ünite).
- Metin yalnız `hikem-esas.txt`'de, başlık yalnız `hikem-baslik.txt`'de düzeltilir; sonra `python3 tools/medreseler/kaynak/hikem-metin.py` → `hikem.txt`.
## Kaynaklar (archive.org `chorou7hikam` ve komuttaki kayıtlar; oturumla silinir, yeniden iner)
Basılı kitapların ibareleri `kaynak/hikem-el-kaynak.txt`'ye sayfa resminden elle yazılır.
Künyeler ve rumuzlar `kaynak/hikem-unite/kaynak.json`. PDF sırası (0'dan) ile basılı sayfa: zer +1, iqb =, mun −1, aks =, srn +1, ser +1, abb −4, sin +1, ten −1 (basılı = sıra + bu sayı).
Müslim numarası sitenin verisindeki değil, meşhur numaradır (2816, 2655); bu yüzden `hd:` yerine elle yazılır.
## Derleme (depo kökünden; CIKTI depo dışında bir deneme klasörü)
`KAY=<kay> python3 tools/medreseler/kaynak/hikem-kur.py` → `serh/hikem*.txt`; `CIKTI=<d>/data/medreseler` ile `hikem-serh.py --fark`, `hikem-site.py <d>`, `hikem-goruntu.py <d> <çıktı> <ünite sırası…>`, `CHROME=/opt/pw-browsers/chromium hikem-pdf.py hikem "<ad>" "<Arapça ad>" "<müellif>"`.
`hikem-site.py` yalnız bu kitapta: özetin adı “Hikmetin özü”, âyetin etrafındaki kutu kalkar (`.hkm`).
## Yapılan
290 ünite, hata 0, metin farkı 0.
## Sıradaki (§12)
1 Arapça–tercüme okuması · 2 Türkçe okuma · 3 son elli/ilk elli · 4 hareke, âyet, hadis, dipnot · 5 mukaddime (`hikem-unite/00.txt`) ve konu fihristi · 6 PDF · 7 genişlikler ve denetimler · 8 son main, sürüm, ONAY, yayın.
