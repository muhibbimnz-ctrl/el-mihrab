# B2 Ünite 12 — Safevîler ve İsfahan (uzun izafe zincirleri · sıfat zincirleri · zincirde sıra: isim + sıfatlar + sahip · baş ismi bulma)
# Kaynak kontrolü: Safevîler 1501'de I. İsmail'in Tebriz'i almasıyla kuruldu; On İki İmam Şiîliği resmî mezhep (Britannica «Safavid dynasty»);
#   Çaldıran Ağustos 1514, Yavuz Sultan Selim'in zaferi (Britannica); başkentler Tebriz (1501–1555), Kazvin (1555–1598), İsfahan (1598);
#   I. Şah Abbas 1587–1629. Şeyh Lütfullah Camii 1603–1619, mimar Muhammed Rıza İsfahânî, minaresiz (saray camii), adını Lübnan (Cebel Âmil) kökenli
#   Şeyh Lütfullah'tan alır; Şah (İmam) Camii 1611'de başladı, kubbe 1629'da bitti (Wikipedia, Lonely Planet, Babaie 2008 kronolojisi).
#   Yeni Culfa: Ermeniler 1604–1605'te zorla göç ettirildi, mahalle 1606 fermanıyla kuruldu; Vank Katedrali (Wikipedia, Iranica «Julfa»). İsfahan 1722'de Afganlara düştü.
#   a2-24'te işlenen bilgiler (1598, Si-o-se Pol, Nakş-ı Cihan UNESCO 1979, Çehel Sütun) tekrarlanmadı, yalnız anıldı.
# Çalıştır: python3 tools/farsca/b2_12.py  →  data/farsca-ders/b2-12.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "b2-12",
"giris": {"baslik": "Zincir Gibi İzafeler", "cumleler": [
 ["گنبد فیروزه~ای مسجد شیخ لطف~الله شاهکار معماری صفوی است.", "Gonbad-e firuzeyi-ye masced-e Şeyḫ Lotfollâh şâhkâr-e me'mâri-ye Safavi ast.", "Şeyh Lütfullah Camii'nin firuze kubbesi Safevî mimarisinin şaheseridir."],
 ["این جمله یک زنجیرهٔ بلند از اضافه~ها دارد.", "In comle yek zancire-ye boland az ezâfehâ dârad.", "Bu cümlede uzun bir izafe zinciri var."],
 ["اسم اصلی جمله «گنبد» است؛ بقیه آن را توصیف می~کنند.", "Esm-e asli-ye comle «gonbad» ast; baqiye ân râ towsif mikonand.", "Cümlenin baş ismi «kubbe»; geri kalanı onu niteliyor."],
 ["در فارسی اول اسم می~آید، بعد صفت~ها، بعد صاحب آن.", "Dar fârsi avval esm miâyad, ba'd sefathâ, ba'd sâheb-e ân.", "Farsçada önce isim gelir, sonra sıfatlar, sonra sahibi."],
 ["ترکی برعکس است: صاحب و صفت~ها پیش از اسم می~آیند.", "Torki bar'aks ast: sâheb va sefathâ piş az esm miâyand.", "Türkçe tersidir: sahip ve sıfatlar isimden önce gelir."],
 ["پس جملهٔ فارسی را باید از چپ... نه، از راست به چپ، ولی برعکس ترکی خواند!", "Pas comle-ye fârsi râ bâyad az çap... na, az râst be çap, vali bar'aks-e torki ḫând!", "O hâlde Farsça cümleyi soldan... yok, sağdan sola ama Türkçenin tersine okumak lazım!"]]},
