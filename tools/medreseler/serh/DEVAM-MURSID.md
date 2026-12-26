# el-Mürşidü'l-muîn (İbn Âşir): çalışma notu
Dal: `claude/1sinif-mursid` (yalnız bu dala gönderilir). Komut: `KOMUT-RUMUZLU.md`.

## Yeniden başlarken
1. Kaynaklar depoda değildir; adresleri `kaynak/mursid-notlar.txt` sonundadır. OpenITI metinleri `$KAY/<anahtar>.txt` adıyla indirilir; tarama metinleri (`muhtasar`, `umm`) sayfa sonuna `PageV01P042` konarak kurulur.
2. `KAY=<klasör> python3 tools/medreseler/kaynak/serh-kur.py mursid` → hata 0; sonra `python3 tools/medreseler/serh.py mursid --fark` → fark 0.
3. Her ünitede önce Meyyâre'nin o beyitlere şerhi okunur (dur), sonra muhtasarı ve mu‘temed kitaplar.

## Ünite planı (beyit)
1 Mukaddime 1–5 · 2 Aklî hüküm 6–9 · 3 Mükellefin ilk vazifesi 10–13 · 4 Vâcip sıfatlar 14–16 · 5 Müstahil ve câiz 17–20 · 6 Sıfatların delilleri 21–30 · 7 Peygamberler 31–37 · 8 Kelime-i tevhid 38–40 · 9 İslâm, iman, ihsan 41–47 · 10 Şer‘î hüküm 48–53
11 Sular 54–56 · 12 Abdestin farzları 57–61 · 13 Abdestin sünnet ve faziletleri 62–68 · 14 Ara verme ve unutma 69–71 · 15 Abdesti bozanlar 72–77 · 16 Guslün yapılışı 78–85 · 17 Guslü gerektirenler 86–88 · 18 Teyemmüm 89–94 · 19 Teyemmümün sünnetleri ve bozanları 95–98
20 Namazın farzları 99–104 · 21 Namazın şartları 105–111 · 22 Sünnetleri 112–123 · 23 Mendupları 124–134 · 24 Mekruhları 135–139 · 25 Farz, sünnet ve nafile namazlar 140–145 · 26 Sehiv secdesi ve namazı bozanlar 146–153 · 27 Rükün telâfisi ve şüphe 154–158 · 28 Cuma 159–162 · 29 Cemaat ve imam 163–171 · 30 Muktedî ve mesbuk 172–181
31 Zekât: para ve mahsul 182–189 · 32 Hayvan zekâtı 190–200 · 33 Havl, vakas, birleştirme 201–206 · 34 Zekâtın yeri ve fıtır 207–210 · 35 Oruç 211–217 · 36 Orucun mekruh, mendup, kazâ ve kefareti 218–228
37 Haccın rükün ve vâcipleri 229–236 · 38 İhramdan sa‘ye 237–255 · 39 Minâ, Arafat, Müzdelife 256–271 · 40 İhram yasakları 272–281 · 41 Umre ve ziyaret 282–290
42 Tevbe ve takvâ 291–294 · 43 Uzuvları korumak 295–299 · 44 Kalbi temizlemek 300–304 · 45 Muhasebe ve makamlar 305–312 · 46 Hâtime 313–317

## Durum: bitti (hoca okuması bekliyor)
Mukaddime ve 46 ünite yazıldı: 317 beyit, 610 dipnot, 55 âyet, 106 hadis, 186 soru. `serh-kur.py mursid` hata 0; `serh.py mursid --fark` fark 0. Tercüme Arapça metinle karşılaştırıldı, Türkçesi baştan okundu; ikisi de yapay zekâ okumasıdır, bir hoca görmedi.

## Bilinmesi gerekenler
- Dipnotların çoğu Meyyâre'dendir (dur). İkinci kaynak (semr, savi) fıkıh ünitelerinin hepsinde değil, yirmi kadar yerde vardır. Desûkî, İbn Cüzey, Nesefî ve Senûsî'nin Mukaddimât şerhi indirildi, fakat bunlara atıf yapılmadı.
- `muhtasar` ve `umm` tarama metnidir. Muhtasarın sayfa numarası bir iki sayfa oynayabilir.
- `data/medreseler/metin/mursid.json` daha önce Meyyâre'nin harekesiz şerh metnini taşıyordu; `serh.py` onun üzerine bu kitabın metnini yazdı. Eski içerik git geçmişindedir. Kayıt sırasında `mursid-1`, `mursid-2` dosyalarının durumuna da bakılmalıdır.
- Kelime listesi (`w:`, ل) kullanıcının kararıyla kaldırıldı (26 Aralık 2026); açıklama isteyen terimler tercümenin içinde parantezle açıklandı. Yayında kitap `medreseler.js` içindeki `KELSIZ` kümesine eklenmelidir.
- Kayıt (`medreseler-veri.js`), PDF ve yayın yapılmadı.

## Ulaşılamayan ve kullanılmayan kaynaklar
- Nüshaların sayfa görüntüleri açılamadı (archive.org'un indirme yolu bu ortamda kapalı); karşılaştırma tarama metinleriyle yapıldı. habous.gov.ma da açılmadı.
- Meyyâre dışında ikinci bir Mürşid şerhi kullanılmadı. Amrâvî'nin el-Mübîn'inden yalnız metin nüshası olarak yararlanıldı.
- Gazzâlî'nin sözleri İhyâ'dan değil, Meyyâre'nin naklinden alındı.

## Hocaya sorulacaklar
1. Beyit 268: Meyyâre baskısının metninde “الصبح”, öbür nüshalarda ve kendi şerhinde “الظهر”. Öğle alındı.
2. Beyit 314: nâzım 314 der, metin 317 beyittir. Muhtasarın nâşiri fazlayı hâtimeye verir.
3. Beyit 215 (`أو أنف ورد`) ve 224 (`لرفض ما بني`): nüsha farkı; seçilen okuyuş uygun mu?
4. Beyit 45: “kader”in cümledeki yeri ve tercümesi.
5. Mukallidin imanı bahsi (ünite 3) ilk sınıf için bu ölçüde kalsın mı?
6. Çalgı hükmü (ünite 43) Meyyâre'nin naklettiği gibi verildi; ayrıca açıklansın mı?
7. Ünite 46: vesile ile dua ve Hidâye'deki “hakkı için” kaydı bir arada uygun mu?
8. Ünite 1'deki “ilim talep etmek” hadisi: sıhhat kaydı yeterli mi?
