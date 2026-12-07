# B2 Ünite 15 — Hukuka Giriş (resmî/hukuki dil: مقرر است، موظف/مکلف است، ممنوع/مجاز است، لازم‌الاجرا، مگر آنکه، در صورتی که، به موجبِ/طبقِ، نمودن/گردیدن/می‌باشد، اعم از، کلیه، مذکور، تبصره)
# Kaynak kontrolü (madde metinleri kaynaktan aynen alındı; fa.wikisource «قانون مدنی/مقدمه», ekhtebar.ir, mizanonline.ir, edalatsara.com):
#   İran Medenî Kanunu md. 1: Cumhurbaşkanı onaylanan kanunu beş gün içinde imzalar; «روزنامه رسمی موظف است ظرف مدت ۷۲ ساعت پس از ابلاغ منتشر نماید».
#   md. 2 (1348/08/29 değişikliği): «قوانین پانزده روز پس از انتشار در سراسر کشور لازم‌الاجرا است مگر آنکه در خود قانون ترتیب خاصی برای موقع اجرا مقرر شده باشد.»
#   md. 3: «انتشار قوانین باید در روزنامه رسمی به عمل آید.»
#   md. 4: «اثر قانون نسبت به آتیه است و قانون نسبت به ماقبل خود اثر ندارد مگر اینکه در خود قانون، مقررات خاصی نسبت به این موضوع اتخاذ شده باشد.»
#   md. 5: «کلیه سکنه ایران اعم از اتباع داخله و خارجه مطیع قوانین ایران خواهند بود مگر در مواردی که قانون استثنا کرده باشد.»
#   md. 10: «قراردادهای خصوصی نسبت به کسانی که آن را منعقد نموده‌اند در صورتی که مخالف صریح قانون نباشد نافذ است.»
#   Anayasa md. 30: «دولت موظف است وسایل آموزش و پرورش رایگان را برای همه ملت تا پایان دوره متوسطه فراهم سازد و وسایل تحصیلات عالی را تا سر حد خودکفایی کشور به طور رایگان گسترش دهد.»
#   Medenî Kanun İslam hukukuna, özellikle İmâmiyye fıkhına dayanır; Fransız ve kısmen Belçika medenî kanunlarından etkilenmiştir (mizanonline). Mâide 1 «أَوْفُوا بِالْعُقُودِ».
#   Hikâyedeki kira sözleşmesi maddeleri kurgudur; İran kira kanunu hakkında hüküm verilmedi.
# Çalıştır: python3 tools/farsca/b2_15.py  →  data/farsca-ders/b2-15.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "b2-15",
"giris": {"baslik": "Kanunun Dili", "cumleler": [
 ["قوانین پانزده روز پس از انتشار در سراسر کشور لازم~الاجرا است.", "Qavânin pânzdah ruz pas az enteşâr dar sarâsar-e keşvar lâzemo'l-ecrâ ast.", "Kanunlar yayımlandıktan on beş gün sonra bütün ülkede yürürlüğe girer."],
 ["این جمله از مادهٔ ۲ قانون مدنی ایران است.", "In comle az mâdde-ye do-ye qânun-e madani-ye Irân ast.", "Bu cümle İran Medenî Kanunu'nun 2. maddesindendir."],
 ["زبان قانون رسمی و دقیق است و با زبان کوچه فرق دارد.", "Zabân-e qânun rasmi va daqiq ast va bâ zabân-e kuçe farq dârad.", "Kanunun dili resmî ve kesindir, sokak dilinden farklıdır."],
 ["در قانون به جای «باید» می~گویند «موظف است» یا «مکلف است».", "Dar qânun be câ-ye «bâyad» miguyand «movazzaf ast» yâ «mokallaf ast».", "Kanunda «-meli» yerine «yükümlüdür» ya da «mükelleftir» denir."],
 ["به جای «کرد» می~نویسند «نمود» و به جای «شد»، «گردید».", "Be câ-ye «kard» minevisand «nemud» va be câ-ye «şod», «gardid».", "«Kard» yerine «nemud», «şod» yerine «gardid» yazılır."],
 ["قرآن می~فرماید: «أَوْفُوا بِالْعُقُودِ»؛ به پیمان~ها وفا کنید.", "Qor'ân mifarmâyad: «Owfu bi'l-oqud»; be peymânhâ vafâ konid.", "Kur'an buyurur: «Akitlerinizi yerine getirin.»"]]},
