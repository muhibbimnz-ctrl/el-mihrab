# C1 Ünite 7 — Hâfız Şerhi (şiir dilinin özellikleri: kaynaştırma کآخر / زآن / گر; eski anlamlı fiil «نمود» = göründü; ünlem «چه»; «همی» + şimdiki; olumsuz emir «مشو»; mülemma (Arapça-Farsça karışık beyit); مطلع / مقطع / تخلص; zahirî ve bâtınî okuma)
# Kaynak kontrolü: Metin — Hâfız Dîvânı, 1. gazel (ganjoor.net/hafez/ghazal/sh1), harekesiz aynen:
#   مطلع: «الا یا ایها الساقی ادر کأسا و ناولها / که عشق آسان نمود اول ولی افتاد مشکل~ها»
#   2. beyit: «به بوی نافه~ای کآخر صبا زآن طره بگشاید / ز تاب جعد مشکینش چه خون افتاد در دل~ها»
#   مقطع: «حضوری گر همی~خواهی از او غایب مشو حافظ / متی ما تلق من تهوی دع الدنیا و اهملها»
#   TDV İA «Hâfız-ı Şîrâzî»: 792/1390 (791 de verilir) Şîraz'da öldü, Hâfıziye'de gömülü; doğumu 717–726 arası (kaynaklar farklı); lakapları Lisânü'l-gayb ve Tercümânü'l-esrâr; Dîvân'ı geleneksel olarak Gülendam'a bağlanır ama erken nüshalar derlemenin hayattayken başladığını gösterir; nüshalarda gazel sayısı farklıdır; Türkçe şerhler: Sürûrî (en eskisi), Şem'î, Sûdî Bosnevî (en iyisi sayılır; Bulak 1250); tefe'ül: belli bir duadan sonra Dîvân rastgele açılır, sağ ya da sol sayfadaki gazel fal sayılır.
#   Mülemma beytin Arapça mısralarının kime ait olduğu tartışması bilinçli olarak anlatılmadı (doğrulanamayan nispet). Kişiler kurgudur.
# Çalıştır: python3 tools/farsca/c1_07.py  →  data/farsca-ders/c1-07.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "c1-07",
"giris": {"baslik": "Dîvân'ın İlk Kapısı", "cumleler": [
 ["الا یا ایها الساقی ادر کأسا و ناولها", "Alâ yâ ayyoha s-sâqi, adar ka'san va nâvelhâ", "Ey sâkî, kadehi dolaştır ve onu sun!"],
 ["که عشق آسان نمود اول ولی افتاد مشکل~ها", "Ke eşq âsân nemud avval vali oftâd moşkelhâ", "Çünkü aşk önce kolay göründü ama müşkiller düştü."],
 ["این بیت، مطلع نخستین غزل دیوان حافظ است.", "In beyt, matla'-e noḫostin qazal-e divân-e Hâfez ast.", "Bu beyit Hâfız divanının ilk gazelinin matlaıdır."],
 ["مصراع اول عربی است و مصراع دوم فارسی؛ به این ملمع می~گویند.", "Mesrâ'-e avval arabi ast va mesrâ'-e dovvom fârsi; be in molamma' miguyand.", "İlk mısra Arapça, ikincisi Farsçadır; buna mülemma denir."],
 ["«نمود» در این بیت یعنی «به نظر آمد».", "«Nemud» dar in beyt ya'ni «be nazar âmad».", "Bu beyitte «nümûd», «göründü» demektir."],
 ["حافظ را لسان~الغیب نامیده~اند.", "Hâfez râ Lesân ol-Qeyb nâmide-and.", "Hâfız'a Lisânü'l-gayb adı verilmiştir."]]},
