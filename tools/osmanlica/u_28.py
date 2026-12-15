# Ünite 28 (Bölüm III, 6) — Mezîd Bâblar.
# Kaynaklar: İÜ AUZEF «Osmanlı Türkçesi» 5. ünite: mezid mastarın on iki vezninden dokuzu Türkçede kullanılır —
#  if'âl اسلام، tef'îl تسلیم، mufâ'ale مجادله، infi'âl انسجام، ifti'âl انتظام، tefa''ul تكلم، tefâ'ul تناسب، istif'âl استغفار;
#  mezid ism-i fâil örnekleri: مخلص muhlis, موحد muvahhid, مناسب münâsib, منقطع munkatı'.
#  Ankara Üniv. açık ders 88585: tef'îl ettirgen (فهم → تفهیم، علم → تعلیم); ism-i fâil başa ötreli mim, sondan önceki harf esreli
#  (معلّم mu'allim, مصوّر, مؤذن), ism-i mef'ûl aynı harf üstünlü (معلّم mu'allem, مزیّن، مركّب); tefa''ul dönüşlü (تشكر، تجمع)،
#  ism-i fâili متفعّل (متفكر mütefekkir, متبسم). Genel kaide: mim + sondan önceki harf esre → fâil, üstün → mef'ûl. Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-28",
giris=dict(baslik="Köke Harf Eklenince",cumleler=C("""
اوچ حرفلی كوكه زیاده حرف كلیرسه مزید فیه اولور.|Üç harfli köke ziyade harf gelirse mezîd fîh olur.|Üç harfli köke fazla harf gelirse mezîd fîh olur.
علم كوكندن تعلیم و معلم یاپیلیر.|İlm kökünden ta'lîm ve mu'allim yapılır.
هر بابڭ بر وزنی و بر معنا رنكی واردر.|Her bâbın bir vezni ve bir mânâ rengi vardır.|Her bâbın bir vezni ve bir anlam rengi vardır.
تفعیل بابی چوغی زمان ایتدیرمك بیلدیریر.|Tef'îl bâbı çoğu zaman ettirmek bildirir.
بو بابلردن اسم فاعل و اسم مفعول ده یاپیلیر.|Bu bâblardan ism-i fâil ve ism-i mef'ûl de yapılır.
علی بوكون یڭی معلمی قارشیلادی.|Ali bugün yeni muallimi karşıladı.""")),
gramer=dict(baslik="Mezîd Bâblar ve Fâil/Mef'ûlleri",
aciklama="<p>Üç harfli köke bir ya da birkaç <b>ziyade harf</b> eklenince <b>mezîd</b> (artırılmış) bir kalıp çıkar. Her kalıba <b>bâb</b> denir. Osmanlıcada en çok dokuz bâbın mastarı kullanılır (tablo).</p><p><b>Anlam rengi:</b> <b>Tef'îl</b> çoğu zaman ettirme bildirir (<span class='fa'>علم</span> bilmek → <span class='fa'>تعلیم</span> öğretmek). <b>Tefa''ul</b> dönüşlüdür (<span class='fa'>تفكر</span> düşünüp durmak). <b>Mufâ'ale</b> ve <b>tefâ'ul</b> karşılıklılık bildirir (<span class='fa'>مكالمه</span> karşılıklı konuşma, <span class='fa'>تعاون</span> yardımlaşma). <b>İstif'âl</b> çoğu zaman isteme bildirir (<span class='fa'>استغفار</span> af dileme).</p><p><b>İsm-i fâil ve ism-i mef'ûl:</b> Mezîd bâblarda ikisi de başa <b>ötreli mim</b> alarak yapılır. Sondan önceki harf <b>esre</b> okunursa ism-i fâil, <b>üstün</b> okunursa ism-i mef'ûl olur. Yazıları aynıdır, okunuşları ayrılır: <span class='fa'>معلم</span> mu'allim (öğreten) / mu'allem (öğretilmiş), <span class='fa'>محرر</span> muharrir (yazan) / muharrer (yazılmış).</p>",
tablolar=[dict(baslik="Osmanlıcada kullanılan dokuz bâb",satirlar=[["Bâb","Vezin","Örnek"],["if'âl","افعال","اكرام ikrâm · احسان ihsân"],["tef'îl","تفعیل","تعلیم ta'lîm · تعمیر ta'mîr"],["mufâ'ale","مفاعله","مكالمه mükâleme"],["tefa''ul","تفعّل","تكلم tekellüm · تفكر tefekkür"],["tefâ'ul","تفاعل","تعاون teâvün · تناسب tenâsüb"],["infi'âl","انفعال","انقلاب inkılâb"],["ifti'âl","افتعال","انتظار intizâr · اجتماع ictimâ'"],["istif'âl","استفعال","استقبال istikbâl · استفاده istifâde"],["if'ilâl","افعلال","(nadir)"]]),
 dict(baslik="Fâil ve mef'ûl: aynı yazı, iki okunuş",satirlar=[["Mastar","İsm-i fâil","İsm-i mef'ûl"],["تعلیم","معلم mu'allim","معلم mu'allem"],["تحریر","محرر muharrir","محرر muharrer"],["تفكر","متفكر mütefekkir","—"],["احسان","محسن muhsin","—"]])],
kartBaslik="Yeni bilgiler (dokun, dinle)",
kartlar=[["تفعیل","ettirme","tef'îl"],["تفعّل","dönüşlü","tefa''ul"],["مفاعله","karşılıklı","mufâ'ale"],["استفعال","isteme","istif'âl"],["معلم","öğreten / öğretilmiş","mu'allim"],["متفكر","düşünen","mütefekkir"]],
notlar=["<b>Bâbı tanıma:</b> Mastarın başındaki harflere bak: <span class='fa'>ت</span> ile başlayıp ortada <span class='fa'>ی</span> varsa tef'îl; <span class='fa'>است</span> ile başlıyorsa istif'âl; <span class='fa'>ان</span> ile başlıyorsa infi'âl ya da ifti'âl.","<b>Okuyan karar verir:</b> <span class='fa'>معلم</span> yazısı cümlenin anlamına göre mu'allim ya da mu'allem okunur. Osmanlıcada en çok fâil anlamı (öğretmen) kullanılır."],
ornekler=C("""
اكرام|ikrâm|
تعلیم|ta'lîm|
تعمیر|ta'mîr|
مكالمه|mükâleme|
تكلم|tekellüm|
تعاون|teâvün|
انقلاب|inkılâb|
انتظار|intizâr|
استقبال|istikbâl|
معلم|mu'allim|""")),
bosluk=bosluk("""
علم كوكندن اوكرتمك معناسنده: ___|تعلیم|تعلم|عالم|İlm kökünden öğretmek mânâsında: ta'lîm.
مكتبڭ دیواری ___ ایدیلدی.|تعمیر|تعمر|عمارت|Mektebin duvarı ta'mîr edildi.
ایكی كیشی ___ ایتدیلر.|مكالمه|تكلم|كلام|İki kişi mükâleme ettiler.
طلبه ___ ایچون باغچه‌ده طوپلاندی.|اجتماع|جمع|جامع|Talebe ictimâ' için bahçede toplandı.
یڭی معلمی ___ ایچون قاپی‌یه چیقدیلر.|استقبال|قبول|مقبول|Yeni muallimi istikbâl için kapıya çıktılar.
اوزون بر ___ دن صوكره كلدی.|انتظار|ناظر|نظر|Uzun bir intizârdan sonra geldi.
بو كتابدن چوق ___ ایتدم.|استفاده|فائده|مفید|Bu kitaptan çok istifâde ettim.
غزته‌ده یازی یازان ___ در.|محرر|تحریر|حرر|Gazetede yazı yazan muharrirdir."""),
secim=secim("""
تعلیم|تعلام|Tef'îl vezni: ت + kök + ی.|«Ta'lîm» hangisi?
اكرام|تكرام|İf'âl vezni: ا + kök + ا.|«İkrâm» hangisi?
مساعده|تساعد|Mufâ'ale vezni: م + ا + ه.|«Müsâade» hangisi?
تفكر|تفكیر|Tefa''ul: düşünüp durmak.|«Tefekkür» hangisi?
تناسب|تنسیب|Tefâ'ul vezni: ت + ا.|«Tenâsüb» hangisi?
انقلاب|اقلاب|İnfi'âl vezni: ان + kök.|«İnkılâb» hangisi?
استفاده|افاده|İstif'âl vezni: است + kök.|«İstifâde» hangisi?
متفكر|تفكر|İsm-i fâil başa mim alır.|«Mütefekkir» (düşünen) hangisi?"""),
diyaloglar=[dict(baslik="Yeni Muallim",durum="Mektebe yeni bir muallim gelecek; talebe bahçede toplanmış.",kisiler={"Hoca Efendi":5,"Ali":1,"Hasan":2},satirlar=D("""
Hoca Efendi|چوجوقلر، اجتماع ایدڭ. یڭی معلمی استقبال ایده‌جكز.|Çocuklar, ictimâ' edin. Yeni muallimi istikbâl edeceğiz.|Çocuklar, toplanın. Yeni öğretmeni karşılayacağız.
Ali|خواجه افندی، استقبال نه دیمك؟|Hoca Efendi, istikbâl ne demek?
Hoca Efendi|قارشیلامق. استفعال بابندندر.|Karşılamak. İstif'âl bâbındandır.
Hasan|یا اجتماع؟ او ده بر باب می؟|Ya ictimâ'? O da bir bâb mı?
Hoca Efendi|اوت، افتعال بابی: طوپلانمق.|Evet, ifti'âl bâbı: toplanmak.
Ali|انتظار ده اویله، دكل می؟|İntizâr da öyle, değil mi?
Hoca Efendi|آفرین. انتظار بكلمكدر، او ده افتعالدر.|Aferin. İntizâr beklemektir, o da ifti'âldir.
Hasan|معلم كلمه‌سی ناصل یاپیلمش؟|Muallim kelimesi nasıl yapılmış?
Hoca Efendi|تعلیمدن. باشه میم كلیر، ل اسره اوقونور.|Ta'lîmden. Başa mim gelir, lâm esre okunur.
Ali|ل اوستون اوقونورسه نه اولور؟|Lâm üstün okunursa ne olur?
Hoca Efendi|معلم اولور، یعنی اوكرتیلمش.|Mu'allem olur, yani öğretilmiş.
Hasan|ایشته معلم افندی كلیور!|İşte Muallim Efendi geliyor!"""))],
esle=esle("""
تعلیم|اوكرتمك
مكالمه|قارشیلیقلی قونوشمه
تعاون|یاردیملاشمه
انتظار|بكلمه
استقبال|قارشیلامه
متفكر|دوشونن"""),
okuma=dict(baslik="مزید بابلر",baslikTr="Mezîd Bâblar",paragraflar=P("""
اوچ حرفلی كوكه زیاده حرفلر كلیرسه یڭی قالبلر چیقار. بونلره مزید باب دینیر. عثمانلیجه‌ده طقوز باب قوللانیلیر.|Üç harfli köke ziyade harfler gelirse yeni kalıplar çıkar. Bunlara mezîd bâb denir. Osmanlıcada dokuz bâb kullanılır.
تفعیل ایتدیرمك بیلدیریر: تعلیم، تعمیر، تحریر. تفعل دونوشلودر: تكلم، تفكر. مفاعله و تفاعل قارشیلیقلیدر: مكالمه، مساعده، تعاون، تناسب.|Tef'îl ettirmek bildirir: ta'lîm, ta'mîr, tahrîr. Tefa''ul dönüşlüdür: tekellüm, tefekkür. Mufâ'ale ve tefâ'ul karşılıklıdır: mükâleme, müsâade, teâvün, tenâsüb.
مزید بابلرده اسم فاعل و اسم مفعول باشه میم آلیر. سوڭدن اولكی حرف اسره اوقونورسه فاعل، اوستون اوقونورسه مفعول اولور: معلم، محرر.|Mezîd bâblarda ism-i fâil ve ism-i mef'ûl başa mim alır. Sondan evvelki harf esre okunursa fâil, üstün okunursa mef'ûl olur: mu'allim, muharrir.|Mezîd bâblarda ism-i fâil ve ism-i mef'ûl başa mim alır. Sondan önceki harf esre okunursa fâil, üstün okunursa mef'ûl olur: mu'allim, muharrir."""),
sorular=Q("""
عثمانلیجه‌ده قاچ مزید باب قوللانیلیر؟|Osmanlıcada kaç mezîd bâb kullanılır?|طقوز|اوچ|اون ایكی
تفعیل نه بیلدیریر؟|Tef'îl ne bildirir?|ایتدیرمك|قارشیلیقلیلق|ایستمك
مكالمه هانكی بابدندر؟|Mükâleme hangi bâbdandır?|مفاعله|تفعیل|استفعال
مزید بابده اسم فاعل باشه نه آلیر؟|Mezîd bâbda ism-i fâil başa ne alır?|میم|تا|الف
سوڭدن اولكی حرف اوستون اوقونورسه نه اولور؟|Sondan evvelki harf üstün okunursa ne olur?|اسم مفعول|اسم فاعل|مصدر""")),
kur=kur("""
Tef'îl ettirmek bildirir.|تفعیل ایتدیرمك بیلدیریر.|تفعل دونوشلو
Yeni muallimi istikbâl ettik.|یڭی معلمی استقبال ایتدك.|انتظار اسكی
Bu kitaptan istifâde ettim.|بو كتابدن استفاده ایتدم.|فائده شو
İki kişi mükâleme ettiler.|ایكی كیشی مكالمه ایتدیلر.|تكلم اوچ"""),
kelimeler=kelime("""
تعلیم|ta'lîm|öğretme|isim|Arapça|اوكرتمه|öğretme|خواجه افندی تعلیم ایدر.|Hoca Efendi ta'lîm eder.|Hoca Efendi öğretir.|تعلیم
تعمیر|ta'mîr|onarma|isim|Arapça|اسكیی یڭیله‌مه|eskiyi yenileme|دیوار تعمیر ایدیلدی.|Duvar ta'mîr edildi.|Duvar onarıldı.|تعمیر
تحریر|tahrîr|yazma|isim|Arapça|یازی یازمه|yazı yazma|مكتوبی تحریر ایتدی.|Mektûbu tahrîr etti.|Mektubu yazdı.|تحریر
اكرام|ikrâm|ağırlama, ikram|isim|Arapça|مسافره ایولك|misafire iyilik|قهوه اكرام ایتدی.|Kahve ikrâm etti.||اكرام
ارسال|irsâl|gönderme|isim|Arapça|كوندرمه|gönderme|كتابی ارسال ایتدی.|Kitabı irsâl etti.|Kitabı gönderdi.|ارسال
احسان|ihsân|iyilik, bağış|isim|Arapça|ایولك|iyilik|فقیره احسان ایتدی.|Fakire ihsân etti.|Yoksula iyilik etti.|احسان
مكالمه|mükâleme|karşılıklı konuşma|isim|Arapça|قارشیلیقلی قونوشمه|karşılıklı konuşma|ایكی دوست مكالمه ایتدی.|İki dost mükâleme etti.|İki dost konuştu.|مكالمه
مساعده|müsâade|izin|isim|Arapça|اذن|izin|مساعده‌ڭزله.|Müsâadenizle.|İzninizle.|مساعده مساعده‌ڭزله
تكلم|tekellüm|konuşma|isim|Arapça|سوز سویله‌مه|söz söyleme|عربیجه تكلم ایدر.|Arabîce tekellüm eder.|Arapça konuşur.|تكلم
تفكر|tefekkür|derin düşünme|isim|Arapça|دوشونوب طورمه|düşünüp durma|تفكر بر عبادتدر.|Tefekkür bir ibâdettir.||تفكر
تعاون|teâvün|yardımlaşma|isim|Arapça|یاردیملاشمه|yardımlaşma|كویده تعاون واردر.|Köyde teâvün vardır.|Köyde yardımlaşma vardır.|تعاون
تناسب|tenâsüb|uygunluk, oran|isim|Arapça|اویغونلق|uygunluk|حرفلر آراسنده تناسب وار.|Harfler arasında tenâsüb var.|Harfler arasında uyum var.|تناسب
انقلاب|inkılâb|köklü değişme|isim|Arapça|بیوك دكیشمه|büyük değişme|یازیده بر انقلاب.|Yazıda bir inkılâb.|Yazıda köklü bir değişiklik.|انقلاب
انتظار|intizâr|bekleme|isim|Arapça|بكله‌مه|bekleme|اوزون بر انتظار.|Uzun bir intizâr.|Uzun bir bekleyiş.|انتظار
اجتماع|ictimâ'|toplanma|isim|Arapça|طوپلانمه|toplanma|طلبه اجتماع ایتدی.|Talebe ictimâ' etti.|Öğrenciler toplandı.|اجتماع
استقبال|istikbâl|karşılama; gelecek|isim|Arapça|قارشیلامه|karşılama|معلمی استقبال ایتدك.|Muallimi istikbâl ettik.|Öğretmeni karşıladık.|استقبال
استفاده|istifâde|yararlanma|isim|Arapça|فائده‌لانمه|faydalanma|كتابدن استفاده ایتدم.|Kitaptan istifâde ettim.|Kitaptan yararlandım.|استفاده
معلم|mu'allim|öğretmen|isim|Arapça|اوكرتن|öğreten|یڭی معلم كلدی.|Yeni mu'allim geldi.|Yeni öğretmen geldi.|معلم معلمی
محرر|muharrir|yazar|isim|Arapça|یازی یازان|yazı yazan|غزته محرری.|Gazete muharriri.|Gazete yazarı.|محرر محرری
متفكر|mütefekkir|düşünür|isim|Arapça|دوشونن|düşünen|مشهور بر متفكر.|Meşhur bir mütefekkir.|Ünlü bir düşünür.|متفكر"""),
hikaye=dict(baslik="یڭی معلم",baslikTr="Yeni Muallim",paragraflar=P("""
بر صباح مكتبڭ باغچه‌سنده بیوك بر اجتماع واردی. یڭی بر معلم كله‌جكدی. طلبه قاپینڭ اوڭنده انتظار ایدیوردی.|Bir sabah mektebin bahçesinde büyük bir ictimâ' vardı. Yeni bir muallim gelecekti. Talebe kapının önünde intizâr ediyordu.|Bir sabah okulun bahçesinde büyük bir toplantı vardı. Yeni bir öğretmen gelecekti. Öğrenciler kapının önünde bekliyordu.
خواجه افندی: «استقبال ایچون حاضر اولڭ» دیدی. یڭی معلم كلنجه هركس آیاغه قالقدی. معلم افندی تشكر ایتدی و براز تكلم ایتدی.|Hoca Efendi: «İstikbâl için hâzır olun» dedi. Yeni muallim gelince herkes ayağa kalktı. Muallim Efendi teşekkür etti ve biraz tekellüm etti.|Hoca Efendi: «Karşılama için hazır olun» dedi. Yeni öğretmen gelince herkes ayağa kalktı. Muallim Efendi teşekkür etti ve biraz konuştu.
درسده خواجه افندی بابلری یازدی: «تعلیم، تعمیر، تحریر تفعیلدر؛ اكرام، احسان، ارسال افعالدر؛ مكالمه، مساعده مفاعله‌در.»|Derste Hoca Efendi bâbları yazdı: «Ta'lîm, ta'mîr, tahrîr tef'îldir; ikrâm, ihsân, irsâl if'âldir; mükâleme, müsâade mufâ'aledir.»
«تكلم و تفكر تفعلدر؛ تعاون و تناسب تفاعلدر؛ انقلاب انفعالدر؛ اجتماع و انتظار افتعالدر؛ استقبال و استفاده استفعالدر.»|«Tekellüm ve tefekkür tefa''uldür; teâvün ve tenâsüb tefâ'uldür; inkılâb infi'âldir; ictimâ' ve intizâr ifti'âldir; istikbâl ve istifâde istif'âldir.»
علی صوردی: «معلم كلمه‌سی ده بورادن می؟» خواجه افندی: «اوت، تعلیمدن. اوكرتن معلم، اوكرتیلمش معلم اوقونور» دیدی.|Ali sordu: «Muallim kelimesi de buradan mı?» Hoca Efendi: «Evet, ta'lîmden. Öğreten mu'allim, öğretilmiş mu'allem okunur» dedi.
آقشام دكانه بر غزته محرری كلدی. احمد افندی اوڭا قهوه اكرام ایتدی. ایكیسی اوزون بر مكالمه ایتدیلر.|Akşam dükkâna bir gazete muharriri geldi. Ahmed Efendi ona kahve ikrâm etti. İkisi uzun bir mükâleme ettiler.|Akşam dükkâna bir gazete yazarı geldi. Ahmed Efendi ona kahve ikram etti. İkisi uzun uzun konuştular.
محرر كیدركن علی‌یه دیدی: «اوقو، تفكر ایت؛ بلكه سن ده بر متفكر اولورسڭ.» علی بو سوزدن چوق استفاده ایتدی.|Muharrir giderken Ali'ye dedi: «Oku, tefekkür et; belki sen de bir mütefekkir olursun.» Ali bu sözden çok istifâde etti.|Yazar giderken Ali'ye dedi: «Oku, düşün; belki sen de bir düşünür olursun.» Ali bu sözden çok yararlandı."""),
sorular=Q("""
باغچه‌ده نه واردی؟|Bahçede ne vardı?|بیوك بر اجتماع|بر انقلاب|بر مكالمه
طلبه نه ایدیوردی؟|Talebe ne ediyordu?|انتظار|تعمیر|تحریر
تعلیم هانكی بابدندر؟|Ta'lîm hangi bâbdandır?|تفعیل|افعال|استفعال
استقبال هانكی بابدندر؟|İstikbâl hangi bâbdandır?|استفعال|افتعال|تفاعل
اوكرتیلمش معناسنده معلم ناصل اوقونور؟|Öğretilmiş mânâsında muallim nasıl okunur?|معلم (mu'allem)|معلم (mu'allim)|تعلیم
آقشام دكانه كیم كلدی؟|Akşam dükkâna kim geldi?|بر محرر|بر معلم|بر تاجر
محرر علی‌یه نه دیدی؟|Muharrir Ali'ye ne dedi?|تفكر ایت|تعمیر ایت|ارسال ایت"""),
ozet=dict(tr="Mektep yeni muallimi topluca karşıladı; Hoca Efendi mezîd bâbları öğretti; akşam sahafa gelen bir muharrir Ali'ye tefekkürü öğütledi.",parca="طلبه یڭی معلمی استقبال ایتدی.".split(),sahte=["انتظار","محرر"])))
yaz(U)
