# C1 Ünite 8 — Mesnevî Şerhi (Mesnevî dili: کز = که از، کو = که او; ikileme «شرحه~شرحه»; cinas «شرحه / شرح»; amaç «تا»; «باز» öneki (yeniden); mesnevî nazım şekli (her beyit kendi içinde kafiyeli); remel vezni; nüsha farkı «بشنو این نی» / «بشنو از نی»)
# Kaynak kontrolü: Metin — Mesnevî, 1. defter, «سرآغاز», 1–4. beyitler (ganjoor.net/moulavi/masnavi/daftar1/sh1), harekesiz aynen:
#   «بشنو این نی چون شکایت می~کند / از جدایی~ها حکایت می~کند» · «کز نیستان تا مرا ببریده~اند / در نفیرم مرد و زن نالیده~اند» ·
#   «سینه خواهم شرحه~شرحه از فراق / تا بگویم شرح درد اشتیاق» · «هر کسی کو دور ماند از اصل خویش / باز جوید روزگار وصل خویش»
#   Nüsha farkı: fa.wikisource «DowreKamelMasnavi» baskısı: «بشنو از نی چون حکایت می~کند / از جدایی~ها شکایت می~کند» (ilk beyit) ve 2. beyitte «از نفیرم».
#   Konya nüshası: hlit.sbu.ac.ir makalesi (Preferred Substitutes and Editing of Poetic Texts): 677 tarihli Konya Mesnevî nüshası, Nicholson'dan sonraki bütün tashihlerin esası; kâtibin iddiasına göre Mevlânâ, Hüsâmeddin Çelebi ve Sultan Veled'in huzurunda gözden geçirilmiş bir nüshadan yazılmıştır.
#   TDV İA «Mesnevî»: yaklaşık 25.700 beyit (nüshalarda 25.585–26.660); vezin remel (fâilâtün fâilâtün fâilün); ilk 18 beyit Neynâme; Türkçe şerhler: İsmâil Rusûhî Ankaravî, Mecmûatü'l-letâif (7 cilt, en muteber sayılır), Sarı Abdullah Efendi (yalnız 1. cilt), Âbidin Paşa (1. cilt), Tâhirülmevlevî (ilk 4 cilt + 5.'nin ~1000 beyti; Şefik Can tamamladı), Ahmed Avni Konuk (tam şerh, 1937).
#   Mevlânâ genel bilgileri b2p-24'te doğrulandı (ö. 672 Konya; 6 defter; Hüsâmeddin Çelebi). Kişiler kurgudur.
# Çalıştır: python3 tools/farsca/c1_08.py  →  data/farsca-ders/c1-08.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "c1-08",
"giris": {"baslik": "Neyin Şikâyeti", "cumleler": [
 ["بشنو این نی چون شکایت می~کند / از جدایی~ها حکایت می~کند", "Beşnow in ney çon şekâyat mikonad / az jodâyihâ hekâyat mikonad", "Dinle bu ney nasıl şikâyet ediyor, ayrılıklardan hikâye ediyor."],
 ["این دو مصراع، آغاز مثنوی مولوی است.", "In do mesrâ', âqâz-e Masnavi-ye Mowlavi ast.", "Bu iki mısra Mevlevî'nin (Mevlânâ'nın) Mesnevî'sinin başlangıcıdır."],
 ["هجده بیت نخست را نی~نامه می~نامند.", "Hejdah beyt-e noḫost râ Neynâme minâmand.", "İlk on sekiz beyte Neynâme denir."],
 ["نی را از نیستان بریده~اند و از جدایی می~نالد.", "Ney râ az neyestân boride-and va az jodâyi minâlad.", "Neyi sazlıktan kesmişler ve ayrılıktan inliyor."],
 ["هر کس از اصل خویش دور بماند، روزگار وصل را باز می~جوید.", "Har kas az asl-e ḫiş dur bemânad, ruzgâr-e vasl râ bâz micuyad.", "Aslından uzak kalan herkes kavuşma zamanını yeniden arar."],
 ["مثنوی در وزن رمل سروده شده است.", "Masnavi dar vazn-e ramal sorude şode ast.", "Mesnevî remel vezniyle söylenmiştir."]]},