"gramer": {
 "baslik": "Resmî ve Hukuki Dil",
 "aciklama": "Kanun, yönetmelik, sözleşme ve resmî yazışmaların kendine has kalıpları vardır. Bu kalıplar günlük dilde pek kullanılmaz ama okumada çok sık karşınıza çıkar.<br><br><b>1. Yükümlülük:</b> <span class='fa'>موظف است</span> / <span class='fa'>مکلف است</span> + <span class='fa'>که</span> + istek kipi ya da mastar: <span class='fa'>دولت موظف است … فراهم سازد</span> (devlet … sağlamakla yükümlüdür).<br><b>2. Yasak ve izin:</b> <span class='fa'>… ممنوع است</span> (yasaktır), <span class='fa'>… مجاز است / مجاز نیست</span> (serbesttir / serbest değildir), <span class='fa'>حق ندارد</span> (hakkı yoktur).<br><b>3. Hüküm koyma:</b> <span class='fa'>مقرر است</span> / <span class='fa'>مقرر شده است</span> (öngörülmüştür, kararlaştırılmıştır), <span class='fa'>لازم~الاجرا است</span> (yürürlüktedir, uygulanması zorunludur), <span class='fa'>نافذ است</span> (geçerlidir).<br><b>4. Koşul ve istisna:</b> <span class='fa'>در صورتی که …</span> (… takdirde), <span class='fa'>مگر آنکه / مگر اینکه …</span> (… olmadıkça), <span class='fa'>مگر در مواردی که …</span> (… hâller dışında), <span class='fa'>به استثنای …</span>.<br><b>5. Dayanak:</b> <span class='fa'>به موجبِ</span>، <span class='fa'>طبقِ</span>، <span class='fa'>مطابقِ</span>، <span class='fa'>برابرِ</span> + <span class='fa'>مادهٔ …</span> (… maddesi uyarınca).<br><b>6. Resmî fiiller:</b> <span class='fa'>کردن ← نمودن</span> (<span class='fa'>منتشر نماید</span>), <span class='fa'>شدن ← گردیدن</span> (<span class='fa'>تصویب گردید</span>), <span class='fa'>است ← می~باشد</span>, <span class='fa'>به عمل آمدن</span>.<br><b>7. Resmî kelimeler:</b> <span class='fa'>کلیه</span> (bütün), <span class='fa'>اعم از … و …</span> (… olsun … olsun), <span class='fa'>مذکور / مزبور</span> (adı geçen), <span class='fa'>ظرف مدتِ</span> (… süresi içinde), <span class='fa'>ذیل / فوق</span> (aşağıdaki / yukarıdaki), <span class='fa'>تبصره</span> (madde altındaki not, fıkra).",
 "tablolar": [
  {"baslik": "Günlük dil → hukuk dili", "satirlar": [
   ["Günlük", "Resmî", "Türkçe"],
   ["باید بدهد", "موظف است بپردازد", "ödemekle yükümlüdür"],
   ["نباید …", "… ممنوع است", "… yasaktır"],
   ["می~تواند", "مجاز است / حق دارد", "yetkilidir / hakkı vardır"],
   ["همهٔ", "کلیهٔ", "bütün"],
   ["چاپ کرد", "منتشر نمود", "yayımladı"],
   ["قبول شد", "تصویب گردید", "kabul edildi"],
   ["این است", "این می~باشد", "budur"]],
   "renk": ["", "o", ""]},
  {"baslik": "Bir maddenin parçaları", "satirlar": [
   ["Parça", "Örnek", "İşlev"],
   ["Hüküm", "قوانین … لازم~الاجرا است", "kural"],
   ["Süre", "پانزده روز پس از انتشار", "zaman"],
   ["Kapsam", "در سراسر کشور", "yer"],
   ["İstisna", "مگر آنکه در خود قانون …", "ayrık durum"],
   ["Tabsıre", "تبصره ـ …", "ek not"]],
   "renk": ["o", "", ""]}],
 "kartBaslik": "Hukuk Kalıpları (dokun, dinle)",
 "kartlar": [
  ["موظف است", "yükümlüdür", "موظف است"],
  ["ممنوع است", "yasaktır", "ممنوع است"],
  ["مجاز نیست", "izin verilmez", "مجاز نیست"],
  ["لازم~الاجرا", "yürürlükte", "لازم~الاجرا"],
  ["مگر آنکه", "… olmadıkça", "مگر آنکه"],
  ["به موجب مادهٔ ۱۰", "10. madde uyarınca", "به موجب مادهٔ ده"],
  ["کلیهٔ سکنه", "bütün sakinler", "کلیهٔ سکنه"]],
 "notlar": [
  "<b>Kanun mu, kaide mi?</b> <span class='fa'>قانون</span> Yunanca <i>kanon</i>'dan Arapçaya, oradan Farsçaya ve Türkçeye geçmiştir. Çoğulu <span class='fa'>قوانین</span> (B2-10'daki مفاعیل vezni).",
  "<b>Medenî Kanun:</b> İran Medenî Kanunu İslam hukukuna, özellikle İmâmiyye fıkhına dayanır; düzenlenişinde Fransız ve kısmen Belçika medenî kanunlarının etkisi vardır.",
  "<b>Söz ve akit:</b> «Ey iman edenler! Akitlerinizi yerine getirin» (<span class='fa'>يَا أَيُّهَا الَّذِينَ آمَنُوا أَوْفُوا بِالْعُقُودِ</span> — Mâide 1)."],
 "ornekler": [
  ["مستأجر موظف است اجاره~بها را تا پنجم هر ماه بپردازد.", "Mosta'cer movazzaf ast ecârebahâ râ tâ pancom-e har mâh bepardâzad.", "Kiracı kira bedelini her ayın beşine kadar ödemekle yükümlüdür."],
  ["کشیدن سیگار در فضای بسته ممنوع است.", "Kešidan-e sigâr dar fazâ-ye baste mamnu' ast.", "Kapalı alanda sigara içmek yasaktır."],
  ["ورود افراد متفرقه به آزمایشگاه مجاز نمی~باشد.", "Vorud-e afrâd-e motafarreqe be âzmâyeşgâh mocâz nemibâşad.", "İlgisiz kişilerin laboratuvara girmesine izin verilmez."],
  ["مقرر است جلسه ساعت ده صبح برگزار گردد.", "Moqarrar ast celse sâ'at-e dah-e sobh bargozâr gardad.", "Toplantının saat onda yapılması kararlaştırılmıştır."],
  ["به موجب مادهٔ ۱۰ قانون مدنی، این قرارداد نافذ است.", "Be mucab-e mâdde-ye dah-e qânun-e madani, in qarârdâd nâfez ast.", "Medenî Kanun'un 10. maddesi uyarınca bu sözleşme geçerlidir."],
  ["کلیهٔ دانشجویان، اعم از ایرانی و خارجی، مکلف به رعایت مقررات هستند.", "Kolliye-ye dâneşcuyân, a'amm az Irâni va ḫârci, mokallaf be re'âyat-e moqarrarât hastand.", "İranlı olsun yabancı olsun bütün öğrenciler kurallara uymakla mükelleftir."],
  ["قانون مزبور در سال گذشته تصویب گردید.", "Qânun-e mazbur dar sâl-e gozaşte tasvib gardid.", "Adı geçen kanun geçen yıl kabul edildi."],
  ["در صورتی که مستأجر به تعهدات خود عمل نکند، موجر حق فسخ دارد.", "Dar surati ke mosta'cer be ta'ahhodât-e ḫod amal nakonad, mucer haqq-e fasḫ dârad.", "Kiracı yükümlülüklerini yerine getirmediği takdirde kiraya verenin fesih hakkı vardır."],
  ["درخواست تمدید باید ظرف مدت یک ماه ارائه شود.", "Darḫâst-e tamdid bâyad zarf-e moddat-e yek mâh erâ'e şavad.", "Uzatma talebi bir ay içinde sunulmalıdır."],
  ["اثر قانون نسبت به آتیه است.", "Asar-e qânun nesbat be âtiye ast.", "Kanunun etkisi geleceğe yöneliktir."]]},
"bosluk": [
 {"s": "دولت ___ است وسایل آموزش رایگان را فراهم سازد.", "c": ["موظف", "ممنوع", "مجاز"], "d": 0, "tr": "Devlet ücretsiz eğitim imkânlarını sağlamakla yükümlüdür."},
 {"s": "عکس~برداری در این موزه ___ است.", "c": ["ممنوع", "موظف", "مکلف"], "d": 0, "tr": "Bu müzede fotoğraf çekmek yasaktır."},
 {"s": "قوانین پانزده روز پس از انتشار ___ است.", "c": ["لازم~الاجرا", "ممنوع~الخروج", "مجاز~نشده"], "d": 0, "tr": "Kanunlar yayımlandıktan on beş gün sonra yürürlüğe girer."},
 {"s": "این قانون در سراسر کشور اجرا می~شود، ___ در خود قانون ترتیب دیگری آمده باشد.", "c": ["مگر آنکه", "برای اینکه", "چون که"], "d": 0, "tr": "Bu kanun, kanunun kendisinde başka bir düzen öngörülmedikçe bütün ülkede uygulanır."},
 {"s": "روزنامهٔ رسمی موظف است قانون را منتشر ___.", "c": ["نماید", "نمود", "نموده بود"], "d": 0, "tr": "Resmî Gazete kanunu yayımlamakla yükümlüdür."},
 {"s": "___ سکنهٔ ایران مطیع قوانین ایران~اند.", "c": ["کلیهٔ", "هیچ", "چند"], "d": 0, "tr": "İran'ın bütün sakinleri İran kanunlarına tabidir."},
 {"s": "___ مادهٔ ۱۰، قراردادهای خصوصی نافذ است.", "c": ["به موجب", "به جای", "به خاطر اینکه"], "d": 0, "tr": "10. madde uyarınca özel sözleşmeler geçerlidir."},
 {"s": "در صورتی که موجر پول را برنگرداند، مستأجر می~تواند به ___ شکایت کند.", "c": ["دادگاه", "تبصره", "ماده"], "d": 0, "tr": "Kiraya veren parayı geri vermezse kiracı mahkemeye başvurabilir."}],
