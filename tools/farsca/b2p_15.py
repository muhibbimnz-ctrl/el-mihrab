# B2+ Ünite 15 — İbn Sînâ (eski bilim dili: Arapça kırık çoğullar طبیب/اطبا، حکیم/حکما، مرض/امراض، عضو/اعضا، علم/علوم، خلط/اخلاط، کتاب/کتب; çoğula dişil sıfat uyumu اخلاط اربعه، علوم طبیعیه؛ Farsça çoğul karşılıkları پزشکان، بیماری~ها; eski tıbbın dört nitelik ve dört hılt terimleri)
# Kaynak kontrolü: Ebû Alî Hüseyin b. Abdullah b. Sînâ (370–428 h.), «eş-Şeyhü'r-Reîs»; eserleri: «eş-Şifâ» (ilahiyat, matematik, mantık, tabiiyyât), Farsça «Dânişnâme-i Alâî»; türbesi Hemedan'da (wikifeqh «ابن سینا»; wikishia: Dânişnâme onun en meşhur Farsça eseri, türbe 1333 hş.'de açıldı, 1 Şehrîver İran'da «Hekim Günü»).
#   428/1037'de Alâüddevle Kâkûye ile birlikte sefere çıktı (wikishia). Buhara'da Sâmânî emîri Nûh b. Mansûr onu saraya hekim olarak getirdi (EBSCO «Canon of Medicine»).
#   «el-Kânûn fi't-tıb» 12. yüzyılda Gerard of Cremona tarafından Latinceye çevrildi ve 17. yüzyılın sonlarına kadar Avrupa'da tıp öğrencilerinin standart müfredatında kaldı (Library of Congress 2021667335); ilk baskısı 1473 (Univ. of Virginia HSL).
#   Geceleri öğrencileriyle çalışması: EBSCO «Canon of Medicine» (Hemedan gecelerinde öğrencileriyle Kânûn üzerinde çalıştı).
#   Doğum yeri (Afşana) burada doğrulanmadığı için yazılmadı. Dört hılt (kan, balgam, safra, sevdâ) Galenci eski tıbbın teorisidir; metinde tarihsel bilgi olarak verildi, tıbbi tavsiye değildir.
#   Hikâye ve kişiler kurgudur.
# Çalıştır: python3 tools/farsca/b2p_15.py  →  data/farsca-ders/b2p-15.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "b2p-15",
"giris": {"baslik": "Şeyhü'r-Reîs", "cumleler": [
 ["ابن سینا را «شیخ~الرئیس» می~نامند.", "Ebn-e Sinâ râ «Şeyḫ or-ra'is» minâmand.", "İbn Sînâ'ya «Şeyhü'r-Reîs» denir."],
 ["«قانون» او قرن~ها در اروپا تدریس می~شد.", "«Qânun»-e u qarnhâ dar Orupâ tadris mişod.", "Onun «Kânûn»u yüzyıllarca Avrupa'da okutuldu."],
 ["اطبای قدیم از چهار خلط سخن می~گفتند.", "Atebbâ-ye qadim az çahâr ḫelt soḫan miguftand.", "Eski hekimler dört hılttan söz ederdi."],
 ["مادربزرگ می~گوید مزاج من سرد است!", "Mâdarbozorg miguyad mezâc-e man sard ast!", "Büyükannem mizacımın soğuk olduğunu söylüyor!"],
 ["آرامگاه ابن سینا در همدان است.", "Ârâmgâh-e Ebn-e Sinâ dar Hamadân ast.", "İbn Sînâ'nın türbesi Hemedan'dadır."],
 ["علم با مشاهده آغاز می~شود.", "Elm bâ moşâhede âqâz mişavad.", "Bilim gözlemle başlar."]]},
