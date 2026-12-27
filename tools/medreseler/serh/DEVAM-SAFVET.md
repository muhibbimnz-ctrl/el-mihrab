> **DURDURULDU (kullanıcı kararı, 27 Aralık 2026):** Bu tefsir siteden kaldırıldı. Sürdürülmez, yeniden yayınlanmaz. Kullanıcı Safvetü't-Tefâsîr'in kendisini `KOMUT-TEFSIR.md` düzeninde istiyor.

# Safvet Dirâsesi: Türkçe tefsir (el-Mihrâb Tefsiri)

Dal: `claude/sira-safvet`. **Durum (26 Aralık 2026): Fâtiha, Bakara, Âl-i İmrân ve Amme cüzü YAYINDA** (sw v1176). Sıradaki iş: **Nisâ 29** (`unite/004-029.txt`). Yarım sûre yayınlanmaz.

| Sûreler | Durum |
|---|---|
| 1, 78–114 | yazıldı, dipnotlar sayfada doğrulandı, ikinci okuma yapıldı, yayında |
| 2 (Bakara) | yazıldı (59 öbek, 941 dipnot), iki defa okundu, yayında; PDF `mihrab-2.pdf` 190 sayfa |
| 3 (Âl-i İmrân) | yazıldı (40 öbek), iki defa okundu, yayında; PDF `mihrab-3.pdf` 102 sayfa |
| 4 (Nisâ) | 1–28 yazıldı (`unite/004-001.txt`), ikinci okuma yapılmadı; sırada 29'dan itibaren `004-029.txt` (Nesefî 1/351, Beyzâvî 2/70). Sûre bitmeden YAYIN.txt'ye eklenmez |
| 5'ten itibaren | bekliyor |

Toplam 40 sûre, 1057 âyet, 173 öbek, 2631 dipnot; ilk PDF 185 sayfa (`data/medreseler/pdf/mihrab-1.pdf`). Aynı metin Dünya Medreseleri'nde kitaptır: `medreseler.html#k-mihrab` (53 ünite).

## Nasıl çalışılır (depo kökünden; klasör `tools/medreseler/kaynak/safvet/`)
1. `python3 …/ara.py indir` kaynakları `/home/claude/kay`'a indirir. `ara.py s byz 5/286 3` sayfa okur, `ara.py kes "ibare"` arar, `ara.py h bhr 4474` hadis okur, `ara.py hb bhr "ibare"` hadis arar.
2. Metin `unite/SSS.txt`'ye yazılır (biçim `kur.py` başında). `kur.py` derler; dipnot ibaresini o sayfada arar, dipnotsuz paragrafı, 38 kelimeyi aşan cümleyi, tek tefsire dayanan öbeği ve “sen” hitabını hata sayar.
3. `CHROME=… python3 …/ekran.py [sûre]` telefon, tablet, bilgisayar, gece ve cihaza kaydı dener (yazılmış bütün sûreleri yayında sayar). Görüntüler `/tmp/sfv`.
4. `CHROME=… python3 …/pdf.py mihrab-1 "Fâtiha ve Amme cüzü" 1 78-114` PDF üretir. Yazı tipleri: `/tmp/amiri` (`npm pack @fontsource/amiri`), `/tmp/amiriq` (`@fontsource/amiri-quran`).
5. Terimler: `terimler.txt`.

Çalışma sırası: Beyzâvî ve Nesefî o sûrede baştan sona okunur; ihtilafta Taberî ve İbn Kesîr'e, belâgatta Ebüssuûd ve el-Keşşâf'a, sûreler arası bağda Ebû Hayyân'a (10. cilt), hükümde el-Hidâye'ye, hadiste asıl kitaba bakılır.

## Cüz bitince (yayın)
`YAYIN.txt`'in **sonuna** `2 | mihrab-2 | Bakara` gibi bir satır eklenir → `kur.py` → `mds.py` (kitap üniteleri ve sayılar) → `pdf.py` → son `main` birleştirilir → `sw.js`, `medreseler.js?v=`, `medreseler-veri.js?v=` artırılır (sw.js ve medreseler.html) → `medrese.js`'te Safvet kartının açıklaması → `node tools/arama/uret.js` → README notu → `kontrol.py`, `ekran.py`, `medreseler/dene.py mihrab celaleyn`, `bash tools/yayin.sh` → `main`.

## Kaynaklar (OpenITI; Şâmile nüshaları, basılı cilt/sayfa)
Taberî (Türkî, Hicr) · el-Keşşâf (Dâru'l-kitâbi'l-Arabî) · Râzî (İhyâü't-türâs) · Kurtubî (Dâru'l-kütübi'l-Mısriyye) · Beyzâvî (Mar'aşlî) · Ebüssuûd (İhyâü't-türâs) · İbn Kesîr (Sâmî Selâme, Taybe) · Ebû Hayyân (Dâru'l-fikr) · Nesefî (Büdeyvî) · el-Hidâye (Tallâl Yûsuf).
- Taberî dosyasında sayfa sonu `PageEnd` ile gösterilir; `ara.py` bunu hesaba katar.
- el-Keşşâf 1/12 dosyada yok (Fâtiha 4. âyet); oraya atıf yapılmadı.

## Ulaşılamayanlar
- Quranpedia, Quran.com ve shamela.ws bu ortamdan kapalı. Safvet'in kendi metnine bakılmadı, ondan görüş alınmadı; Dirâset listesindeki tefsirler oradan değil, OpenITI nüshalarından okundu.
- Celâleyn çalışması ve basılı Türkçe tefsirler bu bölümlerde karşılaştırılmadı.

## Açık sorular
- Kâfirûn: “bir yıl sen, bir yıl biz” rivayetinin senet derecesi bulunamadı; Nüzûl'e konmadı, Tefsir'de “nakledildiğine göre” diye geçti.
- Mâûn: âyetin kimin hakkında indiğine dair isimlerin senedi bulunamadı; ihtimal olarak anıldı.
- Felak–Nâs: sûrelerin büyü olayı üzerine indiği rivayeti Buhârî'de yok; İbn Kesîr ayrıntılı anlatımı garip buluyor. Nüzûl'e konmadı.
- Tefsir kitaplarının sûre sonlarındaki “kim bu sûreyi okursa…” rivayetleri alınmadı.
- Metni bir hoca görmedi.
- Bakara 2/282 tek başına A5 sayfadan uzundur; PDF'te meali sonraki sayfaya geçer. Bakara'da belâgat Beyzâvî ve Nesefî'den alındı; Ebüssuûd ve Râzî'ye bakılmadı.