"secim": [
 {"c": ["مستأجر موظف است اجاره را بپردازد.", "مستأجر موظف است اجاره را پرداخت."], "d": 0, "neden": "موظف است + istek kipi"},
 {"c": ["قانون تصویب گردید.", "قانون تصویب گردیدند."], "d": 0, "neden": "Tekil özne → tekil fiil"},
 {"c": ["ورود ممنوع است.", "ورود ممنوع می~کند."], "d": 0, "neden": "ممنوع bir sıfattır: ممنوع است"},
 {"c": ["کلیهٔ اتباع", "کلیه~ها اتباع"], "d": 0, "neden": "کلیهٔ + isim (izafe)"},
 {"c": ["به موجب مادهٔ ۲", "به موجب از مادهٔ ۲"], "d": 0, "neden": "به موجبِ + isim, araya از girmez"},
 {"c": ["مگر آنکه خلاف آن مقرر شده باشد.", "مگر آنکه خلاف آن مقرر شده بود."], "d": 0, "neden": "مگر آنکه + istek kipi (ماضی التزامی)"},
 {"c": ["اعم از ایرانی و خارجی", "اعم ایرانی یا خارجی"], "d": 0, "neden": "Kalıp: اعم از … و …"},
 {"c": ["این قرارداد نافذ می~باشد.", "این قرارداد نافذ می~باشند."], "d": 0, "neden": "قرارداد tekil"}],