"gramer": {
 "baslik": "Uzun İzafe ve Sıfat Zincirleri",
 "aciklama": "Resmî ve tarihî metinlerde bir isme art arda sıfatlar ve tamlayanlar eklenir. Her halkayı <b>izafe kesresi</b> (<span class='fa'>ـِ</span>; ünlüden sonra <span class='fa'>ـی</span> / <span class='fa'>ـهٔ</span>) bağlar.<br><br><b>1. Temel sıra:</b> <b>baş isim → sıfat(lar) → sahip/tamlayan</b>.<br><span class='fa'>کتابِ قدیمیِ پدرم</span> = babamın eski kitabı (<i>kitap – eski – babam</i>). <span class='fa'>کتابِ پدرمِ قدیمی</span> derseniz «eski babamın kitabı» olur!<br><br><b>2. Birden çok sıfat:</b> Hepsi izafeyle bağlanır, en önemli/kalıcı nitelik isme en yakın durur: <span class='fa'>گنبدِ بزرگِ فیروزه~ای</span> (büyük firuze kubbe). Sıfatlar arasına <span class='fa'>و</span> da girebilir: <span class='fa'>مسجدی بزرگ و زیبا</span>.<br><br><b>3. Tamlayan zinciri:</b> Sahip de kendi sahibini alabilir: <span class='fa'>سردرِ مسجدِ میدانِ نقش جهان</span> = Nakş-ı Cihan Meydanı'ndaki caminin taç kapısı. Türkçeye çevirirken <b>sondan başa</b> doğru gidin.<br><br><b>4. Zincirin dışında kalanlar:</b> Üstünlük sıfatı (<span class='fa'>بزرگ~ترین مسجد</span>), işaret sıfatı (<span class='fa'>این</span>، <span class='fa'>آن</span>), sayılar ve <span class='fa'>هر</span>، <span class='fa'>چند</span> ismin <b>önüne</b> gelir ve izafe almaz: <span class='fa'>این سه مسجدِ زیبای صفوی</span>.<br><br><b>5. Belirsizlik ـی:</b> Zincirin sonuna gelir: <span class='fa'>کاخِ کوچکِ زیبایی</span> (güzel küçük bir saray). <span class='fa'>کاخی زیبا</span> da olur.<br><br><b>6. Okuma taktiği:</b> (1) İlk ismi bulun, (2) fiile kadar her halkayı «‑in / ‑li / ‑ki» diye çözün, (3) zincir çok uzunsa yazarlar <span class='fa'>که</span>'li ilgi cümlesine geçer: <span class='fa'>گنبدی که در دورهٔ صفوی ساخته شد</span>.",
 "tablolar": [
  {"baslik": "Zincir adım adım", "satirlar": [
   ["Farsça", "Halka", "Türkçe"],
   ["گنبد", "baş isim", "kubbe"],
   ["گنبدِ فیروزه~ای", "+ sıfat", "firuze kubbe"],
   ["گنبدِ فیروزه~ایِ مسجد", "+ sahip", "caminin firuze kubbesi"],
   ["گنبدِ فیروزه~ایِ مسجدِ شیخ لطف~الله", "+ ad", "Şeyh Lütfullah Camii'nin firuze kubbesi"],
   ["این گنبدِ فیروزه~ایِ مسجدِ شیخ لطف~الله", "+ işaret (önde)", "Şeyh Lütfullah Camii'nin bu firuze kubbesi"]],
   "renk": ["o", "", ""]},
  {"baslik": "Doğru – yanlış sıra", "satirlar": [
   ["Doğru", "Yanlış", "Türkçe"],
   ["خانهٔ بزرگِ عمویم", "خانهٔ عمویمِ بزرگ", "amcamın büyük evi"],
   ["بزرگ~ترین میدانِ شهر", "میدانِ بزرگ~ترینِ شهر", "şehrin en büyük meydanı"],
   ["این دو کاخِ قدیمی", "کاخِ این دو قدیمی", "bu iki eski saray"],
   ["قالیِ ابریشمیِ کاشان", "قالیِ کاشانِ ابریشمی", "Kâşan'ın ipek halısı"]],
   "renk": ["o", "", ""]}],
 "kartBaslik": "Zincirler (dokun, dinle)",
 "kartlar": [
  ["گنبد فیروزه~ای", "firuze kubbe", "گنبد فیروزه~ای"],
  ["کاشی~کاری لاجوردی", "lacivert çini işi", "کاشی~کاری لاجوردی"],
  ["سردر مسجد شاه", "Şah Camii'nin taç kapısı", "سردر مسجد شاه"],
  ["پایتخت صفویان", "Safevîlerin başkenti", "پایتخت صفویان"],
  ["بازرگانان ارمنی جلفا", "Culfa'nın Ermeni tüccarları", "بازرگانان ارمنی جلفا"],
  ["قالی ابریشمی", "ipek halı", "قالی ابریشمی"],
  ["بزرگ~ترین میدان", "en büyük meydan", "بزرگ~ترین میدان"]],
 "notlar": [
  "<b>Türkçeyle ayna:</b> Türkçe zinciri sağdan sola kurar (<i>Şeyh Lütfullah Camii'nin firuze kubbesi</i>), Farsça soldan sağa okunan sırada başı öne alır (<span class='fa'>گنبدِ فیروزه~ایِ مسجدِ شیخ لطف~الله</span>). Osmanlıca tamlamalar (<i>Kubbe-i fîrûze-i Câmi-i…</i>) bu Farsça düzeni taşır.",
  "<b>Yazım:</b> <span class='fa'>ه</span> ile biten kelimeden sonra izafe <span class='fa'>ـهٔ</span> (<span class='fa'>خانهٔ</span>), <span class='fa'>ا / و</span>'dan sonra <span class='fa'>ـی</span> (<span class='fa'>کاشی~کاریِ</span>، <span class='fa'>دانشجوی</span>) yazılır. Kesre genelde yazılmaz; okurken siz eklersiniz.",
  "<b>«Isfahan nısf-ı cihan»:</b> <span class='fa'>اصفهان نصف جهان</span> (İsfahan dünyanın yarısıdır) sözü Safevî döneminin ihtişamını anlatan meşhur bir deyiştir."],
 "ornekler": [
  ["سردر بلند مسجد شاه رو به میدان نقش جهان است.", "Sardar-e boland-e masced-e Şâh ru be meydân-e Naqş-e Cahân ast.", "Şah Camii'nin yüksek taç kapısı Nakş-ı Cihan Meydanı'na bakar."],
  ["کاشی~کاری لاجوردی گنبد در آفتاب می~درخشد.", "Kâşikâri-ye lâcvardi-ye gonbad dar âftâb mideraḫşad.", "Kubbenin lacivert çini işi güneşte parlıyor."],
  ["این سه کاخ زیبای صفوی هنوز سالم~اند.", "In se kâḫ-e zibâ-ye Safavi hanuz sâlem-and.", "Bu üç güzel Safevî sarayı hâlâ sağlam."],
  ["بزرگ~ترین بازار سرپوشیدهٔ شهر از کنار میدان شروع می~شود.", "Bozorgtarin bâzâr-e sarpuşide-ye şahr az kenâr-e meydân şoru' mişavad.", "Şehrin en büyük kapalı çarşısı meydanın kenarından başlar."],
  ["بازرگانان ارمنی جلفا ابریشم ایران را به اروپا می~بردند.", "Bâzargânân-e Armani-ye Colfâ abrişam-e Irân râ be Orupâ mibordand.", "Culfa'nın Ermeni tüccarları İran ipeğini Avrupa'ya götürürdü."],
  ["کتاب قطور تاریخ صفویه مال استاد من است.", "Ketâb-e qatur-e târiḫ-e Safaviye mâl-e ostâd-e man ast.", "Kalın Safevî tarihi kitabı hocamındır."],
  ["نقش و نگار سقف دالان ورودی بی~نظیر است.", "Naqş o negâr-e saqf-e dâlân-e vorudi binazir ast.", "Giriş koridorunun tavanındaki nakışlar eşsiz."],
  ["قالی ابریشمی کوچکی از کاشان خریدیم.", "Qâli-ye abrişami-ye kuçeki az Kâşân ḫaridim.", "Kâşan'dan küçük bir ipek halı aldık."],
  ["دورهٔ سلطنت شاه عباس یکم از ۱۵۸۷ تا ۱۶۲۹ بود.", "Dowre-ye saltanat-e Şâh Abbâs-e yekom az 1587 tâ 1629 bud.", "I. Şah Abbas'ın saltanat dönemi 1587'den 1629'a kadardı."],
  ["قوس~های بلند ایوان~های این مسجد چشم را خیره می~کند.", "Qowshâ-ye boland-e eyvânhâ-ye in masced çeşm râ ḫire mikonad.", "Bu caminin eyvanlarının yüksek kemerleri gözü kamaştırıyor."]]},
"bosluk": [
 {"s": "کتاب ___ پدرم روی میز است.", "c": ["قدیمیِ", "پدرمِ", "این"], "d": 0, "tr": "Babamın eski kitabı masada. (kitap – eski – babam)"},
 {"s": "___ مسجد شهر، مسجد شاه است.", "c": ["بزرگ~ترین", "بزرگ~ترینِ", "مسجدِ بزرگ~ترین"], "d": 0, "tr": "Şehrin en büyük camisi Şah Camii'dir."},
 {"s": "گنبد ___ مسجد شیخ لطف~الله رنگ کرم دارد.", "c": ["زیبای", "زیبا", "زیبایی"], "d": 0, "tr": "Şeyh Lütfullah Camii'nin güzel kubbesi krem rengindedir."},
 {"s": "خانهٔ ___ ما در جلفاست.", "c": ["دوستِ ارمنیِ", "ارمنیِ دوستِ", "دوست ارمنی را"], "d": 0, "tr": "Ermeni arkadaşımızın evi Culfa'da."},
 {"s": "صفویان در سال ۱۵۰۱ در ___ به قدرت رسیدند.", "c": ["تبریز", "اصفهان", "قزوین"], "d": 0, "tr": "Safevîler 1501'de Tebriz'de iktidara geldi."},
 {"s": "در سال ۱۷۲۲ افغان~ها اصفهان را ___ کردند و شهر سقوط کرد.", "c": ["محاصره", "آراسته", "رونق"], "d": 0, "tr": "1722'de Afganlar İsfahan'ı kuşattı ve şehir düştü."},
 {"s": "شاه عباس ___ ایرانی را به اروپا می~فروخت.", "c": ["ابریشم", "کلیسا", "قوس"], "d": 0, "tr": "Şah Abbas İran ipeğini Avrupa'ya satardı."},
 {"s": "مسجد شیخ لطف~الله مناره ندارد، چون مسجد ___ بود.", "c": ["خصوصی دربار", "عمومی شهر", "ارمنی~ها"], "d": 0, "tr": "Şeyh Lütfullah Camii'nin minaresi yok, çünkü sarayın özel camisiydi."}],
