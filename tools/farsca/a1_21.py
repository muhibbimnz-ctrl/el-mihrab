# A1 Ünite 21 — Dün Ne Yaptın? (گذشته‌ی ساده: رفتم، دیدم، خوردم)
# Çalıştır: python3 tools/farsca/a1_21.py  →  data/farsca-ders/a1-21.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "a1-21",
"giris": {"baslik": "Dün Ne Yaptın?", "cumleler": [
 ["دیروز به بازار رفتم.", "Diruz be bâzâr raftam.", "Dün çarşıya gittim."],
 ["من کتاب خواندم و نامه نوشتم.", "Man ketâb ḫândam va nâme nevištam.", "Ben kitap okudum ve mektup yazdım."],
 ["تو دیروز کجا رفتی؟", "To diruz kojâ raftî?", "Sen dün nereye gittin?"],
 ["او صبح زود از خواب بیدار شد.", "U sobḩ-e zud az ḫâb bidâr šod.", "O sabah erken uyandı."],
 ["ما به پارک دویدیم.", "Mâ be pârk davidim.", "Parka koştuk."],
 ["شب زود خوابیدم.", "Šab zud ḫâbidam.", "Gece erken uyudum."]]},
"gramer": {
 "baslik": "Basit geçmiş zaman (گذشتهٔ ساده)",
 "aciklama": "Geçmiş zaman, fiilin <b>geçmiş kökü</b> ile kurulur ve sonuna şahıs ekleri gelir. Örnek <span class='fa'>رفتن</span> fiilinde kök <span class='fa'>رفت</span> olur: <span class='fa'>رفتم</span> = gittim، <span class='fa'>رفتی</span> = gittin، <span class='fa'>رفت</span> = gitti، <span class='fa'>رفتیم</span> = gittik، <span class='fa'>رفتید</span> = gittiniz، <span class='fa'>رفتند</span> = gittiler.<br><br>Olumsuzluk için fiilin başına <span class='fa'>ن</span> eklenir: <span class='fa'>نرفتم</span> = gitmedim. Soru için <span class='fa'>کی، کجا، چه</span> gibi soru kelimeleri başa gelir: <span class='fa'>دیروز کجا رفتی؟</span><br><br><b>Düzensiz kökler:</b> <span class='fa'>گفتن</span> → <span class='fa'>گفتم</span>، <span class='fa'>دیدن</span> → <span class='fa'>دیدم</span>، <span class='fa'>آمدن</span> → <span class='fa'>آمدم</span>.",
 "tablolar": [
  {"baslik": "رفتن ve خوردن — geçmiş zaman", "satirlar": [
   ["Şahıs", "رفتن", "خوردن"],
   ["من", "رفتم", "خوردم"],
   ["تو", "رفتی", "خوردی"],
   ["او", "رفت", "خورد"],
   ["ما", "رفتیم", "خوردیم"],
   ["شما", "رفتید", "خوردید"],
   ["آن‌ها", "رفتند", "خوردند"]]}
 ],
 "kartlar": [
  ["دیروز رفتم", "dün gittim", "دیروز رفتم"],
  ["کتاب خواندم", "kitap okudum", "کتاب خواندم"],
  ["نامه نوشتم", "mektup yazdım", "نامه نوشتم"],
  ["نرفتم", "gitmedim", "نرفتم"],
  ["دیشب خوابیدم", "dün gece uyudum", "دیشب خوابیدم"],
  ["کجا رفتی؟", "nereye gittin?", "کجا رفتی؟"]],
 "notlar": [
  "<b>Olumsuzluk:</b> <span class='fa'>ن</span> eki fiilin başına gelir: <span class='fa'>خوردم</span> → <span class='fa'>نخوردم</span>.",
  "<b>Zaman ifadeleri:</b> <span class='fa'>دیروز</span> = dün، <span class='fa'>دیشب</span> = dün gece، <span class='fa'>پریروز</span> = evvelki gün."],
 "ornekler": [
  ["دیروز به دانشگاه رفتم.", "Diruz be dânešgâh raftam.", "Dün üniversiteye gittim."],
  ["امروز صبح نان خوردم.", "Emruz sobḩ nân ḫordam.", "Bu sabah ekmek yedim."],
  ["دیشب فیلم دیدی؟", "Dišab film didi?", "Dün gece film izledin mi?"],
  ["من دیروز کتاب نخواندم.", "Man diruz ketâb naḫândam.", "Ben dün kitap okumadım."],
  ["او نامه را نوشت.", "U nâme-râ nevešt.", "O mektubu yazdı."],
  ["ما به خانه‌ی دوستمان رفتیم.", "Mâ be ḫâne-ye dustemân raftim.", "Arkadaşımızın evine gittik."],
  ["پریروز کجا بودید؟", "Pariruz kojâ budid?", "Evvelki gün neredeydiniz?"],
  ["چای نخوردم، اما شیر خوردم.", "Čây naḫordam, ammâ šir ḫordam.", "Çay içmedim, ama süt içtim."],
  ["آن‌ها دیروز آمدند.", "Ân-hâ diruz âmadand.", "Onlar dün geldi."],
  ["من دیشب زود خوابیدم.", "Man dišab zud ḫâbidam.", "Ben dün gece erken uyudum."]]},
 "bosluk": [
  {"s": "دیروز به بازار ___.", "c": ["رفتم", "می‌روم", "رفتن"], "d": 0, "tr": "Dün çarşıya gittim."},
  {"s": "من کتاب ___.", "c": ["خواندم", "خواندن", "خوانده‌ام"], "d": 0, "tr": "Kitap okudum."},
  {"s": "تو دیروز کجا ___؟", "c": ["رفتی", "می‌روی", "رفتیم"], "d": 0, "tr": "Dün nereye gittin?"},
  {"s": "او صبح زود از خواب ___.", "c": ["بیدار شد", "بیدار می‌شود", "بیدار شدن"], "d": 0, "tr": "O sabah erken uyandı."},
  {"s": "من دیروز نامه ___.", "c": ["نوشتم", "نوشتن", "نوشته‌ام"], "d": 0, "tr": "Dün mektup yazdım."},
  {"s": "ما به پارک ___.", "c": ["دویدیم", "دویدن", "دویدند"], "d": 0, "tr": "Parka koştuk."}],
 "secim": [
  {"c": ["دیروز رفتم.", "دیروز می‌روم."], "d": 0, "neden": "Geçmiş zaman için geçmiş kök"},
  {"c": ["من نخوردم.", "من نخوردی."], "d": 0, "neden": "Birinci tekil: -م"},
  {"c": ["او دیدم.", "او دید."], "d": 1, "neden": "Üçüncü tekil için geçmiş kök"},
  {"c": ["دیشب خوابیدی؟", "دیشب خوابیدیم؟"], "d": 0, "neden": "İkinci tekil soru: -ی"},
  {"c": ["ما نرفتیم.", "ما نرفتم."], "d": 0, "neden": "Birinci çoğul: -یم"},
  {"c": ["آن‌ها آمدند.", "آن‌ها آمد."], "d": 0, "neden": "Üçüncü çoğul: -ند"}],
 "diyaloglar": [
  {"baslik": "Dün Ne Yaptın? (Sara ve Ali)", "durum": "Sara ile Ali dün ne yaptıklarını anlatıyorlar.",
   "kisiler": {"Sara": 0, "Ali": 1}, "satirlar": [
   ["Sara", "سلام علی. دیروز کجا رفتی؟", "Salâm Ali. Diruz kojâ raftî?", "Merhaba Ali. Dün nereye gittin?"],
   ["Ali", "سلام. دیروز به بازار رفتم و کمی میوه خریدم.", "Salâm. Diruz be bâzâr raftam va kami mive ḫaridam.", "Merhaba. Dün çarşıya gittim ve biraz meyve aldım."],
   ["Sara", "چه میوه‌ای خریدی؟", "Če mive-i ḫaridi?", "Ne meyvesi aldın?"],
   ["Ali", "سیب و موز. تو چه کار کردی؟", "Sib va mowz. To če kâr kardi?", "Elma ve muz. Sen ne yaptın?"],
   ["Sara", "من کتاب خواندم و نامه نوشتم.", "Man ketâb ḫândam va nâme nevištam.", "Ben kitap okudum ve mektup yazdım."],
   ["Ali", "به چه کسی نامه نوشتی؟", "Be če kasi nâme nevištî?", "Kime mektup yazdın?"],
   ["Sara", "به مادربزرگم. او در شهر دیگری است.", "Be mâdarbozorgam. U dar šahr-e digari ast.", "Büyükanneme. O başka bir şehirde."],
   ["Ali", "خوب است. آیا او جواب داد؟", "Ḫub ast. Âyâ u javâb dâd?", "Güzel. Cevap verdi mi?"],
   ["Sara", "بله، امروز صبح یک نامه‌ی طولانی فرستاد.", "Bale, emruz sobḩ yek nâme-ye tulâni ferestâd.", "Evet, bu sabah uzun bir mektup gönderdi."],
   ["Ali", "عالی! دیشب هم چه کار کردی؟", "Âli! Dišab ham če kâr kardi?", "Harika! Dün gece de ne yaptın?"],
   ["Sara", "زود خوابیدم. خیلی خسته بودم.", "Zud ḫâbidam. Ḫeyli ḫaste budam.", "Erken uyudum. Çok yorgundum."],
   ["Ali", "من هم دیشب فیلم دیدم.", "Man ham dišab film didam.", "Ben de dün gece film izledim."],
   ["Sara", "کدام فیلم را دیدی؟", "Kodâm film-râ didi?", "Hangi filmi izledin?"],
   ["Ali", "یک فیلم کمدی. خیلی خندیدم.", "Yek film-e komedi. Ḫeyli ḫandidam.", "Bir komedi filmi. Çok güldüm."],
   ["Sara", "پس فردا با هم برویم سینما؟", "Pas-fardâ bâ ham beravim sinemâ?", "Öbür gün birlikte sinemaya gidelim mi?"],
   ["Ali", "باشد. بیا برویم!", "Bâšad. Biyâ beravim!", "Tamam. Haydi gidelim!"]]},
  {"baslik": "Anneyle Konuşma (Anne ve Kız)", "durum": "Anne, kızına dün okulda ne yaptığını soruyor.",
   "kisiler": {"Anne": 0, "Kız": 1}, "satirlar": [
   ["Anne", "دخترم، دیروز در مدرسه چه کار کردی؟", "Doḫtaram, diruz dar madrese če kâr kardi?", "Kızım, dün okulda ne yaptın?"],
   ["Kız", "در کلاس نقاشی کردیم و یک گل کشیدم.", "Dar kelâs naqqâši kardim va yek gol keşidam.", "Resim sınıfında resim yaptık ve bir çiçek çizdim."],
   ["Anne", "عالی بود. چه رنگی استفاده کردی؟", "Âli bud. Če rangi estefâde kardi?", "Harikaydı. Ne renk kullandın?"],
   ["Kız", "آبی و زرد. معلمم خیلی تعریف کرد.", "Âbi va zard. Mo'allemam ḫeyli ta'rif kard.", "Mavi ve sarı. Öğretmenim çok övdü."],
   ["Anne", "عزیزم، ناهار چه خوردی؟", "Azizam, nâhâr če ḫordi?", "Canım, öğle yemeğinde ne yedin?"],
   ["Kız", "برنج و خورش. سالاد هم خوردم.", "Berenj va ḫoreš. Sâlâd ham ḫordam.", "Pilav ve yemek. Salata da yedim."],
   ["Anne", "بعد از مدرسه کجا رفتی؟", "Bad az madrese kojâ raftî?", "Okuldan sonra nereye gittin?"],
   ["Kız", "به خانه‌ی خاله‌ام رفتم.", "Be ḫâne-ye ḫâle-am raftam.", "Teyzemin evine gittim."],
   ["Anne", "خاله‌ات چه کار کرد؟", "Ḫâle-at če kâr kard?", "Teyzen ne yaptı?"],
   ["Kız", "با هم کیک پختیم و بازی کردیم.", "Bâ ham keyk pajtim va bâzi kardim.", "Birlikte kek yaptık ve oyun oynadık."],
   ["Anne", "کیک را دوست داشتی؟", "Keyk-râ dust dâštî?", "Keki sevdin mi?"],
   ["Kız", "بله! خیلی خوشمزه بود.", "Bale! Ḫeyli ḫoš-mazze bud.", "Evet! Çok lezzetliydi."],
   ["Anne", "پس امشب هم یک کیک می‌پزیم.", "Pas emšab ham yek keyk mi~pazim.", "O zaman bu gece de bir kek yapalım."],
   ["Kız", "عالی است! من کمک می‌کنم.", "Âli ast! Man komak mi~konam.", "Harika! Ben yardım edeceğim."]]}
 ],
 "esle": [
  ["دیروز کجا رفتی؟", "دیروز به بازار رفتم."],
  ["چه کار کردی؟", "کتاب خواندم و نامه نوشتم."],
  ["دیشب فیلم دیدی؟", "بله، یک فیلم کمدی دیدم."],
  ["او کی آمد؟", "او دیروز آمد."],
  ["ناهار چه خوردی؟", "برنج و خورش خوردم."],
  ["چرا زود خوابیدی؟", "چون خیلی خسته بودم."]],
 "okuma": {"baslik": "Dünkü Gün", "baslikTr": "Dünkü Gün", "paragraflar": [
  ["دیروز صبح زود از خواب بیدار شدم. اول خانه را جارو زدم و بعد ظرف‌ها را شستم. مادرم گفت: «خیلی خوب کار کردی!» من خندیدم و به اتاقم رفتم.",
   "Dün sabah erken uyandım. Önce evi süpürdüm, sonra bulaşıkları yıkadım. Annem, «Çok güzel iş çıkardın!» dedi. Güldüm ve odama gittim."],
  ["بعد از ظهر، پاکتی از پست آمد. آن را برداشتم و دیدم که نامه‌ای از عمویم است. نامه را با دقت خواندم و برای او جواب نوشتم. احوالش را پرسیدم و از سفرش گفتم.",
   "Öğleden sonra postadan bir zarf geldi. Aldım ve amcamdan bir mektup olduğunu gördüm. Mektubu dikkatle okudum ve ona cevap yazdım. Hâlini sordum ve yolculuğundan bahsettim."],
  ["عصر با دوستم به پیاده‌روی رفتیم. هوا خنک بود و درباره‌ی کتاب‌ها حرف زدیم. او گفت که دیروز از یک کتاب جالب خبر شنیده است. ما هر دو خندیدیم و به خانه برگشتیم.",
   "Akşam arkadaşımla yürüyüşe çıktık. Hava serindi ve kitaplar hakkında konuştuk. Dün ilginç bir kitap haberi duyduğunu söyledi. İkimiz de güldük ve eve döndük."],
  ["شب، بخاری را روشن کردم و کمی شیرینی خوردم. چای ریختم و کنار پنجره نشستم. بعد از مدت‌ها، یک روزنامه را هم خواندم.",
   "Gece sobayı yaktım ve biraz tatlı yedim. Çay doldurdum ve pencerenin kenarına oturdum. Uzun zamandan sonra bir gazete de okudum."],
  ["دیروز روز خوبی بود. من کارهایم را انجام دادم، با دوستانم حرف زدم و زود خوابیدم. امروز صبح هم برای ورزش دویدم و حالم خیلی بهتر شد.",
   "Dün güzel bir gündü. İşlerimi yaptım, arkadaşlarımla konuştum ve erken uyudum. Bu sabah da spor için koştum ve kendimi çok daha iyi hissettim."]
 ], "sorular": [
  {"s": "راوی صبح اول چه کار کرد؟", "tr": "Anlatıcı sabah önce ne yaptı?", "c": ["خانه را جارو زد", "به بازار رفت", "کتاب خواند"], "d": 0},
  {"s": "راوی نامه‌ی چه کسی را خواند؟", "tr": "Anlatıcı kimin mektubunu okudu?", "c": ["عمویش", "معلمش", "دوستش"], "d": 0},
  {"s": "عصر راوی با چه کسی بیرون رفت؟", "tr": "Anlatıcı akşam kiminle dışarı çıktı?", "c": ["با دوستش", "با مادرش", "تنها"], "d": 0},
  {"s": "شب راوی چه کرد؟", "tr": "Anlatıcı gece ne yaptı?", "c": ["بخاری را روشن کرد و کمی شیرینی خورد", "به سینما رفت", "ورزش کرد"], "d": 0},
  {"s": "صبح روز بعد راوی چه کرد؟", "tr": "Anlatıcı ertesi sabah ne yaptı?", "c": ["برای ورزش دوید", "در خانه ماند", "به مدرسه رفت"], "d": 0},
  {"s": "راوی درباره‌ی دیروز چه گفت؟", "tr": "Anlatıcı dün hakkında ne dedi?", "c": ["روز خوبی بود", "روز بدی بود", "روز تعطیل بود"], "d": 0}]},

 "kur": [
  {"tr": "Dün çarşıya gittim.", "parca": ["دیروز", "به", "بازار", "رفتم."], "sahte": ["می‌روم", "رفتیم"]},
  {"tr": "Mektup yazdım.", "parca": ["نامه", "نوشتم."], "sahte": ["نوشتن", "نوشته‌ام"]},
  {"tr": "Dün gece erken uyudum.", "parca": ["دیشب", "زود", "خوابیدم."], "sahte": ["خوابیدن", "بیدار شدم"]},
  {"tr": "Sen dün nereye gittin?", "parca": ["تو", "دیروز", "کجا", "رفتی؟"], "sahte": ["رفتیم", "کی"]}],

 "kelimeler": [
  {"k": "جارو", "ok": "jâru", "t": "isim", "tr": "süpürge", "tanim": "وسیله‌ای برای تمیز کردن کف خانه.", "tanimTr": "Yer temizlemek için kullanılan alet.", "ornek": "جارو را بیاور.", "ornekOk": "Jâru-râ biyâvar.", "ornekTr": "Süpürgeyi getir."},
  {"k": "شستم", "ok": "šostam", "t": "fiil", "tr": "yıkadım", "tanim": "شستن: با آب و صابون تمیز کردن.", "tanimTr": "Su ve sabunla temizlemek; yıkamak.", "ornek": "ظرف‌ها را شستم.", "ornekOk": "Zarf-hâ-râ šostam.", "ornekTr": "Bulaşıkları yıkadım."},
  {"k": "پختم", "ok": "pazam", "t": "fiil", "tr": "pişirdim", "tanim": "پختن: غذا یا شیرینی را روی آتش آماده کردن.", "tanimTr": "Yemek ya da tatlıyı ateşte hazırlamak.", "ornek": "کیک پختم.", "ornekOk": "Keyk pazam.", "ornekTr": "Kek pişirdim."},
  {"k": "ریختم", "ok": "rixtam", "t": "fiil", "tr": "döktüm", "tanim": "ریختن: مایع یا چیزی را از ظرفی به ظرف دیگر ریختن.", "tanimTr": "Bir sıvıyı ya da şeyi bir kaptan başka kaba dökmek.", "ornek": "چای ریختم.", "ornekOk": "Čây rixtam.", "ornekTr": "Çay doldurdum."},
  {"k": "دویدم", "ok": "davidam", "t": "fiil", "tr": "koştum", "tanim": "دویدن: با سرعت راه رفتن.", "tanimTr": "Hızlı hareket ederek koşmak.", "ornek": "به پارک دویدم.", "ornekOk": "Be pârk davidam.", "ornekTr": "Parka koştum."},
  {"k": "برداشتم", "ok": "bar-dâštam", "t": "fiil", "tr": "aldım", "tanim": "برداشتن: چیزی را از جایی بلند کردن.", "tanimTr": "Bir şeyi bir yerden alıp kaldırmak.", "ornek": "کتاب را برداشتم.", "ornekOk": "Ketâb-râ bar-dâštam.", "ornekTr": "Kitabı aldım."},
  {"k": "شنیدم", "ok": "šenidam", "t": "fiil", "tr": "duydum", "tanim": "شنیدن: صدای چیزی را با گوش دریافت کردن.", "tanimTr": "Bir sesi kulakla algılamak.", "ornek": "خبر را شنیدم.", "ornekOk": "Ḫabar-râ šenidam.", "ornekTr": "Haberi duydum."},
  {"k": "نوشتم", "ok": "nevištam", "t": "fiil", "tr": "yazdım", "tanim": "نوشتن: با قلم یا رایانه حرف و جمله نوشتن.", "tanimTr": "Kalemle ya da bilgisayarla yazı yazmak.", "ornek": "نامه نوشتم.", "ornekOk": "Nâme nevištam.", "ornekTr": "Mektup yazdım."},
  {"k": "خواندم", "ok": "ḫândam", "t": "fiil", "tr": "okudum", "tanim": "خواندن: متن نوشته‌شده را دیدن و فهمیدن.", "tanimTr": "Yazılı metni görüp anlamak.", "ornek": "کتاب خواندم.", "ornekOk": "Ketâb ḫândam.", "ornekTr": "Kitap okudum."},
  {"k": "خوابیدم", "ok": "ḫâbidam", "t": "fiil", "tr": "uyudum", "tanim": "خوابیدن: در تخت یا جایی استراحت کردن و خواب رفتن.", "tanimTr": "Yatakta dinlenip uyumak.", "ornek": "زود خوابیدم.", "ornekOk": "Zud ḫâbidam.", "ornekTr": "Erken uyudum."},
  {"k": "دیشب", "ok": "dišab", "t": "zarf", "tr": "dün gece", "tanim": "شب گذشته، یعنی شب قبل از امروز.", "tanimTr": "Geçen gece, yani bugünden önceki gece.", "ornek": "دیشب باران آمد.", "ornekOk": "Dišab bârân âmad.", "ornekTr": "Dün gece yağmur yağdı."},
  {"k": "پیاده‌روی", "ok": "piyâde-ravi", "t": "isim", "tr": "yürüyüş", "tanim": "راه رفتن در بیرون برای ورزش یا تفریح.", "tanimTr": "Spor ya da eğlence için dışarıda yürümek.", "ornek": "پیاده‌روی خوب است.", "ornekOk": "Piyâde-ravi ḫub ast.", "ornekTr": "Yürüyüş iyidir."},
  {"k": "بخاری", "ok": "boḫârî", "t": "isim", "tr": "soba", "tanim": "وسیله‌ای برای گرم کردن اتاق.", "tanimTr": "Odayı ısıtmaya yarayan alet.", "ornek": "بخاری را روشن کن.", "ornekOk": "Boḫârî-râ rowšan kon.", "ornekTr": "Sobayı yak."},
  {"k": "ملاقات", "ok": "molâqât", "t": "isim", "tr": "görüşme", "tanim": "دیدار کردن با کسی.", "tanimTr": "Biriyle buluşma.", "ornek": "ملاقات ما فردا است.", "ornekOk": "Molâqât-e mâ fardâ ast.", "ornekTr": "Görüşmemiz yarın."},
  {"k": "کیک", "ok": "keyk", "t": "isim", "tr": "kek", "tanim": "نوعی شیرینی که در فر پخته می‌شود.", "tanimTr": "Fırında pişirilen bir tatlı çeşidi.", "ornek": "کیک خوشمزه است.", "ornekOk": "Keyk ḫoš-mazze ast.", "ornekTr": "Kek lezzetli."},
  {"k": "شیرینی", "ok": "širini", "t": "isim", "tr": "tatlı", "tanim": "غذای شیرین کوچک.", "tanimTr": "Küçük, tatlı bir yiyecek.", "ornek": "شیرینی خوردم.", "ornekOk": "Širini ḫordam.", "ornekTr": "Tatlı yedim."},
  {"k": "پاکت", "ok": "pâkat", "t": "isim", "tr": "zarf", "tanim": "کاغذی که نامه را در آن می‌گذارند.", "tanimTr": "İçine mektup koyulan kâğıt kılıf.", "ornek": "پاکت را باز کن.", "ornekOk": "Pâkat-râ bâz kon.", "ornekTr": "Zarfı aç."},
  {"k": "روزنامه", "ok": "ruznâme", "t": "isim", "tr": "gazete", "tanim": "نشریه‌ای که هر روز خبر منتشر می‌کند.", "tanimTr": "Her gün haber yayımlayan basılı yayın.", "ornek": "روزنامه را خواندم.", "ornekOk": "Ruznâme-râ ḫândam.", "ornekTr": "Gazeteyi okudum."},
  {"k": "نامه", "ok": "nâme", "t": "isim", "tr": "mektup", "tanim": "متنی که برای کسی فرستاده می‌شود.", "tanimTr": "Birine gönderilen yazı.", "ornek": "نامه را فرستادم.", "ornekOk": "Nâme-râ ferestâdam.", "ornekTr": "Mektubu gönderdim."},
  {"k": "جاروبرقی", "ok": "jârubarqî", "t": "isim", "tr": "elektrikli süpürge", "tanim": "جارویی که با برق کار می‌کند.", "tanimTr": "Elektrikle çalışan süpürge.", "ornek": "جاروبرقی را روشن کردم.", "ornekOk": "Jârubarqî-râ rowšan kardam.", "ornekTr": "Elektrikli süpürgeyi açtım."}],

 "hikaye": {"baslik": "Bir Hafta Sonu Gününü Anlatıyorum", "baslikTr": "Bir Hafta Sonu Gününü Anlatıyorum", "paragraflar": [
  ["دیروز صبح زود بیدار شدم و اول خانه را جارو زدم. بعد ظرف‌ها را شستم و جاروبرقی را روشن کردم. مادرم از کار من خوشحال شد و گفت: «این‌طور که کار می‌کنی، خانه همیشه تمیز می‌ماند.»",
   "Dün sabah erken uyandım ve önce evi süpürdüm. Sonra bulaşıkları yıkadım ve elektrikli süpürgeyi açtım. Annem işimden memnun oldu ve, «Böyle çalışırsan ev hep temiz kalır» dedi."],
  ["بعد از ظهر، پاکت نامه‌ای از پست رسید. آن را برداشتم و دیدم که نامه از طرف عمویم است. نامه را با دقت خواندم و همان روز برایش جواب نوشتم. از سفرش پرسیدم و کمی درباره‌ی کارهای خودم گفتم.",
   "Öğleden sonra postadan bir zarf geldi. Onu aldım ve mektubun amcamdan olduğunu gördüm. Mektubu dikkatle okudum ve aynı gün ona cevap yazdım. Yolculuğunu sordum ve kendi işlerimden biraz bahsettim."],
  ["عصر با دوستم به پیاده‌روی رفتیم. هوا خنک بود و درباره‌ی کتاب‌ها حرف زدیم. او گفت که دیشب یک خبر جالب در روزنامه شنیده است و من هم گفتم که برای ملاقات فردا کیکی پختم. ما بیشتر از یک ساعت قدم زدیم.",
   "Akşam arkadaşımla yürüyüşe çıktık. Hava serindi ve kitaplar hakkında konuştuk. Dün gece gazetede ilginç bir haber duyduğunu söyledi. Ben de yarınki buluşma için bir kek pişirdiğimi anlattım. Bir saatten fazla yürüdük."],
  ["شب بخاری را روشن کردم و کمی شیرینی خوردم. چای ریختم و کنار پنجره نشستم. روزنامه را برداشتم و کمی آن را خواندم. وقتی ساعت ده شد، کتاب خواندن را تمام کردم و به تخت رفتم.",
   "Gece sobayı yaktım ve biraz tatlı yedim. Çay doldurdum ve pencere kenarına oturdum. Gazeteyi aldım ve biraz okudum. Saat on olunca kitap okumayı bitirdim ve yatağa gittim."],
  ["صبح روز بعد، برای ورزش به پارک دویدم. هوا تازه بود و آدم‌های زیادی در حال پیاده‌روی بودند. آن‌جا با همسایه‌مان آشنا شدم و درباره‌ی همان کیک حرف زدیم. او گفت که شنیده کیک‌ها خیلی خوب شده‌اند.",
   "Ertesi sabah spor için parka koştum. Hava tazeydi ve birçok insan yürüyüş yapıyordu. Orada komşumuzla tanıştım ve aynı kek hakkında konuştuk. Keklerin çok güzel olduğunu duyduğunu söyledi."],
  ["وقتی به خانه برگشتم، احساس کردم که این دو روز خیلی خوب گذشت. من کارهایم را انجام داده بودم، با دوستم حرف زده بودم و با آرامش خوابیده بودم. بعضی روزها این‌طور ساده‌اند، اما خیلی زیبا هستند.",
   "Eve döndüğümde bu iki günün çok güzel geçtiğini hissettim. İşlerimi yapmış, arkadaşımla konuşmuş ve huzurla uyumuştum. Bazı günler böyle sade olur, ama çok güzeldirler."],
  ["آن شب زود خوابیدم، چون صدای باران را شنیدم که آرام به شیشه می‌خورد. قبل از خواب، به یاد دوستم افتادم و فکر کردم که فردا چه روز خوبی خواهد بود. خواب خوبی داشتم و صبح با انرژی بیدار شدم. پنجره را باز کردم، هوای تازه را نفس کشیدم و با خودم گفتم که امروز هم باید کارهای کوچک بیشتری انجام دهم.",
   "O gece erken uyudum, çünkü yağmurun cama yavaşça vurduğunu duydum. Uyumadan önce arkadaşımı düşündüm ve yarının ne kadar güzel bir gün olacağını düşündüm. İyi uyudum ve sabah enerjik uyandım. Pencereyi açtım, temiz havayı içime çektim ve bugün de daha çok küçük iş yapmam gerektiğini kendi kendime söyledim."],
  ["در هفته‌ی بعد هم برنامه‌ی زیادی دارم. می‌خواهم کتاب جدیدی بخرم، به کتابخانه بروم و دوباره نامه‌ای برای عمویم بنویسم. دیروز یاد گرفتم که برنامه‌ریزی کمک می‌کند کارها سریع‌تر تمام شوند. امیدوارم هفته‌ی بعد هم مثل دیروز آرام و پرکار باشد.",
   "Gelecek hafta da çok planım var. Yeni bir kitap almak, kütüphaneye gitmek ve amcama yeniden bir mektup yazmak istiyorum. Dün, planlamanın işlerin daha hızlı bitmesine yardımcı olduğunu öğrendim. Umarım gelecek hafta da dünkü gibi sakin ve verimli geçer."]
 ], "sorular": [
  {"s": "راوی صبح اول چه کرد؟", "tr": "Anlatıcı sabah önce ne yaptı?", "c": ["خانه را جارو زد", "به بازار رفت", "کتاب خواند"], "d": 0},
  {"s": "نامه از طرف چه کسی بود؟", "tr": "Mektup kimden geldi?", "c": ["عمویش", "معلمش", "دوستش"], "d": 0},
  {"s": "راوی عصر با چه کسی به پیاده‌روی رفت؟", "tr": "Anlatıcı akşam kiminle yürüyüşe çıktı?", "c": ["با دوستش", "با مادرش", "تنها"], "d": 0},
  {"s": "شب، راوی روزنامه را چگونه خواند؟", "tr": "Anlatıcı geceleyin gazeteyi nasıl okudu?", "c": ["کمی خواند", "تمام خواند", "هیچ نخواند"], "d": 0},
  {"s": "صبح روز بعد راوی کجا دوید؟", "tr": "Anlatıcı ertesi sabah nereye koştu?", "c": ["به پارک", "به مدرسه", "به بازار"], "d": 0},
  {"s": "راوی درباره‌ی دو روز چه احساسی داشت؟", "tr": "Anlatıcı iki gün hakkında nasıl hissetti?", "c": ["خیلی خوب گذشت", "خیلی بد گذشت", "خسته‌کننده بود"], "d": 0},
  {"s": "همسایه درباره‌ی کیک چه گفت؟", "tr": "Komşu kek hakkında ne dedi?", "c": ["کیک‌ها خیلی خوب شده‌اند", "کیک‌ها سوخته‌اند", "کیک نخورده است"], "d": 0}],
  "ozet": {"tr": "Anlatıcı dün ev işlerini yapıyor, mektup yazıyor, arkadaşıyla yürüyor ve sabah parka koşuyor.", "parca": ["دیروز صبح زود بیدار شدم", "و اول خانه را جارو زدم."], "sahte": ["فردا عصر", "هستم."]}}
}

if __name__ == "__main__":
    yaz(U)