"diyaloglar": [
 {"baslik": "Kira Sözleşmesi (Emre ve Sepîde)", "durum": "Emre yurttan çıkıp küçük bir ev kiralayacak. Ali'nin hukuk okuyan kuzeni Sepîde ona sözleşmeyi okumada yardım ediyor.",
  "kisiler": {"Emre": 1, "Sepîde": 2}, "satirlar": [
  ["Emre", "سپیده خانم، این اجاره~نامه مثل شعر حافظ سخت است! «موجر موظف است…» یعنی چه؟", "Sepide ḫânom, in ecârenâme mesl-e şe'r-e Hâfez saḫt ast! «Mucer movazzaf ast…» ya'ni çe?", "Sepîde Hanım, bu kira sözleşmesi Hâfız'ın şiiri kadar zor! «Mûcir mükelleftir…» ne demek?"],
  ["Sepîde", "«موجر» کسی است که خانه را اجاره می~دهد، یعنی صاحبخانه. «موظف است» یعنی «باید».", "«Mucer» kasi ast ke ḫâne râ ecâre midahad, ya'ni sâhebḫâne. «Movazzaf ast» ya'ni «bâyad».", "«Mûcir» evi kiraya veren, yani ev sahibi. «Movazzaf ast» de «-meli» demek."],
  ["Emre", "پس «موجر موظف است ودیعه را پس از تخلیه بازگرداند» یعنی صاحبخانه باید پول پیش را برگرداند.", "Pas «mucer movazzaf ast vadi'e râ pas az taḫliye bâzgardânad» ya'ni sâhebḫâne bâyad pul-e piş râ bargardânad.", "O zaman «mûcir tahliyeden sonra depozitoyu iade etmekle yükümlüdür», ev sahibinin depozitoyu geri vermesi gerektiği demek."],
  ["Sepîde", "دقیقاً. حالا بند پنج را بخوان.", "Daqiqan. Hâlâ band-e panc râ beḫân.", "Aynen. Şimdi beşinci bendi oku."],
  ["Emre", "«نگهداری حیوانات خانگی در واحد مسکونی ممنوع می~باشد.» آخ! پس گربه نه.", "«Negahdâri-ye heyvânât-e ḫânegi dar vâhed-e maskuni mamnu' mibâşad.» Âḫ! Pas gorbe na.", "«Konut biriminde ev hayvanı beslemek yasaktır.» Eyvah! Demek kedi yok."],
  ["Sepîde", "متأسفم. «می~باشد» همان «است» است، فقط رسمی~تر.", "Mote'assefam. «Mibâşad» hamân «ast» ast, faqat rasmitar.", "Üzgünüm. «Mibâşad» da «ast» ile aynı, sadece daha resmî."],
  ["Emre", "و این تبصره چیست؟ «مگر آنکه با موافقت کتبی موجر باشد.»", "Va in tabsere çist? «Magar ânke bâ movâfeqat-e katbi-ye mucer bâşad.»", "Ya bu tabsıre ne? «Kiraya verenin yazılı onayı olmadıkça.»"],
  ["Sepîde", "پس هنوز امید هست! اگر صاحبخانه کتباً اجازه بدهد، گربه مجاز است.", "Pas hanuz omid hast! Agar sâhebḫâne katban ecâze bedahad, gorbe mocâz ast.", "Demek hâlâ umut var! Ev sahibi yazılı izin verirse kedi serbest."],
  ["Emre", "بند آخر: «در صورتی که مستأجر بیش از دو ماه اجاره~بها را نپردازد، موجر حق فسخ قرارداد را دارد.»", "Band-e âḫar: «Dar surati ke mosta'cer biş az do mâh ecârebahâ râ napardâzad, mucer haqq-e fasḫ-e qarârdâd râ dârad.»", "Son bent: «Kiracı iki aydan fazla kira bedelini ödemediği takdirde kiraya verenin sözleşmeyi feshetme hakkı vardır.»"],
  ["Sepîde", "این منصفانه است. تو هم که همیشه به موقع می~پردازی.", "In monsefâne ast. To ham ke hamiše be mowqe' mipardâzi.", "Bu insaflı. Sen de zaten hep zamanında ödüyorsun."],
  ["Emre", "یک سؤال: من خارجی~ام. این قانون~ها شامل من هم می~شود؟", "Yek so'âl: man ḫâreci-am. In qânunhâ şâmel-e man ham mişavad?", "Bir soru: Ben yabancıyım. Bu kanunlar beni de kapsıyor mu?"],
  ["Sepîde", "بله. به موجب مادهٔ ۵ قانون مدنی، کلیهٔ سکنهٔ ایران، اعم از اتباع داخله و خارجه، مطیع قوانین ایران~اند.", "Bale. Be mucab-e mâdde-ye panc-e qânun-e madani, kolliye-ye sakane-ye Irân, a'amm az atbâ'-e dâḫele va ḫârece, moti'-e qavânin-e Irân-and.", "Evet. Medenî Kanun'un 5. maddesi uyarınca, iç veya dış tabiiyetten olsun, İran'ın bütün sakinleri İran kanunlarına tabidir."],
  ["Emre", "پس من هم حق دارم و هم تکلیف.", "Pas man ham haqq dâram va ham taklif.", "Demek benim hem hakkım var hem yükümlülüğüm."],
  ["Sepîde", "آفرین! حالا امضا کن، ولی اول همه~اش را دوباره بخوان. وکیل خوب هیچ~وقت بی~خواندن امضا نمی~کند.", "Âfarin! Hâlâ emzâ kon, vali avval hameaş râ dobâre beḫân. Vakil-e ḫub hiçvaqt biḫândan emzâ nemikonad.", "Aferin! Şimdi imzala, ama önce hepsini bir daha oku. İyi bir avukat okumadan asla imza atmaz."]]},
 {"baslik": "Ev Sahibinin Teklifi (Sepîde ve Tehrânî Bey)", "durum": "Üç ay sonra ev sahibi Tehrânî Bey, sözleşme bitmeden kirayı artırmak istiyor. Sepîde Emre adına konuşuyor.",
  "kisiler": {"Sepîde": 2, "Tehrânî Bey": 3}, "satirlar": [
  ["Tehrânî Bey", "خانم، تورم زیاد شده. من از ماه بعد اجاره را سی درصد بالا می~برم.", "Ḫânom, tavarrom ziyâd şode. Man az mâh-e ba'd ecâre râ si darsad bâlâ mibaram.", "Hanımefendi, enflasyon çok arttı. Gelecek aydan itibaren kirayı yüzde otuz artırıyorum."],
  ["Sepîde", "آقای تهرانی، اوضاع را درک می~کنم. ولی در اجاره~نامه مبلغ برای یک سال مقرر شده است.", "Âqâ-ye Tehrâni, owzâ' râ dark mikonam. Vali dar ecârenâme mablaq barâ-ye yek sâl moqarrar şode ast.", "Tehrânî Bey, durumu anlıyorum. Ama kira sözleşmesinde miktar bir yıl için kararlaştırılmış."],
  ["Tehrânî Bey", "ولی خانهٔ من است! نمی~توانم قیمتش را تعیین کنم؟", "Vali ḫâne-ye man ast! Nemitavânam qeymataş râ ta'yin konam?", "Ama benim evim! Fiyatını ben belirleyemez miyim?"],
  ["Sepîde", "می~توانید، ولی برای سال بعد. به موجب مادهٔ ۱۰ قانون مدنی، قراردادی که امضا کرده~اید نافذ است.", "Mitavânid, vali barâ-ye sâl-e ba'd. Be mucab-e mâdde-ye dah-e qânun-e madani, qarârdâdi ke emzâ karde-id nâfez ast.", "Belirleyebilirsiniz, ama gelecek yıl için. Medenî Kanun'un 10. maddesi uyarınca imzaladığınız sözleşme geçerlidir."],
  ["Tehrânî Bey", "مادهٔ ده دیگر چه می~گوید؟", "Mâdde-ye dah digar çe miguyad?", "Onuncu madde de ne diyor?"],
  ["Sepîde", "«قراردادهای خصوصی نسبت به کسانی که آن را منعقد نموده~اند در صورتی که مخالف صریح قانون نباشد نافذ است.»", "«Qarârdâdhâ-ye ḫosusi nesbat be kasâni ke ân râ mon'aqed nemude-and dar surati ke moḫâlef-e sarih-e qânun nabâşad nâfez ast.»", "«Özel sözleşmeler, kanuna açıkça aykırı olmadıkça, onları akdedenler bakımından geçerlidir.»"],
  ["Tehrânî Bey", "یعنی تا آخر سال دستم بسته است؟", "Ya'ni tâ âḫar-e sâl dastam baste ast?", "Yani yıl sonuna kadar elim kolum bağlı mı?"],
  ["Sepîde", "یعنی هر دو طرف به تعهدشان پایبندند. قرآن هم می~فرماید: «أَوْفُوا بِالْعُقُودِ».", "Ya'ni har do taraf be ta'ahhodeşân pâybandand. Qor'ân ham mifarmâyad: «Owfu bi'l-oqud».", "Yani iki taraf da taahhüdüne bağlı. Kur'an da buyurur: «Akitlerinizi yerine getirin.»"],
  ["Tehrânî Bey", "(آهی می~کشد) راست می~گویید. من مرد حرفم هستم.", "(Âhi mikešad) Râst miguyid. Man mard-e harfam hastam.", "(İç çeker) Haklısınız. Ben sözümün eriyim."],
  ["Sepîde", "امره هم آدم منصفی است. برای تمدید قرارداد، پیشنهاد افزایش منطقی را حتماً می~پذیرد.", "Emre ham âdam-e monsefi ast. Barâ-ye tamdid-e qarârdâd, pişnahâd-e afzâyeş-e manteqi râ hatman mipazirad.", "Emre de insaflı biri. Sözleşmenin uzatılması için makul bir artış teklifini mutlaka kabul eder."],
  ["Tehrânî Bey", "پس برای سال بعد صحبت می~کنیم. بدون دادگاه و دعوا.", "Pas barâ-ye sâl-e ba'd sohbat mikonim. Bedun-e dâdgâh va da'vâ.", "O zaman gelecek yıl için konuşuruz. Mahkemesiz, kavgasız."],
  ["Sepîde", "بهترین راه همین است. خیلی ممنون از درکتان.", "Behtarin râh hamin ast. Ḫeyli mamnun az darketân.", "En iyi yol bu. Anlayışınız için çok teşekkürler."],
  ["Tehrânî Bey", "خواهش می~کنم. شما وکیل~اید؟", "Ḫâheş mikonam. Şomâ vakil-id?", "Rica ederim. Siz avukat mısınız?"],
  ["Sepîde", "هنوز نه؛ دانشجوی سال سوم حقوقم. ولی امروز تمرین خوبی بود!", "Hanuz na; dâneşcu-ye sâl-e sevvom-e hoquqam. Vali emruz tamrin-e ḫubi bud!", "Henüz değil; hukuk üçüncü sınıf öğrencisiyim. Ama bugün iyi bir alıştırma oldu!"]]}],
"esle": [
 ["«موجر» یعنی …", "صاحبخانه، اجاره~دهنده"],
 ["«موظف است» در زبان ساده", "باید"],
 ["قوانین کی لازم~الاجرا می~شود؟", "پانزده روز پس از انتشار"],
 ["انتشار قوانین کجا به عمل می~آید؟", "در روزنامهٔ رسمی"],
 ["«اثر قانون نسبت به آتیه است» یعنی …", "قانون به گذشته برنمی~گردد."],
 ["اصل سی~ام قانون اساسی دربارهٔ …", "آموزش و پرورش رایگان"]],
