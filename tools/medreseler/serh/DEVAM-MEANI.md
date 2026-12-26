# DEVAM: Muhtasaru'l-meânî (k = meani, dal claude/sira-meani)

**Durum:** 1–13. ünite (mukaddime: fesâhat ve belâgat) yazıldı, derlendi (hata 0), ekranı ve PDF'i görüldü. Metnin 82.200 kelimesinden 4.700'ü işlendi. Sıradaki yer: `(الفن الأول: علم المعاني)` (Desûkî 1/279). Ünitelerin ikinci okuması (yalnız Türkçe) henüz yapılmadı.
**Yayında değil.** Bu dalda `data/medreseler/metin/meani.json` yarım yeni metindir; kitap bitmeden main'e konmaz.

## Kaynakları kurma (her yeni oturumda)
`mkdir -p /home/claude/kay`, sonra OpenITI metadata dosyasından (kitab-metadata-automation, `OpenITI_Github_clone_metadata_light.csv`) url alınıp raw.githubusercontent.com'dan indirilir:
muh1 `Sham19Y0147062BK1` · muh2 `ShamAY0033799` · muh3 `Shia003956` · des `Sham19Y0147062BK2` · telhis `Shamela0042822BK1` (sonuna `.completed`) · idah `JK001001` · arus `Sham19Y0011151` · mea `Shamela0006951` · mif `Shamela0026581` · del `Shamela0012055`.
Desûkî böylece Şâmile'yi sayfa sayfa açmadan okunur: `KAY=… python3 tools/medreseler/kaynak/serh-ara.py "des|s 1/91"`.

## Sıra
1. `des` sayfaları okunur. 2. `meani-telhis.txt`'ye o bölümün harekeli Telhîs'i eklenir (Hindâvî lafzıyla). 3. Beyit, tırnak ve nüsha düzeltmesi `meani-duzelt.txt`'ye (her satır metinde tam bir yerde geçmeli). 4. `python3 tools/medreseler/kaynak/meani-metin.py`. 5. `meani-unite/NN.txt`. 6. `KAY=… python3 tools/medreseler/kaynak/serh-kur.py meani && python3 tools/medreseler/serh.py meani`.

## Biçim (KOMUT-RUMUZLU.md'ye ek)
- Metinde ( ) Telhîs, dışı Teftâzânî; `{sadr ~ acz}` beyit. Tercümede `{…}` Telhîs'in karşılığı; beytin tercümesi ayrı `t:` satırında “… / …”.
- Öbek 35–75 kelime, tercümesi 90 kelimeyi geçmesin (geçerse PDF'te taşar): PDF'te Arapça ile tercüme aynı sayfada durur (`.cift`).
- Tahlil tablosu: Söz | Sanat | Sebep. Mukaddime (`00.txt`) şimdilik yalnız rumuzlar; kitap bitince yazılır, kullanılan her kaynağın rumuzu oraya eklenir.
- Latin harfli okunuş yok; dipnot açıklamasında da Arapça kelime Arap harfiyle.
- `meani-ham.txt`'de 80 kadar `%~%` (satır içi beyit) kaldı; yeri gelince `duzelt` ile beyte çevrilir.
- `kaynak.json` > `basi` 20: en çok 200 ünite.

## Terimler (tek karşılık)
te’kîd = pekiştirme · istiare · mecâz-ı aklî · iktibas · telmih · tıbâk · mürâat-ı nazîr · berâat-i istihlâl · ta‘zîm = yüceltme · mevrid = çıktığı yer · taalluk = karşılığında yapıldığı şey · hazif

## Açık sorular
- `شربنا شرابا` beyitlerinin sahibi bulunamadı: Desûkî “birinin sözü” der; Şâmile'de Ravzu'l-ahyâr (s. 286) da ad vermez. Rapora girer.
- Kapandı: `يوما بحزوى` beyti Ebû Muhammed el-Hâzin'indir (el-Müntahal, s. 218; Şâmile 21105). O sayfa `KAY/mun.txt` olarak kaydedilir (metnin sonuna `PageV01P218`).
