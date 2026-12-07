# B2 Ünite 14 — Ahlak (öğüt ve ikna kalıpları: بهتر است، اگر جای تو بودم، پیشنهاد/توصیه می‌کنم، حواست باشد، مبادا/نکند، مگر نه اینکه؟، آیا بهتر نیست؟، klasik yasak مـ)
# Kaynak kontrolü: Hadis «إنما بعثت لأتمم صالح الأخلاق» Ahmed 8952 (Hâkim 4221, Beyhakî; Elbânî Sahîha 45; «mekârim» rivayeti de var) — dorar.net.
#   Sa'dî, Gülistan 1. bâb 10. hikâye (Şam'da Yahya türbesi başında): «بنی آدم اعضای یکدیگرند / که در آفرینش ز یک گوهرند / چو عضوی به درد آورد روزگار /
#   دگر عضوها را نماند قرار / تو کز محنت دیگران بی‌غمی / نشاید که نامت نهند آدمی» (Wikipedia «Bani Adam», fa.wikisource). Gülistan 1258'de tamamlandı.
#   Gülistan 8. bâb: «هر آن سرّی که داری با دوست در میان منه … و هر گزندی که توانی به دشمن مرسان که باشد که وقتی دوست شود» (fa.wikisource, Foroughi).
#   Ahlâk-ı Nâsırî: Nasîrüddin Tûsî (d. 1201 Tûs), Farsça; İbn Miskeveyh'in Tehzîbü'l-Ahlâk'ına dayanır; üç bölüm: ahlak, ev yönetimi (tedbîr-i menzil), siyaset (al-islam.org, Wikipedia).
#   Hikâyedeki kişiler ve para miktarı kurgudur.
# Çalıştır: python3 tools/farsca/b2_14.py  →  data/farsca-ders/b2-14.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "b2-14",
"giris": {"baslik": "Öğüt Vermenin Sanatı", "cumleler": [
 ["بهتر است پیش از قضاوت، حرف طرف مقابل را بشنوی.", "Behtar ast piş az qezâvat, harf-e taraf-e moqâbel râ beşenavi.", "Yargılamadan önce karşı tarafın sözünü dinlemen daha iyi olur."],
 ["اگر جای تو بودم، از او عذرخواهی می~کردم.", "Agar câ-ye to budam, az u ozrḫâhi mikardam.", "Senin yerinde olsam ondan özür dilerdim."],
 ["حواست باشد که امانت مردم را زود برگردانی.", "Havâsat bâşad ke amânat-e mardom râ zud bargardâni.", "İnsanların emanetini çabuk geri vermeye dikkat et."],
 ["مبادا به خاطر پول، شرافتت را بفروشی!", "Mabâdâ be ḫâter-e pul, şerâfatat râ beforuşi!", "Sakın para için şerefini satma!"],
 ["مگر نه اینکه پیامبر برای کامل کردن اخلاق آمد؟", "Magar na inke payâmbar barâ-ye kâmel kardan-e aḫlâq âmad?", "Peygamber ahlakı tamamlamak için gelmedi mi?"],
 ["سعدی می~گفت: «هر آن سرّی که داری با دوست در میان منه.»", "Sa'di migoft: «Har ân serri ke dâri bâ dust dar miyân maneh.»", "Sa'dî derdi ki: «Her sırrını dostunla bile paylaşma.»"]]},
