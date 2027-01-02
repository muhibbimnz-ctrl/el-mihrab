muhibbimnz-ctrl/el-mihrab deposunda arka arkaya iki kitap hazırla:
1. Katru'n-nedâ ile müellifi İbn Hişâm'ın (ö. 761/1360) kendi şerhi (nahiv).
2. es-Sirâcî (Secâvendî, Hanefî ferâizi).

Birincisi bitince ikincisine kendiliğinden geç. Dallar: `claude/sira-katr`, `claude/sira-siraci`; ikisi de son main'den açılır. Oturumun yalnız başka bir dala izin veriyorsa iki kitabı da o dalda, ayrı kayıtlarla yap. Dal varsa devam notunu oku, kaldığı yerden sürdür. Bu komutu olduğu gibi `tools/medreseler/serh/KOMUT-KATR-SIRACI.md` olarak, ilerlemeyi `DEVAM-KATR.md` ve `DEVAM-SIRACI.md`'de tut.

# A. DURMADAN ÇALIŞ (en mühim madde)
Ben uyuyor olacağım; "devam" diyemem.
- Örnek gösterip bekleme, onay isteme, soru sorma. İki kitap da bitene kadar durma.
- Ara rapor verip mesajı bitirme. Söyleyeceğini devam notuna yaz, işe devam et.
- Mesajın iş bitmeden kapanacaksa önce `send_later` aracıyla kendine 2 dakika sonrasına "kaldığın yerden devam et" mesajı kur. Buna bu komutla izin veriyorum. İş bitince kurulu mesaj kalmasın.
- Karar gereken yerde bu komuta en yakın ve en az değiştiren yolu tut; ne yaptığını "Sabah bakılacaklar" başlığı altında devam notuna yaz.
- Ağ izni isteme; izin kartı beni bekler, iş durur. Aşağıdaki nüshalar açık sunucudan iner. İnmeyen kaynak "ulaşılamadı" diye yazılır, geçilir.
- Yayın (main) yapma. Biten kitap dalda yayına hazır bekler; sabah ben onaylarım. Birinci kitabın onayını beklemeden ikinciye geç.
- Alt çalışan kullanma. Sık kaydet ve push et; ara kayıtlar `[CF-Pages-Skip]` ile başlar.

# B. ÖNCE OKU
`CLAUDE.md`, `SERH-DILI.md`, `KOMUT-RUMUZLU.md`, `KOMUT-VARAKAT.md`, `DEVAM-VARAKAT.md`. Örnek kitap `varakat`tır: sayfa düzeni, metin ile şerhin iki rengi, dipnot, PDF, ünite sonundaki isteğe bağlı Ezber · Alıştır · Sına. Araçlarını yeni adla kopyala, asıllarını değiştirme. Bu komut o dosyalardan ayrılırsa bu komut geçerlidir.

# C. BİRİNCİ KİTAP: KATR VE ŞERHİ

## C1. Elde olan
- `data/medreseler/serh/katr.json`, `metin/katr.json`: 31 ünite, 114 parça. Harekeli metin, tercüme, açıklama, kaideler, 391 i'râb cetveli, sorular. Dipnot yoktur.
- `data/kitap/serhkatr.json`: İbn Hişâm'ın şerhi, 91 başlık, yaklaşık 36.800 kelime. Harekesizdir, noktalaması yoktur, içinde dizgi hataları vardır ("الدل", "جزوه" gibi). Yanındaki Türkçe yalnız özettir, tercüme sayılmaz.
- `tools/medreseler/kaynak/katr-denetim-1.txt`: önceki denetim.