"gramer": {
 "baslik": "Mesnevî Dilini Çözmek",
 "aciklama": "Mesnevî'nin dili Hâfız'ınkinden daha konuşmaya yakındır ama yine de şiirin sıkıştırma tekniklerini kullanır. İlk dört beyit bütün bu teknikleri gösterir.<br><br><b>1. Kaynaştırma:</b> <span class='fa'>کز</span> = <span class='fa'>که از</span> (<span class='fa'>کز نیستان</span> = «sazlıktan beri ki»); <span class='fa'>کو</span> = <span class='fa'>که او</span> (<span class='fa'>هر کسی کو دور ماند</span> = «uzak kalan herkes»).<br><b>2. «چون» = nasıl:</b> <span class='fa'>بشنو این نی چون شکایت می~کند</span> — burada <span class='fa'>چون</span> «çünkü» değil, «nasıl»dır.<br><b>3. «تا» iki anlamda:</b> <span class='fa'>کز نیستان تا مرا ببریده~اند</span> — «…den beri, -dığından beri»; <span class='fa'>تا بگویم شرح درد اشتیاق</span> — «… diye, için».<br><b>4. İkileme ve cinas:</b> <span class='fa'>شرحه~شرحه</span> = «parça parça»; hemen ardından <span class='fa'>شرح</span> = «açıklama». Kelimelerin ses yakınlığı (cinas) anlamı derinleştirir: parça parça olmuş bir göğüs, ancak derdi «şerh» edebilir.<br><b>5. «باز» öneki:</b> <span class='fa'>باز جوید</span> = «yeniden arar». <span class='fa'>باز</span> fiile «tekrar, geri» anlamı katar.<br><b>6. Mesnevî şekli ve vezin:</b> <span class='fa'>مثنوی</span> nazım şeklinde her beytin iki mısraı kendi içinde kafiyelidir: <span class='fa'>شکایت / حکایت</span>, <span class='fa'>ببریده~اند / نالیده~اند</span>. Vezin <span class='fa'>رمل</span>: <span class='fa'>فاعلاتن فاعلاتن فاعلن</span>.<br><b>7. Nüsha farkı:</b> 677 tarihli Konya nüshasına dayanan neşirlerde ilk beyit <span class='fa'>بشنو این نی چون شکایت می~کند</span> diye başlar; yaygın bazı baskılarda <span class='fa'>بشنو از نی چون حکایت می~کند / از جدایی~ها شکایت می~کند</span> okunur. Şârih hangi <span class='fa'>ضبط</span>'ı (yazımı) esas aldığını söylemelidir.",
 "tablolar": [
  {"baslik": "İlk dört beytin anahtarları", "satirlar": [
   ["Beyit", "Zor nokta", "Açıklama"],
   ["1", "چون", "nasıl"],
   ["2", "کز … تا", "…den beri ki"],
   ["3", "شرحه~شرحه / شرح", "parça parça / açıklama (cinas)"],
   ["4", "کو، باز جوید", "ki o; yeniden arar"]],
   "renk": ["o", "", ""]},
  {"baslik": "İki ضبط, iki okuma", "satirlar": [
   ["Nüsha", "1. mısra", "2. mısra"],
   ["Konya nüshasına dayanan", "بشنو این نی چون شکایت می~کند", "از جدایی~ها حکایت می~کند"],
   ["Yaygın bazı baskılar", "بشنو از نی چون حکایت می~کند", "از جدایی~ها شکایت می~کند"]],
   "renk": ["o", "", ""]}],
 "kartBaslik": "Mesnevî Dili (dokun, dinle)",
 "kartlar": [
  ["کز (= که از)", "ki …den", "که از"],
  ["کو (= که او)", "ki o", "که او"],
  ["شرحه~شرحه", "parça parça", "شرحه شرحه"],
  ["باز جوید", "yeniden arar", "باز جوید"],
  ["نفیر", "feryat, inilti", "نفیر"],
  ["فراق", "ayrılık", "فراق"],
  ["وصل", "kavuşma, vuslat", "وصل"]],
 "notlar": [
  "<b>Mesnevî:</b> Altı defter, yaklaşık 25.700 beyit (nüshalarda 25.585 ile 26.660 arası). Vezni remeldir. İlk on sekiz beyit Neynâme diye anılır ve eserin tasavvufi fikirlerinin özeti sayılır (TDV İA).",
  "<b>Konya nüshası:</b> 677 tarihli Konya nüshası, Nicholson'dan sonraki Mesnevî tashihlerinin esasıdır; kâtibin ifadesine göre Mevlânâ, Hüsâmeddin Çelebi ve Sultan Veled'in huzurunda gözden geçirilmiş bir nüshadan yazılmıştır.",
  "<b>Türkçe şerhler:</b> İsmâil Rusûhî Ankaravî'nin Mecmûatü'l-letâif'i (yedi cilt) en muteber Türkçe şerh sayılır. Sarı Abdullah Efendi ve Âbidin Paşa yalnız birinci cildi şerh etti; Tâhirülmevlevî'nin şerhini Şefik Can tamamladı; Ahmed Avni Konuk tam bir şerh yazdı (1937) (TDV İA)."],
 "ornekler": [
  ["«چون» در مصراع اول یعنی «چگونه».", "«Çon» dar mesrâ'-e avval ya'ni «çegune».", "İlk mısradaki «çun», «nasıl» demektir."],
  ["«کز» کوتاه~شدهٔ «که از» است.", "«Kaz» kutâhşode-ye «ke az» ast.", "«Kez», «ke ez»in kısaltılmışıdır."],
  ["نفیر یعنی فریاد و نالهٔ بلند.", "Nafir ya'ni faryâd va nâle-ye boland.", "Nefîr, feryat ve yüksek inilti demektir."],
  ["مرد و زن در ناله~اش نالیده~اند.", "Mard va zan dar nâle-aş nâlide-and.", "Kadın erkek onun iniltisiyle inlemiş."],
  ["شاعر سینه~ای شرحه~شرحه از فراق می~خواهد.", "Şâ'er sine-i şarhe-şarhe az farâq miḫâhad.", "Şair ayrılıktan parça parça olmuş bir göğüs istiyor."],
  ["اشتیاق یعنی آرزوی سوزان برای رسیدن.", "Eştiyâq ya'ni ârezu-ye suzân barâ-ye residan.", "İştiyak, kavuşmak için yakıcı arzudur."],
  ["هجران و فراق هر دو به معنای دوری از یار است.", "Hejrân va farâq har do be ma'nâ-ye duri az yâr ast.", "Hicran ve firak ikisi de sevgiliden uzaklık demektir."],
  ["مصحح باید بگوید کدام ضبط را برگزیده است.", "Mosahheh bâyad beguyad kodâm zabt râ bargozide ast.", "Musahhih hangi yazımı seçtiğini söylemeli."],
  ["نسخه~شناسی دانش شناختن نسخه~های خطی است.", "Nosḫeşenâsi dâneş-e şenâḫtan-e nosḫehâ-ye ḫatti ast.", "Nüshacılık el yazması nüshaları tanıma bilgisidir."],
  ["صدای نای در شب، دلتنگی~اش را بیشتر کرد.", "Sedâ-ye nây dar şab, deltangi-aş râ biştar kard.", "Gecenin içinde neyin sesi hasretini artırdı."]]},
"bosluk": [
 {"s": "بشنو این نی ___ شکایت می~کند", "c": ["چون", "چرا", "کجا"], "d": 0, "tr": "Dinle bu ney nasıl şikâyet ediyor"},
 {"s": "کز ___ تا مرا ببریده~اند", "c": ["نیستان", "بیابان", "گلستان"], "d": 0, "tr": "Beni sazlıktan kestiklerinden beri"},
 {"s": "در ___ مرد و زن نالیده~اند", "c": ["نفیرم", "وصلم", "اصلم"], "d": 0, "tr": "Feryadımla kadın erkek inlemiş"},
 {"s": "سینه خواهم شرحه~شرحه از ___", "c": ["فراق", "وصل", "اصل"], "d": 0, "tr": "Ayrılıktan parça parça olmuş bir göğüs isterim"},
 {"s": "تا بگویم شرح درد ___", "c": ["اشتیاق", "نیستان", "ضبط"], "d": 0, "tr": "ki iştiyak derdini şerh edeyim"},
 {"s": "هر کسی کو دور ماند از ___ خویش", "c": ["اصل", "وصل", "نفیر"], "d": 0, "tr": "Aslından uzak kalan herkes"},
 {"s": "باز جوید روزگار ___ خویش", "c": ["وصل", "فراق", "هجران"], "d": 0, "tr": "kendi vuslat zamanını yeniden arar"},
 {"s": "هجده بیت نخست مثنوی را ___ می~نامند.", "c": ["نی~نامه", "شاهنامه", "سفرنامه"], "d": 0, "tr": "Mesnevî'nin ilk on sekiz beytine Neynâme denir."}],