"gramer": {
 "baslik": "Eski Bilim Dili: Kırık Çoğullar",
 "aciklama": "Klasik Farsça bilim metinleri Arapça terimlerle doludur. Bu terimlerin çoğulu çoğu zaman Arapça <b>kırık çoğul</b> (جمع مکسر) ile yapılır: kelimenin iç yapısı değişir.<br><br><b>1. Sık kalıplar:</b><br>• <span class='fa'>اَفعال</span>: <span class='fa'>مرض → امراض، عضو → اعضا، خلط → اخلاط، جسم → اجسام</span><br>• <span class='fa'>فُعول</span>: <span class='fa'>علم → علوم</span><br>• <span class='fa'>فَعالِل</span>: <span class='fa'>عنصر → عناصر</span><br>• <span class='fa'>فُعَلا / اَفعِلا</span>: <span class='fa'>حکیم → حکما، طبیب → اطبا</span><br>• <span class='fa'>فُعُل</span>: <span class='fa'>کتاب → کتب</span><br><b>2. Farsça karşılık:</b> Aynı kelime Farsça ekle de çoğul yapılabilir ve bugün daha yaygındır: <span class='fa'>پزشکان، بیماری~ها، کتاب~ها</span>. Eski çoğullar resmî, bilimsel ve tarihî metinlerde yaşar.<br><b>3. Dişil sıfat uyumu:</b> Kırık çoğuldan sonra Arapça sıfat dişil (<span class='fa'>ـه</span>) gelir: <span class='fa'>اخلاط اربعه</span> (dört hılt), <span class='fa'>عناصر اربعه</span> (dört unsur), <span class='fa'>علوم طبیعیه</span> (tabiat ilimleri). Modern Farsçada çoğu zaman sadeleşir: <span class='fa'>علوم طبیعی</span>.<br><b>4. Eski tıbbın terimleri:</b> Dört nitelik <span class='fa'>گرمی، سردی، تری (رطوبت)، خشکی</span>; dört hılt <span class='fa'>خون، بلغم، صفرا، سودا</span>; bunların dengesine <span class='fa'>مزاج</span> denir. Bu, İbn Sînâ'nın da kullandığı Galen geleneğinin teorisidir; bugünkü tıp bunun yerine deney ve biyolojiye dayanır.",
 "tablolar": [
  {"baslik": "Kırık çoğullar", "satirlar": [
   ["Tekil", "Kırık çoğul", "Farsça çoğul"],
   ["طبیب", "اطبا", "طبیبان"],
   ["حکیم", "حکما", "حکیمان"],
   ["مرض", "امراض", "بیماری~ها"],
   ["عضو", "اعضا", "عضوها"],
   ["علم", "علوم", "دانش~ها"],
   ["خلط", "اخلاط", "—"],
   ["کتاب", "کتب", "کتاب~ها"]],
   "renk": ["o", "", ""]},
  {"baslik": "Eski tıbbın dörtlüleri", "satirlar": [
   ["Hılt", "Nitelik", "Türkçe"],
   ["خون", "گرم و تر", "kan"],
   ["بلغم", "سرد و تر", "balgam"],
   ["صفرا", "گرم و خشک", "sarı safra"],
   ["سودا", "سرد و خشک", "kara safra (sevdâ)"]],
   "renk": ["o", "", ""]}],
 "kartBaslik": "Eski Bilim Terimleri (dokun, dinle)",
 "kartlar": [
  ["اطبا", "hekimler", "اطبا"],
  ["حکما", "hakîmler, filozoflar", "حکما"],
  ["امراض", "hastalıklar", "امراض"],
  ["اخلاط اربعه", "dört hılt", "اخلاط اربعه"],
  ["مزاج", "mizaç", "مزاج"],
  ["علوم طبیعیه", "tabiat ilimleri", "علوم طبیعیه"],
  ["قانون", "Kânûn (İbn Sînâ'nın tıp kitabı)", "قانون"]],
 "notlar": [
  "<b>Kânûn'un yolculuğu:</b> İbn Sînâ'nın Arapça «<span class='fa'>القانون فی الطب</span>»ı 12. yüzyılda Gerard of Cremona tarafından Latinceye çevrildi; 1473'te basıldı ve 17. yüzyılın sonlarına kadar Avrupa'da tıp öğrencilerinin standart ders kitapları arasında kaldı.",
  "<b>Farsça eseri:</b> İbn Sînâ eserlerinin çoğunu Arapça yazdı; Farsça en meşhur eseri «<span class='fa'>دانشنامهٔ علایی</span>»dir (Alâüddevle Kâkûye adına).",
  "<b>Gündelik «mizaç»:</b> İran'da bugün de yiyecekler halk arasında «<span class='fa'>گرم</span>» ve «<span class='fa'>سرد</span>» diye ayrılır (<span class='fa'>خرما گرم است، ماست سرد است</span>). Bu, eski tıbbın gündelik dile kalmış izidir; tıbbi bir teşhis değildir."],
 "ornekler": [
  ["اطبای قدیم نبض بیمار را با دقت می~گرفتند.", "Atebbâ-ye qadim nabz-e bimâr râ bâ deqqat migereftand.", "Eski hekimler hastanın nabzını dikkatle tutarlardı."],
  ["حکما دربارهٔ عناصر اربعه بحث می~کردند.", "Hokamâ darbâre-ye anâser-e arba'e bahs mikardand.", "Filozoflar dört unsur üzerine tartışırlardı."],
  ["این کتاب دربارهٔ امراض چشم است.", "In ketâb darbâre-ye amrâz-e çeşm ast.", "Bu kitap göz hastalıkları hakkındadır."],
  ["قلب از مهم~ترین اعضای بدن است.", "Qalb az mohemtarin a'zâ-ye badan ast.", "Kalp bedenin en önemli organlarındandır."],
  ["در طب قدیم، بلغم را سرد و تر می~دانستند.", "Dar tebb-e qadim, balqam râ sard va tar midânestand.", "Eski tıpta balgamı soğuk ve nemli sayarlardı."],
  ["ابن سینا مؤلف بیش از یک دانشنامه است.", "Ebn-e Sinâ mo'allef-e biş az yek dâneşnâme ast.", "İbn Sînâ birden fazla ansiklopedinin yazarıdır."],
  ["جراحان امروز با دستگاه~های دقیق کار می~کنند.", "Carrâhân emruz bâ dastgâhhâ-ye daqiq kâr mikonand.", "Cerrahlar bugün hassas cihazlarla çalışıyor."],
  ["گیاهان دارویی در طب سنتی جایگاه مهمی داشتند.", "Giyâhân-e dâruyi dar tebb-e sonnati câygâh-e mohemmi dâştand.", "Şifalı bitkilerin geleneksel tıpta önemli bir yeri vardı."],
  ["سلامت تن به خواب و غذای درست بستگی دارد.", "Salâmat-e tan be ḫâb va qazâ-ye dorost bastegi dârad.", "Beden sağlığı doğru uyku ve beslenmeye bağlıdır."],
  ["دانشمند باید پیش از حکم کردن، مشاهده کند.", "Dâneşmand bâyad piş az hokm kardan, moşâhede konad.", "Bilim insanı hüküm vermeden önce gözlem yapmalıdır."]]},
"bosluk": [
 {"s": "«طبیب» در جمع مکسر می~شود «___».", "c": ["اطبا", "طبیبات", "طبها"], "d": 0, "tr": "«Tabîb»in kırık çoğulu «etıbbâ»dır."},
 {"s": "«حکیم» در جمع مکسر می~شود «___».", "c": ["حکما", "احکام", "حکیمات"], "d": 0, "tr": "«Hakîm»in kırık çoğulu «hukemâ»dır."},
 {"s": "این کتاب دربارهٔ ___ چشم است.", "c": ["امراض", "مرضان", "امرض"], "d": 0, "tr": "Bu kitap göz hastalıkları hakkındadır."},
 {"s": "اطبای قدیم از اخلاط ___ سخن می~گفتند.", "c": ["اربعه", "چهار~ها", "اربع~ها"], "d": 0, "tr": "Eski hekimler dört hılttan söz ederdi."},
 {"s": "قلب از مهم~ترین ___ بدن است.", "c": ["اعضای", "عضوات", "اعاضی"], "d": 0, "tr": "Kalp bedenin en önemli organlarındandır."},
 {"s": "در طب قدیم، تعادل اخلاط را ___ می~گفتند.", "c": ["مزاج", "نبض", "جراح"], "d": 0, "tr": "Eski tıpta hıltların dengesine mizaç derlerdi."},
 {"s": "«قانون» در قرن دوازدهم به ___ ترجمه شد.", "c": ["لاتین", "فارسی", "ترکی"], "d": 0, "tr": "«Kânûn» 12. yüzyılda Latinceye çevrildi."},
 {"s": "آرامگاه ابن سینا در ___ است.", "c": ["همدان", "بخارا", "شیراز"], "d": 0, "tr": "İbn Sînâ'nın türbesi Hemedan'dadır."}],