"gramer": {
 "baslik": "Öğüt ve İkna Kalıpları",
 "aciklama": "Farsçada öğüt vermek ve ikna etmek için emir kipinden daha yumuşak kalıplar kullanılır. Hepsinden sonra fiil çoğunlukla <b>istek kipi</b> (<span class='fa'>مضارع التزامی</span>) olur.<br><br><b>1. Yumuşak öğüt:</b> <span class='fa'>بهتر است + التزامی</span> (… daha iyi olur), <span class='fa'>بهتر نیست …؟</span> (… daha iyi olmaz mı?), <span class='fa'>شاید بد نباشد …</span> (… fena olmayabilir), <span class='fa'>سعی کن …</span> (… çalış).<br><b>2. Kendini onun yerine koyma:</b> <span class='fa'>اگر جای تو بودم، … می~کردم</span> (senin yerinde olsam … yapardım) — gerçek dışı koşul kalıbı (B1-06).<br><b>3. Resmî tavsiye:</b> <span class='fa'>پیشنهاد می~کنم که …</span>، <span class='fa'>توصیه می~کنم که …</span>، <span class='fa'>لازم است که …</span>.<br><b>4. Uyarı:</b> <span class='fa'>حواست باشد که …</span> / <span class='fa'>مواظب باش که …</span> (dikkat et ki), <span class='fa'>یادت باشد …</span> (unutma), <span class='fa'>مبادا …</span> (sakın …, … diye korkulur), <span class='fa'>نکند …</span> (yoksa …? / sakın …). <span class='fa'>مبادا</span> ve <span class='fa'>نکند</span>'dan sonra fiil olumlu yazılır ama anlam olumsuzdur: <span class='fa'>مبادا دیر کنی</span> = sakın geç kalma.<br><b>5. İkna soruları:</b> <span class='fa'>مگر نه اینکه …؟</span> (… değil mi ki?), <span class='fa'>قبول داری که …؟</span> (… kabul ediyor musun?), <span class='fa'>فکرش را بکن</span> (bir düşünsene), <span class='fa'>آیا درست است که …؟</span>.<br><b>6. Klasik dil:</b> Eski metinlerde olumsuz emir <span class='fa'>نـ</span> yerine <b><span class='fa'>مـ</span></b> ile yapılır: <span class='fa'>مکن</span> (yapma), <span class='fa'>منه</span> (koyma), <span class='fa'>مرسان</span> (ulaştırma), <span class='fa'>مرو</span> (gitme). Bugün yalnız şiirde, atasözünde ve süslü üslupta yaşar. Sa'dî'nin öğüt dili bunun güzel örneğidir.",
 "tablolar": [
  {"baslik": "Sertten yumuşağa", "satirlar": [
   ["Kalıp", "Örnek", "Ton"],
   ["Emir", "برگردانش!", "sert"],
   ["باید", "باید برگردانی.", "kesin"],
   ["بهتر است", "بهتر است برگردانی.", "yumuşak"],
   ["بهتر نیست …؟", "بهتر نیست برگردانی؟", "çok yumuşak"],
   ["اگر جای تو بودم", "اگر جای تو بودم، برمی~گرداندم.", "dostça"],
   ["مگر نه اینکه …؟", "مگر نه اینکه مال مردم است؟", "ikna"]],
   "renk": ["o", "", ""]},
  {"baslik": "Uyarı kelimeleri", "satirlar": [
   ["Kelime", "Örnek", "Türkçe"],
   ["مبادا", "مبادا دروغ بگویی!", "Sakın yalan söyleme!"],
   ["نکند", "نکند کیف را گم کرده باشی!", "Yoksa cüzdanı kaybettin mi!"],
   ["حواست باشد", "حواست باشد که به کسی نگویی.", "Kimseye söylememeye dikkat et."],
   ["یادت باشد", "یادت باشد که قول دادی.", "Söz verdiğini unutma."],
   ["مکن (klasik)", "بد مکن که بد افتی.", "Kötülük etme ki kötülüğe düşmeyesin."]],
   "renk": ["o", "", ""]}],
 "kartBaslik": "Öğüt Kalıpları (dokun, dinle)",
 "kartlar": [
  ["بهتر است بروی", "gitmen daha iyi olur", "بهتر است بروی"],
  ["اگر جای تو بودم", "senin yerinde olsam", "اگر جای تو بودم"],
  ["پیشنهاد می~کنم", "öneririm", "پیشنهاد می~کنم"],
  ["حواست باشد", "dikkat et", "حواست باشد"],
  ["مبادا", "sakın", "مبادا"],
  ["مگر نه اینکه", "… değil mi ki", "مگر نه اینکه"],
  ["مکن", "yapma (klasik)", "مکن"]],
 "notlar": [
  "<b>Taarof ve öğüt:</b> İranlılar doğrudan emirden kaçınır; büyüklere öğüt verirken <span class='fa'>جسارت است، ولی …</span> (haddim değil ama …) ya da <span class='fa'>اگر اجازه بدهید …</span> (izin verirseniz …) diye başlanır.",
  "<b>Hadis:</b> «Ben ancak güzel ahlakı tamamlamak için gönderildim» (<span class='fa'>إِنَّمَا بُعِثْتُ لِأُتَمِّمَ صَالِحَ الْأَخْلَاقِ</span> — Ahmed 8952; başka rivayetlerde «mekârim»).",
  "<b>Sa'dî'nin yasak emirleri:</b> <span class='fa'>هر گزندی که توانی به دشمن مرسان، که باشد که وقتی دوست شود</span> — «Elinden gelen zararı bile düşmana ulaştırma; olur ki bir gün dost olur» (Gülistan, 8. bâb)."],
 "ornekler": [
  ["بهتر است قبل از خواب گوشی را کنار بگذاری.", "Behtar ast qabl az ḫâb guşi râ kenâr bogzâri.", "Yatmadan önce telefonu bırakman daha iyi olur."],
  ["بهتر نیست اول با پدرت مشورت کنی؟", "Behtar nist avval bâ pedarat maşverat koni?", "Önce babana danışsan daha iyi olmaz mı?"],
  ["اگر جای تو بودم، این پول را برمی~گرداندم.", "Agar câ-ye to budam, in pul râ barmigardândam.", "Senin yerinde olsam bu parayı geri verirdim."],
  ["پیشنهاد می~کنم که این کتاب را بخوانید.", "Pişnahâd mikonam ke in ketâb râ beḫânid.", "Bu kitabı okumanızı öneririm."],
  ["پزشک توصیه کرد که شکر کمتری بخورم.", "Pezeşk towsiye kard ke şekar-e kamtari boḫoram.", "Doktor daha az şeker yememi tavsiye etti."],
  ["حواست باشد که در جمع از کسی بد نگویی.", "Havâsat bâşad ke dar cam' az kasi bad naguyi.", "Toplulukta kimseyi kötülememeye dikkat et."],
  ["مبادا به پدر و مادرت بی~احترامی کنی!", "Mabâdâ be pedar o mâdarat biehterâmi koni!", "Sakın anne babana saygısızlık etme!"],
  ["نکند کلید را در ماشین جا گذاشته باشم!", "Nakonad kelid râ dar mâşin câ gozâşte bâşam!", "Yoksa anahtarı arabada mı unuttum!"],
  ["مگر نه اینکه قول داده بودی راست بگویی؟", "Magar na inke qowl dâde budi râst beguyi?", "Doğruyu söyleyeceğine söz vermemiş miydin?"],
  ["با دروغگو منشین و راز خود به هر کس مگوی.", "Bâ doruqgu maneşin va râz-e ḫod be har kas maguy.", "Yalancıyla oturma ve sırrını herkese söyleme (klasik üslup)."]]},
"bosluk": [
 {"s": "بهتر است کمی ___ ؛ خیلی خسته~ای.", "c": ["استراحت کنی", "استراحت کردی", "استراحت کرده بودی"], "d": 0, "tr": "Biraz dinlenmen daha iyi olur; çok yorgunsun."},
 {"s": "اگر جای تو ___، به او زنگ می~زدم.", "c": ["بودم", "باشم", "هستم"], "d": 0, "tr": "Senin yerinde olsam onu arardım."},
 {"s": "___ دروغ بگویی؛ دروغ پایه ندارد.", "c": ["مبادا", "بهتر است", "پیشنهاد"], "d": 0, "tr": "Sakın yalan söyleme; yalanın temeli yoktur."},
 {"s": "___ اینکه خودت گفتی امانت را باید برگرداند؟", "c": ["مگر نه", "چرا نه", "اگر نه"], "d": 0, "tr": "Emanetin geri verilmesi gerektiğini sen kendin söylemedin mi?"},
 {"s": "استاد ___ کرد که هر روز یک صفحه بنویسیم.", "c": ["توصیه", "سرزنش", "تکبر"], "d": 0, "tr": "Hoca her gün bir sayfa yazmamızı tavsiye etti."},
 {"s": "در زبان سعدی به جای «نکن» می~گویند «___».", "c": ["مکن", "بکن", "نکرده"], "d": 0, "tr": "Sa'dî'nin dilinde «yapma» yerine «mekon» denir."},
 {"s": "مال مردم ___ است؛ نباید به آن دست زد.", "c": ["حق~الناس", "مژدگانی", "سخاوت"], "d": 0, "tr": "İnsanların malı kul hakkıdır; ona dokunmamak gerek."},
 {"s": "حواست ___ که کیفت را در اتوبوس جا نگذاری.", "c": ["باشد", "بود", "است"], "d": 0, "tr": "Çantanı otobüste unutmamaya dikkat et."}],
