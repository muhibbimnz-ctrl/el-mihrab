# A1 Ünite 16 — Hava ve Mevsimler (sıfat cümlesi: هوا سرد است · خیلی، کمی، اصلاً · باران می‌آید)
# Çalıştır: python3 tools/farsca/a1_16.py  →  data/farsca-ders/a1-16.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "a1-16",
"giris": {"baslik": "Hava Nasıl?", "cumleler": [
 ["امروز هوا خیلی سرد است.", "Emruz havâ ḫeyli sard ast.", "Bugün hava çok soğuk."],
 ["فردا آفتابی است.", "Fardâ âftâbi ast.", "Yarın güneşli."],
 ["باران می‌آید.", "Bârân mi~âyad.", "Yağmur yağıyor."],
 ["این فصل بهار است.", "In fasl bahâr ast.", "Bu mevsim ilkbahar."],
 ["زمستان کمی برفی است.", "Zemestân kami barfi ast.", "Kış biraz karlı."],
 ["باد اصلاً نمی‌آید.", "Bâd asalan nemi~âyad.", "Hiç rüzgâr esmiyor."]]},
"gramer": {
 "baslik": "Sıfat Cümleleri ve Derecelendirme",
 "aciklama": "Hava ve durum, sıfatla kurulan cümlelerle anlatılır. Yapı: <span class='fa'>هوا + sıfat + است</span> = hava + sıfat + dır: <span class='fa'>هوا سرد است</span> = hava soğuk. Olumsuzda <span class='fa'>نیست</span> kullanılır: <span class='fa'>هوا سرد نیست</span>.<br><br>Derece belirteçleri sıfattan önce gelir: <span class='fa'>خیلی</span> (çok)، <span class='fa'>کمی</span> (biraz)، <span class='fa'>اصلاً</span> (hiç). Yağış için <span class='fa'>باران می‌آید</span> (yağmur yağıyor) kalıbı kullanılır.",
 "tablolar": [
  {"baslik": "Mevsimler", "satirlar": [
   ["Farsça", "Okunuş", "Türkçe"],
   ["بهار", "bahâr", "ilkbahar"],
   ["تابستان", "tâbestân", "yaz"],
   ["پاییز", "pâyiz", "sonbahar"],
   ["زمستان", "zemestân", "kış"]]}
 ],
 "kartlar": [
  ["هوا خیلی سرد است", "hava çok soğuk", "هوا خیلی سرد است"],
  ["باران می‌آید", "yağmur yağıyor", "باران می‌آید"],
  ["کمی گرم", "biraz sıcak", "کمی گرم"],
  ["اصلاً باد نیست", "hiç rüzgâr yok", "اصلاً باد نیست"],
  ["فصل بهار", "ilkbahar mevsimi", "فصل بهار"],
  ["آسمان ابری است", "gökyüzü bulutlu", "آسمان ابری است"]],
 "notlar": [
  "<b>Derece:</b> <span class='fa'>خیلی</span> güçlü، <span class='fa'>کمی</span> zayıf، <span class='fa'>اصلاً</span> olumsuz anlamı verir: <span class='fa'>اصلاً گرم نیست</span> = hiç sıcak değil.",
  "<b>Hava durumu sorusu:</b> <span class='fa'>هوا چطور است؟</span> = hava nasıl?"],
 "ornekler": [
  ["امروز هوا خیلی گرم است.", "Emruz havâ ḫeyli garm ast.", "Bugün hava çok sıcak."],
  ["دیروز باران آمد.", "Diruz bârân âmad.", "Dün yağmur yağdı."],
  ["هوای بهار دلپذیر است.", "Havâ-ye bahâr delpazir ast.", "Bahar havası hoş."],
  ["آسمان امشب کمی ابری است.", "Âsemân emšab kami abri ast.", "Bu gece gökyüzü biraz bulutlu."],
  ["تابستان‌ها خیلی گرم است.", "Tâbestân-hâ ḫeyli garm ast.", "Yazları çok sıcak."],
  ["زمستان هوا سرد است.", "Zemestân havâ sard ast.", "Kışın hava soğuk."],
  ["باد کمی تند است.", "Bâd kami tond ast.", "Rüzgâr biraz sert."],
  ["اصلاً برف نیست.", "Asalan barf nist.", "Hiç kar yok."],
  ["پاییز خیلی زیبا است.", "Pâyiz ḫeyli zibâ ast.", "Sonbahar çok güzel."],
  ["امروز هوا آفتابی است؟", "Emruz havâ âftâbi ast?", "Bugün hava güneşli mi?"]]},
 "bosluk": [
  {"s": "امروز هوا خیلی ___ است.", "c": ["سرد", "سردی", "سردها"], "d": 0, "tr": "Bugün hava çok soğuk."},
  {"s": "فردا ___ می‌آید.", "c": ["باران", "برف‌ها", "بادها"], "d": 0, "tr": "Yarın yağmur yağacak."},
  {"s": "زمستان ___ برفی است.", "c": ["کمی", "اصلاً", "خیلی"], "d": 0, "tr": "Kış biraz karlı."},
  {"s": "اصلاً ___ نیست.", "c": ["باد", "بهار", "پاییز"], "d": 0, "tr": "Hiç rüzgâr yok."},
  {"s": "تابستان ___ گرم است.", "c": ["خیلی", "اصلاً", "کمی"], "d": 0, "tr": "Yaz çok sıcak."},
  {"s": "آسمان امروز ___ است.", "c": ["ابری", "ابرها", "ابرداری"], "d": 0, "tr": "Bugün gökyüzü bulutlu."}],
 "secim": [
  {"c": ["هوا سرد است.", "هوا سرد هست."], "d": 0, "neden": "Sıfat cümlesi است ile"},
  {"c": ["باران می‌آید.", "باران آمد می‌."], "d": 0, "neden": "Yağmur yağıyor kalıbı"},
  {"c": ["خیلی گرم است.", "گرم خیلی است."], "d": 0, "neden": "Derece belirteci sıfattan önce"},
  {"c": ["اصلاً باد نیست.", "اصلاً باد هست."], "d": 0, "neden": "Hiç ... yok: اصلاً ... نیست"},
  {"c": ["فصل بهار است.", "فصل بهارها است."], "d": 0, "neden": "Mevsim tekil"},
  {"c": ["کمی سرد است.", "کمی سردی است."], "d": 0, "neden": "Sıfat olarak سرد"}],
 "diyaloglar": [
  {"baslik": "Hava Durumu (Emre ve Sara)", "durum": "Emre ve Sara dışarı çıkmadan önce hava hakkında konuşuyor.",
   "kisiler": {"Emre": 0, "Sara": 1}, "satirlar": [
   ["Emre", "سارا، امروز هوا چطور است؟", "Sara, emruz havâ če-tor ast?", "Sara, bugün hava nasıl?"],
   ["Sara", "هوا خیلی سرد است و باران می‌آید.", "Havâ ḫeyli sard ast va bârân mi~âyad.", "Hava çok soğuk ve yağmur yağıyor."],
   ["Emre", "پس چتر بردار!", "Pas četr bebar!", "O zaman şemsiyeni al!"],
   ["Sara", "چتر ندارم. تو داری؟", "Četr nadâram. To dâri?", "Şemsiyem yok. Sende var mı?"],
   ["Emre", "بله، اما کمی کوچک است.", "Bale, ammâ kami kučak ast.", "Evet, ama biraz küçük."],
   ["Sara", "اشکالی ندارد. بیا زیر آن درخت بایستیم.", "Eškâli nadârad. Biyâ zir-e ân derax bâyestim.", "Sorun değil. Gel şu ağacın altında duralım."],
   ["Emre", "باشد. هوای بهار هم که سرد نیست؟", "Bâšad. Havâ-ye bahâr ham ke sard nist?", "Tamam. Bahar havası da soğuk değil mi?"],
   ["Sara", "نه، کمی سرد است، اما اصلاً بد نیست.", "Na, kami sard ast, ammâ asalan bad nist.", "Hayır, biraz soğuk ama hiç de kötü değil."],
   ["Emre", "فردا چطور؟ آفتابی است؟", "Fardâ če-tor? Âftâbi ast?", "Yarın nasıl? Güneşli mi?"],
   ["Sara", "گفتند فردا آفتابی است و باد هم کم است.", "Goftand fardâ âftâbi ast va bâd ham kam ast.", "Dediler yarın güneşli olacakmış ve rüzgâr da az olacak."],
   ["Emre", "عالی است. پس با هم گردش می‌کنیم.", "Âli ast. Pas bâ ham gardeš mi~konim.", "Harika. O zaman birlikte gezeriz."],
   ["Sara", "باشد. تابستان‌ها هم خیلی گرم است، پس بهار بهتر است.", "Bâšad. Tâbestân-hâ ham ḫeyli garm ast, pas bahâr behtar ast.", "Olur. Yazlar da çok sıcak, o yüzden bahar daha iyi."],
   ["Emre", "با تو موافقم. پاییز هم زیباست.", "Bâ to movâfeqam. Pâyiz ham zibâ ast.", "Sana katılıyorum. Sonbahar da güzel."],
   ["Sara", "بله، برگ‌ها رنگی می‌شوند!", "Bale, barg-hâ rangi mi~šavand!", "Evet, yapraklar renklenir!"]]},
  {"baslik": "Kış Hazırlığı (Meryem ve Ali)", "durum": "Meryem ve Ali kış için hazırlık yapıyor.",
   "kisiler": {"Meryem": 0, "Ali": 1}, "satirlar": [
   ["Meryem", "علی، زمستان نزدیک است. آماده‌ای؟", "'Ali, zemestân nazdik ast. Âmâde-i?", "Ali, kış yaklaşıyor. Hazır mısın?"],
   ["Ali", "هنوز برف نیامده، اما هوا کمی سرد شده.", "Hanuz barf nayâmade, ammâ havâ kami sard šode.", "Henüz kar yağmadı, ama hava biraz soğudu."],
   ["Meryem", "باید پالتو بخری. هوا اصلاً گرم نیست.", "Bâyad pâlto bḫari. Havâ asalan garm nist.", "Mont almalısın. Hava hiç sıcak değil."],
   ["Ali", "باشد. اما باران هم می‌آید، پس چتر لازم است.", "Bâšad. Ammâ bârân ham mi~âyad, pas četr lâzem ast.", "Olur. Ama yağmur da yağıyor, o yüzden şemsiye lazım."],
   ["Meryem", "من هم یک چتر بزرگ دارم.", "Man ham yek četr-e bozorg dârâm.", "Benim de büyük bir şemsiyem var."],
   ["Ali", "عالی است! فصل پاییز را دوست داری؟", "Âli ast! Fasl-e pâyiz-râ dust dâri?", "Harika! Sonbahar mevsimini sever misin?"],
   ["Meryem", "بله، ولی زمستان را بیشتر دوست دارم.", "Bale, ammâ zemestân-râ bištar dust dârâm.", "Evet, ama kışı daha çok severim."],
   ["Ali", "چرا؟", "Čerâ?", "Neden?"],
   ["Meryem", "چون برف زیبا است و خیابان‌ها سفید می‌شوند.", "Čon barf zibâ ast va ḫiyâbân-hâ sefid mi~šavand.", "Çünkü kar güzel ve caddeler beyaz oluyor."],
   ["Ali", "اما باد هم خیلی سرد است.", "Ammâ bâd ham ḫeyli sard ast.", "Ama rüzgâr da çok soğuk."],
   ["Meryem", "درست است، اما من کمی گرم می‌پوشم.", "Dorost ast, ammâ man kami garm mi~pušam.", "Doğru, ama ben biraz sıcak giyinirim."],
   ["Ali", "پس قرار ما برای قهوه‌ی گرم؟", "Pas qarâr-e mâ barây-e qahve-ye garm?", "O zaman sıcak kahve buluşması ayarlayalım mı?"],
   ["Meryem", "بله، کنار پنجره، وقتی برف می‌بارد!", "Bale, kenâr-e panjare, vaqti barf mi~bârad!", "Evet, pencere kenarında, kar yağarken!"],
   ["Ali", "بله، پس قرار گذاشتیم!", "Bale, pas qarâr gozâštim!", "Evet, o zaman anlaştık!"]]}
 ],
 "esle": [
  ["امروز هوا چطور است؟", "هوا خیلی سرد است."],
  ["فردا باران می‌آید؟", "بله، باران می‌آید."],
  ["کدام فصل را دوست داری؟", "من پاییز را دوست دارم."],
  ["باد هست؟", "نه، اصلاً باد نیست."],
  ["زمستان چطور است؟", "زمستان کمی برفی است."],
  ["تابستان گرم است؟", "بله، خیلی گرم است."]],
 "okuma": {"baslik": "Dört Fasl, Bir Şehir", "baslikTr": "Dört Mevsim, Bir Şehir", "paragraflar": [
  ["شهر ما فصل‌های متفاوتی دارد. بهار هوای خوبی دارد و باغ‌ها پر از گل می‌شوند. هوا خیلی گرم نیست، چون هوا دلپذیر است، و مردم بیشتر به پارک می‌روند.",
   "Şehrimizin farklı mevsimleri var. İlkbaharın havası güzeldir ve bahçeler çiçeklerle dolar. Hava çok sıcak olmaz, çünkü hava hoştur, ve insanlar daha çok parka gider."],
  ["تابستان‌ها هوا خیلی گرم است و آفتاب سوزان است. بیشتر خانواده‌ها عصرها به کنار رودخانه می‌روند. بعضی‌ها هم بستنی می‌خورند تا کمی خنک شوند.",
   "Yazları hava çok sıcak ve güneş yakıcıdır. Çoğu aile akşamları nehir kenarına gider. Bazıları da serinlemek için dondurma yer."],
  ["پاییز برگ‌ها را رنگی می‌کند. باد کمی تند می‌وزد و باران هم گاهی می‌آید. مادرم می‌گوید: «پاییز بهترین فصل برای نوشتن است.» من هم با او موافقم.",
   "Sonbahar yaprakları renklendirir. Rüzgâr biraz sert eser ve yağmur da bazen yağar. Annem der ki: «Sonbahar yazmak için en iyi mevsimdir.» Ben de katılıyorum."],
  ["زمستان هوای سردی دارد و گاهی برف می‌بارد. وقتی برف می‌آید، خیابان‌ها سفید می‌شوند و بچه‌ها بیرون بازی می‌کنند. اما امسال زمستان کمی ملایم بود و اصلاً برف زیادی نیامد.",
   "Kış soğuk bir havaya sahiptir ve bazen kar yağar. Kar yağınca caddeler beyaza bürünür ve çocuklar dışarıda oynar. Ama bu yıl kış biraz ılımlıydı ve hiç çok kar yağmadı."],
  ["در همه‌ی این فصل‌ها، هوای این شهر زیباست. من هر وقت هوا آفتابی است از خانه بیرون می‌روم و کنار رودخانه قدم می‌زنم. آسمان آبی و خنکی باد، روز را شیرین می‌کند.",
   "Bu şehrin havası her mevsim güzeldir. Hava güneşli olduğunda evden çıkar ve nehir kenarında yürürüm. Mavi gökyüzü ve serin rüzgâr günü tatlandırır."]
 ], "sorular": [
  {"s": "بهار چه ویژگی‌ای دارد؟", "tr": "İlkbaharın özelliği nedir?", "c": ["هوای خوب و باغ پر از گل", "خیلی سرد", "همیشه برفی"], "d": 0},
  {"s": "در تابستان مردم عصرها کجا می‌روند؟", "tr": "Yazın insanlar akşamları nereye gider?", "c": ["کنار رودخانه", "به کارخانه", "به کتابخانه"], "d": 0},
  {"s": "مادر راوی کدام فصل را بهترین برای نوشتن می‌داند؟", "tr": "Anlatıcının annesi yazmak için hangi mevsimi en iyi bulur?", "c": ["پاییز", "زمستان", "تابستان"], "d": 0},
  {"s": "امسال زمستان چگونه بود؟", "tr": "Bu yılki kış nasıldı?", "c": ["کمی ملایم و کم برف", "خیلی سرد و پربرف", "گرم و آفتابی"], "d": 0},
  {"s": "راوی هر وقت هوا آفتابی باشد کجا می‌رود؟", "tr": "Anlatıcı hava güneşli olunca nereye gider?", "c": ["کنار رودخانه", "به مدرسه", "به بازار"], "d": 0}]},
 "kur": [
  {"tr": "Bugün hava çok soğuk.", "parca": ["امروز", "هوا خیلی", "سرد است."], "sahte": ["سردی‌ها", "هستم."]},
  {"tr": "Yağmur yağıyor.", "parca": ["باران", "می‌آید."], "sahte": ["بارانی", "می‌روم."]},
  {"tr": "Hiç rüzgâr yok.", "parca": ["اصلاً", "باد", "نیست."], "sahte": ["بادها", "هستیم."]},
  {"tr": "Kış biraz karlı.", "parca": ["زمستان", "کمی", "برفی است."], "sahte": ["برف‌ها", "هستم."]}],
 "kelimeler": [
  {"k": "باران", "ok": "bârân", "t": "isim", "tr": "yağmur", "tanim": "قطره‌های آب که از ابر به زمین می‌ریزند.", "tanimTr": "Buluttan yere düşen su damlaları.", "ornek": "باران می‌بارد.", "ornekOk": "Bârân mi~bârad.", "ornekTr": "Yağmur yağıyor."},
  {"k": "برف", "ok": "barf", "t": "isim", "tr": "kar", "tanim": "بارشی سفید و سرد که از آسمان می‌بارد.", "tanimTr": "Gökyüzünden yağan beyaz, soğuk yağış.", "ornek": "برف سفید است.", "ornekOk": "Barf sefid ast.", "ornekTr": "Kar beyaz."},
  {"k": "آفتاب", "ok": "âftâb", "t": "isim", "tr": "güneş", "tanim": "ستاره‌ای که روشنایی و گرما به زمین می‌دهد.", "tanimTr": "Dünyaya ışık ve ısı veren yıldız.", "ornek": "آفتاب گرم است.", "ornekOk": "Âftâb garm ast.", "ornekTr": "Güneş sıcak."},
  {"k": "ابر", "ok": "abr", "t": "isim", "tr": "bulut", "tanim": "توده‌ای سفید یا خاکستری در آسمان.", "tanimTr": "Gökyüzünde beyaz ya da gri yığın.", "ornek": "ابر در آسمان است.", "ornekOk": "Abr dar âsemân ast.", "ornekTr": "Gökte bulut var."},
  {"k": "باد", "ok": "bâd", "t": "isim", "tr": "rüzgâr", "tanim": "حرکت هوا از یک جا به جای دیگر.", "tanimTr": "Havanın bir yerden başka yere hareketi.", "ornek": "باد تند است.", "ornekOk": "Bâd tond ast.", "ornekTr": "Rüzgâr sert."},
  {"k": "طوفان", "ok": "tufân", "t": "isim", "tr": "fırtına", "tanim": "باد شدید همراه با باران یا برف.", "tanimTr": "Yağmur ya da karla birlikte şiddetli rüzgâr.", "ornek": "طوفان آمد.", "ornekOk": "Tufân âmad.", "ornekTr": "Fırtına geldi."},
  {"k": "مه", "ok": "meh", "t": "isim", "tr": "sis", "tanim": "ابری سفید و نازک که نزدیک زمین است.", "tanimTr": "Yere yakın, beyaz ve ince bulut.", "ornek": "صبح مه است.", "ornekOk": "Sobh meh ast.", "ornekTr": "Sabah sisli."},
  {"k": "سرد", "ok": "sard", "t": "sıfat", "tr": "soğuk", "tanim": "دمای کم داشتن.", "tanimTr": "Sıcaklığının düşük olması.", "ornek": "آب سرد است.", "ornekOk": "Âb sard ast.", "ornekTr": "Su soğuk."},
  {"k": "گرم", "ok": "garm", "t": "sıfat", "tr": "sıcak", "tanim": "دمای زیاد داشتن.", "tanimTr": "Sıcaklığının yüksek olması.", "ornek": "چای گرم است.", "ornekOk": "Çây garm ast.", "ornekTr": "Çay sıcak."},
  {"k": "خنک", "ok": "konok", "t": "sıfat", "tr": "serin", "tanim": "نه سرد و نه گرم، اما کمی خنک.", "tanimTr": "Ne soğuk ne sıcak, hafif serin.", "ornek": "هوا خنک است.", "ornekOk": "Havâ konok ast.", "ornekTr": "Hava serin."},
  {"k": "بهار", "ok": "bahâr", "t": "isim", "tr": "ilkbahar", "tanim": "فصلی که گل‌ها باز می‌شوند.", "tanimTr": "Çiçeklerin açtığı mevsim.", "ornek": "بهار فصل زیبایی است.", "ornekOk": "Bahâr fasl-e zibâyi ast.", "ornekTr": "İlkbahar güzel bir mevsim."},
  {"k": "تابستان", "ok": "tâbestân", "t": "isim", "tr": "yaz", "tanim": "گرم‌ترین فصل سال.", "tanimTr": "Yılın en sıcak mevsimi.", "ornek": "تابستان طولانی است.", "ornekOk": "Tâbestân tulâni ast.", "ornekTr": "Yaz uzun."},
  {"k": "پاییز", "ok": "pâyiz", "t": "isim", "tr": "sonbahar", "tanim": "فصلی که برگ درختان زرد یا قرمز می‌شود.", "tanimTr": "Ağaç yapraklarının sarı ya da kırmızıya döndüğü mevsim.", "ornek": "پاییز برگ‌ریز است.", "ornekOk": "Pâyiz barg-riz ast.", "ornekTr": "Sonbahar yaprak döker."},
  {"k": "زمستان", "ok": "zemestân", "t": "isim", "tr": "kış", "tanim": "سردترین فصل سال.", "tanimTr": "Yılın en soğuk mevsimi.", "ornek": "زمستان سرد است.", "ornekOk": "Zemestân sard ast.", "ornekTr": "Kış soğuk."},
  {"k": "فصل", "ok": "fasl", "t": "isim", "tr": "mevsim", "tanim": "هر یک از چهار بخش سال.", "tanimTr": "Yılın dört bölümünden her biri.", "ornek": "کدام فصل را دوست داری؟", "ornekOk": "Kodâm fasl-râ dust dâri?", "ornekTr": "Hangi mevsimi seviyorsun?"},
  {"k": "رعد", "ok": "ra'd", "t": "isim", "tr": "gök gürültüsü", "tanim": "صدایی که در آسمان هنگام باران شنیده می‌شود.", "tanimTr": "Yağmur sırasında gökte duyulan ses.", "ornek": "رعد می‌زند.", "ornekOk": "Ra'd mi~zanad.", "ornekTr": "Gök gürlüyor."},
  {"k": "برق", "ok": "barq", "t": "isim", "tr": "şimşek, elektrik", "tanim": "نوری درخشان در آسمان هنگام طوفان.", "tanimTr": "Fırtınada gökte çakan parlak ışık.", "ornek": "برق زد.", "ornekOk": "Barq zad.", "ornekTr": "Şimşek çaktı."},
  {"k": "آسمان", "ok": "âsemân", "t": "isim", "tr": "gökyüzü", "tanim": "فضای بالای سر ما که آبی یا ابری است.", "tanimTr": "Başımızın üstündeki, mavi ya da bulutlu boşluk.", "ornek": "آسمان آبی است.", "ornekOk": "Âsemân âbi ast.", "ornekTr": "Gökyüzü mavi."},
  {"k": "بارانی", "ok": "bârâni", "t": "sıfat", "tr": "yağmurlu", "tanim": "روزی که باران می‌بارد.", "tanimTr": "Yağmurun yağdığı gün.", "ornek": "روز بارانی است.", "ornekOk": "Ruz-e bârâni ast.", "ornekTr": "Gün yağmurlu."},
  {"k": "آفتابی", "ok": "âftâbi", "t": "sıfat", "tr": "güneşli", "tanim": "روزی که آفتاب روشن است.", "tanimTr": "Güneşin parladığı gün.", "ornek": "هوا آفتابی است.", "ornekOk": "Havâ âftâbi ast.", "ornekTr": "Hava güneşli."},
  {"k": "خیلی", "ok": "ḫeyli", "t": "zarf", "tr": "çok", "tanim": "زیاد بودن چیزی.", "tanimTr": "Bir şeyin çok olması.", "ornek": "خیلی خوب است.", "ornekOk": "Ḫeyli ḫub ast.", "ornekTr": "Çok iyi."},
  {"k": "اصلاً", "ok": "asalan", "t": "zarf", "tr": "hiç", "tanim": "برای تأکید بر نبودن چیزی.", "tanimTr": "Bir şeyin hiç olmadığını vurgulamak için.", "ornek": "اصلاً نمی‌دانم.", "ornekOk": "Asalan nemi~dânam.", "ornekTr": "Hiç bilmiyorum."}
 ],
 "hikaye": {"baslik": "Hava Değişiyor", "baslikTr": "Hava Değişiyor", "paragraflar": [
  ["امروز صبح، وقتی از خواب بیدار شدم، آسمان ابری بود و هوا خیلی سرد نبود. پنجره را باز کردم و بوی باران را حس کردم. مه کم‌رنگی روی خیابان نشسته بود و درخت‌ها آرام تکان می‌خوردند.",
   "Bugün sabah uyandığımda gökyüzü bulutluydu ve hava çok soğuk değildi. Pencereyi açtım ve yağmur kokusunu duydum. Caddenin üstünde hafif bir sis duruyordu ve ağaçlar yavaşça sallanıyordu."],
  ["قرار بود امروز با دوستم سارا به پارک برویم، اما هوا تغییر کرد. ابرها سیاه شدند و باد تندی وزید. کمی بعد، باران شروع به باریدن کرد و صدای رعد را از دور شنیدیم و صدای باران را روی شیشه گوش دادیم.",
   "Bugün arkadaşım Sara ile parka gidecektik, ama hava değişti. Bulutlar kararıp rüzgâr sertleşti. Kısa süre sonra yağmur yağmaya başladı ve uzaktan gök gürültüsü duyduk."],
  ["سارا زنگ زد و گفت: «باران می‌آید، اما نگران نباش. اگر آفتابی شد، بیا.» من چترم را برداشتم و آرام از خانه بیرون رفتم. خیابان‌ها خیس بود و برق زد، اما من آرام قدم زدم.",
   "Sara aradı ve dedi ki: «Yağmur yağıyor ama endişelenme. Güneşli olursa gel.» Şemsiyemi alıp sessizce evden çıktım. Caddeler ıslaktı ve şimşek çaktı, ama ben sakin sakin yürüdüm."],
  ["بعد از نیم ساعت، ابرها کم شدند و نسیم ملایمی وزید و آفتاب از پشت آن‌ها بیرون آمد. هوا خنک و تازه شد. مردم دوباره به خیابان آمدند و بچه‌ها در کنار جوی آب بازی کردند.",
   "Yarım saat sonra bulutlar seyreldi ve hafif bir esinti esti ve güneş aralarından çıktı. Hava serin ve tazelenmiş oldu. İnsanlar yeniden caddeye çıktı ve çocuklar su birikintisinin kenarında oynadı."],
  ["وقتی به پارک رسیدم، سارا منتظرم بود و از دیدن من خوشحال شد. او گفت: «ببین، هوا عوض شد!» و ما کنار یک درخت بزرگ نشستیم و چای داغ نوشیدیم. کمی هم باد آمد و برگ‌های خشک روی زمین پخش شدند.",
   "Parka vardığımda Sara beni bekliyordu ve beni görünce sevindi. Dedi ki: «Bak, hava değişti!» Büyük bir ağacın altına oturduk ve sıcak çay içtik. Biraz rüzgâr esti ve kuru yapraklar yere saçıldı."],
  ["ما درباره‌ی فصل‌ها و هوای شهر حرف زدیم. سارا گفت که بهار را بیشتر دوست دارد، اما من پاییز را ترجیح می‌دهم. او گفت: «پاییز هم زیباست، اما زمستان برف دارد.» هر دو خندیدیم و بعد با هم بستنی خوردیم و از هوای امروز راضی بودیم.",
   "Mevsimler ve şehrin havası hakkında konuştuk. Sara ilkbaharı daha çok sevdiğini söyledi, ama ben sonbaharı tercih ederim. Dedi ki: «Sonbahar da güzel, ama kışın kar var.» İkimiz de güldük ve sonra birlikte dondurma yedik. Bugünkü havadan ikimiz de memnunduk."],
  ["یادم می‌آید که تابستان گذشته هم یک طوفان مشابه آمده بود. آن روز هوا خیلی گرم بود و ناگهان ابر بزرگی از افق بالا آمد. اصلاً فکرش را نمی‌کردیم که طوفان این‌قدر زود برسد. امسال، هر فصل که شروع می‌شود، من همیشه به این روزهای بارانی فکر می‌کنم. این فصل برای من خاطره‌ی خوبی است.",
   "Geçen yaz da benzer bir fırtına geldiğini hatırlıyorum. O gün hava çok sıcaktı ve birden ufuktan büyük bir bulut yükseldi. Fırtınanın bu kadar erken geleceğini hiç düşünmemiştik. Bu yıl her mevsim başladığında bu yağmurlu günleri hep düşünürüm. Bu mevsim benim için güzel bir anı."],
  ["عصر، وقتی هوا دوباره صاف شد، به خانه برگشتیم. آسمان آبی و روشن بود و همه‌جا بوی خاک بارانی می‌آمد. فکر کردم که اگر هوا این‌قدر سریع عوض می‌شود، پس باید همیشه یک چتر کوچک در کیفم داشته باشم.",
   "Akşam, hava yeniden açılınca eve döndük. Gökyüzü mavi ve parlaktı, her yerden yağmur kokusu geliyordu. Hava bu kadar hızlı değişiyorsa, çantamda hep küçük bir şemsiye bulundurmam gerektiğini düşündüm."]
 ], "sorular": [
  {"s": "راوی صبح که بیدار شد آسمان چگونه بود؟", "tr": "Anlatıcı sabah uyandığında gökyüzü nasıldı?", "c": ["ابری", "کاملاً آفتابی", "برفی"], "d": 0},
  {"s": "باران چه موقع شروع شد؟", "tr": "Yağmur ne zaman başladı?", "c": ["وقتی قرار بود به پارک بروند", "شب", "صبح زود"], "d": 0},
  {"s": "سارا به راوی چه گفت؟", "tr": "Sara anlatıcıya ne dedi?", "c": ["اگر آفتابی شد بیا", "چتر را بگذار", "در خانه بمان"], "d": 0},
  {"s": "سارا کدام فصل را بیشتر دوست داشت؟", "tr": "Sara hangi mevsimi daha çok severdi?", "c": ["بهار", "زمستان", "تابستان"], "d": 0},
  {"s": "راوی فکر کرد که باید در کیفش چه داشته باشد؟", "tr": "Anlatıcı çantasında ne bulundurması gerektiğini düşündü?", "c": ["یک چتر کوچک", "یک بستنی", "یک کتاب"], "d": 0},
  {"s": "کدام کلمه به وضعیت هوا در پایان داستان مربوط است؟", "tr": "Hikâyenin sonunda hava durumuyla ilgili hangi ifade geçer?", "c": ["آسمان آبی و روشن بود", "برف سنگین آمد", "باد خیلی سرد شد"], "d": 0}],
  "ozet": {"tr": "Anlatıcı bir yağmurlu sabahtan sonra havanın açıldığı ve arkadaşıyla mevsimler hakkında konuştuğu bir günü anlatıyor.", "parca": ["امروز هوا", "عوض شد", "و آسمان آبی شد."], "sahte": ["هواها", "هستیم."]}}
}

if __name__ == "__main__":
    yaz(U)
