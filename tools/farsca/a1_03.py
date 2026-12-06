# A1 Ünite 3 — Ailem (izafe: پدرِ من، خانهٔ ما؛ ezafe yazımı)
# Çalıştır: python3 tools/farsca/a1_03.py  →  data/farsca-ders/a1-03.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "a1-03",
"giris": {"baslik": "Ailemi Tanıtıyorum", "cumleler": [
 ["خانواده‌ی من پنج نفر است.", "Ḫânevâde-ye man panj nafar ast.", "Ailem beş kişiden oluşuyor."],
 ["پدرِ من معلم است.", "Pedar-e man mo'allem ast.", "Babam öğretmen."],
 ["مادرِ من در بیمارستان کار می‌کند.", "Mâdar-e man dar bimârestân kâr mi~konad.", "Annem hastanede çalışıyor."],
 ["برادرِ کوچکِ من دانش‌آموز است.", "Berâdar-e kučak-e man dânešâmuz ast.", "Küçük erkek kardeşim öğrenci."],
 ["خواهرِ بزرگم در آلمان زندگی می‌کند.", "Ḫâhar-e bozorgam dar Âlmân zendegi mi~konad.", "Büyük kız kardeşim Almanya'da yaşıyor."],
 ["خانهٔ ما در وسط شهر است.", "Ḫâne-ye mâ dar vasat-e şahr ast.", "Evimiz şehrin merkezinde."]]},
