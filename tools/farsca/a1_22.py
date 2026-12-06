# A1 Ünite 22 — Hafta Sonu (geçmiş zaman olumsuz ve soru · دیروز، دیشب، پارسال)
# Çalıştır: python3 tools/farsca/a1_22.py  →  data/farsca-ders/a1-22.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "a1-22",
"giris": {"baslik": "Hafta Sonu", "cumleler": [
 ["آخر هفته به ساحل نرفتیم.", "Âḫar-e hafte be sâḥel naraftim.", "Hafta sonu sahile gitmedik."],
 ["آیا پارسال به کوه رفتی؟", "Âyâ pârsâl be kuh raftî?", "Geçen yıl dağa gittin mi?"],
 ["من دیشب فیلم ندیدم.", "Man dišab film nadidam.", "Dün gece film izlemedim."],
 ["چرا دیروز به موزه نرفتید؟", "Čerâ diruz be muze narafted?", "Dün neden müzeye gitmediniz?"],
 ["ما در هتل نخوابیدیم.", "Mâ dar hotel naḫâbidim.", "Otelde uyumadık."],
 ["آیا جواب سوال را دادی؟", "Âyâ javâb-e su'âl-râ dâdî?", "Soruya cevap verdin mi?"]]},
"gramer": {
 "baslik": "Geçmiş zaman: olumsuz ve soru",
 "aciklama": "Olumsuz geçmiş zaman, fiilin başına <span class='fa'>ن</span> eklenerek yapılır: <span class='fa'>رفتم</span> → <span class='fa'>نرفتم</span> = gitmedim. Çoğul ve diğer şahıslarda da aynıdır: <span class='fa'>نرفتیم</span> = gitmedik، <span class='fa'>ندیدند</span> = görmediler.<br><br>Evet/hayır sorusu için cümlenin başına <span class='fa'>آیا</span> konur: <span class='fa'>آیا رفتی؟</span> = gittin mi؟ Bilgi sorusu için <span class='fa'>کی، کجا، چرا، چه</span> kullanılır: <span class='fa'>چرا نرفتی؟</span> = neden gitmedin؟<br><br>Zaman ifadeleri: <span class='fa'>دیروز</span> = dün، <span class='fa'>دیشب</span> = dün gece، <span class='fa'>هفته‌ی گذشته</span> = geçen hafta، <span class='fa'>پارسال</span> = geçen yıl.<br><br><b>Not:</b> Olumsuzlukta <span class='fa'>ن</span> ile kök arasında boşluk bırakılmaz.",
 "tablolar": [
  {"baslik": "رفتن — olumlu ve olumsuz geçmiş", "satirlar": [
   ["Şahıs", "Olumlu", "Olumsuz"],
   ["من", "رفتم", "نرفتم"],
   ["تو", "رفتی", "نرفتی"],
   ["او", "رفت", "نرفت"],
   ["ما", "رفتیم", "نرفتیم"],
   ["شما", "رفتید", "نرفتید"],
   ["آن‌ها", "رفتند", "نرفتند"]]}
 ],
 "kartlar": [
  ["آخر هفته", "hafta sonu", "آخر هفته"],
  ["پارسال", "geçen yıl", "پارسال"],
  ["نرفتم", "gitmedim", "نرفتم"],
  ["آیا رفتی؟", "gittin mi?", "آیا رفتی؟"],
  ["چرا نرفتی؟", "neden gitmedin?", "چرا نرفتی؟"],
  ["دیشب ندیدم", "dün gece görmedim", "دیشب ندیدم"]],
 "notlar": [
  "<b>Olumsuz soru:</b> <span class='fa'>چرا نرفتی؟</span> ve <span class='fa'>آیا نرفتی؟</span> ikisi de kullanılır; ilki neden sorusu, ikincisi evet/hayır sorusudur.",
  "<b>Zaman:</b> <span class='fa'>هفته‌ی گذشته</span> = geçen hafta، <span class='fa'>هفته‌ی پیش</span> da aynı anlamdadır."],
 "ornekler": [
  ["آخر هفته به کوه نرفتم.", "Âḫar-e hafte be kuh narraftam.", "Hafta sonu dağa gitmedim."],
  ["پارسال به دریا رفتیم.", "Pârsâl be daryâ raftim.", "Geçen yıl denize gittik."],
  ["آیا دیروز کار کردی؟", "Âyâ diruz kâr kardî?", "Dün çalıştın mı?"],
  ["چرا دیشب فیلم ندیدی؟", "Čerâ dišab film nadidi?", "Dün gece neden film izlemedin?"],
  ["ما هفته‌ی پیش به جنگل نرفتیم.", "Mâ hafte-ye piš be jangal nareftim.", "Geçen hafta ormana gitmedik."],
  ["آن‌ها جواب سوال را ندادند.", "Ân-hâ javâb-e su'âl-râ nadâdand.", "Onlar sorunun cevabını vermedi."],
  ["کی به موزه رفتی؟", "Key be muze raftî?", "Müzeye ne zaman gittin?"],
  ["کجا خوابیدی؟", "Kojâ ḫâbidî?", "Nerede uyudun?"],
  ["من در قایق نشستم.", "Man dar qâyeq neşastam.", "Ben tekneye oturdum."],
  ["آیا عکس نگرفتید؟", "Âyâ aks nagereftid?", "Fotoğraf çekmediniz mi?"]]},
 "bosluk": [
  {"s": "آخر هفته به ساحل ___.", "c": ["نرفتیم", "رفتن", "می‌رویم"], "d": 0, "tr": "Hafta sonu sahile gitmedik."},
  {"s": "آیا پارسال به کوه ___؟", "c": ["رفتی", "نرفت", "رفتند"], "d": 0, "tr": "Geçen yıl dağa gittin mi?"},
  {"s": "من دیشب فیلم ___.", "c": ["ندیدم", "دیدیم", "نبینم"], "d": 0, "tr": "Dün gece film izlemedim."},
  {"s": "چرا دیروز به موزه ___؟", "c": ["نرفتید", "رفتید", "بروید"], "d": 0, "tr": "Dün neden müzeye gitmediniz?"},
  {"s": "ما در هتل ___.", "c": ["نخوابیدیم", "خوابیدیم", "نخوابید"], "d": 0, "tr": "Otelde uyumadık."},
  {"s": "آیا جواب سوال را ___؟", "c": ["دادی", "ندادی", "داد"], "d": 0, "tr": "Soruya cevap verdin mi?"}],
 "secim": [
  {"c": ["نرفتم", "نرفتم‌ام"], "d": 0, "neden": "Olumsuz birinci tekil: ن + رفتم"},
  {"c": ["آیا رفتی؟", "رفتی آیا؟"], "d": 0, "neden": "Evet/hayır sorusu için آیا başta gelir"},
  {"c": ["چرا نرفتی؟", "چرا نرفتی‌؟"], "d": 0, "neden": "Soru işareti dışında aynı"},
  {"c": ["ندیدند", "ندیدیم"], "d": 0, "neden": "Üçüncü çoğul: ندیدند"},
  {"c": ["کی رفتی؟", "کی رفتی‌؟"], "d": 0, "neden": "Bilgi sorusu"},
  {"c": ["پارسال رفتیم", "پارسال رفتیم‌ایم"], "d": 0, "neden": "Geçmiş zaman yalın"}],
 "diyaloglar": [
  {"baslik": "Hafta Sonu Planı (Leyla ve Hasan)", "durum": "Leyla ile Hasan geçen hafta sonunu konuşuyorlar.",
   "kisiler": {"Leyla": 0, "Hasan": 1}, "satirlar": [
   ["Leyla", "سلام حسن. آخر هفته کجا بودی؟", "Salâm Hasan. Âḫar-e hafte kojâ budî?", "Merhaba Hasan. Hafta sonu neredeydin?"],
   ["Hasan", "سلام. به ساحل نرفتم، در خانه ماندم.", "Salâm. Be sâḥel naraftam, dar ḫâne mândam.", "Merhaba. Sahile gitmedim, evde kaldım."],
   ["Leyla", "چرا نرفتی؟ هوا خیلی خوب بود!", "Čerâ naraftî? Havâ ḫeyli ḫub bud!", "Neden gitmedin? Hava çok güzeldi!"],
   ["Hasan", "خسته بودم و کار زیاد داشتم.", "Ḫaste budam va kâr-e ziyâd dâštam.", "Yorgundum ve çok işim vardı."],
   ["Leyla", "آیا دیشب فیلم دیدی؟", "Âyâ dišab film didî?", "Dün gece film izledin mi?"],
   ["Hasan", "نه، دیشب فیلم ندیدم. زود خوابیدم.", "Na, dišab film nadidam. Zud ḫâbidam.", "Hayır, dün gece film izlemedim. Erken uyudum."],
   ["Leyla", "من به موزه رفتم. تو هم باید می‌آمدی.", "Man be muze raftam. To ham bâyad miyâmadî.", "Ben müzeye gittim. Sen de gelmeliydin."],
   ["Hasan", "کدام موزه بود؟", "Kodâm muze bud?", "Hangi müzeydi?"],
   ["Leyla", "موزه‌ی شهر. آنجا تابلوهای زیبایی داشت.", "Muze-ye šahr. Ânjâ tâblohâ-ye zibâyi dâšt.", "Şehrin müzesi. Orada güzel tablolar vardı."],
   ["Hasan", "آیا پارسال هم به آن موزه رفتی؟", "Âyâ pârsâl ham be ân muze raftî?", "Geçen yıl da o müzeye gittin mi?"],
   ["Leyla", "نه، پارسال نرفتم. اولین بار بود.", "Na, pârsâl narraftam. Avvalin bâr bud.", "Hayır, geçen yıl gitmedim. İlk kez gittim."],
   ["Hasan", "پس عالی است! هفته‌ی بعد با هم برویم؟", "Pas âlî ast! Hafte-ye ba'd bâ ham beravim?", "O zaman harika! Gelecek hafta birlikte gidelim mi?"],
   ["Leyla", "باشد. چه روزی خوب است؟", "Bâšad. Če ruzi ḫub ast?", "Tamam. Hangi gün iyi?"],
   ["Hasan", "شنبه. ساعت ده صبح.", "Šanbe. Sâat-e dah-e sobḩ.", "Cumartesi. Sabah on."]]},
  {"baslik": "Seyahat Acentesinde (Müşteri ve Memur)", "durum": "Bir müşteri geçen yaz yaptığı seyahati anlatıyor ve memur sorular soruyor.",
   "kisiler": {"Müşteri": 0, "Memur": 1}, "satirlar": [
   ["Müşteri", "سلام. می‌خواهم یک سفر تازه برنامه‌ریزی کنم.", "Salâm. Mi~ḫâham yek safar-e tâze barnâme-rizi konam.", "Merhaba. Yeni bir yolculuk planlamak istiyorum."],
   ["Memur", "سلام. آیا تا حال به شمال رفته‌اید؟", "Salâm. Âyâ tâ ḩâl be šomâl rafte-ayd?", "Merhaba. Daha önce kuzeye gittiniz mi?"],
   ["Müşteri", "بله، پارسال به دریای خزر رفتیم.", "Bale, pârsâl be daryâ-ye ḫazar raftim.", "Evet, geçen yıl Hazar Denizi'ne gittik."],
   ["Memur", "چه چیزی را بیشتر دوست داشتید؟", "Če či-râ bištar dust dâštid?", "Neyi daha çok sevdiniz?"],
   ["Müşteri", "کوه‌نوردی را خیلی دوست داشتیم.", "Kuhnavardi-râ ḫeyli dust dâštim.", "Dağ yürüyüşünü çok sevdik."],
   ["Memur", "آیا در هتل هم راضی بودید؟", "Âyâ dar hotel ham râzi budid?", "Otelden de memnun kaldınız mı?"],
   ["Müşteri", "هتل خوب بود، اما اتاقمان کمی سرد بود.", "Hotel ḫub bud, ammâ otâqemân kami sard bud.", "Otel iyiydi, ama odamız biraz soğuktu."],
   ["Memur", "چرا آن را به ما نگفتید؟", "Čerâ ân-râ be mâ nagoftid?", "Bunu neden bize söylemediniz?"],
   ["Müşteri", "فکر کردم بعدازظهر گرم می‌شود، اما نشد.", "Fekr kardam ba'd-az-ẓohr garm mi~šavad, ammâ našod.", "Öğleden sonra ısınır sandım, ama ısınmadı."],
   ["Memur", "کی به شمال رفتید؟", "Key be šomâl raftid?", "Kuzeye ne zaman gittiniz?"],
   ["Müşteri", "تابستان پارسال، در ماه مرداد.", "Tâbestân-e pârsâl, dar mâh-e Mordâd.", "Geçen yaz, Mordad ayında."],
   ["Memur", "پس امسال کدام ماه را می‌خواهید؟", "Pas emsâl kodâm mâh-râ mi~ḫâhid?", "O zaman bu yıl hangi ayı istersiniz?"],
   ["Müşteri", "شهریور، چون هوا بهتر است.", "Šahrivar, čon havâ behtar ast.", "Şehrivar, çünkü hava daha iyi."],
   ["Memur", "خیلی خوب. فردا برایتان برنامه می‌فرستیم.", "Ḫeyli ḫub. Fardâ barâyetân barnâme mi~ferestim.", "Çok güzel. Yarın size program göndereceğiz."]]}
 ],
 "esle": [
  ["آخر هفته کجا رفتی؟", "به ساحل نرفتم، در خانه ماندم."],
  ["چرا دیروز نیامدی؟", "چون خسته بودم."],
  ["پارسال به کجا رفتید؟", "پارسال به شمال رفتیم."],
  ["آیا فیلم دیدی؟", "نه، فیلم ندیدم."],
  ["کی به موزه رفتی؟", "هفته‌ی گذشته به موزه رفتم."],
  ["آیا جواب دادی؟", "نه، هنوز جواب ندادم."]],
 "okuma": {"baslik": "Hafta Sonu Notları", "baslikTr": "Hafta Sonu Notları", "paragraflar": [
  ["این آخر هفته به ساحل نرفتم. هوا گرم بود، اما خسته بودم و در خانه ماندم. دوستم زنگ زد و پرسید: «چرا نیامدی؟» من گفتم: «کار زیاد داشتم و خواب ماندم.»",
   "Bu hafta sonu sahile gitmedim. Hava sıcaktı, ama yorgundum ve evde kaldım. Arkadaşım aradı ve «Neden gelmedin?» diye sordu. Ben de, «Çok işim vardı ve uyuyakaldım» dedim."],
  ["دیشب هم فیلم ندیدم. زود خوابیدم و صبح زود بیدار شدم. مادرم پرسید: «آیا دیشب خوب خوابیدی؟» من جواب دادم: «بله، بسیار خوب خوابیدم.»",
   "Dün gece de film izlemedim. Erken uyudum ve sabah erken kalktım. Annem, «Dün gece iyi uyudun mu?» diye sordu. Ben de, «Evet, çok iyi uyudum» dedim."],
  ["پارسال تابستان به کوه رفتیم، اما امسال نرفتیم. پدرم گفت: «کی دوباره می‌رویم؟» و من نمی‌دانستم. او گفت که هفته‌ی بعد برنامه‌ی سفر را می‌نویسد.",
   "Geçen yaz dağa gitmiştik, ama bu yıl gitmedik. Babam, «Ne zaman tekrar gideriz?» diye sordu ve ben bilmiyordum. Gelecek hafta yolculuk programını yazacağını söyledi."],
  ["چرا این‌قدر کم رفتیم؟ دلیلش این بود که کار زیاد داشتیم و هوا هم گاهی بارانی بود. اما هفته‌ی گذشته، یک گردش کوتاه در پارک کردیم و همه خوشحال شدیم.",
   "Neden bu kadar az gittik? Sebebi, çok işimizin olması ve havanın bazen yağmurlu olmasıydı. Ama geçen hafta parkta kısa bir gezinti yaptık ve herkes mutlu oldu."],
  ["آیا شما هم آخر هفته‌ها بیرون می‌روید؟ اگر نه، شاید وقت آن رسیده که یک گردش کوچک را امتحان کنید. گاهی یک صبح ساده، از یک روز پرکار بهتر است.",
   "Siz de hafta sonları dışarı çıkar mısınız? Çıkmıyorsanız, belki küçük bir gezintiyi denemenin zamanı gelmiştir. Bazen basit bir sabah, yoğun bir günden daha iyidir."]
 ], "sorular": [
  {"s": "راوی آخر هفته کجا نرفت؟", "tr": "Anlatıcı hafta sonu nereye gitmedi?", "c": ["به ساحل", "به خانه", "به مدرسه"], "d": 0},
  {"s": "چرا راوی نرفت؟", "tr": "Anlatıcı neden gitmedi?", "c": ["کار زیاد داشت و خواب ماند", "هوا بد بود", "پول نداشت"], "d": 0},
  {"s": "مادر چه پرسید؟", "tr": "Anne ne sordu?", "c": ["آیا دیشب خوب خوابیدی؟", "چرا فیلم ندیدی؟", "کی بیدار شدی؟"], "d": 0},
  {"s": "پارسال تابستان کجا رفتند؟", "tr": "Geçen yaz nereye gittiler?", "c": ["به کوه", "به موزه", "به مدرسه"], "d": 0},
  {"s": "پدر چه گفت؟", "tr": "Baba ne söyledi?", "c": ["هفته‌ی بعد برنامه‌ی سفر را می‌نویسد", "امروز به سفر می‌رویم", "سفر لغو شد"], "d": 0},
  {"s": "هفته‌ی گذشته چه کردند؟", "tr": "Geçen hafta ne yaptılar?", "c": ["یک گردش کوتاه در پارک", "یک سفر طولانی", "یک خرید بزرگ"], "d": 0},
  {"s": "راوی به خواننده چه پیشنهادی می‌دهد؟", "tr": "Anlatıcı okuyucuya ne öneriyor?", "c": ["یک گردش کوچک را امتحان کنید", "در خانه بمانید", "سفر را لغو کنید"], "d": 0}]},

 "kur": [
  {"tr": "Hafta sonu sahile gitmedik.", "parca": ["آخر", "هفته", "به", "ساحل", "نرفتیم."], "sahte": ["رفتیم", "کی"]},
  {"tr": "Geçen yıl dağa gittin mi?", "parca": ["آیا", "پارسال", "به", "کوه", "رفتی؟"], "sahte": ["دریا", "نرفتی"]},
  {"tr": "Dün gece film izlemedim.", "parca": ["دیشب", "فیلم", "ندیدم."], "sahte": ["دیدم", "پارسال"]},
  {"tr": "Neden gitmedin?", "parca": ["چرا", "نرفتی؟"], "sahte": ["کی", "نیامدی"]}],

 "kelimeler": [
  {"k": "کوه", "ok": "kuh", "t": "isim", "tr": "dağ", "tanim": "زمین بلند و سنگی.", "tanimTr": "Yüksek ve taşlı arazi.", "ornek": "کوه بلند است.", "ornekOk": "Kuh boland ast.", "ornekTr": "Dağ yüksek."},
  {"k": "دریا", "ok": "daryâ", "t": "isim", "tr": "deniz", "tanim": "آب بزرگ و شور.", "tanimTr": "Büyük ve tuzlu su kütlesi.", "ornek": "دریا آرام است.", "ornekOk": "Daryâ ârâm ast.", "ornekTr": "Deniz sakin."},
  {"k": "ساحل", "ok": "sâḥel", "t": "isim", "tr": "sahil", "tanim": "جایی که خشکی به دریا می‌رسد.", "tanimTr": "Karanın denizle buluştuğu yer.", "ornek": "ساحل شلوغ است.", "ornekOk": "Sâḥel šolug ast.", "ornekTr": "Sahil kalabalık."},
  {"k": "مسافرت", "ok": "mosâferat", "t": "isim", "tr": "seyahat", "tanim": "رفتن از شهری به شهر دیگر.", "tanimTr": "Bir şehirden başka bir şehre gitme.", "ornek": "مسافرت خوب بود.", "ornekOk": "Mosâferat ḫub bud.", "ornekTr": "Seyahat güzeldi."},
  {"k": "موزه", "ok": "muze", "t": "isim", "tr": "müze", "tanim": "جایی که اشیای تاریخی را نگه می‌دارند.", "tanimTr": "Tarihi eşyaların sergilendiği yer.", "ornek": "موزه‌ی شهر بزرگ است.", "ornekOk": "Muze-ye šahr bozorg ast.", "ornekTr": "Şehrin müzesi büyük."},
  {"k": "باغ", "ok": "bâḡ", "t": "isim", "tr": "bahçe", "tanim": "زمینی با درخت و گل.", "tanimTr": "Ağaç ve çiçeklerle dolu alan.", "ornek": "باغ سبز است.", "ornekOk": "Bâḡ sabz ast.", "ornekTr": "Bahçe yeşil."},
  {"k": "شنا", "ok": "šenâ", "t": "isim", "tr": "yüzme", "tanim": "حرکت کردن در آب با دست و پا.", "tanimTr": "Suda kol ve bacakla hareket etme.", "ornek": "شنا ورزش خوبی است.", "ornekOk": "Šenâ varzeš-e ḫubi ast.", "ornekTr": "Yüzme iyi bir spor."},
  {"k": "آشپزی", "ok": "âšpazî", "t": "isim", "tr": "yemek pişirme", "tanim": "تهیه‌ی غذا در آشپزخانه.", "tanimTr": "Mutfakta yemek hazırlama.", "ornek": "آشپزی را دوست دارم.", "ornekOk": "Âšpazî-râ dust dârom.", "ornekTr": "Yemek yapmayı severim."},
  {"k": "پارسال", "ok": "pârsâl", "t": "zarf", "tr": "geçen yıl", "tanim": "سال گذشته.", "tanimTr": "Geçen yıl.", "ornek": "پارسال به ایران رفتم.", "ornekOk": "Pârsâl be Irân raftam.", "ornekTr": "Geçen yıl İran'a gittim."},
  {"k": "صخره", "ok": "ṣaḵre", "t": "isim", "tr": "kaya", "tanim": "سنگ بزرگ و بلند در کوه یا ساحل.", "tanimTr": "Dağda ya da sahilde büyük ve yüksek kaya.", "ornek": "روی صخره نشستم.", "ornekOk": "Ruye ṣaḵre neşastam.", "ornekTr": "Kayanın üstüne oturdum."},
  {"k": "جنگل", "ok": "jangal", "t": "isim", "tr": "orman", "tanim": "منطقه‌ای پر از درخت.", "tanimTr": "Ağaçlarla dolu geniş alan.", "ornek": "جنگل سبز است.", "ornekOk": "Jangal sabz ast.", "ornekTr": "Orman yeşil."},
  {"k": "رودخانه", "ok": "rudḫâne", "t": "isim", "tr": "nehir", "tanim": "آبی که در زمین جاری است.", "tanimTr": "Yer üzerinde akan su.", "ornek": "رودخانه آرام است.", "ornekOk": "Rudḫâne ârâm ast.", "ornekTr": "Nehir sakin."},
  {"k": "هتل", "ok": "hotel", "t": "isim", "tr": "otel", "tanim": "جایی که مسافران شب را می‌مانند.", "tanimTr": "Gezginlerin konakladığı yer.", "ornek": "هتل نزدیک است.", "ornekOk": "Hotel nazdik ast.", "ornekTr": "Otel yakın."},
  {"k": "عکس", "ok": "aks", "t": "isim", "tr": "fotoğraf", "tanim": "تصویری که با دوربین گرفته می‌شود.", "tanimTr": "Kamerayla çekilen görüntü.", "ornek": "عکس گرفتم.", "ornekOk": "Aks gereftam.", "ornekTr": "Fotoğraf çektim."},
  {"k": "کوهنوردی", "ok": "kuhnavardî", "t": "isim", "tr": "dağcılık", "tanim": "بالا رفتن از کوه برای ورزش.", "tanimTr": "Spor için dağa tırmanma.", "ornek": "کوهنوردی سخت است.", "ornekOk": "Kuhnavardî saḵt ast.", "ornekTr": "Dağcılık zor."},
  {"k": "قایق", "ok": "qâyeq", "t": "isim", "tr": "tekne", "tanim": "وسیله‌ای کوچک برای حرکت روی آب.", "tanimTr": "Suda gidilen küçük araç.", "ornek": "قایق در آب است.", "ornekOk": "Qâyeq dar âb ast.", "ornekTr": "Tekne suda."},
  {"k": "پیک‌نیک", "ok": "pik-nik", "t": "isim", "tr": "piknik", "tanim": "غذا خوردن در بیرون از خانه.", "tanimTr": "Evin dışında yemek yeme.", "ornek": "پیک‌نیک خوب بود.", "ornekOk": "Pik-nik ḫub bud.", "ornekTr": "Piknik güzeldi."},
  {"k": "کافه", "ok": "kâfe", "t": "isim", "tr": "kafe", "tanim": "جایی که نوشیدنی و خوراکی می‌فروشند.", "tanimTr": "İçecek ve atıştırmalık satılan yer.", "ornek": "کافه شلوغ است.", "ornekOk": "Kâfe šolug ast.", "ornekTr": "Kafe kalabalık."},
  {"k": "سوال", "ok": "su'âl", "t": "isim", "tr": "soru", "tanim": "جمله‌ای که برای پرسیدن چیزی گفته می‌شود.", "tanimTr": "Bir şeyi öğrenmek için sorulan cümle.", "ornek": "سوال سخت بود.", "ornekOk": "Su'âl saḵt bud.", "ornekTr": "Soru zordu."},
  {"k": "جواب", "ok": "javâb", "t": "isim", "tr": "cevap", "tanim": "پاسخی که به سوال داده می‌شود.", "tanimTr": "Bir soruya verilen yanıt.", "ornek": "جواب را دادم.", "ornekOk": "Javâb-râ dâdam.", "ornekTr": "Cevabı verdim."}],

 "hikaye": {"baslik": "Bir Hafta Sonu Gezisi", "baslikTr": "Bir Hafta Sonu Gezisi", "paragraflar": [
  ["این آخر هفته با خانواده به ساحل رفتیم. هوا آفتابی بود و دریا آرام بود. پدرم گفت: «پارسال این‌قدر شلوغ نبود.» ما صبح زود راه افتادیم و در راه از کوه گذشتیم.",
   "Bu hafta sonu ailemle sahile gittik. Hava güneşliydi ve deniz sakindi. Babam, «Geçen yıl bu kadar kalabalık değildi» dedi. Sabah erken yola çıktık ve yolda dağın yanından geçtik."],
  ["در ساحل، برادرم شنا کرد، اما من نرفتم، چون آب خیلی سرد بود. ما یک قایق کوچک دیدیم و درباره‌ی آن سوال پرسیدیم. صاحب قایق گفت: «جواب شما بله است، اما امروز باد زیاد است.»",
   "Sahilde kardeşim yüzdü, ama ben gitmedim, çünkü su çok soğuktu. Küçük bir tekne gördük ve onun hakkında soru sorduk. Tekne sahibi, «Cevabınız evet, ama bugün rüzgâr çok» dedi."],
  ["ظهر، روی ماسه‌ها پیک‌نیک کردیم. مادرم آشپزی کرده بود و همه از غذایش تعریف کردند. من کنار جنگل نشستم و عکس گرفتم. هوا خنک بود و صدای پرنده‌ها می‌آمد.",
   "Öğlen kumların üstünde piknik yaptık. Annem yemek yapmıştı ve herkes yemeğini övdü. Ben ormanın kenarına oturdum ve fotoğraf çektim. Hava serindi ve kuşların sesi geliyordu."],
  ["بعد از ظهر به موزه‌ی شهر رفتیم. آنجا تابلوهای زیبایی بود و یک باغ بزرگ هم داشت. پدرم پرسید: «آیا قبلاً این موزه را دیده‌ای؟» من گفتم: «نه، اولین بار است.»",
   "Öğleden sonra şehrin müzesine gittik. Orada güzel tablolar vardı ve büyük bir bahçesi de vardı. Babam, «Bu müzeyi daha önce gördün mü?» diye sordu. Ben, «Hayır, ilk kez» dedim."],
  ["عصر به هتل برگشتیم. هتل کنار رودخانه بود و از پنجره‌ی اتاق صدای آب را می‌شنیدیم. قبل از خواب، در کافه هتل یک چای نوشیدیم و درباره‌ی مسافرت بعدی صحبت کردیم.",
   "Akşam otele döndük. Otel nehrin kenarındaydı ve oda penceresinden suyun sesini duyuyorduk. Uyumadan önce otelin kafesinde bir çay içtik ve bir sonraki seyahat hakkında konuştuk."],
  ["یکشنبه صبح، با دوستم به صخره‌های نزدیک رفتیم. او کوهنوردی را دوست دارد و من هم کمی با او بالا رفتم. روی یک صخره نشستیم و به جنگل نگاه کردیم. آن‌جا فهمیدم که آخر هفته‌ها بهترین زمان برای دیدن طبیعت است.",
   "Pazar sabahı arkadaşımla yakın kayalıklara gittik. O dağcılığı sever ve ben de biraz onunla tırmandım. Bir kayanın üstüne oturduk ve ormana baktık. Orada, hafta sonlarının doğayı görmek için en iyi zaman olduğunu anladım."],
  ["عصر یکشنبه به خانه برگشتیم. خیلی خسته بودیم، اما خوشحال. من از پدرم پرسیدم: «آیا سال آینده دوباره به ساحل می‌رویم؟» او خندید و گفت: «اگر هوا خوب باشد، حتماً.»",
   "Pazar akşamı eve döndük. Çok yorgunduk, ama mutluyduk. Babama, «Gelecek yıl yine sahile gider miyiz?» diye sordum. O güldü ve, «Hava iyi olursa, elbette» dedi."],
  ["آخر هفته، هم ورزش داشتیم و هم استراحت. همه‌ی ما یاد گرفتیم که گاهی بیرون رفتن، بهتر از یک روز در خانه نشستن است. این آخر هفته را هرگز فراموش نمی‌کنم.",
   "Hafta sonu hem spor yaptık hem de dinlendik. Hepimiz bazen dışarı çıkmanın, bir günü evde oturarak geçirmekten daha iyi olduğunu öğrendik. Bu hafta sonunu asla unutmayacağım."],
  ["دوشنبه صبح، وقتی به خانه رسیدیم، کمی درباره‌ی سفر حرف زدیم. مادرم گفت که دفعه‌ی بعد هم به همین موزه می‌رویم. من هم فکر کردم که باید برای آشپزی و عکاسی برنامه‌ای داشته باشم. این آخر هفته برای من یک درس بود: برنامه‌ریزی آسان‌تر از آن است که فکر می‌کنیم. هر کس باید گاهی از خانه بیرون برود و طبیعت را ببیند و این کار ساده، روحیه‌ی ما را تازه می‌کند.",
   "Pazartesi sabahı eve dönünce seyahat hakkında biraz konuştuk. Annem bir dahaki sefere de aynı müzeye gideceğimizi söyledi. Ben de yemek yapmak ve fotoğrafçılık için bir plan yapmam gerektiğini düşündüm. Bu hafta sonu benim için bir ders oldu: planlamak düşündüğümüzden daha kolay. Herkesin ara sıra evden çıkıp doğayı görmesi gerekir; bu basit şey ruhumuzu tazeler."]
 ], "sorular": [
  {"s": "خانواده آخر هفته کجا رفت؟", "tr": "Aile hafta sonu nereye gitti?", "c": ["به ساحل", "به کوهستان", "به مدرسه"], "d": 0},
  {"s": "راوی چرا در آب شنا نکرد؟", "tr": "Anlatıcı neden suda yüzmedi?", "c": ["آب خیلی سرد بود", "شنا بلد نبود", "دریا بسته بود"], "d": 0},
  {"s": "مادر چه کرد؟", "tr": "Anne ne yaptı?", "c": ["برای ناهار آشپزی کرد", "قایق خرید", "عکس نگرفت"], "d": 0},
  {"s": "در موزه، پدر چه پرسید؟", "tr": "Müzede baba ne sordu?", "c": ["آیا قبلاً این موزه را دیده‌ای؟", "موزه کجاست؟", "چرا عکس نگرفتی؟"], "d": 0},
  {"s": "یکشنبه صبح راوی کجا رفت؟", "tr": "Anlatıcı pazar sabahı nereye gitti?", "c": ["به صخره‌های نزدیک", "به موزه", "به کافه"], "d": 0},
  {"s": "راوی آخر هفته را چگونه توصیف می‌کند؟", "tr": "Anlatıcı hafta sonunu nasıl anlatıyor?", "c": ["خیلی خوب و فراموش‌نشدنی", "خسته‌کننده", "کوتاه و بی‌معنی"], "d": 0}],
  "ozet": {"tr": "Anlatıcı ailesiyle sahile gidiyor, müze ve piknik yapıyor, pazar günü dağcılık yapıp hafta sonunu değerli buluyor.", "parca": ["این آخر هفته با خانواده به ساحل رفتیم", "و در راه از کوه گذشتیم."], "sahte": ["هفته‌ی بعد", "هستم."]}}
}

if __name__ == "__main__":
    yaz(U)
