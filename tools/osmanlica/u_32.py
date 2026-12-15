# Ünite 32 (Bölüm III, 10) — Cem'-i Mükesser.
# Kaynaklar: İÜ AUZEF «Osmanlı Türkçesi» 6. ünite, cem'-i mükesser vezinleri ve örnekleri: افعال — طفل/اطفال, قلم/اقلام, ملك/املاك;
#  افاعل — عسكر/عساكر; افاعیل — حدیث/احادیث; فعله — طالب/طلبه; افعلاء — طبیب/اطبا; افعله — لباس/البسه, جواب/اجوبه;
#  فعلاء — غریب/غربا, عاقل/عقلا; فعائل — دلیل/دلائل, عقیده/عقائد; فواعل — ساحل/سواحل; فواعیل — قانون/قوانین, تاریخ/تواریخ;
#  فعالل — كوكب/كواكب; مفاعیل — مسكین/مساكین; فعول — حق/حقوق; فعل — كتاب/كتب; فعلان — اخ/اخوان.
#  Osmanlıcada sondaki hemze çoğu zaman yazılmaz (علماء → علما; 23. ünite). Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-32",
giris=dict(baslik="Kırık Çokluk",cumleler=C("""
عربیده بعض كلمه‌لر چوقلقده قالبنی دكیشدیریر.|Arabîde bazı kelimeler çoklukta kalıbını değiştirir.|Arapçada bazı kelimeler çoklukta kalıbını değiştirir.
كتاب كتب، قلم اقلام، طفل اطفال اولور.|Kitâb kütüb, kalem aklâm, tıfl etfâl olur.
بوڭا جمع مكسر، یعنی قیریق جمع دینیر.|Buna cem'-i mükesser, yani kırık cem' denir.|Buna cem'-i mükesser, yani kırık çokluk denir.
كوك حرفلری قالیر، وزن دكیشیر.|Kök harfleri kalır, vezin değişir.
هر كلمه‌نڭ جمعنی آیری اوكرنمك لازمدر.|Her kelimenin cem'ini ayrı öğrenmek lâzımdır.|Her kelimenin çokluğunu ayrıca öğrenmek gerekir.
علی ایله حسن بوكون دكانده كتبی صیره‌یه قویدیلر.|Ali ile Hasan bugün dükkânda kütübü sıraya koydular.|Ali ile Hasan bugün dükkânda kitapları sıraya koydular.""")),
gramer=dict(baslik="Cem'-i Mükesser (Kırık Çokluk)",
aciklama="<p><b>Cem'-i mükesser</b>, tekil kelimenin kalıbı «kırılarak» yapılan çokluktur: kök harfleri aynı kalır, harekeler ve ziyade harfler değişir. <span class='fa'>كتاب</span> kitâb → <span class='fa'>كتب</span> kütüb; <span class='fa'>عسكر</span> asker → <span class='fa'>عساكر</span> asâkir.</p><p>Kırık çokluğun kaidesi yoktur; hangi vezne gideceği kelimeye bağlıdır (semâî). Yine de en sık vezinleri tanırsan, metinde gördüğün kelimenin çokluk olduğunu anlarsın: başta <span class='fa'>ا</span> ile <span class='fa'>افعال</span>; ortada elif ile <span class='fa'>فعائل</span>، <span class='fa'>فواعیل</span>، <span class='fa'>مفاعیل</span>; sonda elif ile <span class='fa'>فعلا</span>.</p><p>Osmanlıcada <span class='fa'>علماء</span> gibi kelimelerin sonundaki hemze çoğu zaman yazılmaz: <span class='fa'>علما</span> ulemâ, <span class='fa'>فقرا</span> fukarâ.</p>",
tablolar=[dict(baslik="Sık vezinler",satirlar=[["Vezin","Tekil","Çoğul"],["افعال","طفل · قلم · ملك","اطفال · اقلام · املاك"],["افاعل","عسكر","عساكر"],["افاعیل","حدیث","احادیث"],["فعله","طالب","طلبه"],["افعله","لباس","البسه"],["فعلا","عالم · فقیر · عاقل","علما · فقرا · عقلا"],["فعائل","دلیل · عقیده","دلائل · عقائد"],["فواعل","ساحل","سواحل"],["فواعیل","قانون · تاریخ","قوانین · تواریخ"],["فعالل","كوكب","كواكب"],["مفاعیل","مسكین","مساكین"],["فعول","حق","حقوق"],["فعل","كتاب","كتب"],["فعلان","اخ","اخوان"]])],
kartBaslik="Yeni bilgiler (dokun, dinle)",
kartlar=[["كتب","kitaplar","kütüb"],["اطفال","çocuklar","etfâl"],["علما","âlimler","ulemâ"],["عساكر","askerler","asâkir"],["قوانین","kanunlar","kavânîn"],["كواكب","yıldızlar","kevâkib"]],
notlar=["<b>Türkçe ekle çift çokluk:</b> Osmanlıcada bazen kırık çokluğa bir de <span class='fa'>ـلر</span> eklenir; bunu eskiler hoş görmezdi ama halk dilinde vardır (<span class='fa'>اولادلر</span>).","<b>Çokluk tekil gibi kullanılabilir:</b> <span class='fa'>طلبه</span> (talebe) Türkçede tek öğrenci için de söylenir."],
ornekler=C("""
اطفال|etfâl|
اقلام|aklâm|
عساكر|asâkir|
احادیث|ehâdîs|
طلبه|talebe|
علما|ulemâ|
عقائد|akâid|
قوانین|kavânîn|
كواكب|kevâkib|
حقوق|hukûk|""")),
bosluk=bosluk("""
كتابڭ جمعی ___ در.|كتب|كتابات|كتابلر|Kitâbın cem'i kütübdür.
طفلڭ جمعی ___ در.|اطفال|طفلات|طوافل|Tıflın cem'i etfâldir.
عالمڭ جمعی ___ در.|علما|عالمین|عوالم|Âlimin cem'i ulemâdır.
قانونڭ جمعی ___ در.|قوانین|قانونات|اقانین|Kânûnun cem'i kavânîndir.
كوكبڭ جمعی ___ در.|كواكب|كوكبات|اكواك|Kevkebin cem'i kevâkibdir.
عسكرڭ جمعی ___ در.|عساكر|عسكرات|اعساك|Askerin cem'i asâkirdir.
حدیثڭ جمعی ___ در.|احادیث|حدیثات|حوادث|Hadîsin cem'i ehâdîsdir.
مسكینڭ جمعی ___ در.|مساكین|مسكنات|سكان|Miskînin cem'i mesâkîndir."""),
secim=secim("""
املاك|ملوكات|Mülk → emlâk: ef'âl vezni.|«Emlâk» hangisi?
البسه|لباسات|Libâs → elbise: ef'ile vezni.|«Elbise» (giysiler) hangisi?
فقرا|فقیرات|Fakîr → fukarâ: fu'alâ vezni.|«Fukarâ» hangisi?
عقلا|عاقلات|Âkıl → ukalâ: fu'alâ vezni.|«Ukalâ» hangisi?
سواحل|ساحلات|Sâhil → sevâhil: fevâil vezni.|«Sevâhil» hangisi?
تواریخ|تاریخات|Târih → tevârîh: fevâîl vezni.|«Tevârîh» hangisi?
اخوان|اخات|Ah → ihvân: fi'lân vezni.|«İhvân» (kardeşler) hangisi?
دلائل|دلیلات|Delîl → delâil: feâil vezni.|«Delâil» hangisi?"""),
diyaloglar=[dict(baslik="Rafları Düzenlemek",durum="Ahmed Efendi, Ali ve Hasan dükkândaki kitapları türlerine göre ayırıyor.",kisiler={"Ahmed Efendi":4,"Ali":1,"Hasan":2},satirlar=D("""
Ahmed Efendi|چوجوقلر، بوكون كتبی صیره‌یه قویه‌جغز.|Çocuklar, bugün kütübü sıraya koyacağız.|Çocuklar, bugün kitapları sıraya koyacağız.
Ali|كتب، كتابڭ جمعی دكل می؟|Kütüb, kitâbın cem'i değil mi?
Ahmed Efendi|اوت. بو رفه تواریخ قویڭ.|Evet. Bu rafa tevârîh koyun.|Evet. Bu rafa tarih kitaplarını koyun.
Hasan|تواریخ تاریخڭ جمعیدر. یا شو كتاب؟|Tevârîh târihin cem'idir. Ya şu kitap?
Ahmed Efendi|او احادیث كتابیدر، یوقاری رفه.|O ehâdîs kitabıdır, yukarı rafa.|O hadis kitabıdır, yukarı rafa.
Ali|بو ایسه قوانین كتابی. حقوق ایله بر یره می؟|Bu ise kavânîn kitabı. Hukûk ile bir yere mi?|Bu ise kanunlar kitabı. Hukuk ile bir yere mi?
Ahmed Efendi|اوت، قوانین و حقوق یان یانه.|Evet, kavânîn ve hukûk yan yana.
Hasan|عقائد كتابلری نره‌یه؟|Akâid kitapları nereye?
Ahmed Efendi|علمانڭ كتابلریله بر یره.|Ulemânın kitaplarıyla bir yere.|Âlimlerin kitaplarıyla bir yere.
Ali|بابا، بو اقلام كیمڭ؟|Baba, bu aklâm kimin?|Baba, bu kalemler kimin?
Ahmed Efendi|كمال بكڭ. یارین كلوب آلاجق.|Kemal Beyin. Yarın gelip alacak.|Kemal Bey'in. Yarın gelip alacak.
Hasan|شیمدی هر شی یرنده؛ اطفال ایشی بیتیردی!|Şimdi her şey yerinde; etfâl işi bitirdi!|Şimdi her şey yerinde; çocuklar işi bitirdi!"""))],
esle=esle("""
كتب|كتابلر
اطفال|چوجوقلر
علما|عالملر
قوانین|قانونلر
سواحل|ساحللر
كواكب|ییلدیزلر"""),
okuma=dict(baslik="جمع مكسر",baslikTr="Cem'-i Mükesser",paragraflar=P("""
عربیده بعض كلمه‌لر چوقلقده ات یا ین آلماز؛ قالبلری دكیشیر. بوڭا جمع مكسر دینیر: كتاب، كتب؛ طفل، اطفال.|Arabîde bazı kelimeler çoklukta ât ya în almaz; kalıpları değişir. Buna cem'-i mükesser denir: kitâb, kütüb; tıfl, etfâl.|Arapçada bazı kelimeler çoklukta -ât ya da -în almaz; kalıpları değişir. Buna cem'-i mükesser denir: kitâb, kütüb; tıfl, etfâl.
جمع مكسرڭ قاعده‌سی یوقدر؛ هر كلمه‌نڭ جمعی آیری اوكرنیلیر. امّا بعض وزنلر چوق قوللانیلیر: افعال، فعلا، فعائل، فواعیل، مفاعیل.|Cem'-i mükesserin kaidesi yoktur; her kelimenin cem'i ayrı öğrenilir. Ammâ bazı vezinler çok kullanılır: ef'âl, fu'alâ, feâil, fevâîl, mefâîl.|Kırık çokluğun kaidesi yoktur; her kelimenin çokluğu ayrı öğrenilir. Ama bazı vezinler çok kullanılır: ef'âl, fu'alâ, feâil, fevâîl, mefâîl.
عثمانلیجه‌ده جمع مكسر چوقدر: علما، فقرا، عقلا، عساكر، احادیث، قوانین، تواریخ، حقوق. بونلری طانیان اسكی كتابلری قولای اوقور.|Osmanlıcada cem'-i mükesser çoktur: ulemâ, fukarâ, ukalâ, asâkir, ehâdîs, kavânîn, tevârîh, hukûk. Bunları tanıyan eski kitapları kolay okur."""),
sorular=Q("""
جمع مكسرده نه دكیشیر؟|Cem'-i mükesserde ne değişir?|قالب|كوك|معنا
كتابڭ جمعی نه‌در؟|Kitâbın cem'i nedir?|كتب|كتابات|كاتبین
جمع مكسرڭ قاعده‌سی وار می؟|Cem'-i mükesserin kaidesi var mı?|خیر، یوقدر|اوت، بر قاعده‌سی وار|یالڭز ات
علما نه دیمكدر؟|Ulemâ ne demektir?|عالملر|معلملر|علملر
هانكیسی جمع مكسردر؟|Hangisi cem'-i mükesserdir?|قوانین|معلمین|كلمات""")),
kur=kur("""
Kütüb kitâbın cem'idir.|كتب كتابڭ جمعیدر.|اقلام قلمڭ
Ulemâ kitap yazdı.|علما كتاب یازدی.|فقرا اوقودی
Kevâkib gökte parlar.|كواكب كوكده پارلار.|سواحل دڭزده
Etfâl bahçede oynar.|اطفال باغچه‌ده اوینار.|عساكر یولده"""),
kelimeler=kelime("""
اطفال|etfâl|çocuklar|isim|Arapça|چوجوقلر|çocuklar|اطفال باغچه‌ده اوینار.|Etfâl bahçede oynar.|Çocuklar bahçede oynar.|اطفال
اقلام|aklâm|kalemler|isim|Arapça|قلملر|kalemler|بو اقلام كیمڭ؟|Bu aklâm kimin?|Bu kalemler kimin?|اقلام
املاك|emlâk|mülkler|isim|Arapça|ملكلر|mülkler|املاك دفتری.|Emlâk defteri.|Mülkler defteri.|املاك املاكی
عساكر|asâkir|askerler|isim|Arapça|عسكرلر|askerler|عساكر یوله چیقدی.|Asâkir yola çıktı.|Askerler yola çıktı.|عساكر عساكره
احادیث|ehâdîs|hadisler|isim|Arapça|حدیثلر|hadîsler|احادیث كتابی.|Ehâdîs kitabı.|Hadis kitabı.|احادیث
طلبه|talebe|öğrenciler|isim|Arapça|طالبلر، شاكردلر|tâlibler, şâkirdler|طلبه درسه كلدی.|Talebe derse geldi.|Öğrenciler derse geldi.|طلبه طلبه‌یه
البسه|elbise|giysiler|isim|Arapça|لباسلر|libâslar|یڭی البسه آلدی.|Yeni elbise aldı.|Yeni giysiler aldı.|البسه البسه‌نڭ
علما|ulemâ|âlimler|isim|Arapça|عالملر|âlimler|علما بو كتابی سور.|Ulemâ bu kitabı sever.|Âlimler bu kitabı sever.|علما علمانڭ
فقرا|fukarâ|yoksullar|isim|Arapça|فقیرلر|fakîrler|فقرایه یاردیم.|Fukarâya yardım.|Yoksullara yardım.|فقرا فقرایه
عقلا|ukalâ|akıllılar|isim|Arapça|عاقللر|âkıllar|عقلانڭ سوزی.|Ukalânın sözü.|Akıllıların sözü.|عقلا عقلانڭ
عقائد|akâid|inançlar|isim|Arapça|عقیده‌لر|akîdeler|عقائد كتابی.|Akâid kitabı.|İnanç esasları kitabı.|عقائد
سواحل|sevâhil|kıyılar|isim|Arapça|ساحللر|sâhiller|بوغازڭ سواحلی.|Boğazın sevâhili.|Boğazın kıyıları.|سواحل سواحلی سواحلنده
قوانین|kavânîn|kanunlar|isim|Arapça|قانونلر|kânûnlar|قوانین كتابی.|Kavânîn kitabı.|Kanunlar kitabı.|قوانین
تواریخ|tevârîh|tarihler, tarih kitapları|isim|Arapça|تاریخلر|târihler|بو رفه تواریخ.|Bu rafa tevârîh.|Bu rafa tarih kitapları.|تواریخ
كواكب|kevâkib|yıldızlar|isim|Arapça|ییلدیزلر|yıldızlar|كواكب پارلادی.|Kevâkib parladı.|Yıldızlar parladı.|كواكب
مساكین|mesâkîn|düşkünler|isim|Arapça|مسكینلر|miskînler|مساكینه اكمك.|Mesâkîne ekmek.|Düşkünlere ekmek.|مساكین مساكینه
حقوق|hukûk|haklar; hukuk|isim|Arapça|حقلر|haklar|حقوق كتابلری.|Hukûk kitapları.|Hukuk kitapları.|حقوق
كتب|kütüb|kitaplar|isim|Arapça|كتابلر|kitaplar|كتبی صیره‌یه قویدق.|Kütübü sıraya koyduk.|Kitapları sıraya koyduk.|كتب كتبی
اخوان|ihvân|kardeşler|isim|Arapça|قارداشلر|kardeşler|اخوان كبی دوستلر.|İhvân gibi dostlar.|Kardeş gibi dostlar.|اخوان
دلائل|delâil|deliller|isim|Arapça|دلیللر|deliller|دلائل كتابی.|Delâil kitabı.|Deliller kitabı.|دلائل"""),
hikaye=dict(baslik="رفلرده‌كی كتب",baslikTr="Raflardaki Kitaplar",paragraflar=P("""
بر جمعه ایرتسی احمد افندی دكانی دوزلتمك ایسته‌دی. علی ایله حسن یاردیمه كلدیلر. «بوكون كتبی صیره‌یه قویه‌جغز» دیدی.|Bir cuma ertesi Ahmed Efendi dükkânı düzeltmek istedi. Ali ile Hasan yardıma geldiler. «Bugün kütübü sıraya koyacağız» dedi.|Bir cumartesi Ahmed Efendi dükkânı düzeltmek istedi. Ali ile Hasan yardıma geldiler. «Bugün kitapları sıraya koyacağız» dedi.
ایلك رفه تواریخ، ایكنجی رفه احادیث، اوچنجی رفه عقائد و دلائل كتابلری قونولدی. قوانین و حقوق كتابلری ده یان یانه قویولدی.|İlk rafa tevârîh, ikinci rafa ehâdîs, üçüncü rafa akâid ve delâil kitapları konuldu. Kavânîn ve hukûk kitapları da yan yana koyuldu.|İlk rafa tarih kitapları, ikinci rafa hadis kitapları, üçüncü rafa akaid ve delil kitapları konuldu. Kanun ve hukuk kitapları da yan yana koyuldu.
بر صاندیقدن اسكی بر املاك دفتری چیقدی. ایچنده عساكره و طلبه‌یه ویریلن البسه‌نڭ حسابی یازیلیدی.|Bir sandıktan eski bir emlâk defteri çıktı. İçinde asâkire ve talebeye verilen elbisenin hesabı yazılıydı.|Bir sandıktan eski bir mülk defteri çıktı. İçinde askerlere ve öğrencilere verilen giysilerin hesabı yazılıydı.
احمد افندی: «اسكی زمانده علما و عقلا، فقرا و مساكین ایچون وقفلر یاپارلردی. بو دفتر اونلرڭ بر خاطره‌سیدر» دیدی.|Ahmed Efendi: «Eski zamanda ulemâ ve ukalâ, fukarâ ve mesâkîn için vakıflar yaparlardı. Bu defter onların bir hâtırasıdır» dedi.|Ahmed Efendi: «Eski zamanda âlimler ve akıllılar, yoksullar ve düşkünler için vakıflar yaparlardı. Bu defter onların bir hatırasıdır» dedi.
ماصانڭ اوزرنده بر طوتام اقلام واردی. «بونلر كمال بكڭ قلملریدر؛ یارین آلاجق» دیدی.|Masanın üzerinde bir tutam aklâm vardı. «Bunlar Kemal Beyin kalemleridir; yarın alacak» dedi.|Masanın üzerinde bir tutam kalem vardı. «Bunlar Kemal Bey'in kalemleridir; yarın alacak» dedi.
ایش بیتنجه اوچی ساحله ایندیلر. بوغازڭ سواحلنده اطفال اوینیوردی. كوكده كواكب بر بر پارلامغه باشلادی.|İş bitince üçü sâhile indiler. Boğazın sevâhilinde etfâl oynuyordu. Gökte kevâkib bir bir parlamaya başladı.|İş bitince üçü sahile indiler. Boğazın kıyılarında çocuklar oynuyordu. Gökte yıldızlar bir bir parlamaya başladı.
حسن: «بز ده اخوان كبی ایش كوردك» دیدی. علی كولدی: «اوت؛ كتب، تواریخ، كواكب... بوكون قیریق جمعلری چوق اوكرندك!»|Hasan: «Biz de ihvân gibi iş gördük» dedi. Ali güldü: «Evet; kütüb, tevârîh, kevâkib... Bugün kırık cem'leri çok öğrendik!»|Hasan: «Biz de kardeşler gibi iş gördük» dedi. Ali güldü: «Evet; kütüb, tevârîh, kevâkib... Bugün kırık çoklukları çok öğrendik!»"""),
sorular=Q("""
بوكون دكانده نه یاپیلدی؟|Bugün dükkânda ne yapıldı?|كتب صیره‌یه قونولدی|دكان صاتیلدی|كتب باصیلدی
ایلك رفه نه قونولدی؟|İlk rafa ne konuldu?|تواریخ|احادیث|قوانین
صاندیقدن نه چیقدی؟|Sandıktan ne çıktı?|بر املاك دفتری|بر قلم|بر مكتوب
اسكی زمانده كیملر وقف یاپاردی؟|Eski zamanda kimler vakıf yapardı?|علما و عقلا|اطفال|عساكر عساكره
اقلام كیمڭ؟|Aklâm kimin?|كمال بكڭ|علینڭ|حسنڭ
سواحلده كیم اوینیوردی؟|Sevâhilde kim oynuyordu?|اطفال|علما|عساكر عساكره
حسنه كوره ناصل ایش كوردیلر؟|Hasan'a göre nasıl iş gördüler?|اخوان كبی|عساكر كبی|علما كبی"""),
ozet=dict(tr="Ali ile Hasan sahafta kitapları türlerine göre dizdi, eski bir vakıf defteri buldu; akşam sahilde çocukları ve yıldızları seyrederek kırık çoklukları saydılar.",parca="علی ایله حسن كتبی صیره‌یه قویدیلر.".split(),sahte=["كواكب","باصدیلر"])))
yaz(U)
