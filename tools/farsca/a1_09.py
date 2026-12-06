# A1 Ünite 9 — Günlük Hayatım (geniş/şimdiki zaman: می‌ + kök + şahıs eki)
# Çalıştır: python3 tools/farsca/a1_09.py  →  data/farsca-ders/a1-09.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "a1-09",
"giris": {"baslik": "Her Gün ne Yaparım?", "cumleler": [
 ["من هر روز صبح زود بیدار می‌شوم.", "Man her ruz sobh zud bidâr mi~šavam.", "Ben her gün sabah erken uyanırım."],
 ["بعد از صبحانه به مدرسه می‌روم.", "Ba'd az sobhâne be madrese mi~ravam.", "Kahvaltıdan sonra okula giderim."],
 ["تو کتاب می‌خوانی؟", "To ketâb mi~ḫuni?", "Sen kitap okur musun?"],
 ["ما شب‌ها تلویزیون نگاه می‌کنیم.", "Mâ šabhâ televizyon negâh mi~konim.", "Biz geceleri televizyon izleriz."],
 ["آن‌ها در کارخانه کار می‌کنند.", "Ânhâ dar kârḫâne kâr mi~konand.", "Onlar fabrikada çalışırlar."],
 ["او هر شب چای می‌نوشد.", "U her šab çây mi~nûšad.", "O her gece çay içer."]]},