"secim": [
 {"c": ["کو = که او", "کو = کجاست (her bağlamda)"], "d": 0, "neden": "«هر کسی کو دور ماند»"},
 {"c": ["چون شکایت می~کند = nasıl şikâyet ediyor", "چون شکایت می~کند = çünkü şikâyet ediyor"], "d": 0, "neden": "چون = nasıl"},
 {"c": ["باز جوید = yeniden arar", "باز جوید = açık arar"], "d": 0, "neden": "«باز» öneki"},
 {"c": ["در مثنوی هر بیت قافیهٔ خود را دارد.", "در مثنوی همهٔ بیت~ها یک قافیه دارند."], "d": 0, "neden": "Mesnevî şekli"},
 {"c": ["وزن مثنوی رمل است.", "وزن مثنوی متقارب است."], "d": 0, "neden": "Remel (mütekârib Bostan'dır)"},
 {"c": ["شرح انقروی هفت جلد است.", "شرح انقروی فقط دفتر اول را دارد."], "d": 0, "neden": "Ankaravî: 7 cilt"},
 {"c": ["شارح باید ضبط متن را مشخص کند.", "شارح هر ضبطی را که پسندید، بی~توضیح می~آورد."], "d": 0, "neden": "Nüsha farkı"},
 {"c": ["نسخهٔ قونیه، اساس تصحیح~های پس از نیکلسون است.", "نسخهٔ قونیه در قرن چهاردهم نوشته شد."], "d": 0, "neden": "677 tarihli"}],
"diyaloglar": [
 {"baslik": "Ney Gecesi (Kâve ve Emre)", "durum": "Fakültenin kültür gecesinde Kâve ney çalacak; Emre Neynâme'yi açıklayacak.",
  "kisiler": {"Kâve": 1, "Emre": 3}, "satirlar": [
  ["Kâve", "امره، من نی می~زنم و تو چند بیت از نی~نامه را شرح بده. قبول؟", "Emre, man ney mizanam va to çand beyt az Neynâme râ şarh bede. Qabul?", "Emre, ben ney çalayım, sen de Neynâme'den birkaç beyit şerh et. Kabul mü?"],
  ["Emre", "قبول. چهار بیت اول بس است؛ همه چیز در آن~ها هست.", "Qabul. Çahâr beyt-e avval bas ast; hame çiz dar ânhâ hast.", "Kabul. İlk dört beyit yeter; her şey onlarda var."],
  ["Kâve", "من همیشه می~خواندم «بشنو از نی چون حکایت می~کند». تو می~گویی «بشنو این نی»؟", "Man hamişe miḫândam «beşnow az ney çon hekâyat mikonad». To migui «beşnow in ney»?", "Ben hep «beşnev ez ney» diye okurdum. Sen «beşnev în ney» mi diyorsun?"],
  ["Emre", "در تصحیح~هایی که بر نسخهٔ قونیه تکیه دارند، «بشنو این نی چون شکایت می~کند» آمده. ضبط دیگر هم در چاپ~هایی رایج است.", "Dar tashihhâyi ke bar nosḫe-ye Qunie tekye dârand, «beşnow in ney çon şekâyat mikonad» âmade. Zabt-e digar ham dar çâphâyi râyej ast.", "Konya nüshasına dayanan tashihlerde «beşnev în ney çun şikâyet mî-koned» geçiyor. Öbür yazım da bazı baskılarda yaygın."],
  ["Kâve", "نسخهٔ قونیه چه ویژگی~ای دارد؟", "Nosḫe-ye Qunie çe vijegi-i dârad?", "Konya nüshasının ne özelliği var?"],
  ["Emre", "تاریخ ۶۷۷ دارد و به گفتهٔ کاتبش، از روی نسخه~ای نوشته شده که در حضور مولانا و حسام~الدین و سلطان ولد بازخوانی شده بود.", "Târiḫ-e 677 dârad va be gofte-ye kâtebaş, az ru-ye nosḫe-i neveşte şode ke dar hozur-e Mowlânâ va Hosâmoddin va Soltân Valad bâzḫâni şode bud.", "677 tarihli; kâtibine göre Mevlânâ, Hüsâmeddin ve Sultan Veled'in huzurunda okunmuş bir nüshadan yazılmış."],
  ["Kâve", "پس «این نی» را می~خوانیم. بیت دوم؟", "Pas «in ney» râ miḫânim. Beyt-e dovvom?", "O zaman «în ney» okuyoruz. İkinci beyit?"],
  ["Emre", "«کز نیستان تا مرا ببریده~اند / در نفیرم مرد و زن نالیده~اند». کز یعنی که از؛ تا یعنی از وقتی که.", "«Kaz neyestân tâ marâ bebride-and / dar nafiram mard va zan nâlide-and». Kaz ya'ni ke az; tâ ya'ni az vaqti ke.", "«Kez» = «ke ez»; «tâ» = «-dığından beri»."],
  ["Kâve", "نی من هم از نیستان آمده! از کنار رود.", "Ney-e man ham az neyestân âmade! Az kenâr-e rud.", "Benim neyim de sazlıktan geldi! Nehir kenarından."],
  ["Emre", "پس او هم از اصل خودش جدا شده و از جدایی می~نالد.", "Pas u ham az asl-e ḫodaş jodâ şode va az jodâyi minâlad.", "Demek o da aslından ayrılmış ve ayrılıktan inliyor."],
  ["Kâve", "و «شرحه~شرحه»؟ با «شرح» چه ربطی دارد؟", "Va «şarhe-şarhe»? Bâ «şarh» çe rabti dârad?", "«Şerha şerha»nın «şerh» ile ne ilgisi var?"],
  ["Emre", "شرحه یعنی تکه؛ شرح یعنی توضیح. سینه~ای که از فراق تکه~تکه شده، می~تواند درد اشتیاق را شرح دهد.", "Şarhe ya'ni tekke; şarh ya'ni towzih. Sine-i ke az farâq tekke-tekke şode, mitavânad dard-e eştiyâq râ şarh dahad.", "Şerha parça demek; şerh açıklama. Ayrılıktan paramparça olmuş göğüs, iştiyak derdini şerh edebilir."],
  ["Kâve", "پس من امشب سینهٔ نی را شرحه~شرحه می~کنم!", "Pas man emşab sine-ye ney râ şarhe-şarhe mikonam!", "O zaman bu gece neyin göğsünü paramparça ederim!"],
  ["Emre", "و من فقط شرح می~دهم؛ بی~آنکه سینه~ام را تکه کنم!", "Va man faqat şarh midaham; biânke sine-am râ tekke konam!", "Ben de sadece şerh ederim; göğsümü parçalamadan!"]]},
 {"baslik": "Şerh Kitapları (Emre ve Kerimî Hoca)", "durum": "Emre, gece için hangi şerhlere bakacağını Kerimî Hoca'ya soruyor.",
  "kisiler": {"Emre": 3, "Kerimî Hoca": 1}, "satirlar": [
  ["Emre", "استاد، برای نی~نامه کدام شرح~ها را بخوانم؟", "Ostâd, barâ-ye Neynâme kodâm şarhhâ râ beḫânam?", "Hocam, Neynâme için hangi şerhleri okuyayım?"],
  ["Kerimî Hoca", "اگر ترکی می~خوانی، شرح اسماعیل انقروی را؛ معتبرترین شرح ترکی به شمار می~آید و هر شش دفتر را در بر دارد.", "Agar torki miḫâni, şarh-e Esmâ'il Anqaravi râ; mo'tabartarin şarh-e torki be şomâr miâyad va har şeş daftar râ dar bar dârad.", "Türkçe okuyorsan İsmâil Ankaravî'nin şerhini; en muteber Türkçe şerh sayılır ve altı defterin hepsini kapsar."],
  ["Emre", "و برای دفتر اول به~تنهایی؟", "Va barâ-ye daftar-e avval be-tanhâyi?", "Ya yalnız birinci defter için?"],
  ["Kerimî Hoca", "ساری عبدالله و عابدین پاشا فقط دفتر اول را شرح کرده~اند.", "Sâri Abdollâh va Âbedin Pâşâ faqat daftar-e avval râ şarh karde-and.", "Sarı Abdullah ile Âbidin Paşa yalnızca birinci defteri şerh etmiş."],
  ["Emre", "و از دوران جدید؟", "Va az dowrân-e jadid?", "Yeni dönemden?"],
  ["Kerimî Hoca", "احمد عونی قونوک شرحی کامل نوشت و طاهرالمولوی هم شرحی دارد که شفیق جان تمامش کرد.", "Ahmad Owni Qonuk şarhi kâmel neveşt va Tâher ol-Mowlavi ham şarhi dârad ke Şafiq Cân tamâmaş kard.", "Ahmed Avni Konuk tam bir şerh yazdı; Tâhirülmevlevî'nin de Şefik Can'ın tamamladığı bir şerhi var."],
  ["Emre", "چرا این همه شرح؟ مگر مثنوی سخت است؟", "Çerâ in hame şarh? Magar Masnavi saḫt ast?", "Neden bu kadar çok şerh? Mesnevî zor mu?"],
  ["Kerimî Hoca", "زبانش ساده است، ولی معنایش لایه~لایه. هجده بیت نخست را خلاصهٔ اندیشهٔ کل کتاب دانسته~اند.", "Zabânaş sâde ast, vali ma'nâyaş lâye-lâye. Hejdah beyt-e noḫost râ ḫolâse-ye andişe-ye koll-e ketâb dâneste-and.", "Dili sade ama anlamı katman katman. İlk on sekiz beyit bütün kitabın düşüncesinin özeti sayılmış."],
  ["Emre", "یعنی نی، رمز انسانی است که از اصلش جدا افتاده؟", "Ya'ni ney, ramz-e ensâni ast ke az aslaş jodâ oftâde?", "Yani ney aslından ayrı düşmüş insanın simgesi mi?"],
  ["Kerimî Hoca", "بیشتر شارحان چنین گفته~اند. ولی تو در شرحت بگو این برداشت شارحان است و بیت چهارم چه پشتوانه~ای به آن می~دهد.", "Biştar-e şârehân çonin gofte-and. Vali to dar şarhat begu in bardâşt-e şârehân ast va beyt-e çahârom çe poştvâne-i be ân midahad.", "Şârihlerin çoğu böyle demiş. Ama sen şerhinde bunun şârihlerin yorumu olduğunu ve dördüncü beytin buna nasıl dayanak verdiğini söyle."],
  ["Emre", "«هر کسی کو دور ماند از اصل خویش / باز جوید روزگار وصل خویش».", "«Har kasi ku dur mând az asl-e ḫiş / bâz cuyad ruzgâr-e vasl-e ḫiş».", "«Aslından uzak kalan herkes, kendi vuslat zamanını yeniden arar.»"],
  ["Kerimî Hoca", "آفرین. «هر کسی» نشان می~دهد که سخن فقط دربارهٔ نی نیست.", "Âfarin. «Har kasi» neşân midahad ke soḫan faqat darbâre-ye ney nist.", "Aferin. «Her kişi» sözün yalnızca ney hakkında olmadığını gösteriyor."],
  ["Emre", "پس امشب نی می~نالد و من فقط ترجمانش هستم.", "Pas emşab ney minâlad va man faqat tarjomânaş hastam.", "O zaman bu gece ney inleyecek, ben sadece tercümanı olacağım."],
  ["Kerimî Hoca", "و یادت باشد: ترجمان خوب، کم حرف می~زند تا صدای نای شنیده شود.", "Va yâdat bâşad: tarjomân-e ḫub, kam harf mizanad tâ sedâ-ye nây şenide şavad.", "Unutma: İyi tercüman az konuşur ki neyin sesi duyulsun."]]}],