"secim": [
 {"c": ["اطبا", "طبیب~ات"], "d": 0, "neden": "Kırık çoğul"},
 {"c": ["علوم طبیعیه", "علوم طبیعی~ها"], "d": 0, "neden": "Kırık çoğul + dişil sıfat"},
 {"c": ["اخلاط اربعه", "اخلاط اربع~ها"], "d": 0, "neden": "Dişil uyum"},
 {"c": ["کتب قدیم", "کتاب~ات قدیم"], "d": 0, "neden": "کتاب → کتب"},
 {"c": ["عضو → اعضا", "عضو → عضوات"], "d": 0, "neden": "افعال kalıbı"},
 {"c": ["بلغم: سرد و تر", "بلغم: گرم و خشک"], "d": 0, "neden": "Eski tıpta balgam soğuk-nemli"},
 {"c": ["قانون به لاتین ترجمه شد.", "قانون به فارسی نوشته شد."], "d": 0, "neden": "Kânûn Arapçadır, Latinceye çevrildi"},
 {"c": ["دانشنامهٔ علایی به فارسی است.", "دانشنامهٔ علایی به لاتین است."], "d": 0, "neden": "Farsça eseri"}],
"diyaloglar": [
 {"baslik": "Büyükannenin Teşhisi (Emre ve Sepîde)", "durum": "Emre başı ağrıyınca Sepîde'nin büyükannesi ona «mizacın soğumuş» diyor. Sepîde açıklıyor.",
  "kisiler": {"Emre": 3, "Sepîde": 2}, "satirlar": [
  ["Emre", "سپیده، مادربزرگت گفت مزاجم سرد شده و باید خرما بخورم!", "Sepide, mâdarbozorgat goft mezâcam sard şode va bâyad ḫormâ boḫoram!", "Sepîde, büyükannen mizacımın soğuduğunu ve hurma yemem gerektiğini söyledi!"],
  ["Sepîde", "(می~خندد) این حرف از طب قدیم آمده. در ایران هنوز غذاها را گرم و سرد می~دانند.", "(Mi-ḫandad) In harf az tebb-e qadim âmade. Dar Irân hanuz qazâhâ râ garm va sard midânand.", "(Güler) Bu söz eski tıptan geliyor. İran'da yiyecekler hâlâ sıcak ve soğuk diye ayrılır."],
  ["Emre", "یعنی خرما گرم است؟", "Ya'ni ḫormâ garm ast?", "Yani hurma sıcak mı?"],
  ["Sepîde", "به قول مادربزرگ، بله. ماست سرد است، خرما و عسل گرم.", "Be qowl-e mâdarbozorg, bale. Mâst sard ast, ḫormâ va asal garm.", "Büyükannemin deyişiyle evet. Yoğurt soğuk, hurma ve bal sıcak."],
  ["Emre", "این از کجا آمده؟", "In az kocâ âmade?", "Bu nereden geliyor?"],
  ["Sepîde", "از نظریهٔ اخلاط اربعه: خون، بلغم، صفرا و سودا. ابن سینا هم در «قانون» از آن استفاده کرده.", "Az nazariye-ye aḫlât-e arba'e: ḫun, balqam, safrâ va sowdâ. Ebn-e Sinâ ham dar «Qânun» az ân estefâde karde.", "Dört hılt teorisinden: kan, balgam, safra ve sevdâ. İbn Sînâ da «Kânûn»da onu kullanmış."],
  ["Emre", "پس مادربزرگت شاگرد ابن سیناست!", "Pas mâdarbozorgat şâgerd-e Ebn-e Sinâst!", "O zaman büyükannen İbn Sînâ'nın öğrencisi!"],
  ["Sepîde", "(می~خندد) تقریباً! ولی امروز پزشکی بر آزمایش و علم زیستی تکیه دارد، نه بر اخلاط.", "(Mi-ḫandad) Taqriban! Vali emruz pezeşki bar âzmâyeş va elm-e zisti tekye dârad, na bar aḫlât.", "(Güler) Neredeyse! Ama bugün tıp hılt teorisine değil, deneye ve biyolojiye dayanıyor."],
  ["Emre", "پس خرما نخورم؟", "Pas ḫormâ naḫoram?", "O zaman hurma yemeyeyim mi?"],
  ["Sepîde", "بخور، ضرری ندارد و خوشمزه است! ولی اگر سردردت ادامه پیدا کرد، پیش پزشک برو.", "Beḫor, zarari nadârad va ḫoşmaze ast! Vali agar sardardat edâme peydâ kard, piş-e pezeşk boro.", "Ye, zararı yok, lezzetli de! Ama baş ağrın devam ederse doktora git."],
  ["Emre", "بیشتر خسته~ام. دیشب تا دیروقت درس خواندم.", "Biştar ḫaste-am. Dişab tâ dirvaqt dars ḫândam.", "Daha çok yorgunum. Dün gece geç saate kadar ders çalıştım."],
  ["Sepîde", "پس بهترین درمان، خواب است؛ این را هم ابن سینا می~پسندید!", "Pas behtarin darmân, ḫâb ast; in râ ham Ebn-e Sinâ mipasandid!", "O zaman en iyi tedavi uyku; bunu İbn Sînâ da beğenirdi!"],
  ["Emre", "هفتهٔ بعد که به همدان می~رویم، از او تشکر می~کنم.", "Hafte-ye ba'd ke be Hamadân miravim, az u taşakkor mikonam.", "Gelecek hafta Hemedan'a gidince ona teşekkür ederim."],
  ["Sepîde", "سر آرامگاهش، یک فاتحه هم بخوان.", "Sar-e ârâmgâhaş, yek fâteha ham beḫân.", "Türbesinin başında bir Fatiha da oku."]]},
 {"baslik": "Hemedan'da (Emre ve Dr. Âraş)", "durum": "Emre, Hemedan'daki İbn Sînâ türbesinin yanında genç bir hekim olan Dr. Âraş ile sohbet ediyor.",
  "kisiler": {"Emre": 3, "Dr. Âraş": 1}, "satirlar": [
  ["Dr. Âraş", "اولین بار است به همدان آمده~اید؟", "Avvalin bâr ast be Hamadân âmade-id?", "Hemedan'a ilk kez mi geliyorsunuz?"],
  ["Emre", "بله. شما هم زائرید؟", "Bale. Şomâ ham zâ'erid?", "Evet. Siz de ziyaretçi misiniz?"],
  ["Dr. Âraş", "من پزشکم. هر سال اول شهریور، روز پزشک، این~جا می~آیم.", "Man pezeşkam. Har sâl avval-e Şahrivar, ruz-e pezeşk, injâ miâyam.", "Ben doktorum. Her yıl 1 Şehrîver'de, Hekim Günü'nde buraya gelirim."],
  ["Emre", "روز پزشک، روز تولد ابن سیناست؟", "Ruz-e pezeşk, ruz-e tavallod-e Ebn-e Sinâst?", "Hekim Günü İbn Sînâ'nın doğum günü mü?"],
  ["Dr. Âraş", "بله، در ایران آن را به نام او نام~گذاری کرده~اند.", "Bale, dar Irân ân râ be nâm-e u nâmgozâri karde-and.", "Evet, İran'da o günü onun adına ayırmışlar."],
  ["Emre", "شما هنوز «قانون» را می~خوانید؟", "Şomâ hanuz «Qânun» râ miḫânid?", "Siz hâlâ «Kânûn»u okuyor musunuz?"],
  ["Dr. Âraş", "برای درمان نه؛ برای تاریخ پزشکی و برای روشش، بله.", "Barâ-ye darmân na; barâ-ye târiḫ-e pezeşki va barâ-ye raveşaş, bale.", "Tedavi için hayır; tıp tarihi ve yöntemi için evet."],
  ["Emre", "روشش چه بود؟", "Raveşaş çe bud?", "Yöntemi neydi?"],
  ["Dr. Âraş", "مشاهدهٔ دقیق بیمار، نوشتن نظم~مند، و مقایسهٔ تجربه با کتاب~های پیشینیان.", "Moşâhede-ye daqiq-e bimâr, neveştan-e nazmmand, va moqâyese-ye tacrobe bâ ketâbhâ-ye pişiniyân.", "Hastayı dikkatle gözlemlemek, düzenli yazmak ve tecrübeyi öncekilerin kitaplarıyla karşılaştırmak."],
  ["Emre", "و اخلاط اربعه؟", "Va aḫlât-e arba'e?", "Ya dört hılt?"],
  ["Dr. Âraş", "آن نظریهٔ زمان او بود و امروز کنار رفته. ولی دقت و پشتکارش هنوز درس است.", "Ân nazariye-ye zamân-e u bud va emruz kenâr rafte. Vali deqqat va poştkâraş hanuz dars ast.", "O, onun zamanının teorisiydi ve bugün terk edildi. Ama titizliği ve azmi hâlâ ders."],
  ["Emre", "شنیده~ام «قانون» قرن~ها در اروپا تدریس می~شد.", "Şenide-am «Qânun» qarnhâ dar Orupâ tadris mişod.", "«Kânûn»un yüzyıllarca Avrupa'da okutulduğunu duydum."],
  ["Dr. Âraş", "بله؛ در قرن دوازدهم به لاتین ترجمه شد و تا اواخر قرن هفدهم در برنامهٔ دانشجویان پزشکی بود.", "Bale; dar qarn-e davâzdahom be Lâtin tarcome şod va tâ avâḫer-e qarn-e hefdahom dar barnâme-ye dâneşcuyân-e pezeşki bud.", "Evet; 12. yüzyılda Latinceye çevrildi ve 17. yüzyılın sonlarına kadar tıp öğrencilerinin programındaydı."],
  ["Emre", "یک کتاب، هفت قرن! این را به مادربزرگ سپیده می~گویم.", "Yek ketâb, haft qarn! In râ be mâdarbozorg-e Sepide miguyam.", "Bir kitap, yedi yüzyıl! Bunu Sepîde'nin büyükannesine anlatacağım."]]}],
