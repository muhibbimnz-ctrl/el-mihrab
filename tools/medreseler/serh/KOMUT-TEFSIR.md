# Nesefî Tefsiri (Medârikü’t-tenzîl): tercüme ve açıklama talimatı

> **Bağlayıcı:** Mukaddimeye "hoca görmedi, hocaya danışın, yapay zekâ ile yapıldı" gibi sözler ve açık sorular yazılmaz; açık yer kendi dipnotunda belirtilir. Kural: `KOMUT-MUKADDIME.md`.

Kullanıcının kararıdır (25 Aralık 2026). Bu kitapta `KOMUT.md`’nin öğretim kalıbı (her öbekte uzun şerh, tablo, özet, temrin, soru) **uygulanmaz**. `SERH-DILI.md` geçerlidir. Bu dosya ikisinden de önce gelir.

## 1. Kitap ve dayanak
- **Metin:** Ebü’l-Berekât en-Nesefî, Medârikü’t-tenzîl ve hakāiku’t-te’vîl. Uygulamadaki `data/medreseler/metin/nesefi-1..5.json` harekesiz ve dizgi hatalıdır; Şâmile 1394 aynı kökten geldiği için hataları ortaktır. Şüpheli ibare el-Keşşâf’la, varsa basılı nüshayla düzeltilir ve `kaynak/nesefi-notlar.txt`’ye yazılır.
- **Açıklamaların dayandığı ana şerh:** Muhammed Abdülhak el-İlâhâbâdî (ö. 1333/1915), **el-İklîl alâ Medâriki’t-tenzîl** (yedi cüz, Hindistan 1336). Medârik’in kendi şerhidir. Dijital metni bulunamadı; archive.org taraması aranır ve sayfa gözle okunur.
- el-İklîl’e ulaşılamazsa bu açıkça söylenir ve ona **hiç atıf yapılmaz**. O zaman dayanak, Nesefî’nin kısalttığı **el-Keşşâf** (Zemahşerî) ile onun hâşiyesi **Fütûhu’l-gayb**’dır (Tîbî). Bunların yetmediği yerde Beyzâvî ve Ebüssuûd’a, hadislerde Zeylaî’nin Keşşâf tahrîcine, kıraatte en-Neşr’e, fıkıhta el-Hidâye’ye bakılır.
- Zemahşerî Mu‘tezilîdir. Nesefî’nin ondan ayrıldığı yerde Nesefî’nin (Ehl-i sünnet) görüşü esas alınır; Mu‘tezile görüşü kitabın görüşü gibi yazılmaz.

## 2. Yazmadan önce
Basılı Türkçe tefsirlerden üçüne, aynı âyetlerin sayfasında bakılır: Kur’an Yolu (Diyanet; âyet, meal, tefsir sırası), Elmalılı Hamdi Yazır, bir de Nesefî’nin basılı Türkçe tercümesi. Yalnız sıra, sadelik ve üslup örnek alınır; cümle kopyalanmaz. Ulaşılamayan esere “bakıldı” denmez.

## 3. Dil
Tefsir dili: ilmî, açıklayıcı, ağırbaşlı, sade ve akıcı Türkçe.
- Üçüncü şahıs ve tam cümle: “Âyet şunu bildirir”, “Bu kelime burada … mânâsındadır”, “Müfessir iki ihtimal zikreder”.
- Tercüme eksiksizdir, fakat Arapça cümle kalıbı Türkçeye taşınmaz. Cümle Türkçe düşünülmüş gibi okunur. Uzun cümle mânâ bozulmadan ikiye ayrılır.
- Terim atılmaz; ilk geçtiği yerde kısaca açıklanır, sonra hep aynı karşılıkla kullanılır.
- Meal, Nesefî’nin o âyete verdiği mânâya uyar; ağırbaşlı ve anlaşılırdır.
- **Yazılmaz:** hikâye dili, süslü ve şiirli dil, şaka, sohbet ağzı, vaaz, slogan, “sen” hitabı, okura soru sormak, gündelik hayattan sahne, ünlem, boş övgü. Kalın yazı yalnız terimdedir.