"esle": [
 ["sazlık", "نیستان"],
 ["feryat", "نفیر"],
 ["ayrılık", "فراق"],
 ["kavuşma", "وصل"],
 ["iştiyak", "اشتیاق"],
 ["yazım (nüsha)", "ضبط"]],
"okuma": {"baslik": "نی~نامه و سنت شرح مثنوی", "baslikTr": "Neynâme ve Mesnevî Şerh Geleneği", "paragraflar": [
 ["مثنوی مولوی شش دفتر دارد و شمار بیت~هایش در نسخه~ها یکسان نیست؛ نزدیک به بیست و پنج هزار و هفتصد بیت. وزن آن رمل است: فاعلاتن فاعلاتن فاعلن. هجده بیت نخست دفتر اول را نی~نامه می~نامند. در این بیت~ها نی از جدایی خود از نیستان می~نالد، و بسیاری از شارحان این نی را رمز انسانی دانسته~اند که از اصل خویش جدا افتاده و در اشتیاق بازگشت می~سوزد. از همین رو نی~نامه را خلاصهٔ اندیشه~های عرفانی کل کتاب شمرده~اند.",
  "Mevlevî'nin Mesnevî'si altı defterdir ve beyit sayısı nüshalarda aynı değildir; yaklaşık yirmi beş bin yedi yüz beyit. Vezni remeldir: fâilâtün fâilâtün fâilün. Birinci defterin ilk on sekiz beytine Neynâme denir. Bu beyitlerde ney sazlıktan ayrılışından inler; şârihlerin çoğu bu neyi aslından ayrı düşmüş ve dönüş iştiyakıyla yanan insanın simgesi saymıştır. Bu yüzden Neynâme bütün kitabın tasavvufi düşüncelerinin özeti sayılmıştır."],
 ["متن مثنوی در نسخه~ها گاهی فرق می~کند، حتی در نخستین بیت. در تصحیح~هایی که بر نسخهٔ قونیه به تاریخ ۶۷۷ تکیه دارند، بیت نخست چنین است: «بشنو این نی چون شکایت می~کند / از جدایی~ها حکایت می~کند». در برخی چاپ~های رایج، ضبط دیگری آمده: «بشنو از نی چون حکایت می~کند / از جدایی~ها شکایت می~کند». نسخهٔ قونیه اساس تصحیح~های پس از نیکلسون است؛ زیرا به گفتهٔ کاتبش از روی نسخه~ای نوشته شده که در حضور مولانا و حسام~الدین چلبی و سلطان ولد بازخوانی شده بود. نسخه~شناسی به شارح می~آموزد که پیش از معنا کردن، بداند کدام متن را معنا می~کند.",
  "Mesnevî'nin metni nüshalarda bazen farklıdır, hatta ilk beyitte bile. 677 tarihli Konya nüshasına dayanan tashihlerde ilk beyit böyledir. Bazı yaygın baskılarda başka bir yazım geçer. Konya nüshası Nicholson'dan sonraki tashihlerin esasıdır; çünkü kâtibine göre Mevlânâ, Hüsâmeddin Çelebi ve Sultan Veled'in huzurunda okunup gözden geçirilmiş bir nüshadan yazılmıştır. Nüshacılık şârihe, anlamlandırmadan önce hangi metni anlamlandırdığını bilmeyi öğretir."],
 ["در سرزمین عثمانی، سنت شرح مثنوی بسیار پربار بود. شرح اسماعیل رسوخی انقروی، به نام مجموعة اللطائف، در هفت جلد، معتبرترین شرح ترکی به شمار می~آید. ساری عبدالله افندی و عابدین پاشا تنها دفتر اول را شرح کردند. در دوران جدید، طاهرالمولوی شرحی نوشت که شفیق جان آن را تمام کرد، و احمد عونی قونوک شرحی کامل به پایان رساند. این همه شرح نشان می~دهد که زبان سادهٔ مثنوی، معنایی لایه~لایه دارد که هر نسل باید از نو آن را بخواند و با زبان خود شرح کند.",
  "Osmanlı diyarında Mesnevî şerh geleneği çok verimliydi. İsmâil Rusûhî Ankaravî'nin Mecmûatü'l-letâif adlı yedi ciltlik şerhi en muteber Türkçe şerh sayılır. Sarı Abdullah Efendi ile Âbidin Paşa yalnızca birinci defteri şerh etti. Yeni dönemde Tâhirülmevlevî bir şerh yazdı ve onu Şefik Can tamamladı; Ahmed Avni Konuk da tam bir şerh bitirdi. Bu kadar şerh, Mesnevî'nin sade dilinin, her neslin yeniden okuyup kendi diliyle şerh etmesi gereken katman katman bir anlam taşıdığını gösterir."]],
 "sorular": [
  {"s": "مثنوی چند دفتر دارد؟", "tr": "Mesnevî kaç defterdir?", "c": ["شش", "هشت", "چهل و چهار"], "d": 0},
  {"s": "هجده بیت نخست را چه می~نامند؟", "tr": "İlk on sekiz beyte ne denir?", "c": ["نی~نامه", "شاهنامه", "دیباچه"], "d": 0},
  {"s": "بسیاری از شارحان نی را رمز چه دانسته~اند؟", "tr": "Şârihlerin çoğu neyi neyin simgesi saymıştır?", "c": ["انسانی که از اصل خویش جدا افتاده", "پادشاهی ستمگر", "شهر قونیه"], "d": 0},
  {"s": "چرا نسخهٔ قونیه اهمیت دارد؟", "tr": "Konya nüshası neden önemlidir?", "c": ["چون به گفتهٔ کاتبش از نسخه~ای بازخوانی~شده در حضور مولانا نوشته شده", "چون از همه کوتاه~تر است", "چون به ترکی است"], "d": 0},
  {"s": "معتبرترین شرح ترکی مثنوی از کیست؟", "tr": "Mesnevî'nin en muteber Türkçe şerhi kimindir?", "c": ["اسماعیل انقروی", "سودی بوسنوی", "سروری"], "d": 0}]},