"secim": [
 {"c": ["کتاب قدیمی پدرم", "کتاب پدرم قدیمی"], "d": 0, "neden": "Sıra: isim → sıfat → sahip"},
 {"c": ["بزرگ~ترین میدان شهر", "میدان بزرگ~ترین شهر"], "d": 0, "neden": "Üstünlük sıfatı ismin önüne gelir."},
 {"c": ["این دو کاخ زیبا", "کاخ زیبای این دو"], "d": 0, "neden": "İşaret ve sayı önde, izafesiz"},
 {"c": ["خانهٔ بزرگ", "خانه بزرگِ (izafe ه'ye yazılmadan)"], "d": 0, "neden": "ه'den sonra izafe ـهٔ"},
 {"c": ["کاشی~کاری زیبای گنبد", "کاشی~کاری گنبد زیبای"], "d": 0, "neden": "Sıfat başa yakın, sahip sonda"},
 {"c": ["مسجدی بزرگ و زیبا", "مسجدی بزرگ زیبا و"], "d": 0, "neden": "Sıfatlar و ile de bağlanabilir."},
 {"c": ["قالی ابریشمی کوچکی", "قالیی ابریشمی کوچک"], "d": 0, "neden": "Belirsizlik ـی zincirin sonuna gelir."},
 {"c": ["گنبدی که در دورهٔ صفوی ساخته شد", "گنبد دورهٔ صفوی که ساخته شد ساخته"], "d": 0, "neden": "Zincir çok uzarsa که'li cümle"}],
"diyaloglar": [
 {"baslik": "Meydanda Çeviri (Emre ve Rehber Golnâr Hanım)", "durum": "Emre, İsfahan'a gelen Türk bir tur grubuna gönüllü çevirmenlik yapıyor. Rehber Golnâr Hâşimî Nakş-ı Cihan Meydanı'nda anlatıyor.",
  "kisiler": {"Emre": 1, "Golnâr Hanım": 2}, "satirlar": [
  ["Golnâr Hanım", "روبه~روی ما سردر بلند و کاشی~کاری~شدهٔ مسجد شاه است.", "Ruberu-ye mâ sardar-e boland va kâşikârişode-ye masced-e Şâh ast.", "Karşımızda Şah Camii'nin yüksek ve çinili taç kapısı var."],
  ["Emre", "ببخشید، یک لحظه. اسم اصلی «سردر» است، درست؟ پس: «Şah Camii'nin yüksek ve çinili taç kapısı».", "Bebaḫşid, yek lahze. Esm-e asli «sardar» ast, dorost? Pas: «Şah Camii'nin yüksek ve çinili taç kapısı».", "Pardon, bir saniye. Baş isim «sardar», değil mi? O zaman: «Şah Camii'nin yüksek ve çinili taç kapısı»."],
  ["Golnâr Hanım", "آفرین! همیشه اول اسم اصلی را پیدا کن. ساخت این مسجد در سال ۱۶۱۱ شروع شد.", "Âfarin! Hamiše avval esm-e asli râ peydâ kon. Sâḫt-e in masced dar sâl-e 1611 şoru' şod.", "Aferin! Her zaman önce baş ismi bul. Bu caminin yapımı 1611'de başladı."],
  ["Emre", "و کی تمام شد؟", "Va key tamâm şod?", "Peki ne zaman bitti?"],
  ["Golnâr Hanım", "گنبدش در ۱۶۲۹ تمام شد؛ همان سال که شاه عباس از دنیا رفت.", "Gonbadaş dar 1629 tamâm şod; hamân sâl ke Şâh Abbâs az donyâ raft.", "Kubbesi 1629'da bitti; Şah Abbas'ın vefat ettiği yıl."],
  ["Emre", "پس شاه عباس گنبد کامل را ندید؟", "Pas Şâh Abbâs gonbad-e kâmel râ nadid?", "Yani Şah Abbas kubbeyi tamamlanmış görmedi mi?"],
  ["Golnâr Hanım", "شاید فقط چند ماه. حالا به سمت شرق میدان نگاه کنید: آن گنبد کرم~رنگ، گنبد مسجد شیخ لطف~الله است.", "Şâyad faqat çand mâh. Hâlâ be samt-e şarq-e meydân negâh konid: ân gonbad-e kermrang, gonbad-e masced-e Şeyḫ Lotfollâh ast.", "Belki yalnızca birkaç ay. Şimdi meydanın doğusuna bakın: o krem rengi kubbe Şeyh Lütfullah Camii'nin kubbesi."],
  ["Emre", "چرا مناره ندارد؟", "Çerâ menâre nadârad?", "Neden minaresi yok?"],
  ["Golnâr Hanım", "چون مسجد خصوصی دربار بود و برای اذان عمومی ساخته نشده بود. اسمش را از شیخ لطف~الله، عالمی از جبل عامل در لبنان، گرفته~اند.", "Çon masced-e ḫosusi-ye darbâr bud va barâ-ye azân-e omumi sâḫte naşode bud. Esmaş râ az Şeyḫ Lotfollâh, âlemi az Cabal Âmel dar Lobnân, gerefte-and.", "Çünkü sarayın özel camisiydi, halka ezan için yapılmamıştı. Adını Lübnan'daki Cebel Âmil'den bir âlim olan Şeyh Lütfullah'tan almış."],
  ["Emre", "و آن کاخ روبه~رویش؟", "Va ân kâḫ-e ruberuyaş?", "Ya karşısındaki saray?"],
  ["Golnâr Hanım", "عالی~قاپو. شاه از ایوان بلند آن، مسابقه~های چوگان میدان را تماشا می~کرد.", "Âli Qâpu. Şâh az eyvân-e boland-e ân, mosâbeqehâ-ye çowgân-e meydân râ tamâşâ mikard.", "Âlî Kapu. Şah onun yüksek eyvanından meydandaki çevgen maçlarını izlerdi."],
  ["Emre", "«عالی~قاپو»؟ «قاپو» که ترکی است: «kapı»!", "«Âli Qâpu»? «Qâpu» ke torki ast: «kapı»!", "«Âlî Kapu» mu? «Kapu» Türkçe ki: «kapı»!"],
  ["Golnâr Hanım", "بله! دربار صفوی ترکی هم حرف می~زد. به گروهتان بگو.", "Bale! Darbâr-e Safavi torki ham harf mizad. Be goruhetân begu.", "Evet! Safevî sarayında Türkçe de konuşulurdu. Grubuna söyle."],
  ["Emre", "حتماً. این خبر را خیلی دوست خواهند داشت.", "Hatman. In ḫabar râ ḫeyli dust ḫâhand dâşt.", "Mutlaka. Bu bilgiyi çok sevecekler."]]},
 {"baslik": "Culfa'da Bir Dükkân (Emre ve Aram Bey)", "durum": "Öğleden sonra grup Ermeni mahallesi Yeni Culfa'yı geziyor. Emre eski bir halı dükkânında Aram Bey'le konuşuyor.",
  "kisiler": {"Emre": 1, "Aram Bey": 3}, "satirlar": [
  ["Aram Bey", "خوش آمدید. این قالی ابریشمی کوچک را ببینید؛ کار دست مادربزرگ من است.", "Ḫoş âmadid. In qâli-ye abrişami-ye kuçek râ bebinid; kâr-e dast-e mâdarbozorg-e man ast.", "Hoş geldiniz. Şu küçük ipek halıya bakın; büyükannemin el işi."],
  ["Emre", "چه نقش و نگار ظریفی! خانوادهٔ شما از کی در اصفهان~اند؟", "Çe naqş o negâr-e zarifi! Ḫânevâde-ye şomâ az key dar Esfahân-and?", "Ne ince nakışlar! Aileniz ne zamandan beri İsfahan'da?"],
  ["Aram Bey", "از زمان شاه عباس، چهارصد سال پیش. نیاکانم را از جلفای کنار رود ارس به این~جا کوچاندند.", "Az zamân-e Şâh Abbâs, çahârsad sâl piş. Niyâkânam râ az Colfâ-ye kenâr-e rud-e Aras be incâ kucândand.", "Şah Abbas zamanından, dört yüz yıl önce. Atalarımı Aras nehri kıyısındaki Culfa'dan buraya göç ettirdiler."],
  ["Emre", "خودشان خواستند بیایند؟", "Ḫodeşân ḫâstand biyâyand?", "Kendileri mi gelmek istedi?"],
  ["Aram Bey", "نه، کوچ اجباری بود؛ در جنگ با عثمانی. خیلی~ها در راه مردند. این را نباید فراموش کرد.", "Na, kuç-e ecbâri bud; dar cang bâ Osmâni. Ḫeylihâ dar râh mordand. In râ nabâyad farâmuş kard.", "Hayır, zorunlu bir göçtü; Osmanlı ile savaş sırasında. Birçoğu yolda öldü. Bunu unutmamak gerek."],
  ["Emre", "متأسفم. بعد این~جا چطور بود؟", "Mote'assefam. Ba'd incâ çetowr bud?", "Üzgünüm. Sonra burada nasıldı?"],
  ["Aram Bey", "شاه به بازرگانان ارمنی امکانات داد. آنها ابریشم ایران را تا ونیز و آمستردام می~بردند و جلفا رونق گرفت.", "Şâh be bâzargânân-e Armani emkânât dâd. Ânhâ abrişam-e Irân râ tâ Veniz va Âmsterdâm mibordand va Colfâ rownaq gereft.", "Şah Ermeni tüccarlara imkânlar tanıdı. İran ipeğini Venedik'e, Amsterdam'a kadar götürürlerdi ve Culfa gelişti."],
  ["Emre", "کلیسای وانک هم مال همان دوره است؟", "Kelisâ-ye Vânk ham mâl-e hamân dowre ast?", "Vank Kilisesi de o döneme mi ait?"],
  ["Aram Bey", "بله، ساختش در ۱۶۰۶ شروع شد. دیوارنگاره~های داخلش را حتماً ببینید.", "Bale, sâḫtaş dar 1606 şoru' şod. Divârnegârehâ-ye dâḫelaş râ hatman bebinid.", "Evet, yapımı 1606'da başladı. İçindeki duvar resimlerini mutlaka görün."],
  ["Emre", "مسلمانان و ارمنی~ها این~جا چطور با هم زندگی می~کنند؟", "Mosalmânân va Armanihâ incâ çetowr bâ ham zendegi mikonand?", "Müslümanlarla Ermeniler burada nasıl birlikte yaşıyor?"],
  ["Aram Bey", "با مدارا. همسایهٔ مسلمان ما هر سال عید پاک برایمان شیرینی می~آورد و ما در ماه رمضان افطاری می~فرستیم.", "Bâ modârâ. Hamsâye-ye mosalmân-e mâ har sâl eyd-e Pâk barâyemân şirini miâvarad va mâ dar mâh-e Ramazân eftâri miferestim.", "Hoşgörüyle. Müslüman komşumuz her yıl Paskalya'da bize tatlı getirir, biz de Ramazan'da iftarlık göndeririz."],
  ["Emre", "چه زیبا. پس این قالی را برای مادرم می~خرم؛ یادگار جلفا.", "Çe zibâ. Pas in qâli râ barâ-ye mâdaram mibaram; yâdegâr-e Colfâ.", "Ne güzel. O zaman bu halıyı annem için alıyorum; Culfa hatırası."],
  ["Aram Bey", "انتخاب خوبی است. قابل شما را ندارد.", "Enteḫâb-e ḫubi ast. Qâbel-e şomâ râ nadârad.", "İyi bir seçim. Sizin için değersiz (taarof)."],
  ["Emre", "خواهش می~کنم، قیمتش را بفرمایید!", "Ḫâheş mikonam, qeymataş râ befarmâyid!", "Rica ederim, fiyatını söyleyin lütfen!"]]}],