"gramer": {
 "baslik": "Şiir Dilini Çözmek",
 "aciklama": "Hâfız'ın bir beyti birkaç kelimeye çok anlam sığdırır. Şerh etmek için önce şiir dilinin «sıkıştırma» tekniklerini tanımak gerekir.<br><br><b>1. Kaynaştırma:</b> <span class='fa'>کآخر</span> = <span class='fa'>که آخر</span>; <span class='fa'>زآن</span> = <span class='fa'>از آن</span>; <span class='fa'>ز</span> = <span class='fa'>از</span>; <span class='fa'>گر</span> = <span class='fa'>اگر</span>.<br><b>2. Eski anlamlı fiil:</b> <span class='fa'>نمود</span> burada «yaptı» değil, «göründü»dür: <span class='fa'>عشق آسان نمود اول</span> = «aşk önce kolay göründü». <span class='fa'>افتاد</span> = «düştü, ortaya çıktı».<br><b>3. Ünlem «چه»:</b> <span class='fa'>چه خون افتاد در دل~ها</span> = «gönüllere ne kanlar düştü!» — soru değil, hayret.<br><b>4. «همی» ve olumsuz emir:</b> <span class='fa'>همی~خواهی</span> = <span class='fa'>می~خواهی</span>; <span class='fa'>مشو</span> = <span class='fa'>نشو</span>.<br><b>5. Devrik dizim:</b> Vezin ve kafiye için öğeler yer değiştirir: <span class='fa'>به بوی نافه~ای کآخر صبا زآن طره بگشاید</span> → düz sıra: <span class='fa'>به امید بوی نافه~ای که صبا آخر از آن طره بگشاید</span>.<br><b>6. Gazelin yapısı:</b> <span class='fa'>مطلع</span> (ilk beyit, iki mısraı kafiyeli), <span class='fa'>مقطع</span> (son beyit, çoğu zaman şairin mahlası/<span class='fa'>تخلص</span> ile). <span class='fa'>ملمع</span>: Arapça ve Farsça mısraların karıştığı beyit.<br><b>7. İki okuma:</b> Şârihler Hâfız'ı kimi zaman <span class='fa'>ظاهری</span> (sevgili, sâkî, kadeh), kimi zaman <span class='fa'>عارفانه</span> / <span class='fa'>باطنی</span> (ilâhî aşk, mânevî sarhoşluk) okur. İyi şerh iki okumayı da gösterir ve hangisinin metinde nasıl desteklendiğini söyler.",
 "tablolar": [
  {"baslik": "Kaynaştırmalar", "satirlar": [
   ["Şiirde", "Açık biçim", "Türkçe"],
   ["کآخر", "که آخر", "ki sonunda"],
   ["زآن", "از آن", "ondan"],
   ["ز", "از", "-den"],
   ["گر", "اگر", "eğer"],
   ["همی~خواهی", "می~خواهی", "istiyorsun"],
   ["مشو", "نشو", "olma"]],
   "renk": ["o", "", ""]},
  {"baslik": "1. gazel: üç beyit, üç şerh notu", "satirlar": [
   ["Beyit", "Zor nokta", "Açıklama"],
   ["مطلع", "نمود / افتاد", "göründü / ortaya çıktı"],
   ["2. beyit", "نافه، طره، جعد", "misk kesesi, perçem, kıvırcık saç"],
   ["مقطع", "مصراع عربی", "«Sevdiğine kavuşunca dünyayı bırak, terk et»"]],
   "renk": ["o", "", ""]}],
 "kartBaslik": "Şiir Dili (dokun, dinle)",
 "kartlar": [
  ["کآخر", "ki sonunda", "که آخر"],
  ["زآن طره", "o perçemden", "از آن طره"],
  ["آسان نمود", "kolay göründü", "آسان نمود"],
  ["چه خون افتاد", "ne kanlar düştü!", "چه خون افتاد"],
  ["غایب مشو", "kaybolma, uzak durma", "غایب مشو"],
  ["مطلع", "matla (ilk beyit)", "مطلع"],
  ["مقطع", "makta (son beyit)", "مقطع"]],
 "notlar": [
  "<b>Hâfız:</b> Şîraz'da doğdu (717–726 arası; kaynaklar farklı), 792/1390'da (791 de verilir) Şîraz'da öldü. Lakabı Lisânü'l-gayb'dır. Dîvân'ın derlenmesi geleneksel olarak Gülendam'a bağlanır, ama erken nüshalar derlemenin şair hayattayken başladığını gösterir; nüshalarda gazel sayısı farklıdır (TDV İA).",
  "<b>Türkçe şerhler:</b> Osmanlı'da Dîvân'a Türkçe şerhler yazıldı: en eskisi Sürûrî'nin, ardından Şem'î'nin; Sûdî Bosnevî'nin şerhi en iyisi sayılır ve 1250'de Bulak'ta basıldı (TDV İA).",
  "<b>Mülemma makta:</b> Son beytin ikinci mısraı Arapçadır: <span class='fa'>متی ما تلق من تهوی دع الدنیا و اهملها</span> — «Sevdiğine kavuştuğun zaman dünyayı bırak ve onu boş ver.» Birinci mısra Farsçadır: «Huzur istiyorsan ondan gaib olma, ey Hâfız.»"],
 "ornekler": [
  ["«ادر کأسا و ناولها» یعنی جام را بگردان و به من بده.", "«Adar ka'san va nâvelhâ» ya'ni câm râ begardân va be man bede.", "«Kadehi dolaştır ve onu sun» demektir."],
  ["نافه کیسهٔ کوچکی است که مشک در آن است.", "Nâfe kise-ye kuçeki ast ke moşk dar ân ast.", "Nâfe, içinde misk bulunan küçük bir kesedir."],
  ["طره یعنی دستهٔ موی جلوی پیشانی.", "Torre ya'ni daste-ye mu-ye jelow-ye pişâni.", "Turre, alnın önündeki saç demetidir."],
  ["جعد یعنی موی پیچیده و حلقه~حلقه.", "Ja'd ya'ni mu-ye piçide va halqe-halqe.", "Ca'd, kıvrık ve halka halka saçtır."],
  ["«مشکین» یعنی سیاه و خوشبو مانند مشک.", "«Moşkin» ya'ni siyâh va ḫoşbu mânand-e moşk.", "«Müşgîn», misk gibi siyah ve güzel kokulu demektir."],
  ["در خوانش عارفانه، ساقی گاهی پیر و راهنماست.", "Dar ḫâneş-e ârefâne, sâqi gâhi pir va râhnamâst.", "Tasavvufi okumada sâkî bazen pir ve rehberdir."],
  ["در خوانش ظاهری، ساقی همان کسی است که جام می~گرداند.", "Dar ḫâneş-e zâheri, sâqi hamân kasi ast ke câm migardânad.", "Zahirî okumada sâkî kadeh dolaştıran kişidir."],
  ["تأویل بیت باید از خود متن پشتوانه داشته باشد.", "Ta'vil-e beyt bâyad az ḫod-e matn poştvâne dâşte bâşad.", "Beytin tevili metnin kendisinden destek almalı."],
  ["این واژه در نسخه~بدل~ها به شکل دیگری آمده است.", "In vâje dar nosḫebadalhâ be şekl-e digari âmade ast.", "Bu kelime nüsha farklarında başka bir biçimde geçiyor."],
  ["زلف یار در شعر فارسی نماد دام و پریشانی است.", "Zolf-e yâr dar şe'r-e fârsi namâd-e dâm va parişâni ast.", "Fars şiirinde sevgilinin zülfü tuzak ve perişanlık simgesidir."]]},
"bosluk": [
 {"s": "که عشق آسان ___ اول ولی افتاد مشکل~ها", "c": ["نمود", "نوشت", "خرید"], "d": 0, "tr": "Çünkü aşk önce kolay göründü ama müşkiller düştü."},
 {"s": "به بوی ___ کآخر صبا زآن طره بگشاید", "c": ["نافه~ای", "جامی", "مقطعی"], "d": 0, "tr": "Saba rüzgârının sonunda o perçemden açacağı bir misk kesesinin kokusu umuduyla"},
 {"s": "ز تاب جعد مشکینش ___ خون افتاد در دل~ها", "c": ["چه", "که", "چرا"], "d": 0, "tr": "Onun misk kokulu kıvrık saçının bükümünden gönüllere ne kanlar düştü!"},
 {"s": "حضوری گر همی~خواهی، از او غایب ___ حافظ", "c": ["مشو", "بشو", "شدی"], "d": 0, "tr": "Huzur istiyorsan ondan gaib olma, ey Hâfız."},
 {"s": "«کآخر» یعنی «___ آخر».", "c": ["که", "کو", "کی"], "d": 0, "tr": "«Kâhir», «ke âhir» demektir."},
 {"s": "بیت آخر غزل را ___ می~نامند.", "c": ["مقطع", "مطلع", "نافه"], "d": 0, "tr": "Gazelin son beytine makta denir."},
 {"s": "بیتی که یک مصراعش عربی است، ___ است.", "c": ["ملمع", "مشکین", "غایب"], "d": 0, "tr": "Bir mısraı Arapça olan beyit mülemmadır."},
 {"s": "گرفتن فال از دیوان حافظ را ___ می~گویند.", "c": ["تفأل", "تأویل", "نسخه~بدل"], "d": 0, "tr": "Hâfız divanından fal açmaya tefe'ül denir."}],