"kur": [
 {"tr": "Dinle bu ney nasıl şikâyet ediyor.", "parca": ["بشنو", "این نی", "چون", "شکایت می~کند"], "sahte": ["چرا", "حکایت نکرد"]},
 {"tr": "Ayrılıktan parça parça olmuş bir göğüs isterim.", "parca": ["سینه", "خواهم", "شرحه~شرحه", "از فراق"], "sahte": ["از وصل", "شرح~شرح"]},
 {"tr": "Aslından uzak kalan herkes vuslat zamanını yeniden arar.", "parca": ["هر کسی کو", "دور ماند از اصل خویش", "باز جوید", "روزگار وصل خویش"], "sahte": ["نزدیک ماند", "روزگار فراق"]},
 {"tr": "Mesnevî remel vezniyle söylenmiştir.", "parca": ["مثنوی", "در وزن", "رمل", "سروده شده است."], "sahte": ["متقارب", "نوشته نشد."]}],
"kelimeler": [
 {"k": "نیستان", "ok": "neyestân", "t": "isim", "tr": "sazlık, kamışlık", "tanim": "جایی که نی بسیار می~روید.", "tanimTr": "Çok kamış biten yer.", "ornek": "کنار رود، نیستانی بزرگ بود.", "ornekOk": "Kenâr-e rud, neyestâni bozorg bud.", "ornekTr": "Nehrin kenarında büyük bir sazlık vardı.", "bicim": ["نیستان", "نیستانی"]},
 {"k": "نفیر", "ok": "nafir", "t": "isim", "tr": "feryat, inilti; boru sesi", "tanim": "فریاد و نالهٔ بلند؛ همچنین صدای شیپور.", "tanimTr": "Yüksek feryat ve inilti; ayrıca boru sesi.", "ornek": "نفیر باد در کوه می~پیچید.", "ornekOk": "Nafir-e bâd dar kuh mipiçid.", "ornekTr": "Rüzgârın uğultusu dağda yankılanıyordu.", "bicim": ["نفیر", "نفیرم"]},
 {"k": "نالیدن", "ok": "nâlidan", "t": "fiil", "tr": "inlemek, sızlanmak", "tanim": "از درد یا غم صدای ناله درآوردن؛ شکایت کردن.", "tanimTr": "Acıdan ya da kederden inilti çıkarmak; şikâyet etmek.", "ornek": "بیمار تمام شب می~نالید.", "ornekOk": "Bimâr tamâm-e şab minâlid.", "ornekTr": "Hasta bütün gece inledi.", "bicim": ["نالیدن", "نالیده~اند", "می~نالد", "می~نالید"]},
 {"k": "شرحه", "ok": "şarhe", "t": "isim", "tr": "parça, dilim", "tanim": "پاره و تکهٔ باریک از گوشت یا چیزی دیگر؛ شرحه~شرحه یعنی پاره~پاره.", "tanimTr": "Etten ya da başka şeyden ince parça; şerha şerha: paramparça.", "ornek": "دلش از غم شرحه~شرحه بود.", "ornekOk": "Delaş az qam şarhe-şarhe bud.", "ornekTr": "Kalbi kederden paramparçaydı.", "bicim": ["شرحه", "شرحه~شرحه"]},
 {"k": "فراق", "ok": "farâq", "t": "isim", "tr": "firak, ayrılık", "tanim": "جدایی از یار یا از جایی دوست~داشتنی.", "tanimTr": "Sevgiliden ya da sevilen bir yerden ayrılık.", "ornek": "شعرهایش پر از درد فراق است.", "ornekOk": "Şe'rhâyaş por az dard-e farâq ast.", "ornekTr": "Şiirleri ayrılık acısıyla dolu."},
 {"k": "اشتیاق", "ok": "eştiyâq", "t": "isim", "tr": "iştiyak, özlem, şevk", "tanim": "آرزوی شدید و سوزان برای رسیدن به چیزی یا کسی.", "tanimTr": "Bir şeye ya da birine ulaşmak için şiddetli ve yakıcı arzu.", "ornek": "با اشتیاق منتظر دیدارت هستیم.", "ornekOk": "Bâ eştiyâq montazer-e didârat hastim.", "ornekTr": "Görüşmemizi şevkle bekliyoruz."},
 {"k": "اصل", "ok": "asl", "t": "isim", "tr": "asıl, kök; ilke", "tanim": "ریشه و سرچشمهٔ چیزی؛ همچنین قاعدهٔ بنیادی.", "tanimTr": "Bir şeyin kökü ve kaynağı; ayrıca temel kural.", "ornek": "اصل این واژه عربی است.", "ornekOk": "Asl-e in vâje arabi ast.", "ornekTr": "Bu kelimenin aslı Arapçadır.", "bicim": ["اصل", "اصلش"]},
 {"k": "وصل", "ok": "vasl", "t": "isim", "tr": "vuslat, kavuşma; bağlantı", "tanim": "رسیدن به یار؛ در زبان امروز همچنین پیوستن و اتصال.", "tanimTr": "Sevgiliye kavuşma; bugünkü dilde ayrıca bağlama, bağlantı.", "ornek": "اینترنت دوباره وصل شد.", "ornekOk": "Enternet dobâre vasl şod.", "ornekTr": "İnternet yeniden bağlandı."},
 {"k": "جدایی", "ok": "jodâyi", "t": "isim", "tr": "ayrılık", "tanim": "دور شدن دو کس یا دو چیز از هم.", "tanimTr": "İki kişinin ya da iki şeyin birbirinden uzaklaşması.", "ornek": "جدایی از خانواده برایش سخت بود.", "ornekOk": "Jodâyi az ḫânevâde barâyaş saḫt bud.", "ornekTr": "Aileden ayrılık ona zor geldi.", "bicim": ["جدایی", "جدایی~ها"]},
 {"k": "نی~نامه", "ok": "Neynâme", "t": "isim", "tr": "Neynâme", "tanim": "نام هجده بیت آغازین مثنوی که با شکایت نی آغاز می~شود.", "tanimTr": "Neyin şikâyetiyle başlayan Mesnevî'nin ilk on sekiz beytinin adı.", "ornek": "نی~نامه را بسیاری از بر دارند.", "ornekOk": "Neynâme râ besyâri az bar dârand.", "ornekTr": "Neynâme'yi pek çok kişi ezbere bilir."},
 {"k": "ناله", "ok": "nâle", "t": "isim", "tr": "inilti, feryat", "tanim": "صدایی که از درد یا اندوه برمی~آید.", "tanimTr": "Acıdan ya da kederden çıkan ses.", "ornek": "نالهٔ نی دل همه را لرزاند.", "ornekOk": "Nâle-ye ney del-e hame râ larzând.", "ornekTr": "Neyin iniltisi herkesin kalbini titretti.", "bicim": ["ناله", "نالهٔ", "ناله~اش"]},
 {"k": "نای", "ok": "nây", "t": "isim", "tr": "ney; boğaz (eski)", "tanim": "همان نی، سازی بادی؛ در زبان کهن همچنین به معنای گلو.", "tanimTr": "Ney, nefesli bir çalgı; eski dilde ayrıca boğaz anlamında.", "ornek": "صدای نای از دور می~آمد.", "ornekOk": "Sedâ-ye nây az dur miâmad.", "ornekTr": "Ney sesi uzaktan geliyordu."},
 {"k": "سینه", "ok": "sine", "t": "isim", "tr": "göğüs, sine", "tanim": "بخش جلوی بدن میان گردن و شکم؛ در شعر جایگاه دل و راز.", "tanimTr": "Bedenin boyunla karın arasındaki ön kısmı; şiirde gönlün ve sırrın yeri.", "ornek": "دستش را روی سینه گذاشت و سلام کرد.", "ornekOk": "Dastaş râ ru-ye sine gozâşt va salâm kard.", "ornekTr": "Elini göğsüne koyup selam verdi.", "bicim": ["سینه", "سینهٔ", "سینه~ای", "سینه~ام"]},
 {"k": "بریدن", "ok": "boridan", "t": "fiil", "tr": "kesmek; kopmak", "tanim": "با ابزار تیز جدا کردن؛ همچنین قطع رابطه کردن.", "tanimTr": "Keskin bir aletle ayırmak; ayrıca ilişkiyi kesmek.", "ornek": "نان را با چاقو برید.", "ornekOk": "Nân râ bâ çâqu borid.", "ornekTr": "Ekmeği bıçakla kesti.", "bicim": ["بریدن", "بریده~اند", "ببریده~اند", "برید"]},
 {"k": "هجران", "ok": "hejrân", "t": "isim", "tr": "hicran, ayrılık acısı", "tanim": "دوری از یار و رنج آن.", "tanimTr": "Sevgiliden uzaklık ve onun acısı.", "ornek": "شب~های هجران دراز است.", "ornekOk": "Şabhâ-ye hejrân derâz ast.", "ornekTr": "Hicran geceleri uzundur."},
 {"k": "دلتنگی", "ok": "deltangi", "t": "isim", "tr": "özlem, hasret, iç sıkıntısı", "tanim": "اندوه ناشی از دوری کسی یا جایی؛ گرفتگی دل.", "tanimTr": "Birinden ya da bir yerden uzaklığın verdiği hüzün; içi daralma.", "ornek": "دلتنگی خانه را در غربت فهمیدم.", "ornekOk": "Deltangi-ye ḫâne râ dar qorbat fahmidam.", "ornekTr": "Ev özlemini gurbette anladım.", "bicim": ["دلتنگی", "دلتنگی~اش"]},
 {"k": "نسخه~شناسی", "ok": "nosḫeşenâsi", "t": "isim", "tr": "nüshacılık, kodikoloji", "tanim": "دانش شناختن و سنجیدن نسخه~های خطی.", "tanimTr": "El yazması nüshaları tanıma ve karşılaştırma bilgisi.", "ornek": "او استاد نسخه~شناسی است.", "ornekOk": "U ostâd-e nosḫeşenâsi ast.", "ornekTr": "O, nüshacılık hocasıdır."},
 {"k": "ضبط", "ok": "zabt", "t": "isim", "tr": "kayıt; (metin) yazım, rivayet", "tanim": "ثبت و نگه داشتن؛ در تصحیح متن، صورتی که یک نسخه از واژه یا بیت دارد؛ همچنین ضبط صدا.", "tanimTr": "Kaydetme; metin tenkidinde bir nüshanın bir kelime ya da beyit için verdiği biçim; ayrıca ses kaydı.", "ornek": "گفت~وگو را ضبط کردیم.", "ornekOk": "Goftogu râ zabt kardim.", "ornekTr": "Konuşmayı kaydettik.", "bicim": ["ضبط", "ضبطِ"]},
 {"k": "رمل", "ok": "ramal", "t": "isim", "tr": "remel (aruz bahri)", "tanim": "یکی از بحرهای عروض بر پایهٔ «فاعلاتن».", "tanimTr": "«Fâilâtün» temelli aruz bahirlerinden biri.", "ornek": "این غزل در بحر رمل است.", "ornekOk": "In qazal dar bahr-e ramal ast.", "ornekTr": "Bu gazel remel bahrindedir."},
 {"k": "مولوی", "ok": "Mowlavi", "t": "isim", "tr": "Mevlevî; (İran'da) Mevlânâ", "tanim": "در ایران نامی برای جلال~الدین محمد بلخی؛ همچنین منسوب به طریقت او.", "tanimTr": "İran'da Celâleddin Muhammed Belhî için bir ad; ayrıca onun tarikatına mensup.", "ornek": "مثنوی مولوی را به~آرامی بخوان.", "ornekOk": "Masnavi-ye Mowlavi râ be-ârâmi beḫân.", "ornekTr": "Mevlânâ'nın Mesnevî'sini yavaş yavaş oku."}],
