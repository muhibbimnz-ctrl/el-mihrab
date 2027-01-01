muhibbimnz-ctrl/el-mihrab deposunda Celâleddîn es-Süyûtî'nin Ukūdü'l-cümân fi'l-meânî ve'l-beyân'ını (ö. 911/1505) baştan sona hazırla: harekeli Arapça metin, tam tercüme, izah, dipnot. Belâgat manzumesidir; Hatîb el-Kazvînî'nin Telhîsü'l-Miftâh'ını nazma çeker ve ona ilaveler yapar.

Anahtar `ukudcuman` (sitede kayıtlıdır, yenisi açılmaz), raf `belagat`, dal `claude/sira-ukudcuman`. Bu komutu olduğu gibi `tools/medreseler/serh/KOMUT-UKUDCUMAN.md` olarak, ilerlemeyi `DEVAM-UKUDCUMAN.md`'de tut. Dal varsa devam notunu oku, kaldığı yerden sürdür.

## 1. ÖNCE ÖRNEK, SONRA DUR
Bütün kitabın ünite planını beyit numaralarıyla çıkar. Yalnız şu iki üniteyi tam yaz: nâzımın hutbesi ile fesâhat ve belâgat mukaddimesi. Beyândan teşbihin başını da düzen örneği olarak ekle. Telefon görüntülerini, PDF'ini ve planı bana göster. Ben "devam" deyince kitap bitene kadar durmadan yaz; arada "devam" bekleme.

## 2. ÖNCE OKU
- `CLAUDE.md`, `SERH-DILI.md`, `KOMUT-RUMUZLU.md`, `KOMUT-CEVHERE.md`, `DEVAM-CEVHERE.md`, `DEVAM-MEANI.md`, `KOMUT-FEVZKEBIR.md`, `DEVAM-FEVZKEBIR.md`.
- Örnek kitaplar: manzume düzeni için `cevhere`, belâgat izahı ve terimleri için `meani`, son görünüş için `hallaf`. Araçlarını `ukudcuman-*` adıyla kopyala, asıllarını değiştirme.
- Bu komut o dosyalardan ayrılırsa bu komut geçerlidir.

## 3. TELHÎS İLE BAĞI (en mühim nokta)
Bu kitaptan sonra, ayrı bir komutla, Telhîsü'l-Miftâh (`telhis`) hazırlanacaktır. İş ona göre kurulur:
- Her kitap kendi başına yeter. Yalnız Ukūd'u okuyan konuyu baştan sona anlar; "izahı Telhîs'te" yahut "Muhtasaru'l-Meânî'de" denip geçilmez.
- Her beyit öbeğinde nâzımın Telhîs'le ilişkisi açıkça görülür: neyi aynen aldı, neyi değiştirdi, neyi bıraktı, neyi ekledi. Süyûtî'nin "kultü" (قلت) ile ayırdığı ilaveler ayrıca gösterilir; ilave olup "kultü" denmeyen yer de belirtilir.
- Telhîs'ten yalnız karşılaştırma için gereken ibare alınır. Telhîs'in bütün metni, tercümesi ve kendi ibaresinin tahlili bu kitaba konmaz; o, Telhîs'in işidir.
- Telhîs'in harekeli metni `kaynak/meani-telhis.txt`'dedir; oradan okunur, o dosya değiştirilmez.
- Telhîs'te de kullanılmak üzere üç dosya tutulur:
  1. `kaynak/belagat-terim.txt`: terim, tek Türkçe karşılığı, tarifi. `meani`'deki terimlerle aynı olur; ayrılacaksa bana sorulur.
  2. `kaynak/belagat-sevahid.txt`: her şiir şahidi; söyleyeni, kaynağı, tercümesi, hangi kaideye şahit olduğu.
  3. `kaynak/ukudcuman-telhis.txt`: beyit numarası ile Telhîs'teki ibarenin karşılığı.
- Kaynaktan doğrulanmış bilgi Telhîs'te yeniden kullanılabilir; fakat izah kopyalanmaz, orada Telhîs'in ibaresine göre yeniden yazılır.
- `meani`, `dbelaga` ve öbür kitaplara dokunulmaz.