## C2. Yapılacak
Metin ve tercümesi elde olduğu için baştan yazılmaz; düzeltilir, içine şerh konur.
- İş `katr` kitabında yapılır; yeni kitap açılmaz. Medrese listelerindeki "Şerhu Katri'n-nedâ" (`skatr`) satırı silinmez, aynı kitaba açılır. `data/kitap/serhkatr.json` ile onu kullanan eski sayfalara dokunulmaz.
- Ünitelerin sırası ve konusu kalır. Şerhi sığmayacak kadar uzun olan ünite (muzâriyi nasbedenler, mübtedâ-haber, kâne, inne, fâil, na't, atıf gibi) konu sınırından ikiye ayrılabilir.

## C3. Karışıklığın giderilmesi
Bugünkü sayfada metnin altında açıklama, kaide, istisna, ihtilaf ve üst üste beş altı i'râb cetveli duruyor; cetvellerin son sütunu telefonda kesiliyor. Yeni sıra her parçada şudur:
1. Metin (harekeli), altında tercümesi.
2. İbn Hişâm'ın şerhi (harekeli), altında tam tercümesi. Uzun şerh mânâca bütün parçalara ayrılır, her parçanın tercümesi hemen altındadır.
3. Kısa izah, yalnız gereken yerde.
4. Dipnot.
- Bugünkü açıklama ve kaideler tek tek bakılır: şerhin zaten söylediği çıkarılır; şerhte olmayan ve kaynağı bulunan bilgi kısaca izaha yahut dipnota geçer; kaynağı bulunamayan sayfadan alınır, `katr-notlar.txt`'ye yazılır.
- İ'râb cetvelleri silinmez. Okuma akışından çıkar, ünite sonunda "Tam i'râb" başlığı altında kapalı durur, dokununca açılır. Telefonda taşmaz, sütunu kesilmez. İ'râbları yeniden denetlenir.
- Metnin içine neşirden karışan (1) (2) (3) (4) numaraları kaldırılır.
- Sorular ve ezber yeni düzene alınır; şerhe uymayan yahut yanlış olan düzeltilir.

## C4. Şerh
- Tamamı verilir: hiçbir cümle atlanmaz, özetlenmez. Hareke tamdır, noktalama konur.
- Şerhin başında tekrar edilen metin cümlesi ikinci defa yazılmaz; metin parçasının kendisi odur.
- Âyetler mushaftan, sûre ve numarasıyla; kıraat farkı için getirilen âyet İbn Hişâm'ın verdiği kıraatle yazılır, kıraatin sahibi dipnotta gösterilir.
- Şiir şâhidleri vezniyle denetlenir, iki mısra hâlinde yazılır ve tercüme edilir.

## C5. Kitap uzatılmaz
Uzunluk İbn Hişâm'ın şerhinden gelir; biz uzatmayız.
- İzah bir parçada en çok 2–3 cümledir. Şerh açıksa izah yazılmaz.
- Aynı bilgi iki yerde verilmez. Özet en çok 5 maddedir.

## C6. Dipnot (bugün hiç yok, asıl eksik budur)
- Âyet: yeri; yarım anılmışsa tamamı ve meâli. Hadis: kaynağı, numarası, kaynakta yazılı hükmü.
- Şiir: şairi, vezni, şâhid olan kelime ve neye şâhid olduğu (en çok iki cümle). Şairi bilinmiyorsa öyle yazılır.
- Görüş: sahibi, kitabı, cildi, sayfası. "Bazıları", "Kûfeliler" gibi kapalı sözün sahibi kaynaktan bulunur; bulunmazsa söylenir.
- İbn Hişâm'ın Evdahu'l-mesâlik, Şüzûr ve Muğni'l-lebîb'de başka türlü söylediği mühim yer.
- Nüsha farkı, mânâyı değiştiriyorsa. Dipnot kısa olur; lüzumsuz dipnot konmaz.

## C7. Nüsha ve kaynaklar
- Esas neşir: archive.org `sqnws`, Muhammed Muhyiddin Abdülhamîd neşri (`ia801401`). Şerh bu neşrin sayfa resimleriyle karşılaştırılarak kurulur. Muhyiddin'in Sebîlü'l-hüdâ adlı ta'likı siteye konmaz; şâhid bilgisinde adıyla kaynak gösterilebilir.
- Şâmile 6970 (şerh), 11376 (metin).
- Hâşiye ve şerhler: Seccâî hâşiyesi ile Adevî'nin şâhidler şerhi Şifâü's-sadr, `20240928_20240928_2041` (`ia801904`); Fâkihî, Mücîbü'n-nidâ, `lis01716_201307` (`ia800804`).
- Şâmile'de: Evdahu'l-mesâlik 11825; Aynî, el-Makāsıdü'n-nahviyye (şâhidler) 16714; Sîbeveyhi, Muğni'l-lebîb ve Şüzûr oradan aranır.
- Muasır şerhler (Fevzân ve başkaları) kaynak olmaz.

# D. İKİNCİ KİTAP: es-SİRÂCÎ

Anahtar `siraci` (sitede kayıtlı, yenisi açılmaz), raf `fikih`. Bugün yalnız taranmış PDF'i vardır; metni sıfırdan kurulur. Bugünkü PDF'i (archive.org bağlantısı) kaldırılmaz, bizimki yanına eklenir.

## D1. Nüshalar
- Çalışma metni: `20210209_20210209_1349` (`ia800905`), Karaçi, Mektebetü'l-Medîne dizgisi.
- Karşılaştırma: `ShrhSrajiaMh` (`ia800507`), Seyyid Şerîf el-Cürcânî'nin şerhi içindeki metin, Muhyiddin Abdülhamîd neşri, 1363/1944; `20211215_20211215_1857` (`ia800609`), "es-Sirâcî fi'l-mîrâs" adlı ayrı baskı.
- Kapaklara önce bakılır; dediğimiz kitap değilse yazılır. Makineyle okunmuş yazı olduğu gibi alınmaz, sayfa resmine bakılarak düzeltilir.
- Karaçi baskısındaki Kameriyye şerhi muasırdır: metne karıştırılmaz, kaynak olmaz.

## D2. Kaynaklar
1. Cürcânî, eş-Şerîfiyye (`ShrhSrajiaMh`); Leknevî'nin buna hâşiyesi, `hashiya-shareefiya` (`ia800804`).
2. Behiştî'nin Sirâciyye şerhi, `20200913_20200913_1844` (`ia903202`).
3. Mevsılî, el-İhtiyâr (Şâmile 1066); İbn Âbidîn, er-Rahîku'l-mahtûm (1635) ve Reddü'l-muhtâr'ın ferâiz bahsi.
4. Hadisler: İbn Kutluboğa, et-Ta'rîf ve'l-ihbâr (30086) ve hadis kitapları.
Metne hep "es-Sirâcî" denir; kitabın adı ve müellifin yaşadığı tarih kaynaklardan araştırılır, sitedeki tarih kendiliğinden değiştirilmez.

## D3. Düzen
Her parçada: harekeli metin → tam tercüme → izah → mesele cetveli → dipnot. Hiçbir cümle atlanmaz. Kitabın sırası bozulmaz: terekedeki haklar ve vârislerin sırası; mirasın engelleri; farz paylar ve sahipleri; kadınların hâlleri; asabeler; hacb; payların çıktığı sayılar; avl; sayılar arasındaki temâsül, tedâhül, tevâfuk, tebâyün; tashih; terekenin taksimi; tehârüc; red; dedenin kardeşlerle hâli; münâsaha; zevi'l-erhâm ve sınıfları; hünsâ; hamil; mefkūd; mürted; esir; beraber boğulanlar. Bu liste taslaktır, metnin kendi başlıkları esastır. Üniteler uzun olur, konu ortasından kesilmez.

## D4. İzah ve hesap
Bu kitapta izah Katr'dakinden geniştir, çünkü metin çok kısa yazılmıştır. Ölçü: hiç ferâiz okumamış bir talebe yalnız bununla meseleyi çözebilmelidir.
- Önce terim ve kaide, sonra mesele, sonra adım adım çözüm: kim vâris, payı ne, meselenin aslı kaç, avl yahut red var mı, tashih nasıl yapılır, netice nedir.
- Metindeki her mesele cetvelle gösterilir: vâris, pay, asıldan hisse, tashihten sonra hisse. Münâsahada her ölüm ayrı sırada durur. Cetvel telefonda taşmaz.
- Misal önce metindendir; yetmezse Şerîfiyye'den kaynağıyla alınır. Misal uydurulmaz.
- Bütün hesaplar kısa bir betikle de denetlenir: payların toplamı aslı (avlde avlli aslı) tutmalı, tashihte her ferde tam sayı düşmelidir. Tutmayan mesele metinde değiştirilmez; nüshalara bakılır, notlara yazılır.
- İmâm-ı A'zam, Ebû Yûsuf, Muhammed ve sahâbe arasındaki ihtilaf, metnin verdiği kadarıyla sahibine nispet edilir. Dede ile kardeşler meselesi buradandır. Fetvâya esas denilen görüş, ancak kaynağın sözü olarak yazılır.

## D5. Nazik yerler
- "Ferâizi öğrenin… ilmin yarısıdır" hadisi: kaynağı ve hadis kitaplarındaki hükmü açıkça verilir.
- Kölelik, mürted, din farkı, hünsâ bahisleri tam tercüme edilir; yumuşatılmaz, sertleştirilmez, bugüne dönük hüküm çıkarılmaz.
- Kadının payı bahsinde savunma yahut tartışma açılmaz; kaide ve kaynağı verilir.
- Kitap fetva değildir. Mukaddimede "kendi mirasınız için ehline sorunuz" denir; her ünitede tekrar edilmez.

# E. İKİ KİTAPTA ORTAK

- Dil: ağırbaşlı, kısa ve tam cümleli Türkçe. "Sen" hitabı, hikâye, süslü benzetme, slogan yoktur.
- Her terimin tek karşılığı vardır (`katr-terim.txt`, `siraci-terim.txt`). Nahivde sitedeki nahiv kitapları, ferâizde `ihtiyar` (480–521. üniteler) ve `kuduri` (491–500. üniteler) esastır; farklar notlara yazılır.
- Müellifin sözü, şârihin sözü ve el-Mihrâb'ın izahı karışmaz. Yalnız rumuz görünür. En çok iki sakin renk; kutu içinde kutu olmaz.
- Meâl "…" ile; ﴿﴾ yalnız Arapça metinde.
- Alt çubukta yalnız Göster bulunur; Ezber · Alıştır · Sına ünite sonunda isteğe bağlıdır. Sirâcî'nin alıştırma ve soruları metnindeki meselelerden üretilir.
- Kaynak açılıp okunmadan atıf yazılmaz. Bulunamayan "bulunamadı" diye yazılır, yerine başka şey konmaz. İnternetteki hazır tercümelerden metin alınmaz. Tercih yapılmaz, fetva verilmez.
- Mukaddime en son yazılır, kısadır: müellif, kitap, şerhleri, esas alınan neşir, tutulan yol, rumuzlar, okutulduğu yerler (`medreseler-veri.js`'den bakılır). Çalışmayı bir hocanın görmediği belirtilir.
- Öbür kitaplara, öbür sayfalara ve CLAUDE.md'ye dokunulmaz. PR açılmaz.
- Her kayıtta: derleme hatası 0, metin farkı 0, atlanan cümle 0.

# F. HER KİTAP BİTİNCE (atlanmaz)
1. Birinci okuma: Arapça ile tercüme cümle cümle karşılaştırılır.
2. İkinci okuma: yalnız Türkçesi okunur. "Hiç okumamış biri anlar mı?" Anlamazsa izah tamamlanır; uzun gelirse kısaltılır.
3. Hareke, âyet, şiir ve dipnotlar ayrıca, yerinden denetlenir. Katr'da i'râb, Sirâcî'de bütün hesaplar bir daha bakılır.
4. PDF hazırlanır (Katr'da eskisinin yerine), her sayfasına bakılır.
5. 390, 820 ve 1440 genişlikte denenir; `varakat` ile iki eski kitabın bozulmadığı görülür. `kontrol.py` "sorun yok" demelidir.
6. Arama cümleleri (`tools/arama/uret.js`), raf ve sürüm değişiklikleri dalda hazırlanır. Son main dala alınır. Yayın yapılmaz.

Yarım kalan iş bitmiş gösterilmez. Okunmayana "okundu", bakılmayana "bakıldı" denmez.

# G. SABAH RAPORU
İkisi de bitince tek kısa rapor: her kitap için ünite, dipnot ve PDF sayfa sayısı; Katr'da neyin düzeltildiği, neyin çıkarıldığı; mühim nüsha farkları; bulunamayanlar; hocaya sorulacaklar; "Sabah bakılacaklar". Yanına her kitaptan iki telefon görüntüsü ve PDF'leri koy. En sonda yayın için onayımı iste. Yayından sonra her kitap için Varakāt'takine benzer iki tanıtım görseli yapılır.