"secim": [
 {"c": ["بهتر است زودتر بروی.", "بهتر است زودتر رفتی."], "d": 0, "neden": "بهتر است + istek kipi"},
 {"c": ["اگر جای تو بودم، می~رفتم.", "اگر جای تو هستم، می~رفتم."], "d": 0, "neden": "Gerçek dışı: بودم … می~رفتم"},
 {"c": ["مبادا دیر کنی!", "مبادا دیر نکنی! (sakın geç kalma anlamında)"], "d": 0, "neden": "مبادا'dan sonra fiil olumlu"},
 {"c": ["پیشنهاد می~کنم که بخوانی.", "پیشنهاد می~کنم که خواندی."], "d": 0, "neden": "پیشنهاد کردن که + istek kipi"},
 {"c": ["مگر نه اینکه دوستیم؟", "مگر نه که اینکه دوستیم؟"], "d": 0, "neden": "Kalıp: مگر نه اینکه"},
 {"c": ["بد مکن که بد افتی.", "بد مکنی که بد افتی."], "d": 0, "neden": "Klasik olumsuz emir: مکن"},
 {"c": ["بهتر نیست بپرسی؟", "بهتر نیست بپرسیدی؟"], "d": 0, "neden": "بهتر نیست + istek kipi"},
 {"c": ["حواست باشد که نیفتی.", "حواست است که نیفتی."], "d": 0, "neden": "Kalıp: حواست باشد"}],
"diyaloglar": [
 {"baslik": "Bulunan Cüzdan (Ali ve Hamid)", "durum": "Ali üniversitenin önündeki otobüs durağında içinde çok para olan bir cüzdan buldu. Arkadaşı Hamid yanında.",
  "kisiler": {"Ali": 1, "Hamid": 3}, "satirlar": [
  ["Ali", "حمید، ببین! یک کیف پول. داخلش سی میلیون تومان پول نقد است.", "Hamid, bebin! Yek kif-e pul. Dâḫelaş si milyun tomân pul-e naqd ast.", "Hamid, bak! Bir cüzdan. İçinde otuz milyon tümen nakit var."],
  ["Hamid", "وای! امروز روز شانس توست. مژدگانی~ات را بردار و بقیه را...", "Vây! Emruz ruz-e şâns-e tost. Mojdegâniyat râ bardâr va baqiye râ...", "Vay! Bugün senin şanslı günün. Müjdeliğini al, gerisini de..."],
  ["Ali", "بقیه را چه؟ این حق~الناس است، حمید.", "Baqiye râ çe? In haqqo'n-nâs ast, Hamid.", "Gerisini ne? Bu kul hakkı, Hamid."],
  ["Hamid", "شوخی کردم! ولی فکرش را بکن، صاحبش را از کجا پیدا کنی؟", "Şuḫi kardam! Vali fekraş râ bokon, sâhebaş râ az kocâ peydâ koni?", "Şaka yaptım! Ama bir düşün, sahibini nereden bulacaksın?"],
  ["Ali", "کارت ملی~اش این~جاست. اسمش «پروین اشرفی» است.", "Kârt-e melliyaş incâst. Esmaş «Parvin Aşrafi» ast.", "Kimlik kartı burada. Adı «Pervin Eşrefî»."],
  ["Hamid", "بهتر نیست کیف را به پلیس بدهی؟ دردسرش کمتر است.", "Behtar nist kif râ be polis bedahi? Dardesaraş kamtar ast.", "Cüzdanı polise versen daha iyi olmaz mı? Zahmeti daha az."],
  ["Ali", "شاید. ولی اگر جای این خانم بودم، می~خواستم زودتر پولم به دستم برسد. شاید پول اجاره~اش باشد.", "Şâyad. Vali agar câ-ye in ḫânom budam, miḫâstam zudtar pulam be dastam beresad. Şâyad pul-e ecâreaş bâşad.", "Belki. Ama bu hanımın yerinde olsam paramın bir an önce elime geçmesini isterdim. Belki kira parasıdır."],
  ["Hamid", "حق با توست. پیشنهاد می~کنم اول به شمارهٔ روی این کارت ویزیت زنگ بزنی.", "Haqq bâ tost. Pişnahâd mikonam avval be şomâre-ye ru-ye in kârt-e vizit zang bezani.", "Haklısın. Önce şu kartvizitteki numarayı aramanı öneririm."],
  ["Ali", "فکر خوبی است. حواست باشد که به کسی نگویی چقدر پول بود.", "Fekr-e ḫubi ast. Havâsat bâşad ke be kasi naguyi çeqadr pul bud.", "İyi fikir. Kimseye ne kadar para olduğunu söylememeye dikkat et."],
  ["Hamid", "چرا؟", "Çerâ?", "Neden?"],
  ["Ali", "مبادا کسی ادعا کند که مال اوست. صاحب واقعی باید خودش مبلغ را بگوید.", "Mabâdâ kasi edde'â konad ke mâl-e ust. Sâheb-e vâqe'i bâyad ḫodaş mablaq râ beguyad.", "Biri onun olduğunu iddia etmesin diye. Gerçek sahibi miktarı kendisi söylemeli."],
  ["Hamid", "آفرین، کارآگاه! راستش اولش کمی وسوسه شدم. ببخشید.", "Âfarin, kârâgâh! Râstaş avvalaş kami vasvase şodam. Bebaḫşid.", "Aferin dedektif! Doğrusu ilk başta biraz ayartıldım. Kusura bakma."],
  ["Ali", "طبیعی است؛ نفس آدم همیشه وسوسه می~کند. مهم این است که به حرفش گوش ندهیم.", "Tabi'i ast; nafs-e âdam hamiše vasvase mikonad. Mohem in ast ke be harfaş guş nadahim.", "Doğal; insanın nefsi her zaman ayartır. Önemli olan onu dinlememek."],
  ["Hamid", "پس زنگ بزن، قبل از اینکه من پشیمان شوم!", "Pas zang bezan, qabl az inke man paşimân şavam!", "O zaman ara, ben pişman olmadan önce!"]]},
 {"baslik": "Dedenin Öğüdü (Ali ve Hacı İbrahim)", "durum": "Akşam Ali, cüzdan meselesini telefonda dedesi Hacı İbrahim'e anlatıyor. Sahibi ertesi sabah gelecek.",
  "kisiler": {"Ali": 1, "Hacı İbrahim": 3}, "satirlar": [
  ["Ali", "آقاجون، صاحب کیف فردا صبح می~آید. می~گوید پول اجارهٔ خانه~اش بوده.", "Âqâcun, sâheb-e kif fardâ sobh miâyad. Miguyad pul-e ecâre-ye ḫâneaş bude.", "Dedeciğim, cüzdanın sahibi yarın sabah geliyor. Ev kirası parasıymış diyor."],
  ["Hacı İbrahim", "الحمدلله. کار درستی کردی، پسرم. امانتدار بودن از بزرگ~ترین فضیلت~هاست.", "Al-hamdo li'llâh. Kâr-e dorosti kardi, pesaram. Amânatdâr budan az bozorgtarin fazilathâst.", "Elhamdülillah. Doğru olanı yaptın oğlum. Emin olmak en büyük faziletlerdendir."],
  ["Ali", "حمید می~گفت حداقل مژدگانی بگیرم. اگر خودش اصرار کند، بگیرم؟", "Hamid migoft hadde aqal mojdegâni begiram. Agar ḫodaş esrâr konad, begiram?", "Hamid en azından müjdelik almamı söylüyordu. Kendisi ısrar ederse alayım mı?"],
  ["Hacı İbrahim", "اگر جای تو بودم، نمی~گرفتم؛ مخصوصاً از زنی که پول اجاره~اش را گم کرده. ولی اگر با دل خوش هدیه داد، حرام نیست.", "Agar câ-ye to budam, nemigereftam; maḫsusan az zani ke pul-e ecâreaş râ gom karde. Vali agar bâ del-e ḫoş hedye dâd, harâm nist.", "Senin yerinde olsam almazdım; özellikle kira parasını kaybetmiş bir kadından. Ama gönül hoşluğuyla hediye verirse haram değil."],
  ["Ali", "پس حلال است؟", "Pas halâl ast?", "Yani helal mi?"],
  ["Hacı İbrahim", "حلال است، ولی بهتر است نگیری. بگذار اجرت را از خدا بگیری.", "Halâl ast, vali behtar ast nagiri. Begozâr acrat râ az Ḫodâ begiri.", "Helal, ama almaman daha iyi. Bırak ecrini Allah'tan al."],
  ["Ali", "آقاجون، چرا بعضی~ها این~قدر راحت مال مردم را می~خورند؟", "Âqâcun, çerâ ba'zihâ in-qadr râhat mâl-e mardom râ miḫorand?", "Dedeciğim, neden bazıları insanların malını bu kadar rahat yiyor?"],
  ["Hacı İbrahim", "طمع، پسرم. طمع چشم را کور می~کند. آدم قانع هیچ~وقت فقیر نیست.", "Tama', pesaram. Tama' çeşm râ kur mikonad. Âdam-e qâne' hiçvaqt faqir nist.", "Tamah oğlum. Tamah gözü kör eder. Kanaatkâr insan hiçbir zaman fakir değildir."],
  ["Ali", "مگر نه اینکه پیامبر فرمود برای کامل کردن اخلاق آمده؟", "Magar na inke payâmbar farmud barâ-ye kâmel kardan-e aḫlâq âmade?", "Peygamber ahlakı tamamlamak için geldiğini buyurmadı mı?"],
  ["Hacı İbrahim", "چرا. «إِنَّمَا بُعِثْتُ لِأُتَمِّمَ صَالِحَ الْأَخْلَاقِ». دین بی~اخلاق مثل درخت بی~میوه است.", "Çerâ. «Innamâ bo'istu li-otammima sâleha'l-aḫlâq». Din-e biaḫlâq mesl-e deraḫt-e bimive ast.", "Elbette. «Ben ancak güzel ahlakı tamamlamak için gönderildim.» Ahlaksız din meyvesiz ağaç gibidir."],
  ["Ali", "و حمید را چه کنم؟ از حرفش ناراحت شدم.", "Va Hamid râ çe konam? Az harfaş nârâhat şodam.", "Peki Hamid'e ne yapayım? Sözüne üzüldüm."],
  ["Hacı İbrahim", "مبادا سرزنشش کنی! خودش پشیمان شد. بخشش از بزرگی است.", "Mabâdâ sarzanaşaş koni! Ḫodaş paşimân şod. Baḫşeş az bozorgi ast.", "Sakın onu azarlama! Kendisi pişman oldu. Bağışlamak büyüklüktendir."],
  ["Ali", "چشم، آقاجون. یادم می~ماند.", "Çeşm, âqâcun. Yâdam mimânad.", "Başüstüne dedeciğim. Aklımda kalacak."],
  ["Hacı İbrahim", "خدا حفظت کند. سلام مرا به آن خانم برسان.", "Ḫodâ hefzat konad. Salâm-e marâ be ân ḫânom berasân.", "Allah seni korusun. O hanıma selamımı ilet."]]}],