"esle": [
 ["صفویان کی به قدرت رسیدند؟", "در سال ۱۵۰۱"],
 ["شاه عباس یکم تا کی سلطنت کرد؟", "تا سال ۱۶۲۹"],
 ["چرا مسجد شیخ لطف~الله مناره ندارد؟", "چون مسجد خصوصی دربار بود."],
 ["محلهٔ ارمنی~های اصفهان", "جلفا"],
 ["«کتاب قدیمی پدرم» یعنی …", "babamın eski kitabı"],
 ["اصفهان در سال ۱۷۲۲ به دست چه کسانی افتاد؟", "افغان~ها"]],
"okuma": {"baslik": "صفویان: از تبریز تا اصفهان", "baslikTr": "Safevîler: Tebriz'den İsfahan'a", "paragraflar": [
 ["دودمان صفوی در سال ۱۵۰۱ میلادی به قدرت رسید؛ زمانی که شاه اسماعیل یکم تبریز را گرفت و خود را شاه خواند. صفویان مذهب شیعهٔ دوازده~امامی را مذهب رسمی کشور کردند و این تصمیم چهرهٔ دینی ایران را تا امروز شکل داد. در سال ۱۵۱۴، سپاه سلطان سلیم یکم عثمانی در نبرد چالدران صفویان را شکست داد و جنگ~های دو کشور سال~ها ادامه یافت. پایتخت صفویان نخست تبریز بود، سپس قزوین و سرانجام اصفهان.",
  "Safevî hanedanı 1501'de, I. Şah İsmail'in Tebriz'i alıp kendini şah ilan ettiği zaman iktidara geldi. Safevîler On İki İmam Şiîliğini ülkenin resmî mezhebi yaptı ve bu karar İran'ın dinî çehresini bugüne kadar şekillendirdi. 1514'te Osmanlı Sultanı I. Selim'in ordusu Çaldıran Savaşı'nda Safevîleri yendi ve iki devletin savaşları yıllarca sürdü. Safevîlerin başkenti önce Tebriz, sonra Kazvin ve nihayet İsfahan oldu."],
 ["دوران طلایی صفویان به دورهٔ سلطنت شاه عباس یکم (۱۵۸۷ تا ۱۶۲۹) برمی~گردد. او پایتخت را به اصفهان برد و میدان بزرگ نقش جهان را با مسجد شاه، مسجد شیخ لطف~الله، کاخ عالی~قاپو و سردر بازار قیصریه آراست. ساخت مسجد شیخ لطف~الله از ۱۶۰۳ تا ۱۶۱۹ طول کشید و کاشی~کاری داخل گنبد آن هنوز یکی از زیباترین نمونه~های هنر اسلامی به شمار می~آید. شاه عباس هنرپرور بود و هنرمندان و معماران را از سراسر کشور به پایتخت آورد.",
  "Safevîlerin altın çağı I. Şah Abbas'ın saltanat dönemine (1587–1629) dayanır. Başkenti İsfahan'a taşıdı ve büyük Nakş-ı Cihan Meydanı'nı Şah Camii, Şeyh Lütfullah Camii, Âlî Kapu Sarayı ve Kayseriye Çarşısı'nın taç kapısıyla süsledi. Şeyh Lütfullah Camii'nin yapımı 1603'ten 1619'a kadar sürdü; kubbesinin içindeki çini işi hâlâ İslam sanatının en güzel örneklerinden sayılır. Şah Abbas sanatı koruyan biriydi; ülkenin her yerinden sanatçıları ve mimarları başkente getirdi."],
 ["اقتصاد اصفهان بر تجارت ابریشم استوار بود. در جنگ با عثمانی، شاه عباس هزاران ارمنی را از جلفا در کنار رود ارس به اجبار کوچاند و در سال ۱۶۰۶ محلهٔ جلفای نو را برایشان ساخت. بازرگانان ارمنی ابریشم ایران را به اروپا و هند می~بردند. اما پس از شاه عباس، دودمان صفوی آرام~آرام رو به زوال رفت. در سال ۱۷۲۲ افغان~ها اصفهان را محاصره کردند و شهر پس از ماه~ها گرسنگی سقوط کرد. با این حال، بناهای آن دوره هنوز سرپا هستند و هر سال هزاران گردشگر را به «نصف جهان» می~کشانند.",
  "İsfahan'ın ekonomisi ipek ticaretine dayanıyordu. Osmanlı ile savaş sırasında Şah Abbas, Aras nehri kıyısındaki Culfa'dan binlerce Ermeni'yi zorla göç ettirdi ve 1606'da onlar için Yeni Culfa mahallesini kurdu. Ermeni tüccarlar İran ipeğini Avrupa'ya ve Hindistan'a götürürdü. Ama Şah Abbas'tan sonra Safevî hanedanı yavaş yavaş çöküşe geçti. 1722'de Afganlar İsfahan'ı kuşattı ve şehir aylarca süren açlıktan sonra düştü. Yine de o dönemin yapıları hâlâ ayakta ve her yıl binlerce turisti «dünyanın yarısı»na çekiyor."]],
 "sorular": [
  {"s": "صفویان کدام مذهب را مذهب رسمی کردند؟", "tr": "Safevîler hangi mezhebi resmî mezhep yaptı?", "c": ["شیعهٔ دوازده~امامی", "حنفی", "مسیحیت"], "d": 0},
  {"s": "در نبرد چالدران چه کسی پیروز شد؟", "tr": "Çaldıran Savaşı'nı kim kazandı?", "c": ["سپاه سلطان سلیم یکم", "شاه اسماعیل", "افغان~ها"], "d": 0},
  {"s": "ساخت مسجد شیخ لطف~الله چند سال طول کشید؟", "tr": "Şeyh Lütfullah Camii'nin yapımı kaç yıl sürdü?", "c": ["حدود شانزده سال", "دو سال", "صد سال"], "d": 0},
  {"s": "اقتصاد اصفهان بر چه چیزی استوار بود؟", "tr": "İsfahan ekonomisi neye dayanıyordu?", "c": ["تجارت ابریشم", "نفت", "کشاورزی برنج"], "d": 0},
  {"s": "در سال ۱۷۲۲ چه اتفاقی افتاد؟", "tr": "1722'de ne oldu?", "c": ["افغان~ها اصفهان را محاصره کردند و شهر سقوط کرد.", "شاه عباس به سلطنت رسید.", "جلفای نو ساخته شد."], "d": 0}]},