"gramer": {
 "baslik": "İzafe (ـِ) ve Yazımı",
 "aciklama": "İki isim yan yana gelip <b>birinin diğerine ait olduğunu</b> gösterirse aralarına <b>ـِ</b> (kasra) eklenir: <span class='fa'>پدرِ من</span> = babam (babam = babası ben). Türkçedeki «-ım, -im» iyeliğinin yerini bu ek alır, ama <b>sonra gelen</b> isim ek alır. Sessiz harfle biten kelimede kısa <b>ـِ</b> yazılır: <span class='fa'>پدرِ</span>، <span class='fa'>برادرِ</span>. <b>ه</b> ile biten kelimede <b>ـهٔ</b> yazılır: <span class='fa'>خانهٔ ما</span>. Sesli harfle (ـا، ـو، ـی) biten kelimede <b>ـیِ</b> kullanılır: <span class='fa'>خواهرِ</span> ama <span class='fa'>دایی‌ی من</span> gibi yazımlarda ara ـی okunur.",
 "tablolar": [
  {"baslik": "İzafe örnekleri", "satirlar": [
   ["İlk isim", "Türkçe", "İzafeli", "Okunuş", "Not"],
   ["پدر", "baba", "پدرِ من", "pedar-e man", "Sessiz harf → ـِ"],
   ["خانه", "ev", "خانهٔ ما", "ḫâne-ye mâ", "ه → ـهٔ"],
   ["خواهر", "kız kardeş", "خواهرِ من", "ḫâhar-e man", "Sessiz harf → ـِ"],
   ["دوست", "arkadaş", "دوستِ خوبِ من", "dust-e ḫub-e man", "Sıfat da ـِ alır"]]}
 ],
 "kartlar": [
  ["پدرِ من", "babam", "پدرِ من"],
  ["خانهٔ ما", "evimiz", "خانهٔ ما"],
  ["خواهرِ بزرگ", "büyük kız kardeş", "خواهرِ بزرگ"],
  ["دوستِ خوب", "iyi arkadaş", "دوستِ خوب"],
  ["مادرِ من", "annem", "مادرِ من"],
  ["برادرِ کوچک", "küçük erkek kardeş", "برادرِ کوچک"]],
 "notlar": [
  "<b>Sıra önemli:</b> Farsçada önce sahip olan isim gelir, sonra sahip olunan ya da onu niteleyen gelir: <span class='fa'>خانهٔ ما</span> = bizim ev.",
  "<b>Sıfat da izafe alır:</b> <span class='fa'>برادرِ کوچکِ من</span> = benim küçük erkek kardeşim. Sıfat isimden sonra gelir, aralarına ـِ girer."],
 "ornekler": [
  ["پدرِ من مهربان است.", "Pedar-e man mehrabân ast.", "Babam nazik."],
  ["مادرِ من آشپز خوبی است.", "Mâdar-e man âşpaz-e ḫubi ast.", "Annem iyi bir aşçı."],
  ["خانهٔ ما بزرگ است.", "Ḫâne-ye mâ bozorg ast.", "Evimiz büyük."],
  ["اتاقِ خواهرم کوچک است.", "Otâq-e ḫâhaderam kučak ast.", "Kız kardeşimin odası küçük."],
  ["همسرِ عمو در تهران زندگی می‌کند.", "Hamsar-e 'amu dar Tehrân zendegi mi~konad.", "Amcamın eşi Tahran'da yaşıyor."],
  ["نوهٔ پدربزرگ دانشجوست.", "Nave-ye pedarbozorg dânešju-st.", "Büyükbabanın torunu üniversite öğrencisi."],
  ["دختر خاله‌ام هنوز بچه است.", "Doḫtar-e ḫâle-am hanuz bačče ast.", "Teyzemin kızı hâlâ küçük."],
  ["خانم ما اهل کرمان است.", "Ḫânum-e mâ ahl-e Kermân ast.", "Hanımımız Kermanlı."],
  ["پسرِ عموی من بیست سال دارد.", "Pesar-e 'amu-ye man bist sâl dârad.", "Amcamın oğlu yirmi yaşında."],
  ["بچه‌های خاله در باغ بازی می‌کنند.", "Bačče-hâ-ye ḫâle dar bâq bâzi mi~konand.", "Teyzemin çocukları bahçede oynuyor."]]},
 "bosluk": [
  {"s": "پدرِ ___ معلم است.", "c": ["من", "ما", "تو"], "d": 0, "tr": "Babam öğretmen."},
  {"s": "خانهٔ ___ بزرگ است.", "c": ["ما", "من", "شما"], "d": 0, "tr": "Evimiz büyük."},
  {"s": "خواهرِ ___ در آلمان است.", "c": ["من", "ما", "آنها"], "d": 0, "tr": "Kız kardeşim Almanya'da."},
  {"s": "دوستِ خوبِ ___ اینجاست.", "c": ["تو", "ما", "آنها"], "d": 0, "tr": "Senin iyi arkadaşın burada."},
  {"s": "مادرِ ___ آشپز است.", "c": ["او", "من", "ما"], "d": 0, "tr": "Onun annesi aşçı."},
  {"s": "نوهٔ ___ دانشجو است.", "c": ["پدربزرگ", "پدربزرگم", "پدربزرگان"], "d": 0, "tr": "Büyükbabanın torunu öğrenci."}],
 "secim": [
  {"c": ["پدرِ من معلم است.", "پدر من معلم است."], "d": 0, "neden": "Sessiz harf biten isimde izafe ـِ yazılır"},
  {"c": ["خانهٔ ما بزرگ است.", "خانه‌ی ما بزرگ است."], "d": 0, "neden": "ه ile biten kelimede ـهٔ yazılır"},
  {"c": ["دوستِ خوبِ من آمد.", "دوست خوبِ من آمد."], "d": 0, "neden": "Sıfat da izafe alır"},
  {"c": ["برادرِ کوچکم اینجاست.", "برادر کوچکم اینجاست."], "d": 0, "neden": "Sessiz harf → izafe ـِ"},
  {"c": ["مادرِ شما آشپز است.", "مادرِ شما آشپزِ است."], "d": 0, "neden": "izafe sonrası isim ek almaz"},
  {"c": ["خواهر من در آلمان است.", "خواهرِ من در آلمان است."], "d": 1, "neden": "Sessiz harf biten isimde ـِ eksik olmamalı"}],
 "diyaloglar": [
  {"baslik": "Ailen Kaç Kişi? (Emre ve Sara)", "durum": "Kütüphanede Emre ve Sara ailelerini anlatıyor.",
   "kisiler": {"Emre": 0, "Sara": 1}, "satirlar": [
   ["Sara", "خانواده‌ی تو چند نفر است؟", "Ḫânevâde-ye toçand nafar ast?", "Ailen kaç kişi?"],
   ["Emre", "خانواده‌ی من پنج نفر است.", "Ḫânevâde-ye man panj nafar ast.", "Ailem beş kişi."],
   ["Sara", "پدرِ تو چه کار می‌کند؟", "Pedar-e to çe kâr mi~konad?", "Baban ne iş yapıyor?"],
   ["Emre", "پدرِ من معلم است. مادرِ من پرستار است.", "Pedar-e man mo'allem ast. Mâdar-e man parastâr ast.", "Babam öğretmen. Annem hemşire."],
   ["Sara", "برادر یا خواهر داری؟", "Berâdar yâ ḫâhar dâri?", "Kardeşin var mı?"],
   ["Emre", "بله، یک برادرِ کوچک و یک خواهرِ بزرگ دارم.", "Bale, yek berâdar-e kučak va yek ḫâhar-e bozorg dâram.", "Evet, bir küçük erkek ve bir büyük kız kardeşim var."],
   ["Sara", "خواهرِ بزرگ‌ت کجا زندگی می‌کند؟", "Ḫâhar-e bozorgat kojâ zendegi mi~konad?", "Büyük kız kardeşin nerede yaşıyor?"],
   ["Emre", "در آلمان. او دانشجوی پزشکی است.", "Dar Âlmân. U dânešju-ye pezeški ast.", "Almanya'da. O tıp öğrencisi."],
   ["Sara", "عالی است! من یک خواهرِ کوچک دارم.", "Âli ast! Man yek ḫâhar-e kučak dârum.", "Harika! Benim bir küçük kız kardeşim var."],
   ["Emre", "اسمش چیست؟", "Esmaš çist?", "Adı ne?"],
   ["Sara", "اسمش نازنین است. او دوازده سال دارد.", "Esmaš Nâzanin ast. U davâzdeh sâl dârad.", "Adı Nazanin. On iki yaşında."],
   ["Emre", "خانهٔ شما بزرگ است؟", "Ḫâne-ye šomâ bozorg ast?", "Eviniz büyük mü?"],
   ["Sara", "نه، کوچک است، اما خیلی قشنگ است.", "Na, kučak ast, ammâ ḫeyli ġašang ast.", "Hayır, küçük ama çok güzel."],
   ["Emre", "پس خوشحالم که شما را دیدم.", "Pas ḫoşḥâl-am ke šomâ-râ didam.", "O zaman sizinle tanışmak beni mutlu etti."],
   ["Sara", "من هم خوشحالم. تا فردا!", "Man ham ḫoşḥâlam. Tâ fardâ!", "Ben de mutluyum. Yarına kadar!"]]},
  {"baslik": "Aile Fotoğrafı (Meryem ve Ali)", "durum": "Meryem, Ali'ye aile fotoğrafını gösteriyor.",
   "kisiler": {"Meryem": 0, "Ali": 1}, "satirlar": [
   ["Meryem", "این عکسِ خانوادهٔ ماست.", "In 'akse-ye ḫânevâde-ye mâst.", "Bu bizim aile fotoğrafımız."],
   ["Ali", "این کیست؟", "In kist?", "Bu kim?"],
   ["Meryem", "این مادرِ من است. آن مرد پدرِ من است.", "In mâdar-e man ast. Ân mard pedar-e man ast.", "Bu annem. O adam babam."],
   ["Ali", "و این دختر کیست؟", "Va in doḫtar kist?", "Ya bu kız kim?"],
   ["Meryem", "او خاله‌ی من است، خاله‌ی ژیلا.", "U ḫâle-ye man ast, ḫâle-ye Zhilâ.", "O benim teyzem, Jila'nın teyzesi."],
   ["Ali", "خاله‌ات خیلی مهربان به نظر می‌رسد.", "Ḫâle-at ḫeyli mehrabân be nazar mi~resad.", "Teyzen çok nazik görünüyor."],
   ["Meryem", "بله، او معلم پیانو است. دختر او هم اینجاست.", "Bale, u mo'allem-e piyâno ast. Doḫtar-e u ham injâst.", "Evet, o piyano öğretmeni. Kızı da burada."],
   ["Ali", "پدربزرگ تو کجاست؟", "Pedarbozorg-e to kojâst?", "Büyükbaban nerede?"],
   ["Meryem", "پشت سر ما. او عکس‌ها را می‌گیرد.", "Pošt-e sar-e mâ. U 'aks-hâ-râ mi~girad.", "Arkamızda. Fotoğrafları çekiyor."],
   ["Ali", "خانواده‌تان خیلی بزرگ است!", "Ḫânevâde-tân ḫeyli bozorg ast!", "Aileniz çok kalabalık!"],
   ["Meryem", "بله، ما همیشه دور هم هستیم.", "Bale, mâ hamiše dur-e ham hastim.", "Evet, biz hep bir aradayız."],
   ["Ali", "عکس زیبایی است.", "'Aks-e zibâyi ast.", "Güzel bir fotoğraf."],
   ["Meryem", "متشکرم. این عکس را برای تو می‌فرستم.", "Mota'aššeram. In 'aks-râ barây-e to mi~ferestam.", "Teşekkürler. Bu fotoğrafı sana göndereceğim."],
   ["Ali", "ممنونم! خداحافظ.", "Mamnunam! Ḫodâḫâfez.", "Teşekkürler! Hoşça kal."],
   ["Meryem", "خداحافظ، علی!", "Ḫodâḫâfez, 'Ali!", "Hoşça kal Ali!"]]}
 ],
 "esle": [
  ["پدرِ شما کیست؟", "پدرِ من معلم است."],
  ["خانهٔ شما کجاست؟", "خانهٔ ما در وسط شهر است."],
  ["خواهرِ تو چه کار می‌کند؟", "خواهرِ من دانشجو است."],
  ["مادرِ شما کجا کار می‌کند؟", "مادرِ من در بیمارستان کار می‌کند."],
  ["دوستِ خوبِ تو کیست؟", "دوستِ خوبِ من امره است."],
  ["برادرِ کوچکِ شما چند ساله است؟", "برادرِ کوچک من ده ساله است."]],
 "okuma": {"baslik": "خانوادهٔ امره", "baslikTr": "Emre'nin Ailesi", "paragraflar": [
  ["امره در خانواده‌ای بزرگ زندگی می‌کند. پدرِ او معلمِ تاریخ است و مادرِ او در یک بیمارستان کار می‌کند. برادرِ کوچکِ امره، آرش، هنوز در مدرسه است. خواهرِ بزرگِ امره در آلمان درس می‌خواند.",
   "Emre kalabalık bir ailede yaşıyor. Babası tarih öğretmeni, annesi bir hastanede çalışıyor. Emre'nin küçük erkek kardeşi Arş hâlâ okulda. Büyük kız kardeşi Almanya'da okuyor."],
  ["خانهٔ آنها در بورسا است. خانه کوچک نیست، اما باغِ بزرگی دارد. مادرِ امره در باغ گل می‌کارد و پدرِ امره روزهای جمعه کتاب می‌خواند. همه‌ی اعضای خانواده شب‌ها دور میزِ شام جمع می‌شوند.",
   "Evleri Bursa'da. Ev küçük değil, büyük bir bahçesi var. Emre'nin annesi bahçede çiçek diker, babası cuma günleri kitap okur. Aile üyelerinin hepsi akşamları yemek masasının etrafında toplanır."],
  ["امره می‌گوید: «خانواده‌ی من برای من مهم است.» او به خانواده‌اش زنگ می‌زند و از حال همه می‌پرسد. او دوستِ صمیمیِ خواهرش است و هر هفته با او حرف می‌زند. هر سال امره با خانواده‌اش به شمال می‌رود و کنار دریا چادر می‌زنند.",
   "Emre diyor ki: «Ailem benim için önemli.» Ailesini arar ve herkesin halini sorar. Kız kardeşinin yakın arkadaşıdır ve her hafta onunla konuşur. Her yıl ailesiyle kuzeye tatile gider ve denizin kenarında çadır kurarlar."],
  ["بعضی وقت‌ها عمو و خاله‌ی امره هم به خانه می‌آیند. آن‌ها با پدر و مادر امره چای می‌نوشند و از خاطرات جوانی‌شان حرف می‌زنند. نوه‌ی کوچک آن‌ها هم گاهی به خانه‌ی پدربزرگ می‌رود و مادربزرگ برایش قصه می‌گوید.",
   "Bazen Emre'nin amcası ve teyzesi de eve gelir. Emre'nin anne babasıyla çay içer ve gençlik anılarını anlatırlar. Küçük torunları da bazen büyükbabanın evine gider ve büyükanne ona masal anlatır."]
 ], "sorular": [
  {"s": "امره چند برادر دارد؟", "tr": "Emre'nin kaç erkek kardeşi var?", "c": ["یک", "دو", "هیچ"], "d": 0},
  {"s": "پدرِ امره چه کاره است؟", "tr": "Emre'nin babası ne iş yapıyor?", "c": ["معلم تاریخ", "پزشک", "کشاورز"], "d": 0},
  {"s": "خواهرِ بزرگِ امره کجا درس می‌خواند؟", "tr": "Emre'nin büyük kız kardeşi nerede okuyor?", "c": ["آلمان", "بورسا", "تهران"], "d": 0},
  {"s": "خانهٔ آنها چه چیزی دارد؟", "tr": "Evlerinde ne var?", "c": ["باغ بزرگ", "استخر", "کارخانه"], "d": 0},
  {"s": "امره به خانواده‌اش چه می‌کند؟", "tr": "Emre ailesine ne yapıyor?", "c": ["زنگ می‌زند", "نامه می‌نویسد", "کار می‌کند"], "d": 0}]},
 "kur": [
  {"tr": "Babam öğretmen.", "parca": ["پدرِ من", "معلم", "است."], "sahte": ["معلمِ", "هستیم."]},
  {"tr": "Evimiz büyük.", "parca": ["خانهٔ ما", "بزرگ", "است."], "sahte": ["بزرگم", "هستیم."]},
  {"tr": "Kız kardeşim Almanya'da.", "parca": ["خواهرِ من", "در آلمان", "است."], "sahte": ["خواهرم", "هستم."]},
  {"tr": "Annesi bir aşçı.", "parca": ["مادرِ او", "آشپز", "است."], "sahte": ["آشپزِ", "هستند."]},
  {"tr": "Onun teyzesi nazik.", "parca": ["خاله‌ی او", "مهربان", "است."], "sahte": ["مهربانِ", "هستی."]}],
 "kelimeler": [
  {"k": "پدر", "ok": "pedar", "t": "isim", "tr": "baba", "tanim": "مردی که فرزندِ خانواده است و آن‌ها را سرپرستی می‌کند.", "tanimTr": "Aileye bakan ve çocuklarının babası olan erkek.", "ornek": "پدر من معلم است.", "ornekOk": "Pedar-e man mo'allem ast.", "ornekTr": "Babam öğretmen."},
  {"k": "مادر", "ok": "mâdar", "t": "isim", "tr": "anne", "tanim": "زنی که فرزند دارد و به آن‌ها عشق می‌ورزد.", "tanimTr": "Çocuğu olan ve onlara bakan kadın.", "ornek": "مادر من مهربان است.", "ornekOk": "Mâdar-e man mehrabân ast.", "ornekTr": "Annem nazik."},
  {"k": "برادر", "ok": "berâdar", "t": "isim", "tr": "erkek kardeş", "tanim": "پسری که با ما از یک پدر و مادر است.", "tanimTr": "Aynı anne babadan olan erkek kardeş.", "ornek": "برادر من کوچک است.", "ornekOk": "Berâdar-e man kučak ast.", "ornekTr": "Erkek kardeşim küçük."},
  {"k": "خواهر", "ok": "ḫâhar", "t": "isim", "tr": "kız kardeş", "tanim": "دختری که با ما از یک پدر و مادر است.", "tanimTr": "Aynı anne babadan olan kız kardeş.", "ornek": "خواهر من دانشجو است.", "ornekOk": "Ḫâhar-e man dânešju ast.", "ornekTr": "Kız kardeşim öğrenci."},
  {"k": "پسر", "ok": "pesar", "t": "isim", "tr": "oğul, erkek çocuk", "tanim": "فرزند مذکر خانواده.", "tanimTr": "Ailenin erkek çocuğu.", "ornek": "پسر او اینجاست.", "ornekOk": "Pesar-e u injâst.", "ornekTr": "Onun oğlu burada."},
  {"k": "دختر", "ok": "doḫtar", "t": "isim", "tr": "kız, kız çocuk", "tanim": "فرزند مؤنث خانواده.", "tanimTr": "Ailenin kız çocuğu.", "ornek": "دختر خاله‌ام اینجاست.", "ornekOk": "Doḫtar-e ḫâle-am injâst.", "ornekTr": "Teyzemin kızı burada."},
  {"k": "خانواده", "ok": "ḫânevâde", "t": "isim", "tr": "aile", "tanim": "گروهی از افراد که با هم در یک خانه زندگی می‌کنند.", "tanimTr": "Birlikte yaşayan insanlar topluluğu.", "ornek": "خانواده‌ی ما بزرگ است.", "ornekOk": "Ḫânevâde-ye mâ bozorg ast.", "ornekTr": "Ailemiz kalabalık."},
  {"k": "بچه", "ok": "bačče", "t": "isim", "tr": "çocuk", "tanim": "انسان کوچکی که هنوز بزرگ نشده است.", "tanimTr": "Henüz büyümemiş küçük insan.", "ornek": "بچه‌ها در باغ بازی می‌کنند.", "ornekOk": "Bačče-hâ dar bâq bâzi mi~konand.", "ornekTr": "Çocuklar bahçede oynuyor."},
  {"k": "عمو", "ok": "'amu", "t": "isim", "tr": "amca (baba tarafı)", "tanim": "برادر پدر یا شوهرِ خاله.", "tanimTr": "Babanın erkek kardeşi.", "ornek": "عمو من مهندس است.", "ornekOk": "'Amu-ye man mohandes ast.", "ornekTr": "Amcam mühendis."},
  {"k": "خاله", "ok": "ḫâle", "t": "isim", "tr": "teyze (anne tarafı)", "tanim": "خواهر مادر.", "tanimTr": "Annenin kız kardeşi.", "ornek": "خاله‌ی من مهربان است.", "ornekOk": "Ḫâle-ye man mehrabân ast.", "ornekTr": "Teyzem nazik."},
  {"k": "پدربزرگ", "ok": "pedarbozorg", "t": "isim", "tr": "büyükbaba", "tanim": "پدر پدر یا پدر مادر.", "tanimTr": "Babanın ya da annenin babası.", "ornek": "پدربزرگ من پیر است.", "ornekOk": "Pedarbozorg-e man pir ast.", "ornekTr": "Büyükbabam yaşlı."},
  {"k": "مادربزرگ", "ok": "mâdarbozorg", "t": "isim", "tr": "büyükanne", "tanim": "مادر پدر یا مادر مادر.", "tanimTr": "Babanın ya da annenin annesi.", "ornek": "مادربزرگ آشپز خوبی است.", "ornekOk": "Mâdarbozorg âşpaz-e ḫubi ast.", "ornekTr": "Büyükanne iyi bir aşçı."},
  {"k": "خانه", "ok": "ḫâne", "t": "isim", "tr": "ev", "tanim": "جایی که خانواده در آن زندگی می‌کند.", "tanimTr": "Ailenin yaşadığı yer.", "ornek": "خانه‌ی ما کوچک است.", "ornekOk": "Ḫâne-ye mâ kučak ast.", "ornekTr": "Evimiz küçük."},
  {"k": "اتاق", "ok": "otâq", "t": "isim", "tr": "oda", "tanim": "بخشی از خانه که برای خوابیدن یا کار است.", "tanimTr": "Evin yatma ya da çalışma bölümü.", "ornek": "اتاقم بزرگ است.", "ornekOk": "Otâqam bozorg ast.", "ornekTr": "Odam büyük."},
  {"k": "همسر", "ok": "hamsar", "t": "isim", "tr": "eş", "tanim": "کسی که با انسان ازدواج کرده است.", "tanimTr": "Evlendiğimiz kişi.", "ornek": "همسر من معلم است.", "ornekOk": "Hamsar-e man mo'allem ast.", "ornekTr": "Eşim öğretmen."},
  {"k": "نوه", "ok": "nave", "t": "isim", "tr": "torun", "tanim": "فرزند فرزندِ انسان.", "tanimTr": "Çocuğunun çocuğu.", "ornek": "نوهٔ من کوچک است.", "ornekOk": "Nave-ye man kučak ast.", "ornekTr": "Torunum küçük."},
  {"k": "زن", "ok": "zan", "t": "isim", "tr": "kadın", "tanim": "انسان مؤنث بالغ.", "tanimTr": "Yetişkin kadın insan.", "ornek": "آن زن مادر من است.", "ornekOk": "Ân zan mâdar-e man ast.", "ornekTr": "O kadın benim annem."},
  {"k": "مرد", "ok": "mard", "t": "isim", "tr": "erkek, adam", "tanim": "انسان مذکر بالغ.", "tanimTr": "Yetişkin erkek insan.", "ornek": "آن مرد پدر من است.", "ornekOk": "Ân mard pedar-e man ast.", "ornekTr": "O adam benim babam."},
  {"k": "آقا", "ok": "âqâ", "t": "isim", "tr": "bey, efendi", "tanim": "عنوان احترام برای مرد.", "tanimTr": "Erkeklere saygı için kullanılan ünvan.", "ornek": "آقای کریمی استاد ماست.", "ornekOk": "Âqây-e Kerimi ostâd-e mâst.", "ornekTr": "Bay Kerimi bizim hocamız."},
  {"k": "خانم", "ok": "ḫânum", "t": "isim", "tr": "hanım", "tanim": "عنوان احترام برای زن.", "tanimTr": "Kadınlara saygı için kullanılan ünvan.", "ornek": "خانم مهربانی است.", "ornekOk": "Ḫânum mehrabâni ast.", "ornekTr": "Hanım nazik biri."}
 ],
 "hikaye": {"baslik": "عکس خانوادگی", "baslikTr": "Aile Fotoğrafı", "paragraflar": [
  ["روز جمعه خانواده‌ی امره دور هم جمع شدند. پدر او، آقای رضایی، در باغ منتظر بود. مادر او، خانم رضایی، میوه‌ها را روی میز چید. برادر کوچکش آرش با توپ بازی می‌کرد و خواهر بزرگش از آلمان با تلفن حرف می‌زد. پسر عمو هم آمده بود و دختر خاله هم با مادرش رسیده بود.",
   "Cuma günü Emre'nin ailesi bir araya geldi. Babası Bay Rızâyî bahçede bekliyordu. Annesi Hanım Rızâyî meyveleri masaya dizdi. Küçük erkek kardeşi Arş topla oynuyordu ve büyük kız kardeşi Almanya'dan telefonda konuşuyordu. Amcanın oğlu da gelmişti, teyzenin kızı da annesiyle birlikte ulaşmıştı."],
  ["پدربزرگ هم آمده بود. او روی صندلی نشسته بود و به همه لبخند می‌زد. مادربزرگ کنارش بود و چای می‌ریخت. عمو و خاله امره هم آمده بودند. نازنین، دختر خاله، دوازده سال داشت و خیلی شاد بود. یک نوه کوچک هم در بغل مادرش خوابیده بود.",
   "Büyükbaba da gelmişti. Sandalyede oturmuş herkese gülümsüyordu. Büyükanne yanındaydı ve çay doldurdu. Emre'nin amcası ve teyzesi de gelmişti. Teyzesinin kızı Nazanin on iki yaşındaydı ve çok neşeliydi. Küçük bir torun da annesinin kucağında uyuyordu."],
  ["بعد از ناهار، امره گفت: «بیایید یک عکس بگیریم!» همه کنار هم ایستادند. همسر عمو گفت: «خانواده‌ی ما امروز کامل است.» مرد جوانی که دوربین داشت گفت: «آقا و خانم، لطفاً نزدیک‌تر بایستید!» همه خندیدند.",
   "Öğle yemeğinden sonra Emre dedi ki: «Gelin bir fotoğraf çekelim!» Herkes yan yana durdu. Amcanın eşi dedi ki: «Ailemiz bugün tam.» Fotoğrafçı olan genç adam dedi ki: «Bay ve Hanım, lütfen biraz yakın durun!» Herkes güldü."],
  ["شب، امره به اتاق خودش رفت و پنجره‌ی اتاق را باز کرد تا نسیم خنکی بیاید. عکس را روی میز گذاشت و فکر کرد: خانواده‌ی من کوچک نیست، اما دل‌های ما نزدیک است. فردا با خواهرش تلفنی صحبت می‌کند و می‌گوید: عکس خانواده را دیدم. پدر و مادرش هم در خانه خوابیده‌اند. امره در راه بازگشت به خواهرش فکر کرد. او دلش برای خواهرش تنگ شده بود و می‌خواست زودتر او را ببیند. پدرش گفت: «نگران نباش، سال دیگر همه دوباره دور هم جمع می‌شویم.» امره لبخند زد و گفت: «امیدوارم همین‌طور باشد.»",
   "Gece Emre odasına gitti. Fotoğrafı masaya koydu ve düşündü: Ailem küçük değil ama kalpler birbirine yakın. Yarın kız kardeşiyle telefonda konuşacak ve diyecek ki: Aile fotoğrafını gördüm. Anne babası da evde uyumuş. Emre yolda kız kardeşini düşündü; onu çok özlemişti. Babası dedi ki: «Endişelenme, gelecek yıl hepimiz yeniden bir araya geliriz.» Emre gülümsedi: «Umarım öyle olur.»"],
  ["صبح روز بعد، امره با مادرش به بازار رفت. در راه، آن‌ها با همسایه‌شان خانم کریمی صحبت کردند. خانم کریمی، زن مهربانی بود، گفت: «پسر شما خیلی بزرگ شده است!» امره خندید و گفت: «بله، من دیگر بچه نیستم.» بعد با هم برای پدر کتاب خریدند و به خانه برگشتند. همسایه‌شان یک گربه‌ی سفید داشت که دنبال بچه‌ها می‌دوید.",
   "Ertesi sabah Emre annesiyle çarşıya gitti. Yolda komşuları Hanım Kerîmî ile konuştular. Hanım Kerîmî dedi ki: «Oğlunuz çok büyümüş!» Emre güldü ve dedi ki: «Evet, artık çocuk değilim.» Sonra babası için birlikte kitap alıp eve döndüler."],
  ["عصر، همه‌ی اعضای خانواده دور میز شام نشستند. مادربزرگ آش درست کرده بود و همه‌ی بچه‌ها از آن خوردند؛ پدربزرگ هم از خاطرات جوانی‌اش گفت. نوه‌ی کوچک روی زانوی مادربزرگ خوابیده بود. امره فکر کرد که این روز را همیشه به یاد خواهد داشت.",
   "Akşamüstü aile üyelerinin hepsi yemek masasına oturdu. Büyükanne aş yapmıştı, büyükbaba gençlik anılarını anlattı. Küçük torun büyükannenin dizinde uyuyordu. Emre bu günü hep hatırlayacağını düşündü."]
 ], "sorular": [
  {"s": "روز جمعه چه کسانی دور هم جمع شدند؟", "tr": "Cuma günü kimler bir araya geldi?", "c": ["خانواده‌ی امره", "معلمان", "همسایه‌ها"], "d": 0},
  {"s": "آرش با چه بازی می‌کرد؟", "tr": "Arş ne ile oynuyordu?", "c": ["توپ", "کتاب", "ماشین"], "d": 0},
  {"s": "نازنین چند سال داشت؟", "tr": "Nazanin kaç yaşındaydı?", "c": ["دوازده", "ده", "هفده"], "d": 0},
  {"s": "مادربزرگ کنار پدربزرگ چه می‌کرد؟", "tr": "Büyükanne büyükbabanın yanında ne yapıyordu?", "c": ["چای می‌ریخت", "کتاب می‌خواند", "نقاشی می‌کرد"], "d": 0},
  {"s": "امره عکس را کجا گذاشت؟", "tr": "Emre fotoğrafı nereye koydu?", "c": ["روی میز اتاقش", "در باغ", "روی زمین"], "d": 0},
  {"s": "امره فکر کرد که خانواده‌اش چگونه است؟", "tr": "Emre ailesinin nasıl olduğunu düşündü?", "c": ["کوچک نیست، اما دل‌ها نزدیک است", "تنها و غمگین است", "خیلی دور است"], "d": 0},
  {"s": "چه کسی از آلمان تلفن زد؟", "tr": "Almanya'dan kim telefonla konuştu?", "c": ["خواهر بزرگ امره", "برادر امره", "پدربزرگ"], "d": 0}],
  "ozet": {"tr": "Emre'nin ailesi cuma günü bir araya gelir ve fotoğraf çektirir.", "parca": ["خانواده‌ی امره", "روز جمعه", "دور هم جمع شدند."], "sahte": ["دور هم", "جمع‌اند."]}}
}

if __name__ == "__main__":
    yaz(U)
