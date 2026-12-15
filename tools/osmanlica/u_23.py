# Ünite 23 (Bölüm III, 1) — Arapçaya Mahsus Harfler ve Hemze.
# Kaynaklar: İÜ AUZEF «Osmanlı Türkçesi» 1.2 «Arapça, Farsça ve Türkçeye Mahsus Harfler» (ث=s: ثروت، كوثر؛ ح=h: حیات، حساب، محروم؛
#  خ=h: مخلوق؛ ذ=z: ذكر، ذوق؛ ض bazen z: فضیلت، ضرر, bazen d: ضرب، ضلالت؛ ظ=z: ظریف، ظهور؛ ع başta ünlü okunur: عالم، علی، عید، عثمان;
#  «içinde bu harflerden biri bulunan kelime Arapçadır, denebilir»; hemze örneği امر).
#  Ankara Üniv. açık ders 88514: hemze başta elif üzerinde; ortada elif, vav veya diş üzerinde; sonda Osmanlıcada düşer
#  (مأمور، مؤمن، نشئت، بدء). Tanık: ابتدا ve ابتداء ikisi de geçiyor; مامور/مومن (hemzesiz) da geçiyor → notta söylendi.
# Harf adları (se, ha, hı, zel, dad, zı, ayın) Ankara 88514 tablosundan. Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-23",
giris=dict(baslik="Yeni Harfler",cumleler=C("""
ث ح خ ذ ض ظ ع عربیه مخصوص حرفلردر.|Se ha hı zel dad zı ayın Arabîye mahsus harflerdir.|Se, ha, hı, zel, dad, zı, ayın Arapçaya mahsus harflerdir.
حیات، حساب، ذوق عربی كلمه‌لردر.|Hayat, hesap, zevk Arabî kelimelerdir.|Hayat, hesap, zevk Arapça kelimelerdir.
علی كلمه‌سی ع ایله باشلار.|Ali kelimesi ayın ile başlar.
همزه بر اشارتدر: مسئله، مؤمن.|Hemze bir işarettir: mes'ele, mü'min.
بو حرفلری بیلن عربی كلمه‌لری طانیر.|Bu harfleri bilen Arabî kelimeleri tanır.|Bu harfleri bilen Arapça kelimeleri tanır.
علی ایله حسن مكتبده یڭی حرفلر اوكرنیرلر.|Ali ile Hasan mektepte yeni harfler öğrenirler.""")),
gramer=dict(baslik="Arapçaya Mahsus Harfler ve Hemze",
aciklama="<p>Bölüm III'te Osmanlıcadaki <b>Arapça kelimelere</b> geçiyorsun. İlk adım: yalnız Arapça kelimelerde görülen harfleri tanımak.</p><p><b>Arapçaya mahsus harfler:</b> <span class='fa'>ث ح خ ذ ض ظ ع</span> (7. ünitede gördüğün <span class='fa'>ص ط</span> da bu takımdandır). Türkçe kelimelerde bulunmazlar; <b>bir kelimede bunlardan biri varsa o kelime çoğu zaman Arapçadır</b> (birkaç istisna dışında).</p><p><b>Okunuşları:</b> Türkçede bu harflerin kendi sesleri yoktur. <span class='fa'>ث</span> «s», <span class='fa'>ح</span> ve <span class='fa'>خ</span> «h», <span class='fa'>ذ</span> ve <span class='fa'>ظ</span> «z» okunur. <span class='fa'>ض</span> bazı kelimelerde «z» (<span class='fa'>فضیلت</span> fazilet), bazılarında «d» (<span class='fa'>ضرب</span> darb) okunur; hangisi olduğunu kelimeyi tanıyarak bilirsin.</p><p><b>Ayın (<span class='fa'>ع</span>):</b> Kelime başında ünsüz gibi okunmaz; arkasındaki ünlüyle söylenir: <span class='fa'>عالم</span> âlem, <span class='fa'>علی</span> Ali, <span class='fa'>عید</span> ıyd, <span class='fa'>عثمان</span> Osman.</p><p><b>Hemze (<span class='fa'>ء</span>):</b> Bir duraklama işaretidir; Latin harfli okunuşta kesme işaretiyle gösterilir. Başta elif üzerinde durur ve çoğu zaman yalnız elif yazılır (<span class='fa'>امر</span> emir). Ortada <b>elif</b> (<span class='fa'>تأثیر</span> te'sir), <b>vav</b> (<span class='fa'>مؤمن</span> mü'min) ya da <b>diş</b> (<span class='fa'>مسئله</span> mes'ele, <span class='fa'>رئیس</span> reis) üzerinde yazılır. Sonda Osmanlıcada çoğu zaman düşer: <span class='fa'>ابتدا</span> ibtidâ.</p>",
tablolar=[dict(baslik="Arapçaya mahsus harfler",satirlar=[["Harf","Adı","Okunuşu","Örnek"],["ث","se","s","ثروت servet"],["ح","ha","h","حیات hayat"],["خ","hı","h","خاطر hâtır"],["ذ","zel","z","ذكر zikir"],["ض","dad","z / d","فضیلت fazilet · ضرب darb"],["ظ","zı","z","ظهور zuhur"],["ع","ayın","ünlüyle","عالم âlem"]]),
 dict(baslik="Hemzenin yeri",satirlar=[["Yeri","Neyin üzerinde","Örnek"],["Başta","elif (çoğu zaman yalnız elif)","امر emir"],["Ortada","elif","تأثیر te'sir"],["Ortada","vav","مؤمن mü'min"],["Ortada","diş","مسئله mes'ele · رئیس reis · فائده fâide"],["Sonda","çoğu zaman düşer","ابتدا ibtidâ"]])],
kartBaslik="Yeni harfler (dokun, dinle)",
kartlar=[["ث","se — s","servet"],["ح","ha — h","hayat"],["ذ","zel — z","zikir"],["ض","dad — z/d","fazilet"],["ظ","zı — z","zuhur"],["ع","ayın","âlem"]],
notlar=["<b>Arapça kelimenin işareti:</b> <span class='fa'>ث ح خ ذ ض ظ ع</span> harflerinden birini gördüğünde kelimenin Arapça olduğunu düşün; bu, okunuşunu tahmin etmeni kolaylaştırır.","<b>Hemze bazen gösterilmez:</b> Metinlerde <span class='fa'>مأمور</span> yerine <span class='fa'>مامور</span>, <span class='fa'>مؤمن</span> yerine <span class='fa'>مومن</span> yazıldığı da olur. Sondaki hemze de bazen yazılır: <span class='fa'>ابتدا</span> / <span class='fa'>ابتداء</span>.","<b>Sırada:</b> Arapça kelimelerde harekeler, şedde, tenvin ve med."],
ornekler=C("""
ثروت|servet|
حیات|hayat|
خاطر|hâtır|
ذكر|zikir|
فضیلت|fazilet|
ضرب|darb|
ظهور|zuhur|
عالم|âlem|
مسئله|mes'ele|
مؤمن|mü'min|""")),
bosluk=bosluk("""
بو حرفلر تركجه كلمه‌لرده ___.|یوقدر|یوقتر|یوقدیر|Bu harfler Türkçe kelimelerde yoktur.
___ كوزلدر.|حیات|هیات|حیاط|Hayat güzeldir.
علی ___ درسنی سور.|حساب|هساب|حسب|Ali hesap dersini sever.
صبر بر ___.|فضیلتدر|فزیلتدر|فضیلتتر|Sabır bir fazilettir.
یالانڭ ___ بیوكدر.|ضرری|زرری|ظرری|Yalanın zararı büyüktür.
هر كون بر ___ اوكرن.|مسئله|مسیله|مصئله|Her gün bir mesele öğren.
كتاب اوقومق بڭا ___ ویریر.|ذوق|زوق|ظوق|Kitap okumak bana zevk verir.
___ یالان سویله‌مز.|مؤمن|مئمن|موءمن|Mü'min yalan söylemez.
علی كلمه‌سی ___ ایله باشلار.|ع|ح|ه|Ali kelimesi ayın ile başlar."""),
secim=secim("""
حیات|هیات|Hayat Arapçadır; h sesi ح ile yazılır.|«Hayat» hangisi?
ثروت|سروت|Servet'teki s, Arapça ث ile yazılır.|«Servet» hangisi?
ذوق|زوق|Zevk'teki z, zel (ذ) ile yazılır.|«Zevk» hangisi?
ظهور|زهور|Zuhur'daki z, zı (ظ) ile yazılır.|«Zuhur» hangisi?
فضیلت|فزیلت|Fazilet'teki z, dad (ض) ile yazılır.|«Fazilet» hangisi?
عالم|آلم|Âlem'in başındaki â, ayın ile yazılır.|«Âlem» hangisi?
مسئله|مسیله|Hemze burada diş üzerindedir.|«Mes'ele» hangisi?
مؤمن|مئمن|Mü'min'de hemze vav üzerindedir.|«Mü'min» hangisi?"""),
diyaloglar=[dict(baslik="Tahtadaki Kelimeler",durum="Mektepte Hoca Efendi tahtaya Arapça kelimeler yazıyor; Ali ile Hasan okuyor.",kisiler={"Hoca Efendi":5,"Ali":1,"Hasan":2},satirlar=D("""
Hoca Efendi|بو كلمه‌یی كیم اوقویه‌جق؟ حیات.|Bu kelimeyi kim okuyacak? Hayat.
Hasan|بن اوقورم: حیات! ح ایله یازیلمش.|Ben okurum: hayat! Ha ile yazılmış.
Hoca Efendi|آفرین. ح نه‌دن ه دكل؟|Aferin. Ha neden he değil?
Ali|چونكه كلمه عربیدر، خواجه افندی.|Çünkü kelime Arabîdir, Hoca Efendi.
Hoca Efendi|اوت. بو ده نه؟ ظهور.|Evet. Bu da ne? Zuhur.
Hasan|ظ ز اوقونور: ظهور.|Zı z okunur: zuhur.
Ali|خواجه افندی، عالم كلمه‌سنڭ باشنده‌كی حرف نه؟|Hoca Efendi, âlem kelimesinin başındaki harf ne?
Hoca Efendi|او عیندر. باشده اوقونماز، سسلی كبی سویلنیر.|O ayındır. Başta okunmaz, sesli gibi söylenir.
Hasan|بو كوچك اشارت نه؟ مسئله.|Bu küçük işaret ne? Mes'ele.
Hoca Efendi|او همزه‌در. دیش اوزرنده یازیلمش.|O hemzedir. Diş üzerinde yazılmış.
Ali|مؤمن كلمه‌سنده ده واو اوزرنده!|Mü'min kelimesinde de vav üzerinde!
Hoca Efendi|طوغرو! بوكون ایكیڭز ده چوق ایو اوقودیڭز.|Doğru! Bugün ikiniz de çok iyi okudunuz."""))],
esle=esle("""
ث|س كبی اوقونور.
ح|ه كبی اوقونور.
ض|بعضاً ز، بعضاً د اوقونور.
ع|باشده سسلی كبی اوقونور.
مؤمن|همزه واو اوزرنده.
مسئله|همزه دیش اوزرنده."""),
okuma=dict(baslik="عربیه مخصوص حرفلر",baslikTr="Arapçaya Mahsus Harfler",paragraflar=P("""
عثمانلیجه‌ده بعض حرفلر یالڭز عربی كلمه‌لرده بولونور: ث، ح، خ، ذ، ض، ظ، ع. بر كلمه‌ده بونلردن بری وارسه، او كلمه چوغی زمان عربیدر.|Osmanlıcada bazı harfler yalnız Arabî kelimelerde bulunur: se, ha, hı, zel, dad, zı, ayın. Bir kelimede bunlardan biri varsa, o kelime çoğu zaman Arabîdir.
بو حرفلرڭ تركجه‌ده كندی سسلری یوقدر. ث س، ح ایله خ ه، ذ ایله ظ ز اوقونور. ض بعضاً ز، بعضاً د اوقونور.|Bu harflerin Türkçede kendi sesleri yoktur. Se s, ha ile hı h, zel ile zı z okunur. Dad bazen z, bazen d okunur.
همزه بر اشارتدر. كلمه‌نڭ اورتاسنده الف، واو یا دیش اوزرنده یازیلیر: تأثیر، مؤمن، مسئله. صوڭده چوغی زمان دوشر: ابتدا.|Hemze bir işarettir. Kelimenin ortasında elif, vav ya diş üzerinde yazılır: te'sir, mü'min, mes'ele. Sonda çoğu zaman düşer: ibtidâ."""),
sorular=Q("""
هانكی حرف س كبی اوقونور؟|Hangi harf s gibi okunur?|ث|ح|ع
ض ناصل اوقونور؟|Dad nasıl okunur?|بعضاً ز، بعضاً د|هپ س|هیچ اوقونماز
بر كلمه‌ده ظ وارسه او كلمه چوغی زمان نه‌در؟|Bir kelimede zı varsa o kelime çoğu zaman nedir?|عربی|تركجه|فارسی
«مؤمن» ده همزه هانكی حرفڭ اوزرنده؟|«Mü'min»de hemze hangi harfin üzerinde?|واو|الف|دیش
صوڭده همزه چوغی زمان نه اولور؟|Sonda hemze çoğu zaman ne olur?|دوشر|ایكی اولور|واو اولور""")),
kur=kur("""
Hayat Arabî bir kelimedir.|حیات عربی بر كلمه‌در.|تركجه یوقدر
Ali kelimesi ayın ile başlar.|علی كلمه‌سی ع ایله باشلار.|ح بیتر
Hemze diş üzerinde durur.|همزه دیش اوزرنده دورر.|واو دوشر
Her gün bir mesele öğren.|هر كون بر مسئله اوكرن.|حیات اونوت"""),
kelimeler=kelime("""
ثروت|servet|zenginlik, varlık|isim|Arapça|چوق مال و ملك|çok mal ve mülk|اسكی كتابلرڭ ثروتنه قاووشور.|Eski kitapların servetine kavuşur.|Eski kitapların zenginliğine kavuşur.|ثروت ثروتنه
ثابت|sâbit|değişmeyen, sabit|sıfat|Arapça|یرندن قیمیلدامایان|yerinden kımıldamayan|ثابت بر سوز.|Sâbit bir söz.|Değişmeyen bir söz.|ثابت
حیات|hayat|hayat|isim|Arapça|یاشایش|yaşayış|حیات كوزلدر.|Hayat güzeldir.||حیات
حساب|hesap|hesap|isim|Arapça|صاییلری طوپلامه، چیقارمه|sayıları toplama, çıkarma|علی حساب درسنی سور.|Ali hesap dersini sever.||حساب
حكمت|hikmet|hikmet, bilgelik|isim|Arapça|درین بیلكی|derin bilgi|بو سوزده حكمت وار.|Bu sözde hikmet var.||حكمت
ذكر|zikir|anma|isim|Arapça|بر شیئی یاد ایتمه|bir şeyi yâd etme|صباحلری ذكر ایدردی.|Sabahları zikir ederdi.||ذكر
ذوق|zevk|zevk, tat|isim|Arapça|خوشه كیدن طات|hoşa giden tat|كتاب اوقومق بڭا ذوق ویریر.|Kitap okumak bana zevk verir.||ذوق
ظلم|zulüm|zulüm|isim|Arapça|حقسزلق، اذیت|haksızlık, eziyet|ظلم ایتمك كناهدر.|Zulüm etmek günahtır.||ظلم
ظهور|zuhur|ortaya çıkma|isim|Arapça|میدانه چیقمه|meydana çıkma|حقیقت ظهور ایتدی.|Hakikat zuhur etti.|Gerçek ortaya çıktı.|ظهور
فضیلت|fazilet|erdem|isim|Arapça|ایو خوی|iyi huy|صبر بر فضیلتدر.|Sabır bir fazilettir.||فضیلت
ضرر|zarar|zarar|isim|Arapça|بر شیئڭ كتیردیكی فنالق|bir şeyin getirdiği fenalık|یالانڭ ضرری بیوكدر.|Yalanın zararı büyüktür.||ضرر ضرری
ضعیف|zayıf|zayıf|sıfat|Arapça|قوتی آز اولان|kuvveti az olan|خسته اولنجه ضعیف دوشدی.|Hasta olunca zayıf düştü.||ضعیف
عالم|âlem|dünya, âlem|isim|Arapça|بتون دنیا|bütün dünya|عالم كتابلرله طولیدر.|Âlem kitaplarla doludur.||عالم
عید|ıyd|bayram|isim|Arapça|بایرام|bayram|عید كونی هركس سوینیر.|Iyd günü herkes sevinir.|Bayram günü herkes sevinir.|عید
مؤمن|mü'min|inanan|isim|Arapça|ایمانی اولان|îmânı olan|مؤمن یالان سویله‌مز.|Mü'min yalan söylemez.||مؤمن
مسئله|mes'ele|mesele, sorun|isim|Arapça|حل ایدیلمسی لازم اولان ایش|hal edilmesi lâzım olan iş|هر كون بر مسئله اوكرن.|Her gün bir mesele öğren.||مسئله
رئیس|reis|başkan, kaptan|isim|Arapça|بر طوپلولغڭ باشی|bir topluluğun başı|كمینڭ رئیسی كلدی.|Geminin reisi geldi.|Geminin kaptanı geldi.|رئیس رئیسی
تأثیر|te'sir|etki|isim|Arapça|بر شیئڭ باشقه‌سنده براقدیغی ایز|bir şeyin başkasında bıraktığı iz|خواجه‌نڭ سوزی علییه تأثیر ایتدی.|Hocanın sözü Ali'ye te'sir etti.|Hocanın sözü Ali'yi etkiledi.|تأثیر
فائده|fâide|fayda|isim|Arapça|ایشه یاراما|işe yarama|فائده‌سنی كوررسڭ.|Faydasını görürsün.||فائده فائده‌سنی
ابتدا|ibtidâ|başlangıç|isim|Arapça|بر شیئڭ باشی|bir şeyin başı|هر ایشڭ ابتداسی كوچدر.|Her işin ibtidâsı güçtür.|Her işin başlangıcı zordur.|ابتدا ابتداسی"""),
hikaye=dict(baslik="یڭی حرفلر",baslikTr="Yeni Harfler",paragraflar=P("""
بر صباح مكتبده یڭی بر درس باشلادی. خواجه افندی تخته‌یه یدی حرف یازدی: ث ح خ ذ ض ظ ع.|Bir sabah mektepte yeni bir ders başladı. Hoca Efendi tahtaya yedi harf yazdı: se ha hı zel dad zı ayın.
«بو حرفلر تركجه كلمه‌لرده یوقدر. بر كلمه‌ده بونلردن بری وارسه، او كلمه چوغی زمان عربیدر» دیدی.|«Bu harfler Türkçe kelimelerde yoktur. Bir kelimede bunlardan biri varsa, o kelime çoğu zaman Arabîdir» dedi.|«Bu harfler Türkçe kelimelerde yoktur. Bir kelimede bunlardan biri varsa, o kelime çoğu zaman Arapçadır» dedi.
حسن ال قالدیردی: «بنم آدم ح ایله یازیلیر!» علی ده: «بنم آدمده ع وار» دیدی. خواجه افندی كولومسه‌دی: «هر ایكیسی ده عربیدر.»|Hasan el kaldırdı: «Benim adım ha ile yazılır!» Ali de: «Benim adımda ayın var» dedi. Hoca Efendi gülümsedi: «Her ikisi de Arabîdir.»|Hasan el kaldırdı: «Benim adım ha ile yazılır!» Ali de: «Benim adımda ayın var» dedi. Hoca Efendi gülümsedi: «Her ikisi de Arapçadır.»
«ث س كبی اوقونور: ثروت، ثابت. ح ایله خ ه كبیدر: حیات، حساب، حكمت. ذ ایله ظ ز اوقونور: ذكر، ذوق، ظلم، ظهور.»|«Se s gibi okunur: servet, sâbit. Ha ile hı h gibidir: hayat, hesap, hikmet. Zel ile zı z okunur: zikir, zevk, zulüm, zuhur.»
«ض بعضاً ز اوقونور: فضیلت، ضرر، ضعیف؛ بعضاً د: ضرب. ع باشده اوقونماز، سسلی كبی سویلنیر: عالم، عید.»|«Dad bazen z okunur: fazilet, zarar, zayıf; bazen d: darb. Ayın başta okunmaz, sesli gibi söylenir: âlem, ıyd.»
صوكره تخته‌یه ء اشارتنی یازدی: «بو همزه‌در. اورتاده الف، واو یا دیش اوزرنده دورر: تأثیر، مؤمن، مسئله، رئیس، فائده. صوڭده چوغی زمان یازیلماز: ابتدا.»|Sonra tahtaya hemze işaretini yazdı: «Bu hemzedir. Ortada elif, vav ya diş üzerinde durur: te'sir, mü'min, mes'ele, reis, fâide. Sonda çoğu zaman yazılmaz: ibtidâ.»
آقشام علی صحاف دكاننده كمال بكه دفترینی كوستردی. كمال بك: «آفرین! بو حرفلری بیلن، اسكی كتابلرڭ ثروتنه قاووشور. هر كون بر مسئله اوكرن؛ فائده‌سنی كوررسڭ» دیدی.|Akşam Ali sahaf dükkânında Kemal Bey'e defterini gösterdi. Kemal Bey: «Aferin! Bu harfleri bilen, eski kitapların servetine kavuşur. Her gün bir mesele öğren; faydasını görürsün» dedi."""),
sorular=Q("""
خواجه افندی تخته‌یه قاچ حرف یازدی؟|Hoca Efendi tahtaya kaç harf yazdı?|یدی|اوچ|اون
بو حرفلر هانكی كلمه‌لرده بولونور؟|Bu harfler hangi kelimelerde bulunur?|عربی كلمه‌لرده|تركجه كلمه‌لرده|هیچ بر كلمه‌ده
حسنڭ آدی هانكی حرفله یازیلیر؟|Hasan'ın adı hangi harfle yazılır?|ح|ه|خ
ذ ایله ظ ناصل اوقونور؟|Zel ile zı nasıl okunur?|ز|س|د
ع باشده ناصل اوقونور؟|Ayın başta nasıl okunur?|سسلی كبی|ه كبی|ك كبی
همزه اورتاده نه‌لرڭ اوزرنده دورر؟|Hemze ortada nelerin üzerinde durur?|الف، واو یا دیش|یالڭز ه|هیچ بر حرف
كمال بك علییه نه دیدی؟|Kemal Bey Ali'ye ne dedi?|هر كون بر مسئله اوكرن|حرفلری اونوت|كتاب صاتین آل"""),
ozet=dict(tr="Hoca Efendi Arapçaya mahsus yedi harfi ve hemzeyi öğretti; Ali akşam defterini Kemal Bey'e gösterdi, o da her gün bir mesele öğrenmesini öğütledi.",parca="خواجه افندی تخته‌یه عربیه مخصوص حرفلری یازدی.".split(),sahte=["تركجه","سیلدی"])))
yaz(U)