"kur": [
 {"tr": "Babamın eski kitabı masada.", "parca": ["کتاب", "قدیمی", "پدرم", "روی میز است."], "sahte": ["پدرمِ قدیمی", "قدیمی~ترین"]},
 {"tr": "Şehrin en büyük meydanı Nakş-ı Cihan'dır.", "parca": ["بزرگ~ترین", "میدان", "شهر", "نقش جهان است."], "sahte": ["بزرگ~ترینِ", "میدانِ بزرگ"]},
 {"tr": "Kubbenin lacivert çini işi parlıyor.", "parca": ["کاشی~کاری", "لاجوردی", "گنبد", "می~درخشد."], "sahte": ["گنبدِ لاجوردی", "درخشید~ها"]},
 {"tr": "Culfa'nın Ermeni tüccarları ipek götürürdü.", "parca": ["بازرگانان", "ارمنی", "جلفا", "ابریشم می~بردند."], "sahte": ["جلفای ارمنی", "بازرگان~ها را"]}],
"kelimeler": [
 {"k": "کاشی~کاری", "ok": "kâşikâri", "t": "isim", "tr": "çini işi, çinicilik", "tanim": "پوشاندن دیوار یا گنبد با کاشی~های رنگی و نقش~دار.", "tanimTr": "Duvarı ya da kubbeyi renkli, desenli çinilerle kaplama.", "ornek": "کاشی~کاری این مسجد کار استادان اصفهانی است.", "ornekOk": "Kâşikâri-ye in masced kâr-e ostâdân-e Esfahâni ast.", "ornekTr": "Bu caminin çini işi İsfahanlı ustaların eseridir.", "bicim": ["کاشی~کاری", "کاشی~کاری~شدهٔ"]},
 {"k": "سردر", "ok": "sardar", "t": "isim", "tr": "taç kapı, giriş kapısının üstü", "tanim": "بخش بلند و آراستهٔ بالای در ورودی یک بنا.", "tanimTr": "Bir yapının giriş kapısının üstündeki yüksek, süslü kısım.", "ornek": "سردر بازار با نقاشی~های صفوی آراسته است.", "ornekOk": "Sardar-e bâzâr bâ naqqâşihâ-ye Safavi ârâste ast.", "ornekTr": "Çarşının taç kapısı Safevî resimleriyle süslü."},
 {"k": "ارمنی", "ok": "Armani", "t": "sıfat / isim", "tr": "Ermeni", "tanim": "مربوط به ارمنستان یا مردم ارمنی.", "tanimTr": "Ermenistan'la ya da Ermeni halkıyla ilgili.", "ornek": "در جلفا چند مدرسهٔ ارمنی هست.", "ornekOk": "Dar Colfâ çand madrese-ye Armani hast.", "ornekTr": "Culfa'da birkaç Ermeni okulu var.", "bicim": ["ارمنی", "ارمنی~ها"]},
 {"k": "کلیسا", "ok": "kelisâ", "t": "isim", "tr": "kilise", "tanim": "عبادتگاه مسیحیان.", "tanimTr": "Hristiyanların ibadet yeri.", "ornek": "کلیسای وانک موزهٔ کوچکی هم دارد.", "ornekOk": "Kelisâ-ye Vânk muze-ye kuçeki ham dârad.", "ornekTr": "Vank Kilisesi'nin küçük bir müzesi de var.", "bicim": ["کلیسا", "کلیسای", "کلیساها"]},
 {"k": "دالان", "ok": "dâlân", "t": "isim", "tr": "dehliz, uzun koridor", "tanim": "راهروی دراز و سرپوشیده، به~ویژه در ورودی بناها.", "tanimTr": "Özellikle yapı girişlerinde uzun, üstü kapalı geçit.", "ornek": "از دالان تاریک گذشتیم و به گنبدخانه رسیدیم.", "ornekOk": "Az dâlân-e târik gozaştim va be gonbadḫâne residim.", "ornekTr": "Karanlık dehlizden geçip kubbeli salona vardık.", "bicim": ["دالان", "دالانی"]},
 {"k": "رونق", "ok": "rownaq", "t": "isim", "tr": "canlılık, bolluk, revaç", "tanim": "شکوفایی و پیشرفت کار، بازار یا شهر.", "tanimTr": "Bir işin, çarşının ya da şehrin gelişip canlanması.", "ornek": "با آمدن گردشگران، بازار رونق گرفت.", "ornekOk": "Bâ âmadan-e gardeşgarân, bâzâr rownaq gereft.", "ornekTr": "Turistlerin gelişiyle çarşı canlandı."},
 {"k": "زوال", "ok": "zavâl", "t": "isim", "tr": "çöküş, zeval", "tanim": "از میان رفتن آرام~آرام قدرت یا شکوه.", "tanimTr": "Gücün ya da ihtişamın yavaş yavaş yok olması.", "ornek": "زوال این دودمان صد سال طول کشید.", "ornekOk": "Zavâl-e in dudmân sad sâl tul kešid.", "ornekTr": "Bu hanedanın çöküşü yüz yıl sürdü."},
 {"k": "محاصره", "ok": "mohâsere", "t": "isim", "tr": "kuşatma", "tanim": "دور شهر یا جایی را گرفتن تا کسی نتواند بیرون برود یا وارد شود.", "tanimTr": "Kimse girip çıkamasın diye bir şehrin ya da yerin etrafını sarma.", "ornek": "محاصرهٔ شهر شش ماه ادامه داشت.", "ornekOk": "Mohâsere-ye şahr şeş mâh edâme dâşt.", "ornekTr": "Şehrin kuşatması altı ay sürdü.", "bicim": ["محاصره", "محاصرهٔ"]},
 {"k": "هنرپرور", "ok": "honarparvar", "t": "sıfat", "tr": "sanatı koruyan, sanatsever (hami)", "tanim": "کسی که از هنر و هنرمندان پشتیبانی می~کند.", "tanimTr": "Sanatı ve sanatçıları destekleyen kişi.", "ornek": "شاهزادهٔ هنرپرور برای خوشنویسان کتابخانه ساخت.", "ornekOk": "Şâhzâde-ye honarparvar barâ-ye ḫoşnevisân ketâbḫâne sâḫt.", "ornekTr": "Sanatsever şehzade hattatlar için kütüphane yaptırdı."},
 {"k": "ابریشم", "ok": "abrişam", "t": "isim", "tr": "ipek", "tanim": "رشتهٔ نرم و براقی که کرم ابریشم می~سازد.", "tanimTr": "İpekböceğinin yaptığı yumuşak ve parlak lif.", "ornek": "گیلان از قدیم به ابریشم معروف بود.", "ornekOk": "Gilân az qadim be abrişam ma'ruf bud.", "ornekTr": "Gilan eskiden beri ipeğiyle meşhurdu.", "bicim": ["ابریشم", "ابریشمی"]},
 {"k": "مدارا", "ok": "modârâ", "t": "isim", "tr": "hoşgörü, idare etme", "tanim": "تحمل کردن و نرمی نشان دادن با کسانی که با ما فرق دارند.", "tanimTr": "Bizden farklı olanlara katlanma ve yumuşaklık gösterme.", "ornek": "همسایه~ها با مدارا کنار هم زندگی می~کنند.", "ornekOk": "Hamsâyehâ bâ modârâ kenâr-e ham zendegi mikonand.", "ornekTr": "Komşular hoşgörüyle yan yana yaşıyor."},
 {"k": "فیروزه~ای", "ok": "firuzeyi", "t": "sıfat", "tr": "firuze renkli, turkuaz", "tanim": "به رنگ سنگ فیروزه؛ آبی مایل به سبز.", "tanimTr": "Firuze taşı renginde; yeşile çalan mavi.", "ornek": "گنبدهای فیروزه~ای اصفهان از دور پیداست.", "ornekOk": "Gonbadhâ-ye firuzeyi-ye Esfahân az dur peydâst.", "ornekTr": "İsfahan'ın firuze kubbeleri uzaktan görünür.", "bicim": ["فیروزه~ای", "فیروزه~ایِ"]},
 {"k": "لاجوردی", "ok": "lâcvardi", "t": "sıfat", "tr": "lacivert", "tanim": "به رنگ سنگ لاجورد؛ آبی تیره و پررنگ.", "tanimTr": "Lâciverd taşı renginde; koyu ve canlı mavi.", "ornek": "آسمان شب لاجوردی بود.", "ornekOk": "Âsemân-e şab lâcvardi bud.", "ornekTr": "Gece göğü lacivertti."},
 {"k": "نقش و نگار", "ok": "naqş o negâr", "t": "isim", "tr": "nakış, süsleme desenleri", "tanim": "طرح~ها و تصویرهای تزیینی روی دیوار، فرش یا ظرف.", "tanimTr": "Duvar, halı ya da kap üzerindeki süs desenleri ve resimler.", "ornek": "نقش و نگار این فرش از گل و پرنده است.", "ornekOk": "Naqş o negâr-e in farş az gol va parande ast.", "ornekTr": "Bu halının nakışları çiçek ve kuştan."},
 {"k": "قوس", "ok": "qows", "t": "isim", "tr": "kemer, yay", "tanim": "شکل خمیده~ای که بالای در یا پنجره ساخته می~شود.", "tanimTr": "Kapı ya da pencere üstüne yapılan eğri biçim.", "ornek": "قوس~های این پل زیر آب منعکس می~شوند.", "ornekOk": "Qowshâ-ye in pol zir-e âb mon'akes mişavand.", "ornekTr": "Bu köprünün kemerleri suyun altında yansır.", "bicim": ["قوس", "قوس~های", "قوس~ها"]},
 {"k": "بازرگان", "ok": "bâzargân", "t": "isim", "tr": "tüccar", "tanim": "کسی که کالا می~خرد و می~فروشد، به~ویژه در تجارت بزرگ.", "tanimTr": "Özellikle büyük ticarette mal alıp satan kişi.", "ornek": "بازرگانان کاروان~های بزرگی داشتند.", "ornekOk": "Bâzargânân kârvânhâ-ye bozorgi dâştand.", "ornekTr": "Tüccarların büyük kervanları vardı.", "bicim": ["بازرگان", "بازرگانان"]},
 {"k": "اجباری", "ok": "ecbâri", "t": "sıfat", "tr": "zorunlu, zorla yapılan", "tanim": "کاری که به زور و بدون خواست خود آدم انجام می~شود.", "tanimTr": "Zorla, kişinin isteği olmadan yapılan iş.", "ornek": "سربازی در ایران اجباری است.", "ornekOk": "Sarbâzi dar Irân ecbâri ast.", "ornekTr": "İran'da askerlik zorunludur.", "bicim": ["اجباری", "اجبار"]},
 {"k": "سلطنت", "ok": "saltanat", "t": "isim", "tr": "saltanat", "tanim": "پادشاهی کردن؛ دورهٔ حکومت یک پادشاه.", "tanimTr": "Hükümdarlık etme; bir hükümdarın yönetim dönemi.", "ornek": "سلطنت او چهل سال طول کشید.", "ornekOk": "Saltanat-e u çehel sâl tul kešid.", "ornekTr": "Saltanatı kırk yıl sürdü."},
 {"k": "بی~نظیر", "ok": "binazir", "t": "sıfat", "tr": "eşsiz, benzersiz", "tanim": "چیزی که مانند آن وجود ندارد.", "tanimTr": "Benzeri olmayan şey.", "ornek": "منظرهٔ غروب از این بالا بی~نظیر است.", "ornekOk": "Manzare-ye qorub az in bâlâ binazir ast.", "ornekTr": "Buradan gün batımı manzarası eşsiz."},
 {"k": "جانشین", "ok": "câneşin", "t": "isim", "tr": "halef, yerine geçen", "tanim": "کسی که پس از دیگری جای او را می~گیرد.", "tanimTr": "Birinden sonra onun yerine geçen kişi.", "ornek": "جانشین مدیر هنوز معلوم نیست.", "ornekOk": "Câneşin-e modir hanuz ma'lum nist.", "ornekTr": "Müdürün halefi henüz belli değil.", "bicim": ["جانشین", "جانشینان", "جانشینانش"]},
 {"k": "زنجیره", "ok": "zancire", "t": "isim", "tr": "zincir, dizi", "tanim": "رشته~ای از چیزهای به~هم~پیوسته.", "tanimTr": "Birbirine bağlı şeylerden oluşan dizi.", "ornek": "این شرکت یک زنجیره از فروشگاه~ها دارد.", "ornekOk": "In şerkat yek zancire az foruşgâhhâ dârad.", "ornekTr": "Bu şirketin bir mağazalar zinciri var.", "bicim": ["زنجیره", "زنجیرهٔ", "زنجیره~ای"]},
 {"k": "آراسته", "ok": "ârâste", "t": "sıfat", "tr": "süslenmiş, düzenli", "tanim": "زینت~داده~شده و مرتب.", "tanimTr": "Süslenmiş ve düzenli.", "ornek": "اتاق مهمان با گل آراسته بود.", "ornekOk": "Otâq-e mehmân bâ gol ârâste bud.", "ornekTr": "Misafir odası çiçeklerle süslenmişti.", "bicim": ["آراسته", "آراست", "آراسته~اند"]}],