"esle": [
 ["hekimler (kırık çoğul)", "اطبا"],
 ["hastalıklar", "امراض"],
 ["organlar", "اعضا"],
 ["dört hılt", "اخلاط اربعه"],
 ["İbn Sînâ'nın Farsça eseri", "دانشنامهٔ علایی"],
 ["İbn Sînâ'nın tıp kitabı", "قانون"]],
"okuma": {"baslik": "شیخ~الرئیس", "baslikTr": "Şeyhü'r-Reîs", "paragraflar": [
 ["ابوعلی حسین بن عبدالله بن سینا، که او را «شیخ~الرئیس» می~نامند، در سال ۳۷۰ هجری قمری به دنیا آمد و در سال ۴۲۸ درگذشت. او از بزرگ~ترین فیلسوفان و پزشکان جهان اسلام است. در جوانی در بخارا به دربار امیر سامانی، نوح بن منصور، راه یافت و پزشک او شد. زندگی~اش پرفراز و نشیب بود: مدتی وزیر شد، به شهرهای بسیاری سفر کرد و مدتی هم در زندان گذراند؛ اما در همهٔ این سال~ها از نوشتن دست نکشید و گاهی شب~ها تا دیروقت برای شاگردانش درس می~گفت.",
  "«Şeyhü'r-Reîs» denen Ebû Alî Hüseyin b. Abdullah b. Sînâ, hicrî 370 yılında doğdu ve 428'de öldü. İslam dünyasının en büyük filozof ve hekimlerindendir. Gençliğinde Buhara'da Sâmânî emîri Nûh b. Mansûr'un sarayına girdi ve onun hekimi oldu. Hayatı inişli çıkışlıydı: Bir süre vezir oldu, birçok şehre yolculuk etti ve bir süre de hapiste kaldı; ama bütün bu yıllarda yazmayı bırakmadı ve bazen geceleri geç saatlere kadar öğrencilerine ders verdi."],
 ["مهم~ترین اثر فلسفی او «شفا» است که دربارهٔ منطق، طبیعیات، ریاضیات و الاهیات بحث می~کند. اثر پزشکی بزرگش «القانون فی الطب» است که به عربی نوشته شده. این کتاب در قرن دوازدهم میلادی به دست ژرار کرمونایی به لاتین ترجمه شد، در سال ۱۴۷۳ چاپ شد و تا اواخر قرن هفدهم در برنامهٔ درسی دانشجویان پزشکی اروپا باقی ماند. مشهورترین اثر فارسی او «دانشنامهٔ علایی» است که آن را برای علاءالدوله کاکویه نوشت.",
  "En önemli felsefe eseri mantık, tabiiyyât, matematik ve ilahiyatı ele alan «eş-Şifâ»dır. Büyük tıp eseri ise Arapça yazılmış «el-Kânûn fi't-tıb»dır. Bu kitap 12. yüzyılda Gerard of Cremona tarafından Latinceye çevrildi, 1473'te basıldı ve 17. yüzyılın sonlarına kadar Avrupalı tıp öğrencilerinin ders programında kaldı. En meşhur Farsça eseri ise Alâüddevle Kâkûye için yazdığı «Dânişnâme-i Alâî»dir."],
 ["ابن سینا در پزشکی از نظریهٔ اخلاط اربعه، که از جالینوس به او رسیده بود، استفاده می~کرد. این نظریه امروز کنار گذاشته شده، اما روش او هنوز ارزش دارد: مشاهدهٔ دقیق، دسته~بندی منظم امراض و نوشتن روشن. نام او در شرق و غرب ماند و پزشکان اروپایی او را با نام لاتینی «اویسنا» می~شناختند. ابن سینا در سال ۴۲۸ در سفری همراه علاءالدوله درگذشت و آرامگاهش در همدان است. در ایران روز اول شهریور را به یاد او «روز پزشک» نامیده~اند.",
  "İbn Sînâ tıpta Câlînûs'tan (Galen) kendisine ulaşan dört hılt teorisini kullanıyordu. Bu teori bugün terk edilmiştir, ama yöntemi hâlâ değerlidir: dikkatli gözlem, hastalıkların düzenli sınıflandırılması ve açık yazım. Adı doğuda ve batıda yaşadı; Avrupalı hekimler onu Latince «Avicenna» adıyla tanıdı. İbn Sînâ 428 yılında Alâüddevle ile bir sefer sırasında öldü; türbesi Hemedan'dadır. İran'da 1 Şehrîver onun anısına «Hekim Günü» olarak adlandırılmıştır."]],
 "sorular": [
  {"s": "ابن سینا را با چه لقبی می~شناسند؟", "tr": "İbn Sînâ hangi lakapla tanınır?", "c": ["شیخ~الرئیس", "پدر شعر نو", "داتا گنج~بخش"], "d": 0},
  {"s": "ابن سینا در بخارا پزشک چه کسی شد؟", "tr": "İbn Sînâ Buhara'da kimin hekimi oldu?", "c": ["نوح بن منصور", "علاءالدوله", "سلطان مسعود"], "d": 0},
  {"s": "«قانون» به چه زبانی نوشته شده است؟", "tr": "«Kânûn» hangi dilde yazılmıştır?", "c": ["عربی", "فارسی", "لاتین"], "d": 0},
  {"s": "«قانون» تا چه زمانی در اروپا تدریس می~شد؟", "tr": "«Kânûn» Avrupa'da ne zamana kadar okutuldu?", "c": ["تا اواخر قرن هفدهم", "تا قرن دهم", "تا امروز"], "d": 0},
  {"s": "آرامگاه ابن سینا کجاست؟", "tr": "İbn Sînâ'nın türbesi nerededir?", "c": ["همدان", "بخارا", "اصفهان"], "d": 0}]},