"esle": [
 ["بهتر است + …", "فعل التزامی"],
 ["«مبادا دیر کنی» یعنی …", "Sakın geç kalma."],
 ["«مکن» در فارسی امروز", "نکن"],
 ["«اگر جای تو بودم» یعنی …", "Senin yerinde olsam"],
 ["کتاب اخلاق خواجه نصیر", "اخلاق ناصری"],
 ["«بنی آدم اعضای یکدیگرند» از …", "گلستان سعدی"]],
"okuma": {"baslik": "اخلاق در ادب فارسی", "baslikTr": "Fars Edebiyatında Ahlak", "paragraflar": [
 ["اخلاق در فرهنگ ایرانی~اسلامی جایگاهی بلند دارد. در حدیثی که امام احمد روایت کرده، پیامبر می~فرماید: «من فقط برای کامل کردن اخلاق نیکو فرستاده شده~ام.» به همین دلیل، دانشمندان مسلمان کتاب~های بسیاری دربارهٔ تهذیب نفس نوشتند. یکی از مشهورترین آنها «اخلاق ناصری» است که خواجه نصیرالدین توسی، دانشمند بزرگ سدهٔ هفتم هجری، به زبان فارسی نوشت.",
  "Ahlakın İran-İslam kültüründe yüksek bir yeri vardır. İmam Ahmed'in rivayet ettiği bir hadiste Peygamber «Ben ancak güzel ahlakı tamamlamak için gönderildim» buyurur. Bu yüzden Müslüman âlimler nefsin terbiyesi hakkında pek çok kitap yazdı. En meşhurlarından biri, hicrî yedinci asrın büyük âlimi Nasîrüddin Tûsî'nin Farsça yazdığı «Ahlâk-ı Nâsırî»dir."],
 ["خواجه نصیر این کتاب را بر پایهٔ کتاب عربی «تهذیب~الاخلاق» ابن مسکویه نوشت، اما آن را فقط ترجمه نکرد. او کتابش را سه بخش کرد: بخش اول دربارهٔ اخلاق فرد و فضیلت~ها و رذیلت~های نفس است؛ بخش دوم دربارهٔ «تدبیر منزل»، یعنی ادارهٔ خانه و تربیت فرزند؛ و بخش سوم دربارهٔ «سیاست مُدُن»، یعنی ادارهٔ جامعه. به نظر او، انسان خوب باید هم با خودش، هم با خانواده~اش و هم با جامعه درست رفتار کند.",
  "Hâce Nasîr bu kitabı İbn Miskeveyh'in Arapça «Tehzîbü'l-Ahlâk»ına dayanarak yazdı, ama onu sadece tercüme etmedi. Kitabını üç bölüme ayırdı: Birinci bölüm ferdin ahlakı, nefsin faziletleri ve rezaletleri hakkındadır; ikincisi «tedbîr-i menzil», yani ev yönetimi ve çocuk terbiyesi hakkında; üçüncüsü «siyâset-i müdün», yani toplumun yönetimi hakkında. Ona göre iyi insan hem kendisiyle hem ailesiyle hem toplumla doğru davranmalıdır."],
 ["سعدی شیرازی همین درس~ها را به زبانی ساده~تر و شیرین~تر بیان کرد. او در گلستان، در حکایتی که کنار آرامگاه یحیای پیامبر در دمشق رخ می~دهد، این بیت~های مشهور را آورده است: «بنی آدم اعضای یکدیگرند / که در آفرینش ز یک گوهرند / چو عضوی به درد آورد روزگار / دگر عضوها را نماند قرار.» سعدی در جای دیگر اندرز می~دهد که حتی به دشمن هم آزار نرسان، چون شاید روزی دوست شود؛ و سفارش می~کند که هر رازی را حتی با دوست در میان نگذاری. اخلاق سعدی اخلاق خیرخواهی و انصاف است.",
  "Şirazlı Sa'dî aynı dersleri daha sade ve daha tatlı bir dille anlattı. Gülistan'da, Şam'da Yahya Peygamber'in türbesi yanında geçen bir hikâyede şu meşhur beyitleri getirir: «Âdemoğulları birbirinin uzvudur / ki yaratılışta bir cevherdendir / Zaman bir uzvu acıya düşürünce / öbür uzuvlara huzur kalmaz.» Sa'dî başka bir yerde düşmana bile zarar vermemeyi öğütler, çünkü belki bir gün dost olur; her sırrı dostla bile paylaşmamayı da tavsiye eder. Sa'dî'nin ahlakı iyilik isteme ve insaf ahlakıdır."]],
 "sorular": [
  {"s": "«اخلاق ناصری» را چه کسی نوشت؟", "tr": "«Ahlâk-ı Nâsırî»yi kim yazdı?", "c": ["خواجه نصیرالدین توسی", "سعدی", "ابن سینا"], "d": 0},
  {"s": "این کتاب بر پایهٔ کدام کتاب نوشته شد؟", "tr": "Bu kitap hangi kitaba dayanarak yazıldı?", "c": ["تهذیب~الاخلاق ابن مسکویه", "گلستان", "شاهنامه"], "d": 0},
  {"s": "بخش دوم «اخلاق ناصری» دربارهٔ چیست؟", "tr": "«Ahlâk-ı Nâsırî»nin ikinci bölümü ne hakkında?", "c": ["ادارهٔ خانه و تربیت فرزند", "ادارهٔ جنگ", "شعر و موسیقی"], "d": 0},
  {"s": "حکایت «بنی آدم» کجا رخ می~دهد؟", "tr": "«Âdemoğulları» hikâyesi nerede geçer?", "c": ["کنار آرامگاه یحیای پیامبر در دمشق", "در شیراز", "در بغداد"], "d": 0},
  {"s": "چرا سعدی می~گوید به دشمن آزار نرسان؟", "tr": "Sa'dî neden düşmana zarar verme der?", "c": ["چون شاید روزی دوست شود.", "چون دشمن قوی است.", "چون آزار حلال است."], "d": 0}]},