"secim": [
 {"c": ["آسان نمود = آسان به نظر آمد", "آسان نمود = آسان ساخت"], "d": 0, "neden": "Eski anlam: göründü"},
 {"c": ["چه خون افتاد = ne kanlar düştü!", "چه خون افتاد = hangi kan düştü?"], "d": 0, "neden": "Ünlem چه"},
 {"c": ["زآن = از آن", "زآن = زن"], "d": 0, "neden": "Kaynaştırma"},
 {"c": ["مطلع = بیت اول", "مطلع = بیت آخر"], "d": 0, "neden": "Matla ilk beyit"},
 {"c": ["حافظ در شیراز درگذشت.", "حافظ در تبریز درگذشت."], "d": 0, "neden": "Şîraz"},
 {"c": ["سودی بوسنوی شرحی ترکی بر دیوان نوشت.", "سودی بوسنوی دیوان حافظ را گرد آورد."], "d": 0, "neden": "Şerh (TDV)"},
 {"c": ["در تفأل، دیوان را به~تصادف می~گشایند.", "در تفأل، غزل اول را همیشه می~خوانند."], "d": 0, "neden": "Rastgele açılır"},
 {"c": ["تأویل باید از متن پشتوانه بگیرد.", "تأویل هر چه دلت خواست، درست است."], "d": 0, "neden": "Şerhte emanet"}],
"diyaloglar": [
 {"baslik": "Fal (Zehra ve Emre)", "durum": "Zehra, Emre'den Hâfız divanıyla fal açmasını istiyor; divan ilk gazelde açılıyor.",
  "kisiler": {"Zehra": 2, "Emre": 3}, "satirlar": [
  ["Zehra", "امره، برایم فال حافظ بگیر! فردا امتحان دارم.", "Emre, barâyam fâl-e Hâfez begir! Fardâ emtehân dâram.", "Emre, bana Hâfız falı aç! Yarın sınavım var."],
  ["Emre", "باشه؛ ولی بعدش باید شرحش را هم با هم بخوانیم.", "Bâşe; vali ba'daş bâyad şarhaş râ ham bâ ham beḫânim.", "Olur; ama sonra şerhini de birlikte okumalıyız."],
  ["Zehra", "(دیوان را باز می~کند) وای! صفحهٔ اول! «الا یا ایها الساقی…»", "(Divân râ bâz mikonad) Vây! Safhe-ye avval! «Alâ yâ ayyoha s-sâqi…»", "(Divanı açar) Vay! İlk sayfa!"],
  ["Emre", "مطلع نخستین غزل دیوان. مصراع اولش عربی است: «ای ساقی، جام را بگردان و به من بده.»", "Matla'-e noḫostin qazal-e divân. Mesrâ'-e avvalaş arabi ast: «ey sâqi, câm râ begardân va be man bede.»", "Divanın ilk gazelinin matlaı. İlk mısraı Arapça: «Ey sâkî, kadehi dolaştır ve bana sun.»"],
  ["Zehra", "و مصراع دوم؟ «که عشق آسان نمود اول…» یعنی عشق کار آسانی کرد؟", "Va mesrâ'-e dovvom? «Ke eşq âsân nemud avval…» Ya'ni eşq kâr-e âsâni kard?", "İkinci mısra? «Aşk önce kolay…» Yani aşk kolay bir iş mi yaptı?"],
  ["Emre", "نه؛ «نمود» اینجا یعنی «به نظر آمد». عشق اول آسان به نظر آمد، ولی بعد دشواری~ها پیش آمد.", "Na; «nemud» injâ ya'ni «be nazar âmad». Eşq avval âsân be nazar âmad, vali ba'd doşvârihâ piş âmad.", "Hayır; «nümûd» burada «göründü» demek. Aşk önce kolay göründü, sonra zorluklar çıktı."],
  ["Zehra", "پس فال من می~گوید امتحان اولش آسان است و آخرش سخت!", "Pas fâl-e man miguyad emtehân avvalaş âsân ast va âḫaraş saḫt!", "Demek falım sınavın başı kolay, sonu zor diyor!"],
  ["Emre", "(می~خندد) یا می~گوید درس خواندن اولش آسان به نظر می~آید. امشب بیشتر بخوان!", "(Mi-ḫandad) Yâ miguyad dars ḫândan avvalaş âsân be nazar miâyad. Emşab biştar beḫân!", "(Güler) Ya da ders çalışmak önce kolay görünür diyor. Bu gece daha çok çalış!"],
  ["Zehra", "بیت دوم چه؟ «به بوی نافه~ای کآخر…» خیلی سخت است!", "Beyt-e dovvom çe? «Be bu-ye nâfe-i kâḫar…» Ḫeyli saḫt ast!", "İkinci beyit ne? Çok zor!"],
  ["Emre", "نافه کیسهٔ مشک است. طره و جعد، موهای یار. یعنی به امید بوی خوشی که باد صبا از زلف یار بیاورد، چه دل~ها که خون شد!", "Nâfe kise-ye moşk ast. Torre va ja'd, muhâ-ye yâr. Ya'ni be omid-e bu-ye ḫoşi ke bâd-e sabâ az zolf-e yâr biyâvarad, çe delhâ ke ḫun şod!", "Nâfe misk kesesidir. Turre ve ca'd sevgilinin saçları. Yani saba rüzgârının sevgilinin zülfünden getireceği güzel koku umuduyla ne gönüller kan oldu!"],
  ["Zehra", "این که خیلی غمگین است. فالم بد شد!", "In ke ḫeyli qamgin ast. Fâlam bad şod!", "Bu çok hüzünlü. Falım kötü çıktı!"],
  ["Emre", "صبر کن تا مقطع: «حضوری گر همی~خواهی، از او غایب مشو حافظ». یعنی اگر می~خواهی به مقصد برسی، از آن دور نشو.", "Sabr kon tâ maqta': «Hozuri gar hamiḫâhi, az u qâyeb maşow Hâfez». Ya'ni agar miḫâhi be maqsad beresi, az ân dur naşow.", "Maktaa kadar bekle. Yani hedefe ulaşmak istiyorsan ondan uzaklaşma."],
  ["Zehra", "پس فالم می~گوید: از کتابت غایب نشو!", "Pas fâlam miguyad: az ketâbat qâyeb naşow!", "Demek falım diyor ki: Kitabından uzaklaşma!"],
  ["Emre", "این تأویل تو بود؛ ولی برای امشب، تأویل خوبی است!", "In ta'vil-e to bud; vali barâ-ye emşab, ta'vil-e ḫubi ast!", "Bu senin tevilindi; ama bu gece için iyi bir tevil!"]]},
 {"baslik": "İki Okuma (Emre ve Sepîde)", "durum": "Sepîde, Hâfız'ın neden hem zahirî hem tasavvufi okunduğunu soruyor.",
  "kisiler": {"Sepîde": 2, "Emre": 3}, "satirlar": [
  ["Sepîde", "امره، ساقی و جام در شعر حافظ واقعاً همان ساقی و جام است؟", "Emre, sâqi va câm dar şe'r-e Hâfez vâqe'an hamân sâqi va câm ast?", "Emre, Hâfız'ın şiirindeki sâkî ve kadeh gerçekten sâkî ve kadeh mi?"],
  ["Emre", "پرسش قدیمی است. بعضی شارحان خوانش ظاهری دارند و بعضی خوانش عارفانه.", "Porseş-e qadimi ast. Ba'zi şârehân ḫâneş-e zâheri dârand va ba'zi ḫâneş-e ârefâne.", "Eski bir soru. Bazı şârihler zahirî, bazıları tasavvufi okur."],
  ["Sepîde", "کدام درست است؟", "Kodâm dorost ast?", "Hangisi doğru?"],
  ["Emre", "شارح امین هر دو را نشان می~دهد و می~گوید هر کدام در متن چه پشتوانه~ای دارد.", "Şâreh-e amin har do râ neşân midahad va miguyad har kodâm dar matn çe poştvâne-i dârad.", "Emin şârih ikisini de gösterir ve her birinin metinde ne dayanağı olduğunu söyler."],
  ["Sepîde", "مثلاً در همین غزل اول؟", "Masalan dar hamin qazal-e avval?", "Mesela bu ilk gazelde?"],
  ["Emre", "در مقطع می~گوید: «دع الدنیا و اهملها» — دنیا را رها کن. این بیشتر بوی خوانش باطنی می~دهد.", "Dar maqta' miguyad: «da' ad-donyâ va ahmelhâ» — donyâ râ rahâ kon. In biştar bu-ye ḫâneş-e bâteni midahad.", "Maktada «Dünyayı bırak» diyor. Bu daha çok bâtınî okumaya işaret ediyor."],
  ["Sepîde", "ولی ساقی و جام در مطلع، خیلی ظاهری است.", "Vali sâqi va câm dar matla', ḫeyli zâheri ast.", "Ama matladaki sâkî ve kadeh çok zahirî."],
  ["Emre", "همین دوپهلویی، راز ماندگاری اوست. برای همین او را لسان~الغیب نامیده~اند.", "Hamin dowpahluyi, râz-e mândegâri-ye ust. Barâ-ye hamin u râ Lesân ol-Qeyb nâmide-and.", "Bu iki yönlülük onun kalıcılığının sırrı. Bu yüzden ona Lisânü'l-gayb demişler."],
  ["Sepîde", "در حقوق هم متن قانون را گاهی دو جور تفسیر می~کنند!", "Dar hoquq ham matn-e qânun râ gâhi do jur tafsir mikonand!", "Hukukta da kanun metni bazen iki türlü yorumlanır!"],
  ["Emre", "و آنجا هم قاضی باید از خود متن دلیل بیاورد، نه از دلش.", "Va ânjâ ham qâzi bâyad az ḫod-e matn dalil biyâvarad, na az delaş.", "Orada da hâkim delili gönlünden değil, metnin kendisinden getirmeli."],
  ["Sepîde", "و نسخه~ها؟ شنیده~ام متن دیوان در نسخه~ها یکی نیست.", "Va nosḫehâ? Şenide-am matn-e divân dar nosḫehâ yeki nist.", "Nüshalar? Divanın metninin nüshalarda aynı olmadığını duydum."],
  ["Emre", "درست است؛ شمار غزل~ها و حتی واژه~ها گاهی فرق می~کند. شارح باید نسخه~بدل~ها را هم ببیند.", "Dorost ast; şomâr-e qazalhâ va hattâ vâjehâ gâhi farq mikonad. Şâreh bâyad nosḫebadalhâ râ ham bebinad.", "Doğru; gazellerin sayısı, hatta kelimeler bazen farklı. Şârih nüsha farklarını da görmeli."],
  ["Sepîde", "کار شما از کار ما سخت~تر است!", "Kâr-e şomâ az kâr-e mâ saḫttar ast!", "Sizin işiniz bizimkinden zor!"],
  ["Emre", "نه؛ فقط قانون شما وزن و قافیه ندارد!", "Na; faqat qânun-e şomâ vazn va qâfiye nadârad!", "Hayır; sadece sizin kanununuzun vezni ve kafiyesi yok!"]]}],