"kur": [
 {"tr": "Eski hekimler dört hılttan söz ederdi.", "parca": ["اطبای قدیم", "از اخلاط اربعه", "سخن", "می~گفتند."], "sahte": ["طبیبات", "اخلاط چهارها"]},
 {"tr": "Kalp bedenin en önemli organlarındandır.", "parca": ["قلب", "از مهم~ترین", "اعضای بدن", "است."], "sahte": ["عضوات", "امراض"]},
 {"tr": "Kânûn Latinceye çevrildi.", "parca": ["«قانون»", "به لاتین", "ترجمه", "شد."], "sahte": ["از لاتین", "نوشت."]},
 {"tr": "Bilim gözlemle başlar.", "parca": ["علم", "با مشاهده", "آغاز", "می~شود."], "sahte": ["بی~مشاهده", "تمام"]}],
"kelimeler": [
 {"k": "پزشکی", "ok": "pezeşki", "t": "isim", "tr": "tıp", "tanim": "علم شناختن بیماری~ها و درمان آن~ها.", "tanimTr": "Hastalıkları tanıma ve tedavi etme bilimi.", "ornek": "برادرم دانشجوی پزشکی است.", "ornekOk": "Barâdaram dâneşcu-ye pezeşki ast.", "ornekTr": "Kardeşim tıp öğrencisi."},
 {"k": "مزاج", "ok": "mezâc", "t": "isim", "tr": "mizaç", "tanim": "در طب قدیم، تعادل گرمی و سردی و تری و خشکی در بدن؛ همچنین خلق و خو.", "tanimTr": "Eski tıpta bedendeki sıcaklık, soğukluk, nem ve kuruluk dengesi; ayrıca huy.", "ornek": "مزاجش تند است و زود عصبانی می~شود.", "ornekOk": "Mezâcaş tond ast va zud asabâni mişavad.", "ornekTr": "Mizacı sert, çabuk sinirlenir.", "bicim": ["مزاج", "مزاجم", "مزاجش"]},
 {"k": "درمان", "ok": "darmân", "t": "isim", "tr": "tedavi, çare", "tanim": "کاری که برای خوب کردن بیماری انجام می~دهند.", "tanimTr": "Hastalığı iyileştirmek için yapılan iş.", "ornek": "درمان این بیماری طولانی است.", "ornekOk": "Darmân-e in bimâri tulâni ast.", "ornekTr": "Bu hastalığın tedavisi uzun sürer."},
 {"k": "گیاه", "ok": "giyâh", "t": "isim", "tr": "bitki", "tanim": "هر موجود زنده~ای که از خاک می~روید و ریشه و برگ دارد.", "tanimTr": "Topraktan biten, kökü ve yaprağı olan her canlı.", "ornek": "مادرم در بالکن گیاه زیادی دارد.", "ornekOk": "Mâdaram dar bâlkon giyâh-e ziyâdi dârad.", "ornekTr": "Annemin balkonunda çok bitki var.", "bicim": ["گیاه", "گیاهان", "گیاهی"]},
 {"k": "دانشنامه", "ok": "dâneşnâme", "t": "isim", "tr": "ansiklopedi", "tanim": "کتابی که دانش~های گوناگون را به ترتیب در خود جمع کرده است.", "tanimTr": "Çeşitli bilgileri düzenli biçimde bir araya getiren kitap.", "ornek": "این واژه را در دانشنامه پیدا کردم.", "ornekOk": "In vâje râ dar dâneşnâme peydâ kardam.", "ornekTr": "Bu kelimeyi ansiklopedide buldum.", "bicim": ["دانشنامه", "دانشنامهٔ", "دانشنامه~ای"]},
 {"k": "زندان", "ok": "zendân", "t": "isim", "tr": "hapishane, zindan", "tanim": "جایی که مجرمان یا دیگران را در آن نگه می~دارند.", "tanimTr": "Suçluların ya da başkalarının tutulduğu yer.", "ornek": "او چند سال در زندان کتاب نوشت.", "ornekOk": "U çand sâl dar zendân ketâb neveşt.", "ornekTr": "Birkaç yıl hapiste kitap yazdı."},
 {"k": "سلامت", "ok": "salâmat", "t": "isim", "tr": "sağlık, esenlik", "tanim": "بیمار نبودن؛ خوب بودن حال تن و روان.", "tanimTr": "Hasta olmama; beden ve ruhun iyi olması.", "ornek": "سلامت شما برای ما مهم است.", "ornekOk": "Salâmat-e şomâ barâ-ye mâ mohem ast.", "ornekTr": "Sağlığınız bizim için önemli."},
 {"k": "مشاهده", "ok": "moşâhede", "t": "isim", "tr": "gözlem", "tanim": "دیدن دقیق چیزی برای شناختن آن.", "tanimTr": "Bir şeyi tanımak için dikkatle görme.", "ornek": "نتیجه~های او بر مشاهده تکیه دارد.", "ornekOk": "Naticehâ-ye u bar moşâhede tekye dârad.", "ornekTr": "Sonuçları gözleme dayanıyor.", "bicim": ["مشاهده", "مشاهدهٔ"]},
 {"k": "عضو", "ok": "ozv", "t": "isim", "tr": "organ; üye", "tanim": "بخشی از بدن مثل قلب و کبد؛ همچنین کسی که جزو گروهی است.", "tanimTr": "Kalp, karaciğer gibi bedenin bir parçası; ayrıca bir topluluğa dahil kişi.", "ornek": "او عضو انجمن ادبی شهر است.", "ornekOk": "U ozv-e anjoman-e adabi-ye şahr ast.", "ornekTr": "Şehrin edebiyat derneğinin üyesi.", "bicim": ["عضو", "اعضا", "اعضای"]},
 {"k": "جراح", "ok": "carrâh", "t": "isim", "tr": "cerrah", "tanim": "پزشکی که با عمل جراحی بیمار را درمان می~کند.", "tanimTr": "Hastayı ameliyatla tedavi eden doktor.", "ornek": "جراح پنج ساعت در اتاق عمل بود.", "ornekOk": "Carrâh panc sâ'at dar otâq-e amal bud.", "ornekTr": "Cerrah beş saat ameliyathanedeydi.", "bicim": ["جراح", "جراحان"]},
 {"k": "خلط", "ok": "ḫelt", "t": "isim", "tr": "hılt (eski tıp)", "tanim": "در طب قدیم، هر یک از چهار مایع بدن: خون، بلغم، صفرا و سودا.", "tanimTr": "Eski tıpta bedenin dört sıvısından her biri: kan, balgam, safra, sevdâ.", "ornek": "به نظر اطبای قدیم، هر خلط طبیعتی داشت.", "ornekOk": "Be nazar-e atebbâ-ye qadim, har ḫelt tabi'ati dâşt.", "ornekTr": "Eski hekimlere göre her hıltın bir tabiatı vardı.", "bicim": ["خلط", "اخلاط"]},
 {"k": "بلغم", "ok": "balqam", "t": "isim", "tr": "balgam", "tanim": "در طب قدیم، خلطی سرد و تر؛ امروز مایع چسبناک ریه و گلو.", "tanimTr": "Eski tıpta soğuk ve nemli hılt; bugün akciğer ve boğazın yapışkan sıvısı.", "ornek": "سرما خورده و بلغم دارد.", "ornekOk": "Sarmâ ḫorde va balqam dârad.", "ornekTr": "Üşütmüş ve balgamı var."},
 {"k": "صفرا", "ok": "safrâ", "t": "isim", "tr": "safra", "tanim": "مایع زردی که کبد می~سازد؛ در طب قدیم، خلطی گرم و خشک.", "tanimTr": "Karaciğerin ürettiği sarı sıvı; eski tıpta sıcak ve kuru hılt.", "ornek": "کیسهٔ صفرا زیر کبد است.", "ornekOk": "Kise-ye safrâ zir-e kabed ast.", "ornekTr": "Safra kesesi karaciğerin altındadır."},
 {"k": "سودا", "ok": "sowdâ", "t": "isim", "tr": "sevdâ, kara safra", "tanim": "در طب قدیم، خلطی سرد و خشک که آن را سبب غم می~دانستند؛ همچنین عشق و خیال.", "tanimTr": "Eski tıpta hüzne yol açtığı sanılan soğuk ve kuru hılt; ayrıca aşk ve hayal.", "ornek": "سودای سفر به سرش افتاده است.", "ornekOk": "Sowdâ-ye safar be saraş oftâde ast.", "ornekTr": "Kafasına yolculuk sevdası düşmüş.", "bicim": ["سودا", "سودای"]},
 {"k": "رطوبت", "ok": "rotubat", "t": "isim", "tr": "nem, rutubet", "tanim": "مقدار آب در هوا یا در چیزی؛ در طب قدیم، تری.", "tanimTr": "Havadaki ya da bir şeydeki su miktarı; eski tıpta nemlilik.", "ornek": "رطوبت هوای شمال زیاد است.", "ornekOk": "Rotubat-e havâ-ye şomâl ziyâd ast.", "ornekTr": "Kuzeyin havasında nem çok."},
 {"k": "خشکی", "ok": "ḫoşki", "t": "isim", "tr": "kuruluk; kara (deniz karşıtı)", "tanim": "نبودن آب و تری؛ همچنین زمین در برابر دریا.", "tanimTr": "Su ve nemin olmaması; ayrıca denize karşı kara.", "ornek": "خشکی پوست در زمستان بیشتر است.", "ornekOk": "Ḫoşki-ye pust dar zemestân biştar ast.", "ornekTr": "Kışın cilt kuruluğu daha fazladır."},
 {"k": "مؤلف", "ok": "mo'allef", "t": "isim", "tr": "yazar, müellif", "tanim": "کسی که کتابی را نوشته یا گردآوری کرده است.", "tanimTr": "Bir kitabı yazan ya da derleyen kişi.", "ornek": "مؤلف این کتاب ناشناخته است.", "ornekOk": "Mo'allef-e in ketâb nâşenâḫte ast.", "ornekTr": "Bu kitabın yazarı bilinmiyor.", "bicim": ["مؤلف", "مؤلفان"]},
 {"k": "تصنیف", "ok": "tasnif", "t": "isim", "tr": "telif, eser yazma; beste", "tanim": "نوشتن کتاب؛ همچنین آهنگ و ترانه~ای که ساخته می~شود.", "tanimTr": "Kitap yazma; ayrıca bestelenen şarkı.", "ornek": "او در تصنیف کتاب دقت بسیار داشت.", "ornekOk": "U dar tasnif-e ketâb deqqat-e besyâr dâşt.", "ornekTr": "Kitap yazmada çok titizdi.", "bicim": ["تصنیف", "تصانیف"]},
 {"k": "مداوا", "ok": "modâvâ", "t": "isim", "tr": "tedavi, iyileştirme", "tanim": "درمان کردن بیمار با دارو یا روش~های دیگر.", "tanimTr": "Hastayı ilaçla ya da başka yollarla tedavi etme.", "ornek": "پزشک دهکده سال~ها مردم را مداوا کرد.", "ornekOk": "Pezeşk-e dehkade sâlhâ mardom râ modâvâ kard.", "ornekTr": "Köyün doktoru yıllarca insanları tedavi etti."},
 {"k": "سردرد", "ok": "sardard", "t": "isim", "tr": "baş ağrısı", "tanim": "درد در سر.", "tanimTr": "Baştaki ağrı.", "ornek": "از صبح سردرد دارم.", "ornekOk": "Az sobh sardard dâram.", "ornekTr": "Sabahtan beri başım ağrıyor.", "bicim": ["سردرد", "سردردت", "سردردش"]}],