"kur": [
 {"tr": "Biraz dinlenmen daha iyi olur.", "parca": ["بهتر است", "کمی", "استراحت", "کنی."], "sahte": ["کردی.", "بهتر بود"]},
 {"tr": "Senin yerinde olsam onu geri verirdim.", "parca": ["اگر جای تو", "بودم،", "آن را", "برمی~گرداندم."], "sahte": ["باشم،", "برگردانم."]},
 {"tr": "Sakın para için şerefini satma!", "parca": ["مبادا", "به خاطر پول", "شرافتت را", "بفروشی!"], "sahte": ["نفروشی!", "فروختی!"]},
 {"tr": "Bu kul hakkıdır.", "parca": ["این", "حق~الناس", "است."], "sahte": ["مژدگانی", "حلالی"]}],
"kelimeler": [
 {"k": "فضیلت", "ok": "fazilat", "t": "isim", "tr": "fazilet, erdem", "tanim": "ویژگی خوب اخلاقی، مانند راستی و بخشش.", "tanimTr": "Doğruluk ve cömertlik gibi güzel ahlaki özellik.", "ornek": "صبر از بزرگ~ترین فضیلت~هاست.", "ornekOk": "Sabr az bozorgtarin fazilathâst.", "ornekTr": "Sabır en büyük faziletlerdendir.", "bicim": ["فضیلت", "فضیلت~ها", "فضیلت~هاست"]},
 {"k": "رذیلت", "ok": "razilat", "t": "isim", "tr": "rezalet, kötü huy", "tanim": "ویژگی بد اخلاقی، مانند دروغ و حسد.", "tanimTr": "Yalan ve haset gibi kötü ahlaki özellik.", "ornek": "تکبر رذیلتی است که دوستان را دور می~کند.", "ornekOk": "Takabbor razilati ast ke dustân râ dur mikonad.", "ornekTr": "Kibir dostları uzaklaştıran bir kötü huydur.", "bicim": ["رذیلت", "رذیلت~ها", "رذیلتی", "رذیلت~های"]},
 {"k": "امانتدار", "ok": "amânatdâr", "t": "sıfat", "tr": "emin, emanete sadık", "tanim": "کسی که امانت مردم را سالم نگه می~دارد و برمی~گرداند.", "tanimTr": "İnsanların emanetini sağlam tutup geri veren kişi.", "ornek": "پیامبر را پیش از بعثت «امین» یعنی امانتدار می~نامیدند.", "ornekOk": "Payâmbar râ piş az be'sat «Amin» ya'ni amânatdâr minâmidand.", "ornekTr": "Peygambere peygamberlikten önce «Emîn», yani emanete sadık derlerdi.", "bicim": ["امانتدار", "امانتداری"]},
 {"k": "درستکاری", "ok": "dorostkâri", "t": "isim", "tr": "dürüstlük", "tanim": "کار را درست و بدون فریب انجام دادن.", "tanimTr": "İşi doğru ve hilesiz yapma.", "ornek": "او به درستکاری در بازار معروف است.", "ornekOk": "U be dorostkâri dar bâzâr ma'ruf ast.", "ornekTr": "Çarşıda dürüstlüğüyle tanınır."},
 {"k": "وسوسه", "ok": "vasvase", "t": "isim", "tr": "vesvese, ayartma", "tanim": "خواستی در دل که آدم را به کار بد می~کشاند.", "tanimTr": "İnsanı kötü işe çeken içteki istek.", "ornek": "در برابر وسوسهٔ دروغ مقاومت کرد.", "ornekOk": "Dar barâbar-e vasvase-ye doruq moqâvemat kard.", "ornekTr": "Yalanın ayartmasına direndi.", "bicim": ["وسوسه", "وسوسهٔ"]},
 {"k": "اندرز", "ok": "andarz", "t": "isim", "tr": "öğüt", "tanim": "سخنی که برای راهنمایی و خیر کسی گفته می~شود.", "tanimTr": "Birine yol göstermek ve iyiliği için söylenen söz.", "ornek": "اندرزهای پدربزرگ را هرگز فراموش نمی~کنم.", "ornekOk": "Andarzhâ-ye pedarbozorg râ hargez farâmuş nemikonam.", "ornekTr": "Dedemin öğütlerini asla unutmam.", "bicim": ["اندرز", "اندرزهای"]},
 {"k": "توصیه", "ok": "towsiye", "t": "isim", "tr": "tavsiye", "tanim": "پیشنهاد کردن کاری به کسی برای خیر او.", "tanimTr": "Birinin iyiliği için bir işi önerme.", "ornek": "به توصیهٔ دکتر، هر روز پیاده~روی می~کنم.", "ornekOk": "Be towsiye-ye doktor, har ruz piyâderavi mikonam.", "ornekTr": "Doktorun tavsiyesiyle her gün yürüyüş yapıyorum.", "bicim": ["توصیه", "توصیهٔ"]},
 {"k": "سرزنش", "ok": "sarzaneş", "t": "isim", "tr": "azar, kınama", "tanim": "گفتن اشتباه کسی به او با تندی.", "tanimTr": "Birinin hatasını ona sertçe söyleme.", "ornek": "سرزنش زیاد بچه را لجباز می~کند.", "ornekOk": "Sarzaneş-e ziyâd baççe râ lacbâz mikonad.", "ornekTr": "Çok azar çocuğu inatçı yapar.", "bicim": ["سرزنش", "سرزنشش", "سرزنش~های"]},
 {"k": "تکبر", "ok": "takabbor", "t": "isim", "tr": "kibir", "tanim": "خود را از دیگران بالاتر دیدن.", "tanimTr": "Kendini başkalarından üstün görme.", "ornek": "تکبر علم را از دل بیرون می~کند.", "ornekOk": "Takabbor elm râ az del birun mikonad.", "ornekTr": "Kibir ilmi kalpten çıkarır."},
 {"k": "بخشش", "ok": "baḫşeş", "t": "isim", "tr": "bağış; affetme", "tanim": "گذشتن از خطای کسی؛ همچنین دادن چیزی بدون عوض.", "tanimTr": "Birinin hatasını bağışlama; ayrıca karşılıksız bir şey verme.", "ornek": "بخشش دل را آرام می~کند.", "ornekOk": "Baḫşeş del râ ârâm mikonad.", "ornekTr": "Affetmek kalbi huzura kavuşturur."},
 {"k": "سخاوت", "ok": "saḫâvat", "t": "isim", "tr": "cömertlik", "tanim": "بخشیدن مال به دیگران با دل خوش.", "tanimTr": "Malını gönül hoşluğuyla başkalarına verme.", "ornek": "حاتم طایی به سخاوت مشهور است.", "ornekOk": "Hâtam-e Tâ'i be saḫâvat maşhur ast.", "ornekTr": "Hâtem-i Tâî cömertliğiyle meşhurdur.", "bicim": ["سخاوت", "سخاوتش"]},
 {"k": "حلال", "ok": "halâl", "t": "sıfat", "tr": "helal", "tanim": "آنچه در دین اجازه داده شده است.", "tanimTr": "Dinde izin verilen şey.", "ornek": "روزی حلال برکت دارد.", "ornekOk": "Ruzi-ye halâl barakat dârad.", "ornekTr": "Helal rızıkta bereket vardır."},
 {"k": "حرام", "ok": "harâm", "t": "sıfat", "tr": "haram", "tanim": "آنچه در دین منع شده است.", "tanimTr": "Dinde yasaklanmış şey.", "ornek": "خوردن مال یتیم حرام است.", "ornekOk": "Ḫordan-e mâl-e yatim harâm ast.", "ornekTr": "Yetim malı yemek haramdır."},
 {"k": "حق~الناس", "ok": "haqqo'n-nâs", "t": "isim", "tr": "kul hakkı", "tanim": "حقی که مردم بر گردن کسی دارند، مانند مال و آبروی آنها.", "tanimTr": "İnsanların birinin üzerindeki hakkı; malları ve itibarları gibi.", "ornek": "حق~الناس را باید پیش از مرگ ادا کرد.", "ornekOk": "Haqqo'n-nâs râ bâyad piş az marg adâ kard.", "ornekTr": "Kul hakkını ölmeden önce ödemek gerek."},
 {"k": "خیرخواه", "ok": "ḫeyrḫâh", "t": "sıfat", "tr": "hayırhah, iyilik isteyen", "tanim": "کسی که خوبی دیگران را می~خواهد.", "tanimTr": "Başkalarının iyiliğini isteyen kişi.", "ornek": "دوست خیرخواه عیب تو را به خودت می~گوید.", "ornekOk": "Dust-e ḫeyrḫâh eyb-e to râ be ḫodat miguyad.", "ornekTr": "Hayırhah dost ayıbını sana kendine söyler.", "bicim": ["خیرخواه", "خیرخواهی"]},
 {"k": "منصف", "ok": "monsef", "t": "sıfat", "tr": "insaflı, adil", "tanim": "کسی که درست و بی~طرف داوری می~کند.", "tanimTr": "Doğru ve tarafsız hüküm veren kişi.", "ornek": "داور منصفی بود و به هر دو تیم احترام گذاشت.", "ornekOk": "Dâvar-e monsefi bud va be har do tim ehterâm gozâşt.", "ornekTr": "İnsaflı bir hakemdi, iki takıma da saygı gösterdi.", "bicim": ["منصف", "منصفی", "انصاف"]},
 {"k": "شرافت", "ok": "şerâfat", "t": "isim", "tr": "şeref, onur", "tanim": "ارزش و آبرویی که آدم با کار درست به دست می~آورد.", "tanimTr": "İnsanın doğru işle kazandığı değer ve itibar.", "ornek": "او شرافتش را به هیچ قیمتی نفروخت.", "ornekOk": "U şerâfataş râ be hiç qeymati naforuḫt.", "ornekTr": "Şerefini hiçbir fiyata satmadı.", "bicim": ["شرافت", "شرافتش", "شرافتت"]},
 {"k": "تهذیب", "ok": "tahzib", "t": "isim", "tr": "tehzip, arındırma (nefis)", "tanim": "پاک کردن نفس از صفت~های بد.", "tanimTr": "Nefsi kötü sıfatlardan temizleme.", "ornek": "تهذیب نفس کار یک عمر است.", "ornekOk": "Tahzib-e nafs kâr-e yek omr ast.", "ornekTr": "Nefis terbiyesi bir ömürlük iştir."},
 {"k": "نفس", "ok": "nafs", "t": "isim", "tr": "nefis", "tanim": "خود درونی انسان، به~ویژه بخشی که به خواسته~ها میل دارد.", "tanimTr": "İnsanın iç benliği, özellikle isteklere meyleden yanı.", "ornek": "پیروزی بر نفس از پیروزی بر دشمن سخت~تر است.", "ornekOk": "Piruzi bar nafs az piruzi bar doşman saḫttar ast.", "ornekTr": "Nefse galip gelmek düşmana galip gelmekten zordur.", "bicim": ["نفس", "نفسم"]},
 {"k": "قانع", "ok": "qâne'", "t": "sıfat", "tr": "kanaatkâr; ikna olmuş", "tanim": "کسی که به آنچه دارد راضی است؛ همچنین کسی که دلیلی را پذیرفته.", "tanimTr": "Elindekiyle yetinen kişi; ayrıca bir delili kabul etmiş kişi.", "ornek": "آدم قانع آرامش بیشتری دارد.", "ornekOk": "Âdam-e qâne' ârâmeş-e bištari dârad.", "ornekTr": "Kanaatkâr insanın huzuru daha çoktur.", "bicim": ["قانع", "قناعت", "قانع~اش"]},
 {"k": "مژدگانی", "ok": "mojdegâni", "t": "isim", "tr": "müjdelik, bulana verilen ödül", "tanim": "پولی که به کسی می~دهند که خبر خوش آورده یا چیز گم~شده را پیدا کرده.", "tanimTr": "İyi haber getirene ya da kayıp bir şeyi bulana verilen para.", "ornek": "برای پیدا کردن گربه~ام مژدگانی گذاشتم.", "ornekOk": "Barâ-ye peydâ kardan-e gorbeam mojdegâni gozâştam.", "ornekTr": "Kedimi bulana müjdelik koydum.", "bicim": ["مژدگانی", "مژدگانی~ات"]},
 {"k": "طمع", "ok": "tama'", "t": "isim", "tr": "tamah, açgözlülük", "tanim": "خواستن بیش از حق خود، به~ویژه مال.", "tanimTr": "Hakkından fazlasını, özellikle malı isteme.", "ornek": "طمع آدم را به دام می~اندازد.", "ornekOk": "Tama' âdam râ be dâm miandâzad.", "ornekTr": "Tamah insanı tuzağa düşürür."}],
