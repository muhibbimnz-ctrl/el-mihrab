# A1 Ünite 20 — Arkadaşımı Anlatıyorum (üstünlük: ـترین · sıfat sırası · خیلی / بسیار)
# Çalıştır: python3 tools/farsca/a1_20.py  →  data/farsca-ders/a1-20.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "a1-20",
"giris": {"baslik": "Arkadaşımı Anlatıyorum", "cumleler": [
 ["نیما بهترین دوست من است.", "Nimâ behtarin-e dust-e man ast.", "Nima benim en iyi arkadaşım."],
 ["او یک دوست مهربان و باهوش است.", "U yek dust-e mehrabân va bâhuš ast.", "O nazik ve zeki bir arkadaş."],
 ["او خیلی خوش‌قلب است.", "U ḫeyli ḫoš-qalb ast.", "Çok iyi kalplidir."],
 ["بلندترین بچه‌ی گروه کیست؟", "Bolandtarin-e bačče-ye gorub kist?", "Grubun en uzun çocuğu kim?"],
 ["او بسیار شجاع است.", "U basiyâr šojâ' ast.", "O çok cesur."],
 ["این بزرگ‌ترین خانه‌ی محله است.", "In bozorg-tarin-e ḫâne-ye mahalle ast.", "Bu, mahalledeki en büyük ev."]]},