"hikaye": {"baslik": "مزاج سرد", "baslikTr": "Soğuk Mizaç", "paragraflar": [
 ["امره چند روز پیش از امتحان، تا نیمه~شب درس خواند و صبح با سردرد بیدار شد. آن روز به خانهٔ سپیده دعوت بود. مادربزرگ سپیده، زنی مهربان و پرحرف، تا چهرهٔ رنگ~پریدهٔ امره را دید، گفت: «پسرم، مزاجت سرد شده! بلغم زیادی داری. باید خرما و عسل بخوری.» امره نمی~دانست بخندد یا تشکر کند. سپیده از آشپزخانه صدا زد: «مادربزرگ، امره دانشجوی ادبیات است، نه بیمار شما!»",
  "Emre sınavdan birkaç gün önce gece yarısına kadar ders çalıştı ve sabah baş ağrısıyla uyandı. O gün Sepîde'nin evine davetliydi. Sepîde'nin büyükannesi, sevecen ve konuşkan bir kadın, Emre'nin solgun yüzünü görür görmez «Oğlum, mizacın soğumuş! Balgamın fazla. Hurma ve bal yemelisin» dedi. Emre gülsün mü teşekkür mü etsin bilemedi. Sepîde mutfaktan seslendi: «Büyükanne, Emre edebiyat öğrencisi, senin hastan değil!»"],
 ["سپیده خندید و توضیح داد که این حرف~ها از طب قدیم آمده است. «اطبای قدیم می~گفتند بدن چهار خلط دارد: خون، بلغم، صفرا و سودا. اگر یکی زیاد شود، مزاج به هم می~خورد. در ایران هنوز غذاها را گرم و سرد می~دانند.» مادربزرگ گفت: «این حرف ابن سیناست، نه حرف من!» امره کنجکاو شد: آیا واقعاً این~طور است؟ و اگر نه، چرا این حرف~ها هزار سال در زبان مردم مانده است؟",
  "Sepîde güldü ve bu sözlerin eski tıptan geldiğini açıkladı. «Eski hekimler bedenin dört hıltı olduğunu söylerdi: kan, balgam, safra ve sevdâ. Biri artarsa mizaç bozulur. İran'da yiyecekler hâlâ sıcak ve soğuk diye ayrılır.» Büyükanne «Bu İbn Sînâ'nın sözü, benim değil!» dedi. Emre merak etti: Gerçekten öyle miydi? Değilse bu sözler neden bin yıl halkın dilinde kalmıştı?"],
 ["آن شب امره دانشنامه~ای را باز کرد و دربارهٔ ابن سینا خواند. دید که او در سال ۳۷۰ قمری به دنیا آمده و در جوانی در بخارا پزشک امیر سامانی شده است. زندگی~اش پر از سفر بود؛ مدتی وزیر شد و مدتی در زندان ماند، ولی همیشه می~نوشت. مؤلف ده~ها کتاب بود و تصنیف را حتی در سفر هم رها نمی~کرد. امره با خودش گفت: «من با یک شب بیداری سردرد می~گیرم!»",
  "O gece Emre bir ansiklopedi açtı ve İbn Sînâ'yı okudu. Onun hicrî 370'te doğduğunu ve gençliğinde Buhara'da Sâmânî emîrinin hekimi olduğunu gördü. Hayatı yolculuklarla doluydu; bir süre vezir oldu, bir süre hapiste kaldı, ama hep yazdı. Onlarca kitabın yazarıydı ve yolculukta bile yazmayı bırakmazdı. Emre kendi kendine «Ben bir gece uykusuzlukla baş ağrısı çekiyorum!» dedi."],
 ["هفتهٔ بعد، کلاس استاد کریمی سفری به همدان داشت. آرامگاه ابن سینا بنایی با برجی بلند بود و دورش باغی پر از گیاه و گل. امره سر آرامگاه فاتحه خواند. کنار در، مرد جوانی ایستاده بود که خودش را دکتر آرش معرفی کرد: «من پزشکم. هر سال اول شهریور، روز پزشک، این~جا می~آیم. این روز را در ایران به یاد او نام~گذاری کرده~اند.»",
  "Ertesi hafta Kerimî Hoca'nın sınıfı Hemedan'a gitti. İbn Sînâ'nın türbesi yüksek bir kulesi olan bir yapıydı ve etrafında bitki ve çiçek dolu bir bahçe vardı. Emre türbenin başında Fatiha okudu. Kapının yanında duran genç bir adam kendini Dr. Âraş olarak tanıttı: «Ben doktorum. Her yıl 1 Şehrîver'de, Hekim Günü'nde buraya gelirim. Bu gün İran'da onun anısına adlandırılmıştır.»"],
 ["امره داستان مادربزرگ را تعریف کرد. دکتر آرش خندید: «مادربزرگ~ها نگهبانان زبان قدیم~اند! نظریهٔ اخلاط را ابن سینا از جالینوس گرفته بود. امروز پزشکی بر آزمایش و زیست~شناسی تکیه دارد و دیگر کسی بیماری را با زیادی صفرا یا سودا توضیح نمی~دهد. ولی ارزش ابن سینا در روشش است: مشاهدهٔ دقیق بیمار، دسته~بندی امراض و نوشتن روشن.»",
  "Emre büyükannenin hikâyesini anlattı. Dr. Âraş güldü: «Büyükanneler eski dilin bekçileridir! Hılt teorisini İbn Sînâ Câlînûs'tan almıştı. Bugün tıp deneye ve biyolojiye dayanıyor; artık kimse hastalığı safra ya da sevdâ fazlalığıyla açıklamıyor. Ama İbn Sînâ'nın değeri yöntemindedir: hastayı dikkatle gözlemlemek, hastalıkları sınıflandırmak ve açık yazmak.»"],
 ["دکتر آرش ادامه داد: «کتاب «قانون» او در قرن دوازدهم به لاتین ترجمه شد و تا اواخر قرن هفدهم در دانشگاه~های اروپا خوانده می~شد. فکر کن: جراحان و پزشکان اروپایی قرن~ها اعضای بدن و درمان امراض را از کتاب مردی یاد می~گرفتند که این~جا آرمیده است.» امره پرسید: «شما هنوز «قانون» را می~خوانید؟» «برای مداوا نه؛ برای اینکه یاد بگیرم چطور فکر کنم، بله.»",
  "Dr. Âraş devam etti: «Onun «Kânûn» kitabı 12. yüzyılda Latinceye çevrildi ve 17. yüzyılın sonlarına kadar Avrupa üniversitelerinde okundu. Düşün: Avrupalı cerrahlar ve hekimler yüzyıllarca bedenin organlarını ve hastalıkların tedavisini burada yatan bir adamın kitabından öğrendi.» Emre sordu: «Siz hâlâ «Kânûn»u okuyor musunuz?» «Tedavi için hayır; nasıl düşüneceğimi öğrenmek için evet.»"],
 ["در راه برگشت، امره در اتوبوس به حرف~های دکتر فکر کرد. علم، مثل رودخانه است: آبش عوض می~شود، ولی راهش می~ماند. نظریهٔ مزاج و رطوبت و خشکی کنار رفته بود، اما سؤال کردن، مشاهده کردن و نوشتن، هنوز همان راه بود. سپیده که کنارش نشسته بود پرسید: «خب، به مادربزرگ چه می~گویی؟» امره گفت: «می~گویم ابن سینا سلام رساند!»",
  "Dönüş yolunda Emre otobüste doktorun sözlerini düşündü. Bilim bir nehir gibidir: Suyu değişir ama yatağı kalır. Mizaç, nem ve kuruluk teorisi terk edilmişti, ama soru sormak, gözlemlemek ve yazmak hâlâ aynı yoldu. Yanında oturan Sepîde sordu: «Peki büyükanneme ne diyeceksin?» Emre «İbn Sînâ selam gönderdi diyeceğim!» dedi."],
 ["چند روز بعد، امره با یک جعبه شیرینی از همدان به خانهٔ سپیده رفت. مادربزرگ پرسید: «سردردت خوب شد؟» امره گفت: «بله، با خواب و کمی خرما! ولی دکتر آرش گفت اگر سردرد ادامه پیدا کند، باید پیش پزشک بروم.» مادربزرگ سر تکان داد: «پزشک~های امروز هم حرف~های خوب می~زنند.» بعد آهسته اضافه کرد: «ولی خرما ضرری ندارد!» و همه خندیدند. امره فهمید سلامت فقط کار دارو نیست؛ محبت هم بخشی از درمان است.",
  "Birkaç gün sonra Emre Hemedan'dan aldığı bir kutu tatlıyla Sepîde'nin evine gitti. Büyükanne «Baş ağrın geçti mi?» diye sordu. Emre «Evet, uyku ve biraz hurmayla! Ama Dr. Âraş baş ağrısı devam ederse doktora gitmem gerektiğini söyledi» dedi. Büyükanne başını salladı: «Bugünün doktorları da güzel sözler söylüyor.» Sonra alçak sesle ekledi: «Ama hurmanın zararı yok!» Herkes güldü. Emre sağlığın yalnızca ilaç işi olmadığını, sevginin de tedavinin bir parçası olduğunu anladı."]],
 "sorular": [
  {"s": "امره چرا سردرد داشت؟", "tr": "Emre'nin başı neden ağrıyordu?", "c": ["تا نیمه~شب درس خوانده بود", "غذای سرد خورده بود", "در همدان سرما خورده بود"], "d": 0},
  {"s": "مادربزرگ سپیده چه گفت؟", "tr": "Sepîde'nin büyükannesi ne dedi?", "c": ["مزاجت سرد شده و باید خرما و عسل بخوری", "باید فوراً به بیمارستان بروی", "باید ماست بخوری"], "d": 0},
  {"s": "ابن سینا در بخارا چه شغلی داشت؟", "tr": "İbn Sînâ Buhara'da ne iş yapıyordu?", "c": ["پزشک امیر سامانی", "معلم مدرسه", "تاجر"], "d": 0},
  {"s": "دکتر آرش چرا اول شهریور به همدان می~آید؟", "tr": "Dr. Âraş neden 1 Şehrîver'de Hemedan'a gelir?", "c": ["چون روز پزشک است", "چون تولد خودش است", "چون امتحان دارد"], "d": 0},
  {"s": "به گفتهٔ دکتر آرش، ارزش ابن سینا امروز در چیست؟", "tr": "Dr. Âraş'a göre İbn Sînâ'nın bugünkü değeri nedir?", "c": ["روش او: مشاهده، دسته~بندی و نوشتن روشن", "نظریهٔ اخلاط", "داروهای گیاهی~اش"], "d": 0},
  {"s": "امره علم را به چه تشبیه کرد؟", "tr": "Emre bilimi neye benzetti?", "c": ["رودخانه", "کوه", "کتابخانه"], "d": 0},
  {"s": "امره در پایان چه فهمید؟", "tr": "Emre sonunda ne anladı?", "c": ["محبت هم بخشی از درمان است", "خرما همهٔ بیماری~ها را درمان می~کند", "پزشکی امروز بی~ارزش است"], "d": 0}],
 "ozet": {"tr": "Büyükannenin «mizacın soğumuş» sözü Emre'yi İbn Sînâ'ya götürdü; Hemedan'da genç bir doktor ona hılt teorisinin terk edildiğini ama İbn Sînâ'nın gözleme dayalı yönteminin hâlâ değerli olduğunu anlattı.", "parca": ["حرف مادربزرگ دربارهٔ مزاج", "امره را به ابن سینا رساند؛", "در همدان پزشکی جوان گفت", "نظریهٔ اخلاط کنار رفته", "اما روش مشاهدهٔ او هنوز ارزش دارد."], "sahte": ["نظریهٔ اخلاط امروز درست است", "در بخارا"]}}
}

if __name__ == "__main__":
    yaz(U)
