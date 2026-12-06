# A1 Ünite 11 — Kahvaltı ve Yemek («داشتن» ve «دوست داشتن», olumsuz نـ)
# Çalıştır: python3 tools/farsca/a1_11.py  →  data/farsca-ders/a1-11.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "a1-11",
"giris": {"baslik": "Kahvaltı Masası", "cumleler": [
 ["من یک تخم‌مرغ دارم.", "Man yek toḫm-morğ dârâm.", "Bir yumurtam var."],
 ["تو عسل دوست داری؟", "To asal dust dâri?", "Bal sever misin?"],
 ["ما امروز شیر نداریم.", "Mâ emruz šir nadârim.", "Bugün süt yok bizde."],
 ["او سالاد دوست دارد.", "U sâlâd dust dârad.", "O salatayı sever."],
 ["شما کره دارید؟", "Šomâ kare dârid?", "Tereyağınız var mı?"],
 ["آن‌ها میوه‌ی تازه ندارند.", "Ânhâ mivé-ye tâze nadârand.", "Onların taze meyvesi yok."]]},
"gramer": {
 "baslik": "داشتن (sahip olmak) ve دوست داشتن (sevmek)",
 "aciklama": "<span class='fa'>داشتن</span> fiiliyle «sahip olmak / var olmak» anlatılır. Şimdiki zamanda <span class='fa'>می‌</span> almaz; şahıs ekleri doğrudan gelir: <span class='fa'>دارم</span>، <span class='fa'>داری</span>. Olumsuzu <span class='fa'>نـ</span> ile yapılır: <span class='fa'>ندارم</span> = yok / sahip değilim.<br><br><span class='fa'>دوست داشتن</span> = sevmek. Nesne ile birlikte kullanılır: <span class='fa'>من چای را دوست دارم</span> = Ben çayı severim.",
 "tablolar": [
  {"baslik": "داشتن: şimdiki zaman", "satirlar": [
   ["Şahıs", "Olumlu", "Olumsuz", "Türkçe"],
   ["من", "دارم", "ندارم", "var / yok (ben)"],
   ["تو", "داری", "نداری", "sen"],
   ["او", "دارد", "ندارد", "o"],
   ["ما", "داریم", "نداریم", "biz"],
   ["شما", "دارید", "ندارید", "siz"],
   ["آن‌ها", "دارند", "ندارند", "onlar"]]}
 ],
 "kartlar": [
  ["یک تخم‌مرغ دارم", "bir yumurtam var", "یک تخم‌مرغ دارم"],
  ["شیر ندارم", "sütüm yok", "شیر ندارم"],
  ["عسل دوست دارم", "bal severim", "عسل دوست دارم"],
  ["سالاد دوست دارد", "salatayı sever", "سالاد دوست دارد"],
  ["میوه داریم", "meyvemiz var", "میوه داریم"],
  ["غذا ندارم", "yemeğim yok", "غذا ندارم"]],
 "notlar": [
  "<b>Olumsuz:</b> <span class='fa'>داشتن</span> fiilinde olumsuzluk <span class='fa'>نـ</span> ile yapılır: <span class='fa'>ندارم</span>. <span class='fa'>نمی‌</span> burada kullanılmaz.",
  "<b>Sevme:</b> <span class='fa'>دوست داشتن</span> yapısında nesne <span class='fa'>را</span> almaz, olduğu gibi gelir: <span class='fa'>چای دوست دارم</span>، ama belirli nesne için <span class='fa'>را</span> kullanılır: <span class='fa'>چای را دوست دارم</span>."],
 "ornekler": [
  ["من امروز صبحانه‌ی سبک دارم.", "Man emruz sobhâne-ye sobk dârâm.", "Bugün hafif bir kahvaltım var."],
  ["آیا شما ماست دارید؟", "Âyâ šomâ mâst dârid?", "Yoğurdunuz var mı?"],
  ["ما گوشت و مرغ نداریم.", "Mâ gušt va morğ nadârim.", "Bizde et ve tavuk yok."],
  ["او دوست دارد با پنیر نان بخورد.", "U dust dârad bâ panir nân bḫorad.", "Peynirle ekmek yemeyi sever."],
  ["شما شکر دارید؟", "Šomâ šekar dârid?", "Şekeriniz var mı?"],
  ["من برنج دوست دارم.", "Man berenj dust dârâm.", "Pirinci severim."],
  ["آن‌ها ماهی دوست دارند.", "Ânhâ mâhi dust dârand.", "Onlar balığı severler."],
  ["ما نمک نداریم.", "Mâ namak nadârim.", "Bizde tuz yok."],
  ["دسر امشب دارم.", "Desar emšab dârâm.", "Bu geceki tatlım var."],
  ["زیتون و خیار دوست داری؟", "Zeytun va ḫiyâr dust dâri?", "Zeytin ve salatalık sever misin?"]]},
 "bosluk": [
  {"s": "من یک تخم‌مرغ ___.", "c": ["دارم", "نیستم", "می‌دارم"], "d": 0, "tr": "Bir yumurtam var."},
  {"s": "ما امروز شیر ___.", "c": ["نداریم", "نمی‌داریم", "نیستیم"], "d": 0, "tr": "Bugün süt yok bizde."},
  {"s": "او سالاد ___ دارد.", "c": ["دوست", "را", "نمک"], "d": 0, "tr": "O salatayı sever."},
  {"s": "شما عسل ___؟", "c": ["دارید", "دارم", "داریم"], "d": 0, "tr": "Balınız var mı?"},
  {"s": "آن‌ها میوه ___.", "c": ["ندارند", "دارم", "داریم"], "d": 0, "tr": "Onların meyvesi yok."},
  {"s": "من برنج ___ دارم.", "c": ["دوست", "سالاد", "کره"], "d": 0, "tr": "Pirinci severim."}],
 "secim": [
  {"c": ["من ماست دارم.", "من ماست می‌دارم."], "d": 0, "neden": "داشتن می‌ almaz"},
  {"c": ["تو کره نداری.", "تو کره نمی‌داری."], "d": 0, "neden": "Olumsuz نـ ile"},
  {"c": ["ما نان دوست داریم.", "ما نان دوست دارم."], "d": 0, "neden": "ما için ـیم"},
  {"c": ["او شیر ندارد.", "او شیر نیست."], "d": 0, "neden": "داشتن fiiliyle sahiplik"},
  {"c": ["آن‌ها چای دوست دارند.", "آن‌ها چای را دوست دارد."], "d": 0, "neden": "آن‌ها için ـند"},
  {"c": ["شما عسل دارید؟", "شما عسل داری؟"], "d": 0, "neden": "شما için ـید"}],
 "diyaloglar": [
  {"baslik": "Kahvaltıda (Emre ve Sara)", "durum": "Sabah kahvaltı masasında Emre ve Sara.",
   "kisiler": {"Emre": 0, "Sara": 1}, "satirlar": [
   ["Emre", "سارا، صبحانه داری؟", "Sara, sobhâne dâri?", "Sara, kahvaltın var mı?"],
   ["Sara", "بله، یک تخم‌مرغ و کمی نان دارم.", "Bale, yek toḫm-morğ va kami nân dârâm.", "Evet, bir yumurta ve biraz ekmek var."],
   ["Emre", "شیر هم داری؟", "Šir ham dâri?", "Süt de var mı?"],
   ["Sara", "نه، شیر ندارم. اما عسل دارم.", "Na, šir nadârâm. Ammâ asal dârâm.", "Hayır, sütüm yok. Ama balım var."],
   ["Emre", "من عسل را دوست دارم!", "Man asal-râ dust dârâm!", "Ben balı severim!"],
   ["Sara", "پس بیا. کمی کره هم هست.", "Pas biyâ. Kami kare ham hast.", "O zaman gel. Biraz tereyağı da var."],
   ["Emre", "عالی است. ما امروز میوه هم داریم؟", "Âli ast. Mâ emruz mive ham dârim?", "Harika. Bugün meyvemiz de var mı?"],
   ["Sara", "بله، سیب و موز داریم.", "Bale, sib va moz dârim.", "Evet, elmamız ve muzumuz var."],
   ["Emre", "من سیب دوست دارم، اما موز ندارم.", "Man sib dust dârâm, ammâ moz nadârâm.", "Elmayı severim ama muzum yok."],
   ["Sara", "پس یک سیب بردار.", "Pas yek sib bordâr.", "O zaman bir elma al."],
   ["Emre", "ممنون. تو چای دوست داری؟", "Mamnun. To çây dust dâri?", "Teşekkürler. Sen çayı sever misin?"],
   ["Sara", "بله، اما امروز قهوه هم دارم.", "Bale, ammâ emruz qahve ham dârâm.", "Evet, ama bugün kahvem de var."],
   ["Emre", "خوب است. پس هر دو می‌نوشیم!", "Ḫub ast. Pas har do mi~nûšim!", "Güzel. O zaman ikisini de içelim!"],
   ["Sara", "باشد. بیا بنشین.", "Bâšad. Biyâ bo-neşin.", "Olur. Gel otur."]]},
  {"baslik": "Pazar Listesi (Meryem ve Ali)", "durum": "Meryem ve Ali alışveriş listesini kontrol ediyor.",
   "kisiler": {"Meryem": 0, "Ali": 1}, "satirlar": [
   ["Meryem", "علی، ما برنج داریم؟", "'Ali, mâ berenj dârim?", "Ali, pirincimiz var mı?"],
   ["Ali", "نه، برنج نداریم. گوشت هم نداریم.", "Na, berenj nadârim. Gušt ham nadârim.", "Hayır, pirinç yok. Et de yok."],
   ["Meryem", "پس باید به بازار برویم.", "Pas bâyad be bâzâr beravim.", "O zaman pazara gitmeliyiz."],
   ["Ali", "من مرغ و ماهی دوست دارم. کدام را بخریم؟", "Man morğ va mâhi dust dârâm. Kodâm-râ bḫarim?", "Ben tavuk ve balığı severim. Hangisini alalım?"],
   ["Meryem", "هر دو را بخریم. من سبزی هم دارم که لازم است.", "Har do-râ bḫarim. Man sabzi ham dârâm ke lâzem ast.", "İkisini de alalım. Sebzeye de ihtiyacımız var."],
   ["Ali", "ما زیتون هم نداریم.", "Mâ zeytun ham nadârim.", "Zeytinimiz de yok."],
   ["Meryem", "باشد. ماست و پنیر هم بخریم.", "Bâšad. Mâst va panir ham bḫarim.", "Olur. Yoğurt ve peynir de alalım."],
   ["Ali", "خوب است. شکر هم کم داریم.", "Ḫub ast. Šekar ham kam dârim.", "Güzel. Şekerimiz de az."],
   ["Meryem", "آه، یادم رفت! نمک هم بخریم.", "Âh, yâdam raft! Namak ham bḫarim.", "Ah, unuttum! Tuz da alalım."],
   ["Ali", "خیلی خوب. من عسل دوست دارم، پس عسل هم می‌خریم.", "Ḫeyli ḫub. Man asal dust dârâm, pas asal ham mi~ḫarim.", "Çok iyi. Ben balı severim, o yüzden bal da alalım."],
   ["Meryem", "پس لیست کامل است.", "Pas list-e kâmel ast.", "O zaman liste tamam."],
   ["Ali", "نه، هنوز دسر نداریم!", "Na, hanuz desar nadârim!", "Hayır, hâlâ tatlımız yok!"],
   ["Meryem", "درست است. یک کیک کوچک بخریم.", "Dorost ast. Yek keyk-e kučak bḫarim.", "Doğru. Küçük bir pasta alalım."],
   ["Ali", "عالی است! امشب دسر داریم.", "Âli ast! Emšab desar dârim.", "Harika! Bu gece tatlımız olur."],
   ["Meryem", "پس برویم!", "Pas beravim!", "O zaman gidelim!"]]}
 ],
 "esle": [
  ["تو صبحانه چه داری؟", "من نان و پنیر دارم."],
  ["شما عسل دارید؟", "بله، عسل داریم."],
  ["او چای دوست دارد؟", "بله، او چای را دوست دارد."],
  ["آن‌ها گوشت دارند؟", "نه، آن‌ها گوشت ندارند."],
  ["دسر دارید؟", "بله، امشب یک کیک داریم."],
  ["شما شیر دارید؟", "نه، امروز شیر نداریم."]],
 "okuma": {"baslik": "خانواده‌ی رضایی و صبحانه", "baslikTr": "Rızâyî Ailesi ve Kahvaltı", "paragraflar": [
  ["در خانه‌ی خانواده‌ی رضایی، صبحانه همیشه سر میز بزرگ خورده می‌شود. مادر، فاطمه، هر صبح نان تازه می‌گیرد و پدر، حسن، چای را دم می‌کند. آن‌ها معمولاً پنیر، گردو و کمی عسل روی میز دارند.",
   "Rızâyî ailesinin evinde kahvaltı her sabah büyük masada yenir. Anne Fâtime her sabah taze ekmek alır, baba Hasan çayı demler. Genellikle masada peynir, ceviz ve biraz bal bulunur."],
  ["بچه‌ها، امیر و نیلوفر، شیر دوست دارند، اما امروز شیر ندارند. نیلوفر یک کاسه ماست با میوه می‌خورد و امیر تخم‌مرغ آب‌پز را ترجیح می‌دهد. مادر گفت: «فردا شیر می‌خریم.»",
   "Çocuklar Emir ve Nilüfer sütü sever, ama bugün süt yok. Nilüfer meyveli bir kase yoğurt yer, Emir ise haşlanmış yumurtayı tercih eder. Anne dedi ki: «Yarın süt alırız.»"],
  ["پدر در کارخانه‌ی نان کار می‌کند، اما صبحانه را در خانه می‌خورد. او سالاد دوست دارد و هر روز مقداری خیار و گوجه کنار بشقاب می‌گذارد. او می‌گوید غذای خوب یعنی غذایی که با خانواده خورده شود.",
   "Baba bir ekmek fabrikasında çalışır, ama kahvaltısını evde yer. Salatayı sever ve her gün tabağın kenarına biraz salatalık ve domates koyar. Ona göre iyi yemek, ailenin birlikte yediği yemektir."],
  ["جمعه‌ها خانواده کمی متفاوت صبحانه می‌خورد. آن‌ها ماهی سرخ‌شده، برنج و سبزی دارند. مادر می‌گوید این غذاها مخصوص روز جمعه است و بوی آن تا همسایه‌ها هم می‌رسد.",
   "Cumaları aile kahvaltıyı biraz farklı yapar. Kızartılmış balık, pirinç ve sebze olur. Anne der ki bu yemekler cuma gününe özeldir ve kokusu komşulara kadar gider."],
  ["امشب نیلوفر یک کیک کوچک درست کرد. او گفت: «کیک را دوست دارم، اما شکر زیاد دوست ندارم.» همه خندیدند و با هم چای نوشیدند. این روز را هیچ‌کس فراموش نمی‌کند و همه خوشحال بودند.",
   "Bu gece Nilüfer küçük bir pasta yaptı. Dedi ki: «Pastayı severim, ama çok şeker sevmem.» Herkes güldü ve birlikte çay içtiler. Bu günü kimse unutmaz ve herkes mutluydu."]
 ], "sorular": [
  {"s": "خانواده‌ی رضایی صبحانه را کجا می‌خورد؟", "tr": "Rızâyî ailesi kahvaltıyı nerede yer?", "c": ["سر میز بزرگ", "در باغ", "در کارخانه"], "d": 0},
  {"s": "نیلوفر صبحانه چه می‌خورد؟", "tr": "Nilüfer kahvaltıda ne yer?", "c": ["یک کاسه ماست با میوه", "نان و کره", "برنج و ماهی"], "d": 0},
  {"s": "پدر چه چیزی را دوست دارد؟", "tr": "Baba neyi sever?", "c": ["سالاد", "شکر", "کیک"], "d": 0},
  {"s": "جمعه‌ها خانواده چه می‌خورد؟", "tr": "Cumaları aile ne yer?", "c": ["ماهی سرخ‌شده و برنج", "فقط نان", "شیر و قهوه"], "d": 0},
  {"s": "نیلوفر درباره‌ی شکر چه گفت؟", "tr": "Nilüfer şeker hakkında ne dedi?", "c": ["زیاد دوست ندارم", "زیاد دوست دارم", "هیچ‌وقت نخوردم"], "d": 0}]},
 "kur": [
  {"tr": "Bir yumurtam var.", "parca": ["من", "یک تخم‌مرغ", "دارم."], "sahte": ["تخم‌مرغ‌ها", "نیستم."]},
  {"tr": "Bugün süt yok bizde.", "parca": ["ما امروز", "شیر", "نداریم."], "sahte": ["شیرها", "می‌داریم."]},
  {"tr": "O salatayı sever.", "parca": ["او", "سالاد", "دوست دارد."], "sahte": ["سالادها", "دارم."]},
  {"tr": "Balınız var mı?", "parca": ["شما", "عسل", "دارید؟"], "sahte": ["عسل‌ها", "داریم؟"]}],
 "kelimeler": [
  {"k": "میوه", "ok": "mivé", "t": "isim", "tr": "meyve", "tanim": "بخشی از گیاه که شیرین و خوردنی است.", "tanimTr": "Bitkinin tatlı ve yenilebilir kısmı.", "ornek": "میوه‌ی تازه خوب است.", "ornekOk": "Mivé-ye tâze ḫub ast.", "ornekTr": "Taze meyve iyidir."},
  {"k": "سبزی", "ok": "sabzi", "t": "isim", "tr": "sebze, yeşillik", "tanim": "گیاهانی سبز که با غذا می‌خوریم.", "tanimTr": "Yemekle yediğimiz yeşil bitkiler.", "ornek": "سبزی برای سالاد است.", "ornekOk": "Sabzi barây-e sâlâd ast.", "ornekTr": "Yeşillik salata içindir."},
  {"k": "گوشت", "ok": "gušt", "t": "isim", "tr": "et", "tanim": "بخشی از بدن حیوان که خوراکی است.", "tanimTr": "Hayvanın yenilebilen kısmı.", "ornek": "گوشت گران است.", "ornekOk": "Gušt gerân ast.", "ornekTr": "Et pahalı."},
  {"k": "مرغ", "ok": "morğ", "t": "isim", "tr": "tavuk", "tanim": "پرنده‌ای که گوشتش خورده می‌شود.", "tanimTr": "Etinin yendiği kanatlı.", "ornek": "مرغ پخته است.", "ornekOk": "Morğ pohte ast.", "ornekTr": "Tavuk pişmiş."},
  {"k": "ماهی", "ok": "mâhi", "t": "isim", "tr": "balık", "tanim": "حیوان دریایی یا رودخانه‌ای که شنا می‌کند.", "tanimTr": "Denizde ya da nehirde yüzen hayvan.", "ornek": "ماهی تازه است.", "ornekOk": "Mâhi tâze ast.", "ornekTr": "Balık taze."},
  {"k": "برنج", "ok": "berenj", "t": "isim", "tr": "pirinç", "tanim": "دانه‌ای که در ایران غذای اصلی است.", "tanimTr": "İran'da ana yemek olan tahıl.", "ornek": "برنج را بپز.", "ornekOk": "Berenj-râ bepaz.", "ornekTr": "Pirinci pişir."},
  {"k": "سوپ", "ok": "sup", "t": "isim", "tr": "çorba", "tanim": "غذای آبکی که در کاسه می‌خوریم.", "tanimTr": "Kâsede yediğimiz sulu yemek.", "ornek": "سوپ داغ است.", "ornekOk": "Sup dâḡ ast.", "ornekTr": "Çorba sıcak."},
  {"k": "سالاد", "ok": "sâlâd", "t": "isim", "tr": "salata", "tanim": "غذایی سرد از سبزی و میوه.", "tanimTr": "Sebze ve meyveden yapılan soğuk yemek.", "ornek": "سالاد را بیاور.", "ornekOk": "Sâlâd-râ biyâr.", "ornekTr": "Salatayı getir."},
  {"k": "شیر", "ok": "šir", "t": "isim", "tr": "süt", "tanim": "نوشیدنی سفیدی که از گاو به دست می‌آید.", "tanimTr": "İnekten elde edilen beyaz içecek.", "ornek": "شیر سرد است.", "ornekOk": "Šir sard ast.", "ornekTr": "Süt soğuk."},
  {"k": "تخم‌مرغ", "ok": "toḫm-morğ", "t": "isim", "tr": "yumurta", "tanim": "چیزی که مرغ می‌گذارد و از آن جوجه بیرون می‌آید.", "tanimTr": "Tavuğun yumurtladığı, içinden civciv çıkan şey.", "ornek": "تخم‌مرغ آب‌پز خوردم.", "ornekOk": "Toḫm-morğ âb-paz ḫordam.", "ornekTr": "Haşlanmış yumurta yedim."},
  {"k": "کره", "ok": "kare", "t": "isim", "tr": "tereyağı", "tanim": "چربی نرم که از شیر گرفته می‌شود.", "tanimTr": "Sütten elde edilen yumuşak yağ.", "ornek": "کره روی نان بگذار.", "ornekOk": "Kare ruy-e nân begozâr.", "ornekTr": "Tereyağını ekmeğin üstüne koy."},
  {"k": "عسل", "ok": "asal", "t": "isim", "tr": "bal", "tanim": "ماده‌ی شیرین که زنبورها می‌سازند.", "tanimTr": "Arıların yaptığı tatlı madde.", "ornek": "عسل شیرین است.", "ornekOk": "Asal širin ast.", "ornekTr": "Bal tatlı."},
  {"k": "نمک", "ok": "namak", "t": "isim", "tr": "tuz", "tanim": "ماده‌ای سفید که به غذا می‌زنیم.", "tanimTr": "Yemeğe kattığımız beyaz madde.", "ornek": "نمک را بیاور.", "ornekOk": "Namak-râ biyâr.", "ornekTr": "Tuzu getir."},
  {"k": "شکر", "ok": "šekar", "t": "isim", "tr": "şeker", "tanim": "ماده‌ی شیرین سفید که در چای می‌ریزیم.", "tanimTr": "Çaya kattığımız beyaz tatlı madde.", "ornek": "شکر را کم کن.", "ornekOk": "Šekar-râ kam kon.", "ornekTr": "Şekeri az koy."},
  {"k": "غذا", "ok": "ḡazâ", "t": "isim", "tr": "yemek", "tanim": "چیزی که برای زنده ماندن می‌خوریم.", "tanimTr": "Yaşamak için yediğimiz şey.", "ornek": "غذا آماده است.", "ornekOk": "Ḡazâ âmâde ast.", "ornekTr": "Yemek hazır."},
  {"k": "بستنی", "ok": "bastani", "t": "isim", "tr": "dondurma", "tanim": "خوراکی سرد و شیرین که از شیر و شکر درست می‌شود.", "tanimTr": "Süt ve şekerle yapılan soğuk, tatlı besin.", "ornek": "بستنی سرد است.", "ornekOk": "Bastani sard ast.", "ornekTr": "Dondurma soğuk."},
  {"k": "ماست", "ok": "mâst", "t": "isim", "tr": "yoğurt", "tanim": "خوراکی سفید و ترش که از شیر درست می‌شود.", "tanimTr": "Sütten yapılan beyaz, ekşi besin.", "ornek": "ماست تازه است.", "ornekOk": "Mâst tâze ast.", "ornekTr": "Yoğurt taze."},
  {"k": "پنیر", "ok": "panir", "t": "isim", "tr": "peynir", "tanim": "خوراکی که از شیر به دست می‌آید و نمک دارد.", "tanimTr": "Sütten elde edilen, tuzlu besin.", "ornek": "پنیر و نان بخور.", "ornekOk": "Panir va nân bḫor.", "ornekTr": "Peynir ve ekmek ye."},
  {"k": "زیتون", "ok": "zeytun", "t": "isim", "tr": "zeytin", "tanim": "میوه‌ی کوچک و تلخ یا شور که روغن دارد.", "tanimTr": "Yağlı, tuzlu ya da acımsı küçük meyve.", "ornek": "زیتون سبز را دوست دارم.", "ornekOk": "Zeytun sabz-râ dust dârâm.", "ornekTr": "Yeşil zeytini severim."},
  {"k": "سیب", "ok": "sib", "t": "isim", "tr": "elma", "tanim": "میوه‌ی گرد و سرخ یا سبز.", "tanimTr": "Yuvarlak, kırmızı ya da yeşil meyve.", "ornek": "سیب بخور.", "ornekOk": "Sib bḫor.", "ornekTr": "Elma ye."},
  {"k": "موز", "ok": "moz", "t": "isim", "tr": "muz", "tanim": "میوه‌ی زرد و کشیده.", "tanimTr": "Sarı ve uzun meyve.", "ornek": "موز را دوست دارم.", "ornekOk": "Moz-râ dust dârâm.", "ornekTr": "Muzu severim."},
  {"k": "خیار", "ok": "ḫiyâr", "t": "isim", "tr": "salatalık", "tanim": "سبزی سبز و دراز که در سالاد می‌ریزیم.", "tanimTr": "Salataya kattığımız uzun yeşil sebze.", "ornek": "خیار تازه است.", "ornekOk": "Ḫiyâr tâze ast.", "ornekTr": "Salatalık taze."}
 ],
 "hikaye": {"baslik": "Kahvaltıdan Sonra", "baslikTr": "Kahvaltıdan Sonra", "paragraflar": [
  ["صبح‌ها من معمولاً صبحانه‌ی سبکی دارم. امروز یک تخم‌مرغ، کمی نان و یک لیوان شیر خوردم. مادرم هم کره و عسل را روی میز گذاشت. ما خیلی آرام صبحانه می‌خوریم و از روز تازه حرف می‌زنیم.",
   "Sabahları genelde hafif bir kahvaltı yaparım. Bugün bir yumurta, biraz ekmek ve bir bardak süt içtim. Annem de masaya tereyağı ile bal koydu. Kahvaltıyı çok sakin yeriz ve yeni güne dair konuşuruz."],
  ["من یک دوست دارم که عاشق غذاهای ایرانی است. او دوست دارد برنج با سبزی درست کند و همیشه می‌گوید غذا باید گرم و تازه باشد. این هفته او یک سوپ ماهی درست کرد و با سالاد و ماست خورد.",
   "Bir arkadaşım var, İran yemeklerine bayılır. Pirinci sebzeyle pişirmeyi sever ve her zaman yemeğin sıcak ve taze olması gerektiğini söyler. Bu hafta balıklı bir çorba yaptı ve salata ile yoğurtla yedik."],
  ["در بازار محلی، میوه و سبزی همیشه تازه است. من سیب، موز، زیتون و گوجه می‌خرم. فروشنده گوشت و مرغ هم دارد، اما من امروز فقط پنیر و ماست خریدم. او گفت عسل این سال خیلی خوب است.",
   "Mahalli pazarda meyve ve sebze her zaman taze olur. Ben elma, muz, zeytin ve domates alırım. Satıcının et ve tavuğu da var, ama ben bugün sadece peynir ve yoğurt aldım. Bu yılın balının çok iyi olduğunu söyledi."],
  ["شب‌ها برای شام غذا درست می‌کنم. گاهی برنج و مرغ، گاهی هم سوپ. اگر شکر یا نمک کم باشد، به فروشگاه می‌روم. این کار را معمولاً بعد از کار انجام می‌دهم.",
   "Geceleri akşam yemeği için yemek pişiririm. Bazen pirinç ve tavuk, bazen de çorba yaparım. Şeker ya da tuz azalırsa markete giderim. Bunu genelde işten sonra yaparım."],
  ["دسر مورد علاقه‌ی من کیک نیست، بلکه یک کاسه‌ی کوچک ماست با عسل است. گاهی هم یک تکه کیک می‌خورم، اما زیاد نه. من دوست دارم کمی شیرین بخورم.",
   "En sevdiğim tatlı pasta değil, küçük bir kase bal katılmış yoğurttur. Bazen bir dilim pasta da yerim, ama çok değil. Biraz tatlı yemeyi seviyorum."],
  ["تابستان‌ها بعد از ظهر، ما یک بستنی کوچک می‌خوریم و کنار پنجره می‌نشینیم. آن وقت‌ها بوی نان تازه از فر می‌آید و همه‌ی خانواده دور هم جمع می‌شوند. گاهی شیر و عسل را با هم مخلوط می‌کنیم و یک نوشیدنی شیرین درست می‌کنیم. این کارها برای ما مثل یک جشن کوچک است. زمستان‌ها هم سوپ داغ و سالاد سرد کنار هم می‌آیند و سفره‌ی ما رنگارنگ می‌شود.",
   "Yaz akşamları bir dondurma yer ve pencere kenarına otururuz. O zamanlar fırından taze ekmeğin kokusu gelir ve bütün aile bir araya toplanır. Bazen sütü balla karıştırıp tatlı bir içecek yaparız. Bu işler bizim için küçük bir şenlik gibidir. Kışın da sıcak çorba ile soğuk salata yan yana gelir ve sofrамız renkli olur."],
  ["در خانه‌ی ما هر کس کاری دارد. پدر صبح زود به کارخانه می‌رود، مادر کلاس زبان می‌گذارد و من با دوستانم در کافه‌ی محله درس می‌خوانم. عصرها که همه برمی‌گردند، میز را می‌چینیم و از کار و درس و آدم‌های تازه‌ای که دیده‌ایم حرف می‌زنیم.",
   "Bizim evde herkesin bir işi var. Babam sabah erken fabrikaya gider, annem dil kursuna gider, ben de arkadaşlarımla mahalle kafesinde ders çalışırım. Akşamları herkes dönünce sofrayı kurarız ve iş, ders ile gördüğümüz yeni insanlar hakkında konuşuruz."],
  ["سال‌ها پیش، پدربزرگم هر پنجشنبه سالاد درست می‌کرد. او خیار و پیاز و زیتون را خیلی ریز خرد می‌کرد و با کمی نمک و روغن مخلوط می‌کرد. من هنوز بوی آن سالاد را یادم می‌آید و هر وقت آن را می‌خورم، لبخند می‌زنم. این خاطره همیشه با من است.",
   "Yıllar önce büyükbabam her perşembe salata hazırlardı. Salatalığı, soğanı ve zeytini çok ince doğrar, biraz tuz ve yağla karıştırırdı. Hâlâ o salatanın kokusunu hatırlarım ve her yediğimde gülümserim."]
 ], "sorular": [
  {"s": "راوی صبح‌ها معمولاً چه می‌خورد؟", "tr": "Anlatıcı sabahları genelde ne yer?", "c": ["صبحانه‌ی سبک", "غذای چرب", "هیچ‌چیز"], "d": 0},
  {"s": "دوست راوی این هفته چه درست کرد؟", "tr": "Arkadaşı bu hafta ne yaptı?", "c": ["سوپ ماهی", "کیک", "قهوه"], "d": 0},
  {"s": "راوی امروز در بازار چه خرید؟", "tr": "Anlatıcı bugün pazardan ne aldı?", "c": ["پنیر و ماست", "گوشت و مرغ", "برنج و شکر"], "d": 0},
  {"s": "دسر مورد علاقه‌ی راوی چیست؟", "tr": "Anlatıcının en sevdiği tatlı nedir?", "c": ["ماست با عسل", "کیک شکلاتی", "بستنی"], "d": 0},
  {"s": "پدربزرگ راوی هر پنجشنبه چه درست می‌کرد؟", "tr": "Büyükbabası her perşembe ne hazırlardı?", "c": ["سالاد", "سوپ", "کیک"], "d": 0},
  {"s": "راوی بعد از کار معمولاً چه کاری می‌کند؟", "tr": "Anlatıcı işten sonra genelde ne yapar?", "c": ["به فروشگاه می‌رود", "به باشگاه می‌رود", "می‌خوابد"], "d": 0}],
  "ozet": {"tr": "Anlatıcı kahvaltısını, pazar alışverişini ve sevdiği yemekleri anlatıyor.", "parca": ["صبح‌ها", "من", "صبحانه‌ی سبکی دارم."], "sahte": ["صبحانه‌ها", "هستم."]}}
}

if __name__ == "__main__":
    yaz(U)