"okuma": {"baslik": "قانون چگونه زاده می~شود؟", "baslikTr": "Bir Kanun Nasıl Doğar?", "paragraflar": [
 ["در ایران، قانون را مجلس شورای اسلامی تصویب می~کند. به موجب مادهٔ ۱ قانون مدنی، مصوبات مجلس پس از طی مراحل قانونی به رئیس جمهور ابلاغ می~شود و رئیس جمهور باید ظرف مدت پنج روز آن را امضا کند و دستور انتشارش را بدهد. روزنامهٔ رسمی نیز موظف است ظرف مدت ۷۲ ساعت پس از ابلاغ، آن را منتشر نماید. مادهٔ ۳ تصریح می~کند که انتشار قوانین باید در روزنامهٔ رسمی به عمل آید.",
  "İran'da kanunu İslami Danışma Meclisi kabul eder. Medenî Kanun'un 1. maddesi uyarınca meclisin kabul ettiği metinler kanuni aşamalardan geçtikten sonra cumhurbaşkanına bildirilir; cumhurbaşkanı beş gün içinde onu imzalamalı ve yayımlanmasını emretmelidir. Resmî Gazete de bildirimden sonraki 72 saat içinde onu yayımlamakla yükümlüdür. 3. madde, kanunların Resmî Gazete'de yayımlanması gerektiğini açıkça belirtir."],
 ["اما قانون بلافاصله پس از انتشار اجرا نمی~شود. طبق مادهٔ ۲ قانون مدنی، «قوانین پانزده روز پس از انتشار در سراسر کشور لازم~الاجرا است مگر آنکه در خود قانون ترتیب خاصی برای موقع اجرا مقرر شده باشد.» حقوق~دانان می~گویند این پانزده روز فرصتی است تا مردم از قانون تازه آگاه شوند. پس از آن، کسی نمی~تواند بگوید: «من از این قانون خبر نداشتم.»",
  "Ama kanun yayımlanır yayımlanmaz uygulanmaz. Medenî Kanun'un 2. maddesine göre «Kanunlar, kanunun kendisinde yürürlük zamanı için özel bir düzen öngörülmedikçe, yayımlanmalarından on beş gün sonra bütün ülkede yürürlüğe girer.» Hukukçular bu on beş günün halkın yeni kanundan haberdar olması için bir fırsat olduğunu söyler. Ondan sonra kimse «Bu kanundan haberim yoktu» diyemez."],
 ["دو اصل مهم دیگر هم در همین بخش آمده است. مادهٔ ۴ می~گوید اثر قانون نسبت به آتیه است و قانون نسبت به ماقبل خود اثر ندارد؛ یعنی قانون تازه به کارها و رویدادهای پیش از خودش برنمی~گردد، مگر آنکه خود قانون دربارهٔ این موضوع مقررات خاصی گذاشته باشد. مادهٔ ۵ هم می~گوید کلیهٔ سکنهٔ ایران، اعم از اتباع داخله و خارجه، مطیع قوانین ایران خواهند بود. بنابراین دانشجوی خارجی هم مانند هر ایرانی در برابر قانون هم حق دارد و هم تکلیف.",
  "Aynı bölümde iki önemli ilke daha vardır. 4. madde kanunun etkisinin geleceğe yönelik olduğunu ve kanunun kendinden öncesine etki etmediğini söyler; yani yeni kanun, kendisi bu konuda özel bir hüküm koymadıkça, kendinden önceki iş ve olaylara geri dönmez. 5. madde de, iç veya dış tabiiyetten olsun, İran'ın bütün sakinlerinin İran kanunlarına tabi olacağını söyler. Bu yüzden yabancı öğrencinin de her İranlı gibi kanun karşısında hem hakkı hem yükümlülüğü vardır."]],
 "sorular": [
  {"s": "در ایران چه نهادی قانون را تصویب می~کند؟", "tr": "İran'da kanunu hangi kurum kabul eder?", "c": ["مجلس شورای اسلامی", "دادگاه", "روزنامهٔ رسمی"], "d": 0},
  {"s": "رئیس جمهور در چه مدتی باید قانون را امضا کند؟", "tr": "Cumhurbaşkanı kanunu ne kadar süre içinde imzalamalı?", "c": ["پنج روز", "پانزده روز", "یک ماه"], "d": 0},
  {"s": "روزنامهٔ رسمی در چه مدتی قانون را منتشر می~کند؟", "tr": "Resmî Gazete kanunu ne kadar süre içinde yayımlar?", "c": ["۷۲ ساعت پس از ابلاغ", "یک هفته", "پانزده روز"], "d": 0},
  {"s": "به گفتهٔ حقوق~دانان، پانزده روز برای چیست؟", "tr": "Hukukçulara göre on beş gün ne içindir?", "c": ["تا مردم از قانون آگاه شوند.", "تا قانون عوض شود.", "تا مجلس دوباره رأی بدهد."], "d": 0},
  {"s": "مادهٔ ۵ دربارهٔ چه کسانی است؟", "tr": "5. madde kimler hakkındadır?", "c": ["کلیهٔ سکنهٔ ایران، اعم از ایرانی و خارجی", "فقط ایرانیان", "فقط خارجیان"], "d": 0}]},
"kur": [
 {"tr": "Kapalı alanda sigara içmek yasaktır.", "parca": ["کشیدن سیگار", "در فضای بسته", "ممنوع", "است."], "sahte": ["ممنوع می~کند", "موظف"]},
 {"tr": "Kiracı kirayı ödemekle yükümlüdür.", "parca": ["مستأجر", "موظف است", "اجاره~بها را", "بپردازد."], "sahte": ["پرداخت.", "ممنوع است"]},
 {"tr": "Bu sözleşme 10. madde uyarınca geçerlidir.", "parca": ["این قرارداد", "به موجب", "مادهٔ ۱۰", "نافذ است."], "sahte": ["به جای", "ممنوع است."]},
 {"tr": "Kanun kabul edildi.", "parca": ["قانون", "تصویب", "گردید."], "sahte": ["گردیدند.", "نمودند."]}],