## 4. NÜSHALAR
Manzume:
- Şâmile 97803: Abdülhamîd Dahhâ tahkiki, Dârü'l-İmâm Müslim, Kahire, 1433/2012. Harekelidir; beyitler 1006'ya kadar numaralıdır; yazma farklarını dipnotta verir.
- archive.org `OukudAljuman`, `ar114rhet24`. Kapaklarına bakılır; naşir, muhakkik ve yıl yazılır.
- Sitedeki mevcut PDF'in hangi baskı olduğuna bakılır.

Nâzımın kendi şerhi (Keşfü'z-zunûn'a göre adı Hallü Ukūdi'l-cümân):
- `sharh-uqud-al-jumman-suyuti-dki`, `charhoqodjoman` (ikinci dosyası), `AAlexandrina-197464` (kenarında Demenhûrî'nin Hilyetü'l-lübb'ü olan eski baskı), `911_20221013` (tahkik çalışması; yalnız bir kısmı olabilir).

Öbür şerhler:
- Abdurrahmân el-Mürşidî: `charh_morsedy_oqood_aljomaan`.
- Muhammed Yahyâ el-Velâtî, Merta'u'l-cinân: `20251031_20251031_0413`.
- el-Cevâhirü's-simân: `al-jawahir-al-theeman-sharh-uqud-al-jumman` (müellifine kapağından bakılır).

Kurallar:
- Bu dosyaların kapaklarına henüz bakılmadı. Önce bakılır; biri dediğimiz kitap değilse söylenir, yerine kendiliğinden başka şey konmaz.
- Beyitte esas, nâzımın kendi şerhinde okuduğudur. Nüshalarla karşılaştırılır; hangi metnin esas alındığı ve sebebi bana söylenir.
- Makineyle okunmuş yazı olduğu gibi alınmaz. Her sayfa kendi resmine bakılarak düzeltilir.
- Beyitler sayılır, hiçbiri eksik kalmaz. Her beyit iki mısra hâlinde, harekesi tam yazılır; vezin (recez) her beyitte kontrol edilir. Vezni bozan okuyuş notlara yazılır, metin kendiliğinden düzeltilmez.
- Baskıda köşeli parantezle konan başlıklar nâzıma nispet edilmez.
- Farklar `ukudcuman-notlar.txt`'ye, mânâyı değiştiren fark dipnota girer.
- Ağ izni gerekirse benden iste; olmazsa PDF'i benden iste.

## 5. ÜNİTELER
- Üniteler uzun olur, kısa tutulmaz. Uzunluğu konu belirler: bir konu bütün kısımları, şahitleri ve izahıyla aynı ünitede işlenir. Konu ortasından kesilmez; kısa konu bağlı olduğu konuyla birleştirilir.
- Uzun ünitenin içi kısa ara başlıklarla ayrılır.
- Sıra bozulmaz: hutbe; mukaddime (fesâhat ve belâgat); meânî (haber ve isnad, müsnedün ileyhin, müsnedin ve fiilin müteallaklarının hâlleri, kasr, inşâ, fasıl ve vasıl, îcâz, ıtnâb ve müsâvât); beyân (teşbih, hakikat ve mecaz, istiare, kinâye); bedî' (mânevî ve lafzî sanatlar); şiir serikatı ve buna bağlı olanlar; ibtidâ, tahallus, intihâ ve hâtime.
- Bedî' sanatları tek tek açıklanır, hiçbiri toplu geçilmez. Yakın sanatlar bir ünitede toplanır, farkları cetvelle gösterilir.
- Her ünitenin Arapça ve Türkçe başlığı vardır; hangi beyitleri içine aldığı yazılır.

## 6. SAYFA DÜZENİ
1. Beyit yahut mânâca bağlı birkaç beyit, harekeli ve numaralı.
2. Hemen altında tam ve düzgün tercüme. Nazım çok kısadır; anlaşılması için gereken mahzuf söz tercümede köşeli parantezle gösterilir.
3. İzah.
4. Dipnot.
- Âyet ayrı renktedir; sûre ve numarası verilir, yarım anılan âyetin tamamı ve meâli dipnotta gösterilir.
- Beytin işaretle geçtiği misal ("kehu'hu'" gibi bir kelimeyle) izahta tam olarak yazılır.

## 7. İZAH
Nazım işaretle yetinir; izah onu açar:
- Beytin çözümü: kapalı kelime, zamirlerin yeri, vezin için yapılan takdim, tehir ve hazif. Yalnız mânâyı anlamaya yarayan kadar.
- Terim: önce lugat, sonra ıstılah mânâsı. Tarifteki her kayıt neyi içeri alır, neyi dışarıda bırakır?
- Kaide: nedir, niçin öyledir, sözde neyi değiştirir?
- Misal: âyet, hadis yahut beyit üzerinde kelime kelime gösterilir. Teşbihin dört rüknü, istiarenin müsteâr minh, müsteâr leh ve câmii, kinâyenin lâzım ve melzûmu, kasrın iki tarafı adıyla yazılır.
- Şiir şahidi: tam beyti, harekesi, tercümesi, söyleyeni, geçtiği kaynak ve şahit yeri.
- Karıştırılan şeyler ayrılır: mecâz-ı mürsel ile istiare, istiare ile teşbih-i belîğ, kinâye ile mecaz, tevriye ile istihdam gibi.
- İhtilaf: Sekkâkî, Kazvînî, Sübkî, Teftâzânî ve nâzımın hocası Kâfiyeci'nin görüşleri sahibiyle verilir. Nâzım Kazvînî'ye itiraz ettiyse itirazı, varsa cevabı yazılır.
Açık yer uzatılmaz.

Kaynak sırası:
1. Nâzımın kendi şerhi, sonra Mürşidî, sonra öbür şerhler.
2. Kazvînî: Telhîs ve el-Îzâh (Şâmile 7380).
3. Sübkî, Arûsü'l-efrâh (11151); Teftâzânî'nin Muhtasar'ı ve Desûkî hâşiyesi (147062); İsâm, el-Atvel (13680); Sekkâkî, Miftâhu'l-ulûm (26581).
4. Cürcânî: Delâilü'l-i'câz ve Esrârü'l-belâga (8187); bedî'de İbn Ebi'l-İsba', Tahrîrü't-Tahbîr (26520).
5. Şiir şahitleri: Abbâsî, Meâhidü't-tansîs (6951), Bağdâdî, Hizânetü'l-edeb ve dîvanlar. Âyetlerde Keşşâf ve İtkān.
Kaynak açılıp okunmadan atıf yazılmaz. Bulunamayan "bulunamadı" diye yazılır, yerine başka şey konmaz. Dâ'vâ hâlinde kalan nispet kesinmiş gibi söylenmez.

## 8. DİPNOT
- Hadis: kaynağı, numarası, kaynakta yazılı hükmü. Görüş: kitabı, cildi, sayfası. Şiir: söyleyeni ve kaynağı; ihtilaflıysa ihtilafı.
- Telhîs'le fark: Telhîs'in ibaresi ve mânâsı.

## 9. NAZİK YERLER
- Allah'ın sıfatlarına dair âyetlerin belâgat misali yapıldığı yerler (istivâ, yed, meknî istiare ve tahyîl gibi): nâzımın ve kaynağın sözü aynen verilir, kime ait olduğu söylenir; ihtilaf varsa iki taraf da sahibiyle yazılır. Tercih yapılmaz.
- Keşşâf'tan gelen îtizâlî söz varsa sahibiyle ve karşı görüşle birlikte gösterilir.
- Övgü, yergi, gazel ve içki beyitleri şahit oldukları kadar, ağırbaşlı tercüme edilir; metinden çıkarılmaz, süslenmez.
- Fetva verilmez, kimse tekfir edilmez.

## 10. OLMAYACAKLAR
- Ezber, temrin, soru, kelime listesi yoktur. Yalnız "Oku" görünür.
- Metinde ya da okunan kaynakta olmayan âyet, hadis ve beyit eklenmez; misal uydurulmaz.
- İnternetteki hazır tercümelerden metin alınmaz.
- Öbür kitaplara ve sitenin öbür sayfalarına dokunulmaz.
- Alt çalışan kullanılmaz. Yalnız yazılan yapılır; açık olmayan yerde sorulur.

## 11. DİL VE GÖRÜNÜŞ
- Ağırbaşlı, temiz, akıcı ve anlaşılır Türkçe. Cümleler kısa ve tamdır. "Sen" hitabı, hikâye, süslü benzetme, slogan yoktur.
- Hiç belâgat okumamış ama ciddi okuyan bir talebe izahı bir okuyuşta anlar.
- Terim tek karşılıkla yazılır, ilk geçtiği yerde açıklanır.
- Yalnız rumuzlar görünür; "Metin", "Tercüme", "Şerh" adları yazılmaz. Kaynak rumuzu bölüm rumuzlarıyla karışmaz; `meani`'deki kaynaklar aynı rumuzu alır.
- Meâl "…" ile yazılır; ﴿﴾ yalnız Arapça metinde kullanılır.
- Ünite sonunda 3–6 maddelik özet bulunur.
- En çok iki sakin renk. Kutu içinde kutu, kalabalık simge olmaz.

## 12. MUKADDİME (en son yazılır)
el-Mihrâb'ın ağzından: Süyûtî'nin hayatı ve belâgatteki yeri; nazmın yazılış tarihi (hâtimede 872 verilir); Miftâh, Telhîs ve Ukūd zinciri; nâzımın Telhîs'e ne kattığı; şerhleri; esas alınan metin; hangi medresede kaçıncı basamakta okunduğu (`medreseler-veri.js`: Mahzara 4, Terîm Ribâtı 8); tutulan yol; rumuzlar. Bilgiler kaynağıyla yazılır. Çalışmayı bir hocanın görmediği belirtilir.

## 13. HER KAYITTA
Derleme hatası 0, metin farkı 0, eksik beyit 0. İş sık sık dala kaydedilir; ara kayıtlar `[CF-Pages-Skip]` ile başlar. `DEVAM-UKUDCUMAN.md` güncellenir.

## 14. KİTAP BİTİNCE (atlanmaz)
1. Birinci okuma: Arapça ile tercüme beyit beyit, nâzımın kendi şerhine bakılarak karşılaştırılır.
2. İkinci okuma: yalnız Türkçesi baştan sona okunur. Her ünite için sorulur: "Yalnız bu kitabı okuyan burayı anlar mı?" Anlamazsa izah tamamlanır.
3. Hareke ve vezin, âyetler ve şiir şahitleri ayrıca okunur. Dipnotlar yerinden tek tek doğrulanır.
4. `ukudcuman-telhis.txt` baştan sona gözden geçirilir: karşılığı yazılmamış beyit ve Ukūd'da karşılığı olmayan Telhîs ibaresi kalmaz; kalan, sebebiyle yazılır.
5. PDF hazırlanır; 25 MB'ı aşarsa fen sınırından ciltlere bölünür. Her sayfasına bakılır.
6. 390, 820 ve 1440 genişlikte denenir; `cevhere` ve `meani`nin bozulmadığı da görülür. `kontrol.py` "sorun yok" demeli.
7. Son main dala alınır, onayım istenir, main'e yayınlanır, canlı sitede kontrol edilir. "Yaptığımız Çalışmalar"da Belâgat rafına eklenir. Yarım kitap yayınlanmaz.

Okunmayana "okundu", bakılmayana "bakıldı" denmez.

## 15. RAPOR
Kısa: beyit, ünite, dipnot ve PDF sayfa sayısı; Süyûtî'nin Telhîs'e kattığı ve ondan ayrıldığı mühim yerler; bulunamayanlar; hocaya sorulacak yerler; benim karar vereceklerim; Telhîs için hazır olanlar. Yayından sonra, et-Teshîl'deki üslupta iki reklam görseli.

## EK (sahibinin sözü, 1 Ocak 2027)
"Dostum şu suyitinin şerhi ile beraber tercüme edeceksin." Sorulunca verilen karar: Süyûtî'nin kendi şerhi baştan sona, harekeli Arapçası ve tam tercümesiyle sayfada bulunur; şimdiki izahlar kısaltılıp kalır (yalnız şerhin açmadığı yerler, Telhîs'le fark, kaynaklar; aynı söz iki defa söylenmez).