"hikaye": {"baslik": "شبی که نی شرح داد", "baslikTr": "Neyin Şerh Ettiği Gece", "paragraflar": [
 ["دانشکده شب فرهنگی داشت و کاوه قرار بود نی بزند. از امره خواست پیش از نواختن، چند بیت از نی~نامه را شرح دهد. امره پذیرفت و گفت: «چهار بیت اول بس است؛ مولوی همه چیز را در همین چهار بیت گفته.» آن هفته هر شب نشست و شرح~ها را خواند، از اسماعیل انقروی تا احمد عونی قونوک، و یادداشت برداشت. حتی وزن بیت~ها را هم تمرین کرد تا آهنگ رمل در خواندنش بماند.",
  "Fakültenin bir kültür gecesi vardı ve Kâve ney çalacaktı. Emre'den çalmadan önce Neynâme'den birkaç beyit şerh etmesini istedi. Emre kabul etti ve dedi ki: «İlk dört beyit yeter; Mevlânâ her şeyi bu dört beyitte söylemiş.» O hafta her gece oturup İsmâil Ankaravî'den Ahmed Avni Konuk'a kadar şerhleri okudu ve not aldı. Okuyuşunda remelin ahengi kalsın diye beyitlerin veznini bile çalıştı."],
 ["نخستین مشکل از همان بیت اول پیدا شد. کاوه گفت: «من همیشه می~خواندم بشنو از نی چون حکایت می~کند.» امره توضیح داد که در تصحیح~هایی که بر نسخهٔ قونیه به تاریخ ۶۷۷ تکیه دارند، «بشنو این نی چون شکایت می~کند» آمده است، و ضبط دیگر در برخی چاپ~های رایج دیده می~شود. گفت: «من ضبط قونیه را می~خوانم و در شرح هم می~گویم که ضبط دیگری هست. نسخه~شناسی بخشی از امانت است.»",
  "İlk sorun daha ilk beyitte çıktı. Kâve dedi ki: «Ben hep ‘beşnev ez ney çun hikâyet mî-koned’ diye okurdum.» Emre, 677 tarihli Konya nüshasına dayanan tashihlerde «beşnev în ney çun şikâyet mî-koned» geçtiğini, öbür yazımın bazı yaygın baskılarda görüldüğünü açıkladı. Dedi ki: «Ben Konya yazımını okuyacağım ve şerhte başka bir yazım olduğunu da söyleyeceğim. Nüshacılık emanetin bir parçasıdır.»"],
 ["شب برنامه، تالار پر بود. امره بیت اول را خواند و گفت: «چون در اینجا یعنی چگونه. بشنو این نی چگونه شکایت می~کند و از جدایی~ها حکایت می~کند.» سپس بیت دوم را خواند: «کز نیستان تا مرا ببریده~اند / در نفیرم مرد و زن نالیده~اند.» توضیح داد که «کز» یعنی «که از» و «تا» یعنی «از وقتی که»؛ و نفیر یعنی ناله و فریاد بلند. «از وقتی مرا از نیستان بریده~اند، مرد و زن با نالهٔ من نالیده~اند.»",
  "Program gecesi salon doluydu. Emre ilk beyti okudu ve dedi ki: «Çun burada ‘nasıl’ demek. Dinle bu ney nasıl şikâyet ediyor, ayrılıklardan hikâye ediyor.» Sonra ikinci beyti okudu. «Kez»in «ke ez», «tâ»nın «-dığından beri» demek olduğunu, nefîrin inilti ve yüksek feryat olduğunu açıkladı. «Beni sazlıktan kestiklerinden beri kadın erkek benim iniltimle inledi.»"],
 ["بیت سوم را با آرامی خواند: «سینه خواهم شرحه~شرحه از فراق / تا بگویم شرح درد اشتیاق.» گفت: «به این دو واژه گوش کنید: شرحه و شرح. شرحه یعنی پاره، شرح یعنی توضیح. مولوی می~گوید فقط سینه~ای که از فراق پاره~پاره شده باشد، می~تواند درد اشتیاق را شرح دهد. شاید برای همین است که هیچ شرحی بر مثنوی کامل نیست؛ ما شارحان، سینه~های پاره~پاره نداریم!» تالار خندید.",
  "Üçüncü beyti yavaşça okudu ve dedi ki: «Şu iki kelimeyi dinleyin: şerha ve şerh. Şerha parça, şerh açıklama demek. Mevlânâ diyor ki iştiyak derdini ancak ayrılıktan paramparça olmuş bir göğüs şerh edebilir. Belki de bu yüzden Mesnevî'ye yazılmış hiçbir şerh tam değildir; biz şârihlerin paramparça göğüsleri yok!» Salon güldü."],
 ["سپس بیت چهارم را خواند: «هر کسی کو دور ماند از اصل خویش / باز جوید روزگار وصل خویش.» گفت که «کو» یعنی «که او» و «باز جوید» یعنی «دوباره می~جوید». افزود: «بیشتر شارحان، نی را رمز انسانی دانسته~اند که از اصل خود جدا افتاده و در هجران، دلتنگی وصل را دارد. این برداشت شارحان است؛ اما واژهٔ هر کسی در همین بیت نشان می~دهد که سخن فقط دربارهٔ یک ساز نیست.»",
  "Sonra dördüncü beyti okudu. «Kû»nun «ke û», «bâz cûyed»in «yeniden arar» demek olduğunu söyledi. Ekledi: «Şârihlerin çoğu neyi aslından ayrı düşmüş ve hicranda vuslat özlemi çeken insanın simgesi saymıştır. Bu şârihlerin yorumudur; ama bu beyitteki ‘her kişi’ kelimesi sözün yalnızca bir çalgı hakkında olmadığını gösteriyor.»"],
 ["آنگاه امره ساکت شد و کاوه نی را به لب برد. صدای نای در تالار پیچید؛ آرام، بلند، و گاه شکسته. کسی سخنی نگفت. امره به یاد سخن استاد کریمی افتاد: «ترجمان خوب کم حرف می~زند تا صدای نای شنیده شود.» فهمید که بهترین شرح بیت سوم، همین ناله بود؛ صدایی که از سینه~ای چوبی، شرحه~شرحه از فراق نیستان، بیرون می~آمد.",
  "Sonra Emre sustu ve Kâve neyi dudaklarına götürdü. Neyin sesi salonda yankılandı; yumuşak, yüksek ve bazen kırık. Kimse bir şey söylemedi. Emre, Kerimî Hoca'nın «İyi tercüman az konuşur ki neyin sesi duyulsun» sözünü hatırladı. Üçüncü beytin en iyi şerhinin bu inilti olduğunu anladı; sazlığın ayrılığından paramparça olmuş tahta bir göğüsten çıkan bir ses."],
 ["پس از برنامه، دانشجویی جوان نزد امره آمد و پرسید: «چرا مثنوی این همه شرح دارد؟ زبانش که ساده است.» امره گفت: «زبانش ساده است، اما معنایش لایه~لایه. اسماعیل انقروی هفت جلد نوشت و هنوز کسانی پس از او شرح نوشتند. هر نسل نی~نامه را از نو می~شنود.» دانشجو پرسید از کجا شروع کند. امره گفت: «از همین چهار بیت؛ اما اول، بپرس کدام ضبط را می~خوانی.»",
  "Programdan sonra genç bir öğrenci Emre'ye gelip sordu: «Mesnevî'nin neden bu kadar şerhi var? Dili sade ya.» Emre dedi ki: «Dili sade ama anlamı katman katman. İsmâil Ankaravî yedi cilt yazdı ve ondan sonra da şerh yazanlar oldu. Her nesil Neynâme'yi yeniden duyar.» Öğrenci nereden başlayacağını sordu. Emre dedi ki: «Bu dört beyitten; ama önce hangi yazımı okuduğunu sor.»"],
 ["آن شب، امره در دفترش نوشت: «امروز دو چیز آموختم. یکی اینکه شرح، پیش از معنا، به متن درست نیاز دارد؛ نسخه~شناسی، نخستین پلهٔ شرح است. دیگر اینکه شرح، هرچقدر هم خوب باشد، جای خود متن را نمی~گیرد. امشب ده دقیقه سخن گفتم و نی سه دقیقه نالید؛ اما مردم آن سه دقیقه را به خاطر خواهند سپرد.»",
  "O gece Emre defterine şunu yazdı: «Bugün iki şey öğrendim. Biri, şerhin anlamdan önce doğru metne ihtiyaç duyduğu; nüshacılık şerhin ilk basamağıdır. Diğeri, şerh ne kadar iyi olursa olsun metnin kendisinin yerini tutmadığı. Bu gece on dakika konuştum, ney üç dakika inledi; ama insanlar o üç dakikayı hatırlayacak.»"]],
 "sorular": [
  {"s": "کاوه از امره چه خواست؟", "tr": "Kâve Emre'den ne istedi?", "c": ["پیش از نی زدن، چند بیت از نی~نامه را شرح دهد", "نی بزند", "شعری تازه بسراید"], "d": 0},
  {"s": "امره کدام ضبط بیت اول را خواند؟", "tr": "Emre ilk beytin hangi yazımını okudu?", "c": ["ضبط نسخهٔ قونیه: بشنو این نی", "بشنو از نی", "هر دو را با هم"], "d": 0},
  {"s": "«کز» در بیت دوم یعنی چه؟", "tr": "İkinci beyitteki «kez» ne demek?", "c": ["که از", "که او", "کجا"], "d": 0},
  {"s": "فرق «شرحه» و «شرح» چیست؟", "tr": "«Şerha» ile «şerh» arasındaki fark nedir?", "c": ["شرحه یعنی پاره، شرح یعنی توضیح", "هر دو یعنی توضیح", "شرحه یعنی شعر"], "d": 0},
  {"s": "کدام واژه در بیت چهارم نشان می~دهد سخن فقط دربارهٔ نی نیست؟", "tr": "Dördüncü beyitte hangi kelime sözün yalnızca ney hakkında olmadığını gösterir?", "c": ["هر کسی", "روزگار", "باز"], "d": 0},
  {"s": "به نظر امره بهترین شرح بیت سوم چه بود؟", "tr": "Emre'ye göre üçüncü beytin en iyi şerhi neydi?", "c": ["نالهٔ نی کاوه", "شرح انقروی", "سخنرانی خودش"], "d": 0},
  {"s": "امره به دانشجوی جوان چه توصیه کرد؟", "tr": "Emre genç öğrenciye ne tavsiye etti?", "c": ["از چهار بیت اول شروع کند و اول بپرسد کدام ضبط را می~خواند", "شرح~ها را نخواند", "فقط نی یاد بگیرد"], "d": 0}],
 "ozet": {"tr": "Kâve'nin ney çaldığı kültür gecesinde Emre Neynâme'nin ilk dört beytini Konya nüshası yazımıyla şerh etti; kaynaştırmaları, «şerha / şerh» cinasını ve «her kişi»nin anlamını gösterdi; neyin iniltisinin en iyi şerh olduğunu ve şerhin metnin yerini tutmadığını anladı.", "parca": ["امره در شب نی کاوه", "چهار بیت نخست نی~نامه را با ضبط قونیه شرح کرد،", "جناس شرحه و شرح را نشان داد", "و دریافت که نالهٔ نی بهترین شرح است", "و شرح جای متن را نمی~گیرد."], "sahte": ["امره نی زد و کاوه شرح داد", "امره گفت نسخه~ها هیچ فرقی ندارند"]}}
}

if __name__ == "__main__":
    yaz(U)