"kelimeler": [
 {"k": "قانون", "ok": "qânun", "t": "isim (çoğ. قوانین)", "tr": "kanun", "tanim": "قاعده~ای که مجلس تصویب می~کند و همه باید از آن پیروی کنند.", "tanimTr": "Meclisin kabul ettiği ve herkesin uyması gereken kural.", "ornek": "هیچ~کس بالاتر از قانون نیست.", "ornekOk": "Hiçkas bâlâtar az qânun nist.", "ornekTr": "Kimse kanunun üstünde değildir.", "bicim": ["قانون", "قوانین", "قانون~ها"]},
 {"k": "ماده", "ok": "mâdde", "t": "isim", "tr": "madde (kanun maddesi)", "tanim": "هر یک از بخش~های شماره~دار یک قانون.", "tanimTr": "Bir kanunun numaralı bölümlerinin her biri.", "ornek": "این موضوع در مادهٔ ۱۰ آمده است.", "ornekOk": "In mowzu' dar mâdde-ye dah âmade ast.", "ornekTr": "Bu konu 10. maddede geçiyor.", "bicim": ["ماده", "مادهٔ"]},
 {"k": "تبصره", "ok": "tabsere", "t": "isim", "tr": "tabsıra, ek fıkra", "tanim": "توضیح یا استثنایی که زیر یک ماده می~آید.", "tanimTr": "Bir maddenin altına gelen açıklama ya da istisna.", "ornek": "تبصرهٔ این ماده یک استثنا دارد.", "ornekOk": "Tabsere-ye in mâdde yek estesnâ dârad.", "ornekTr": "Bu maddenin tabsıresinde bir istisna var.", "bicim": ["تبصره", "تبصرهٔ"]},
 {"k": "موجر", "ok": "mucer", "t": "isim", "tr": "kiraya veren, mûcir", "tanim": "کسی که مال خود را به دیگری اجاره می~دهد.", "tanimTr": "Malını başkasına kiraya veren kişi.", "ornek": "موجر کلید را به مستأجر داد.", "ornekOk": "Mucer kelid râ be mosta'cer dâd.", "ornekTr": "Kiraya veren anahtarı kiracıya verdi."},
 {"k": "اجاره~نامه", "ok": "ecârenâme", "t": "isim", "tr": "kira sözleşmesi", "tanim": "نوشته~ای که شرط~های اجاره میان موجر و مستأجر در آن آمده است.", "tanimTr": "Kiraya veren ile kiracı arasındaki kira şartlarının yazılı olduğu belge.", "ornek": "اجاره~نامه را در دو نسخه امضا کردیم.", "ornekOk": "Ecârenâme râ dar do nosḫe emzâ kardim.", "ornekTr": "Kira sözleşmesini iki nüsha imzaladık."},
 {"k": "تعهد", "ok": "ta'ahhod", "t": "isim", "tr": "taahhüt, yükümlülük", "tanim": "قولی که کسی می~دهد و انجام آن بر او لازم است.", "tanimTr": "Birinin verdiği ve yerine getirmesi gereken söz.", "ornek": "او به تعهدش عمل کرد.", "ornekOk": "U be ta'ahhodaş amal kard.", "ornekTr": "Taahhüdünü yerine getirdi.", "bicim": ["تعهد", "تعهدات", "تعهدشان", "تعهدتان"]},
 {"k": "بند", "ok": "band", "t": "isim", "tr": "bent, fıkra; bağ", "tanim": "هر یک از بخش~های کوچک یک قرارداد یا متن.", "tanimTr": "Bir sözleşmenin ya da metnin küçük bölümlerinin her biri.", "ornek": "بند سوم قرارداد را دوباره بخوان.", "ornekOk": "Band-e sevvom-e qarârdâd râ dobâre beḫân.", "ornekTr": "Sözleşmenin üçüncü bendini yeniden oku."},
 {"k": "نافذ", "ok": "nâfez", "t": "sıfat", "tr": "geçerli, nafiz", "tanim": "دارای اعتبار و اثر قانونی.", "tanimTr": "Hukuki geçerliliği ve etkisi olan.", "ornek": "این وصیت~نامه از نظر قانون نافذ است.", "ornekOk": "In vasiyatnâme az nazar-e qânun nâfez ast.", "ornekTr": "Bu vasiyetname kanun bakımından geçerlidir."},
 {"k": "لازم~الاجرا", "ok": "lâzemo'l-ecrâ", "t": "sıfat", "tr": "yürürlükte, uygulanması zorunlu", "tanim": "چیزی که اجرای آن واجب است.", "tanimTr": "Uygulanması zorunlu olan şey.", "ornek": "این آیین~نامه از اول مهر لازم~الاجراست.", "ornekOk": "In âyinnâme az avval-e Mehr lâzemo'l-ecrâst.", "ornekTr": "Bu yönetmelik 1 Mehr'den itibaren yürürlükte.", "bicim": ["لازم~الاجرا", "لازم~الاجراست"]},
 {"k": "مقررات", "ok": "moqarrarât", "t": "isim", "tr": "mevzuat, kurallar", "tanim": "مجموعهٔ قاعده~ها و دستورهای رسمی یک جا یا کار.", "tanimTr": "Bir yerin ya da işin resmî kurallarının ve talimatlarının bütünü.", "ornek": "رعایت مقررات راهنمایی و رانندگی الزامی است.", "ornekOk": "Re'âyat-e moqarrarât-e râhnamâyi va rânandegi elzâmi ast.", "ornekTr": "Trafik kurallarına uymak zorunludur."},
 {"k": "موظف", "ok": "movazzaf", "t": "sıfat", "tr": "yükümlü, görevli", "tanim": "کسی که انجام کاری وظیفهٔ اوست.", "tanimTr": "Bir işi yapmak görevi olan kişi.", "ornek": "پزشک موظف است راز بیمار را نگه دارد.", "ornekOk": "Pezeşk movazzaf ast râz-e bimâr râ negah dârad.", "ornekTr": "Doktor hastanın sırrını saklamakla yükümlüdür."},
 {"k": "مکلف", "ok": "mokallaf", "t": "sıfat", "tr": "mükellef, yükümlü", "tanim": "کسی که قانون یا شرع کاری را بر عهدهٔ او گذاشته است.", "tanimTr": "Kanunun ya da dinin bir işi üstüne yüklediği kişi.", "ornek": "مسلمان بالغ مکلف به نماز است.", "ornekOk": "Mosalmân-e bâleq mokallaf be namâz ast.", "ornekTr": "Ergen Müslüman namazla mükelleftir."},
 {"k": "ممنوع", "ok": "mamnu'", "t": "sıfat", "tr": "yasak, memnu", "tanim": "چیزی که انجام آن اجازه داده نمی~شود.", "tanimTr": "Yapılmasına izin verilmeyen şey.", "ornek": "شنا در این دریاچه ممنوع است.", "ornekOk": "Şenâ dar in daryâçe mamnu' ast.", "ornekTr": "Bu gölde yüzmek yasak."},
 {"k": "مجاز", "ok": "mocâz", "t": "sıfat", "tr": "izinli, serbest, caiz", "tanim": "چیزی که انجامش اجازه داده شده است.", "tanimTr": "Yapılmasına izin verilmiş şey.", "ornek": "پارک کردن فقط در این خیابان مجاز است.", "ornekOk": "Pârk kardan faqat dar in ḫiyâbân mocâz ast.", "ornekTr": "Park etmek sadece bu caddede serbest."},
 {"k": "اتباع", "ok": "atbâ'", "t": "isim (çoğ.)", "tr": "tebaa, vatandaşlar", "tanim": "مردمی که تابعیت یک کشور را دارند.", "tanimTr": "Bir ülkenin tabiiyetine sahip insanlar.", "ornek": "اتباع خارجی باید گذرنامه همراه داشته باشند.", "ornekOk": "Atbâ'-e ḫâreci bâyad gozarnâme hamrâh dâşte bâşand.", "ornekTr": "Yabancı uyruklular pasaportlarını yanlarında taşımalı."},
 {"k": "وکیل", "ok": "vakil", "t": "isim", "tr": "avukat; vekil", "tanim": "کسی که در دادگاه یا کاری از طرف دیگری اقدام می~کند.", "tanimTr": "Mahkemede ya da bir işte başkası adına hareket eden kişi.", "ornek": "برای این پرونده یک وکیل گرفتیم.", "ornekOk": "Barâ-ye in parvande yek vakil gereftim.", "ornekTr": "Bu dava için bir avukat tuttuk."},
 {"k": "دادگاه", "ok": "dâdgâh", "t": "isim", "tr": "mahkeme", "tanim": "جایی که قاضی به دعواها رسیدگی می~کند و حکم می~دهد.", "tanimTr": "Hâkimin davalara baktığı ve hüküm verdiği yer.", "ornek": "پرونده به دادگاه رفت.", "ornekOk": "Parvande be dâdgâh raft.", "ornekTr": "Dosya mahkemeye gitti."},
 {"k": "تخلف", "ok": "taḫallof", "t": "isim", "tr": "ihlal, kabahat", "tanim": "کاری که خلاف قانون یا مقررات است.", "tanimTr": "Kanuna ya da kurallara aykırı iş.", "ornek": "عبور از چراغ قرمز تخلف است.", "ornekOk": "Obur az çerâq-e qermez taḫallof ast.", "ornekTr": "Kırmızı ışıkta geçmek ihlaldir.", "bicim": ["تخلف", "تخلفی"]},
 {"k": "حکم", "ok": "hokm", "t": "isim", "tr": "hüküm, karar", "tanim": "تصمیم قاضی دربارهٔ یک دعوا؛ همچنین دستور.", "tanimTr": "Hâkimin bir dava hakkındaki kararı; ayrıca emir.", "ornek": "دادگاه حکم را به نفع او صادر کرد.", "ornekOk": "Dâdgâh hokm râ be naf'-e u sâder kard.", "ornekTr": "Mahkeme kararı onun lehine verdi."},
 {"k": "استثنا", "ok": "estesnâ", "t": "isim", "tr": "istisna", "tanim": "موردی که از یک قاعدهٔ کلی بیرون است.", "tanimTr": "Genel bir kuralın dışında kalan durum.", "ornek": "این قاعده بدون استثنا برای همه است.", "ornekOk": "In qâ'ede bedun-e estesnâ barâ-ye hame ast.", "ornekTr": "Bu kural istisnasız herkes için.", "bicim": ["استثنا", "استثنایی"]},
 {"k": "فسخ", "ok": "fasḫ", "t": "isim", "tr": "fesih", "tanim": "به هم زدن قرارداد پیش از پایان آن.", "tanimTr": "Sözleşmeyi bitiminden önce bozma.", "ornek": "او قرارداد را فسخ کرد.", "ornekOk": "U qarârdâd râ fasḫ kard.", "ornekTr": "Sözleşmeyi feshetti."},
 {"k": "تمدید", "ok": "tamdid", "t": "isim", "tr": "uzatma, temdit", "tanim": "طولانی~تر کردن مدت چیزی.", "tanimTr": "Bir şeyin süresini uzatma.", "ornek": "ویزایم را تمدید کردم.", "ornekOk": "Vizâyam râ tamdid kardam.", "ornekTr": "Vizemi uzattım."}],