"esle": [
 ["sâkî", "ساقی"],
 ["misk kesesi", "نافه"],
 ["perçem", "طره"],
 ["ilk beyit", "مطلع"],
 ["son beyit", "مقطع"],
 ["tevil", "تأویل"]],
"okuma": {"baslik": "حافظ و شارحانش", "baslikTr": "Hâfız ve Şârihleri", "paragraflar": [
 ["حافظ در شیراز زاده شد و به احتمال بیشتر در سال ۷۹۲ هجری در همان شهر درگذشت؛ آرامگاهش در حافظیه است. دربارهٔ زندگی~اش اطلاع اندکی داریم و منابع حتی در سال تولدش با هم یکی نیستند. او را لسان~الغیب نامیده~اند، چون مردم سخن او را زبان رازها می~دانستند. گردآوری دیوانش را به~طور سنتی به کسی به نام گلندام نسبت داده~اند، اما نسخه~های کهن نشان می~دهند که گردآوری شعرهایش در زمان زندگی خودش آغاز شده بود.",
  "Hâfız Şîraz'da doğdu ve büyük ihtimalle 792 yılında aynı şehirde öldü; türbesi Hâfıziye'dedir. Hayatı hakkında az bilgimiz var; kaynaklar doğum yılında bile birbirini tutmaz. Ona Lisânü'l-gayb denmiştir, çünkü insanlar onun sözünü sırların dili sayardı. Dîvân'ının derlenmesi geleneksel olarak Gülendam adlı birine bağlanır; ama eski nüshalar şiirlerinin derlenmesinin onun sağlığında başladığını gösterir."],
 ["دیوان حافظ در نسخه~های گوناگون یکسان نیست؛ شمار غزل~ها و گاهی واژه~ها فرق می~کند و هنوز متنی کامل و قطعی در دست نیست. از همین رو، شارح جدی پیش از معنا کردن بیت، به نسخه~بدل~ها نگاه می~کند. در سرزمین عثمانی، شرح~هایی به ترکی بر دیوان نوشته شد: نخستین آن~ها از سروری بود و پس از او شمعی نیز شرحی نوشت. شرح سودی بوسنوی را بهترین این شرح~ها دانسته~اند و در سال ۱۲۵۰ هجری در بولاق چاپ شد.",
  "Hâfız Dîvânı farklı nüshalarda aynı değildir; gazellerin sayısı ve bazen kelimeler değişir ve hâlâ tam ve kesin bir metin elde yoktur. Bu yüzden ciddi bir şârih beyti anlamlandırmadan önce nüsha farklarına bakar. Osmanlı diyarında Dîvân'a Türkçe şerhler yazıldı: İlki Sürûrî'nindi, ondan sonra Şem'î de bir şerh yazdı. Sûdî Bosnevî'nin şerhi bunların en iyisi sayılmış ve 1250'de Bulak'ta basılmıştır."],
 ["شعر حافظ را دو گونه می~خوانند: خوانش ظاهری که ساقی و جام و زلف یار را همان معنای نخست می~گیرد، و خوانش عارفانه یا باطنی که در آن~ها رمز عشق الهی و سیر روحانی می~بیند. شارح امین هر دو را نشان می~دهد و تأویل خود را بر خود متن استوار می~کند. در میان مردم، دیوان حافظ کاربرد دیگری هم دارد: تفأل. خواننده پس از خواندن دعایی معین، دیوان را به~تصادف می~گشاید و غزل صفحهٔ راست یا چپ را فال خود می~داند و از آن برای حال خویش نتیجه می~گیرد. این رسم نشان می~دهد که حافظ تنها شاعر کتابخانه~ها نیست؛ شاعر خانه~ها و دل~های مردم هم هست، و شاید همین است که شعرش را قرن~ها زنده نگه داشته است.",
  "Hâfız'ın şiiri iki türlü okunur: Sâkîyi, kadehi ve sevgilinin zülfünü ilk anlamıyla alan zahirî okuma ve bunlarda ilâhî aşkın ve mânevî yolculuğun rumuzunu gören tasavvufi ya da bâtınî okuma. Emin şârih ikisini de gösterir ve tevilini metnin kendisine dayandırır. Halk arasında Hâfız Dîvânı'nın başka bir kullanımı da vardır: tefe'ül. Okur belli bir duayı okuduktan sonra Dîvân'ı rastgele açar, sağ ya da sol sayfadaki gazeli falı sayar ve kendi hâli için ondan sonuç çıkarır. Bu gelenek, Hâfız'ın yalnızca kütüphanelerin değil, evlerin ve insanların gönüllerinin de şairi olduğunu gösterir; şiirini yüzyıllarca canlı tutan da belki budur."]],
 "sorular": [
  {"s": "حافظ به احتمال بیشتر در چه سالی درگذشت؟", "tr": "Hâfız büyük ihtimalle hangi yılda öldü?", "c": ["۷۹۲ هجری", "۶۵۶ هجری", "۴۷۵ هجری"], "d": 0},
  {"s": "چرا او را لسان~الغیب نامیده~اند؟", "tr": "Ona neden Lisânü'l-gayb denmiştir?", "c": ["چون سخنش را زبان رازها می~دانستند", "چون زبان~های زیادی می~دانست", "چون غایب بود"], "d": 0},
  {"s": "نخستین شرح ترکی دیوان از کیست؟", "tr": "Dîvân'ın ilk Türkçe şerhi kimindir?", "c": ["سروری", "سودی", "شمعی"], "d": 0},
  {"s": "شارح جدی پیش از معنا کردن بیت چه می~کند؟", "tr": "Ciddi şârih beyti anlamlandırmadan önce ne yapar?", "c": ["به نسخه~بدل~ها نگاه می~کند", "فال می~گیرد", "بیت را حذف می~کند"], "d": 0},
  {"s": "در تفأل، کدام غزل را فال می~دانند؟", "tr": "Tefe'ülde hangi gazel fal sayılır?", "c": ["غزل صفحهٔ راست یا چپ", "همیشه غزل اول", "غزل آخر دیوان"], "d": 0}]},