"hikaye": {"baslik": "مترجم زنجیره~ها", "baslikTr": "Zincirlerin Çevirmeni", "paragraflar": [
 ["امره در تعطیلات بهار داوطلب شد که برای یک گروه گردشگر ترک در اصفهان ترجمه کند. راهنمای گروه، خانم گلنار هاشمی، اصفهانی بود و تند حرف می~زد. همان جملهٔ اول امره را گیج کرد: «روبه~روی ما سردر بلند و کاشی~کاری~شدهٔ مسجد شاه است.» امره چند ثانیه ساکت ماند. خانم هاشمی آهسته گفت: «اول اسم اصلی را پیدا کن؛ بقیه دنبالش می~آیند.»",
  "Emre bahar tatilinde İsfahan'da Türk bir tur grubuna gönüllü çevirmenlik yapmayı kabul etti. Grubun rehberi Golnâr Hâşimî İsfahanlıydı ve hızlı konuşuyordu. İlk cümlesi bile Emre'nin kafasını karıştırdı: «Karşımızda Şah Camii'nin yüksek ve çinili taç kapısı var.» Emre birkaç saniye sustu. Hâşimî Hanım alçak sesle dedi ki: «Önce baş ismi bul; gerisi onun peşinden gelir.»"],
 ["امره فهمید که زنجیرهٔ فارسی آینهٔ زنجیرهٔ ترکی است. در فارسی اول «سردر» می~آید، بعد «بلند»، بعد «مسجد شاه»؛ در ترکی همه برعکس. از آن به بعد، هر جمله را از آخر به اول ترجمه کرد و کارش راحت~تر شد. گردشگرها از دقت او خوششان آمد و یکی از آنها گفت: «پسرم، تو از راهنما هم بهتر توضیح می~دهی!»",
  "Emre Farsça zincirin Türkçe zincirin aynası olduğunu anladı. Farsçada önce «taç kapı», sonra «yüksek», sonra «Şah Camii» geliyordu; Türkçede hepsi tersine. O andan itibaren her cümleyi sondan başa çevirdi ve işi kolaylaştı. Turistler onun titizliğini beğendi; içlerinden biri «Oğlum, sen rehberden bile iyi anlatıyorsun!» dedi."],
 ["خانم هاشمی گفت که شاه عباس یکم در دوران سلطنت خود میدان نقش جهان را با مسجدها و کاخ~ها آراست. ساخت مسجد شاه در ۱۶۱۱ شروع شد، ولی گنبدش در ۱۶۲۹ تمام شد؛ همان سالی که شاه از دنیا رفت و جانشینانش کار را ادامه دادند. بعد آنها را به مسجد شیخ لطف~الله برد. از دالانی تاریک و پیچ~در~پیچ گذشتند و ناگهان زیر گنبدی ایستادند که نور از پنجره~هایش می~ریخت. کاشی~کاری لاجوردی و فیروزه~ای و نقش و نگار بی~نظیر آن همه را ساکت کرد. خانم هاشمی گفت: «شاه عباس هنرپرور بود؛ معماران را از همه جا آورد.»",
  "Hâşimî Hanım, I. Şah Abbas'ın saltanatı sırasında Nakş-ı Cihan Meydanı'nı camiler ve saraylarla süslediğini anlattı. Şah Camii'nin yapımı 1611'de başlamış, kubbesi ise 1629'da, şahın vefat ettiği yıl bitmiş; halefleri işi sürdürmüştü. Sonra onları Şeyh Lütfullah Camii'ne götürdü. Karanlık, dolambaçlı bir dehlizden geçtiler ve birden pencerelerinden ışık dökülen bir kubbenin altında durdular. Lacivert ve firuze çini işi ve eşsiz nakışları herkesi susturdu. Hâşimî Hanım: «Şah Abbas sanatı koruyan biriydi; mimarları her yerden getirdi» dedi."],
 ["یکی از گردشگرها، آقای کمال، پرسید: «صفوی~ها با عثمانی جنگیدند، نه؟» امره کمی نگران شد، اما خانم هاشمی لبخند زد: «بله، در چالدران در سال ۱۵۱۴ سلطان سلیم پیروز شد. ولی می~دانستید که «قاپو» در اسم کاخ روبه~رویی، عالی~قاپو، ترکی است؟ در دربار صفوی ترکی هم حرف می~زدند. دیروز همسایه~ها با هم جنگیدند؛ امروز با هم چای می~نوشند.» همه خندیدند.",
  "Turistlerden Kemal Bey sordu: «Safevîler Osmanlılarla savaştı, değil mi?» Emre biraz endişelendi, ama Hâşimî Hanım gülümsedi: «Evet, 1514'te Çaldıran'da Sultan Selim kazandı. Ama karşıdaki sarayın adındaki, Âlî Kapu'daki «kapu»nun Türkçe olduğunu biliyor muydunuz? Safevî sarayında Türkçe de konuşulurdu. Dün komşular savaştı; bugün birlikte çay içiyorlar.» Herkes güldü."],
 ["بعدازظهر به جلفا رفتند. آقای آرام، فروشندهٔ فرش، برایشان از نیاکانش گفت: بازرگانان ارمنی که شاه عباس آنها را از کنار رود ارس به کوچی اجباری فرستاد. «خیلی~ها در راه مردند. اما این~جا ابریشم ایران را تا اروپا بردند و جلفا رونق گرفت.» او گفت که امروز ارمنی~ها و مسلمانان محله با مدارا کنار هم زندگی می~کنند. گروه به کلیسای وانک رفت و دیوارنگاره~هایش را دید.",
  "Öğleden sonra Culfa'ya gittiler. Halıcı Aram Bey onlara atalarından bahsetti: Şah Abbas'ın Aras kıyısından zorunlu göçe gönderdiği Ermeni tüccarlar. «Birçoğu yolda öldü. Ama burada İran ipeğini Avrupa'ya kadar götürdüler ve Culfa gelişti.» Bugün mahallenin Ermenileri ile Müslümanlarının hoşgörüyle yan yana yaşadığını söyledi. Grup Vank Kilisesi'ne gitti ve duvar resimlerini gördü."],
 ["شب، روی پل خواجو نشستند. چراغ~ها روشن شده بود و قوس~های پل در آب زاینده~رود می~لرزیدند. چند جوان اصفهانی زیر یکی از قوس~ها آواز می~خواندند و صدایشان زیر طاق می~پیچید. گردشگرها مدتی فقط گوش دادند. بعد خانم هاشمی داستان پایان صفویان را گفت: «پس از شاه عباس، دودمان آرام~آرام رو به زوال رفت. در ۱۷۲۲ افغان~ها اصفهان را محاصره کردند و مردم ماه~ها گرسنگی کشیدند تا شهر سقوط کرد.» امره این جمله را ترجمه کرد و بعد خودش گفت: «ولی بناها ماندند.» خانم هاشمی سر تکان داد: «بله. شاهان رفتند، کاشی~ها ماندند.»",
  "Gece Hâcû Köprüsü'nde oturdular. Işıklar yanmıştı ve köprünün kemerleri Zâyende Rud'un suyunda titriyordu. Birkaç İsfahanlı genç kemerlerden birinin altında şarkı söylüyordu; sesleri tonozun altında yankılanıyordu. Turistler bir süre yalnızca dinledi. Sonra Hâşimî Hanım Safevîlerin sonunu anlattı: «Şah Abbas'tan sonra hanedan yavaş yavaş çöküşe geçti. 1722'de Afganlar İsfahan'ı kuşattı; halk aylarca açlık çekti ve sonunda şehir düştü.» Emre bu cümleyi çevirdi, sonra kendisi ekledi: «Ama yapılar kaldı.» Hâşimî Hanım başını salladı: «Evet. Şahlar gitti, çiniler kaldı.»"],
 ["در پایان سفر، آقای کمال به امره گفت: «تو فقط واژه~ها را ترجمه نکردی؛ زنجیرهٔ تاریخ را هم.» امره در دفترش نوشت: «اسم اصلی را پیدا کن، بقیه دنبالش می~آیند. شاید این قاعده برای تاریخ هم درست باشد: اسم اصلی انسان است، نه شاه و جنگ.»",
  "Yolculuğun sonunda Kemal Bey Emre'ye dedi ki: «Sen yalnızca kelimeleri değil, tarihin zincirini de çevirdin.» Emre defterine yazdı: «Baş ismi bul, gerisi peşinden gelir. Belki bu kural tarih için de doğrudur: baş isim insandır, şah ve savaş değil.»"]],
 "sorular": [
  {"s": "امره در اصفهان چه کاری می~کرد؟", "tr": "Emre İsfahan'da ne yapıyordu?", "c": ["برای یک گروه گردشگر ترک ترجمه می~کرد.", "در بازار فرش می~فروخت.", "در مسجد درس می~داد."], "d": 0},
  {"s": "خانم هاشمی چه توصیه~ای به امره کرد؟", "tr": "Hâşimî Hanım Emre'ye ne tavsiye etti?", "c": ["اول اسم اصلی را پیدا کن.", "تندتر حرف بزن.", "فقط فعل را ترجمه کن."], "d": 0},
  {"s": "گنبد مسجد شاه کی تمام شد؟", "tr": "Şah Camii'nin kubbesi ne zaman bitti?", "c": ["در ۱۶۲۹", "در ۱۵۰۱", "در ۱۷۲۲"], "d": 0},
  {"s": "خانم هاشمی دربارهٔ «قاپو» در اسم «عالی~قاپو» چه گفت؟", "tr": "Hâşimî Hanım «Âlî Kapu» adındaki «kapu» hakkında ne dedi?", "c": ["ترکی است.", "عربی است.", "ارمنی است."], "d": 0},
  {"s": "نیاکان آقای آرام چگونه به اصفهان آمدند؟", "tr": "Aram Bey'in ataları İsfahan'a nasıl geldi?", "c": ["با کوچ اجباری از کنار رود ارس", "برای گردش", "برای درس خواندن"], "d": 0},
  {"s": "در سال ۱۷۲۲ چه شد؟", "tr": "1722'de ne oldu?", "c": ["افغان~ها اصفهان را محاصره کردند و شهر سقوط کرد.", "مسجد شاه ساخته شد.", "شاه عباس به اصفهان آمد."], "d": 0},
  {"s": "امره در پایان چه نوشت؟", "tr": "Emre sonunda ne yazdı?", "c": ["اسم اصلی تاریخ انسان است، نه شاه و جنگ.", "ترجمه کار سختی نیست.", "اصفهان از تبریز زیباتر است."], "d": 0}],
 "ozet": {"tr": "Emre İsfahan'da Türk turistlere çevirmenlik yaparken izafe zincirlerini ve Safevî tarihini çözmeyi öğrendi.", "parca": ["امره", "در اصفهان", "هنگام ترجمه برای گردشگران ترک", "خواندن زنجیرهٔ اضافه~ها", "و تاریخ صفویان را آموخت."], "sahte": ["فرش ابریشمی فروخت", "با عثمانی جنگید"]}}
}

if __name__ == "__main__":
    yaz(U)
