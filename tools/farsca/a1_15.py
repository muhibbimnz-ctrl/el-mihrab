# A1 Ünite 15 — Boş Zaman (belirtili nesne «را»: کتاب را می‌خوانم · را ile zamirler: مرا، تو را)
# Çalıştır: python3 tools/farsca/a1_15.py  →  data/farsca-ders/a1-15.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "a1-15",
"giris": {"baslik": "Boş Zamanlarımız", "cumleler": [
 ["من فیلم را دوست دارم.", "Man film-râ dust dârâm.", "Filmi severim."],
 ["او موسیقی را گوش می‌کند.", "U musiqi-râ guš mi~konad.", "O müziği dinler."],
 ["ما شطرنج بازی می‌کنیم.", "Mâ šatranj bâzi mi~konim.", "Biz satranç oynarız."],
 ["تو نقاشی می‌کشی؟", "To naqqâši mi~keši?", "Sen resim yapar mısın?"],
 ["آن‌ها مرا به جشن دعوت کردند.", "Ânhâ-marâ be jašn da'vat kardand.", "Beni şenliğe davet ettiler."],
 ["ما تو را دیدیم.", "Mâ to-râ didim.", "Seni gördük."]]},
"gramer": {
 "baslik": "Belirtili Nesne «را» ve Zamirlerle Kullanımı",
 "aciklama": "Belirli bir nesne (kitabı، filmi، ...) fiilden önce <span class='fa'>را</span> ile gösterilir: <span class='fa'>کتاب را می‌خوانم</span> = kitabı okuyorum. Belirsiz bir nesne için <span class='fa'>را</span> kullanılmaz: <span class='fa'>کتاب می‌خوانم</span> = kitap okuyorum.<br><br>Zamirlerle birleşik biçimler vardır: <span class='fa'>مرا</span> (beni)، <span class='fa'>تو را</span> (seni)، <span class='fa'>او را</span> (onu)، <span class='fa'>ما را</span> (bizi)، <span class='fa'>شما را</span> (sizi)، <span class='fa'>آن‌ها را</span> (onları).",
 "tablolar": [
  {"baslik": "را ile zamirler", "satirlar": [
   ["Zamir", "را ile", "Türkçe"],
   ["من", "مرا", "beni"],
   ["تو", "تو را", "seni"],
   ["او", "او را", "onu"],
   ["ما", "ما را", "bizi"],
   ["شما", "شما را", "sizi"],
   ["آن‌ها", "آن‌ها را", "onları"]]}
 ],
 "kartlar": [
  ["فیلم را دوست دارم", "filmi severim", "فیلم را دوست دارم"],
  ["موسیقی را گوش می‌کنم", "müziği dinlerim", "موسیقی را گوش می‌کنم"],
  ["مرا دیدی؟", "beni gördün mü?", "مرا دیدی؟"],
  ["تو را دعوت می‌کنم", "seni davet ediyorum", "تو را دعوت می‌کنم"],
  ["شطرنج بازی می‌کنیم", "satranç oynarız", "شطرنج بازی می‌کنیم"],
  ["نقاشی می‌کشد", "resim yapar", "نقاشی می‌کشد"]],
 "notlar": [
  "<b>Ne zaman «را»:</b> Tanıdık ya da belli bir nesneyse <span class='fa'>را</span> gelir: <span class='fa'>این کتاب را</span>. Genel anlamda ise gelmez: <span class='fa'>کتاب می‌خرم</span>.",
  "<b>Zamir + را:</b> Zamirler <span class='fa'>را</span> ile birleşir ve bazen kısalır: <span class='fa'>مرا</span> = beni، <span class='fa'>تو را</span> = seni."],
 "ornekler": [
  ["من کتاب را می‌خوانم.", "Man ketâb-râ mi~ḫânam.", "Kitabı okuyorum."],
  ["او مرا به جشن دعوت کرد.", "U marâ be jašn da'vat kard.", "O beni şenliğe davet etti."],
  ["ما موسیقی را دوست داریم.", "Mâ musiqi-râ dust dârim.", "Müziği severiz."],
  ["آیا فیلم را دیدی؟", "Âyâ film-râ didi?", "Filmi gördün mü?"],
  ["تو را فردا می‌بینم.", "To-râ fardâ mi~binam.", "Seni yarın görürüm."],
  ["آن‌ها شطرنج بازی می‌کنند.", "Ânhâ šatranj bâzi mi~konand.", "Onlar satranç oynarlar."],
  ["شما را دوست دارم.", "Šomâ-râ dust dârâm.", "Sizi seviyorum."],
  ["او نقاشی را دوست دارد.", "U naqqâši-râ dust dârad.", "O resmi sever."],
  ["ورزش را فراموش نکن.", "Varzeš-râ farâmuš nakon.", "Sporu unutma."],
  ["من بازی را تماشا می‌کنم.", "Man bâzi-râ tamâšâ mi~konam.", "Oyunu izlerim."]]},
 "bosluk": [
  {"s": "من فیلم ___ دوست دارم.", "c": ["را", "به", "با"], "d": 0, "tr": "Filmi severim."},
  {"s": "او مرا ___ دعوت کرد.", "c": ["به جشن", "جشن را", "جشن"], "d": 0, "tr": "O beni şenliğe davet etti."},
  {"s": "ما شطرنج ___ می‌کنیم.", "c": ["بازی", "را", "به"], "d": 0, "tr": "Biz satranç oynarız."},
  {"s": "تو ___ می‌بینم.", "c": ["را", "با", "به"], "d": 0, "tr": "Seni görüyorum."},
  {"s": "آیا کتاب ___ خواندی؟", "c": ["را", "به", "از"], "d": 0, "tr": "Kitabı okudun mu?"},
  {"s": "آن‌ها ___ گوش می‌کنند.", "c": ["موسیقی را", "موسیقی", "را موسیقی"], "d": 0, "tr": "Onlar müziği dinler."}],
 "secim": [
  {"c": ["کتاب را می‌خوانم.", "کتاب می‌خوانم را."], "d": 0, "neden": "Belirtili nesneden sonra را"},
  {"c": ["مرا دیدی.", "من را دیدی."], "d": 0, "neden": "Zamir ile مرا"},
  {"c": ["ورزش می‌کنم.", "ورزش را می‌کنم."], "d": 0, "neden": "Genel nesne için را yok"},
  {"c": ["تو را دعوت کردم.", "تو مرا دعوت کردم."], "d": 0, "neden": "Nesne ile تو را"},
  {"c": ["او فیلم را دیده.", "او فیلم دیده."], "d": 0, "neden": "Belirli filmde را"},
  {"c": ["ما را دیدند.", "ما مرا دیدند."], "d": 0, "neden": "ما için ما را"}],
 "diyaloglar": [
  {"baslik": "Hafta Sonu Planı (Emre ve Sara)", "durum": "Emre ve Sara hafta sonu ne yapacaklarını konuşuyor.",
   "kisiler": {"Emre": 0, "Sara": 1}, "satirlar": [
   ["Emre", "سارا، فیلم جدید را دیدی؟", "Sara, film-e jadid-râ didi?", "Sara, yeni filmi gördün mü?"],
   ["Sara", "نه، اما موسیقی‌اش را گوش کردم.", "Na, ammâ musiqi-aš-râ guš kardam.", "Hayır, ama müziğini dinledim."],
   ["Emre", "پس با من بیا سینما.", "Pas bâ man biyâ sinemâ.", "O zaman benimle sinemaya gel."],
   ["Sara", "باشد. تو را کجا ببینم؟", "Bâšad. To-râ kojâ bebinam?", "Olur. Seni nerede göreyim?"],
   ["Emre", "جلوی پارک. ساعت پنج.", "Jelo-ye pârk. Sâ'at-e panj.", "Parkın önünde. Saat beşte."],
   ["Sara", "خوب است. بعد از آن شطرنج بازی کنیم؟", "Ḫub ast. Ba'd az ân šatranj bâzi konim?", "Güzel. Ondan sonra satranç oynayalım mı?"],
   ["Emre", "بله، تو را همیشه می‌برم.", "Bale, to-râ hamiše mi~barâm.", "Evet, seni hep yenerim."],
   ["Sara", "ببین، من بازی را خوب بلدم!", "Bebin, man bâzi-râ ḫub balad-am!", "Bak, ben oyunu iyi biliyorum!"],
   ["Emre", "پس نقاشی هم بکش، سارا.", "Pas naqqâši ham bekeš, Sara.", "O zaman resim de yap, Sara."],
   ["Sara", "نقاشی را بعد از فیلم می‌کشم.", "Naqqâši-râ ba'd az film mi~kešam.", "Resmi filmden sonra yaparım."],
   ["Emre", "عالی است. مرا هم دعوت کن!", "Âli ast. Marâ ham da'vat kon!", "Harika. Beni de davet et!"],
   ["Sara", "حتماً. تو را هم دعوت می‌کنم.", "Hatmân. To-râ ham da'vat mi~konam.", "Mutlaka. Seni de davet ederim."],
   ["Emre", "پس تا ساعت پنج!", "Pas tâ sâ'at-e panj!", "O zaman saat beşe kadar!"],
   ["Sara", "خداحافظ، امره!", "Ḫodâḥâfez, Emre!", "Hoşça kal, Emre!"]]},
  {"baslik": "Kitap Kulübü (Meryem ve Ali)", "durum": "Meryem ve Ali boş zamanlarında ne yaptıklarını anlatıyor.",
   "kisiler": {"Meryem": 0, "Ali": 1}, "satirlar": [
   ["Meryem", "علی، وقت آزاد را چه کار می‌کنی؟", "'Ali, vaqt-e âzâd-râ če kâr mi~koni?", "Ali, boş zamanında ne yaparsın?"],
   ["Ali", "موسیقی را گوش می‌کنم و گاهی گیتار می‌زنم.", "Musiqi-râ guš mi~konam va gâhi gitâr mi~zanam.", "Müzik dinlerim ve bazen gitar çalarım."],
   ["Meryem", "گیتار را از کجا یاد گرفتی؟", "Gitâr-râ az kojâ yâd gereftî?", "Gitarı nereden öğrendin?"],
   ["Ali", "از یک دوست. او مرا آموزش داد.", "Az yek dust. U marâ âmuzeš dâd.", "Bir arkadaştan. O bana öğretti."],
   ["Meryem", "من عکاسی را دوست دارم.", "Man 'akkâsi-râ dust dârâm.", "Ben fotoğrafçılığı severim."],
   ["Ali", "عکس‌هایت را دیدم، خیلی زیبا بودند!", "'Aks-hâyat-râ didam, ḫeyli zibâ budand!", "Fotoğraflarını gördüm, çok güzeldiler!"],
   ["Meryem", "ممنون. تو هم باید تماشا کنی.", "Mamnun. To ham bâyad tamâšâ koni.", "Teşekkürler. Sen de izlemelisin."],
   ["Ali", "تو را به گردش دعوت می‌کنم.", "To-râ be gardeš da'vat mi~konam.", "Seni bir geziye davet ediyorum."],
   ["Meryem", "خوب است! کجا می‌رویم؟", "Ḫub ast! Kojâ mi~ravim?", "Güzel! Nereye gidiyoruz?"],
   ["Ali", "به کوه. آنجا عکس می‌گیریم.", "Be kuh. Ânjâ 'aks mi~girim.", "Dağa. Orada fotoğraf çekeriz."],
   ["Meryem", "پس دوربین را بردار.", "Pas durbin-râ bebar.", "O zaman kameranı al."],
   ["Ali", "حتماً. فوتبال هم بازی می‌کنیم؟", "Hatmân. Futbâl ham bâzi mi~konim?", "Mutlaka. Futbol da oynayalım mı?"],
   ["Meryem", "نه، من والیبال را دوست دارم.", "Na, man vâlibâl-râ dust dârâm.", "Hayır, ben voleybolu severim."],
   ["Ali", "پس والیبال هم بازی کنیم.", "Pas vâlibâl ham bâzi konim.", "O zaman voleybol da oynayalım."]]}
 ],
 "esle": [
  ["تو فیلم را دیدی؟", "نه، فیلم را ندیدم."],
  ["او مرا دعوت کرد؟", "بله، او شما را دعوت کرد."],
  ["شطرنج بازی می‌کنی؟", "بله، شطرنج را دوست دارم."],
  ["موسیقی را گوش می‌کنی؟", "بله، هر روز موسیقی را گوش می‌کنم."],
  ["آن‌ها را دیدی؟", "بله، آن‌ها را دیدم."],
  ["کتاب را خواندی؟", "بله، کتاب را خواندم."]],
 "okuma": {"baslik": "Boş Zamanlarımız", "baslikTr": "Boş Zamanlarımız", "paragraflar": [
  ["در خانه‌ی ما هر کس سرگرمی‌ای دارد. پدر هر جمعه کتاب تاریخ را می‌خواند و مادر نقاشی می‌کشد. من موسیقی را گوش می‌کنم و گاهی با دوستانم شطرنج بازی می‌کنم.",
   "Bizim evde herkesin bir hobisi var. Baba her cuma tarih kitabını okur, anne resim yapar. Ben müzik dinlerim ve bazen arkadaşlarımla satranç oynarım."],
  ["مادر می‌گوید نقاشی به او آرامش می‌دهد. او تابلوهای کوچکی می‌کشد و آن‌ها را روی دیوار آشپزخانه می‌گذارد. همه‌ی ما آن‌ها را تماشا می‌کنیم و درباره‌ی رنگ‌هایشان حرف می‌زنیم.",
   "Anne resmin ona huzur verdiğini söyler. Küçük tablolar yapar ve onları mutfak duvarına asar. Hepimiz onları izler ve renkleri hakkında konuşuruz."],
  ["امیر، برادر کوچک‌ترم، فوتبال را دوست دارد. او هر روز بعد از مدرسه به پارک می‌رود. مادر او را به زمین بازی می‌برد و منتظر می‌ماند تا تمام شود. او می‌گوید: «تو را دوست دارم، اما بازی را بیشتر دوست دارم!»",
   "Küçük kardeşim Emir futbolu sever. Her gün okuldan sonra parka gider. Anne onu oyun sahasına götürür ve bitene kadar bekler. Der ki: «Seni seviyorum, ama oyunu daha çok seviyorum!»"],
  ["پدربزرگ هم هر هفته مرا به کتاب‌فروشی می‌برد. ما کتاب‌های قدیمی را ورق می‌زنیم و درباره‌ی شعرها حرف می‌زنیم. او می‌گوید که خواندن کتاب مثل سفر کردن است، بدون بلیط.",
   "Büyükbabam da her hafta beni kitapçıya götürür. Eski kitapları karıştırır ve şiirler hakkında konuşuruz. Der ki, kitap okumak biletsiz bir yolculuk gibidir."],
  ["در تعطیلات آخر هفته، ما به کوه می‌رویم. گاهی عکس می‌گیریم و گاهی فقط در طبیعت قدم می‌زنیم. این گردش‌ها باعث می‌شوند همه‌ی ما بیشتر به هم نزدیک شویم.",
   "Hafta sonu tatillerinde dağa gideriz. Bazen fotoğraf çekeriz, bazen de doğada sadece yürürüz. Bu geziler hepimizi birbirimize daha yakın kılar."]
 ], "sorular": [
  {"s": "راوی در وقت آزادش چه می‌کند؟", "tr": "Anlatıcı boş zamanında ne yapar?", "c": ["موسیقی گوش می‌کند", "در بازار کار می‌کند", "می‌خوابد"], "d": 0},
  {"s": "مادر در خانه چه کاری را دوست دارد؟", "tr": "Anne evde hangi işi sever?", "c": ["نقاشی کردن", "ماهی گرفتن", "رانندگی"], "d": 0},
  {"s": "امیر هر روز بعد از مدرسه کجا می‌رود؟", "tr": "Emir her gün okuldan sonra nereye gider?", "c": ["پارک", "کتابخانه", "سینما"], "d": 0},
  {"s": "پدربزرگ خواندن کتاب را به چه چیزی تشبیه می‌کند؟", "tr": "Büyükbaba kitap okumayı neye benzetir?", "c": ["سفر بدون بلیط", "کار سخت", "خواب شیرین"], "d": 0},
  {"s": "گردش‌های آخر هفته چه اثری دارند؟", "tr": "Hafta sonu gezilerinin etkisi nedir?", "c": ["خانواده را به هم نزدیک‌تر می‌کنند", "خانواده را جدا می‌کنند", "هیچ اثری ندارند"], "d": 0}]},
 "kur": [
  {"tr": "Filmi severim.", "parca": ["من", "فیلم را", "دوست دارم."], "sahte": ["فیلم‌ها", "هستم."]},
  {"tr": "O beni davet etti.", "parca": ["او", "مرا", "دعوت کرد."], "sahte": ["مرا دعوت‌ها", "هستم."]},
  {"tr": "Seni yarın görürüm.", "parca": ["تو را", "فردا", "می‌بینم."], "sahte": ["فردا را", "هستم."]},
  {"tr": "Müziği dinleriz.", "parca": ["ما", "موسیقی را", "گوش می‌کنیم."], "sahte": ["موسیقی‌ها", "هستیم."]}],
 "kelimeler": [
  {"k": "فیلم", "ok": "film", "t": "isim", "tr": "film", "tanim": "داستانی که با تصویر و صدا روی پرده نشان داده می‌شود.", "tanimTr": "Görüntü ve sesle perdede gösterilen hikâye.", "ornek": "فیلم خوبی دیدم.", "ornekOk": "Film-e ḫubi didam.", "ornekTr": "İyi bir film izledim."},
  {"k": "آهنگ", "ok": "âhang", "t": "isim", "tr": "şarkı, ezgi", "tanim": "صدایی که با نظم و ریتم خوانده یا نواخته می‌شود.", "tanimTr": "Düzenli ritimle söylenen ya da çalınan ses.", "ornek": "آهنگ آرام‌بخش است.", "ornekOk": "Âhang ârâm-baḫš ast.", "ornekTr": "Müzik rahatlatıcı."},
  {"k": "نقاشی", "ok": "naqqâši", "t": "isim", "tr": "resim", "tanim": "هنری که با رنگ روی بوم یا کاغذ انجام می‌شود.", "tanimTr": "Tuval ya da kâğıt üzerine boyayla yapılan sanat.", "ornek": "نقاشی او زیباست.", "ornekOk": "Naqqâši-ye u zibâst.", "ornekTr": "Onun resmi güzel."},
  {"k": "بازی", "ok": "bâzi", "t": "isim", "tr": "oyun", "tanim": "فعالیتی که برای سرگرمی انجام می‌دهیم.", "tanimTr": "Eğlence için yaptığımız etkinlik.", "ornek": "بازی را شروع کن.", "ornekOk": "Bâzi-râ šoru' kon.", "ornekTr": "Oyunu başlat."},
  {"k": "تفریح", "ok": "tafrih", "t": "isim", "tr": "eğlence", "tanim": "کاری که برای شاد شدن انجام می‌دهیم.", "tanimTr": "Keyif almak için yapılan şey.", "ornek": "تفریح لازم است.", "ornekOk": "Tafrih lâzem ast.", "ornekTr": "Eğlence gerekli."},
  {"k": "سرگرمی", "ok": "sargarmi", "t": "isim", "tr": "hobi", "tanim": "کاری که در وقت آزاد برای لذت انجام می‌دهیم.", "tanimTr": "Boş zamanda zevk için yapılan iş.", "ornek": "سرگرمی من کتاب است.", "ornekOk": "Sargarmi-ye man ketâb ast.", "ornekTr": "Hobim kitap."},
  {"k": "شعر", "ok": "še'r", "t": "isim", "tr": "şiir", "tanim": "متنی با وزن و قافیه که احساس را بیان می‌کند.", "tanimTr": "Duyguyu ölçü ve kafiyeyle anlatan metin.", "ornek": "شعر را بخوان.", "ornekOk": "Še'r-râ bḫân.", "ornekTr": "Şiiri oku."},
  {"k": "رقص", "ok": "raqs", "t": "isim", "tr": "dans", "tanim": "حرکت موزون بدن با آهنگ.", "tanimTr": "Ezgiye uyumlu bedensel hareket.", "ornek": "رقص زیبایی بود.", "ornekOk": "Raqs-e zibâyi bud.", "ornekTr": "Dans güzeldi."},
  {"k": "گیتار", "ok": "gitâr", "t": "isim", "tr": "gitar", "tanim": "سازی با شش سیم که با دست نواخته می‌شود.", "tanimTr": "Altı telli, elle çalınan çalgı.", "ornek": "گیتار می‌زنم.", "ornekOk": "Gitâr mi~zanam.", "ornekTr": "Gitar çalıyorum."},
  {"k": "پیانو", "ok": "piyâno", "t": "isim", "tr": "piyano", "tanim": "سازی با کلیدهای سیاه و سفید.", "tanimTr": "Siyah ve beyaz tuşları olan çalgı.", "ornek": "پیانو را دوست دارم.", "ornekOk": "Piyâno-râ dust dârâm.", "ornekTr": "Piyanoyu severim."},
  {"k": "عکاسی", "ok": "akkâsi", "t": "isim", "tr": "fotoğrafçılık", "tanim": "گرفتن عکس با دوربین.", "tanimTr": "Kamerayla fotoğraf çekme.", "ornek": "عکاسی یاد می‌گیرم.", "ornekOk": "Akkâsi yâd mi~girem.", "ornekTr": "Fotoğrafçılık öğreniyorum."},
  {"k": "تماشا", "ok": "tamâşâ", "t": "isim", "tr": "seyretme", "tanim": "با دقت نگاه کردن به چیزی.", "tanimTr": "Bir şeye dikkatle bakma.", "ornek": "تماشا کردن زیباست.", "ornekOk": "Tamâşâ kardan zibâst.", "ornekTr": "Seyretmek güzel."},
  {"k": "گردش", "ok": "gardeš", "t": "isim", "tr": "gezinti", "tanim": "رفتن برای تفریح به جایی.", "tanimTr": "Eğlence için bir yere gitme.", "ornek": "گردش خوب بود.", "ornekOk": "Gardeš ḫub bud.", "ornekTr": "Gezinti iyiydi."},
  {"k": "استراحت", "ok": "esterâḥat", "t": "isim", "tr": "dinlenme", "tanim": "آرام گرفتن بعد از کار.", "tanimTr": "İşten sonra dinlenmek.", "ornek": "استراحت کن.", "ornekOk": "Esterâḥat kon.", "ornekTr": "Dinlen."},
  {"k": "شطرنج", "ok": "šatranj", "t": "isim", "tr": "satranç", "tanim": "بازی فکری با مهره‌های سیاه و سفید.", "tanimTr": "Siyah ve beyaz taşlarla oynanan zekâ oyunu.", "ornek": "شطرنج بازی می‌کنم.", "ornekOk": "Šatranj bâzi mi~konam.", "ornekTr": "Satranç oynuyorum."},
  {"k": "فوتبال", "ok": "futbâl", "t": "isim", "tr": "futbol", "tanim": "ورزش گروهی با توپ.", "tanimTr": "Topla oynanan takım sporu.", "ornek": "فوتبال دوست دارم.", "ornekOk": "Futbâl dust dârâm.", "ornekTr": "Futbolu severim."},
  {"k": "والیبال", "ok": "vâlibâl", "t": "isim", "tr": "voleybol", "tanim": "بازی با توپ و تور که با دست زده می‌شود.", "tanimTr": "Ağ üzerinden elle vurularak oynanan top oyunu.", "ornek": "والیبال بازی کردیم.", "ornekOk": "Vâlibâl bâzi kardim.", "ornekTr": "Voleybol oynadık."},
  {"k": "جشن", "ok": "jašn", "t": "isim", "tr": "şenlik", "tanim": "مراسم شاد برای یک مناسبت.", "tanimTr": "Bir kutlama için neşeli tören.", "ornek": "جشن تولد داریم.", "ornekOk": "Jašn-e tavallod dârim.", "ornekTr": "Doğum günü kutlamamız var."},
  {"k": "قدم‌زدن", "ok": "qadam-zadan", "t": "fiil", "tr": "yürüyüş yapmak", "tanim": "آهسته راه رفتن برای تفریح.", "tanimTr": "Eğlence için ağır ağır yürümek.", "ornek": "در پارک قدم می‌زنم.", "ornekOk": "Dar pârk qadam mi~zanam.", "ornekTr": "Parkta yürüyüş yaparım."},
  {"k": "دعوت‌نامه", "ok": "da'vatnâme", "t": "isim", "tr": "davetiye", "tanim": "کارتی که برای دعوت کسی به مراسم داده می‌شود.", "tanimTr": "Birini bir törene çağırmak için verilen kart.", "ornek": "دعوت‌نامه‌ام را گرفتم.", "ornekOk": "Da'vatnâme-am-râ gereftam.", "ornekTr": "Davetiyemi aldım."}
 ],
 "hikaye": {"baslik": "Cumartesi Akşamı", "baslikTr": "Cumartesi Akşamı", "paragraflar": [
  ["شنبه‌ی گذشته، من و دوستم سارا تصمیم گرفتیم که وقت آزادمان را با هم بگذرانیم. او گفت: «فیلم جدیدی آمده است، آن را دیده‌ای؟» من گفتم: «نه، اما موسیقی‌اش را در رادیو شنیده‌ام و خیلی دوستش دارم. این آهنگ‌ها به من آرامش می‌دهند.»",
   "Geçen cumartesi arkadaşım Sara ve ben boş zamanımızı birlikte geçirmeye karar verdik. Dedi ki: «Yeni bir film çıktı, onu gördün mü?» Dedim ki: «Hayır, ama müziğini radyoda dinledim ve çok seviyorum. Bu şarkılar bana da huzur veriyor.»"],
  ["ما تصمیم گرفتیم ابتدا به سینما برویم. در راه، از کنار پارک گذشتیم و چند نفر را دیدیم که شطرنج بازی می‌کردند. سارا گفت: «من هم بازی را دوست دارم، اما امروز فیلم را می‌بینیم.»",
   "Önce sinemaya gitmeye karar verdik. Yolda parkın yanından geçtik ve satranç oynayan birkaç kişi gördük. Sara dedi ki: «Ben de oyunu severim, ama bugün filmi izleyeceğiz.»"],
  ["فیلم خیلی جالب بود. قهرمان داستان یک نقاش جوان بود که تابلوهایش را فروش نمی‌برد. او نقاشی را رها نکرد و در پایان، مردم تابلوهایش را تماشا کردند. سارا گفت: «این داستان مرا یاد نقاشی‌های مادرم انداخت.» سالن برای مدتی ساکت شد.",
   "Film çok ilginçti. Kahramanı, tablolarını satamayan genç bir ressamdı. Resmi bırakmadı ve sonunda insanlar tablolarını seyretti. Sara dedi ki: «Bu hikâye bana annemin resimlerini hatırlattı.» Salonda herkes bir süre sessiz kaldı."],
  ["بعد از سینما، به کافه‌ای رفتیم و موسیقی زنده گوش کردیم. یک جوان گیتار می‌زد و یک زن آواز می‌خواند. ما هر دو رقصیدیم و خندیدیم. سارا گفت: «مرا به این جا آوردی، و من هیچ‌وقت آن را فراموش نمی‌کنم.»",
   "Sinemadan sonra bir kafeye gidip canlı müzik dinledik. Bir genç gitar çalıyor, bir kadın şarkı söylüyordu. İkimiz de dans ettik ve güldük. Sara dedi ki: «Beni buraya getirdin, bunu asla unutmayacağım.»"],
  ["در راه برگشت، سارا از من پرسید: «تو چه سرگرمی‌ای داری؟» گفتم: «من عکاسی را دوست دارم و هر وقت می‌توانم در پارک عکس می‌گیرم.» او گفت: «پس فردا عکس‌هایت را به من نشان بده.» من قول دادم.",
   "Eve dönerken Sara bana sordu: «Senin hobin ne?» Dedim ki: «Fotoğrafçılığı severim ve fırsat buldukça parkta fotoğraf çekerim.» Dedi ki: «O zaman yarın fotoğraflarını bana göster.» Söz verdim."],
  ["آخر هفته‌ی بعد، همسایه‌مان یک جشن کوچک گرفت و ما را با یک دعوت‌نامه رنگی به آن دعوت کرد. در جشن، کسی شعر می‌خواند و کسی با پیانو آهنگ قدیمی را می‌نواخت. بعضی‌ها رقص می‌کردند و بقیه کنار حیاط قدم‌زدن را ترجیح می‌دادند. بچه‌ها در حیاط فوتبال بازی کردند و دخترها والیبال. این سرگرمی ساده، بهترین خاطره‌ی هفته شد و تفریح واقعی همین بود. همه گفتند که دوست دارند گردش بیشتری با هم داشته باشند.",
   "Bir sonraki hafta sonu komşumuz küçük bir şenlik düzenledi ve bizi renkli bir davetiye ile çağırdı. Şenlikte biri şiir okudu, biri de piyanoda eski bir ezgi çaldı. Bazıları dans ediyordu, diğerleri ise avluda yürüyüş yapmayı tercih etti. Çocuklar avluda futbol oynadı, kızlar voleybol. Bu basit eğlence haftanın en güzel anısı oldu ve gerçek bir tefrih buydu. Herkes birlikte daha çok gezinti yapmak istediğini söyledi."],
  ["شب، وقتی به خانه رسیدم، خسته بودم اما خوشحال. در تخت دراز کشیدم و به آن روز فکر کردم. وقت آزاد وقتی خوب گذرانده شود، بهترین استراحت است. امیدوارم هفته‌ی بعد هم به همین شکل بگذرد. قبل از خواب، تمام روزم را یک بار دیگر در ذهنم مرور کردم. این روزها فهمیده‌ام که تفریح واقعی، کنار آدم‌های دوست‌داشتنی بودن است و هیچ چیز دیگری آن را کامل نمی‌کند.",
   "Gece eve vardığımda yorgundum ama mutluydum. Yatağa uzanıp o güne düşündüm. Boş zaman iyi geçirildiğinde en iyi dinlenmedir. Gelecek hafta da böyle geçmesini umuyorum. Bu gece uyumadan önce bütün gününü bir kez daha düşündüm. Bu günlerde anladım ki gerçek eğlence sevdiğin insanların yanında olmaktır ve başka hiçbir şey onu tamamlamaz."]
 ], "sorular": [
  {"s": "سارا و راوی روز شنبه تصمیم گرفتند چه کنند؟", "tr": "Sara ve anlatıcı cumartesi ne yapmaya karar verdi?", "c": ["وقت آزادشان را با هم بگذرانند", "کار کنند", "به سفر بروند"], "d": 0},
  {"s": "فیلم درباره‌ی چه کسی بود؟", "tr": "Film kimin hakkındaydı?", "c": ["یک نقاش جوان", "یک پزشک", "یک معلم"], "d": 0},
  {"s": "در کافه چه چیزی شنیده شد؟", "tr": "Kafede ne dinlendi?", "c": ["موسیقی زنده", "خبر رادیو", "درس زبان"], "d": 0},
  {"s": "سرگرمی راوی چیست؟", "tr": "Anlatıcının hobisi nedir?", "c": ["عکاسی", "شطرنج", "گیتار"], "d": 0},
  {"s": "سارا از راوی چه خواست؟", "tr": "Sara anlatıcıdan ne istedi?", "c": ["عکس‌هایش را نشان بدهد", "شطرنج بازی کند", "به سفر برود"], "d": 0},
  {"s": "به نظر راوی بهترین استراحت چیست؟", "tr": "Anlatıcıya göre en iyi dinlenme nedir?", "c": ["وقت آزاد را خوب گذراندن", "تمام روز خوابیدن", "کار کردن"], "d": 0}],
  "ozet": {"tr": "Anlatıcı ve Sara cumartesi akşamı sinemaya gitti, kafede müzik dinledi ve hobilerini konuştu.", "parca": ["من فیلم را", "دیدم", "و موسیقی را گوش کردم."], "sahte": ["فیلم‌ها", "هستم."]}}
}

if __name__ == "__main__":
    yaz(U)