"kur": [
 {"tr": "Çünkü aşk önce kolay göründü ama müşkiller düştü.", "parca": ["که عشق", "آسان نمود", "اول ولی", "افتاد مشکل~ها"], "sahte": ["آسان کرد", "آمد آسان~ها"]},
 {"tr": "Huzur istiyorsan ondan gaib olma, ey Hâfız.", "parca": ["حضوری", "گر همی~خواهی،", "از او غایب", "مشو حافظ"], "sahte": ["بشو حافظ", "گر نمی~خواهی،"]},
 {"tr": "Bu beyit Hâfız divanının ilk gazelinin matlaıdır.", "parca": ["این بیت،", "مطلع", "نخستین غزل", "دیوان حافظ است."], "sahte": ["مقطع", "آخرین غزل"]},
 {"tr": "Beytin tevili metnin kendisinden destek almalı.", "parca": ["تأویل بیت", "باید از خود متن", "پشتوانه", "داشته باشد."], "sahte": ["از دل شارح", "نداشته"]}],
"kelimeler": [
 {"k": "ساقی", "ok": "sâqi", "t": "isim", "tr": "sâkî", "tanim": "کسی که در مجلس آب یا شراب می~دهد؛ در شعر عرفانی گاهی رمز پیر و راهنما.", "tanimTr": "Mecliste su ya da şarap sunan kişi; tasavvufi şiirde bazen pir ve rehber simgesi.", "ornek": "ساقی جام~ها را یکی~یکی پر کرد.", "ornekOk": "Sâqi câmhâ râ yeki-yeki por kard.", "ornekTr": "Sâkî kadehleri birer birer doldurdu."},
 {"k": "جام", "ok": "câm", "t": "isim", "tr": "kadeh; kupa", "tanim": "ظرفی برای نوشیدن؛ امروز همچنین جایزهٔ مسابقه.", "tanimTr": "İçmek için kap; bugün ayrıca yarışma kupası.", "ornek": "تیم ما جام قهرمانی را برد.", "ornekOk": "Tim-e mâ câm-e qahremâni râ bord.", "ornekTr": "Takımımız şampiyonluk kupasını kazandı.", "bicim": ["جام", "جامی"]},
 {"k": "نافه", "ok": "nâfe", "t": "isim", "tr": "misk kesesi, nâfe", "tanim": "کیسهٔ کوچکی در بدن آهوی مشک که مشک در آن جمع می~شود.", "tanimTr": "Misk ceylanının bedeninde miskin toplandığı küçük kese.", "ornek": "شاعر بوی زلف را به بوی نافه تشبیه کرده است.", "ornekOk": "Şâ'er bu-ye zolf râ be bu-ye nâfe taşbih karde ast.", "ornekTr": "Şair saçın kokusunu nâfe kokusuna benzetmiş.", "bicim": ["نافه", "نافه~ای"]},
 {"k": "طره", "ok": "torre", "t": "isim", "tr": "perçem, kâkül", "tanim": "دستهٔ مویی که بر پیشانی می~افتد.", "tanimTr": "Alna düşen saç demeti.", "ornek": "باد، طرهٔ مویش را به هم ریخت.", "ornekOk": "Bâd, torre-ye muyaş râ be ham rixt.", "ornekTr": "Rüzgâr perçemini dağıttı.", "bicim": ["طره", "طرهٔ"]},
 {"k": "جعد", "ok": "ja'd", "t": "isim", "tr": "kıvırcık saç, büklüm", "tanim": "موی پیچیده و حلقه~حلقه.", "tanimTr": "Kıvrık ve halka halka saç.", "ornek": "جعد گیسوی او در شعر بسیار ستوده شده است.", "ornekOk": "Ja'd-e gisu-ye u dar şe'r besyâr setude şode ast.", "ornekTr": "Onun kıvrık saçları şiirde çok övülmüştür."},
 {"k": "مشکین", "ok": "moşkin", "t": "sıfat", "tr": "misk gibi; siyah ve güzel kokulu", "tanim": "به رنگ یا بوی مشک؛ سیاه و خوشبو.", "tanimTr": "Misk renginde ya da kokusunda; siyah ve güzel kokulu.", "ornek": "شاعر از گیسوی مشکین یار می~گوید.", "ornekOk": "Şâ'er az gisu-ye moşkin-e yâr miguyad.", "ornekTr": "Şair sevgilinin misk kokulu saçından söz ediyor.", "bicim": ["مشکین", "مشکینش"]},
 {"k": "مقطع", "ok": "maqta'", "t": "isim", "tr": "makta (gazelin son beyti)", "tanim": "بیت پایانی غزل که اغلب تخلص شاعر در آن می~آید.", "tanimTr": "Gazelin son beyti; çoğunlukla şairin mahlası orada geçer.", "ornek": "حافظ در مقطع~ها خود را خطاب می~کند.", "ornekOk": "Hâfez dar maqta'hâ ḫod râ ḫetâb mikonad.", "ornekTr": "Hâfız maktalarda kendine hitap eder.", "bicim": ["مقطع", "مقطع~ها"]},
 {"k": "مطلع", "ok": "matla'", "t": "isim", "tr": "matla (ilk beyit); doğuş yeri", "tanim": "نخستین بیت غزل یا قصیده که هر دو مصراعش هم~قافیه است؛ همچنین جای برآمدن خورشید.", "tanimTr": "İki mısraı kafiyeli olan gazelin ya da kasidenin ilk beyti; ayrıca güneşin doğduğu yer.", "ornek": "مطلع این قصیده بسیار مشهور است.", "ornekOk": "Matla'-e in qaside besyâr maşhur ast.", "ornekTr": "Bu kasidenin matlaı çok meşhurdur.", "bicim": ["مطلع", "مطلعِ"]},
 {"k": "ملمع", "ok": "molamma'", "t": "isim/sıfat", "tr": "mülemma", "tanim": "شعری که در آن مصراع~ها یا بیت~هایی به دو زبان، مثلاً عربی و فارسی، آمده است.", "tanimTr": "Mısraları ya da beyitleri iki dilde, örneğin Arapça ve Farsça olan şiir.", "ornek": "سعدی هم غزل~های ملمع دارد.", "ornekOk": "Sa'di ham qazalhâ-ye molamma' dârad.", "ornekTr": "Sa'dî'nin de mülemma gazelleri var."},
 {"k": "تفأل", "ok": "tafa''ol", "t": "isim", "tr": "tefe'ül, fal açma", "tanim": "گشودن کتابی، به~ویژه دیوان حافظ، برای فال و امید به نشانه~ای نیک.", "tanimTr": "Fal ve hayırlı bir işaret umuduyla bir kitabı, özellikle Hâfız divanını açma.", "ornek": "تفأل به دیوان حافظ رسمی کهن است.", "ornekOk": "Tafa''ol be divân-e Hâfez rasmi kohan ast.", "ornekTr": "Hâfız divanıyla tefe'ül eski bir gelenektir."},
 {"k": "غایب", "ok": "qâyeb", "t": "sıfat", "tr": "gaib, yok, devamsız", "tanim": "حاضر نبودن؛ دور از جایی یا کسی.", "tanimTr": "Hazır olmama; bir yerden ya da birinden uzak.", "ornek": "امروز سه دانشجو غایب بودند.", "ornekOk": "Emruz se dâneşcu qâyeb budand.", "ornekTr": "Bugün üç öğrenci yoktu."},
 {"k": "لسان~الغیب", "ok": "Lesân ol-Qeyb", "t": "isim (lakap)", "tr": "Lisânü'l-gayb (Hâfız'ın lakabı)", "tanim": "لقب حافظ، به معنای زبان غیب و رازها.", "tanimTr": "Hâfız'ın lakabı; gaybın ve sırların dili.", "ornek": "مردم شیراز او را لسان~الغیب می~خواندند.", "ornekOk": "Mardom-e Şirâz u râ Lesân ol-Qeyb miḫândand.", "ornekTr": "Şîrazlılar ona Lisânü'l-gayb derdi."},
 {"k": "غزل~سرا", "ok": "qazalsarâ", "t": "isim", "tr": "gazel şairi", "tanim": "شاعری که غزل می~سراید.", "tanimTr": "Gazel söyleyen şair.", "ornek": "حافظ بزرگ~ترین غزل~سرای فارسی است.", "ornekOk": "Hâfez bozorgtarin qazalsarâ-ye fârsi ast.", "ornekTr": "Hâfız Farsçanın en büyük gazel şairidir.", "bicim": ["غزل~سرا", "غزل~سرای"]},
 {"k": "عارفانه", "ok": "ârefâne", "t": "sıfat", "tr": "ârifane, tasavvufi", "tanim": "مربوط به عرفان و نگاه عارفان.", "tanimTr": "Tasavvufa ve ariflerin bakışına ait.", "ornek": "این شعر را می~توان عارفانه خواند.", "ornekOk": "In şe'r râ mitavân ârefâne ḫând.", "ornekTr": "Bu şiir tasavvufi okunabilir."},
 {"k": "ظاهری", "ok": "zâheri", "t": "sıfat", "tr": "zahirî, görünüşteki", "tanim": "مربوط به ظاهر و معنای نخست، نه معنای پنهان.", "tanimTr": "Gizli anlama değil, görünüşe ve ilk anlama ait.", "ornek": "آرامش ظاهری~اش ما را فریب داد.", "ornekOk": "Ârâmeş-e zâheri-aş mâ râ farib dâd.", "ornekTr": "Görünüşteki sakinliği bizi aldattı.", "bicim": ["ظاهری", "ظاهری~اش"]},
 {"k": "باطنی", "ok": "bâteni", "t": "sıfat", "tr": "bâtınî, içsel", "tanim": "مربوط به درون و معنای پنهان.", "tanimTr": "İçe ve gizli anlama ait.", "ornek": "او آرامشی باطنی داشت.", "ornekOk": "U ârâmeşi bâteni dâşt.", "ornekTr": "İçsel bir huzuru vardı."},
 {"k": "زلف", "ok": "zolf", "t": "isim", "tr": "zülüf, saç", "tanim": "موی سر، به~ویژه موی بلند؛ در شعر نماد دام و پریشانی.", "tanimTr": "Baş saçı, özellikle uzun saç; şiirde tuzak ve perişanlık simgesi.", "ornek": "زلف پریشان در غزل فارسی بسیار آمده است.", "ornekOk": "Zolf-e parişân dar qazal-e fârsi besyâr âmade ast.", "ornekTr": "Dağınık zülüf Fars gazelinde çok geçer."},
 {"k": "دشواری", "ok": "doşvâri", "t": "isim", "tr": "zorluk", "tanim": "سخت بودن؛ مشکل.", "tanimTr": "Zor olma; güçlük.", "ornek": "با همهٔ دشواری~ها، کار را تمام کردیم.", "ornekOk": "Bâ hame-ye doşvârihâ, kâr râ tamâm kardim.", "ornekTr": "Bütün zorluklara rağmen işi bitirdik.", "bicim": ["دشواری", "دشواری~ها"]},
 {"k": "تأویل", "ok": "ta'vil", "t": "isim", "tr": "tevil", "tanim": "بردن سخن از معنای ظاهری به معنایی دیگر، با دلیل.", "tanimTr": "Sözü delille zahirî anlamından başka bir anlama götürme.", "ornek": "تأویل بی~دلیل، تحریف است.", "ornekOk": "Ta'vil-e bidalil, tahrif ast.", "ornekTr": "Delilsiz tevil tahriftir.", "bicim": ["تأویل", "تأویلِ"]},
 {"k": "نسخه~بدل", "ok": "nosḫebadal", "t": "isim", "tr": "nüsha farkı", "tanim": "صورت دیگری از یک واژه یا بیت که در نسخهٔ دیگری آمده است.", "tanimTr": "Bir kelimenin ya da beytin başka bir nüshada geçen farklı biçimi.", "ornek": "مصحح نسخه~بدل~ها را در پانویس آورده است.", "ornekOk": "Mosahheh nosḫebadalhâ râ dar pânevis âvarde ast.", "ornekTr": "Musahhih nüsha farklarını dipnotta vermiş.", "bicim": ["نسخه~بدل", "نسخه~بدل~ها"]}],