## 4. Sayfa düzeni
Her âyet (veya birbirine bağlı birkaç kısa âyet) şu sırayla verilir:
1. **Âyet:** mushaf hattıyla, büyük ve ortada, âyet numarasıyla.
2. **Meal:** âyetin hemen altında.
3. **Tefsir:** Nesefî’nin metni kısa parçalar hâlinde. Harekeli Arapça parça, hemen altında onun tercümesi. Metnin tamamı işlenir, atlanmaz. Tefsir edilen âyet kelimesi Arapçada da Türkçede de belli olur.
4. **Açıklama:** yalnız gereken yerde, tercümenin altında, küçük ve ayrı bir bölüm. Bir iki paragrafı geçmez.
5. **Dipnot:** açıklamanın kaynağı, cilt ve sayfasıyla; küçük ve sade.

Kurallar:
- Açıklama **şart değildir**. Tercüme kendiliğinden anlaşılıyorsa hiçbir şey eklenmez. Açıklama şunlar için yazılır: kapalı ibare, terim, i‘râb ve kıraat inceliği, fıkhî hüküm veya ihtilaf, nüzul sebebi, hadisin kaynağı ve derecesi, yanlış anlaşılabilecek söz.
- Her açıklama gözle okunmuş bir sayfaya dayanır. Kafadan açıklama yazılmaz.
- Okuma sayfasında tablo, özet kutusu, soru, temrin, “Dikkat” kutusu, simge ve süs bulunmaz. En çok iki sakin renk kullanılır. Bol boşluk bırakılır; tercüme rahat okunan büyüklüktedir. Dipnotlar okumayı bölmez.
- Uygulamanın “Alıştır” ve “Sına” adımları bu kitapta kapatılır (`KELSIZ` gibi bir liste ile), yalnız “Oku” kalır.
- Telefonda ve A5 PDF’te aynı düzen. Âyet mealinden, Arapça parça tercümesinden ayrılıp başka sayfada kalmaz; başlık sayfa sonunda yalnız kalmaz.
- Ortak dosyalarda (`serh.py`, `medreseler.html/js`, `pdf_serh.py`) yapılan değişiklik yalnız bu kitabı etkiler; sasi, erbain ve bulug ile denenir.

## 5. Cilt cilt ilerleme
Kitap 500 bin kelimedir. Her cilt uygulamada ayrı kitaptır (`nesefi1`, `nesefi2` …) ve rafı `tefsir`dir (`medrese.js` > `CALISMALAR`’da açılacak). Bir ünite 5–12 âyettir, uzun âyetlerde daha azdır; sayfa bir oturuşta okunur.
1. `nesefi1`: müellifin mukaddimesi ve Fâtiha. Sonra Bakara 1–39, 40–103, 104–152 … diye devam edilir; plan `DEVAM-NESEFI.md`’ye yazılır.
2. İlk iş yalnız **Fâtiha 1–2** örneğidir: yazılır, derlenir, telefon ekranı ve PDF sayfası görüntü olarak kullanıcıya gösterilir. Beğenilirse durmadan devam edilir.
3. Her cildin sonunda kitap baştan sona ikinci defa okunur; PDF’in bütün sayfalarına bakılır; PDF kullanıcıya gönderilir ve cilt yayınlanır.

## 6. Hazır olanlar
- `kaynak/nesefi-ham/01–03.txt`: mukaddime, Fâtiha’nın isimleri ve besmele bahsi eski (ağır) düzende yazılmıştı. **Harekeli metin, tercüme ve doğrulanmış dipnotlar** oradan alınır, denetlenir; uzun şerhi, tablosu, sorusu alınmaz.
- `kaynak/nesefi-ara.py`: kaynakları indirir ve arar (`indir`; sonra `"ksf|s 1/5"` ile sayfa okur). `kaynak/nesefi-kur.py`: üniteleri derleyip dipnot ibaresini sayfada doğrular; yeni düzene uyarlanacak.
- Şâmile kitap numaraları: Medârik 1394, el-Keşşâf 23627, Tîbî 20891, Zeylaî 8636, Beğavî 41, Kurtubî 20855.
- Metinde görülen dizgi hataları: «بعسكه»→«بعكسه», «عالم ذو فنون بحرير»→«نحرير», «آلهتم»→«آلهتهم», «اللاعتقاد»→«الاعتقاد», «وليس منه القرآن»→«وليس من القرآن», «لا بدلها»→«لا بد لها».
- İki tespit: el-Keşşâf hamddeki istiğrâkı reddeder (1/10), Nesefî kabul edip bunu fiillerin yaratılması meselesine bağlar. el-Keşşâf gazabı “âsîlerden intikam” diye (1/17), Nesefî “yalanlayanlardan intikam” diye açıklar.