"gramer": {
 "baslik": "Üstünlük: ـترین ve sıfat sırası",
 "aciklama": "En üstünlük bildiren sıfatlar <span class='fa'>-ترین</span> ekiyle yapılır: <span class='fa'>بزرگ‌ترین</span> = en büyük، <span class='fa'>کوچک‌ترین</span> = en küçük. Yalnızca sıfatlar bu ekle kullanılır ve kendilerinden önce gelen isimle izafet yapılır: <span class='fa'>بهترین دوست</span> = en iyi arkadaş.<br><br><b>Düzensiz:</b> <span class='fa'>خوب</span> → <span class='fa'>بهترین</span>، <span class='fa'>بد</span> → <span class='fa'>بدترین</span>.<br><br><b>Sıfat sırası:</b> Farsçada sıfatlar isimden sonra gelir ve birden fazla sıfat <span class='fa'>و</span> ile bağlanır: <span class='fa'>یک دوست مهربان و باهوش</span> = nazik ve zeki bir arkadaş. Yalnızca bir sıfat varsa <span class='fa'>و</span> gerekmez.<br><br><b>خیلی ve بسیار:</b> İkisi de «çok» anlamına gelir. <span class='fa'>خیلی</span> konuşma dilinde daha yaygındır; <span class='fa'>بسیار</span> yazılı dilde ve resmi konuşmada tercih edilir.",
 "tablolar": [
  {"baslik": "Üstünlük örnekleri", "satirlar": [
   ["Sıfat", "En üstünlük", "Türkçe"],
   ["خوب", "بهترین", "en iyi"],
   ["بد", "بدترین", "en kötü"],
   ["بزرگ", "بزرگ‌ترین", "en büyük"],
   ["کوچک", "کوچک‌ترین", "en küçük"],
   ["بلند", "بلندترین", "en uzun"],
   ["زیبا", "زیباترین", "en güzel"]]}
 ],
 "kartlar": [
  ["بهترین دوست", "en iyi arkadaş", "بهترین دوست"],
  ["مهربان و باهوش", "nazik ve zeki", "مهربان و باهوش"],
  ["خیلی خوب", "çok iyi", "خیلی خوب"],
  ["بسیار زیبا", "çok güzel", "بسیار زیبا"],
  ["بلندترین بچه", "en uzun çocuk", "بلندترین بچه"],
  ["شجاع است", "cesur", "شجاع است"]],
 "notlar": [
  "<b>Sıfat sırası:</b> <span class='fa'>یک دوست مهربان</span> = nazik bir arkadaş. Sıfat isimden sonra gelir.",
  "<b>Sohbet:</b> <span class='fa'>او چطور آدمی است؟</span> = o nasıl biri? Cevap için sıfat yeterlidir."],
 "ornekler": [
  ["این کتاب بهترین کتاب من است.", "In ketâb behtarin ketâb-e man ast.", "Bu kitap benim en iyi kitabım."],
  ["شما بزرگ‌ترین خانواده‌ی محله هستید.", "Šomâ bozorg-tarin-e ḫânevâde-ye mahalle hastid.", "Siz mahallenin en büyük ailesisiniz."],
  ["او خیلی مهربان است.", "U ḫeyli mehrabân ast.", "O çok nazik."],
  ["این غذا بسیار خوشمزه است.", "In ḡazâ basiyâr ḫoš-mazze ast.", "Bu yemek çok lezzetli."],
  ["کدام شهر زیباترین است؟", "Kodâm šahr zibâ-tarin ast?", "Hangi şehir en güzel?"],
  ["او باهوش‌ترین دانش‌آموز است.", "U bâhuš-tarin dâneš-âmuz ast.", "O en zeki öğrenci."],
  ["خواهرم مهربان و خندان است.", "Ḫâhar-am mehrabân va ḫandân ast.", "Kız kardeşim nazik ve neşeli."],
  ["کوچک‌ترین بچه‌ی خانواده کیست؟", "Kučak-tarin-e bačče-ye ḫânevâde kist?", "Ailenin en küçük çocuğu kim?"],
  ["دوستم خیلی حرف می‌زند.", "Dustam ḫeyli ḥarf mi~zanad.", "Arkadaşım çok konuşuyor."],
  ["بدترین روز سال بود.", "Badtarin ruz-e sâl bud.", "Yılın en kötü günüydü."]]},
 "bosluk": [
  {"s": "نیما ___ دوست من است.", "c": ["بهترین", "خوب", "خوب‌تر"], "d": 0, "tr": "Nima benim en iyi arkadaşım."},
  {"s": "او یک دوست مهربان ___ باهوش است.", "c": ["و", "از", "اما"], "d": 0, "tr": "O nazik ve zeki bir arkadaş."},
  {"s": "او ___ شجاع است.", "c": ["بسیار", "بهترین", "کوچک‌ترین"], "d": 0, "tr": "O çok cesur."},
  {"s": "این ___ خانه‌ی محله است.", "c": ["بزرگ‌ترین", "بزرگ‌تر", "بزرگی"], "d": 0, "tr": "Bu, mahalledeki en büyük ev."},
  {"s": "کدام شهر ___ است؟", "c": ["زیباترین", "زیبا", "زیبایی"], "d": 0, "tr": "Hangi şehir en güzel?"},
  {"s": "این غذا ___ خوشمزه است.", "c": ["خیلی", "بهترین", "بلندترین"], "d": 0, "tr": "Bu yemek çok lezzetli."}],
 "secim": [
  {"c": ["بهترین دوست من", "دوست بهترین من"], "d": 0, "neden": "Üstünlük sıfatı isimden önce gelir (izafet)"},
  {"c": ["یک دوست مهربان و باهوش", "یک دوست باهوش و مهربان"], "d": 0, "neden": "Sıralama farklı olsa da ikisi de doğru; ilki daha yaygın"},
  {"c": ["خیلی خوب است.", "خیلی خوبی است."], "d": 0, "neden": "Sıfatla kullanım"},
  {"c": ["بلندترین بچه", "بلندترین بچه‌ها"], "d": 0, "neden": "Tekil için tekil"},
  {"c": ["بدترین روز", "بدترین روزها"], "d": 0, "neden": "Tekil isim"},
  {"c": ["این بزرگ‌ترین خانه است.", "این خانه بزرگ‌ترین است."], "d": 0, "neden": "Üstünlük sıfatı isimden önce"}],
 "diyaloglar": [
  {"baslik": "Arkadaşını Tanıtmak (Sara ve Ali)", "durum": "Sara, Ali'ye yeni arkadaşını anlatıyor.",
   "kisiler": {"Sara": 0, "Ali": 1}, "satirlar": [
   ["Sara", "علی، دوستم نیما را می‌شناسی؟", "Ali, dustam Nimâ-râ mi~šenâsi?", "Ali, arkadaşım Nima'yı tanıyor musun?"],
   ["Ali", "نه، او چطور آدمی است؟", "Na, u če-tor âdami ast?", "Hayır, nasıl biri?"],
   ["Sara", "او بسیار مهربان و باهوش است.", "U basiyâr mehrabân va bâhuš ast.", "Çok nazik ve zeki."],
   ["Ali", "پس او بهترین دوست تو است؟", "Pas u behtarin-e dust-e to ast?", "O zaman en iyi arkadaşın mı?"],
   ["Sara", "بله، او خیلی خوش‌قلب است.", "Bale, u ḫeyli ḫoš-qalb ast.", "Evet, çok iyi kalplidir."],
   ["Ali", "قد او چطور است؟", "Qad-e u če-tor ast?", "Boyu nasıl?"],
   ["Sara", "او بلندقد است، اما لاغر نیست.", "U boland-qad ast, ammâ lâḡar nist.", "Uzun boylu, ama zayıf değil."],
   ["Ali", "پیشانی و ابروهایش چطور است؟", "Pišâni va abruhâyaš če-tor ast?", "Alnı ve kaşları nasıl?"],
   ["Sara", "پیشانی‌اش بلند است و ابروهایش پرپشت.", "Pišâni-aš boland ast va abruhâyaš porpošt.", "Alnı geniş, kaşları kalın."],
   ["Ali", "اخلاقش چطور است؟ آیا پرحرف است؟", "Axlâqaš če-tor ast? Âyâ porḥarf ast?", "Huyu nasıl? Çok konuşur mu?"],
   ["Sara", "کمی پرحرف است، اما خیلی دوست‌داشتنی.", "Kami porḥarf ast, ammâ ḫeyli dust-dâštani.", "Biraz konuşkan ama çok sevilesi biri."],
   ["Ali", "او در درس‌ها هم کوشا است؟", "U dar dars-hâ ham kuša ast?", "Derslerinde de çalışkan mı?"],
   ["Sara", "بله، او کوشاترین شاگرد کلاس است.", "Bale, u kušâ-tarin-e šâgerd-e kelâs ast.", "Evet, sınıfın en çalışkan öğrencisi."],
   ["Ali", "من هم می‌خواهم با او آشنا شوم.", "Man ham mi~ḫâham bâ u âšnâ šavam.", "Ben de onunla tanışmak istiyorum."],
   ["Sara", "فردا او را به خانه‌ی ما دعوت می‌کنم.", "Fardâ u-râ be ḫâne-ye mâ da'vat mi~konam.", "Yarın onu evimize davet edeceğim."]]},
  {"baslik": "Kardeşi Tarif Etmek (Elif ve Reza)", "durum": "Elif, kardeşinin özelliklerini Reza'ya anlatıyor.",
   "kisiler": {"Elif": 0, "Reza": 1}, "satirlar": [
   ["Elif", "رضا، خواهرم را دیده‌ای؟", "Rezâ, ḫâhar-am-râ dide-ei?", "Reza, kız kardeşimi gördün mü?"],
   ["Reza", "نه، او چطور است؟", "Na, u če-tor ast?", "Hayır, nasıl biri?"],
   ["Elif", "او خیلی خندان و شاد است.", "U ḫeyli ḫandân va šâd ast.", "Çok neşeli ve mutlu."],
   ["Reza", "به نظرم کوچک‌ترین بچه‌ی خانواده است.", "Be nazar-am kučak-tarin-e bačče-ye ḫânevâde ast.", "Bence ailenin en küçük çocuğu."],
   ["Elif", "بله، اما باهوش‌ترین هم هست.", "Bale, ammâ bâhuš-tarin ham hast.", "Evet, ama en zekisi de o."],
   ["Reza", "او چه کار دوست دارد؟", "U če kâr dust dârad?", "Neyi sever?"],
   ["Elif", "نقاشی را بسیار دوست دارد.", "Naqqâši-râ basiyâr dust dârad.", "Resim yapmayı çok sever."],
   ["Reza", "نقاشی‌هایش زیباست؟", "Naqqâši-hâyaš zibâst?", "Resimleri güzel mi?"],
   ["Elif", "بله، بعضی از آن‌ها بهترین کار مدرسه است.", "Bale, ba'zi az ân-hâ behtarin-e kâr-e madrese ast.", "Evet, bazıları okulun en iyi işi."],
   ["Reza", "او خیلی مهربان به نظر می‌رسد.", "U ḫeyli mehrabân be nazar mi~resad.", "Çok nazik görünüyor."],
   ["Elif", "بله، همیشه به دیگران کمک می‌کند.", "Bale, hamiše be digarân komak mi~konad.", "Evet, her zaman başkalarına yardım eder."],
   ["Reza", "پس او از تو مهربان‌تر است؟", "Pas u az to mehrabân-tar ast?", "O zaman sen ondan daha az mı naziksin?"],
   ["Elif", "نه، ما هر دو بسیار مهربانیم!", "Na, mâ har do basiyâr mehrabânim!", "Hayır, ikimiz de çok naziğiz!"],
   ["Reza", "بسیار خوب. او را باید ببینم.", "Basiyâr ḫub. U-râ bâyad bebinam.", "Pekâlâ. Onu görmem gerek."]]}
 ],
 "esle": [
  ["نیما دوست توست؟", "بله، او بهترین دوست من است."],
  ["او چطور آدمی است؟", "او مهربان و باهوش است."],
  ["قد او چطور است؟", "او بلندقد است."],
  ["کدام کتاب بهترین است؟", "این کتاب بهترین کتاب من است."],
  ["این غذا چطور است؟", "خیلی خوشمزه است."],
  ["بدترین روز کی بود؟", "دیروز بدترین روز بود."]],
 "okuma": {"baslik": "Dostum Nima", "baslikTr": "Arkadaşım Nima", "paragraflar": [
  ["امروز می‌خواهم درباره‌ی بهترین دوستم، نیما، بنویسم. او مهربان است و همیشه به دیگران کمک می‌کند. هر وقت او را می‌بینم، با خنده به من سلام می‌کند و حالم خوب می‌شود.",
   "Bugün en iyi arkadaşım Nima hakkında yazmak istiyorum. O nazik ve her zaman başkalarına yardım eder. Onu her gördüğümde gülümseyerek bana selam verir ve moralim düzelir."],
  ["نیما در کلاس خیلی باهوش است و سوال‌های سخت را زود حل می‌کند. او در درس‌ها کوشا است و هر روز چند ساعت کتاب می‌خواند. معلم ما می‌گوید که او شاگرد بسیار خوبی است.",
   "Nima sınıfta çok zeki ve zor soruları çabuk çözer. Derslerinde çalışkandır ve her gün birkaç saat kitap okur. Öğretmenimiz onun çok iyi bir öğrenci olduğunu söyler."],
  ["او گاهی کمی تنبل است، اما وقتی کاری را شروع می‌کند، تا آخرش می‌ماند. در یک مسابقه، با وجود درد پا، تا خط پایان دوید. ما همه تعجب کردیم و او فقط خندید.",
   "Bazen biraz tembeldir, ama bir işe başladığında sonuna kadar devam eder. Bir yarışta ayağı ağrımasına rağmen bitiş çizgisine kadar koştu. Hepimiz şaşırdık, o ise sadece güldü."],
  ["این دوست من کمی پرحرف است و در جمع همیشه داستان‌های جالب تعریف می‌کند. اما به نظر من بهترین ویژگی‌اش مهربانی اوست. وقتی یک همکلاسی غمگین است، او کنارش می‌نشیند و گوش می‌دهد.",
   "Bu arkadaşım biraz konuşkandır ve toplulukta her zaman ilginç hikâyeler anlatır. Ama bence en iyi özelliği nazikliğidir. Bir sınıf arkadaşı üzgün olduğunda yanına oturur ve dinler."],
  ["ظاهر نیما هم جالب است: پیشانی بلند، ریش کوتاه و چشم‌هایی که همیشه می‌خندند. او لاغر است، اما وقتی ورزش می‌کند، قوی به نظر می‌رسد. من فکر می‌کنم خنده‌اش از قدش هم بلندتر است.",
   "Nima'nın görünüşü de ilginçtir: geniş bir alın, kısa sakal ve her zaman gülen gözler. Zayıftır, ama spor yaptığında güçlü görünür. Bence gülüşü boyundan bile uzundur."]
 ], "sorular": [
  {"s": "راوی درباره‌ی چه کسی می‌نویسد؟", "tr": "Anlatıcı kimden bahsediyor?", "c": ["دوستش نیما", "معلمش", "خواهرش"], "d": 0},
  {"s": "نیما در درس‌ها چگونه است؟", "tr": "Nima derslerde nasıl?", "c": ["کوشا و باهوش", "تنبل و بی‌حوصله", "پرحرف و شلوغ"], "d": 0},
  {"s": "نیما در مسابقه چه کرد؟", "tr": "Nima yarışta ne yaptı?", "c": ["با وجود درد پا تا خط پایان دوید", "مسابقه را ترک کرد", "به خانه رفت"], "d": 0},
  {"s": "به نظر راوی، بهترین ویژگی نیما چیست؟", "tr": "Anlatıcıya göre Nima'nın en iyi özelliği nedir?", "c": ["مهربانی", "قدش", "ظاهرش"], "d": 0},
  {"s": "ظاهر نیما چگونه توصیف شده است؟", "tr": "Nima'nın görünüşü nasıl anlatılmış?", "c": ["پیشانی بلند و ریش کوتاه", "موهای بلند و چشم‌های آبی", "قد کوتاه و چاق"], "d": 0},
  {"s": "نیما وقتی همکلاسی غمگین است چه می‌کند؟", "tr": "Nima bir sınıf arkadaşı üzgün olduğunda ne yapar?", "c": ["کنارش می‌نشیند و گوش می‌دهد", "او را تنها می‌گذارد", "با او دعوا می‌کند"], "d": 0},
  {"s": "راوی درباره‌ی خنده‌ی نیما چه می‌گوید؟", "tr": "Anlatıcı Nima'nın gülüşü hakkında ne diyor?", "c": ["از قدش هم بلندتر است", "خیلی بد است", "هیچ‌وقت دیده نمی‌شود"], "d": 0}]},

 "kur": [
  {"tr": "Nima benim en iyi arkadaşım.", "parca": ["نیما", "بهترین", "دوست", "من", "است."], "sahte": ["بدترین", "دیروز"]},
  {"tr": "O nazik ve zeki bir arkadaş.", "parca": ["او", "یک", "دوست", "مهربان", "و", "باهوش", "است."], "sahte": ["بسیار", "بلندترین"]},
  {"tr": "O çok cesur.", "parca": ["او", "بسیار", "شجاع", "است."], "sahte": ["بلندترین", "کوچک‌ترین"]},
  {"tr": "Bu, mahalledeki en büyük ev.", "parca": ["این", "بزرگ‌ترین", "خانه‌ی", "محله", "است."], "sahte": ["بزرگ‌تر", "بزرگی"]}],

 "kelimeler": [
  {"k": "مهربان", "ok": "mehrabân", "t": "sıfat", "tr": "nazik", "tanim": "کسی که با دیگران با محبت رفتار می‌کند.", "tanimTr": "Başkalarına sevgiyle davranan kimse.", "ornek": "او مهربان است.", "ornekOk": "U mehrabân ast.", "ornekTr": "O nazik."},
  {"k": "خندان", "ok": "ḫandân", "t": "sıfat", "tr": "gülümseyen", "tanim": "کسی که اغلب می‌خندد.", "tanimTr": "Sık gülen kimse.", "ornek": "او همیشه خندان است.", "ornekOk": "U hamiše ḫandân ast.", "ornekTr": "O her zaman gülümser."},
  {"k": "باهوش", "ok": "bâhuš", "t": "sıfat", "tr": "zeki", "tanim": "کسی که زود یاد می‌گیرد و فکرش تیز است.", "tanimTr": "Hızlı öğrenen, zihni keskin kimse.", "ornek": "او باهوش است.", "ornekOk": "U bâhuš ast.", "ornekTr": "O zeki."},
  {"k": "کوشا", "ok": "kušâ", "t": "sıfat", "tr": "çalışkan", "tanim": "کسی که با تلاش کار می‌کند.", "tanimTr": "Gayretle çalışan kimse.", "ornek": "او کوشا است.", "ornekOk": "U kušâ ast.", "ornekTr": "O çalışkan."},
  {"k": "شجاع", "ok": "šojâ'", "t": "sıfat", "tr": "cesur", "tanim": "کسی که از خطر نمی‌ترسد.", "tanimTr": "Tehlikeden korkmayan kimse.", "ornek": "او شجاع است.", "ornekOk": "U šojâ' ast.", "ornekTr": "O cesur."},
  {"k": "امین", "ok": "amîn", "t": "sıfat", "tr": "güvenilir", "tanim": "کسی که می‌توان به او اعتماد کرد.", "tanimTr": "Güvenilebilir kimse.", "ornek": "او امین است.", "ornekOk": "U amîn ast.", "ornekTr": "O güvenilir."},
  {"k": "تنبل", "ok": "tanbal", "t": "sıfat", "tr": "tembel", "tanim": "کسی که دوست ندارد کار کند.", "tanimTr": "Çalışmayı sevmeyen kimse.", "ornek": "او تنبل نیست.", "ornekOk": "U tanbal nist.", "ornekTr": "O tembel değil."},
  {"k": "پرحرف", "ok": "porḥarf", "t": "sıfat", "tr": "konuşkan", "tanim": "کسی که زیاد حرف می‌زند.", "tanimTr": "Çok konuşan kimse.", "ornek": "او پرحرف است.", "ornekOk": "U porḥarf ast.", "ornekTr": "O konuşkan."},
  {"k": "خوش‌قلب", "ok": "ḫoš-qalb", "t": "sıfat", "tr": "iyi kalpli", "tanim": "کسی که دل مهربان دارد.", "tanimTr": "Kalbi temiz, iyi niyetli kimse.", "ornek": "او خوش‌قلب است.", "ornekOk": "U ḫoš-qalb ast.", "ornekTr": "O iyi kalpli."},
  {"k": "بلندقد", "ok": "boland-qad", "t": "sıfat", "tr": "uzun boylu", "tanim": "کسی که قد بلندی دارد.", "tanimTr": "Boyu uzun kimse.", "ornek": "او بلندقد است.", "ornekOk": "U boland-qad ast.", "ornekTr": "O uzun boylu."},
  {"k": "لاغر", "ok": "lâḡar", "t": "sıfat", "tr": "zayıf", "tanim": "کسی که وزن کمی دارد.", "tanimTr": "Kilosu az olan kimse.", "ornek": "او لاغر است.", "ornekOk": "U lâḡar ast.", "ornekTr": "O zayıf."},
  {"k": "چاق", "ok": "čâq", "t": "sıfat", "tr": "şişman", "tanim": "کسی که وزن زیادی دارد.", "tanimTr": "Kilosu fazla olan kimse.", "ornek": "او چاق نیست.", "ornekOk": "U čâq nist.", "ornekTr": "O şişman değil."},
  {"k": "پیشانی", "ok": "pišânî", "t": "isim", "tr": "alın", "tanim": "بخش بالای صورت، بالای ابروها.", "tanimTr": "Yüzün kaşların üstündeki kısmı.", "ornek": "پیشانی او بلند است.", "ornekOk": "Pišânî-ye u boland ast.", "ornekTr": "Alnı geniş."},
  {"k": "ابرو", "ok": "abru", "t": "isim", "tr": "kaş", "tanim": "موهای بالای چشم.", "tanimTr": "Gözün üstündeki kıllar.", "ornek": "ابرو پرپشت دارد.", "ornekOk": "Abru porpošt dârad.", "ornekTr": "Kaşları kalın."},
  {"k": "ریش", "ok": "rîš", "t": "isim", "tr": "sakal", "tanim": "موهای چانه و گونه‌های مرد.", "tanimTr": "Erkeğin çene ve yanak kılları.", "ornek": "ریش کوتاه دارد.", "ornekOk": "Rîš-e kutâh dârad.", "ornekTr": "Kısa sakalı var."},
  {"k": "ظاهر", "ok": "zâher", "t": "isim", "tr": "görünüş", "tanim": "شکلی که آدم از بیرون دارد.", "tanimTr": "Bir kişinin dıştan görünüşü.", "ornek": "ظاهر او جالب است.", "ornekOk": "Zâher-e u jâleb ast.", "ornekTr": "Görünüşü ilginç."},
  {"k": "اخلاق", "ok": "axlâq", "t": "isim", "tr": "huy", "tanim": "رفتار و منش یک آدم.", "tanimTr": "Bir kişinin davranış ve karakteri.", "ornek": "اخلاق خوبی دارد.", "ornekOk": "Axlâq-e ḫubi dârad.", "ornekTr": "İyi bir huyu var."},
  {"k": "خنده", "ok": "ḫande", "t": "isim", "tr": "gülüş", "tanim": "حالتی که با صدا یا لبخند نشان داده می‌شود.", "tanimTr": "Ses ya gülümsemeyle belli olan hal.", "ornek": "خنده‌ی او زیباست.", "ornekOk": "Ḫande-ye u zibâst.", "ornekTr": "Gülüşü güzel."},
  {"k": "دوست‌داشتنی", "ok": "dust-dâštanî", "t": "sıfat", "tr": "sevimli", "tanim": "چیزی یا کسی که آدم او را دوست دارد.", "tanimTr": "İnsanın sevdiği, sevilesi kimse.", "ornek": "او دوست‌داشتنی است.", "ornekOk": "U dust-dâštanî ast.", "ornekTr": "O sevimli."},
  {"k": "همکلاسی", "ok": "hamkelâsî", "t": "isim", "tr": "sınıf arkadaşı", "tanim": "کسی که با آدم در یک کلاس درس می‌خواند.", "tanimTr": "Aynı sınıfta okuyan kişi.", "ornek": "همکلاسی من آمد.", "ornekOk": "Hamkelâsî-ye man âmad.", "ornekTr": "Sınıf arkadaşım geldi."}],

 "hikaye": {"baslik": "دوستم نیما", "baslikTr": "Arkadaşım Nima", "paragraflar": [
  ["امروز می‌خواهم درباره‌ی نیما بنویسم که بهترین دوست من است. او مهربان است و همیشه به دیگران کمک می‌کند. ظاهر او ساده است: قد بلند، موهای کوتاه و ابروهای پرپشت. هر وقت او را می‌بینم، با خنده به من سلام می‌کند.",
   "Bugün en iyi arkadaşım Nima hakkında yazmak istiyorum. O nazik biridir ve her zaman başkalarına yardım eder. Görünüşü sade: uzun boylu, kısa saçlı ve kalın kaşlı. Onu her gördüğümde gülümseyerek bana selam verir."],
  ["نیما در کلاس خیلی باهوش است و سوال‌های سخت را زود حل می‌کند. او در درس‌ها کوشا است و هر روز چند ساعت کتاب می‌خواند. معلم ما می‌گوید که او امین است؛ هرگز چیزی را از دیگران پنهان نمی‌کند.",
   "Nima sınıfta çok zekidir ve zor soruları çabuk çözer. Derslerinde çalışkandır ve her gün birkaç saat kitap okur. Öğretmenimiz onun güvenilir biri olduğunu söyler; başkalarından hiçbir şeyi saklamaz."],
  ["او گاهی کمی تنبل است، اما وقتی کاری را شروع می‌کند، تا آخرش می‌ماند. او شجاع است و در برابر مشکلات نمی‌ترسد. در یک مسابقه، با وجود درد پا، تا خط پایان دوید. ما همه تعجب کردیم و او فقط خندید.",
   "Bazen biraz tembeldir, ama bir işe başladığında sonuna kadar devam eder. Cesurdur ve zorluklardan korkmaz. Bir yarışta ayağı ağrımasına rağmen bitiş çizgisine kadar koştu. Hepimiz şaşırdık, o ise sadece güldü."],
  ["نیما کمی پرحرف است و در جمع همیشه داستان‌های جالب تعریف می‌کند. اما به نظر من او خوش‌قلب است و این اخلاق خوب او را دوست‌داشتنی کرده است. وقتی همکلاسی غمگین است، او کنارش می‌نشیند و گوش می‌دهد.",
   "Nima biraz konuşkandır ve toplulukta her zaman ilginç hikâyeler anlatır. Ama bence iyi kalplidir ve bu güzel huyu onu sevimli kılıyor. Bir sınıf arkadaşı üzgün olduğunda yanına oturur ve dinler."],
  ["قیافه‌ی نیما هم جالب است: پیشانی بلند، ابرو پرپشت و ریش کوتاه. او لاغر است، اما وقتی ورزش می‌کند، قوی به نظر می‌رسد. او بلندقد است و خنده او از قدش هم بلندتر است. او چاق نیست و همیشه خندان است.",
   "Nima'nın görünüşü de ilginçtir: geniş bir alın, kalın kaşlar ve kısa bir sakal. Zayıftır, ama spor yaptığında güçlü görünür. Uzun boyludur ve gülüşü boyundan bile uzundur. Şişman değildir ve her zaman gülümser."],
  ["در کل، نیما برای من مثل یک برادر است. وقتی خیلی خسته هستم، به خانه‌ی ما می‌آید و با هم شام می‌خوریم. او به من یاد داده که مهربانی از همه چیز مهم‌تر است. امیدوارم که همیشه دوست من بماند.",
   "Kısacası Nima benim için bir kardeş gibi. Çok yorgun olduğumda evimize gelir ve birlikte yemek yeriz. Bana nezaketin her şeyden önemli olduğunu öğretti. Hep arkadaşım olarak kalmasını umuyorum."],
  ["یک بار، وقتی من تنها بودم و کتابم را گم کرده بودم، نیما کتاب خودش را به من داد. او گفت: «تو هم برای من همین کار را می‌کنی.» از آن روز، ما بیشتر به هم اعتماد داریم و هر هفته با هم قدم می‌زنیم.",
   "Bir keresinde yalnızken kitabımı kaybetmiştim; Nima kendi kitabını bana verdi. «Sen de benim için aynısını yaparsın» dedi. O günden beri birbirimize daha çok güveniyoruz ve her hafta birlikte yürüyüşe çıkıyoruz."],
  ["کاش همه‌ی دوستان ما مثل نیما باشند. مهربانی، کوشش و صداقت، سه ویژگی مهم هستند که من از او یاد گرفته‌ام. همیشه به یاد دارم که دوستی واقعی یعنی کنار هم بودن در روزهای سخت. امیدوارم که من هم برای او دوست خوبی باشم. او واقعاً بهترین دوست من است.",
   "Keşke bütün arkadaşlarımız Nima gibi olsa. Nezaket, çaba ve dürüstlük, ondan öğrendiğim üç önemli özellik. Gerçek dostluğun zor günlerde birlikte olmak olduğunu her zaman hatırlıyorum. Umarım ben de ona iyi bir arkadaş olurum. O gerçekten benim en iyi arkadaşım."]
 ], "sorular": [
  {"s": "راوی درباره‌ی چه کسی می‌نویسد؟", "tr": "Anlatıcı kimden bahsediyor?", "c": ["دوستش نیما", "معلمش", "خواهرش"], "d": 0},
  {"s": "نیما در کلاس چگونه است؟", "tr": "Nima sınıfta nasıl?", "c": ["خیلی باهوش", "خیلی تنبل", "خیلی ساکت"], "d": 0},
  {"s": "معلم درباره‌ی نیما چه می‌گوید؟", "tr": "Öğretmen Nima hakkında ne diyor?", "c": ["او امین است", "او تنبل است", "او پرحرف نیست"], "d": 0},
  {"s": "نیما در مسابقه چه کرد؟", "tr": "Nima yarışta ne yaptı?", "c": ["با وجود درد پا تا خط پایان دوید", "مسابقه را ترک کرد", "به خانه رفت"], "d": 0},
  {"s": "به نظر راوی، نیما چه ویژگی دارد؟", "tr": "Anlatıcıya göre Nima'nın özelliği nedir?", "c": ["خوش‌قلب است", "چاق است", "پرخاشگر است"], "d": 0},
  {"s": "نیما وقتی راوی خسته است چه می‌کند؟", "tr": "Anlatıcı yorgun olduğunda Nima ne yapar?", "c": ["به خانه‌ی راوی می‌آید و شام می‌خورند", "او را تنها می‌گذارد", "کتاب می‌فروشد"], "d": 0},
  {"s": "راوی درباره‌ی ظاهر نیما چه می‌گوید؟", "tr": "Anlatıcı Nima'nın görünüşü hakkında ne diyor?", "c": ["پیشانی بلند و ریش کوتاه دارد", "موهای بلند و چشم‌های آبی دارد", "قد کوتاه و چاق است"], "d": 0}],
  "ozet": {"tr": "Anlatıcı en iyi arkadaşı Nima'yı zekâsı, çalışkanlığı, nazikliği ve görünüşüyle tanıtıyor.", "parca": ["امروز می‌خواهم درباره‌ی نیما بنویسم", "او مهربان است"], "sahte": ["دیروز بدترین روز", "بود."]}}
}

if __name__ == "__main__":
    yaz(U)