"hikaye": {"baslik": "فالی که درس شد", "baslikTr": "Derse Dönüşen Fal", "paragraflar": [
 ["زهرا فردا امتحان ادبیات داشت و دلش آرام نبود. دیوان حافظ را از قفسه برداشت و نزد امره آمد: «برایم فال بگیر!» امره گفت: «تفأل را تو انجام بده؛ شرحش با من.» زهرا چشم~هایش را بست، نیت کرد و دیوان را گشود. صفحهٔ اول بود: «الا یا ایها الساقی ادر کأسا و ناولها». خندید: «از همهٔ دیوان، درست مطلع غزل اول!»",
  "Zehra'nın yarın edebiyat sınavı vardı ve içi rahat değildi. Hâfız divanını raftan alıp Emre'ye geldi: «Bana fal aç!» Emre dedi ki: «Tefe'ülü sen yap; şerhi bana.» Zehra gözlerini kapadı, niyet etti ve divanı açtı. İlk sayfaydı. Güldü: «Bütün divandan tam da ilk gazelin matlaı!»"],
 ["امره گفت: «این بیت ملمع است؛ مصراع اولش عربی: ای ساقی، جام را بگردان و به من بده. و مصراع دوم فارسی: که عشق آسان نمود اول ولی افتاد مشکل~ها.» زهرا پرسید: «یعنی عشق کار آسانی کرد؟» امره توضیح داد که «نمود» در زبان حافظ یعنی «به نظر آمد»، نه «انجام داد»؛ و «افتاد» یعنی پیش آمد. «عشق اول آسان به نظر آمد، ولی بعد دشواری~ها پیدا شد.»",
  "Emre dedi ki: «Bu beyit mülemmadır; ilk mısraı Arapça: Ey sâkî, kadehi dolaştır ve bana sun. İkinci mısra Farsça.» Zehra sordu: «Yani aşk kolay bir iş mi yaptı?» Emre, Hâfız'ın dilinde «nümûd»un «yaptı» değil «göründü» anlamına geldiğini, «uftâd»ın da «ortaya çıktı» demek olduğunu açıkladı. «Aşk önce kolay göründü ama sonra zorluklar çıktı.»"],
 ["زهرا بیت دوم را خواند و اخم کرد: «به بوی نافه~ای کآخر صبا زآن طره بگشاید / ز تاب جعد مشکینش چه خون افتاد در دل~ها.» امره روی کاغذ نوشت: «کآخر = که آخر؛ زآن = از آن؛ ز = از.» سپس واژه~ها را معنا کرد: نافه کیسهٔ مشک است؛ طره، موی روی پیشانی؛ جعد، موی پیچیده؛ و مشکین، سیاه و خوشبو. گفت: «به امید بوی خوشی که باد صبا سرانجام از زلف یار بیاورد، از پیچ و تاب آن موها چه خون~ها که در دل~ها افتاد!»",
  "Zehra ikinci beyti okudu ve kaşlarını çattı. Emre bir kâğıda yazdı: «Kâhir = ke âhir; zân = ez ân; ze = ez.» Sonra kelimeleri açıkladı: nâfe misk kesesi; turre, alındaki saç; ca'd, kıvrık saç; müşgîn, siyah ve güzel kokulu. Dedi ki: «Saba rüzgârının sonunda sevgilinin zülfünden getireceği güzel koku umuduyla, o saçların büklümünden gönüllere ne kanlar düştü!»"],
 ["زهرا گفت: «این که غمگین است. فالم بد شد!» امره گفت: «صبر کن تا مقطع.» و خواند: «حضوری گر همی~خواهی، از او غایب مشو حافظ / متی ما تلق من تهوی، دع الدنیا و اهملها.» توضیح داد که «گر» یعنی «اگر»، «همی~خواهی» یعنی «می~خواهی» و «مشو» یعنی «نشو». مصراع دوم هم عربی است: «هرگاه به کسی که دوستش داری رسیدی، دنیا را رها کن و به آن اعتنا نکن.»",
  "Zehra dedi ki: «Bu çok hüzünlü. Falım kötü çıktı!» Emre dedi ki: «Maktaa kadar bekle.» Ve okudu. «Ger»in «eğer», «hemî-hâhî»nin «istiyorsun», «meşev»in «olma» demek olduğunu açıkladı. İkinci mısra da Arapça: «Sevdiğine kavuştuğun zaman dünyayı bırak ve ona aldırma.»"],
 ["زهرا لبخند زد: «پس فالم می~گوید: اگر نمره~ای خوب می~خواهی، از کتابت غایب نشو!» امره خندید: «این تأویل خودت است، ولی تأویل بدی نیست.» سپس جدی~تر گفت: «اما بدان که شارحان، این غزل را دو جور خوانده~اند. در خوانش ظاهری، ساقی و جام و زلف همان~اند که می~بینیم. در خوانش عارفانه یا باطنی، رمز عشق الهی~اند. مقطع، با دع الدنیا، به خوانش دوم نزدیک~تر است.»",
  "Zehra gülümsedi: «Demek falım diyor ki: İyi not istiyorsan kitabından uzak durma!» Emre güldü: «Bu senin kendi tevilin, ama fena bir tevil değil.» Sonra daha ciddi bir sesle dedi ki: «Ama bil ki şârihler bu gazeli iki türlü okumuş. Zahirî okumada sâkî, kadeh ve zülüf gördüğümüz şeylerdir. Tasavvufi ya da bâtınî okumada ilâhî aşkın rumuzlarıdır. ‘Dünyayı bırak’ diyen makta ikinci okumaya daha yakındır.»"],
 ["زهرا پرسید کدام درست است. امره گفت: «شارح امین هر دو را نشان می~دهد و تأویلش را بر خود متن استوار می~کند. شارحان عثمانی هم بر این دیوان شرح~ها نوشتند؛ از سروری و شمعی تا سودی بوسنوی که شرحش را بهترین دانسته~اند.» بعد افزود که دیوان در نسخه~های مختلف یکسان نیست و شارح باید نسخه~بدل~ها را هم ببیند. زهرا گفت: «پس شما شارح~ها هم مثل ما برای امتحان درس می~خوانید!»",
  "Zehra hangisinin doğru olduğunu sordu. Emre dedi ki: «Emin şârih ikisini de gösterir ve tevilini metnin kendisine dayandırır. Osmanlı şârihleri de bu divana şerhler yazdı; Sürûrî ve Şem'î'den, şerhi en iyisi sayılan Sûdî Bosnevî'ye kadar.» Sonra divanın farklı nüshalarda aynı olmadığını, şârihin nüsha farklarını da görmesi gerektiğini ekledi. Zehra dedi ki: «Demek siz şârihler de bizim gibi sınava çalışıyorsunuz!»"],
 ["آن شب زهرا به جای ترس، با حوصله درس خواند. صبح، پیش از رفتن به مدرسه، بیت اول را زیر لب تکرار کرد. وقتی برگشت، گفت: «سؤال اول آسان بود و سؤال آخر سخت. درست مثل مصراع دوم!» امره خندید: «پس حافظ برای تو هم لسان~الغیب شد.» زهرا گفت: «نه؛ فقط حافظ را درست خواندیم. اگر نمود را اشتباه معنا کرده بودم، خیال می~کردم عشق کار آسانی است!»",
  "O gece Zehra korkmak yerine sabırla ders çalıştı. Sabah okula gitmeden önce ilk beyti dudaklarının arasında tekrarladı. Döndüğünde dedi ki: «İlk soru kolaydı, son soru zordu. Tıpkı ikinci mısra gibi!» Emre güldü: «Demek Hâfız senin için de Lisânü'l-gayb oldu.» Zehra dedi ki: «Hayır; sadece Hâfız'ı doğru okuduk. ‘Nümûd’u yanlış anlasaydım aşkın kolay bir iş olduğunu sanırdım!»"],
 ["امره در دفترش نوشت: «امروز فهمیدم که فال و شرح، دو راه متفاوت برای رسیدن به یک غزل~اند. فال، غزل را به زندگی خواننده می~آورد؛ شرح، خواننده را به زندگی غزل می~برد. حافظ، بزرگ~ترین غزل~سرای فارسی، هر دو را تاب می~آورد. اما شارح نباید فال را به جای شرح بنشاند؛ و فال~گیر هم نباید معنای نمود را عوض کند.»",
  "Emre defterine yazdı: «Bugün fal ile şerhin aynı gazele ulaşmanın iki farklı yolu olduğunu anladım. Fal, gazeli okurun hayatına getirir; şerh, okuru gazelin hayatına götürür. Farsçanın en büyük gazel şairi Hâfız ikisini de kaldırır. Ama şârih falı şerhin yerine koymamalı; fal açan da ‘nümûd’un anlamını değiştirmemeli.»"]],
 "sorular": [
  {"s": "زهرا چرا دیوان حافظ را آورد؟", "tr": "Zehra Hâfız divanını neden getirdi?", "c": ["چون فردا امتحان داشت و فال می~خواست", "چون می~خواست آن را بفروشد", "چون کتابش گم شده بود"], "d": 0},
  {"s": "دیوان در کدام صفحه باز شد؟", "tr": "Divan hangi sayfada açıldı?", "c": ["صفحهٔ اول، غزل نخست", "صفحهٔ آخر", "وسط دیوان"], "d": 0},
  {"s": "«نمود» در بیت اول یعنی چه؟", "tr": "İlk beyitte «nümûd» ne demek?", "c": ["به نظر آمد", "انجام داد", "نوشت"], "d": 0},
  {"s": "«کآخر» شکل کوتاه کدام عبارت است؟", "tr": "«Kâhir» hangi ifadenin kısa biçimidir?", "c": ["که آخر", "کو آخر", "کی آخر"], "d": 0},
  {"s": "مقطع غزل به کدام خوانش نزدیک~تر است؟", "tr": "Gazelin maktaı hangi okumaya daha yakındır?", "c": ["خوانش عارفانه یا باطنی", "خوانش ظاهری", "هیچ~کدام"], "d": 0},
  {"s": "شرح کدام شارح را بهترین دانسته~اند؟", "tr": "Hangi şârihin şerhi en iyisi sayılmıştır?", "c": ["سودی بوسنوی", "سروری", "گلندام"], "d": 0},
  {"s": "امره دربارهٔ فال و شرح چه نوشت؟", "tr": "Emre fal ve şerh hakkında ne yazdı?", "c": ["فال غزل را به زندگی خواننده می~آورد و شرح خواننده را به زندگی غزل", "فال و شرح یکی~اند", "شرح بی~فایده است"], "d": 0}],
 "ozet": {"tr": "Zehra sınav öncesi Hâfız'tan fal açtı ve divan ilk gazelde açıldı; Emre matlaı, ikinci beyti ve mülemma maktaı kelime kelime şerh etti, zahirî ve bâtınî okumayı ve Osmanlı şerhlerini anlattı; Zehra falını ders çalışmaya dönüştürdü.", "parca": ["زهرا از دیوان حافظ فال گرفت", "و غزل نخست آمد؛", "امره واژه~ها و ملمع و مقطع را شرح کرد", "و از خوانش ظاهری و باطنی گفت؛", "زهرا فالش را به درس خواندن تبدیل کرد."], "sahte": ["زهرا دیوان را دور انداخت", "امره گفت نمود یعنی انجام داد"]}}
}

if __name__ == "__main__":
    yaz(U)
