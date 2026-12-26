# Safvet Dirâsesi: Türkçe tefsir (el-Mihrâb Tefsiri)

Dal: `claude/sira-safvet`. **Durum (26 Aralık 2026): YAYINDA DEĞİL.** Fâtiha ile Amme cüzünden 12 sûre yazıldı; cüz bitmeden yayınlanmaz.

| Sûreler | Durum |
|---|---|
| 1 | yazıldı, dipnotlar sayfada doğrulandı, ikinci okuma yapıldı |
| 78, 79, 105–114 | yazıldı, dipnotlar sayfada doğrulandı, ikinci okuma yapıldı |
| **80–104** | **sıradaki iş** (80'den başla) |
| 2'den itibaren | Amme cüzü yayınlandıktan sonra |

13 sûre, 141 âyet, 26 öbek, 420 dipnot. Taslak PDF 67 sayfa.

## Nasıl çalışılır (depo kökünden; klasör `tools/medreseler/kaynak/safvet/`)
1. `python3 …/ara.py indir` kaynakları `/home/claude/kay`'a indirir. `ara.py s byz 5/286 3` sayfa okur, `ara.py kes "ibare"` arar, `ara.py h bhr 4474` hadis okur, `ara.py hb bhr "ibare"` hadis arar.
2. Metin `unite/SSS.txt`'ye yazılır (biçim `kur.py` başında). `kur.py` derler; dipnot ibaresini o sayfada arar, dipnotsuz paragrafı, 38 kelimeyi aşan cümleyi, tek tefsire dayanan öbeği ve “sen” hitabını hata sayar.
3. `CHROME=… python3 …/ekran.py [sûre]` telefon, tablet, bilgisayar, gece ve cihaza kaydı dener (yazılmış bütün sûreleri yayında sayar). Görüntüler `/tmp/sfv`.
4. `CHROME=… python3 …/pdf.py safvet-tr-1 "Fâtiha ve Amme cüzü" 1 78-114` PDF üretir. Yazı tipleri: `/tmp/amiri` (`npm pack @fontsource/amiri`), `/tmp/amiriq` (`@fontsource/amiri-quran`).
5. Terimler: `terimler.txt`.

Çalışma sırası: Beyzâvî ve Nesefî o sûrede baştan sona okunur; ihtilafta Taberî ve İbn Kesîr'e, belâgatta Ebüssuûd ve el-Keşşâf'a, sûreler arası bağda Ebû Hayyân'a (10. cilt), hükümde el-Hidâye'ye, hadiste asıl kitaba bakılır.

## Cüz bitince (yayın)
`YAYIN.txt` satırının başındaki `;` kaldırılır → `kur.py` → `pdf.py` → son `main` birleştirilir → `sw.js` sürümü artırılır → `medrese.js`'teki Safvet kartının açıklamasına Türkçe tefsir eklenir → README notu → `kontrol.py`, `ekran.py`, `bash tools/yayin.sh`, `medreseler/dene.py` → `main`. Liste boşken sayfada hiçbir şey değişmez.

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