"hikaye": {"baslik": "کیف پول خانم اشرفی", "baslikTr": "Eşrefî Hanım'ın Cüzdanı", "paragraflar": [
 ["عصر یک روز سرد، علی و دوستش حمید در ایستگاه اتوبوس جلوی دانشگاه منتظر بودند. علی کیف پول قهوه~ای کهنه~ای روی زمین دید. بازش کرد و جا خورد: سی میلیون تومان پول نقد، یک کارت ملی و چند رسید. حمید سوت زد و با خنده گفت: «امروز روز شانس توست! مژدگانی~ات را بردار و بقیه را خرج کن.»",
  "Soğuk bir günün akşamüstü Ali ve arkadaşı Hamid üniversitenin önündeki otobüs durağında bekliyordu. Ali yerde eski, kahverengi bir cüzdan gördü. Açtı ve şaşırdı: otuz milyon tümen nakit, bir kimlik kartı ve birkaç makbuz. Hamid ıslık çaldı ve gülerek dedi ki: «Bugün senin şanslı günün! Müjdeliğini al, gerisini harca.»"],
 ["علی جدی نگاهش کرد: «مگر نه اینکه این حق~الناس است؟» حمید گفت که شوخی کرده، اما علی در چشمش برق کوچکی از طمع دیده بود. خود علی هم یک لحظه وسوسه شد؛ با این پول می~توانست لپ~تاپ تازه~ای بخرد. ولی زود آن فکر را از سرش بیرون کرد. پدربزرگش همیشه می~گفت: «نفس آدم مثل بچهٔ لوس است؛ اگر هر چه خواست به او بدهی، هرگز بزرگ نمی~شود.»",
  "Ali ona ciddi ciddi baktı: «Bu kul hakkı değil mi?» Hamid şaka yaptığını söyledi, ama Ali gözünde küçük bir tamah parıltısı görmüştü. Ali'nin kendisi de bir an ayartıldı; bu parayla yeni bir dizüstü bilgisayar alabilirdi. Ama hemen o düşünceyi kafasından attı. Dedesi hep derdi ki: «İnsanın nefsi şımarık çocuk gibidir; ne isterse verirsen asla büyümez.»"],
 ["حمید پیشنهاد کرد که کیف را به پلیس بدهند. علی گفت: «اگر جای صاحبش بودم، دلم می~خواست زودتر خبردار شوم.» در کیف کارت ویزیت یک خیاطی بود. زنگ زدند. صدای زنی لرزان جواب داد: پروین اشرفی، خیاط پنجاه~ساله~ای که آن روز پول اجارهٔ سه ماه خانه~اش را از بانک گرفته و گم کرده بود. علی گفت: «خانم، حواستان باشد؛ لطفاً مبلغ را خودتان بگویید.» خانم اشرفی مبلغ را درست گفت و گریه کرد.",
  "Hamid cüzdanı polise vermeyi önerdi. Ali: «Sahibinin yerinde olsam bir an önce haber almak isterdim» dedi. Cüzdanda bir terzi dükkânının kartviziti vardı. Aradılar. Titrek bir kadın sesi cevap verdi: Pervin Eşrefî, o gün evinin üç aylık kirasını bankadan çekip kaybetmiş elli yaşında bir terzi. Ali: «Hanımefendi, lütfen miktarı kendiniz söyleyin» dedi. Eşrefî Hanım miktarı doğru söyledi ve ağladı."],
 ["آن شب علی ماجرا را به حاج ابراهیم گفت. پدربزرگ گفت: «امانتدار بودن از بزرگ~ترین فضیلت~هاست. پیامبر را پیش از بعثت هم «امین» می~نامیدند.» علی پرسید که اگر خانم اشرفی مژدگانی بدهد، بگیرد یا نه. پدربزرگ گفت: «حرام نیست و اگر با دل خوش بدهد حلال است، ولی توصیهٔ من این است که نگیری. اگر جای تو بودم، نمی~گرفتم. بگذار اجرت را از خدا بگیری.» بعد اندرز دیگری هم داد: «مبادا حمید را سرزنش کنی. او پشیمان شد. بخشش از بزرگی است.»",
  "O gece Ali olanları Hacı İbrahim'e anlattı. Dedesi dedi ki: «Emin olmak en büyük faziletlerdendir. Peygambere peygamberlikten önce de «Emîn» derlerdi.» Ali, Eşrefî Hanım müjdelik verirse alıp almaması gerektiğini sordu. Dedesi: «Haram değil, gönül hoşluğuyla verirse helaldir, ama benim tavsiyem almaman. Senin yerinde olsam almazdım. Bırak ecrini Allah'tan al.» Sonra bir öğüt daha verdi: «Sakın Hamid'i azarlama. Pişman oldu. Bağışlamak büyüklüktendir.»"],
 ["صبح فردا خانم اشرفی با پسر کوچکش به دانشگاه آمد. کیف را گرفت، پول را شمرد و پاکتی به طرف علی دراز کرد: «این مژدگانی شماست.» علی با احترام گفت: «خانم، خدا خیرتان بدهد؛ ولی من کاری نکردم که پاداش بخواهد. این پول مال خانهٔ شماست.» خانم اشرفی اصرار کرد، اما علی قانع~اش کرد که پاکت را برای پسرش نگه دارد. خانم اشرفی گفت: «پسرم، این آقا را خوب نگاه کن. شرافت یعنی این.»",
  "Ertesi sabah Eşrefî Hanım küçük oğluyla üniversiteye geldi. Cüzdanı aldı, parayı saydı ve Ali'ye bir zarf uzattı: «Bu sizin müjdeliğiniz.» Ali saygıyla dedi ki: «Hanımefendi, Allah sizden razı olsun; ama ben ödül gerektiren bir şey yapmadım. Bu para sizin evinizin.» Eşrefî Hanım ısrar etti, ama Ali zarfı oğlu için saklaması gerektiğine onu ikna etti. Eşrefî Hanım: «Oğlum, bu beye iyi bak. Şeref budur» dedi."],
 ["همه~چیز را حمید از دور دید. بعدازظهر پیش علی آمد و گفت: «راستش دیروز کمی وسوسه شده بودم. ببخش.» علی دستش را فشرد: «طبیعی است. مهم این است که آدم به حرف نفسش گوش ندهد.» حمید گفت: «بهتر نیست با هم یک کار خیر بکنیم؟ خانم اشرفی گفت مغازه~اش اجاره~اش عقب افتاده.» علی خندید: «حالا تو داری به من اندرز می~دهی؟» و دو دوست تصمیم گرفتند هفته~ای یک روز در خیاطی او به حساب~هایش کمک کنند.",
  "Hamid her şeyi uzaktan gördü. Öğleden sonra Ali'nin yanına gelip dedi ki: «Doğrusu dün biraz ayartılmıştım. Affet.» Ali elini sıktı: «Doğal. Önemli olan insanın nefsinin sözünü dinlememesi.» Hamid: «Birlikte bir hayır işi yapsak daha iyi olmaz mı? Eşrefî Hanım dükkânının kirasının geciktiğini söyledi.» Ali güldü: «Şimdi sen mi bana öğüt veriyorsun?» İki arkadaş haftada bir gün terzi dükkânında hesaplarına yardım etmeye karar verdi."],
 ["آن شب علی در دفترش بیت~های سعدی را نوشت که در مدرسه حفظ کرده بود: «بنی آدم اعضای یکدیگرند / که در آفرینش ز یک گوهرند.» زیرش نوشت: «اخلاق با سخاوت و تکبر نکردن آغاز می~شود، نه با سخنرانی. درستکاری یعنی وقتی کسی نگاهت نمی~کند هم منصف و خیرخواه باشی. تهذیب نفس کار یک روز نیست؛ جنگ هر روزه با رذیلت~های کوچک است.»",
  "O gece Ali okulda ezberlediği Sa'dî beyitlerini defterine yazdı: «Âdemoğulları birbirinin uzvudur / ki yaratılışta bir cevherdendir.» Altına şunu yazdı: «Ahlak nutukla değil, cömertlik ve kibirlenmemekle başlar. Dürüstlük, kimse sana bakmazken de insaflı ve hayırhah olmaktır. Nefis terbiyesi bir günlük iş değil; küçük kötü huylarla her gün savaşmaktır.»"]],
 "sorular": [
  {"s": "علی در ایستگاه اتوبوس چه پیدا کرد؟", "tr": "Ali otobüs durağında ne buldu?", "c": ["یک کیف پول با سی میلیون تومان", "یک گوشی", "یک کتاب"], "d": 0},
  {"s": "علی چرا خواست صاحب کیف خودش مبلغ را بگوید؟", "tr": "Ali neden miktarı cüzdan sahibinin kendisinin söylemesini istedi?", "c": ["تا مطمئن شود که صاحب واقعی است.", "چون پول را نشمرده بود.", "چون حمید خواسته بود."], "d": 0},
  {"s": "پول کیف برای چه بود؟", "tr": "Cüzdandaki para ne içindi?", "c": ["اجارهٔ سه ماه خانه", "خرید لپ~تاپ", "سفر حج"], "d": 0},
  {"s": "حاج ابراهیم دربارهٔ مژدگانی چه گفت؟", "tr": "Hacı İbrahim müjdelik hakkında ne dedi?", "c": ["حرام نیست، ولی بهتر است نگیرد.", "حتماً بگیرد.", "حرام است."], "d": 0},
  {"s": "علی با پاکت مژدگانی چه کرد؟", "tr": "Ali müjdelik zarfını ne yaptı?", "c": ["خانم اشرفی را قانع کرد آن را برای پسرش نگه دارد.", "آن را گرفت.", "آن را به حمید داد."], "d": 0},
  {"s": "حمید چه پیشنهادی داد؟", "tr": "Hamid ne önerdi?", "c": ["با هم در خیاطی خانم اشرفی کمک کنند.", "کیف دیگری پیدا کنند.", "به سفر بروند."], "d": 0},
  {"s": "به نظر علی، درستکاری یعنی چه؟", "tr": "Ali'ye göre dürüstlük nedir?", "c": ["منصف بودن حتی وقتی کسی نگاهت نمی~کند", "سخنرانی دربارهٔ اخلاق", "پول زیاد داشتن"], "d": 0}],
 "ozet": {"tr": "Ali bulduğu cüzdanı sahibine geri verdi, müjdeliği reddetti ve ayartılan arkadaşını affetti.", "parca": ["علی", "کیف پول را به صاحبش برگرداند،", "مژدگانی را نگرفت", "و دوستش را", "که وسوسه شده بود بخشید."], "sahte": ["پول را خرج کرد", "به پلیس دروغ گفت"]}}
}

if __name__ == "__main__":
    yaz(U)
