# A1 Ünite 7 — Evim (varlık: هست / نیست؛ yer edatları: در، روی، زیر، کنار، پشت، جلوی)
# Çalıştır: python3 tools/farsca/a1_07.py  →  data/farsca-ders/a1-07.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "a1-07",
"giris": {"baslik": "Evimde Neler Var?", "cumleler": [
 ["در خانه‌ی ما یک آشپزخانه هست.", "Dar ḫâne-ye mâ yek âşpazḫâne hast.", "Evimizde bir mutfak var."],
 ["روی میز یک گلدان است.", "Ruy-e miz yek goldân ast.", "Masanın üstünde bir vazo var."],
 ["زیر تخت کفش نیست.", "Zir-e taḫt kafš nist.", "Yatağın altında ayakkabı yok."],
 ["کنار در یک کمد هست.", "Kenâr-e dar yek komod hast.", "Kapının yanında bir dolap var."],
 ["پشت خانه یک باغچه هست.", "Pošt-e ḫâne yek bâğçe hast.", "Evin arkasında bir bahçe var."],
 ["جلوی خانه یک درخت است.", "Jelow-ye ḫâne yek deraḫt ast.", "Evin önünde bir ağaç var."]]},
"gramer": {
 "baslik": "هست / نیست (varlık) ve Yer Edatları",
 "aciklama": "Türkçedeki «var / yok» için Farsçada <b>هست</b> (var) ve <b>نیست</b> (yok) kullanılır: <span class='fa'>یک کمد هست</span> = bir dolap var، <span class='fa'>کفش نیست</span> = ayakkabı yok. Soru hâlinde sadece tonlama değişir: <span class='fa'>آیا یک کمد هست؟</span> = Bir dolap var mı؟<br><br>Yer belirtmek için isimden önce şu edatlar gelir: <span class='fa'>در</span> (içinde)، <span class='fa'>روی</span> (üstünde)، <span class='fa'>زیر</span> (altında)، <span class='fa'>کنار</span> (yanında)، <span class='fa'>پشت</span> (arkasında)، <span class='fa'>جلوی</span> (önünde). Sonradan gelen isim «ـِ» (izafe) alır: <span class='fa'>زیرِ میز</span> = masanın altı.",
 "tablolar": [
  {"baslik": "Yer edatları", "satirlar": [
   ["Edat", "Türkçe", "Örnek", "Okunuş", "Türkçe örnek"],
   ["در", "içinde", "در خانه", "dar ḫâne", "evin içinde"],
   ["روی", "üstünde", "روی میز", "ruy-e miz", "masanın üstünde"],
   ["زیر", "altında", "زیرِ تخت", "zir-e taḫt", "yatağın altında"],
   ["کنار", "yanında", "کنارِ در", "kenâr-e dar", "kapının yanında"],
   ["پشت", "arkasında", "پشتِ خانه", "pošt-e ḫâne", "evin arkasında"],
   ["جلوی", "önünde", "جلوی خانه", "jelow-ye ḫâne", "evin önünde"]]}
 ],
 "kartlar": [
  ["هست", "var", "هست"],
  ["نیست", "yok", "نیست"],
  ["روی میز", "masanın üstünde", "روی میز"],
  ["زیر تخت", "yatağın altında", "زیر تخت"],
  ["کنار در", "kapının yanında", "کنار در"],
  ["جلوی خانه", "evin önünde", "جلوی خانه"]],
 "notlar": [
  "<b>هست / نیست:</b> Varlık cümlelerinde fiil genellikle sona gelir: <span class='fa'>در خانه یک آشپزخانه هست</span>.",
  "<b>Yer edatı ve izafe:</b> Edattan sonraki isim izafe alır: <span class='fa'>کنارِ پنجره</span> = pencerenin yanı. Kapalı sesli bitenlerde <span class='fa'>ـی</span> kullanılır: <span class='fa'>جلوی خانه</span>."],
 "ornekler": [
  ["در اتاق یک فرش هست.", "Dar otâq yek faraš hast.", "Odada bir halı var."],
  ["روی مبل یک تلویزیون نیست.", "Ruy-e mobl yek televizyun nist.", "Koltuğun üstünde televizyon yok."],
  ["زیر پله‌ها زیرزمین هست.", "Zir-e pelehâ zirzamin hast.", "Merdivenlerin altında bir bodrum var."],
  ["کنار یخچال یک قفسه است.", "Kenâr-e yaḫčâl yek qafse ast.", "Buzdolabının yanında bir raf var."],
  ["پشتِ خانه یک حیاط هست؟", "Pošt-e ḫâne yek ḥayât hast?", "Evin arkasında bir avlu var mı?"],
  ["جلوی آسانسور یک پیرمرد هست.", "Jelow-ye âsânsor yek pirmard hast.", "Asansörün önünde bir yaşlı adam var."],
  ["آشپزخانه پشتِ راهرو است.", "Âşpazḫâne pošt-e râhrow ast.", "Mutfak koridorun arkasında."],
  ["روی بالکن گل نیست.", "Ruy-e bâlkon gol nist.", "Balkonda çiçek yok."],
  ["در طبقه‌ی سوم یک آسانسور هست.", "Dar tabaqe-ye sevvom yek âsânsor hast.", "Üçüncü katta bir asansör var."],
  ["کلید در کجاست؟", "Kelid-e dar kojâst?", "Kapının anahtarı nerede?"]]},
 "bosluk": [
  {"s": "در خانه یک آشپزخانه ___.", "c": ["هست", "نیست", "است"], "d": 0, "tr": "Evde bir mutfak var."},
  {"s": "روی میز یک گلدان ___.", "c": ["هست", "نیست", "هستیم"], "d": 0, "tr": "Masanın üstünde bir vazo var."},
  {"s": "زیر تخت کفش ___.", "c": ["نیست", "هست", "است"], "d": 0, "tr": "Yatağın altında ayakkabı yok."},
  {"s": "کنار در یک کمد ___.", "c": ["هست", "نیست", "هستم"], "d": 0, "tr": "Kapının yanında bir dolap var."},
  {"s": "پشت خانه یک باغچه ___.", "c": ["هست", "نیست", "هستید"], "d": 0, "tr": "Evin arkasında bir bahçe var."},
  {"s": "جلوی خانه یک درخت ___.", "c": ["است", "هست", "نیست"], "d": 0, "tr": "Evin önünde bir ağaç var."}],
 "secim": [
  {"c": ["در اتاق یک فرش هست.", "در اتاق یک فرش است."], "d": 0, "neden": "Varlık için هست kullanılır"},
  {"c": ["روی میز کتاب نیست.", "روی میز کتاب هست نیست."], "d": 0, "neden": "Yok için نیست"},
  {"c": ["زیر تخت کفش هست.", "زیرِ تخت کفش هست."], "d": 0, "neden": "Yer edatından sonra isim düz gelir ya da izafe alır"},
  {"c": ["کنار در یک کمد است.", "کنار در یک کمد هست."], "d": 1, "neden": "Varlıkta هست; است değil"},
  {"c": ["پشتِ خانه یک حیاط هست.", "پشت خانه یک حیاط هستم."], "d": 0, "neden": "Varlıkta fiil هست"},
  {"c": ["جلوی خانه یک درخت هست.", "جلوی خانه یک درخت هستند."], "d": 0, "neden": "Tekil isim için هست"}],
 "diyaloglar": [
  {"baslik": "Yeni Evimiz (Emre ve Sara)", "durum": "Emre yeni evini Sara'ya gösteriyor.",
   "kisiler": {"Emre": 0, "Sara": 1}, "satirlar": [
   ["Emre", "سارا، این خانه‌ی جدید ماست.", "Sârâ, in ḫâne-ye jadid-e mâst.", "Sara, bu bizim yeni evimiz."],
   ["Sara", "چه خانه‌ی قشنگی! آشپزخانه کجاست؟", "Çe ḫâne-ye qašang-i! Âşpazḫâne kojâst?", "Ne güzel bir ev! Mutfak nerede?"],
   ["Emre", "آنجا، پشت راهرو است.", "Ânjâ, pošt-e râhrow ast.", "Orada, koridorun arkasında."],
   ["Sara", "یخچال هم آنجاست؟", "Yaḫčâl ham ânjâst?", "Buzdolabı da orada mı?"],
   ["Emre", "بله، کنار اجاق یک یخچال بزرگ هست.", "Bale, kenâr-e ojâq yek yaḫčâl-e bozorg hast.", "Evet, ocağın yanında büyük bir buzdolabı var."],
   ["Sara", "و حمام کجاست؟", "Va hammâm kojâst?", "Peki banyo nerede?"],
   ["Emre", "جلوی آشپزخانه، در سمت چپ.", "Jelow-ye âşpazḫâne, dar samt-e çap.", "Mutfağın önünde, sol tarafta."],
   ["Sara", "روی دیوار هم یک آینه هست؟", "Ruy-e divâr ham yek âyene hast?", "Duvarda da bir ayna var mı?"],
   ["Emre", "بله، بالای دستشویی یک آینه‌ی کوچک هست.", "Bale, bâlâ-ye dastšu'i yek âyene-ye kučak hast.", "Evet, lavabonun üstünde küçük bir ayna var."],
   ["Sara", "زیرزمین هم دارید؟", "Zirzamin ham dârid?", "Bodrumunuz da var mı?"],
   ["Emre", "نه، ولی یک پشت‌بام هست که از آن شهر را می‌بینیم.", "Na, vali yek pošt-bâm hast ke az ân šahr-râ mi~binim.", "Hayır, ama şehri gördüğümüz bir çatı katı var."],
   ["Sara", "عالی است! من روی مبل می‌نشینم.", "Âli ast! Man ruy-e mobl mi~neşinam.", "Harika! Ben koltukta oturacağım."],
   ["Emre", "مبل زیر پنجره است.", "Mobl zir-e panjere ast.", "Koltuk pencerenin altında."],
   ["Sara", "پس من آنجا می‌نشینم و تو کنار من!", "Pas man ânjâ mi~neşinam va to kenâr-e man!", "O zaman ben orada oturayım, sen de yanımda!"],
   ["Emre", "باشد! بیا چای بخوریم.", "Bâşad! Biyâ çây boḫorim.", "Olur! Gel çay içelim."]]},
  {"baslik": "Eşyayı Nereye Koyalım? (Meryem ve Ali)", "durum": "Meryem ve Ali taşınırken eşyaları yerleştiriyor.",
   "kisiler": {"Meryem": 0, "Ali": 1}, "satirlar": [
   ["Meryem", "علی، کتاب‌ها کجا هستند؟", "'Ali, ketâb-hâ kojâ hastand?", "Ali, kitaplar nerede?"],
   ["Ali", "زیر پنجره، در جعبه‌ی آبی.", "Zir-e panjere, dar ja'be-ye âbi.", "Pencerenin altında, mavi kutuda."],
   ["Meryem", "پس فرش را کجا بگذاریم؟", "Pas faraš-râ kojâ beguzârim?", "O zaman halıyı nereye koyalım?"],
   ["Ali", "روی زمین اتاق نشیمن، کنار مبل.", "Ruy-e zamin-e otâq-e nešiman, kenâr-e mobl.", "Oturma odasının zeminine, koltuğun yanına."],
   ["Meryem", "و کمد را؟", "Va komod-râ?", "Peki dolabı?"],
   ["Ali", "کمد پشت در است، اما در باز نمی‌شود.", "Komod pošt-e dar ast, ammâ dar bâz nemi~šavad.", "Dolap kapının arkasında, ama kapı açılmıyor."],
   ["Meryem", "شاید کلید آن زیر میز باشد.", "Šâyad kelid-e ân zir-e miz bâšad.", "Belki anahtarı masanın altındadır."],
   ["Ali", "نیست! کلید روی قفسه است.", "Nist! Kelid ruy-e qafse ast.", "Yok! Anahtar rafın üstünde."],
   ["Meryem", "خوب شد! حالا یخچال را کجا بگذاریم؟", "Ḫub šod! Ḥâlâ yaḫčâl-râ kojâ beguzârim?", "İyi oldu! Şimdi buzdolabını nereye koyalım?"],
   ["Ali", "کنار اجاق، زیر پنجره‌ی آشپزخانه.", "Kenâr-e ojâq, zir-e panjere-ye âşpazḫâne.", "Ocağın yanına, mutfak penceresinin altına."],
   ["Meryem", "این گلدان را روی میز بگذار.", "In goldân-râ ruy-e miz beguzâr.", "Bu vazoyu masanın üstüne koy."],
   ["Ali", "باشد. آن درخت هم جلوی خانه است؟", "Bâşad. Ân deraḫt ham jelow-ye ḫâne ast?", "Tamam. Şu ağaç da evin önünde mi?"],
   ["Meryem", "بله، جلوی در ورودی یک درخت کوچک هست.", "Bale, jelow-ye dar-e vorudi yek deraḫt-e kučak hast.", "Evet, giriş kapısının önünde küçük bir ağaç var."],
   ["Ali", "عالی شد! بیا کمی استراحت کنیم.", "Âli šod! Biyâ kami esterâḫat konim.", "Harika oldu! Biraz dinlenelim."],
   ["Meryem", "بله، خانه‌ی ما حالا خیلی قشنگ است!", "Bale, ḫâne-ye mâ ḥâlâ ḫeyli qašang ast!", "Evet, evimiz artık çok güzel!"]]}
 ],
 "esle": [
  ["در خانه چه هست؟", "در خانه یک آشپزخانه هست."],
  ["روی میز چیست؟", "روی میز یک گلدان است."],
  ["زیر تخت کفش هست؟", "نه، زیر تخت کفش نیست."],
  ["پشت خانه چیست؟", "پشت خانه یک باغچه هست."],
  ["کلید کجاست؟", "کلید روی قفسه است."],
  ["جلوی خانه درخت هست؟", "بله، جلوی خانه یک درخت هست."]],
 "okuma": {"baslik": "خانه‌ی جدید", "baslikTr": "Yeni Ev", "paragraflar": [
  ["خانه‌ی جدید امره در طبقه‌ی سوم یک ساختمان قدیمی است. در خانه یک راهرو دراز هست که به همه‌ی اتاق‌ها می‌رسد. آشپزخانه کوچک است، اما یک اجاق و یک یخچال بزرگ دارد. کنار پنجره‌ی آشپزخانه یک میز کوچک هست که صبح‌ها امره روی آن صبحانه می‌خورد. پشت در ورودی هم یک جاکفشی کوچک هست.",
   "Emre'nin yeni evi eski bir binanın üçüncü katında. Evde her odaya ulaşan uzun bir koridor var. Mutfak küçük ama bir ocağı ve büyük bir buzdolabı var. Mutfak penceresinin yanında sabahları Emre'nin kahvaltı ettiği küçük bir masa duruyor. Giriş kapısının arkasında da küçük bir ayakkabılık var."],
  ["روی بالکن چند گلدان هست. گل‌های سرخ روی آن‌ها هستند و هر صبح آب می‌خورند. زیر بالکن یک خیابان شلوغ است، اما صدای آن به داخل خانه نمی‌رسد و خانه همیشه آرام است. پشت ساختمان یک باغچه‌ی کوچک هست که همسایه‌ها در آن سبزی می‌کارند.",
   "Balkonda birkaç saksı var. Kırmızı çiçekler üstlerinde ve her sabah sulanıyor; her akşam da güneş onların üstüne vuruyor, Emre de onları çok seviyor. Balkonun altında kalabalık bir cadde var, ama sesi eve ulaşmıyor; ev hep sakin. Binanın arkasında komşuların sebze ektiği küçük bir bahçe var."],
  ["امره می‌گوید: «خانه‌ی ما کوچک است، اما کنار هم خوب است.» کمد کنار در است و کفش‌ها زیر آن. کلید هم همیشه روی قفسه‌ی کنار در است تا فراموش نشود. در ورودی جلوی یک درخت کوچک است که بهار گل می‌دهد.",
   "Emre diyor ki: «Evimiz küçük ama birlikte iyi.» Dolap kapının yanında, ayakkabılar da altında. Anahtar da unutulmasın diye hep kapının yanındaki rafın üstünde. Giriş kapısının önünde bahar açan küçük bir ağaç var."]
 ], "sorular": [
  {"s": "خانه‌ی امره در کدام طبقه است؟", "tr": "Emre'nin evi hangi katta?", "c": ["سوم", "اول", "پنجم"], "d": 0},
  {"s": "روی بالکن چه چیزی هست؟", "tr": "Balkonda ne var?", "c": ["گلدان", "میز بزرگ", "یخچال"], "d": 0},
  {"s": "زیر بالکن چه چیزی است؟", "tr": "Balkonun altında ne var?", "c": ["خیابان شلوغ", "دریا", "باغ بزرگ"], "d": 0},
  {"s": "کلید کجاست؟", "tr": "Anahtar nerede?", "c": ["روی قفسه‌ی کنار در", "زیر تخت", "در جیب امره"], "d": 0},
  {"s": "امره صبحانه را کجا می‌خورد؟", "tr": "Emre kahvaltıyı nerede yiyor?", "c": ["کنار پنجره‌ی آشپزخانه", "روی بالکن", "در حیاط"], "d": 0},
  {"s": "جلوی در ورودی چه چیزی هست؟", "tr": "Giriş kapısının önünde ne var?", "c": ["یک درخت کوچک", "یک ماشین", "یک کمد"], "d": 0}]},
 "kur": [
  {"tr": "Odada bir halı var.", "parca": ["در اتاق", "یک فرش", "هست."], "sahte": ["فرش‌ها", "نیستم."]},
  {"tr": "Masanın üstünde kitap yok.", "parca": ["روی میز", "کتاب", "نیست."], "sahte": ["کتابی", "هستم."]},
  {"tr": "Yatağın altında ayakkabı yok.", "parca": ["زیر تخت", "کفش", "نیست."], "sahte": ["کفشی", "هستیم."]},
  {"tr": "Evin önünde bir ağaç var.", "parca": ["جلوی خانه", "یک درخت", "هست."], "sahte": ["درختی", "نیستی."]}],
 "kelimeler": [
  {"k": "آشپزخانه", "ok": "âşpazḫâne", "t": "isim", "tr": "mutfak", "tanim": "بخشی از خانه که در آن غذا درست می‌کنیم.", "tanimTr": "Evin yemek pişirdiğimiz bölümü.", "ornek": "آشپزخانه پاک است.", "ornekOk": "Âşpazḫâne pâk ast.", "ornekTr": "Mutfak temiz."},
  {"k": "حمام", "ok": "hammâm", "t": "isim", "tr": "banyo", "tanim": "جایی که با آب گرم خود را می‌شوییم.", "tanimTr": "Sıcak suyla yıkandığımız yer.", "ornek": "حمام گرم است.", "ornekOk": "Hammâm garm ast.", "ornekTr": "Banyo sıcak."},
  {"k": "دستشویی", "ok": "dastşu'i", "t": "isim", "tr": "tuvalet, lavabo", "tanim": "جایی که دست و صورت را می‌شوییم.", "tanimTr": "El ve yüzümüzü yıkadığımız yer.", "ornek": "دستشویی کنار حمام است.", "ornekOk": "Dastşu'i kenâr-e hammâm ast.", "ornekTr": "Tuvalet banyonun yanında."},
  {"k": "راهرو", "ok": "râhrow", "t": "isim", "tr": "koridor", "tanim": "مسیری باریک در خانه که اتاق‌ها را به هم وصل می‌کند.", "tanimTr": "Odaları birbirine bağlayan dar geçit.", "ornek": "راهرو تاریک است.", "ornekOk": "Râhrow târiq ast.", "ornekTr": "Koridor karanlık."},
  {"k": "بالکن", "ok": "bâlkon", "t": "isim", "tr": "balkon", "tanim": "فضای کوچکی بیرون ساختمان که به آن می‌روند.", "tanimTr": "Binanın dışında, üzerine çıkılan küçük alan.", "ornek": "روی بالکن نشستیم.", "ornekOk": "Ruy-e bâlkon nešastim.", "ornekTr": "Balkonda oturduk."},
  {"k": "پله", "ok": "pele", "t": "isim", "tr": "basamak, merdiven", "tanim": "قسمتی از راه که برای بالا یا پایین رفتن است.", "tanimTr": "Yukarı ya da aşağı inmek için yolun bir parçası.", "ornek": "پله‌ها بلند است.", "ornekOk": "Pelehâ boland ast.", "ornekTr": "Basamaklar yüksek."},
  {"k": "حیاط", "ok": "ḥayât", "t": "isim", "tr": "avlu", "tanim": "فضای باز میان ساختمان‌ها یا دیوار خانه.", "tanimTr": "Binalar ya da evin duvarları arasındaki açık alan.", "ornek": "حیاط بزرگ داریم.", "ornekOk": "Ḥayât-e bozorg dârim.", "ornekTr": "Büyük bir avlumuz var."},
  {"k": "زیرزمین", "ok": "zirzamin", "t": "isim", "tr": "bodrum", "tanim": "طبقه‌ای زیر زمین که معمولاً انبار است.", "tanimTr": "Genellikle depo olan yer altı katı.", "ornek": "زیرزمین تاریک است.", "ornekOk": "Zirzamin târiq ast.", "ornekTr": "Bodrum karanlık."},
  {"k": "طبقه", "ok": "tabaqe", "t": "isim", "tr": "kat", "tanim": "هر سطح ساختمان که روی هم قرار دارد.", "tanimTr": "Bir binada üst üste duran her seviye.", "ornek": "طبقه‌ی دوم شلوغ است.", "ornekOk": "Tabaqe-ye dovvom şolug ast.", "ornekTr": "İkinci kat kalabalık."},
  {"k": "آسانسور", "ok": "âsânsor", "t": "isim", "tr": "asansör", "tanim": "وسیله‌ای که آدم‌ها را بین طبقات بالا و پایین می‌برد.", "tanimTr": "İnsanları katlar arasında yukarı aşağı taşıyan araç.", "ornek": "آسانسور خراب است.", "ornekOk": "Âsânsor ḫarâb ast.", "ornekTr": "Asansör bozuk."},
  {"k": "فرش", "ok": "faraš", "t": "isim", "tr": "halı", "tanim": "پارچه‌ی بزرگ که کف اتاق را می‌پوشاند.", "tanimTr": "Oda zeminini örten büyük kumaş.", "ornek": "فرش قرمز قشنگ است.", "ornekOk": "Faraš-e qermez qašang ast.", "ornekTr": "Kırmızı halı güzel."},
  {"k": "مبل", "ok": "mobl", "t": "isim", "tr": "koltuk", "tanim": "وسیله‌ای نرم برای نشستن چند نفر.", "tanimTr": "Birkaç kişinin oturduğu yumuşak eşya.", "ornek": "مبل نرم است.", "ornekOk": "Mobl narm ast.", "ornekTr": "Koltuk yumuşak."},
  {"k": "یخچال", "ok": "yaḫčâl", "t": "isim", "tr": "buzdolabı", "tanim": "وسیله‌ای که غذا را سرد نگه می‌دارد.", "tanimTr": "Yiyecekleri soğuk tutan araç.", "ornek": "یخچال خالی است.", "ornekOk": "Yaḫčâl ḫâli ast.", "ornekTr": "Buzdolabı boş."},
  {"k": "تلویزیون", "ok": "televizyun", "t": "isim", "tr": "televizyon", "tanim": "وسیله‌ای که تصویر و صدا را نشان می‌دهد.", "tanimTr": "Görüntü ve ses gösteren araç.", "ornek": "تلویزیون روشن است.", "ornekOk": "Televizyun rowšan ast.", "ornekTr": "Televizyon açık."},
  {"k": "اجاق", "ok": "ojâq", "t": "isim", "tr": "ocak", "tanim": "وسیله‌ای که با آن غذا را گرم یا پخت می‌کنیم.", "tanimTr": "Yemeği ısıtıp pişirdiğimiz araç.", "ornek": "اجاق را روشن کن.", "ornekOk": "Ojâq-râ rowšan kon.", "ornekTr": "Ocağı yak."},
  {"k": "کمد", "ok": "komod", "t": "isim", "tr": "dolap", "tanim": "کابینتی برای نگه داشتن لباس و وسایل.", "tanimTr": "Kıyafet ve eşya saklamak için dolap.", "ornek": "کمد لباس‌ها را دارد.", "ornekOk": "Komod lebâs-hâ-râ dârad.", "ornekTr": "Dolap kıyafetleri tutuyor."},
  {"k": "کلید", "ok": "kelid", "t": "isim", "tr": "anahtar", "tanim": "وسیله‌ای فلزی که در قفل را باز یا بسته می‌کند.", "tanimTr": "Kilidi açıp kapatan metal alet.", "ornek": "کلید را گم کردم.", "ornekOk": "Kelid-râ gom kardam.", "ornekTr": "Anahtarı kaybettim."},
  {"k": "قفسه", "ok": "qafse", "t": "isim", "tr": "raf", "tanim": "تخته‌ای که روی دیوار یا در کابینت قرار می‌گیرد تا چیزها روی آن بگذاریم.", "tanimTr": "Duvarda ya da dolapta, üzerine eşya koymak için kullanılan tahta.", "ornek": "کتاب‌ها روی قفسه‌اند.", "ornekOk": "Ketâb-hâ ruy-e qafse-and.", "ornekTr": "Kitaplar rafta."},
  {"k": "پشت‌بام", "ok": "pošt-bâm", "t": "isim", "tr": "çatı", "tanim": "سقف صاف و بالای ساختمان.", "tanimTr": "Binanın düz üst yüzeyi.", "ornek": "روی پشت‌بام می‌ایستیم.", "ornekOk": "Ruy-e pošt-bâm mi~istim.", "ornekTr": "Çatının üstünde duruyoruz."},
  {"k": "باغچه", "ok": "bâğçe", "t": "isim", "tr": "küçük bahçe", "tanim": "قطعه‌ی کوچک زمین که گل و سبزی در آن می‌کاریم.", "tanimTr": "Çiçek ve sebze ektiğimiz küçük arazi parçası.", "ornek": "باغچه‌ی ما گل دارد.", "ornekOk": "Bâğçe-ye mâ gol dârad.", "ornekTr": "Bahçemizde çiçek var."}
 ],
 "hikaye": {"baslik": "خانه‌ی تازه", "baslikTr": "Taze Ev", "paragraflar": [
  ["امره امروز به خانه‌ی جدیدش رفت. خانه در طبقه سوم بود و او از پله بالا نرفت، چون آسانسور بود. وقتی در را باز کرد، یک راهرو باریک دید که به اتاق‌ها می‌رسید. آن‌جا هوا تازه و روشن بود، و نور خورشید از پنجره‌ها می‌تابید. او کیف کوچکش را روی زمین گذاشت و با خوشحالی به اطراف نگاه کرد.",
   "Emre bugün yeni evine gitti. Ev üçüncü kattaydı ve merdivenden değil, asansörle çıktı. Kapıyı açınca dar bir koridor gördü ve odalara uzanıyordu. Orada hava taze ve aydınlıktı; güneş pencerelerden içeri vuruyordu. Küçük çantasını yere koydu ve etrafına sevinçle baktı."],
  ["در آشپزخانه یک اجاق و یک یخچال بزرگ بود. کنار اجاق یک میز کوچک بود و روی آن یک گلدان سرخ گذاشته بودند. امره فکر کرد که صبح‌ها اینجا صبحانه خواهد خورد و با مادرش حرف خواهد زد.",
   "Mutfakta bir ocak ve büyük bir buzdolabı vardı. Ocağın yanında küçük bir masa vardı ve üstünde kırmızı bir vazo duruyordu. Emre sabahları burada kahvaltı edip annesiyle konuşacağını düşündü."],
  ["بعد، امره با کنجکاوی به حمام و دستشویی سر زد و همه جا را دید. حمام کنار راهرو بود و دستشویی هم درست جلوی آن. روی دیوار حمام یک آینه‌ی کوچک بود که صورتش را در آن دید و خندید.",
   "Sonra Emre meraklı meraklı banyoya ve tuvalete baktı; her yere göz attı. Banyo koridorun yanındaydı, tuvalet de tam önündeydi. Banyonun duvarında küçük bir ayna vardı; yüzüne bakıp güldü."],
  ["سارا هم با امره آمد. آن‌ها کنار هم در راهرو قدم زدند و درباره‌ی رنگ دیوارها حرف زدند. سارا گفت: «دیوار سفید بهتر است، اما شاید کمی رنگ آبی هم خوب باشد.» امره خندید و گفت: «آبی را انتخاب می‌کنیم، قول می‌دهم!»",
   "Sara da Emre'yle geldi. Koridorda yan yana yürüyüp duvarların rengi hakkında konuştular. Sara dedi ki: «Beyaz daha iyi, ama belki biraz mavi de güzel olur.» Emre güldü ve dedi ki: «Maviyi seçiyoruz, söz veriyorum!»"],
  ["بالکن کوچکی هم بود. روی بالکن چند گلدان گذاشته بودند و زیر بالکن یک خیابان شلوغ بود. امره در بالکن ایستاد و به ماشین‌ها نگاه کرد و هوای تازه را نفس کشید. پشت ساختمان یک حیاط کوچک و یک باغچه بود که همسایه‌ها سبزی کاشته بودند. زیرزمین خانه تاریک بود و امره آنجا نرفت.",
   "Küçük bir balkon da vardı. Balkonda birkaç saksı konmuştu ve balkonun altında kalabalık bir cadde vardı. Emre balkonda durup arabalara baktı ve temiz havayı içine çekti. Binanın arkasında küçük bir avlu ve komşuların sebze ektiği bir bahçe vardı. Bodrum karanlıktı ve Emre oraya inmedi."],
  ["امره وارد اتاق نشیمن شد. روی قفسه همان کمد چند کتاب و دفتر بود. زیر پنجره یک مبل نرم بود و روی زمین یک فرش قرمز. کنار در، یک کمد بزرگ بود و کلید خانه روی قفسه همان کمد بود. امره کلید را برداشت و گفت: «خانه‌ی ما آماده است!»",
   "Emre oturma odasına girdi. Dolabın rafında birkaç kitap ve defter vardı. Pencerenin altında yumuşak bir koltuk, yerde kırmızı bir halı vardı. Kapının yanında büyük bir dolap duruyordu ve evin anahtarı o dolabın rafındaydı. Emre anahtarı aldı ve dedi ki: «Evimiz hazır!»"],
  ["شب، سارا به خانه آمد و صدای باران روی پشت‌بام می‌آمد. آن‌ها روی مبل نشستند و تلویزیون را روشن کردند. پشت‌بام خانه از دور شهر را نشان می‌داد. امره فکر کرد که اینجا خانه‌ی خوبی برای زندگی است. سارا گفت: «اینجا جای خوبی است.» امره لبخند زد و گفت: «بله، خانه‌ی ما کوچک است، اما گرم است.»",
   "Akşam Sara geldi ve çatıya yağmur sesi geliyordu. Koltuğa oturup televizyonu açtılar. Çatıdan uzaktan şehir görünüyordu. Emre burasının yaşamak için iyi bir ev olduğunu düşündü. Sara dedi ki: «Burası güzel bir yer.» Emre gülümsedi ve dedi ki: «Evet, evimiz küçük ama sıcak.»"]
 ], "sorular": [
  {"s": "امره با چه وسیله‌ای به طبقه‌ی سوم رفت؟", "tr": "Emre üçüncü kata hangi araçla çıktı?", "c": ["آسانسور", "پله", "تاکسی"], "d": 0},
  {"s": "روی میز کنار اجاق چه چیزی بود؟", "tr": "Ocağın yanındaki masada ne vardı?", "c": ["گلدان سرخ", "کتاب", "چای"], "d": 0},
  {"s": "امره در حمام چه چیزی دید؟", "tr": "Emre banyoda ne gördü?", "c": ["یک آینه‌ی کوچک", "یک تلویزیون", "یک فرش"], "d": 0},
  {"s": "زیر پنجره‌ی اتاق نشیمن چه بود؟", "tr": "Oturma odasında pencerenin altında ne vardı?", "c": ["یک مبل نرم", "یک کمد", "یک یخچال"], "d": 0},
  {"s": "کلید خانه کجا بود؟", "tr": "Evin anahtarı nerede?", "c": ["روی قفسه‌ی کمد", "زیر تخت", "در حیاط"], "d": 0},
  {"s": "سارا درباره‌ی خانه چه گفت؟", "tr": "Sara evle ilgili ne dedi?", "c": ["اینجا جای خوبی است", "خانه خیلی بزرگ است", "هوا خیلی سرد است"], "d": 0},
  {"s": "پشت‌بام خانه چه چیزی را نشان می‌داد؟", "tr": "Çatı neyi gösteriyordu?", "c": ["شهر از دور", "دریا", "کوه"], "d": 0}],
  "ozet": {"tr": "Emre yeni evine geldi; mutfak, banyo, balkon ve oturma odasını gezdi.", "parca": ["امره", "خانه‌ی تازه", "را دید"], "sahte": ["خانه‌ی تازه‌ای", "هستم."]}}
}

if __name__ == "__main__":
    yaz(U)
