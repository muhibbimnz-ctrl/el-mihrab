# A1 Ünite 5 — Sınıfta (این / آن، اینجا / آنجا، «این چیست؟»، یک + isim)
# Çalıştır: python3 tools/farsca/a1_05.py  →  data/farsca-ders/a1-05.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "a1-05",
"giris": {"baslik": "Sınıfta Neler Var?", "cumleler": [
 ["این چیست؟", "In çist?", "Bu nedir?"],
 ["این یک مداد است.", "In yek medâd ast.", "Bu bir kurşun kalem."],
 ["آن میز من است.", "Ân miz-e man ast.", "Tuttuğum masa benim masam."],
 ["اینجا کلاس ماست.", "İnjâ kelâs-e mâst.", "Burası bizim sınıfımız."],
 ["آنجا تخته‌ی سیاه است.", "Ânjâ taḫte-ye siyâh ast.", "Orada karatahta var."],
 ["این کیف کیست؟", "In kif kist?", "Bu çanta kimin?"]]},
"gramer": {
 "baslik": "این، آن، اینجا، آنجا ve «یک» ile Belirsizlik",
 "aciklama": "<b>این</b> = bu، <b>آن</b> = şu / o (uzakta olan). İsimden önce gelirler: <span class='fa'>این میز</span> = bu masa. Tek başına kullanıldığında zamir gibi işler: <span class='fa'>این چیست؟</span> = Bu nedir?<br><br>Yer için <b>اینجا</b> = burası، <b>آنجا</b> = orası. Belirsiz bir isimden önce <b>یک</b> (bir) kullanılır: <span class='fa'>یک مداد</span> = bir kurşun kalem. Konuşmada <b>یک</b> kısaca <span class='fa'>ـی</span> ekiyle de verilebilir: <span class='fa'>کتابی</span> = bir kitap.",
 "tablolar": [
  {"baslik": "İşaret sözcükleri", "satirlar": [
   ["Türkçe", "Yakın", "Uzak", "Yer (yakın / uzak)", "Okunuş"],
   ["bu / şu", "این", "آن", "اینجا / آنجا", "in / ân · injâ / ânjâ"],
   ["bu nedir?", "این چیست؟", "آن چیست؟", "-", "in çist? / ân çist?"],
   ["bu bir ...", "این یک ...", "آن یک ...", "-", "in yek ... / ân yek ..."]]}
 ],
 "kartlar": [
  ["این میز", "bu masa", "این میز"],
  ["آن در", "şu kapı", "آن در"],
  ["اینجا", "burası", "اینجا"],
  ["آنجا", "orası", "آنجا"],
  ["یک مداد", "bir kurşun kalem", "یک مداد"],
  ["کتابی", "bir kitap", "کتابی"]],
 "notlar": [
  "<b>این ve آن isimden önce gelir:</b> <span class='fa'>این کتاب</span> ve <span class='fa'>آن کتاب</span>. İsim sonunda değil, başında durur.",
  "<b>Soru:</b> <span class='fa'>این چیست؟</span> = Bu nedir؟ Cevap: <span class='fa'>این یک مداد است.</span>"],
 "ornekler": [
  ["این دفتر من است.", "In daftar-e man ast.", "Bu defter benim."],
  ["آن کیف کیست؟", "Ân kif kist?", "Şu çanta kimin?"],
  ["اینجا چراغ دارد.", "İnjâ çerâğ dârad.", "Burada bir lamba var."],
  ["آنجا پنجره است.", "Ânjâ panjere ast.", "Orada bir pencere var."],
  ["این یک قلم است.", "In yek qalam ast.", "Bu bir kalem."],
  ["آن یک صندلی است.", "Ân yek sandali ast.", "Şu bir sandalye."],
  ["این کاغذ سفید است.", "In kâğaz-e sefid ast.", "Bu kağıt beyaz."],
  ["آنجا ساعت بزرگی است.", "Ânjâ sâ'at-e bozorgi ast.", "Orada büyük bir saat var."],
  ["این لیوان آب دارد.", "In livân âb dârad.", "Bu bardakta su var."],
  ["آن گچ کجاست؟", "Ân geç kojâst?", "Şu tebeşir nerede?"]]},
 "bosluk": [
  {"s": "___ میز من است.", "c": ["این", "آن", "اینجا"], "d": 0, "tr": "Bu masa benim."},
  {"s": "___ چیست؟ (uzaktaki şey)", "c": ["آن", "اینجا", "یک"], "d": 0, "tr": "Şu nedir?"},
  {"s": "___ کلاس ماست.", "c": ["اینجا", "این", "آنجا"], "d": 0, "tr": "Burası bizim sınıfımız."},
  {"s": "___ پنجره است.", "c": ["آنجا", "اینجا", "آن"], "d": 0, "tr": "Orada pencere var."},
  {"s": "___ مداد است.", "c": ["یک", "آن", "اینجا"], "d": 0, "tr": "Bir kurşun kalem."},
  {"s": "___ کیف کیست؟", "c": ["این", "اینجا", "آنجا"], "d": 0, "tr": "Bu çanta kimin?"}],
 "secim": [
  {"c": ["این کتاب من است.", "اینجا کتاب من است."], "d": 0, "neden": "İsimden önce این gelir"},
  {"c": ["آنجا تخته است.", "آن تخته است."], "d": 0, "neden": "Yer için آنجا"},
  {"c": ["این چیست؟", "اینجا چیست؟"], "d": 0, "neden": "Şey için این چیست؟"},
  {"c": ["یک مداد دارم.", "یکی مداد دارم."], "d": 0, "neden": "Belirsiz isimden önce یک"},
  {"c": ["اینجا کلاس است.", "این کلاس است."], "d": 0, "neden": "Yer için اینجا"},
  {"c": ["آن کاغذ سفید است.", "آنجا کاغذ سفید است."], "d": 0, "neden": "Şey için آن + isim"}],
 "diyaloglar": [
  {"baslik": "Bu Nedir? (Emre ve Kerimî Hoca)", "durum": "Hoca sınıfta eşyaları soruyor.",
   "kisiler": {"Kerimî Hoca": 0, "Emre": 1}, "satirlar": [
   ["Kerimî Hoca", "این چیست؟", "In çist?", "Bu nedir?"],
   ["Emre", "این یک مداد است، استاد.", "In yek medâd ast, ostâd.", "Bu bir kurşun kalem, hocam."],
   ["Kerimî Hoca", "و آن چیست؟", "Va ân çist?", "Peki şu nedir?"],
   ["Emre", "آن تخته‌ی سیاه است.", "Ân taḫte-ye siyâh ast.", "Şu karatahta."],
   ["Kerimî Hoca", "کیف این‌جاست. کیف کیست؟", "Kif in-jâst. Kif kist?", "Çanta burada. Çanta kimin?"],
   ["Emre", "کیف من است، استاد.", "Kif-e man ast, ostâd.", "Çanta benim, hocam."],
   ["Kerimî Hoca", "آنجا چه کسی نشسته است؟", "Ânjâ çe kasi nešaste ast?", "Orada kim oturuyor?"],
   ["Emre", "سارا آنجا نشسته است.", "Sârâ ânjâ nešaste ast.", "Sara orada oturuyor."],
   ["Kerimî Hoca", "خوب است. این دفتر کیست؟", "Ḫub ast. In daftar kist?", "Güzel. Bu defter kimin?"],
   ["Emre", "این دفتر من نیست. آن دفتر من است.", "In daftar-e man nist. Ân daftar-e man ast.", "Bu benim defterim değil. Şu benim defterim."],
   ["Kerimî Hoca", "پس این دفتر کیست؟", "Pas in daftar kist?", "O zaman bu defter kimin?"],
   ["Emre", "نمی‌دانم، استاد. شاید آنِ مریم باشد.", "Nemi-dânam, ostâd. Šâyad ân-e Maryam bâšad.", "Bilmiyorum hocam. Belki Meryem'in olabilir."],
   ["Kerimî Hoca", "درست است. ممنون امره!", "Dorost ast. Mamnun Emre!", "Doğru. Teşekkürler Emre!"],
   ["Emre", "خواهش می‌کنم، استاد.", "Ḫâheš mi~konam, ostâd.", "Rica ederim hocam."]]},
  {"baslik": "Kayıp Kalem (Sara ve Meryem)", "durum": "Sara kalemini arıyor ve Meryem yardım ediyor.",
   "kisiler": {"Sara": 0, "Meryem": 1}, "satirlar": [
   ["Sara", "قلم من کجاست؟", "Qalam-e man kojâst?", "Kalemim nerede?"],
   ["Meryem", "این قلم است؟", "In qalam ast?", "Bu kalem mi?"],
   ["Sara", "نه، آن قلم سیاه است. این قلم آبی است.", "Na, ân qalam-e siyâh ast. In qalam-e âbi ast.", "Hayır, o siyah kalem. Bu mavi."],
   ["Meryem", "آن قلم سیاه روی میز است؟", "Ân qalam-e siyâh ruy-e miz ast?", "Şu siyah kalem masanın üstünde mi?"],
   ["Sara", "نه، آنجا نیست. زیر کتاب‌هاست.", "Na, ânjâ nist. Zir-e ketâb-hâst.", "Hayır, orada yok. Kitapların altında."],
   ["Meryem", "پیدایش کردم! این هم قلم تو.", "Peydâyeš kardam! In ham qalam-e to.", "Buldum! İşte kalemin."],
   ["Sara", "ممنون! این کاغذ هم مال من است؟", "Mamnun! In kâğaz ham mâl-e man ast?", "Teşekkürler! Bu kağıt da benim mi?"],
   ["Meryem", "نه، آن کاغذ مال آقای کریمی است.", "Na, ân kâğaz mâl-e âqây-e Kerimi ast.", "Hayır, o kağıt Bay Kerimi'nin."],
   ["Sara", "پس آن را به او می‌دهم.", "Pas ân-râ be u mi~dahâm.", "O zaman onu ona vereceğim."],
   ["Meryem", "خوب است. ساعت چند است؟", "Ḫub ast. Sâ'atçand ast?", "Güzel. Saat kaç?"],
   ["Sara", "ساعت ده است. آن ساعت دیوار را ببین.", "Sâ'at-e de ast. Ân sâ'at-e divâr-râ bebin.", "Saat on. Duvardaki saate bak."],
   ["Meryem", "آه، زود است! لیوان آب هم آنجاست.", "Âh, zud ast! Livân-e âb ham ânjâst.", "Ah, erken! Su bardağı da orada."],
   ["Sara", "بیا آب بخوریم.", "Biyâ âb boḫorim.", "Hadi su içelim."],
   ["Meryem", "باشد! برویم.", "Bâşad! Beravim.", "Olur! Gidelim."],
   ["Sara", "بیا از این در برویم.", "Biyâ az in dar beravim.", "Bu kapıdan çıkalım."],
   ["Meryem", "خوب است، تا ده دقیقه‌ی دیگر!", "Ḫub ast, tâ dah daqiqe-ye digar!", "Güzel, on dakikaya kadar!"]]}
 ],
 "esle": [
  ["این چیست؟", "این یک مداد است."],
  ["آن کیست؟", "آن استاد ماست."],
  ["اینجا کجاست؟", "اینجا کلاس ماست."],
  ["آنجا چه چیزی هست؟", "آنجا یک پنجره است."],
  ["این کتاب مال کیست؟", "این کتاب مال من است."],
  ["آن لیوان آب دارد؟", "بله، آنجا آب دارد."]],
 "okuma": {"baslik": "کلاس ما", "baslikTr": "Bizim Sınıf", "paragraflar": [
  ["کلاس ما بزرگ نیست، اما روشن است. در آن یک میز بزرگ، ده صندلی و یک تخته‌ی سیاه هست. این تخته روز اول سبز بود، ولی حالا سیاه است. دیوارها را با نقشه‌های رنگی پوشانده‌اند.",
   "Sınıfımız büyük değil ama aydınlık. İçinde büyük bir masa, on sandalye ve bir karatahta var. Bu tahta ilk gün yeşildi, şimdi siyah. Duvarlar renkli haritalarla kaplanmış."],
  ["پنجره‌ی کلاس رو به حیاط است. پرده‌های آبی دارد و وقتی باز است، نور زیادی به کلاس می‌آید. ساعتِ دیوار همیشه کمی عقب است. کنار در، یک چراغ هست که شب‌ها روشن می‌شود.",
   "Sınıfın penceresi avluya bakıyor. Mavi perdeleri var ve açıkken sınıfa çok ışık giriyor. Duvardaki saat hep biraz geri. Kapının yanında gece yanan bir lamba var."],
  ["روی میز، کیف‌ها و دفترها کنار هم هستند. دفتر امره آبی است و دفتر سارا قرمز. قلم‌ها و مدادها در یک لیوان بزرگ گذاشته شده‌اند. هر وقت کسی چیزی گم کند، همه با هم دنبالش می‌گردند.",
   "Masanın üstünde çantalar ve defterler yan yana. Emre'nin defteri mavi, Sara'nın kırmızı. Kalemler ve kurşun kalemler büyük bir bardakta duruyor. Biri bir şey kaybedince herkes birlikte arar."],
  ["هر روز قبل از زنگ اول، استاد زودتر می‌آید و تخته را پاک می‌کند. بعد روی تخته یک جمله‌ی کوتاه می‌نویسد تا ما آن را بخوانیم. امروز نوشته بود: «این کلاس، کلاس ماست.» همه از این جمله خوشحال شدند.",
   "Her gün ilk zilden önce hoca erken gelir ve tahtayı siler. Sonra tahtaya kısa bir cümle yazar ki okuyalım. Bugün yazmıştı: «Bu sınıf bizim sınıfımız.» Herkes bu cümleye sevindi."]
 ], "sorular": [
  {"s": "کلاس چگونه است؟", "tr": "Sınıf nasıl?", "c": ["روشن", "تاریک", "بزرگ و خالی"], "d": 0},
  {"s": "تخته‌ی سیاه چرا سیاه است؟", "tr": "Karatahta neden siyah?", "c": ["روز اول سبز بود و حالا سیاه است", "دیروز رنگ شد", "هرگز سبز نبود"], "d": 0},
  {"s": "پنجره رو به کدام سمت است؟", "tr": "Pencere neye bakıyor?", "c": ["حیاط", "خیابان", "دریا"], "d": 0},
  {"s": "دفتر امره چه رنگی است؟", "tr": "Emre'nin defteri ne renk?", "c": ["آبی", "قرمز", "سبز"], "d": 0},
  {"s": "استاد هر روز قبل از زنگ اول چه می‌کند؟", "tr": "Hoca her gün ilk zilden önce ne yapıyor?", "c": ["تخته را پاک می‌کند", "خانه می‌رود", "کلاس را ترک می‌کند"], "d": 0}]},
 "kur": [
  {"tr": "Bu bir kurşun kalem.", "parca": ["این", "یک مداد", "است."], "sahte": ["این‌ها", "هستم."]},
  {"tr": "Orası bizim sınıfımız.", "parca": ["آنجا", "کلاس ما", "است."], "sahte": ["کلاس‌ها", "هستیم."]},
  {"tr": "Şu çanta kimin?", "parca": ["آن کیف", "کیست؟"], "sahte": ["کیفِ", "هستند."]},
  {"tr": "Burada bir lamba var.", "parca": ["اینجا", "یک چراغ", "هست."], "sahte": ["چراغ", "هستیم."]}],
 "kelimeler": [
  {"k": "میز", "ok": "miz", "t": "isim", "tr": "masa", "tanim": "وسیله‌ای با پایه و صفحه‌ی صاف که روی آن غذا یا کتاب می‌گذاریم.", "tanimTr": "Üstüne yemek ya da kitap koyduğumuz, düz tablalı eşya.", "ornek": "کتاب روی میز است.", "ornekOk": "Ketâb ruy-e miz ast.", "ornekTr": "Kitap masanın üstünde."},
  {"k": "صندلی", "ok": "sandali", "t": "isim", "tr": "sandalye", "tanim": "وسیله‌ای برای نشستن با پشتی.", "tanimTr": "Oturmak için arkalıklı eşya.", "ornek": "صندلی من کنار پنجره است.", "ornekOk": "Sandali-ye man kenâr-e panjere ast.", "ornekTr": "Benim sandalyem pencerenin yanında."},
  {"k": "تخته", "ok": "taḫte", "t": "isim", "tr": "tahta, karatahta", "tanim": "صفحه‌ای صاف و بزرگ که در کلاس برای نوشتن استفاده می‌شود.", "tanimTr": "Sınıfta yazmak için kullanılan büyük, düz levha.", "ornek": "معلم روی تخته می‌نویسد.", "ornekOk": "Mo'allem ruy-e taḫte mi~nevisad.", "ornekTr": "Öğretmen tahtaya yazıyor."},
  {"k": "مداد", "ok": "medâd", "t": "isim", "tr": "kurşun kalem", "tanim": "وسیله‌ای برای نوشتن و نقاشی که با گرافیت کار می‌کند.", "tanimTr": "Grafitle yazıp çizmeye yarayan kalem.", "ornek": "مداد من تیز است.", "ornekOk": "Medâd-e man tiz ast.", "ornekTr": "Kurşun kalemim sivri."},
  {"k": "خودکار", "ok": "ḫodkâr", "t": "isim", "tr": "tükenmez kalem", "tanim": "قلمی که با جوهر می‌نویسد.", "tanimTr": "Mürekkeple yazan kalem.", "ornek": "خودکار آبی دارم.", "ornekOk": "Ḫodkâr-e âbi dârum.", "ornekTr": "Mavi bir tükenmez kalemim var."},
  {"k": "دفتر", "ok": "daftar", "t": "isim", "tr": "defter", "tanim": "مجموعه‌ای از کاغذهای صحافی‌شده برای نوشتن.", "tanimTr": "Yazmak için ciltlenmiş kâğıtlar.", "ornek": "دفتر سرخ دارم.", "ornekOk": "Daftar-e sorḫ dârum.", "ornekTr": "Kırmızı bir defterim var."},
  {"k": "کیف", "ok": "kif", "t": "isim", "tr": "çanta", "tanim": "وسیله‌ای که کتاب و وسایل را در آن می‌گذاریم.", "tanimTr": "İçine kitap ve eşya koyduğumuz çanta.", "ornek": "کیف من سنگین است.", "ornekOk": "Kif-e man sangin ast.", "ornekTr": "Çantam ağır."},
  {"k": "در", "ok": "dar", "t": "isim", "tr": "kapı", "tanim": "قسمتی از دیوار که باز و بسته می‌شود.", "tanimTr": "Açılıp kapanan duvar parçası.", "ornek": "در را ببند.", "ornekOk": "Dar-râ beband.", "ornekTr": "Kapıyı kapat."},
  {"k": "پنجره", "ok": "panjere", "t": "isim", "tr": "pencere", "tanim": "بازشو کوچکی در دیوار که نور و هوا به اتاق می‌آورد.", "tanimTr": "Odaya ışık ve hava getiren duvar açıklığı.", "ornek": "پنجره باز است.", "ornekOk": "Panjere bâz ast.", "ornekTr": "Pencere açık."},
  {"k": "دیوار", "ok": "divâr", "t": "isim", "tr": "duvar", "tanim": "سطح عمودی که اتاق را محدود می‌کند.", "tanimTr": "Odayı çevreleyen dikey yüzey.", "ornek": "دیوار سفید است.", "ornekOk": "Divâr sefid ast.", "ornekTr": "Duvar beyaz."},
  {"k": "نقشه", "ok": "naqše", "t": "isim", "tr": "harita", "tanim": "تصویری از یک سرزمین یا شهر که روی کاغذ کشیده شده است.", "tanimTr": "Bir ülke ya da şehrin kâğıda çizilmiş görünümü.", "ornek": "نقشه‌ی ایران را ببین.", "ornekOk": "Naqše-ye Irân-râ bebin.", "ornekTr": "İran haritasına bak."},
  {"k": "ساعت", "ok": "sâ'at", "t": "isim", "tr": "saat (zaman, saat)", "tanim": "وسیله‌ای که زمان را نشان می‌دهد.", "tanimTr": "Zamanı gösteren araç.", "ornek": "ساعت ده است.", "ornekOk": "Sâ'at-e de ast.", "ornekTr": "Saat on."},
  {"k": "چراغ", "ok": "çerâğ", "t": "isim", "tr": "lamba, ışık", "tanim": "وسیله‌ای که در اتاق نور می‌دهد.", "tanimTr": "Odaya ışık veren araç.", "ornek": "چراغ را روشن کن.", "ornekOk": "Çerâğ-râ rowšan kon.", "ornekTr": "Lambayı yak."},
  {"k": "پرده", "ok": "parde", "t": "isim", "tr": "perde", "tanim": "پارچه‌ای که پنجره را می‌پوشاند.", "tanimTr": "Pencereyi örten kumaş.", "ornek": "پرده‌ی آبی زیباست.", "ornekOk": "Parde-ye âbi zibâst.", "ornekTr": "Mavi perde güzel."},
  {"k": "کاغذ", "ok": "kâğaz", "t": "isim", "tr": "kâğıt", "tanim": "ورقی نازک که روی آن می‌نویسیم.", "tanimTr": "Üzerine yazdığımız ince yaprak.", "ornek": "کاغذ سفید بیاور.", "ornekOk": "Kâğaz-e sefid biyâr.", "ornekTr": "Beyaz kâğıt getir."},
  {"k": "قلم", "ok": "qalam", "t": "isim", "tr": "kalem", "tanim": "وسیله‌ای برای نوشتن با جوهر یا گرافیت.", "tanimTr": "Mürekkep ya da grafitle yazılan araç.", "ornek": "قلم را روی میز بگذار.", "ornekOk": "Qalam-râ ruy-e miz begozâr.", "ornekTr": "Kalemi masaya koy."},
  {"k": "لیوان", "ok": "livân", "t": "isim", "tr": "bardak", "tanim": "ظرفی استوانه‌ای که با آن آب یا چای می‌نوشیم.", "tanimTr": "Su ya da çay içtiğimiz silindirik kap.", "ornek": "لیوان آب را بیاور.", "ornekOk": "Livân-e âb-râ biyâr.", "ornekTr": "Su bardağını getir."},
  {"k": "گچ", "ok": "geç", "t": "isim", "tr": "tebeşir", "tanim": "ماده‌ی سفید که با آن روی تخته می‌نویسند.", "tanimTr": "Tahtaya yazmak için kullanılan beyaz madde.", "ornek": "گچ سفید تمام شد.", "ornekOk": "Geç-e sefid tamâm šod.", "ornekTr": "Beyaz tebeşir bitti."},
  {"k": "تخت", "ok": "taḫt", "t": "isim", "tr": "yatak, sedir", "tanim": "وسیله‌ای برای خوابیدن.", "tanimTr": "Yatmak için eşya.", "ornek": "تخت من در اتاق است.", "ornekOk": "Taḫt-e man dar otâq ast.", "ornekTr": "Yatağım odada."},
  {"k": "آینه", "ok": "âyene", "t": "isim", "tr": "ayna", "tanim": "شیشه‌ای که تصویر انسان را نشان می‌دهد.", "tanimTr": "İnsanın yansımasını gösteren cam.", "ornek": "آینه روی دیوار است.", "ornekOk": "Âyene ruy-e divâr ast.", "ornekTr": "Ayna duvarda."}
 ],
 "hikaye": {"baslik": "کلاس شلوغ", "baslikTr": "Kalabalık Sınıf", "paragraflar": [
  ["صبح، وقتی وارد کلاس شدم، این میز بزرگ را دیدم که وسط کلاس بود. روی میز یک کیف آبی و یک دفتر سرخ بود. کنارش یک خودکار و یک کاغذ سفید هم بود. گفتم: «این کیف کیست؟» کسی جواب نداد، اما سارا لبخند زد.",
   "Sabah sınıfa girdiğimde ortada duran büyük masayı gördüm. Masanın üstünde mavi bir çanta ve kırmızı bir defter vardı. Yanında bir tükenmez kalem ve beyaz bir kâğıt da duruyordu. Dedim ki: «Bu çanta kimin?» Kimse cevap vermedi ama Sara gülümsedi."],
  ["آن صندلی‌ها کنار پنجره بودند و هر کدام پشتی نرمی داشتند. پرده آبی پنجره کمی تکان می‌خورد و نسیم تازه‌ای می‌آمد. روی دیوار مقابل، یک نقشه بزرگ ایران بود. آنجا شهرها را با رنگ‌های مختلف نشان داده بودند.",
   "O sandalyeler pencerenin yanındaydı ve her birinin yumuşak bir arkalığı vardı. Pencerenin mavi perdesi biraz oynuyor ve serin bir esinti geliyordu. Karşı duvarda büyük bir İran haritası vardı. Haritanın yanında da mavi bir perde asılıydı. Orada şehirler farklı renklerle gösterilmişti."],
  ["استاد کریمی وارد شد و گفت: «این چیست؟» و یک مداد را بالا برد. امره جواب داد: «این یک مداد است، استاد.» استاد گفت: «و آن چیست؟» امره به تخته اشاره کرد و گفت: «آن تخته است.»",
   "Kerimî Hoca içeri girdi ve «Bu nedir?» diye sordu; bir kurşun kalemi havaya kaldırdı. Emre cevap verdi: «Bu bir kurşun kalem, hocam.» Hoca «Peki şu nedir?» dedi. Emre tahtayı işaret edip «Şu tahta» dedi."],
  ["بعد از آن، همه دنبال قلم گچی گشتند. گچ روی میز نبود. آن را زیر یک کتاب پیدا کردیم. دیوار کنار در هم یک آینه کوچک داشت که هر کس وارد می‌شد، خودش را در آن می‌دید.",
   "Sonra herkes tebeşiri aramaya başladı. Tebeşir masada yoktu. Onu bir kitabın altında bulduk. Kapının yanındaki duvarda küçük bir ayna vardı; bir lamba ve bir su bardağı da yanında duruyordu; odanın köşesinde küçük bir tahta yatak vardı; içeri giren herkes orada kendini görüyordu."],
  ["در گوشه‌ی کلاس یک تخت کوچک برای استراحت بچه‌ها بود. کنارش یک لیوان آب بود و هر کس تشنه می‌شد، آن را برمی‌داشت. امره گفت: «این لیوان را پر کنم؟» سارا گفت: «بله، ممنون، آب سرد دوست دارم.»",
   "Sınıfın köşesinde çocukların dinlenmesi için küçük bir yatak vardı. Yanında bir su bardağı duruyordu ve susayan herkes onu alıyordu. Emre dedi ki: «Bu bardağı doldurayım mı?» Sara dedi ki: «Evet, teşekkürler, soğuk su severim.»"],
  ["ساعت ده، زنگ زده شد. همه از کلاس بیرون رفتند و هیچ‌کس از کیف و دفترش جا نماند. امره در راه گفت: «آنجا یک چراغ روشن مانده است.» برگشتند و چراغ را خاموش کردند. بعد از در بیرون رفتند و در را آرام بستند.",
   "Saat on olunca zil çaldı. Herkes sınıftan çıktı ve kimse çantasını veya defterini unutmadı. Emre yolda dedi ki: «Orada bir lamba yanık kalmış.» Geri dönüp lambayı kapattılar. Sonra kapıdan çıkıp kapıyı yavaşça kapattılar."],
  ["استاد کریمی از سارا خواست که گچ را برایش بیاورد. سارا گچ را از زیر کتاب‌ها بیرون آورد و با خوشحالی گفت: «این هم گچ، استاد!» استاد جواب داد: «ممنون، حالا می‌توانیم درس را شروع کنیم.» همه منتظر ماندند و کلاس ساکت شد.",
   "Kerimî Hoca Sara'dan tebeşiri getirmesini istedi. Sara tebeşiri kitapların altından çıkarıp sevinçle dedi ki: «İşte tebeşir, hocam!» Hoca cevap verdi: «Teşekkürler, şimdi derse başlayabiliriz.» Herkes beklemeye başladı ve sınıf sustu."],
  ["شب، امره در خانه به فکر کلاس افتاد و به کاغذ و خودکار خودش نگاه کرد. او به خودش گفت: این کلاس کوچک است، اما همه‌ی ما در آن یک جا داریم. هر چیز سر جای خودش است؛ قلم کنار دفتر، کیف کنار صندلی، و من کنار همه‌ی آن‌ها.",
   "Gece Emre evde sınıfı düşündü ve kendi kâğıdına ve tükenmez kalemine baktı. Kendi kendine dedi ki: Bu sınıf küçük ama hepimizin orada bir yerimiz var. Her şey yerinde; kalem defterin yanında, çanta sandalyenin yanında ve ben hepsinin yanında."]
 ], "sorular": [
  {"s": "صبح امره چه چیزی روی میز دید؟", "tr": "Emre sabah masada ne gördü?", "c": ["کیف آبی و دفتر سرخ", "کتاب سبز", "لیوان آب"], "d": 0},
  {"s": "نقشه‌ی بزرگ کجا بود؟", "tr": "Büyük harita nerede?", "c": ["روی دیوار مقابل", "روی میز", "در حیاط"], "d": 0},
  {"s": "استاد اول چه چیزی را نشان داد؟", "tr": "Hoca önce neyi gösterdi?", "c": ["یک مداد", "یک تخته", "یک کیف"], "d": 0},
  {"s": "گچ کجا پیدا شد؟", "tr": "Tebeşir nerede bulundu?", "c": ["زیر یک کتاب", "در کیف", "روی صندلی"], "d": 0},
  {"s": "چه کسی در آینه خودش را دید؟", "tr": "Aynada kendini kim gördü?", "c": ["هر کس وارد می‌شد", "فقط استاد", "هیچ‌کس"], "d": 0},
  {"s": "امره در خانه به چه فکر کرد؟", "tr": "Emre evde neyi düşündü?", "c": ["همه‌ی ما در آن یک جا داریم", "کلاس خالی است", "فردا تعطیل است"], "d": 0},
  {"s": "کدام کلمه نشان‌دهنده‌ی دوری است؟", "tr": "Uzaklığı gösteren kelime hangisi?", "c": ["آن", "این", "اینجا"], "d": 0}],
  "ozet": {"tr": "Sınıfta eşyaları tanıyoruz; bu, şu ve burası, orası.", "parca": ["این", "یک مداد", "است", "و آن", "تخته"], "sahte": ["اینجا", "هستم."]}}
}

if __name__ == "__main__":
    yaz(U)