"gramer": {
 "baslik": "Şimdiki Zaman: می‌ + Kök + Şahıs Eki",
 "aciklama": "Farsçada şimdiki zaman, fiilin başına <span class='fa'>می‌</span> getirilerek yapılır: <span class='fa'>می‌خوانم</span> = okuyorum / okurum. Fiil kökü (mastar eksi <span class='fa'>ـن</span>) ile şahıs eki birleşir. Bu kalıp günlük alışkanlıkları da anlatır: <span class='fa'>هر روز</span> = her gün.<br><br><b>Mastar → kök:</b> <span class='fa'>خواندن → خوان</span>، <span class='fa'>رفتن → رو</span> (düzensiz، ünite 14'te), <span class='fa'>نوشیدن → نوش</span>، <span class='fa'>خوابیدن → خواب</span>.",
 "tablolar": [
  {"baslik": "Şahıs ekleri (می‌خوان-)", "satirlar": [
   ["Şahıs", "Ek", "Biçim", "Türkçe"],
   ["من", "ـم", "می‌خوانم", "okuyorum"],
   ["تو", "ـی", "می‌خوانی", "okuyorsun"],
   ["او", "ـد", "می‌خواند", "okuyor"],
   ["ما", "ـیم", "می‌خوانیم", "okuyoruz"],
   ["شما", "ـید", "می‌خوانید", "okuyorsunuz"],
   ["آن‌ها", "ـند", "می‌خوانند", "okuyorlar"]]}
 ],
 "kartlar": [
  ["می‌خوانم", "okuyorum", "می‌خوانم"],
  ["کار می‌کنم", "çalışıyorum", "کار می‌کنم"],
  ["بیدار می‌شوم", "uyanırım", "بیدار می‌شوم"],
  ["می‌خوابد", "uyur", "می‌خوابد"],
  ["چای می‌نوشیم", "çay içeriz", "چای می‌نوشیم"],
  ["هر روز", "her gün", "هر روز"]],
 "notlar": [
  "<b>Olumsuz:</b> <span class='fa'>می‌</span> yerine <span class='fa'>نمی‌</span> gelir: <span class='fa'>نمی‌خوانم</span> = okumuyorum.",
  "<b>Soru:</b> Cümle sonuna ya da başına soru kelimesi getirilir: <span class='fa'>آیا</span> ya da sadece tonla: <span class='fa'>تو کار می‌کنی؟</span> = Sen çalışıyor musun?"],
 "ornekler": [
  ["من هر روز کتاب می‌خوانم.", "Man her ruz ketâb mi~ḫânam.", "Ben her gün kitap okurum."],
  ["شما صبح‌ها چه کار می‌کنید؟", "Šomâ sobhhâ çe kâr mi~konid?", "Siz sabahları ne yaparsınız?"],
  ["ما به ورزش می‌رویم.", "Mâ be varzeš mi~ravim.", "Biz spora gideriz."],
  ["او در خانه غذا می‌پزد.", "U dar ḫâne ġazâ mi~pazad.", "O evde yemek pişirir."],
  ["من شب‌ها زود می‌خوابم.", "Man šabhâ zud mi~ḫâbam.", "Geceleri erken uyurum."],
  ["آن‌ها در پارک قدم می‌زنند.", "Ânhâ dar pârk qadam mi~zanand.", "Onlar parkta yürürler."],
  ["تو صبحانه می‌خوری؟", "To sobhâne mi~ḫori?", "Sen kahvaltı yapar mısın?"],
  ["من نمی‌دانم.", "Man nemi~dânam.", "Bilmiyorum."],
  ["ما هر هفته سینما می‌رویم.", "Mâ her hafte sinemâ mi~ravim.", "Biz her hafta sinemaya gideriz."],
  ["شما زبان فارسی یاد می‌گیرید.", "Šomâ zabân-e fârsi yâd mi~girid.", "Siz Farsça öğrenirsiniz."]]},
 "bosluk": [
  {"s": "من هر روز کتاب ___.", "c": ["می‌خوانم", "خوانده‌ام", "می‌خواهم"], "d": 0, "tr": "Ben her gün kitap okurum."},
  {"s": "تو صبح زود ___.", "c": ["بیدار می‌شوی", "بیدار شده‌ای", "بیدار شوید"], "d": 0, "tr": "Sen sabah erken uyanıyorsun."},
  {"s": "آن‌ها در کارخانه کار ___.", "c": ["می‌کنند", "کرده‌اند", "کنید"], "d": 0, "tr": "Onlar fabrikada çalışırlar."},
  {"s": "ما شب‌ها تلویزیون ___.", "c": ["نگاه می‌کنیم", "نگاه کرده‌ایم", "نگاه کنید"], "d": 0, "tr": "Biz geceleri televizyon izleriz."},
  {"s": "او هر شب چای ___.", "c": ["می‌نوشد", "نوشیده", "بنوش"], "d": 0, "tr": "O her gece çay içer."},
  {"s": "شما زبان فارسی ___.", "c": ["یاد می‌گیرید", "یاد گرفته‌اید", "یاد بگیرید"], "d": 0, "tr": "Siz Farsça öğrenirsiniz."}],
 "secim": [
  {"c": ["من کار می‌کنم.", "من کار کرد."], "d": 0, "neden": "Şimdiki zaman می‌ + kök + ـم"},
  {"c": ["ما می‌خوانیم.", "ما می‌خوانم."], "d": 0, "neden": "ما için ـیم"},
  {"c": ["آن‌ها می‌رود.", "آن‌ها می‌روند."], "d": 1, "neden": "آن‌ها için ـند"},
  {"c": ["تو می‌خورد.", "تو می‌خوری."], "d": 1, "neden": "تو için ـی"},
  {"c": ["نمی‌دانم.", "می‌نمی‌دانم."], "d": 0, "neden": "Olumsuzda نمی‌ kullanılır"},
  {"c": ["شما می‌نوشید.", "شما می‌نوشی."], "d": 0, "neden": "شما için ـید"}],
 "diyaloglar": [
  {"baslik": "Sabah Programı (Emre ve Sara)", "durum": "Sara sabah ne yaptığını anlatıyor.",
   "kisiler": {"Emre": 0, "Sara": 1}, "satirlar": [
   ["Emre", "سلام سارا! تو صبح‌ها چه کار می‌کنی؟", "Salâm Sara! To sobhhâ çe kâr mi~koni?", "Selam Sara! Sabahları ne yaparsın?"],
   ["Sara", "من زود بیدار می‌شوم و صبحانه می‌خورم.", "Man zud bidâr mi~šavam va sobhâne mi~ḫoram.", "Erken uyanırım ve kahvaltı yaparım."],
   ["Emre", "و بعد؟", "Va ba'd?", "Ya sonra?"],
   ["Sara", "بعد به مدرسه می‌روم و درس می‌خوانم.", "Ba'd be madrese mi~ravam va dars mi~ḫânam.", "Sonra okula gider ve ders çalışırım."],
   ["Emre", "پس شما شب‌ها هم درس می‌خوانید؟", "Pas šomâ šabhâ ham dars mi~ḫânid?", "O zaman geceleri de mi ders çalışıyorsun?"],
   ["Sara", "بله، اما زود می‌خوابم.", "Bale, ammâ zud mi~ḫâbam.", "Evet, ama erken uyurum."],
   ["Emre", "من هم کمی کتاب می‌خوانم و چای می‌نوشم.", "Man ham kami ketâb mi~ḫânam va çây mi~nûšam.", "Ben de biraz kitap okurum ve çay içerim."],
   ["Sara", "خوب است! ما هر روز با هم چای می‌خوریم؟", "Ḫub ast! Mâ her ruz bâ ham çây mi~ḫoram?", "Güzel! Her gün birlikte çay içelim mi?"],
   ["Emre", "بله، من هم ورزش می‌کنم، اما صبح‌ها نه.", "Bale, man ham varzeš mi~konam, ammâ sobhhâ na.", "Evet, ben de spor yaparım ama sabahları değil."],
   ["Sara", "پس عصر ورزش کن و بعد بیا.", "Pas asr varzeš kon va ba'd biyâ.", "O zaman akşam spor yap, sonra gel."],
   ["Emre", "باشد، من امشب ورزش می‌کنم و بعد زنگ می‌زنم.", "Bâšad, man emšab varzeš mi~konam va ba'd zang mi~zanam.", "Olur, ben bu akşam spor yapıp sonra arayacağım."],
   ["Sara", "خوب است. تو بعد از ورزش چه می‌خوری؟", "Ḫub ast. To ba'd az varzeš če mi~ḫori?", "Güzel. Spordan sonra ne yersin?"],
   ["Emre", "من معمولاً نان و پنیر می‌خورم و چای می‌نوشم.", "Man ma'mulan nân va panir mi~ḫoram va çây mi~nûšam.", "Genelde ekmek peynir yer ve çay içerim."],
   ["Sara", "عالی است! من هم شب‌ها همین را می‌خورم.", "Âli ast! Man ham šabhâ hamin-râ mi~ḫoram.", "Harika! Ben de geceleri aynısını yerim."]]},
  {"baslik": "Hafta İçi (Meryem ve Ali)", "durum": "Meryem ve Ali günlük işlerini karşılaştırıyor.",
   "kisiler": {"Meryem": 0, "Ali": 1}, "satirlar": [
   ["Meryem", "علی، تو کجا کار می‌کنی؟", "'Ali, to kojâ kâr mi~koni?", "Ali, sen nerede çalışıyorsun?"],
   ["Ali", "من در بیمارستان کار می‌کنم.", "Man dar bimârestân kâr mi~konam.", "Hastanede çalışırım."],
   ["Meryem", "هر روز چند ساعت کار می‌کنی؟", "Her ruz čand sâ'at kâr mi~koni?", "Her gün kaç saat çalışırsın?"],
   ["Ali", "هشت ساعت. بعد به خانه می‌روم و غذا می‌پزم.", "Hašt sâ'at. Ba'd be ḫâne mi~ravam va ġazâ mi~pazam.", "Sekiz saat. Sonra eve gider yemek pişiririm."],
   ["Meryem", "من هم بعد از کار به کتابخانه می‌روم.", "Man ham ba'd az kâr be ketâbḫâne mi~ravam.", "Ben de işten sonra kütüphaneye giderim."],
   ["Ali", "تو هفته‌ای چند بار ورزش می‌کنی؟", "To hafte'i čand bâr varzeš mi~koni?", "Haftada kaç kez spor yaparsın?"],
   ["Meryem", "سه بار. شما چطور؟", "Se bâr. Šomâ če-tor?", "Üç kez. Siz nasılsınız?"],
   ["Ali", "ما هم هر روز پیاده‌روی می‌کنیم.", "Mâ ham her ruz piyâde-ravi mi~konim.", "Biz de her gün yürüyüş yaparız."],
   ["Meryem", "عالی است! آن‌ها هم با شما می‌آیند؟", "Âli ast! Ânhâ ham bâ šomâ mi~âyand?", "Harika! Onlar da sizinle geliyor mu?"],
   ["Ali", "بله، آن‌ها همیشه با ما می‌آیند.", "Bale, ânhâ hamiše bâ mâ mi~âyand.", "Evet, onlar her zaman bizimle gelir."],
   ["Meryem", "پس فردا همه با هم به پارک می‌رویم؟", "Pas fardâ hame bâ ham be pârk mi~ravim?", "O zaman yarın hep birlikte parka gidelim mi?"],
   ["Ali", "بله، من فردا کتاب‌هایم را هم می‌برم.", "Bale, man fardâ ketâb-hâyam-râ ham mi~baram.", "Evet, yarın kitaplarımı da götürürüm."],
   ["Meryem", "خوب است! من یک کیک کوچک درست می‌کنم.", "Ḫub ast! Man yek keyk-e kučak doros mi~konam.", "Güzel! Ben küçük bir kek yaparım."],
   ["Ali", "عالی است. تا فردا!", "Âli ast. Tâ fardâ!", "Harika. Yarına görüşürüz!"]]}
 ],
 "esle": [
  ["شما صبح‌ها چه می‌کنید؟", "ما صبحانه می‌خوریم."],
  ["او کجا کار می‌کند؟", "او در بیمارستان کار می‌کند."],
  ["تو هر روز ورزش می‌کنی؟", "بله، هر روز ورزش می‌کنم."],
  ["آن‌ها شب‌ها کجا می‌روند؟", "آن‌ها به سینما می‌روند."],
  ["چای می‌نوشی؟", "نه، من قهوه می‌نوشم."],
  ["شما زبان فارسی یاد می‌گیرید؟", "بله، ما هر هفته یاد می‌گیریم."]],
 "okuma": {"baslik": "Bir Şehirli Ailenin Günü", "baslikTr": "Şehirli Bir Ailenin Günü", "paragraflar": [
  ["در یک خانه‌ی کوچک در شهر، خانواده‌ی رضایی هر روز صبح زود بیدار می‌شود. مادر، فاطمه، اول چای را دم می‌کند و بعد نان و پنیر را روی میز می‌گذارد. پدر، حسن، کمی بعد از آشپزخانه بیرون می‌آید و روزنامه را می‌خواند.",
   "Şehirdeki küçük bir evde Rızâyî ailesi her sabah erken uyanır. Anne Fâtime önce çayı demler, sonra ekmek ve peyniri masaya koyar. Baba Hasan biraz sonra mutfaktan çıkar ve gazeteyi okur."],
  ["بچه‌ها، امیر و نیلوفر، بعد از صبحانه به مدرسه می‌روند. امیر همیشه پیاده می‌رود، اما نیلوفر با دوچرخه می‌رود. آن‌ها عصرها با هم درس می‌خوانند و شب‌ها کمی تلویزیون می‌بینند.",
   "Çocuklar Emir ve Nilüfer kahvaltıdan sonra okula gider. Emir her zaman yürür, ama Nilüfer bisikletle gider. Akşamları birlikte ders çalışır, geceleri biraz televizyon izlerler."],
  ["مادر در یک کارخانه‌ی نساجی کار می‌کند. او هفته‌ای پنج روز سر کار می‌رود و عصرها برای خانواده غذا می‌پزد. پدر در یک فروشگاه کتاب کار می‌کند و هر شب کتاب‌های تازه را مرتب می‌کند.",
   "Anne bir dokuma fabrikasında çalışır. Haftada beş gün işe gider ve akşamları aile için yemek pişirir. Baba bir kitapçıda çalışır ve her gece yeni kitapları düzenler."],
  ["جمعه‌ها خانواده به پارک می‌روند. آن‌ها آنجا قدم می‌زنند، نان می‌خورند و به پرنده‌ها دانه می‌دهند. نیلوفر دفترش را با خود می‌برد و نقاشی می‌کند، و امیر توپ بازی می‌کند.",
   "Cumaları aile parka gider. Orada yürürler, ekmek yerler ve kuşlara yem verirler. Nilüfer defterini yanında götürür ve resim yapar, Emir ise top oynar."],
  ["شب‌ها همه‌ی خانواده دور میز جمع می‌شوند. آن‌ها دربارهٔ روزشان حرف می‌زنند و بعد می‌خوابند. فاطمه می‌گوید: «زندگی ساده است، اما من آن را دوست دارم.»",
   "Geceleri aile sofrada toplanır. Günleri hakkında konuşur ve sonra uyurlar. Fâtime der ki: «Hayat sade, ama ben bunu seviyorum.»"]
 ], "sorular": [
  {"s": "خانواده‌ی رضایی هر روز کی بیدار می‌شود؟", "tr": "Rızâyî ailesi her gün ne zaman uyanır?", "c": ["صبح زود", "نیمه‌شب", "عصر"], "d": 0},
  {"s": "امیر به مدرسه چگونه می‌رود؟", "tr": "Emir okula nasıl gider?", "c": ["پیاده", "با دوچرخه", "با اتوبوس"], "d": 0},
  {"s": "مادر در کجا کار می‌کند؟", "tr": "Anne nerede çalışır?", "c": ["کارخانه‌ی نساجی", "کتابخانه", "بیمارستان"], "d": 0},
  {"s": "نیلوفر جمعه‌ها چه می‌کند؟", "tr": "Nilüfer cumaları ne yapar?", "c": ["نقاشی می‌کند", "توپ بازی می‌کند", "درس نمی‌خواند"], "d": 0},
  {"s": "فاطمه چه می‌گوید؟", "tr": "Fâtime ne der?", "c": ["زندگی ساده است", "خانه خیلی بزرگ است", "کار سخت است"], "d": 0}]},
 "kur": [
  {"tr": "Ben her gün kitap okurum.", "parca": ["من", "هر روز", "کتاب می‌خوانم."], "sahte": ["کتاب‌ها", "هستم."]},
  {"tr": "Biz geceleri televizyon izleriz.", "parca": ["ما شب‌ها", "تلویزیون", "نگاه می‌کنیم."], "sahte": ["تلویزیونی", "هستیم."]},
  {"tr": "Onlar fabrikada çalışırlar.", "parca": ["آن‌ها", "در کارخانه", "کار می‌کنند."], "sahte": ["کارخانه‌ها", "کارم."]},
  {"tr": "O her gece çay içer.", "parca": ["او", "هر شب", "چای می‌نوشد."], "sahte": ["چای‌هایش", "می‌نوشم."]}],
 "kelimeler": [
  {"k": "نان", "ok": "nân", "t": "isim", "tr": "ekmek", "tanim": "خوراکی که از آرد و آب پخته می‌شود.", "tanimTr": "Un ve sudan pişirilen, her gün yenen besin.", "ornek": "نان تازه است.", "ornekOk": "Nân tâze ast.", "ornekTr": "Ekmek taze."},
  {"k": "شب", "ok": "šab", "t": "isim", "tr": "gece", "tanim": "زمانی که هوا تاریک است و خورشید غروب کرده.", "tanimTr": "Hava karanlık olan, güneşin batmış olduğu zaman.", "ornek": "شب‌ها کتاب می‌خوانم.", "ornekOk": "Šabhâ ketâb mi~ḫânam.", "ornekTr": "Geceleri kitap okurum."},
  {"k": "بیدار", "ok": "bidâr", "t": "sıfat", "tr": "uyanık", "tanim": "کسی که خواب نیست.", "tanimTr": "Uyumayan kimse.", "ornek": "من بیدار هستم.", "ornekOk": "Man bidâr hastam.", "ornekTr": "Ben uyanığım."},
  {"k": "صبحانه", "ok": "sobhâne", "t": "isim", "tr": "kahvaltı", "tanim": "اولین وعده‌ی غذا در روز.", "tanimTr": "Günün ilk öğünü.", "ornek": "صبحانه‌ام نان و پنیر است.", "ornekOk": "Sobhâne-am nân va panir ast.", "ornekTr": "Kahvaltım ekmek ve peynir."},
  {"k": "کار", "ok": "kâr", "t": "isim", "tr": "iş", "tanim": "فعالیتی که برای زندگی و پول انجام می‌دهیم.", "tanimTr": "Geçim ve para için yaptığımız etkinlik.", "ornek": "کار من در شرکت است.", "ornekOk": "Kâr-e man dar šerkat ast.", "ornekTr": "İşim şirkette."},
  {"k": "مدرسه", "ok": "madrese", "t": "isim", "tr": "okul", "tanim": "جایی که در آن درس می‌خوانیم.", "tanimTr": "İçinde ders çalıştığımız yer.", "ornek": "مدرسه بزرگ است.", "ornekOk": "Madrese bozorg ast.", "ornekTr": "Okul büyük."},
  {"k": "درس", "ok": "dars", "t": "isim", "tr": "ders", "tanim": "چیزی که در مدرسه یاد می‌گیریم.", "tanimTr": "Okulda öğrendiğimiz şey.", "ornek": "درس امروز سخت بود.", "ornekOk": "Dars-e emruz saḫt bud.", "ornekTr": "Bugünkü ders zordu."},
  {"k": "ورزش", "ok": "varzeš", "t": "isim", "tr": "spor", "tanim": "حرکت بدن برای سلامتی.", "tanimTr": "Sağlık için bedenin hareket etmesi.", "ornek": "ورزش برای بدن خوب است.", "ornekOk": "Varzeš barây-e badan ḫub ast.", "ornekTr": "Spor vücut için iyidir."},
  {"k": "چای", "ok": "çây", "t": "isim", "tr": "çay", "tanim": "نوشیدنی داغی که از برگ گیاه درست می‌شود.", "tanimTr": "Bitki yapraklarından yapılan sıcak içecek.", "ornek": "چای داغ است.", "ornekOk": "Çây dâḡ ast.", "ornekTr": "Çay sıcak."},
  {"k": "قهوه", "ok": "qahve", "t": "isim", "tr": "kahve", "tanim": "نوشیدنی تلخی که از دانه‌ی برشته‌شده درست می‌شود.", "tanimTr": "Kavrulmuş çekirdeklerden yapılan acı içecek.", "ornek": "قهوه‌ی صبح را دوست دارم.", "ornekOk": "Qahve-ye sobh-râ dust dâram.", "ornekTr": "Sabah kahvesini seviyorum."},
  {"k": "کتابخانه", "ok": "ketâbḫâne", "t": "isim", "tr": "kütüphane", "tanim": "جایی پر از کتاب که مردم برای مطالعه به آنجا می‌روند.", "tanimTr": "İnsanların okumak için gittiği, kitapla dolu yer.", "ornek": "کتابخانه ساکت است.", "ornekOk": "Ketâbḫâne sâket ast.", "ornekTr": "Kütüphane sessiz."},
  {"k": "پارک", "ok": "pârk", "t": "isim", "tr": "park", "tanim": "فضای سبزی که مردم در آن قدم می‌زنند.", "tanimTr": "İnsanların yürüdüğü yeşil alan.", "ornek": "پارک نزدیک خانه است.", "ornekOk": "Pârk nazdik-e ḫâne ast.", "ornekTr": "Park evin yakınında."},
  {"k": "سینما", "ok": "sinemâ", "t": "isim", "tr": "sinema", "tanim": "جایی که فیلم نشان می‌دهند.", "tanimTr": "Film gösterilen yer.", "ornek": "سینما امشب باز است.", "ornekOk": "Sinemâ emšabbâz ast.", "ornekTr": "Sinema bu gece açık."},
  {"k": "شام", "ok": "šâm", "t": "isim", "tr": "akşam yemeği", "tanim": "وعده‌ی غذایی که شب خورده می‌شود.", "tanimTr": "Geceleyin yenen öğün.", "ornek": "شام آماده است.", "ornekOk": "Šâm âmâde ast.", "ornekTr": "Akşam yemeği hazır."},
  {"k": "هفته", "ok": "hafte", "t": "isim", "tr": "hafta", "tanim": "هفت روز پشت سر هم.", "tanimTr": "Art arda yedi gün.", "ornek": "این هفته سخت است.", "ornekOk": "In hafte saḫt ast.", "ornekTr": "Bu hafta zor."},
  {"k": "عصر", "ok": "asr", "t": "isim", "tr": "akşamüstü, öğleden sonra", "tanim": "بعد از ظهر تا غروب آفتاب.", "tanimTr": "Öğleden sonradan güneş batımına kadar.", "ornek": "عصر به خانه می‌روم.", "ornekOk": "Asr be ḫâne mi~ravam.", "ornekTr": "Akşamüstü eve giderim."},
  {"k": "جمعه", "ok": "joma'e", "t": "isim", "tr": "cuma", "tanim": "روز ششم هفته‌ی ایرانی.", "tanimTr": "İran haftasında altıncı gün.", "ornek": "جمعه‌ها تعطیل هستیم.", "ornekOk": "Joma'e-hâ ta'til hastim.", "ornekTr": "Cumaları tatilde oluruz."},
  {"k": "بعد", "ok": "ba'd", "t": "zarf", "tr": "sonra", "tanim": "پس از چیزی یا زمانی دیگر.", "tanimTr": "Bir şeyden ya da zamandan sonra.", "ornek": "بعد از کار می‌خوابم.", "ornekOk": "Ba'd az kâr mi~ḫâbam.", "ornekTr": "İşten sonra uyurum."},
  {"k": "دوچرخه", "ok": "dučarḫe", "t": "isim", "tr": "bisiklet", "tanim": "وسیله‌ای با دو چرخ که با پا می‌رانیم.", "tanimTr": "Ayakla sürdüğümüz iki tekerlekli araç.", "ornek": "دوچرخه‌ی من نو است.", "ornekOk": "Dučarḫe-ye man nu ast.", "ornekTr": "Bisikletim yeni."},
  {"k": "ناهار", "ok": "nâhâr", "t": "isim", "tr": "öğle yemeği", "tanim": "وعده‌ی غذایی که ظهر خورده می‌شود.", "tanimTr": "Öğlen yenen öğün.", "ornek": "ناهار حاضر است.", "ornekOk": "Nâhâr hâzer ast.", "ornekTr": "Öğle yemeği hazır."}
 ],
 "hikaye": {"baslik": "Bir Gün Böyle Geçer", "baslikTr": "Bir Gün Böyle Geçer", "paragraflar": [
  ["من هر روز صبح زود بیدار می‌شوم. اول صبحانه می‌خورم و بعد به مدرسه می‌روم. مدرسه‌ی من نزدیک پارک است و من همیشه پیاده می‌روم، اما برادرم با دوچرخه می‌رود. در کلاس درس می‌خوانم و با دوستانم حرف می‌زنم.",
   "Her gün sabah erken uyanırım. Önce kahvaltı yaparım, sonra okula giderim. Okulum parka yakın ve ben her zaman yürüyerek giderim, ama kardeşim bisikletle gider. Sınıfta ders çalışır, arkadaşlarımla konuşurum."],
  ["ظهر، ما در کافه‌ی مدرسه ناهار می‌خوریم. دوستم سارا همیشه قهوه می‌نوشد، اما من چای را ترجیح می‌دهم. بعد از ناهار، ما درس زبان فارسی داریم. استاد با صدای بلند می‌خواند و ما با او تکرار می‌کنیم.",
   "Öğlen okulun kafesinde öğle yemeği yeriz. Arkadaşım Sara her zaman kahve içer, ama ben çayı tercih ederim. Öğle yemeğinden sonra Farsça dersimiz var. Hoca yüksek sesle okur ve biz onu tekrar ederiz."],
  ["عصرها به کتابخانه می‌روم. آنجا ساکت است و من می‌توانم بدون سروصدا کار کنم. کتاب‌های زیادی روی قفسه‌ها هست. گاهی یک کتاب جدید پیدا می‌کنم و تا شب آن را می‌خوانم.",
   "Akşamüstü kütüphaneye giderim. Orası sessizdir ve gürültü olmadan çalışabilirim. Raflarda çok sayıda kitap var. Bazen yeni bir kitap bulurum ve geceye kadar okurum."],
  ["شب‌ها به خانه برمی‌گردم و با خانواده شام می‌خورم و نان تازه را دوست دارم. پدرم در شرکت کار می‌کند و مادرم در بیمارستان. ما بعد از شام کمی تلویزیون نگاه می‌کنیم و در مورد روزمان حرف می‌زنیم.",
   "Geceleri eve dönerim ve ailemle akşam yemeği yerim ve taze ekmeği severim. Babam şirkette, annem hastanede çalışır. Akşam yemeğinden sonra biraz televizyon izleriz ve günümüz hakkında konuşuruz."],
  ["روز جمعه، ورزش برای بدن خوب است؛ پس من و دوستانم به پارک می‌رویم. ما فوتبال بازی می‌کنیم و بعد کنار درخت می‌نشینیم. گاهی هم به سینما می‌رویم و فیلم می‌بینیم. این‌ها کارهای مورد علاقه‌ی من هستند.",
   "Cuma günü, spor vücut için iyidir; bu yüzden arkadaşlarımla parka gideriz. Futbol oynarız ve sonra bir ağacın altına otururuz. Bazen sinemaya da gideriz ve film izleriz. Bunlar benim en sevdiğim şeylerdir."],
  ["هر هفته یکشنبه‌ها و سه‌شنبه‌ها بعد از مدرسه، برای ناهار به خانه‌ی مادربزرگم می‌روم. او همیشه برای ما غذای خوشمزه‌ای درست می‌کند و تا عصر با هم گپ می‌زنیم. گاهی او از زمان جوانی‌اش تعریف می‌کند و من با دقت گوش می‌دهم. بعد از آن، کمی در باغ قدم می‌زنیم و من برای او گل‌های رنگی را نشان می‌دهم. آن روزها برایم خیلی شیرین است.",
   "Her hafta pazar ve salı günleri okuldan sonra büyükannemin evine öğle yemeğine giderim. O bizim için her zaman lezzetli bir yemek yapar ve akşamüstüne kadar sohbet ederiz. Bazen gençlik yıllarını anlatır ve ben dikkatle dinlerim. Ondan sonra bahçede biraz yürürüz ve ben ona renkli çiçekleri gösteririm. O günler benim için çok tatlıdır."],
  ["هفته‌ی گذشته، معلم ما گفت که هر کس باید یک کتاب کوتاه بخواند و دربارهٔ آن بنویسد. من کتاب کوچکی دربارهٔ پرندگان را انتخاب کردم. هر شب بعد از شام، ده صفحه از آن را می‌خوانم و چیزهای جالب را در دفترم یادداشت می‌کنم. فردا کتابم را به کلاس می‌برم و آن را به دوستانم نشان می‌دهم.",
   "Geçen hafta öğretmenimiz herkesin kısa bir kitap okuyup onun hakkında yazması gerektiğini söyledi. Ben kuşlar hakkında küçük bir kitap seçtim. Her gece akşam yemeğinden sonra ondan on sayfa okurum ve ilginç şeyleri defterime not ederim. Yarın kitabımı sınıfa götürüp arkadaşlarıma gösteririm."],
  ["قبل از خواب، کمی می‌نویسم و روزم را مرور می‌کنم. هر روز چیز تازه‌ای یاد می‌گیرم. من شب‌ها زود می‌خوابم، چون صبح زود باید بیدار شوم. این زندگیِ منظم را دوست دارم.",
   "Uykudan önce biraz yazarım ve gününü gözden geçiririm. Her gün yeni bir şey öğrenirim. Geceleri erken uyurum, çünkü sabah erken uyanmalıyım. Bu düzenli hayatı seviyorum."]
 ], "sorular": [
  {"s": "راوی صبح‌ها اول چه می‌خورد؟", "tr": "Anlatıcı sabahları önce ne yer?", "c": ["صبحانه", "ناهار", "شام"], "d": 0},
  {"s": "راوی به مدرسه چگونه می‌رود؟", "tr": "Anlatıcı okula nasıl gider?", "c": ["پیاده", "با اتوبوس", "با ماشین"], "d": 0},
  {"s": "سارا همیشه چه می‌نوشد؟", "tr": "Sara her zaman ne içer?", "c": ["قهوه", "چای", "آب"], "d": 0},
  {"s": "عصرها راوی به کجا می‌رود؟", "tr": "Anlatıcı akşamüstleri nereye gider?", "c": ["کتابخانه", "سینما", "پارک"], "d": 0},
  {"s": "پدر راوی کجا کار می‌کند؟", "tr": "Anlatıcının babası nerede çalışır?", "c": ["شرکت", "مدرسه", "بیمارستان"], "d": 0},
  {"s": "آخر هفته راوی و دوستانش چه می‌کنند؟", "tr": "Anlatıcı ve arkadaşları hafta sonu ne yapar?", "c": ["به پارک می‌روند", "درس می‌خوانند", "کار می‌کنند"], "d": 0},
  {"s": "راوی چرا شب‌ها زود می‌خوابد؟", "tr": "Anlatıcı geceleri neden erken uyur?", "c": ["چون صبح زود باید بیدار شود", "چون خسته است", "چون تلویزیون خراب است"], "d": 0}],
  "ozet": {"tr": "Anlatıcı bir gününü; okula gidişini, kütüphanedeki vaktini ve ailesiyle akşamını anlatıyor.", "parca": ["من", "هر روز", "کار می‌کنم", "و کتاب می‌خوانم."], "sahte": ["کارها", "هستیم."]}}
}

if __name__ == "__main__":
    yaz(U)
