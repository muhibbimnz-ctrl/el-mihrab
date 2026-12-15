# Ünite 29 (Bölüm III, 7) — Sıfat-ı Müşebbehe, İsm-i Tafdîl, Mübalağa.
# Kaynaklar: İÜ AUZEF «Osmanlı Türkçesi» 5. ünite: sıfat-ı müşebbehe فعیل — حكیم hakîm, فقیر fakîr, غریب garîb; افعل (kusur, renk) —
#  احمق ahmak, ابكم, اعمی a'mâ; ism-i tafdîl tek vezin افعل — اجهل echel, اكرم ekrem, اندر ender, اهون ehven;
#  mübalağalı ism-i fâil فعّال — علامه allâme, رزاق, غفار, سیاح seyyâh; فعول — صبور sabûr, غفور gafûr, غیور, شكور şekûr; فعّاله — طیاره;
#  فعّال vezninde meslek adları da var (جراح، قصاب) — mübalağa ile karıştırılmamalı.
#  OMÜ R. Karagöz «Arapça'da Bazı İsim ve Sıfat Türetme Vezinleri»: افعل vezni hem sıfat-ı müşebbehe hem tafdîl yapar, fark anlamdan;
#  tafdîlin müennesi فعلی; mübalağa فعیل de olur (سمیع، رحیم). Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-29",
giris=dict(baslik="Büyük, Daha Büyük, Çok",cumleler=C("""
كبیر بیوك، اكبر داها بیوك یا اڭ بیوك دیمكدر.|Kebîr büyük, ekber daha büyük ya en büyük demektir.|Kebîr büyük, ekber daha büyük ya da en büyük demektir.
كبیر بر صفت مشبهه‌در؛ اكبر بر اسم تفضیلدر.|Kebîr bir sıfat-ı müşebbehedir; ekber bir ism-i tafdîldir.
صبور چوق صبر ایدن دیمكدر.|Sabûr çok sabır eden demektir.
بو كلمه‌لره مبالغه‌لی اسم فاعل دینیر.|Bu kelimelere mübalağalı ism-i fâil denir.
هر بیرینڭ آیری بر وزنی واردر.|Her birinin ayrı bir vezni vardır.
دكانه اوزاق یرلردن بر سیاح كلدی.|Dükkâna uzak yerlerden bir seyyâh geldi.""")),
gramer=dict(baslik="Sıfat-ı Müşebbehe, İsm-i Tafdîl, Mübalağa",
aciklama="<p><b>Sıfat-ı müşebbehe</b> bir niteliğin kalıcı olarak bulunduğunu gösterir. En sık vezni <span class='fa'>فعیل</span>: <span class='fa'>كریم</span> kerîm (cömert), <span class='fa'>حكیم</span> hakîm, <span class='fa'>فقیر</span> fakîr, <span class='fa'>كبیر</span> kebîr (büyük), <span class='fa'>صغیر</span> sağîr (küçük), <span class='fa'>جمیل</span> cemîl (güzel). Kusur ve renk bildirenler <span class='fa'>افعل</span> veznindedir: <span class='fa'>احمق</span> ahmak.</p><p><b>İsm-i tafdîl</b> karşılaştırma bildirir: «daha, en». Tek vezni vardır: <span class='fa'>افعل</span>. <span class='fa'>كبیر</span> → <span class='fa'>اكبر</span> ekber (daha/en büyük), <span class='fa'>عظیم</span> → <span class='fa'>اعظم</span> a'zam, <span class='fa'>كثیر</span> → <span class='fa'>اكثر</span> ekser, <span class='fa'>حسن</span> → <span class='fa'>احسن</span> ahsen. <span class='fa'>افعل</span> vezni kusur sıfatlarında da kullanıldığından farkı anlamdan anlarsın.</p><p><b>Mübalağalı ism-i fâil</b> işi çok ya da her zaman yapanı gösterir: <span class='fa'>فعّال</span> (<span class='fa'>سیاح</span> seyyâh, çok gezen; <span class='fa'>علامه</span> allâme, çok bilgili), <span class='fa'>فعول</span> (<span class='fa'>صبور</span> sabûr, <span class='fa'>غفور</span> gafûr, <span class='fa'>شكور</span> şekûr), <span class='fa'>فعیل</span> (<span class='fa'>رحیم</span> rahîm, çok acıyan).</p>",
tablolar=[dict(baslik="Vezinler",satirlar=[["Çeşit","Vezin","Örnek"],["sıfat-ı müşebbehe","فعیل","كریم kerîm · جمیل cemîl"],["ism-i tafdîl","افعل","اكبر ekber · احسن ahsen"],["mübalağa","فعّال","سیاح seyyâh · علامه allâme"],["mübalağa","فعول","صبور sabûr · شكور şekûr"],["mübalağa","فعیل","رحیم rahîm"]]),
 dict(baslik="Sıfattan tafdîle",satirlar=[["Sıfat","Tafdîl","Anlam"],["كبیر","اكبر","daha/en büyük"],["عظیم","اعظم","daha/en ulu"],["كثیر","اكثر","daha/en çok"],["حسن","احسن","daha/en güzel"],["عالی","اعلی","daha/en yüce"]])],
kartBaslik="Yeni bilgiler (dokun, dinle)",
kartlar=[["فعیل","kalıcı nitelik","kerîm"],["افعل","daha, en","ekber"],["فعّال","çok yapan","seyyâh"],["فعول","çok yapan","sabûr"],["اكبر","en büyük","ekber"],["علامه","çok bilgili","allâme"]],
notlar=["<b>Dikkat:</b> <span class='fa'>فعّال</span> vezninde meslek adları da vardır (<span class='fa'>جراح</span> cerrâh, <span class='fa'>قصاب</span> kassâb); bunlar mübalağa değil, meslek bildirir.","<b>Tanıdık sözler:</b> «Allâhu ekber» sözündeki <span class='fa'>اكبر</span> ism-i tafdîldir: en büyük."],
ornekler=C("""
كریم|kerîm|
حكیم|hakîm|
جمیل|cemîl|
اكبر|ekber|
اعظم|a'zam|
احسن|ahsen|
سیاح|seyyâh|
علامه|allâme|
صبور|sabûr|
رحیم|rahîm|""")),
bosluk=bosluk("""
كبیرڭ اسم تفضیلی ___ در.|اكبر|كبار|مكبر|Kebîr'in ism-i tafdîli ekberdir.
كثیرڭ اسم تفضیلی ___ در.|اكثر|كثار|تكثیر|Kesîr'in ism-i tafdîli eksedir.
چوق كزن آدمه ___ دینیر.|سیاح|سائح|سیاحت|Çok gezen adama seyyâh denir.
چوق صبر ایدن ___ در.|صبور|صابر|مصبور|Çok sabır eden sabûrdur.
بو اولڭ ___ قسمی باغچه‌در.|اكثر|كثیر|كثرت|Bu evin ekser kısmı bahçedir.
اوزاق یره ___ یر دینیر.|بعید|اعلی|كریم|Uzak yere ba'îd yer denir.
پاره‌سی اولمایان آدم ___ در.|فقیر|اكبر|شكور|Parası olmayan adam fakîrdir.
اوزاق دیاردن كلن ___ بر آدم.|غریب|صغیر|اعظم|Uzak diyardan gelen garîb bir adam."""),
secim=secim("""
كریم|اكرم|Kalıcı nitelik: فعیل vezni.|«Kerîm» (cömert) hangisi?
اعظم|عظیم|Daha/en: افعل vezni.|«A'zam» (en ulu) hangisi?
احسن|حسین|Daha/en güzel: افعل vezni.|«Ahsen» hangisi?
اعلی|عالی|Daha/en yüce: افعل vezni.|«A'lâ» hangisi?
شكور|شاكر|Mübalağa: فعول vezni.|«Şekûr» (çok şükreden) hangisi?
غفور|غافر|Mübalağa: فعول vezni.|«Gafûr» (çok bağışlayan) hangisi?
صغیر|اصغر|Sıfat: فعیل; tafdîl افعل olur.|«Sağîr» (küçük) hangisi?
شریف|اشرف|Sıfat: فعیل vezni.|«Şerîf» hangisi?"""),
diyaloglar=[dict(baslik="Seyyâh",durum="Sahafa uzak yerlerden gelmiş bir gezgin girer; Ahmed Efendi ve Ali karşılar.",kisiler={"Seyyâh":3,"Ahmed Efendi":4,"Ali":1},satirlar=D("""
Seyyâh|سلام علیكم. بن بر سیاحم، بعید دیارلردن كلیرم.|Selâmün aleyküm. Ben bir seyyâhım, ba'îd diyarlardan gelirim.|Selamünaleyküm. Ben bir gezginim, uzak diyarlardan gelirim.
Ahmed Efendi|خوش كلدڭز. بویورڭ، اوطورڭ.|Hoş geldiniz. Buyurun, oturun.
Ali|بابا، سیاح نه دیمك؟|Baba, seyyâh ne demek?
Ahmed Efendi|چوق كزن آدم. فعال وزننده مبالغه‌در.|Çok gezen adam. Fa''âl vezninde mübalağadır.
Seyyâh|بن یوز شهر كزدم؛ اكثرینی یورویه‌رك.|Ben yüz şehir gezdim; ekserini yürüyerek.|Ben yüz şehir gezdim; çoğunu yürüyerek.
Ali|اڭ كوزلی هانكیسی ایدی؟|En güzeli hangisi idi?
Seyyâh|احسنی شبهه‌سز استانبولدر.|Ahseni şüphesiz İstanbul'dur.|En güzeli şüphesiz İstanbul'dur.
Ahmed Efendi|اوت، جمیل بر شهردر.|Evet, cemîl bir şehirdir.|Evet, güzel bir şehirdir.
Seyyâh|بڭا علامه بر عالمڭ كتابی لازم.|Bana allâme bir âlimin kitabı lâzım.|Bana çok bilgili bir âlimin kitabı lazım.
Ahmed Efendi|بو كتاب اوڭا. صبور اولڭ، آرایه‌یم.|Bu kitap onun. Sabûr olun, arayayım.|Bu kitap onun. Sabırlı olun, arayayım.
Seyyâh|الله رحیمدر؛ بولورسڭز.|Allah rahîmdir; bulursunuz.
Ali|بابا، رحیم ده چوق آجیان دیمك دكل می؟|Baba, rahîm de çok acıyan demek değil mi?"""))],
esle=esle("""
كبیر|بیوك
اكبر|داها بیوك، اڭ بیوك
سیاح|چوق كزن
صبور|چوق صبر ایدن
بعید|اوزاق
علامه|چوق بیلكیلی"""),
okuma=dict(baslik="صفت و تفضیل",baslikTr="Sıfat ve Tafdîl",paragraflar=P("""
بر نسنه‌ده دائما بولونان وصفی كوسترن كلمه‌یه صفت مشبهه دینیر. اڭ چوق فعیل وزننده‌در: كریم، حكیم، فقیر، غریب، جمیل.|Bir nesnede dâimâ bulunan vasfı gösteren kelimeye sıfat-ı müşebbehe denir. En çok fa'îl veznindedir: kerîm, hakîm, fakîr, garîb, cemîl.|Bir şeyde hep bulunan niteliği gösteren kelimeye sıfat-ı müşebbehe denir. En çok fa'îl veznindedir: kerîm, hakîm, fakîr, garîb, cemîl.
داها یا اڭ معناسی ویرن كلمه‌یه اسم تفضیل دینیر. تك وزنی افعلدر: اكبر، اعظم، اكثر، احسن، اعلی.|Daha ya en mânâsı veren kelimeye ism-i tafdîl denir. Tek vezni ef'aldir: ekber, a'zam, ekser, ahsen, a'lâ.|Daha ya da en anlamı veren kelimeye ism-i tafdîl denir. Tek vezni ef'aldir: ekber, a'zam, ekser, ahsen, a'lâ.
بر ایشی چوق یاپانی كوسترن كلمه‌یه مبالغه‌لی اسم فاعل دینیر: سیاح، علامه، صبور، غفور، شكور، رحیم.|Bir işi çok yapanı gösteren kelimeye mübalağalı ism-i fâil denir: seyyâh, allâme, sabûr, gafûr, şekûr, rahîm."""),
sorular=Q("""
صفت مشبهه اڭ چوق هانكی وزنده‌در؟|Sıfat-ı müşebbehe en çok hangi veznindedir?|فعیل|افعل|فعول
اسم تفضیلڭ وزنی هانكیسیدر؟|İsm-i tafdîlin vezni hangisidir?|افعل|فعیل|فعال
اكبر نه دیمكدر؟|Ekber ne demektir?|اڭ بیوك|كوچوك|چوق كزن
سیاح هانكیسیدر؟|Seyyâh hangisidir?|مبالغه|تفضیل|مصدر
صبور نه دیمكدر؟|Sabûr ne demektir?|چوق صبر ایدن|صبر|صبر ایدلمش""")),
kur=kur("""
Ekber en büyük demektir.|اكبر اڭ بیوك دیمكدر.|كبیر كوچوك
Ben bir seyyâhım.|بن بر سیاحم.|سن علامه
Bu şehir çok cemîldir.|بو شهر چوق جمیلدر.|بعید فقیر
Allah rahîmdir.|الله رحیمدر.|صبور كریم"""),
kelimeler=kelime("""
كریم|kerîm|cömert|sıfat|Arapça|ال آچیق|el açık|كریم بر آدم.|Kerîm bir adam.|Cömert bir adam.|كریم
حكیم|hakîm|bilge|sıfat|Arapça|حكمت صاحبی|hikmet sahibi|حكیم بر سوز.|Hakîm bir söz.|Bilgece bir söz.|حكیم
فقیر|fakîr|yoksul|sıfat|Arapça|پاره‌سی اولمایان|parası olmayan|فقیره یاردیم ایت.|Fakîre yardım et.|Yoksula yardım et.|فقیر فقیره
غریب|garîb|gurbetteki; tuhaf|sıfat|Arapça|وطنندن اوزاق|vatanından uzak|غریب بر یولجی.|Garîb bir yolcu.|Gurbette bir yolcu.|غریب
كبیر|kebîr|büyük|sıfat|Arapça|بیوك|büyük|كبیر بر كتابخانه.|Kebîr bir kitaphane.|Büyük bir kütüphane.|كبیر
صغیر|sağîr|küçük|sıfat|Arapça|كوچوك|küçük|صغیر بر قصبه.|Sağîr bir kasaba.|Küçük bir kasaba.|صغیر
جمیل|cemîl|güzel|sıfat|Arapça|كوزل|güzel|جمیل بر شهر.|Cemîl bir şehir.|Güzel bir şehir.|جمیل جمیلدر
بعید|ba'îd|uzak|sıfat|Arapça|اوزاق|uzak|بعید بر دیار.|Ba'îd bir diyar.|Uzak bir diyar.|بعید
شریف|şerîf|soylu, kutlu|sıfat|Arapça|شرفلی|şerefli|حدیث شریف.|Hadîs-i şerîf.||شریف
اكبر|ekber|en büyük|sıfat|Arapça|اڭ بیوك|en büyük|الله اكبر.|Allâhu ekber.|Allah en büyüktür.|اكبر
اعظم|a'zam|en ulu|sıfat|Arapça|اڭ اولو|en ulu|صدر اعظم.|Sadr-ı a'zam.|Sadrazam.|اعظم
اكثر|ekser|en çok|sıfat|Arapça|اڭ چوق|en çok|اكثر زمان اوقور.|Ekser zaman okur.|Çoğu zaman okur.|اكثر اكثرینی
احسن|ahsen|en güzel|sıfat|Arapça|اڭ كوزل|en güzel|احسنی بودر.|Ahseni budur.|En güzeli budur.|احسن احسنی
اعلی|a'lâ|en yüce, en iyi|sıfat|Arapça|اڭ ایو|en iyi|اعلی بر كاغد.|A'lâ bir kâğıt.|Çok iyi bir kâğıt.|اعلی
سیاح|seyyâh|gezgin|isim|Arapça|چوق كزن|çok gezen|بر سیاح كلدی.|Bir seyyâh geldi.|Bir gezgin geldi.|سیاح سیاحم
صبور|sabûr|çok sabırlı|sıfat|Arapça|چوق صبر ایدن|çok sabır eden|صبور اول.|Sabûr ol.|Sabırlı ol.|صبور
غفور|gafûr|çok bağışlayan|sıfat|Arapça|چوق عفو ایدن|çok affeden|الله غفوردر.|Allah gafûrdur.|Allah çok bağışlayandır.|غفور غفوردر
شكور|şekûr|çok şükreden|sıfat|Arapça|چوق شكر ایدن|çok şükreden|شكور بر قول.|Şekûr bir kul.|Çok şükreden bir kul.|شكور
رحیم|rahîm|çok acıyan|sıfat|Arapça|چوق مرحمت ایدن|çok merhamet eden|الله رحیمدر.|Allah rahîmdir.||رحیم رحیمدر
علامه|allâme|çok bilgili|sıfat|Arapça|چوق بیلكیلی|çok bilgili|علامه بر عالم.|Allâme bir âlim.|Çok bilgili bir âlim.|علامه"""),
hikaye=dict(baslik="سیاح",baslikTr="Gezgin",paragraflar=P("""
بر كون احمد افندینڭ دكانینه غریب بر آدم كیردی. «بن بر سیاحم، بعید دیارلردن كلیرم» دیدی.|Bir gün Ahmed Efendinin dükkânına garîb bir adam girdi. «Ben bir seyyâhım, ba'îd diyarlardan gelirim» dedi.|Bir gün Ahmed Efendi'nin dükkânına gurbette bir adam girdi. «Ben bir gezginim, uzak diyarlardan gelirim» dedi.
سیاح كبیر شهرلری و صغیر كویلری آڭلاتدی. «یوز شهر كزدم، اكثرینی یورویه‌رك. احسنی ایسه استانبولدر؛ چوق جمیل بر شهر.»|Seyyâh kebîr şehirleri ve sağîr köyleri anlattı. «Yüz şehir gezdim, ekserini yürüyerek. Ahseni ise İstanbul'dur; çok cemîl bir şehir.»|Gezgin büyük şehirleri ve küçük köyleri anlattı. «Yüz şehir gezdim, çoğunu yürüyerek. En güzeli ise İstanbul'dur; çok güzel bir şehir.»
«بعض یرده فقیر آدملر كوردم؛ امّا هپسی كریم ایدیلر. اكمكلرینی بنمله پایلاشدیلر.»|«Bazı yerde fakîr adamlar gördüm; ammâ hepsi kerîm idiler. Ekmeklerini benimle paylaştılar.»|«Bazı yerlerde yoksul insanlar gördüm; ama hepsi cömertti. Ekmeklerini benimle paylaştılar.»
«شیمدی علامه بر عالمڭ كتابنی آرارم. حكیم و شریف بر ذاتدر.» احمد افندی: «صبور اولڭ، بلكه بولورم» دیدی.|«Şimdi allâme bir âlimin kitabını ararım. Hakîm ve şerîf bir zâttır.» Ahmed Efendi: «Sabûr olun, belki bulurum» dedi.|«Şimdi çok bilgili bir âlimin kitabını arıyorum. Bilge ve soylu bir zattır.» Ahmed Efendi: «Sabırlı olun, belki bulurum» dedi.
كتاب اڭ یوكسك رفده، اعلی بر جلد ایچنده ایدی. سیاح سویندی: «الحمدلله! الله غفور و رحیمدر؛ قوللرینی اونوتماز.»|Kitap en yüksek rafta, a'lâ bir cilt içinde idi. Seyyâh sevindi: «Elhamdülillah! Allah gafûr ve rahîmdir; kullarını unutmaz.»|Kitap en yüksek rafta, çok iyi bir cilt içindeydi. Gezgin sevindi: «Elhamdülillah! Allah çok bağışlayan ve çok acıyandır; kullarını unutmaz.»
علی صوردی: «سز هپ بویله می شكر ایدرسڭز؟» سیاح: «اوت اوغلم، شكور بر قول اولمق ایسترم» دیدی.|Ali sordu: «Siz hep böyle mi şükr edersiniz?» Seyyâh: «Evet oğlum, şekûr bir kul olmak isterim» dedi.|Ali sordu: «Siz hep böyle mi şükredersiniz?» Gezgin: «Evet oğlum, çok şükreden bir kul olmak isterim» dedi.
آقشام اذان اوقوندی: الله اكبر. علی دوشوندی: «اكبر، اعظم، احسن... هپسی افعل وزننده. یارین خواجه افندی‌یه سویله‌یه‌جكم.»|Akşam ezan okundu: Allâhu ekber. Ali düşündü: «Ekber, a'zam, ahsen... Hepsi ef'al vezninde. Yarın Hoca Efendiye söyleyeceğim.»"""),
sorular=Q("""
دكانه كیم كیردی؟|Dükkâna kim girdi?|بر سیاح|بر محرر|بر تاجر
سیاح قاچ شهر كزمش؟|Seyyâh kaç şehir gezmiş?|یوز|اون|بیڭ
سیاحه كوره اڭ كوزل شهر هانكیسی؟|Seyyâha göre en güzel şehir hangisi?|استانبول|بغداد|قونیه
فقیر آدملر ناصل ایدیلر؟|Fakîr adamlar nasıl idiler?|كریم|ظالم|جاهل
كتاب نره‌ده ایدی؟|Kitap nerede idi?|اڭ یوكسك رفده|مكتبده|صاندیقده
سیاح ناصل بر قول اولمق ایستر؟|Seyyâh nasıl bir kul olmak ister?|شكور|غریب|كبیر
اكبر هانكی وزنده‌در؟|Ekber hangi veznindedir?|افعل|فعیل|فعال"""),
ozet=dict(tr="Uzak diyarlardan gelen bir seyyâh sahafta gezdiği şehirleri anlattı ve aradığı kitabı buldu; Ali ef'al veznini fark etti.",parca="سیاح آرادیغی كتابی دكانده بولدی.".split(),sahte=["اكبر","مكتبده"])))
yaz(U)
