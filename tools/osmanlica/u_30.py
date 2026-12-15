# Ünite 30 (Bölüm III, 8) — İsm-i Mekân, Zaman, Âlet; Nisbet.
# Kaynaklar: İÜ AUZEF «Osmanlı Türkçesi» 5. ünite: ism-i zaman/mekân vezinleri مفعل، مفعل (ve ه ile) — مزرعه mezraa, مولد mevlid, محشر mahşer;
#  ism-i âlet مفعل، مفعال — مفتاح miftâh, مجمر micmer, مزراق mızrâk, مغفر miğfer; ism-i mensûb: sona (şeddeli) ی eklenir, Osmanlıcada «î»
#  okunur — عربی Arabî, لغوی lügavî, نباتی nebâtî, استانبولی İstanbulî, مكی Mekkî, علمی ilmî.
#  OMÜ R. Karagöz, İsm-i Mensûb tablosu: قونیه → قونوی Konevî, مصر → مصری Mısrî, مدینه → مدنی Medenî, مكه → مكی Mekkî.
#  Ankara açık ders 40370 (AÖF): ism-i mekân, zaman, âlet, mensûb tanımları. Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-30",
giris=dict(baslik="Yer, Zaman, Âlet",cumleler=C("""
مسجد سجده ایدیلن یردر.|Mescid secde edilen yerdir.
مكتب یازی اوكرنیلن یر دیمكدر.|Mekteb yazı öğrenilen yer demektir.
مفتاح آچمغه یارایان آلتدر.|Miftâh açmaya yarayan âlettir.|Miftâh (anahtar) açmaya yarayan alettir.
بر كلمه‌نڭ صوڭنه ی كلیرسه نسبت بیلدیریر.|Bir kelimenin sonuna ye gelirse nisbet bildirir.
عربی، تركی، فارسی نسبت كلمه‌لریدر.|Arabî, Türkî, Fârisî nisbet kelimeleridir.
علی بوكون باباسیله بر مطبعه‌یه كیتدی.|Ali bugün babasıyla bir matbaaya gitti.""")),
gramer=dict(baslik="İsm-i Mekân, Zaman, Âlet ve Nisbet",
aciklama="<p><b>İsm-i mekân ve zaman</b> işin yapıldığı yeri ya da zamanı gösterir. Başta <b>mim</b> vardır; vezinleri <span class='fa'>مفعل</span> (mef'al, mef'il) ve sonu <span class='fa'>ه</span> ile <span class='fa'>مفعله</span>: <span class='fa'>مكتب</span> mekteb (yazı yeri), <span class='fa'>مجلس</span> meclis (oturulan yer), <span class='fa'>مسجد</span> mescid, <span class='fa'>منزل</span> menzil (inilen yer), <span class='fa'>مطبعه</span> matbaa (basılan yer), <span class='fa'>مزرعه</span> mezraa. <span class='fa'>مولد</span> mevlid (doğum yeri ve zamanı), <span class='fa'>مغرب</span> mağrib (güneşin battığı yer/zaman) hem yer hem zaman bildirebilir.</p><p><b>İsm-i âlet</b> işin yapıldığı aleti gösterir. Başta <b>esreli mim</b> vardır: <span class='fa'>مفعال</span> mif'âl — <span class='fa'>مفتاح</span> miftâh (anahtar), <span class='fa'>مقراض</span> mikrâz (makas), <span class='fa'>میزان</span> mîzân (terazi); <span class='fa'>مفعل</span> mif'al — <span class='fa'>مغفر</span> miğfer.</p><p><b>İsm-i mensûb (nisbet)</b>: Bir kelimenin sonuna <span class='fa'>ی</span> getirilir, <b>î</b> okunur; «-a ait, -lı» anlamı verir: <span class='fa'>عرب</span> → <span class='fa'>عربی</span> Arabî, <span class='fa'>علم</span> → <span class='fa'>علمی</span> ilmî, <span class='fa'>مكه</span> → <span class='fa'>مكی</span> Mekkî (sondaki <span class='fa'>ه</span> düşer), <span class='fa'>قونیه</span> → <span class='fa'>قونوی</span> Konevî.</p>",
tablolar=[dict(baslik="Vezinler",satirlar=[["Çeşit","Vezin","Örnek"],["mekân/zaman","مفعل","مجلس meclis · مغرب mağrib"],["mekân","مفعله","مطبعه matbaa · مزرعه mezraa"],["âlet","مفعال","مفتاح miftâh · مقراض mikrâz"],["âlet","مفعل","مغفر miğfer"],["nisbet","ـی","عربی Arabî · علمی ilmî"]]),
 dict(baslik="Nisbet",satirlar=[["Kelime","Nisbet","Okunuş"],["عرب","عربی","Arabî"],["دین","دینی","dînî"],["ادب","ادبی","edebî"],["ملت","ملی","millî"],["مكه","مكی","Mekkî"],["قونیه","قونوی","Konevî"]])],
kartBaslik="Yeni bilgiler (dokun, dinle)",
kartlar=[["مفعل","yer, zaman","mef'al"],["مفعله","yer","mef'ale"],["مفعال","âlet","mif'âl"],["ـی","nisbet — î","Arabî"],["مطبعه","basımevi","matbaa"],["مفتاح","anahtar","miftâh"]],
notlar=["<b>Başta mim gördüğünde</b> üç ihtimali düşün: ism-i mef'ûl (<span class='fa'>مكتوب</span>), ism-i mekân/zaman (<span class='fa'>مكتب</span>), ism-i âlet (<span class='fa'>مفتاح</span>). Vav varsa mef'ûl, mif'âl kalıbında elif varsa çoğu zaman âlettir.","<b>Nisbet yâsı</b> Türkçe ekle de birleşir: <span class='fa'>علمی بر كتاب</span> ilmî bir kitap, <span class='fa'>ملی</span> millî."],
ornekler=C("""
مسجد|mescid|
مجلس|meclis|
منزل|menzil|
مطبعه|matbaa|
مولد|mevlid|
مغرب|mağrib|
مفتاح|miftâh|
میزان|mîzân|
عربی|Arabî|
دینی|dînî|""")),
bosluk=bosluk("""
كتاب باصیلان یره ___ دینیر.|مطبعه|مطبوع|طبع|Kitap basılan yere matbaa denir.
قاپی‌یی آچان آلت ___ در.|مفتاح|فتح|فاتح|Kapıyı açan alet miftâhtır.
كاغدی ___ ایله كسدی.|مقراض|قرض|مقروض|Kâğıdı mikrâz ile kesdi.
كونش ___ دن دوغار.|مشرق|مغرب|مخزن|Güneş maşrıktan doğar.
كونش ___ دن باتار.|مغرب|مشرق|مدخل|Güneş mağribden batar.
عربلره منسوب: ___|عربی|عرب|اعراب|Araplara mensûb: Arabî.
علمه منسوب: ___|علمی|عالم|معلوم|İlme mensûb: ilmî.
كتابلر دكانڭ ___ ینده‌در.|مخزن|مخرج|مولد|Kitaplar dükkânın mahzenindedir."""),
secim=secim("""
مسجد|ساجد|Secde edilen yer: mef'il vezni.|«Mescid» hangisi?
مجلس|جالس|Oturulan yer: mef'il vezni.|«Meclis» hangisi?
مطبعه|مطبوع|Basılan yer: mef'ale vezni.|«Matbaa» hangisi?
مفتاح|فاتح|Açma aleti: mif'âl vezni.|«Miftâh» hangisi?
میزان|موزون|Tartı aleti: mîzân.|«Mîzân» (terazi) hangisi?
مدخل|داخل|Girilen yer: mef'al vezni.|«Medhal» (giriş) hangisi?
فارسی|فارس|Nisbet yâsı: -î.|«Fârisî» hangisi?
ملی|ملت|Nisbet yâsı: millî.|«Millî» hangisi?"""),
diyaloglar=[dict(baslik="Matbaada",durum="Ahmed Efendi ile Ali bir matbaayı gezer; matbaacı onlara yol gösterir.",kisiler={"Matbaacı":3,"Ahmed Efendi":4,"Ali":1},satirlar=D("""
Matbaacı|خوش كلدڭز. بوراسی مطبعه‌نڭ مدخلیدر.|Hoş geldiniz. Burası matbaanın medhalidir.|Hoş geldiniz. Burası matbaanın girişidir.
Ali|مطبعه نه دیمك؟|Matbaa ne demek?
Ahmed Efendi|طبع ایدیلن یر، یعنی كتاب باصیلان یر.|Tab' edilen yer, yani kitap basılan yer.
Matbaacı|شو اوطه مجلسدر، اوراده محررلر اوطورر.|Şu oda meclistir, orada muharrirler oturur.
Ali|یا آشاغیده نه وار؟|Ya aşağıda ne var?
Matbaacı|مخزن. كاغدلر اوراده‌در. ایشته مفتاحی.|Mahzen. Kâğıtlar oradadır. İşte miftâhı.|Depo. Kâğıtlar oradadır. İşte anahtarı.
Ahmed Efendi|بو آلت نه؟ مقراضه بڭزیور.|Bu alet ne? Mikrâza benziyor.|Bu alet ne? Makasa benziyor.
Matbaacı|اوت، كاغد كسمك ایچون بیوك بر مقراضدر.|Evet, kâğıt kesmek için büyük bir mikrâzdır.|Evet, kâğıt kesmek için büyük bir makastır.
Ali|بوراده هانكی كتابلر باصیلیر؟|Burada hangi kitaplar basılır?
Matbaacı|عربی، فارسی، تركی؛ علمی و ادبی كتابلر.|Arabî, Fârisî, Türkî; ilmî ve edebî kitaplar.
Ahmed Efendi|دینی كتابلر ده باصیلیر می؟|Dînî kitaplar da basılır mı?
Matbaacı|البته. شیمدی بر مولد كتابی باصیلیور.|Elbette. Şimdi bir mevlid kitabı basılıyor."""))],
esle=esle("""
مسجد|سجده ایدیلن یر
مطبعه|كتاب باصیلان یر
مفتاح|آچمه آلتی
میزان|طارتی آلتی
مشرق|كونشڭ دوغدیغی یر
عربی|عربه منسوب"""),
okuma=dict(baslik="یر، زمان، آلت",baslikTr="Yer, Zaman, Âlet",paragraflar=P("""
بر ایشڭ یاپیلدیغی یری یا زمانی كوسترن كلمه‌یه اسم مكان و اسم زمان دینیر. باشنده میم واردر: مكتب، مجلس، مسجد، منزل، مطبعه.|Bir işin yapıldığı yeri ya zamanı gösteren kelimeye ism-i mekân ve ism-i zaman denir. Başında mim vardır: mekteb, meclis, mescid, menzil, matbaa.|Bir işin yapıldığı yeri ya da zamanı gösteren kelimeye ism-i mekân ve ism-i zaman denir. Başında mim vardır: mekteb, meclis, mescid, menzil, matbaa.
بر ایشڭ آلتنی كوسترن كلمه‌یه اسم آلت دینیر. اڭ چوق مفعال وزننده‌در: مفتاح، مقراض، میزان.|Bir işin aletini gösteren kelimeye ism-i âlet denir. En çok mif'âl veznindedir: miftâh, mikrâz, mîzân.
بر كلمه‌نڭ صوڭنه ی كتیریلیرسه نسبت كلمه‌سی اولور: عربی، تركی، فارسی، علمی، ادبی، دینی، ملی.|Bir kelimenin sonuna ye getirilirse nisbet kelimesi olur: Arabî, Türkî, Fârisî, ilmî, edebî, dînî, millî."""),
sorular=Q("""
اسم مكانڭ باشنده هانكی حرف وار؟|İsm-i mekânın başında hangi harf var?|میم|تا|الف
مطبعه نه دیمكدر؟|Matbaa ne demektir?|كتاب باصیلان یر|كتاب|كاتب
اسم آلت اڭ چوق هانكی وزنده‌در؟|İsm-i âlet en çok hangi veznindedir?|مفعال|فاعل|افعل
نسبت ایچون صوڭه نه كتیریلیر؟|Nisbet için sona ne getirilir?|ی|ه|ت
علمی نه دیمكدر؟|İlmî ne demektir?|علمه منسوب|عالم|معلوم""")),
kur=kur("""
Matbaa kitap basılan yerdir.|مطبعه كتاب باصیلان یردر.|مكتب مفتاح
Miftâh açma aletidir.|مفتاح آچمه آلتیدر.|میزان كسمه
Güneş maşrıktan doğar.|كونش مشرقدن دوغار.|مغربدن باتار
Bu ilmî bir kitaptır.|بو علمی بر كتابدر.|ادبی شو"""),
kelimeler=kelime("""
مسجد|mescid|mescit, cami|isim|Arapça|سجده ایدیلن یر|secde edilen yer|مسجده كیتدی.|Mescide gitti.||مسجد مسجده
مجلس|meclis|toplantı yeri|isim|Arapça|اوطوریلان یر|oturulan yer|محررلر مجلسده.|Muharrirler meclisde.|Yazarlar toplantı odasında.|مجلس مجلسدر
منزل|menzil|konak yeri, ev|isim|Arapça|ایڭیلن یر|inilen yer|بر منزلده قالدیلر.|Bir menzilde kaldılar.|Bir konakta kaldılar.|منزل منزللرینه
مطبعه|matbaa|basımevi|isim|Arapça|كتاب باصیلان یر|kitap basılan yer|مطبعه‌یه كیتدیلر.|Matbaaya gittiler.||مطبعه مطبعه‌یه مطبعه‌نڭ
مخزن|mahzen|depo, ambar|isim|Arapça|ایشیا صاقلانان یر|eşya saklanan yer|كاغدلر مخزنده.|Kâğıtlar mahzende.|Kâğıtlar depoda.|مخزن مخزنده
مدخل|medhal|giriş|isim|Arapça|كیریلن یر|girilen yer|مطبعه‌نڭ مدخلی.|Matbaanın medhali.|Matbaanın girişi.|مدخل مدخلیدر مدخلنده
مخرج|mahrec|çıkış|isim|Arapça|چیقیلان یر|çıkılan yer|مخرج قاپیسی.|Mahrec kapısı.|Çıkış kapısı.|مخرج مخرجدن
مولد|mevlid|doğum yeri, doğum zamanı|isim|Arapça|طوغولان یر یا زمان|doğulan yer ya zaman|مولد كتابی باصیلیور.|Mevlid kitabı basılıyor.||مولد
مغرب|mağrib|batı; akşam vakti|isim|Arapça|كونشڭ باتدیغی یر|güneşin battığı yer|كونش مغربدن باتار.|Güneş mağribden batar.|Güneş batıdan batar.|مغرب مغربدن
مشرق|maşrık|doğu|isim|Arapça|كونشڭ دوغدیغی یر|güneşin doğduğu yer|مشرقدن كلدی.|Maşrıktan geldi.|Doğudan geldi.|مشرق مشرقدن
مفتاح|miftâh|anahtar|isim|Arapça|آچمه آلتی|açma aleti|مخزنڭ مفتاحی.|Mahzenin miftâhı.|Deponun anahtarı.|مفتاح مفتاحی
میزان|mîzân|terazi|isim|Arapça|طارتی آلتی|tartı aleti|كاغدی میزانده طارتدی.|Kâğıdı mîzânda tarttı.|Kâğıdı terazide tarttı.|میزان میزانده
مقراض|mikrâz|makas|isim|Arapça|كسمه آلتی|kesme aleti|بیوك بر مقراض.|Büyük bir mikrâz.|Büyük bir makas.|مقراض مقراضدر مقراضه
عربی|Arabî|Arapça; Araplara ait|sıfat|Arapça|عربه منسوب|Araba mensûb|عربی بر كتاب.|Arabî bir kitap.|Arapça bir kitap.|عربی
تركی|Türkî|Türkçe; Türklere ait|sıfat|Arapça|تركه منسوب|Türke mensûb|تركی شعرلر.|Türkî şiirler.|Türkçe şiirler.|تركی
فارسی|Fârisî|Farsça|sıfat|Arapça|فارسه منسوب|Fârsa mensûb|فارسی بر دیوان.|Fârisî bir dîvân.|Farsça bir divan.|فارسی
علمی|ilmî|bilimsel|sıfat|Arapça|علمه منسوب|ilme mensûb|علمی بر اثر.|İlmî bir eser.|Bilimsel bir eser.|علمی
ادبی|edebî|edebiyata ait|sıfat|Arapça|ادبه منسوب|edebe mensûb|ادبی كتابلر.|Edebî kitaplar.||ادبی
دینی|dînî|dinî|sıfat|Arapça|دینه منسوب|dîne mensûb|دینی بر كتاب.|Dînî bir kitap.||دینی
ملی|millî|ulusal|sıfat|Arapça|ملته منسوب|millete mensûb|ملی بر بایرام.|Millî bir bayram.|Ulusal bir bayram.|ملی"""),
hikaye=dict(baslik="مطبعه‌ده بر كون",baslikTr="Matbaada Bir Gün",paragraflar=P("""
بر جمعه صباحی احمد افندی ایله علی مسجده كیتدیلر. نمازدن صوكره احمد افندی: «بوكون سڭا بر مطبعه كوستره‌جكم» دیدی.|Bir cuma sabahı Ahmed Efendi ile Ali mescide gittiler. Namazdan sonra Ahmed Efendi: «Bugün sana bir matbaa göstereceğim» dedi.
مطبعه‌نڭ مدخلنده مطبعه‌جی اونلری قارشیلادی. «بوراسی مجلسدر؛ محررلر بوراده اوطورر» دیدی.|Matbaanın medhalinde matbaacı onları karşıladı. «Burası meclistir; muharrirler burada oturur» dedi.|Matbaanın girişinde matbaacı onları karşıladı. «Burası toplantı odasıdır; yazarlar burada oturur» dedi.
آشاغیده بیوك بر مخزن واردی. مطبعه‌جی مفتاحی چیقاردی و قاپی‌یی آچدی. ایچریده كاغد طوپلری، بیوك بر مقراض و بر میزان واردی.|Aşağıda büyük bir mahzen vardı. Matbaacı miftâhı çıkardı ve kapıyı açtı. İçeride kâğıt topları, büyük bir mikrâz ve bir mîzân vardı.|Aşağıda büyük bir depo vardı. Matbaacı anahtarı çıkardı ve kapıyı açtı. İçeride kâğıt topları, büyük bir makas ve bir terazi vardı.
«بوراده هر دلده كتاب باصارز: عربی، فارسی، تركی. علمی، ادبی و دینی اثرلر.» علی: «ملی بر غزته ده باصیلیر می؟» دیدی.|«Burada her dilde kitap basarız: Arabî, Fârisî, Türkî. İlmî, edebî ve dînî eserler.» Ali: «Millî bir gazete de basılır mı?» dedi.|«Burada her dilde kitap basarız: Arapça, Farsça, Türkçe. Bilimsel, edebî ve dinî eserler.» Ali: «Millî bir gazete de basılır mı?» dedi.
مطبعه‌جی كولدی: «اوت، هر صباح. شیمدی ایسه بر مولد كتابی باصیلیور. مشرقدن، مغربدن هر یره كیده‌جك.»|Matbaacı güldü: «Evet, her sabah. Şimdi ise bir mevlid kitabı basılıyor. Maşrıktan, mağribden her yere gidecek.»|Matbaacı güldü: «Evet, her sabah. Şimdi ise bir mevlid kitabı basılıyor. Doğudan batıya her yere gidecek.»
علی دوشوندی: «مطبعه، مسجد، مجلس، مخزن... هپسنڭ باشنده میم وار. مفتاح و مقراض ده آلتدر.»|Ali düşündü: «Matbaa, mescid, meclis, mahzen... Hepsinin başında mim var. Miftâh ve mikrâz da âlettir.»
مخرجدن چیقدیلر. یولده منزللرینه دونركن علی باباسنه بو كلمه‌لرڭ وزنلرینی بر بر صایدی.|Mahrecden çıktılar. Yolda menzillerine dönerken Ali babasına bu kelimelerin vezinlerini bir bir saydı.|Çıkıştan çıktılar. Yolda evlerine dönerken Ali babasına bu kelimelerin vezinlerini bir bir saydı."""),
sorular=Q("""
نمازدن اول نره‌یه كیتدیلر؟|Namazdan evvel nereye gittiler?|مسجده|مطبعه‌یه|مكتبه
محررلر نره‌ده اوطورر؟|Muharrirler nerede oturur?|مجلسده|مخزنده|مدخلده
مخزنده نه یوقدی؟|Mahzende ne yoktu?|كتاب صاندیغی|مقراض|میزان
مطبعه‌ده هانكی دللرده كتاب باصیلیر؟|Matbaada hangi dillerde kitap basılır?|عربی، فارسی، تركی|یالڭز عربی|یالڭز تركی
شیمدی هانكی كتاب باصیلیور؟|Şimdi hangi kitap basılıyor?|مولد كتابی|غزته|دیوان
علی‌یه كوره بو یرلرڭ باشنده نه وار؟|Ali'ye göre bu yerlerin başında ne var?|میم|ی|ت
نره‌دن چیقدیلر؟|Nereden çıktılar?|مخرجدن|مدخلدن|مسجددن"""),
ozet=dict(tr="Ali babasıyla bir matbaayı gezdi; meclisi, mahzeni, miftâhı, mikrâzı ve mîzânı gördü, ism-i mekân, âlet ve nisbet kelimelerini öğrendi.",parca="علی باباسیله بر مطبعه‌یی كزدی.".split(),sahte=["مسجده","مفتاح"])))
yaz(U)
