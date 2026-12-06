# A1 Ünite 4 — Meslekler (bitişik iyelik: کتابم، کتابت، کتابش، کتابمان، کتابتان، کتابشان)
# Çalıştır: python3 tools/farsca/a1_04.py  →  data/farsca-ders/a1-04.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "a1-04",
"giris": {"baslik": "Mesleğimiz Ne?", "cumleler": [
 ["پدرم مهندس است.", "Pedaram mohandes ast.", "Babam mühendis."],
 ["مادرت چه کاره است؟", "Mâdarat çe kâre ast?", "Annen ne iş yapıyor?"],
 ["برادرش راننده‌ی تاکسی است.", "Berâdaraš rânande-ye tâksi ast.", "Erkek kardeşi taksi şoförü."],
 ["خانه‌مان نزدیک بازار است.", "Ḫânemân nazdik-e bâzâr ast.", "Evimiz çarşıya yakın."],
 ["کارتان در بیمارستان سخت است؟", "Kârtân dar bimârestân saḫt ast?", "Sizin işiniz hastanede zor mu?"],
 ["نامم امره است و معلم هستم.", "Nâmam Emre ast va mo'allem hastam.", "Adım Emre ve öğretmenim."]]},
"gramer": {
 "baslik": "Bitişik İyelik Ekleri (ـَم، ـَت، ـَش، ـمان، ـتان، ـشان)",
 "aciklama": "Farsçada sahiplik, isme bitişik eklerle de gösterilir: <span class='fa'>کتابم</span> = kitabım، <span class='fa'>کتابت</span> = kitabın، <span class='fa'>کتابش</span> = kitabı/onun kitabı. Çoğulda <span class='fa'>ـمان، ـتان، ـشان</span> gelir: <span class='fa'>کتابمان</span> = kitabımız، <span class='fa'>کتابتان</span> = kitabınız، <span class='fa'>کتابشان</span> = kitapları/onların kitabı. Bu ekler <b>ünsüzle</b> biten isimlere doğrudan bağlanır. Eğer isim <b>ه</b> ile bitiyorsa araya <b>ی</b> gelir: <span class='fa'>خانه‌ام</span>، <span class='fa'>خانه‌اش</span>.",
 "tablolar": [
  {"baslik": "Bitişik iyelik (کتاب = kitap)", "satirlar": [
   ["Şahıs", "Türkçe", "Ek", "Örnek", "Okunuş"],
   ["من", "kitabım", "ـم", "کتابم", "ketâbam"],
   ["تو", "kitabın", "ـت", "کتابت", "ketâbat"],
   ["او", "kitabı / onun kitabı", "ـش", "کتابش", "ketâbaš"],
   ["ما", "kitabımız", "ـمان", "کتابمان", "ketâbemân"],
   ["شما", "kitabınız", "ـتان", "کتابتان", "ketâbetân"],
   ["آن‌ها", "kitapları / onların kitabı", "ـشان", "کتابشان", "ketâbešân"]]}
 ],
 "kartlar": [
  ["پدرم", "babam", "پدرم"],
  ["مادرت", "annen", "مادرت"],
  ["خانه‌ام", "evim", "خانه‌ام"],
  ["دوستشان", "onların arkadaşı", "دوستشان"],
  ["کارتان", "sizin işiniz", "کارتان"],
  ["نامش", "onun adı", "نامش"]],
 "notlar": [
  "<b>Ünlü ile biten isimler:</b> <span class='fa'>خانه</span> ile biten kelimelerde araya <span class='fa'>ی</span> girer: <span class='fa'>خانه‌ام</span>، <span class='fa'>خانه‌ات</span>، <span class='fa'>خانه‌اش</span>.",
  "<b>Konuşmada:</b> Bitişik ekler, <span class='fa'>است</span> ile birlikte sıfat ve isim cümlelerinde de kullanılır: <span class='fa'>نامم امره است</span> = Adım Emre."],
 "ornekler": [
  ["کتابم روی میز است.", "Ketâbam ruy-e miz ast.", "Kitabım masanın üstünde."],
  ["مادرت کجاست؟", "Mâdarat kojâst?", "Annen nerede?"],
  ["پدرش در بیمارستان کار می‌کند.", "Pedaraš dar bimârestân kâr mi~konad.", "Onun babası hastanede çalışıyor."],
  ["خانه‌مان بزرگ است.", "Ḫânemân bozorg ast.", "Evimiz büyük."],
  ["دوستت کیست؟", "Dustat kist?", "Arkadaşın kim?"],
  ["کارتان سخت است.", "Kârtân saḫt ast.", "Sizin işiniz zor."],
  ["نامشان را می‌دانی؟", "Nâmešân-râ mi~dâni?", "Onların adını biliyor musun?"],
  ["برادرم عکاس است.", "Berâdaram 'akkâs ast.", "Erkek kardeşim fotoğrafçı."],
  ["دفترمان روی میز است.", "Daftarmân ruy-e miz ast.", "Defterimiz masanın üstünde."],
  ["پدرتان کجا کار می‌کند؟", "Pedaratân kojâ kâr mi~konad?", "Babanız nerede çalışıyor?"]]},
 "bosluk": [
  {"s": "پدر___ مهندس است.", "c": ["م", "ت", "شان"], "d": 0, "tr": "Babam mühendis."},
  {"s": "کتاب___ روی میز است.", "c": ["مان", "ش", "تان"], "d": 0, "tr": "Onun kitabı masanın üstünde."},
  {"s": "خانه___ کوچک است.", "c": ["ام", "اش", "مان"], "d": 0, "tr": "Evim küçük."},
  {"s": "مادر___ کجاست؟", "c": ["ت", "شان", "مان"], "d": 0, "tr": "Annen nerede?"},
  {"s": "کار___ سخت است.", "c": ["مان", "م", "شان"], "d": 0, "tr": "Bizim işimiz zor."},
  {"s": "نام___ چیست؟", "c": ["تان", "م", "مان"], "d": 0, "tr": "Adınız nedir?"}],
 "secim": [
  {"c": ["کتابم روی میز است.", "کتاب‌م روی میز است."], "d": 0, "neden": "Bitişik ek sessiz harfe doğrudan bağlanır"},
  {"c": ["خانه‌ام کوچک است.", "خانه‌م کوچک است."], "d": 0, "neden": "ه ile biten isimde araya ی gelir"},
  {"c": ["دوستشان اینجاست.", "دوستیشان اینجاست."], "d": 0, "neden": "ünsüzle biten isimde ـشان doğrudan"},
  {"c": ["کارتان سخت است.", "کارِ شما سخت است."], "d": 0, "neden": "ـتان = kısa biçimde sizin"},
  {"c": ["پدرمان مهندس است.", "پدرمانم مهندس است."], "d": 0, "neden": "ـمان ile iki ek üst üste gelmez"},
  {"c": ["مادرش پزشک است.", "مادرشان پزشک است."], "d": 0, "neden": "Tekil üçüncü şahıs için ـش"}],
 "diyaloglar": [
  {"baslik": "Kardeşin Ne İş Yapıyor?", "durum": "Kafede Emre ve Sara aile mesleklerini konuşuyor.",
   "kisiler": {"Emre": 0, "Sara": 1}, "satirlar": [
   ["Sara", "سلام امره! برادرت چه کاره است؟", "Salâm Emre! Berâdarat çe kâre ast?", "Merhaba Emre! Erkek kardeşin ne iş yapıyor?"],
   ["Emre", "سلام سارا. برادرم راننده‌ی اتوبوس است.", "Salâm Sârâ. Berâdaram rânande-ye otobus ast.", "Merhaba Sara. Erkek kardeşim otobüs şoförü."],
   ["Sara", "خانواده‌ات چه کارهایی دارند؟", "Ḫânevâde-at çe kârhâyi dârand?", "Ailende kimler hangi işlerde çalışıyor?"],
   ["Emre", "پدرم معلم است و مادرم نانوا.", "Pedaram mo'allem ast va mâdaram nânvâ.", "Babam öğretmen, annem fırıncı."],
   ["Sara", "مادرت نان می‌پزد؟ چه جالب!", "Mâdarat nân mi~pazad? Çe jâleb!", "Annen ekmek mi pişiriyor? Ne ilginç!"],
   ["Emre", "بله، صبح زود بیدار می‌شود و نان تازه درست می‌کند.", "Bale, sobḫ zud bidâr mi~şavad va nân-e tâze dorost mi~konad.", "Evet, sabah erken kalkıyor ve taze ekmek yapıyor."],
   ["Sara", "کارِ سختی است. خواهرت چه کاره است؟", "Kâr-e saḫti ast. Ḫâhart çe kâre ast?", "Zor bir iş. Kız kardeşin ne iş yapıyor?"],
   ["Emre", "خواهرم پزشک است. در بیمارستان کار می‌کند.", "Ḫâharam pezešk ast. Dar bimârestân kâr mi~konad.", "Kız kardeşim doktor. Hastanede çalışıyor."],
   ["Sara", "عالی است! پدرِ من هم مهندس است.", "Âli ast! Pedar-e man ham mohandes ast.", "Harika! Babam da mühendis."],
   ["Emre", "پدرت کجا کار می‌کند؟", "Pedarat kojâ kâr mi~konad?", "Babanın işi nerede?"],
   ["Sara", "در شرکت ساختمانی. کارش پل ساختن است.", "Dar şerkat-e sâḫtemâni. Kârash pol sâḫtan ast.", "Bir inşaat şirketinde. İşi köprü yapmak."],
   ["Emre", "پس شما هم مثل من کار را دوست دارید!", "Pas šomâ ham mesl-e man kâr-râ dust dârid!", "O zaman sen de benim gibi işi seviyorsun!"],
   ["Sara", "بله! اسم کار ما خیلی مهم است.", "Bale! Esm-e kâr-e mâ ḫeyli mohem ast.", "Evet! Bizim işlerimiz çok önemli."],
   ["Emre", "حتماً. تا فردا سارا!", "Hatmân. Tâ fardâ Sârâ!", "Kesinlikle. Yarına kadar Sara!"],
   ["Sara", "تا فردا امره! خداحافظ.", "Tâ fardâ Emre! Ḫodâḫâfez.", "Yarına kadar Emre! Hoşça kal."]]},
  {"baslik": "Yeni Tanıştık (Meryem ve Ali)", "durum": "Pazarda Meryem, Ali'ye yeni komşularının mesleklerini anlatıyor.",
   "kisiler": {"Meryem": 0, "Ali": 1}, "satirlar": [
   ["Meryem", "علی جان، همسایه‌های جدیدمان را دیده‌ای؟", "'Ali-ǰân, hamsâye-hâ-ye ǰadid-emân-râ dide-ye?", "Ali, yeni komşularımızı gördün mü?"],
   ["Ali", "نه، کارشان چیست؟", "Na, kârešân çist?", "Hayır, işleri ne?"],
   ["Meryem", "شوهرشان عکاس است و خانمش نقاش.", "Showhar-ešân 'akkâs ast va ḫânumaš naqqâš.", "Eşi fotoğrafçı, kadın da ressam."],
   ["Ali", "پس خانه‌شان پر از تابلو است!", "Pas ḫâne-yešân por az tâblo ast!", "O zaman evleri tablolarla dolu olmalı!"],
   ["Meryem", "بله، تابلوهایشان را روی دیوار حیاط گذاشته‌اند.", "Bale, tâbloh-âyešân-râ ruy-e divâr-e hayât gozâşte-and.", "Evet, tablolarını avlu duvarına asmışlar."],
   ["Ali", "پسرشان چه می‌کند؟", "Pesarešân çe mi~konad?", "Oğulları ne yapıyor?"],
   ["Meryem", "او هنوز دانش‌آموز است، اما می‌خواهد خلبان شود.", "U hanuz dânešâmuz ast, ammâ mi~ḫâhad ḫalabân šavad.", "O hâlâ öğrenci ama pilot olmak istiyor."],
   ["Ali", "خیلی خوب است! کار زیبایی است.", "Ḫeyli ḫub ast! Kâr-e zibâyi ast.", "Çok güzel! Güzel bir meslek."],
   ["Meryem", "و دخترشان در مدرسه‌ی ما معلم است.", "Va doḫtarešân dar madrese-ye mâ mo'allem ast.", "Ve kızları bizim okulda öğretmen."],
   ["Ali", "واقعاً؟ پس با او آشنا می‌شویم.", "Vâqe'an? Pas bâ u âšnâ mi~şavim.", "Gerçekten mi? O zaman onunla tanışırız."],
   ["Meryem", "بله، فردا او را می‌بینیم.", "Bale, fardâ u-râ mi~binim.", "Evet, yarın onu göreceğiz."],
   ["Ali", "من هم پدرشان را دیده‌ام؛ او شیرینی‌فروش است.", "Man ham pedarešân-râ dide-am; u širini-foruş ast.", "Ben de babalarını gördüm; tatlıcı."],
   ["Meryem", "عالی است! ما هم شیرینی می‌خریم.", "Âli ast! Mâ ham širini mi~ḫarim.", "Harika! Biz de tatlı alırız."],
   ["Ali", "پس با هم برویم؟", "Pas bâ ham beravim?", "O zaman birlikte gidelim mi?"],
   ["Meryem", "بله، بیا برویم!", "Bale, biyâ beravim!", "Evet, hadi gidelim!"]]}
 ],
 "esle": [
  ["پدرت چه کاره است؟", "پدرم مهندس است."],
  ["مادرت کجا کار می‌کند؟", "مادرم در بیمارستان کار می‌کند."],
  ["برادرت راننده است؟", "نه، برادرم عکاس است."],
  ["کارتان سخت است؟", "بله، کارمان سخت است."],
  ["خانه‌ات کجاست؟", "خانه‌ام نزدیک بازار است."],
  ["نامش چیست؟", "نامش امره است."]],
 "okuma": {"baslik": "محلهٔ ما", "baslikTr": "Bizim Mahalle", "paragraflar": [
  ["محلهٔ ما کوچک است، اما آدم‌های زیادی در آن زندگی می‌کنند. هر کس شغلی دارد: کارگر، آشپز، نانوا یا معلم. مغازه‌ی خیاط روبه‌روی خانه‌ی ما است و هر روز صبح صدای ماشین خیاطی را می‌شنوم.",
   "Mahallemiz küçük ama burada çok insan yaşıyor. Herkesin bir mesleği var: işçi, aşçı, fırıncı ya da öğretmen. Terzinin dükkânı evimizin karşısında ve her sabah dikiş makinesinin sesini duyuyorum."],
  ["همسایه‌ی ما، آقای نوری، عکاس است. او برای عروسی‌ها عکس می‌گیرد و گاهی عکس خانواده‌ها را در باغ می‌کشد. دخترش در مدرسه‌ی ما درس می‌خواند و بسیار باهوش است. مادرش هم نقاش است و در خانه تابلو می‌کشد.",
   "Komşumuz Bay Nûrî fotoğrafçı. Düğünlerde fotoğraf çeker, bazen de aileleri bahçede resmeder. Kızı bizim okulda okuyor ve çok zeki. Annesi de ressam ve evde tablo yapıyor."],
  ["در کوچه‌ی بعدی یک ماهی‌گیر زندگی می‌کند. او صبح‌ها به دریا می‌رود و عصرها با ماهی‌های تازه برمی‌گردد. باغبان محل هم گل‌ها را آب می‌دهد. کار همه‌ی آن‌ها برای شهر ما مهم است و ما از آن‌ها قدردانی می‌کنیم.",
   "Bir sonraki sokakta bir balıkçı yaşıyor. Sabahları denize gidiyor, akşamları taze balıklarla dönüyor. Mahallenin bahçıvanı da çiçekleri suluyor. Hepsinin işi şehrimiz için önemli ve biz onlara minnettarız."],
  ["در پایان هفته، همه‌ی اهالی محله در میدان کوچک جمع می‌شوند. هر کسی از کار خودش می‌گوید و بچه‌ها کنار هم بازی می‌کنند. این جشن کوچک را همه دوست دارند و هیچ‌کس آن را فراموش نمی‌کند.",
   "Hafta sonu mahallenin bütün halkı küçük meydanda toplanır. Herkes kendi işinden söyler, çocuklar birlikte oynar. Bu küçük şenliği herkes sever ve kimse unutmaz."]
 ], "sorular": [
  {"s": "محلهٔ ما چگونه است؟", "tr": "Mahalleniz nasıl?", "c": ["کوچک، اما پر از آدم", "بزرگ و خالی", "دور از شهر"], "d": 0},
  {"s": "خیاط کجا است؟", "tr": "Terzi nerede?", "c": ["روبه‌روی خانه‌ی ما", "کنار دریا", "در بیمارستان"], "d": 0},
  {"s": "آقای نوری چه کاره است؟", "tr": "Bay Nûrî ne iş yapıyor?", "c": ["عکاس", "پزشک", "راننده"], "d": 0},
  {"s": "ماهی‌گیر صبح‌ها کجا می‌رود؟", "tr": "Balıkçı sabahları nereye gidiyor?", "c": ["به دریا", "به مدرسه", "به بازار"], "d": 0},
  {"s": "مادر آقای نوری چه کاره است؟", "tr": "Bay Nûrî'nin annesi ne iş yapıyor?", "c": ["نقاش", "معلم", "نانوا"], "d": 0}]},
 "kur": [
  {"tr": "Babam mühendis.", "parca": ["پدرم", "مهندس", "است."], "sahte": ["مهندسم", "هستیم."]},
  {"tr": "Annen nerede çalışıyor?", "parca": ["مادرت", "کجا", "کار می‌کند؟"], "sahte": ["کارش", "کجاست."]},
  {"tr": "Onun kitabı masanın üstünde.", "parca": ["کتابش", "روی میز", "است."], "sahte": ["روی", "هستم."]},
  {"tr": "Bizim evimiz büyük.", "parca": ["خانه‌مان", "بزرگ", "است."], "sahte": ["بزرگتر", "هستند."]},
  {"tr": "Sizin işiniz zor.", "parca": ["کارتان", "سخت", "است."], "sahte": ["سخت‌ترین", "هستیم."]}],
 "kelimeler": [
  {"k": "کارگر", "ok": "kârgar", "t": "isim", "tr": "işçi", "tanim": "کسی که با دست و توان خود برای دیگران کار می‌کند.", "tanimTr": "El ve gücüyle başkaları için çalışan kişi.", "ornek": "کارگر ساختمان خسته است.", "ornekOk": "Kârgar-e sâḫtemân ḫaste ast.", "ornekTr": "İnşaat işçisi yorgun."},
  {"k": "مهندس", "ok": "mohandes", "t": "isim", "tr": "mühendis", "tanim": "کسی که طرح و ساخت پل و ساختمان را بلد است.", "tanimTr": "Köprü ve bina tasarlayıp yapmasını bilen kişi.", "ornek": "مهندس پل می‌سازد.", "ornekOk": "Mohandes pol mi~sâzad.", "ornekTr": "Mühendis köprü yapar."},
  {"k": "پزشک", "ok": "pezešk", "t": "isim", "tr": "doktor", "tanim": "کسی که بیماران را معاینه و درمان می‌کند.", "tanimTr": "Hastaları muayene edip tedavi eden kişi.", "ornek": "پزشک در بیمارستان کار می‌کند.", "ornekOk": "Pezešk dar bimârestân kâr mi~konad.", "ornekTr": "Doktor hastanede çalışıyor."},
  {"k": "راننده", "ok": "rânande", "t": "isim", "tr": "şoför", "tanim": "کسی که وسیله‌ی نقلیه را هدایت می‌کند.", "tanimTr": "Bir taşıtı süren kişi.", "ornek": "راننده‌ی تاکسی مهربان است.", "ornekOk": "Rânande-ye tâksi mehrabân ast.", "ornekTr": "Taksi şoförü nazik."},
  {"k": "کشاورز", "ok": "keşâvarz", "t": "isim", "tr": "çiftçi", "tanim": "کسی که در زمین گندم و میوه می‌کارد.", "tanimTr": "Tarlada buğday ve meyve eken kişi.", "ornek": "کشاورز در مزرعه کار می‌کند.", "ornekOk": "Keşâvarz dar mazra'e kâr mi~konad.", "ornekTr": "Çiftçi tarlada çalışıyor."},
  {"k": "آشپز", "ok": "âşpaz", "t": "isim", "tr": "aşçı", "tanim": "کسی که غذا درست می‌کند.", "tanimTr": "Yemek pişiren kişi.", "ornek": "مادرم آشپز خوبی است.", "ornekOk": "Mâdaram âşpaz-e ḫubi ast.", "ornekTr": "Annem iyi bir aşçı."},
  {"k": "نانوا", "ok": "nânvâ", "t": "isim", "tr": "fırıncı", "tanim": "کسی که در نانوایی نان می‌پزد.", "tanimTr": "Fırında ekmek pişiren kişi.", "ornek": "نانوا صبح زود بیدار است.", "ornekOk": "Nânvâ sobḫ zud bidâr ast.", "ornekTr": "Fırıncı sabah erken uyanık."},
  {"k": "خیاط", "ok": "ḫayyât", "t": "isim", "tr": "terzi", "tanim": "کسی که لباس می‌دوزد.", "tanimTr": "Elbise diken kişi.", "ornek": "خیاط لباس را اندازه می‌گیرد.", "ornekOk": "Ḫayyât lebâs-râ andâze mi~girad.", "ornekTr": "Terzi elbiseyi ölçüyor."},
  {"k": "فروشنده", "ok": "foruşande", "t": "isim", "tr": "satıcı", "tanim": "کسی که کالا را در بازار یا مغازه می‌فروشد.", "tanimTr": "Pazarda ya da dükkânda mal satan kişi.", "ornek": "فروشنده لباس خوب دارد.", "ornekOk": "Foruşande lebâs-e ḫub dârad.", "ornekTr": "Satıcının güzel kıyafetleri var."},
  {"k": "معلم", "ok": "mo'allem", "t": "isim", "tr": "öğretmen", "tanim": "کسی که در مدرسه درس می‌دهد.", "tanimTr": "Okulda ders veren kişi.", "ornek": "معلم ما مهربان است.", "ornekOk": "Mo'allem-e mâ mehrabân ast.", "ornekTr": "Öğretmenimiz nazik."},
  {"k": "عکاس", "ok": "'akkâs", "t": "isim", "tr": "fotoğrafçı", "tanim": "کسی که با دوربین عکس می‌گیرد.", "tanimTr": "Kamerayla fotoğraf çeken kişi.", "ornek": "عکاس عروسی را عکاسی کرد.", "ornekOk": "'Akkâs-e 'arusi-râ 'akkâsi kard.", "ornekTr": "Fotoğrafçı düğünü çekti."},
  {"k": "نقاش", "ok": "naqqâš", "t": "isim", "tr": "ressam", "tanim": "کسی که با رنگ تابلو می‌کشد.", "tanimTr": "Boyayla tablo çizen kişi.", "ornek": "نقاش تابلوی زیبایی کشید.", "ornekOk": "Naqqâš tâblo-ye zibâyi keşid.", "ornekTr": "Ressam güzel bir tablo çizdi."},
  {"k": "بنا", "ok": "bannâ", "t": "isim", "tr": "duvarcı, inşaatçı", "tanim": "کسی که دیوار و خانه را با آجر و گچ می‌سازد.", "tanimTr": "Tuğla ve harçla duvar ve ev yapan kişi.", "ornek": "بنا دیوار را بالا می‌برد.", "ornekOk": "Bannâ divâr-râ bâlâ mi~bared.", "ornekTr": "Duvarcı duvarı yükseltiyor."},
  {"k": "ماهی‌گیر", "ok": "mâhi-gir", "t": "isim", "tr": "balıkçı", "tanim": "کسی که در دریا یا رودخانه ماهی می‌گیرد.", "tanimTr": "Denizde ya da nehirde balık tutan kişi.", "ornek": "ماهی‌گیر به دریا رفت.", "ornekOk": "Mâhi-gir be daryâ raft.", "ornekTr": "Balıkçı denize gitti."},
  {"k": "باغبان", "ok": "bâğbân", "t": "isim", "tr": "bahçıvan", "tanim": "کسی که از باغ و گل‌ها مراقبت می‌کند.", "tanimTr": "Bahçe ve çiçeklerle ilgilenen kişi.", "ornek": "باغبان گل‌ها را آب داد.", "ornekOk": "Bâğbân gol-hâ-râ âb dâd.", "ornekTr": "Bahçıvan çiçekleri suladı."},
  {"k": "نگهبان", "ok": "negahbân", "t": "isim", "tr": "bekçi, nöbetçi", "tanim": "کسی که از یک جا یا ساختمان محافظت می‌کند.", "tanimTr": "Bir yeri ya da binayı koruyan kişi.", "ornek": "نگهبان در را باز کرد.", "ornekOk": "Negahbân dar-râ bâz kard.", "ornekTr": "Bekçi kapıyı açtı."},
  {"k": "پلیس", "ok": "polis", "t": "isim", "tr": "polis", "tanim": "کسی که در شهر نظم و امنیت را برقرار می‌کند.", "tanimTr": "Şehirde düzeni ve güvenliği sağlayan kişi.", "ornek": "پلیس در خیابان است.", "ornekOk": "Polis dar ḫiyâbân ast.", "ornekTr": "Polis caddede."},
  {"k": "خلبان", "ok": "ḫalabân", "t": "isim", "tr": "pilot", "tanim": "کسی که هواپیما را پرواز می‌دهد.", "tanimTr": "Uçağı uçuran kişi.", "ornek": "خلبان هواپیما را فرود آورد.", "ornekOk": "Ḫalabân havâpeymâ-râ forud âvard.", "ornekTr": "Pilot uçağı indirdi."},
  {"k": "رئیس", "ok": "ra'is", "t": "isim", "tr": "patron, amir", "tanim": "کسی که دیگران در اداره یا کار زیر نظر او هستند.", "tanimTr": "Ofiste ya da işte başkalarının yönetici olduğu kişi.", "ornek": "رئیس ما امروز نیست.", "ornekOk": "Ra'is-e mâ emruz nist.", "ornekTr": "Patronumuz bugün yok."},
  {"k": "اداره", "ok": "edâre", "t": "isim", "tr": "daire, ofis", "tanim": "جایی که کارمندان در آن کار اداری انجام می‌دهند.", "tanimTr": "Memurların idari işler yaptığı yer.", "ornek": "مادرم در اداره کار می‌کند.", "ornekOk": "Mâdaram dar edâre kâr mi~konad.", "ornekTr": "Annem bir dairede çalışıyor."}
 ],
 "hikaye": {"baslik": "محلهٔ ما", "baslikTr": "Bizim Mahalle", "paragraflar": [
  ["در محله‌ی ما آدم‌های زیادی زندگی می‌کنند و هر کدام کاری دارند. پدرم معلم است و مادرم در اداره کار می‌کند. هر دو صبح زود از خانه بیرون می‌روند. همسایه‌ی ما، آقای رضایی، خیاط است و کنار خانه‌اش مغازه‌ای دارد. او هر روز لباس‌ها را با دقت می‌دوزد و به مشتری‌هایش همیشه لبخند می‌زند.",
   "Mahallemizde çok insan yaşıyor ve herkesin bir işi var. Babam öğretmen, annem bir dairede çalışıyor. İkisi de sabah erkenden evden çıkar. Komşumuz Bay Rızâyî terzi ve evinin yanında bir dükkânı var. Her gün elbiseleri özenle dikiyor ve müşterilerine her zaman gülümsüyor."],
  ["روبه‌روی مغازه‌ی او یک نانوایی است. نانوا، آقای احمدی، صبح زود بیدار می‌شود و نان تازه می‌پزد. بوی نان همه‌ی محله را پر می‌کند. مشتری‌ها در صف می‌ایستند و او با لبخند به آن‌ها سلام می‌کند. بچه‌ها هم صبح‌ها برای خرید نان به آنجا می‌روند و او همیشه به هر کدام یک نان شیرین می‌دهد.",
   "Dükkânının karşısında bir fırın var. Fırıncı Bay Ahmedî sabah erken uyanır ve taze ekmek pişirir. Ekmeğin kokusu bütün mahalleyi doldurur. Müşteriler sıraya girer ve o gülümseyerek hepsini selamlar. Çocuklar da sabahları ekmek almaya oraya gider ve fırıncı herkese bir tatlı ekmek verir."],
  ["در خیابان بعدی، آشپز خوبی به نام خانم رضایی کار می‌کند و یک کشاورز هم از روستای نزدیک هر هفته سبزی می‌آورد. رئیس کارگاه ساختمان هم دوست دارد که کارگرها سیر باشند. او در رستورانش غذاهای سنتی درست می‌کند. کارگر ساختمان هم هر روز برای ناهار به آنجا می‌رود. آن‌ها غذای گرم را دوست دارند و خانم رضایی همیشه برایشان بیشتر می‌گذارد.",
   "Bir sonraki caddede Hanım Rızâyî adında iyi bir aşçı çalışıyor. Lokantasında geleneksel yemekler pişiriyor. İnşaat işçisi de her gün öğle yemeğine oraya gidiyor. Sıcak yemeği severler ve Hanım Rızâyî onlara hep biraz fazla koyar."],
  ["امروز در حیاط مدرسه، امره با دوستش مهدی حرف می‌زد. مهدی گفت: «پدرم مهندس است و پل می‌سازد.» امره گفت: «عموی من پزشک است و در بیمارستان بیماران را معاینه می‌کند.» مهدی پرسید: «و مادرت؟» امره خندید: «مادرم فروشنده است؛ در بازار لباس می‌فروشد.» مهدی گفت: «ممنون امره!» و هر دو خندیدند.",
   "Bugün okul bahçesinde Emre arkadaşı Mehdî ile konuşuyordu. Mehdî dedi ki: «Babam mühendis ve köprü yapıyor.» Emre dedi ki: «Amcam doktor, hastanede hastalara bakıyor.» Mehdî sordu: «Ya annen?» Emre güldü: «Annem satıcı; pazarda kıyafet satıyor.»"],
  ["عکاس محله‌ی ما، آقای کاظمی، کار جالبی دارد. او برای عروسی‌ها عکس می‌گیرد و به امره گفت: «عکس خوبی از تو می‌گیرم!» نقاش هم در کوچه‌ی بعدی کار می‌کند؛ او تابلوهای رنگی روی دیوار می‌کشد. ماهی‌گیر محله هر صبح به دریا می‌رود و باغبان گل‌های خیابان را آب می‌دهد. پلیس محله هم هر شب دور می‌زند.",
   "Mahallemizin fotoğrafçısı Bay Kâzimî ilginç bir işi var. Düğünlerde fotoğraf çekiyor ve Emre'ye dedi ki: «Sana güzel bir fotoğraf çekeceğim!» Ressam da bir sonraki sokakta çalışıyor; duvarlara renkli tablolar çiziyor. Mahallenin balıkçısı her sabah denize gidiyor ve bahçıvan caddedeki çiçekleri suluyor."],
  ["شب، امره به پدرش گفت: «من دوست دارم معلم شوم.» پدرش لبخند زد و گفت: «معلم بودن کار سختی است، اما کار زیبایی است.» بعد همه درباره‌ی کارشان حرف زدند: راننده تاکسی، بنا، نگهبان و خلبان. هر کدام برای شهر ما کار مهمی دارند. امره فکر کرد که زندگی شهر با همین کارها ساخته می‌شود.",
   "Akşam Emre babasına dedi ki: «Öğretmen olmak istiyorum.» Babası gülümsedi ve dedi ki: «Öğretmenlik zor bir iş ama güzel bir iş.» Sonra herkes işini anlattı: taksi şoförü, duvarcı, bekçi ve pilot. Her biri şehrimiz için önemli bir iş yapıyor. Emre düşündü ki şehrin hayatı bu işlerle kuruluyor."]
 ], "sorular": [
  {"s": "امره دوست دارد چه شود؟", "tr": "Emre ne olmak istiyor?", "c": ["معلم", "خلبان", "نقاش"], "d": 0},
  {"s": "آقای احمدی چه کاره است؟", "tr": "Bay Ahmedî ne iş yapıyor?", "c": ["نانوا", "خیاط", "بنا"], "d": 0},
  {"s": "خانم رضایی در رستورانش چه درست می‌کند؟", "tr": "Hanım Rızâyî lokantasında ne pişiriyor?", "c": ["غذاهای سنتی", "نان", "شیرینی"], "d": 0},
  {"s": "مادر امره کجا کار می‌کند؟", "tr": "Emre'nin annesi nerede çalışıyor?", "c": ["در اداره", "در بیمارستان", "در مدرسه"], "d": 0},
  {"s": "چه کسی هر روز به دریا می‌رود؟", "tr": "Her gün kim denize gidiyor?", "c": ["ماهی‌گیر", "نگهبان", "باغبان"], "d": 0},
  {"s": "عموی امره چه کاره است؟", "tr": "Emre'nin amcası ne iş yapıyor?", "c": ["پزشک", "مهندس", "نانوا"], "d": 0},
  {"s": "معلم بودن به نظر پدر امره چگونه است؟", "tr": "Babasına göre öğretmenlik nasıl?", "c": ["سخت، اما زیبا", "آسان", "بی‌ارزش"], "d": 0}],
  "ozet": {"tr": "Mahallede herkesin bir işi var ve Emre öğretmen olmak istiyor.", "parca": ["امره", "دوست دارد", "معلم شود."], "sahte": ["دوست", "هستم."]}}
}

if __name__ == "__main__":
    yaz(U)