"hikaye": {"baslik": "کلمه~های سنگین", "baslikTr": "Ağır Kelimeler", "paragraflar": [
 ["امره بعد از دو سال زندگی در خوابگاه تصمیم گرفت یک آپارتمان کوچک اجاره کند. صاحبخانه، آقای تهرانی، مردی شصت~ساله و خوش~برخورد بود. وقتی اجاره~نامه را جلویش گذاشتند، امره خشکش زد: «موجر موظف است…»، «مستأجر مکلف است…»، «تبصره…». هر کلمه سنگین~تر از قبلی بود. از سپیده، دخترعموی علی که دانشجوی حقوق بود، کمک خواست.",
  "Emre iki yıl yurtta yaşadıktan sonra küçük bir daire kiralamaya karar verdi. Ev sahibi Tehrânî Bey altmış yaşında, güler yüzlü bir adamdı. Kira sözleşmesini önüne koyduklarında Emre donakaldı: «Mûcir mükelleftir…», «Müstecir yükümlüdür…», «Tabsıre…». Her kelime bir öncekinden ağırdı. Ali'nin hukuk öğrencisi amca kızı Sepîde'den yardım istedi."],
 ["سپیده خندید: «نترس؛ زبان قانون فقط لباس رسمی پوشیده است. «موظف است» همان «باید» است و «می~باشد» همان «است».» بند به بند با هم خواندند. نگهداری حیوان خانگی ممنوع بود، مگر با اجازهٔ کتبی موجر. اگر مستأجر بیش از دو ماه اجاره نمی~داد، موجر حق فسخ داشت. سپیده گفت: «این~ها منصفانه است. فقط حواست باشد مبلغ و مدت را درست نوشته باشند.» بعد توضیح داد که قرارداد از روز امضا برای هر دو طرف لازم~الاجراست و مقررات ساختمان، مثل ساعت سکوت شب و جای پارک، هم جزء آن است. امره پرسید که آیا مهمان آوردن مجاز است. سپیده خندید: «بله، مهمان ممنوع نیست؛ این~جا ایران است!»",
  "Sepîde güldü: «Korkma; kanun dili sadece resmî elbise giymiş. «Movazzaf ast», «-meli» ile aynı, «mibâşad» da «ast» ile.» Bent bent birlikte okudular. Ev hayvanı beslemek, kiraya verenin yazılı izni olmadıkça yasaktı. Kiracı iki aydan fazla kira ödemezse kiraya verenin fesih hakkı vardı. Sepîde: «Bunlar insaflı. Yalnız miktarı ve süreyi doğru yazdıklarına dikkat et» dedi. Sonra sözleşmenin imza gününden itibaren iki taraf için de bağlayıcı olduğunu, gece sessizlik saati ve park yeri gibi bina kurallarının da sözleşmenin parçası olduğunu açıkladı. Emre misafir getirmenin serbest olup olmadığını sordu. Sepîde güldü: «Evet, misafir yasak değil; burası İran!»"],
 ["امره پرسید که آیا قانون ایران شامل خارجی~ها هم می~شود. سپیده مادهٔ ۵ قانون مدنی را از حفظ خواند: «کلیهٔ سکنهٔ ایران، اعم از اتباع داخله و خارجه، مطیع قوانین ایران خواهند بود، مگر در مواردی که قانون استثنا کرده باشد.» امره گفت: «پس من هم مثل شما هم حق دارم و هم تکلیف.» سپیده گفت: «دقیقاً. حالا امضا کن.»",
  "Emre İran kanununun yabancıları da kapsayıp kapsamadığını sordu. Sepîde Medenî Kanun'un 5. maddesini ezberden okudu: «İç veya dış tabiiyetten olsun, İran'ın bütün sakinleri, kanunun istisna ettiği hâller dışında, İran kanunlarına tabi olacaktır.» Emre: «Demek ben de sizin gibi hem hak hem yükümlülük sahibiyim.» Sepîde: «Aynen. Şimdi imzala.»"],
 ["سه ماه گذشت. یک شب آقای تهرانی زنگ زد و گفت که به خاطر تورم، از ماه بعد اجاره را سی درصد بالا می~برد. امره نگران شد. پول کمک~هزینهٔ تحصیلش ثابت بود و نمی~دانست از کجا این پول اضافه را بیاورد. باز هم سراغ سپیده رفت. سپیده گفت: «در اجاره~نامه مبلغ برای یک سال مقرر شده است. نگران نباش؛ اما با احترام حرف بزنیم، نه با تهدید دادگاه.»",
  "Üç ay geçti. Bir gece Tehrânî Bey arayıp enflasyon yüzünden gelecek aydan kirayı yüzde otuz artıracağını söyledi. Emre endişelendi. Burs parası sabitti ve bu fazla parayı nereden bulacağını bilmiyordu. Yine Sepîde'ye gitti. Sepîde: «Sözleşmede miktar bir yıl için kararlaştırılmış. Merak etme; ama saygıyla konuşalım, mahkeme tehdidiyle değil» dedi."],
 ["فردای آن روز، سپیده با آقای تهرانی صحبت کرد. اول از مشکلات او پرسید و گفت که تورم واقعاً زندگی را سخت کرده است. بعد مادهٔ ۱۰ قانون مدنی را خواند: قراردادهای خصوصی، در صورتی که مخالف صریح قانون نباشد، نافذ است. «یعنی شما و امره هر دو به تعهدتان پایبندید.» و با لبخند آیهٔ «أَوْفُوا بِالْعُقُودِ» را هم خواند. آقای تهرانی آه کشید: «من مرد حرفم هستم. حق با شماست.»",
  "Ertesi gün Sepîde Tehrânî Bey'le konuştu. Önce onun sıkıntılarını sordu ve enflasyonun hayatı gerçekten zorlaştırdığını söyledi. Sonra Medenî Kanun'un 10. maddesini okudu: Özel sözleşmeler, kanuna açıkça aykırı olmadıkça geçerlidir. «Yani siz de Emre de taahhüdünüze bağlısınız.» Ve gülümseyerek «Akitlerinizi yerine getirin» ayetini de okudu. Tehrânî Bey iç çekti: «Ben sözümün eriyim. Haklısınız.»"],
 ["قرار شد برای تمدید قرارداد در سال بعد، دربارهٔ افزایش منطقی صحبت کنند. امره هم پیشنهاد داد که خودش تعمیر شیر آب حمام را انجام دهد تا به صاحبخانه کمک کرده باشد. آقای تهرانی خوشحال شد و گفت: «اگر همهٔ مستأجرها مثل تو بودند، هیچ~کس به دادگاه نمی~رفت.» بعد با خنده افزود: «و اگر یک گربهٔ کوچک هم خواستی، من کتباً اجازه می~دهم!»",
  "Gelecek yıl sözleşmenin uzatılması için makul bir artış konusunda konuşmaya karar verdiler. Emre de ev sahibine yardım olsun diye banyo musluğunun tamirini kendisi yapmayı önerdi. Tehrânî Bey sevindi: «Bütün kiracılar senin gibi olsaydı kimse mahkemeye gitmezdi.» Sonra gülerek ekledi: «Küçük bir kedi istersen, yazılı izin veririm!»"],
 ["آن شب امره در دفترش نوشت: «زبان قانون سرد است، ولی هدفش گرم است: اینکه هیچ~کس به حق دیگری تجاوز نکند. هر تخلفی از یک قول شکسته شروع می~شود. شاید بهترین وکیل، وجدان خود آدم باشد؛ و بهترین حکم، حکمی است که دو طرف بدون دادگاه به آن برسند.»",
  "O gece Emre defterine yazdı: «Kanunun dili soğuktur ama amacı sıcaktır: kimsenin başkasının hakkına tecavüz etmemesi. Her ihlal bozulmuş bir sözle başlar. Belki en iyi avukat insanın kendi vicdanıdır; en iyi hüküm de iki tarafın mahkemesiz vardığı hükümdür.»"]],
 "sorular": [
  {"s": "امره چرا از سپیده کمک خواست؟", "tr": "Emre neden Sepîde'den yardım istedi?", "c": ["چون زبان اجاره~نامه برایش سخت بود.", "چون پول نداشت.", "چون گربه می~خواست."], "d": 0},
  {"s": "به گفتهٔ سپیده، «موظف است» یعنی چه؟", "tr": "Sepîde'ye göre «movazzaf ast» ne demek?", "c": ["باید", "ممنوع است", "شاید"], "d": 0},
  {"s": "نگهداری حیوان خانگی چه حکمی داشت؟", "tr": "Ev hayvanı beslemenin hükmü neydi?", "c": ["ممنوع بود، مگر با اجازهٔ کتبی موجر.", "همیشه مجاز بود.", "فقط برای گربه ممنوع بود."], "d": 0},
  {"s": "سپیده برای پاسخ به سؤال امره کدام ماده را خواند؟", "tr": "Sepîde Emre'nin sorusuna cevap için hangi maddeyi okudu?", "c": ["مادهٔ ۵ قانون مدنی", "مادهٔ ۲", "اصل سی~ام"], "d": 0},
  {"s": "آقای تهرانی چرا می~خواست اجاره را بالا ببرد؟", "tr": "Tehrânî Bey kirayı neden artırmak istiyordu?", "c": ["به خاطر تورم", "چون امره دیر پرداخته بود", "چون گربه آورده بود"], "d": 0},
  {"s": "سپیده با آقای تهرانی چگونه صحبت کرد؟", "tr": "Sepîde Tehrânî Bey'le nasıl konuştu?", "c": ["با احترام و با استناد به مادهٔ ۱۰", "با تهدید دادگاه", "با فریاد"], "d": 0},
  {"s": "امره در پایان، بهترین حکم را چه می~داند؟", "tr": "Emre sonunda en iyi hükmü ne sayıyor?", "c": ["حکمی که دو طرف بدون دادگاه به آن برسند", "حکم سنگین~ترین دادگاه", "حکمی که موجر بدهد"], "d": 0}],
 "ozet": {"tr": "Emre kira sözleşmesinin resmî dilini Sepîde'nin yardımıyla öğrendi; kira artışı sorunu kanun ve saygıyla mahkemesiz çözüldü.", "parca": ["امره", "با کمک سپیده زبان رسمی اجاره~نامه را آموخت", "و مشکل افزایش اجاره", "با قانون و احترام", "بدون دادگاه حل شد."], "sahte": ["به دادگاه رفت", "خانه را ترک کرد"]}}
}

if __name__ == "__main__":
    yaz(U)
