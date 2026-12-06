# A1 Ünite 14 — Ulaşım (düzensiz şimdiki zaman kökleri: رفتن→رو، آمدن→آ، دیدن→بین، گفتن→گو)
# Çalıştır: python3 tools/farsca/a1_14.py  →  data/farsca-ders/a1-14.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "a1-14",
"giris": {"baslik": "Şehirde Yolculuk", "cumleler": [
 ["من هر روز با اتوبوس به دانشگاه می‌روم.", "Man her ruz bâ otobus be dâneşgâh mi~ravam.", "Her gün otobüsle üniversiteye giderim."],
 ["تو با مترو می‌آیی؟", "To bâ metro mi~âyi?", "Sen metroyla mı geliyorsun?"],
 ["او بلیت را می‌بیند.", "U belit-râ mi~bine.", "O bileti görür."],
 ["ما به فرودگاه می‌رویم.", "Mâ be furudgâh mi~ravim.", "Biz havalimanına gidiyoruz."],
 ["آن‌ها با تاکسی می‌آیند.", "Ânhâ bâ tâksi mi~âyand.", "Onlar taksiyle geliyorlar."],
 ["شما چه می‌گویید؟", "Šomâ če mi~guyid?", "Siz ne diyorsunuz?"]]},
"gramer": {
 "baslik": "Düzensiz Şimdiki Zaman Kökleri",
 "aciklama": "Bazı fiillerin şimdiki zaman kökü düzensizdir ve mastardan tahmin edilemez: <span class='fa'>رفتن → رو</span>، <span class='fa'>آمدن → آ</span>، <span class='fa'>دیدن → بین</span>، <span class='fa'>گفتن → گو</span>. Biçim yine <span class='fa'>می‌</span> + kök + şahıs ekidir: <span class='fa'>می‌روم</span>، <span class='fa'>می‌آیم</span>، <span class='fa'>می‌بینم</span>، <span class='fa'>می‌گویم</span>.<br><br>Ulaşım için en sık kullanılan fiiller <span class='fa'>رفتن</span> ve <span class='fa'>آمدن</span>'dır. Yönü belirtmek için <span class='fa'>به</span> (ara ya da hedef) ya da <span class='fa'>با</span> (araçla) kullanılır.",
 "tablolar": [
  {"baslik": "رفتن: şimdiki zaman", "satirlar": [
   ["Şahıs", "Biçim", "Türkçe"],
   ["من", "می‌روم", "gidiyorum"],
   ["تو", "می‌روی", "gidiyorsun"],
   ["او", "می‌رود", "gidiyor"],
   ["ما", "می‌رویم", "gidiyoruz"],
   ["شما", "می‌روید", "gidiyorsunuz"],
   ["آن‌ها", "می‌روند", "gidiyorlar"]]}
 ],
 "kartlar": [
  ["با اتوبوس می‌روم", "otobüsle giderim", "با اتوبوس می‌روم"],
  ["به فرودگاه می‌رویم", "havalimanına gidiyoruz", "به فرودگاه می‌رویم"],
  ["او می‌آید", "o geliyor", "او می‌آید"],
  ["بلیت را می‌بینم", "bileti görüyorum", "بلیت را می‌بینم"],
  ["چه می‌گویی؟", "ne diyorsun?", "چه می‌گویی؟"],
  ["با تاکسی", "taksiyle", "با تاکسی"]],
 "notlar": [
  "<b>Yön ve araç:</b> <span class='fa'>به</span> hedefi، <span class='fa'>با</span> aracı gösterir: <span class='fa'>به مدرسه با دوچرخه</span> = bisikletle okula.",
  "<b>Olumsuz:</b> Düzensiz fiillerde de <span class='fa'>نمی‌</span> kullanılır: <span class='fa'>نمی‌روم</span>، <span class='fa'>نمی‌بینم</span>."],
 "ornekler": [
  ["من امروز به سر کار می‌روم.", "Man emruz be sar-e kâr mi~ravam.", "Bugün işe gidiyorum."],
  ["تو از کجا می‌آیی؟", "To az kojâ mi~âyi?", "Nereden geliyorsun?"],
  ["ما ماشین را نمی‌بینیم.", "Mâ mâšin-râ nemi~binim.", "Arabayı görmüyoruz."],
  ["شما چه می‌گویید؟", "Šomâ če mi~guyid?", "Siz ne diyorsunuz?"],
  ["او با هواپیما می‌آید.", "U bâ havâpeymâ mi~âyad.", "O uçakla geliyor."],
  ["آن‌ها به ترمینال می‌روند.", "Ânhâ be termināl mi~ravand.", "Onlar terminale gidiyorlar."],
  ["من بنزین نمی‌گیرم.", "Man benzin nemi~giram.", "Ben benzin almıyorum."],
  ["شما از کدام ایستگاه می‌آیید؟", "Šomâ az kodâm-e istgâh mi~âyid?", "Siz hangi duraktan geliyorsunuz?"],
  ["ما هر هفته به سفر می‌رویم.", "Mâ her hafte be safar mi~ravim.", "Biz her hafta gezmeye gideriz."],
  ["او کشتی را می‌بیند.", "U kešti-râ mi~bine.", "O gemiyi görüyor."]]},
 "bosluk": [
  {"s": "من هر روز به مدرسه ___.", "c": ["می‌روم", "می‌رود", "رفته‌ام"], "d": 0, "tr": "Her gün okula giderim."},
  {"s": "تو از کجا ___؟", "c": ["می‌آیی", "می‌آید", "آمده‌ای"], "d": 0, "tr": "Nereden geliyorsun?"},
  {"s": "او بلیت را ___.", "c": ["می‌بیند", "می‌گوید", "می‌آید"], "d": 0, "tr": "O bileti görüyor."},
  {"s": "شما چه ___؟", "c": ["می‌گویید", "می‌بینید", "می‌روید"], "d": 0, "tr": "Siz ne diyorsunuz?"},
  {"s": "ما با تاکسی ___.", "c": ["می‌رویم", "می‌بینیم", "می‌گوییم"], "d": 0, "tr": "Biz taksiyle gidiyoruz."},
  {"s": "آن‌ها با قطار ___.", "c": ["می‌آیند", "می‌گویند", "می‌بینند"], "d": 0, "tr": "Onlar trenle geliyor."}],
 "secim": [
  {"c": ["من می‌روم.", "من می‌رو."], "d": 0, "neden": "Düzensiz kök رو + ـم"},
  {"c": ["او می‌بین.", "او می‌بیند."], "d": 1, "neden": "Kök بین + ـد"},
  {"c": ["ما می‌گوییم.", "ما می‌گو."], "d": 0, "neden": "گو + ـیم"},
  {"c": ["شما می‌آیید.", "شما می‌آی."], "d": 0, "neden": "شما için ـید"},
  {"c": ["آن‌ها نمی‌روند.", "آن‌ها نمی‌روم."], "d": 0, "neden": "آن‌ها için ـند"},
  {"c": ["تو با اتوبوس می‌آیی.", "تو با اتوبوس می‌آید."], "d": 0, "neden": "تو için ـی"}],
 "diyaloglar": [
  {"baslik": "Otobüs mü, Metro mu? (Emre ve Sara)", "durum": "Emre ve Sara üniversiteye nasıl gideceklerini konuşuyor.",
   "kisiler": {"Emre": 0, "Sara": 1}, "satirlar": [
   ["Emre", "سارا، امروز با چه چیزی به دانشگاه می‌روی؟", "Sara, emruz bâ če čizi be dâneşgâh mi~ravi?", "Sara, bugün üniversiteye neyle gidiyorsun?"],
   ["Sara", "با مترو. تو چطور؟", "Bâ metro. To če-tor?", "Metroyla. Sen nasıl?"],
   ["Emre", "من با اتوبوس می‌روم، اما امروز ترافیک است.", "Man bâ otobus mi~ravam, ammâ emruz tarâfik ast.", "Ben otobüsle giderim, ama bugün trafik var."],
   ["Sara", "پس با من بیا. مترو سریع‌تر است.", "Pas bâ man biyâ. Metro sarî‌tar ast.", "O zaman benimle gel. Metro daha hızlı."],
   ["Emre", "ایستگاه مترو کجاست؟", "Istgâh-e metro kojâst?", "Metro durağı nerede?"],
   ["Sara", "نزدیک میدان است. می‌بینی؟", "Nazdik-e meydân ast. Mi~binî?", "Meydanın yakınında. Görüyor musun?"],
   ["Emre", "بله. بلیت را از کجا می‌گیریم؟", "Bale. Belit-râ az kojâ mi~giram?", "Evet. Bileti nereden alıyoruz?"],
   ["Sara", "از دستگاه کنار در. من آن را می‌گیرم.", "Az dastgâh-e kenâr-e dar. Man ân-râ mi~giram.", "Kapının yanındaki makineden. Ben alıyorum."],
   ["Emre", "عالی است. قطار کی می‌آید؟", "Âli ast. Qatâr key mi~âyad?", "Harika. Tren ne zaman geliyor?"],
   ["Sara", "هر ده دقیقه یک قطار می‌آید.", "Har dah daqiqe yek qatâr mi~âyad.", "Her on dakikada bir tren geliyor."],
   ["Emre", "پس زود برویم.", "Pas zud beravim.", "O zaman çabuk gidelim."],
   ["Sara", "باشد. بعد از دانشگاه به فرودگاه هم می‌روی؟", "Bâšad. Ba'd az dâneşgâh be furudgâh ham mi~ravi?", "Olur. Üniversiteden sonra havalimanına da gidiyor musun?"],
   ["Emre", "نه، فردا به فرودگاه می‌روم. امروز نه.", "Na, fardâ be furudgâh mi~ravam. Emruz na.", "Hayır, yarın havalimanına gideceğim. Bugün değil."],
   ["Sara", "پس فردا با تاکسی بروید.", "Pas fardâ bâ tâksi beravid.", "O zaman yarın taksiyle gidin."],
   ["Emre", "حتماً. ممنون!", "Hatmân. Mamnun!", "Mutlaka. Teşekkürler!"]]},
  {"baslik": "Sefer Planı (Meryem ve Ali)", "durum": "Meryem ve Ali uçakla yapılacak bir seyahati planlıyor.",
   "kisiler": {"Meryem": 0, "Ali": 1}, "satirlar": [
   ["Meryem", "علی، هواپیما کی می‌آید؟", "'Ali, havâpeymâ key mi~âyad?", "Ali, uçak ne zaman geliyor?"],
   ["Ali", "ساعت هشت صبح از فرودگاه می‌آید.", "Sâ'at-e hašt sobh az furudgâh mi~âyad.", "Sabah sekizde havalimanından kalkıyor."],
   ["Meryem", "ما باید کی برویم؟", "Mâ bâyad key beravim?", "Biz ne zaman gitmeliyiz?"],
   ["Ali", "ساعت شش از خانه می‌رویم.", "Sâ'at-e šeš az ḫâne mi~ravim.", "Saat altıda evden çıkıyoruz."],
   ["Meryem", "با چه چیزی می‌رویم؟", "Bâ če čizi mi~ravim?", "Neyle gideceğiz?"],
   ["Ali", "با تاکسی. کرایه‌اش بیشتر است، اما زودتر می‌رسیم.", "Bâ tâksi. Kerâye-aš bištar ast, ammâ zudtar mi~resim.", "Taksiyle. Ücreti daha fazla ama daha erken varırız."],
   ["Meryem", "من هم همین را می‌گویم. ترمینال کجاست؟", "Man ham hamin-râ mi~guyam. Termināl kojâst?", "Ben de aynısını diyorum. Terminal nerede?"],
   ["Ali", "نزدیک پل هوایی. می‌بینیش؟", "Nazdik-e pol-e havâi. Mi~bini?", "Üst geçidin yakınında. Görüyor musun?"],
   ["Meryem", "ندیدم، اما نقشه را نگاه می‌کنم.", "Nadidam, ammâ naqše-râ negâh mi~konam.", "Görmedim, ama haritaya bakıyorum."],
   ["Ali", "بنزین تاکسی را هم بررسی کن.", "Benzin-e tâksi-râ ham barresi kon.", "Taksinin benzinine de bak."],
   ["Meryem", "باشد، سفر خوبی خواهد بود!", "Bâšad, safar-e ḫubi ḫâhad bud!", "Tamam, iyi bir yolculuk olacak!"],
   ["Ali", "امیدوارم. بلیت‌ها را گرفتی؟", "Omidvâram. Belit-hâ-râ gereftî?", "Umarım. Biletleri aldın mı?"],
   ["Meryem", "بله، دو بلیت گرفتم.", "Bale, do belit gereftam.", "Evet, iki bilet aldım."],
   ["Ali", "پس فردا صبح ساعت شش آماده باش.", "Pas fardâ sobh sâ'at-e šeš âmâde bâš.", "O zaman yarın sabah altıda hazır ol."],
   ["Meryem", "آماده‌ام. خداحافظ!", "Âmâde-am. Ḫodâḥâfez!", "Hazırım. Hoşça kal!"]]}
 ],
 "esle": [
  ["تو با چه می‌روی؟", "من با دوچرخه می‌روم."],
  ["او کجا می‌رود؟", "او به فرودگاه می‌رود."],
  ["شما از کجا می‌آیید؟", "ما از ترمینال می‌آییم."],
  ["بلیت را می‌بینی؟", "بله، بلیت را می‌بینم."],
  ["آن‌ها چه می‌گویند؟", "آن‌ها می‌گویند که قطار نیامده."],
  ["ماشین داری؟", "نه، با مترو می‌روم."]],
 "okuma": {"baslik": "Ulaşım Haftası", "baslikTr": "Ulaşım Haftası", "paragraflar": [
  ["در شهر ما، هر روز صبح ترافیک زیادی است. بیشتر مردم با اتوبوس یا مترو به سرکار می‌روند. بعضی‌ها هم با ماشین شخصی می‌آیند و در خیابان‌های شلوغ معطل می‌شوند.",
   "Kentimizde her sabah yoğun trafik olur. Çoğu insan işe otobüs ya da metroyla gider. Bazıları da özel arabasıyla gelir ve kalabalık caddelerde beklemek zorunda kalır."],
  ["مریم هر روز با مترو به دانشگاه می‌رود. او می‌گوید: «مترو سریع است و من می‌توانم کتاب بخوانم.» گاهی هم با دوچرخه می‌آید، اما در روزهای بارانی بهتر است که از مترو استفاده کند.",
   "Meryem her gün metroyla üniversiteye gider. Der ki: «Metro hızlı ve kitap okuyabiliyorum.» Bazen bisikletle de gelir, ama yağmurlu günlerde metroyu kullanması daha iyi."],
  ["پدر مریم در شرکتی در مرکز شهر کار می‌کند. او با اتوبوس خط دو می‌آید. می‌گوید: «تنها کاری که در اتوبوس می‌کنم، نگاه کردن به مردم است.» او از مسافران جدید خیلی چیزها یاد گرفته است.",
   "Meryem'in babası şehir merkezindeki bir şirkette çalışır. İki numaralı otobüsle gelir. Der ki: «Otobüste yaptığım tek şey insanlara bakmak.» Yeni yolcularından çok şey öğrenmiş."],
  ["اگر به فرودگاه بروید، بهتر است دو ساعت زودتر برسید. گاهی ترافیک شدید است و هواپیما هم منتظر نمی‌ماند. بلیت را از قبل بگیرید و نقشه‌ی مسیر را ببینید.",
   "Havalimanına gidecekseniz iki saat önceden varmanız iyi olur. Bazen trafik çok yoğun olur ve uçak beklemez. Bileti önceden alın ve yol haritasına bakın."],
  ["وقتی از سفر برمی‌گردیم، همه‌چیز را برای فردا آماده می‌کنیم. گفتن خداحافظ به دوستان سخت است، اما دیدن دوباره‌ی آن‌ها شیرین است. به نظر من، سفر خوب یعنی رفتن و برگشتن با خاطره‌ی خوب.",
   "Seyahatten döndüğümüzde her şeyi yarın için hazırlarız. Arkadaşlara hoşça kal demek zordur, ama onları yeniden görmek tatlıdır. Bana göre iyi yolculuk, güzel bir anıyla gidip dönmektir."]
 ], "sorular": [
  {"s": "شهر در صبح‌ها چه وضعیتی دارد؟", "tr": "Şehir sabahları nasıl bir durumda?", "c": ["ترافیک زیاد", "خیلی خلوت", "بسته"], "d": 0},
  {"s": "مریم به دانشگاه چگونه می‌رود؟", "tr": "Meryem üniversiteye nasıl gider?", "c": ["با مترو", "پیاده", "با تاکسی"], "d": 0},
  {"s": "پدر مریم با کدام اتوبوس می‌آید؟", "tr": "Meryem'in babası hangi otobüsle gelir?", "c": ["خط دو", "خط یازده", "اتوبوس شبانه"], "d": 0},
  {"s": "چرا بهتر است زودتر به فرودگاه برسید؟", "tr": "Neden havalimanına erken varmak daha iyi?", "c": ["ترافیک و هواپیما منتظر نمی‌ماند", "فرودگاه بسته است", "بلیت رایگان است"], "d": 0},
  {"s": "مریم در روزهای بارانی چه می‌کند؟", "tr": "Meryem yağmurlu günlerde ne yapar?", "c": ["از مترو استفاده می‌کند", "پیاده می‌رود", "کار نمی‌کند"], "d": 0}]},
 "kur": [
  {"tr": "Her gün okula giderim.", "parca": ["من", "هر روز", "به مدرسه می‌روم."], "sahte": ["مدرسه‌ها", "هستم."]},
  {"tr": "Nereden geliyorsun?", "parca": ["تو", "از کجا", "می‌آیی؟"], "sahte": ["کجاها", "می‌آیم؟"]},
  {"tr": "O bileti görüyor.", "parca": ["او", "بلیت را", "می‌بیند."], "sahte": ["بلیت‌ها", "می‌بینم."]},
  {"tr": "Onlar taksiyle geliyor.", "parca": ["آن‌ها", "با تاکسی", "می‌آیند."], "sahte": ["تاکسی‌ها", "هستیم."]}],
 "kelimeler": [
  {"k": "اتوبوس", "ok": "otobus", "t": "isim", "tr": "otobüs", "tanim": "وسیله‌ی نقلیه‌ی بزرگ که مسافران زیادی را جابه‌جا می‌کند.", "tanimTr": "Çok sayıda yolcu taşıyan büyük taşıt.", "ornek": "اتوبوس دیر آمد.", "ornekOk": "Otobus dir âmad.", "ornekTr": "Otobüs geç geldi."},
  {"k": "تاکسی", "ok": "tâksi", "t": "isim", "tr": "taksi", "tanim": "ماشینی که با کرایه مسافر را می‌برد.", "tanimTr": "Ücret karşılığı yolcu taşıyan araba.", "ornek": "تاکسی را صدا کن.", "ornekOk": "Tâksi-râ edâ kon.", "ornekTr": "Taksiyi çağır."},
  {"k": "مترو", "ok": "metro", "t": "isim", "tr": "metro", "tanim": "قطاری که زیر زمین حرکت می‌کند.", "tanimTr": "Yeraltında hareket eden tren.", "ornek": "مترو شلوغ است.", "ornekOk": "Metro šolug ast.", "ornekTr": "Metro kalabalık."},
  {"k": "قطار", "ok": "qatâr", "t": "isim", "tr": "tren", "tanim": "وسیله‌ای که روی ریل حرکت می‌کند.", "tanimTr": "Raylar üzerinde hareket eden araç.", "ornek": "قطار حرکت کرد.", "ornekOk": "Qatâr harekat kard.", "ornekTr": "Tren hareket etti."},
  {"k": "ایستگاه", "ok": "istgâh", "t": "isim", "tr": "durak, istasyon", "tanim": "جایی که وسیله‌ی نقلیه می‌ایستد تا مسافر سوار یا پیاده شود.", "tanimTr": "Taşıtın yolcu indirip bindirmek için durduğu yer.", "ornek": "ایستگاه نزدیک است.", "ornekOk": "Istgâh nazdik ast.", "ornekTr": "Durak yakın."},
  {"k": "بلیت", "ok": "belit", "t": "isim", "tr": "bilet", "tanim": "کاغذ یا کارتی که اجازه‌ی سفر می‌دهد.", "tanimTr": "Yolculuk izni veren kâğıt ya da kart.", "ornek": "بلیت را گرفتم.", "ornekOk": "Belit-râ gereftam.", "ornekTr": "Bileti aldım."},
  {"k": "مسافر", "ok": "mosâfer", "t": "isim", "tr": "yolcu", "tanim": "کسی که در حال سفر است.", "tanimTr": "Yolculuk yapan kişi.", "ornek": "مسافر خسته است.", "ornekOk": "Mosâfer ḫaste ast.", "ornekTr": "Yolcu yorgun."},
  {"k": "ماشین", "ok": "mâšin", "t": "isim", "tr": "araba", "tanim": "وسیله‌ای چهار چرخ که با موتور حرکت می‌کند.", "tanimTr": "Motorla hareket eden dört tekerlekli araç.", "ornek": "ماشین من قرمز است.", "ornekOk": "Mâšin-e man qermez ast.", "ornekTr": "Arabam kırmızı."},
  {"k": "فرودگاه", "ok": "furudgâh", "t": "isim", "tr": "havalimanı", "tanim": "جایی که هواپیما می‌نشیند و برمی‌خیزد.", "tanimTr": "Uçakların kalktığı ve indiği yer.", "ornek": "فرودگاه بزرگ است.", "ornekOk": "Furudgâh bozorg ast.", "ornekTr": "Havalimanı büyük."},
  {"k": "هواپیما", "ok": "havâpeymâ", "t": "isim", "tr": "uçak", "tanim": "وسیله‌ای که در آسمان پرواز می‌کند.", "tanimTr": "Gökyüzünde uçan araç.", "ornek": "هواپیما بلند شد.", "ornekOk": "Havâpeymâ boland šod.", "ornekTr": "Uçak kalktı."},
  {"k": "بنزین", "ok": "benzin", "t": "isim", "tr": "benzin", "tanim": "سوختی که ماشین را به حرکت درمی‌آورد.", "tanimTr": "Arabayı çalıştıran yakıt.", "ornek": "بنزین تمام شد.", "ornekOk": "Benzin tamâm šod.", "ornekTr": "Benzin bitti."},
  {"k": "سوار", "ok": "savâr", "t": "sıfat", "tr": "binmiş", "tanim": "کسی که داخل وسیله‌ی نقلیه است.", "tanimTr": "Bir taşıtın içinde olan kişi.", "ornek": "سوار اتوبوس شدم.", "ornekOk": "Savâr-e otobus šodam.", "ornekTr": "Otobüse bindim."},
  {"k": "پیاده", "ok": "piyâde", "t": "sıfat", "tr": "yaya, yürüyerek", "tanim": "بدون وسیله‌ی نقلیه راه رفتن.", "tanimTr": "Araç kullanmadan yürümek.", "ornek": "پیاده می‌روم.", "ornekOk": "Piyâde mi~ravam.", "ornekTr": "Yürüyerek giderim."},
  {"k": "ترمینال", "ok": "termināl", "t": "isim", "tr": "terminal", "tanim": "جایی بزرگ که مسافران سوار یا پیاده می‌شوند.", "tanimTr": "Yolcuların bindiği ve indiği büyük yer.", "ornek": "ترمینال خیلی شلوغ است.", "ornekOk": "Termināl ḫeyli šolug ast.", "ornekTr": "Terminal çok kalabalık."},
  {"k": "کشتی", "ok": "kešti", "t": "isim", "tr": "gemi", "tanim": "وسیله‌ای بزرگ که روی آب حرکت می‌کند.", "tanimTr": "Suda hareket eden büyük araç.", "ornek": "کشتی از بندر رفت.", "ornekOk": "Kešti az bandar raft.", "ornekTr": "Gemi limandan ayrıldı."},
  {"k": "سفر", "ok": "safar", "t": "isim", "tr": "yolculuk, seyahat", "tanim": "رفتن از یک جا به جای دیگر.", "tanimTr": "Bir yerden başka bir yere gitme.", "ornek": "سفر خوبی بود.", "ornekOk": "Safar-e ḫubi bud.", "ornekTr": "İyi bir yolculuktu."},
  {"k": "رفتن", "ok": "raftan", "t": "fiil", "tr": "gitmek", "tanim": "از جایی به جای دیگر رفتن.", "tanimTr": "Bir yerden başka bir yere gitmek.", "ornek": "من می‌روم.", "ornekOk": "Man mi~ravam.", "ornekTr": "Ben gidiyorum."},
  {"k": "آمدن", "ok": "âmadan", "t": "fiil", "tr": "gelmek", "tanim": "به جایی نزدیک شدن.", "tanimTr": "Bir yere yaklaşmak.", "ornek": "او می‌آید.", "ornekOk": "U mi~âyad.", "ornekTr": "O geliyor."},
  {"k": "دیدن", "ok": "didan", "t": "fiil", "tr": "görmek", "tanim": "با چشم چیزی را گرفتن.", "tanimTr": "Gözle bir şeyi algılamak.", "ornek": "تو را دیدم.", "ornekOk": "To-râ didam.", "ornekTr": "Seni gördüm."},
  {"k": "گفتن", "ok": "goftan", "t": "fiil", "tr": "söylemek", "tanim": "با کلام چیزی را بیان کردن.", "tanimTr": "Sözle bir şeyi ifade etmek.", "ornek": "چه گفتی؟", "ornekOk": "Če goftî?", "ornekTr": "Ne dedin?"}
 ],
 "hikaye": {"baslik": "Yolculuk Günü", "baslikTr": "Yolculuk Günü", "paragraflar": [
  ["امروز صبح زود از خانه بیرون رفتم تا به ایستگاه اتوبوس برسم. ترافیک خیابان شلوغ بود و من نگران بودم که دیر برسم. وقتی اتوبوس آمد، سوار شدم و کنار پنجره نشستم.",
   "Bugün sabah erkenden evden çıktım ve otobüs durağına yetişmek istedim. Cadde trafikten çok kalabalıktı ve geç kalmaktan endişelendim. Otobüs gelince bindim ve pencere kenarına oturdum."],
  ["مسافرها آرام صحبت می‌کردند. یک زن با کیف بزرگ روبه‌روی من نشسته بود و یک کودک کوچک کنارش بود. او به من گفت: «بلیت شما را دیدم، پس شما هم به فرودگاه می‌روید؟» گفتم: «نه، به ترمینال می‌روم.»",
   "Yolcular sessizce konuşuyordu. Karşımda büyük çantalı bir kadın oturuyordu ve yanında küçük bir çocuk vardı. Bana dedi ki: «Biletinizi gördüm, siz de havalimanına mı gidiyorsunuz?» Dedim ki: «Hayır, terminale gidiyorum.»"],
  ["در ایستگاه بعدی، من پیاده شدم و تصمیم گرفتم بقیه‌ی راه را پیاده بروم. هوا خنک بود و آفتاب آرام می‌تابید و خیابان‌ها پر از درخت بود. از کنار یک کتابفروشی کوچک گذشتم و یک کتاب قدیمی دیدم.",
   "Bir sonraki durakta indim ve kalan yolu yürümeye karar verdim. Hava serindi, güneş yumuşakça parlıyordu ve caddeler ağaçlarla doluydu. Küçük bir kitapçının önünden geçtim ve eski bir kitap gördüm."],
  ["وقتی به ترمینال رسیدم، یک تاکسی منتظر بود. راننده گفت: «کجا می‌روی؟» و با حوصله مسیر را توضیح داد که کدام خیابان‌ها بسته‌اند. گفتم: «به فرودگاه. بنزین کافی داری؟» او خندید و گفت: «بله، نگران نباش.» در راه، قطاری را دیدم که از کنار پل رد می‌شد.",
   "Terminale vardığımda bir taksi bekliyordu. Şoför sordu: «Nereye gidiyorsun?» Sabırla hangi caddelerin kapalı olduğunu da anlattı. Dedim ki: «Havalimanına. Yeterli benzinin var mı?» Güldü ve dedi ki: «Evet, endişelenme.» Yolda, köprünün altından geçen bir tren gördüm."],
  ["در فرودگاه، هواپیما آماده‌ی پرواز بود. گفتن خداحافظ به خانواده سخت بود، اما دیدن دوباره‌ی آن‌ها در شهر زیبای مقصد، شیرین است. وقتی هواپیما بلند شد، به شهر کوچک خود فکر کردم.",
   "Havalimanında uçak kalkışa hazırdı. Ailemize hoşça kal demek zordu, ama varış şehrinde onları yeniden görmek tatlı olacak. Uçak havalanınca küçük şehrimi düşündüm."],
  ["یک روز دیگر با مترو به مرکز شهر رفتم. مترو پر از مسافر بود و همه با گوشی‌هایشان مشغول بودند. کنار من یک مرد جوان ایستاده بود که می‌گفت: «من هر روز با ماشین به سرکار می‌روم، اما امروز ترافیک خیلی سنگین است، پس مترو بهتر است.» من فکر کردم شاید او هم مثل من دوست دارد کمی آرام باشد. بعد از ایستگاه پنجم، به یاد کشتی بندر افتادم و آرزو کردم یک روز با آن‌ها سفر کنم، یا دست‌کم کشتی را از نزدیک ببینم. آمدن و رفتن این روزها برایم عادی شده است، اما هر بار هیجانی تازه دارد.",
   "Bir gün daha metroyla şehir merkezine gittim. Metro yolcularla doluydu ve herkes telefonlarıyla meşguldü. Yanımda duran genç bir adam şöyle diyordu: «Ben her gün arabayla işe giderim, ama bugün trafik çok yoğun, o yüzden metro daha iyi.» Onun da benim gibi biraz sakin olmak istediğini düşündüm. Beşinci duraktan sonra liman gemilerini hatırladım ve bir gün onlarla yolculuk yapmayı, en azından gemiyi yakından görmeyi diledim. Gidip gelmek bu günlerde bana olağan geliyor, ama her seferinde yeni bir heyecanı var."],
  ["این سفر یادم نمی‌رود و امیدوارم سفرهای بعدی‌ام هم به همین اندازه دلنشین باشند و در راه با آدم‌های مهربان روبه‌رو شوم. مسافرها، اتوبوس، کتاب و آن قطار کوچک، همه بخشی از یک روز خوب شدند. بعضی سفرها طولانی نیستند، اما خاطره‌شان همیشه با آدم می‌ماند.",
   "Bu yolculuğu unutmayacağım. Umarım sonraki yolculuklarım da bu kadar hoş olur, ve yolda her zamanki gibi gülümseyen insanlarla karşılaşırım. Yolcular, otobüs, kitap ve o küçük tren, hepsi güzel bir günün parçası oldu. Bazı yolculuklar uzun değildir, ama anıları insanla hep kalır."]
 ], "sorular": [
  {"s": "راوی صبح کجا سوار شد؟", "tr": "Anlatıcı sabah nereye bindi?", "c": ["اتوبوس", "قطار", "هواپیما"], "d": 0},
  {"s": "راوی در کدام ایستگاه پیاده شد؟", "tr": "Anlatıcı hangi durakta indi?", "c": ["ایستگاه بعدی", "ایستگاه اول", "ترمینال"], "d": 0},
  {"s": "راوی بقیه‌ی راه را چگونه رفت؟", "tr": "Anlatıcı kalan yolu nasıl gitti?", "c": ["پیاده", "با تاکسی", "با مترو"], "d": 0},
  {"s": "راننده‌ی تاکسی درباره‌ی بنزین چه گفت؟", "tr": "Taksi şoförü benzin hakkında ne dedi?", "c": ["نگران نباش", "بنزین تمام شده", "باید پر کنیم"], "d": 0},
  {"s": "راوی در فرودگاه به چه فکر کرد؟", "tr": "Anlatıcı havalimanında neyi düşündü?", "c": ["شهر کوچک خود", "کار جدیدش", "بلیت گمشده"], "d": 0},
  {"s": "به نظر راوی بعضی سفرها چگونه‌اند؟", "tr": "Anlatıcıya göre bazı yolculuklar nasıldır?", "c": ["طولانی نیستند اما خاطره‌شان می‌ماند", "همیشه خسته‌کننده‌اند", "بدون خاطره‌اند"], "d": 0}],
  "ozet": {"tr": "Anlatıcı otobüs, yürüyüş ve taksiyle havalimanına gidişini ve yolda yaşadıklarını anlatıyor.", "parca": ["امروز صبح", "زود از خانه بیرون رفتم", "تا به ایستگاه اتوبوس برسم."], "sahte": ["ایستگاه‌ها", "هستیم."]}}
}

if __name__ == "__main__":
    yaz(U)
