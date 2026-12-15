# Ünite 39 (Bölüm V, 1) — Rakamlar ve Tarih.
# Kaynaklar: Rûmî aylar ve yazılışları: Wikipedia «Rumi calendar» (مارت، نیسان، مایس، حزیران، تموز، اغستوس، ایلول، تشرین اول، تشرین ثانی،
#  كانون اول، كانون ثانی، شباط; malî yıl Mart'ta başlar; Rûmî ile milâdî arasında sabit 584 yıl). OMÜ Osmanlı Türkçesi final cevapları
#  (tar-itbf.omu.edu.tr): «فی ٢٥ تشرین اول ١٣١٦» → 1316 + 584 = 1900, 20. yüzyılda güne 13 eklenir → 7 Kasım 1900; hicrî aylar sırası.
#  Devlet Arşivleri kısaltma listesi: hicrî aylar Muharrem, Safer, Rebîülevvel, Rebîülâhir, Cemâziyelevvel, Cemâziyelâhir, Receb, Şaban,
#  Ramazan, Şevval, Zilkade, Zilhicce; Evâil, Evâsıt, Evâhir (ayın ilk, orta, son on günü). boenstitu.com: hicrî ay yazılışları (رمضان، شوال،
#  ذی القعده، ذی الحجه). sorularlaislamiyet «Rûmî Takvim»: hicrî yıl güneş yılından ~11 gün kısa, 33 yılda bir yıl fark.
#  unsa.ba (POF): «selh» ayın son günü. F. Sevinç (ESTAD 6/2): gurre-nâme, kamerî ayların ilk günleri. Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-39",
giris=dict(baslik="Rakamlar ve Takvim",cumleler=C("""
عثمانلیجه‌ده رقملر شویله یازیلیر: ١ ٢ ٣ ٤ ٥.|Osmanlıcada rakamlar şöyle yazılır: 1 2 3 4 5.
یازی صاغدن صوله كیدر، امّا رقملر صولدن صاغه اوقونور.|Yazı sağdan sola gider, ammâ rakamlar soldan sağa okunur.|Yazı sağdan sola gider ama rakamlar soldan sağa okunur.
اسكی كتابلرده اوچ تقویم واردر: هجری، رومی، میلادی.|Eski kitaplarda üç takvim vardır: hicrî, rûmî, mîlâdî.
هجری آیلر محرمله، رومی آیلر مارتله باشلار.|Hicrî aylar Muharremle, rûmî aylar Martla başlar.
رومی سنه‌یه ٥٨٤ اكلنیرسه میلادی سنه بولونور.|Rûmî seneye 584 eklenirse mîlâdî sene bulunur.
علی اسكی بر كتابڭ صوڭنده بر تاریخ بولدی.|Ali eski bir kitabın sonunda bir târih buldu.|Ali eski bir kitabın sonunda bir tarih buldu.""")),
gramer=dict(baslik="Rakamlar, Hicrî ve Rûmî Tarih",
aciklama="<p><b>Rakamlar:</b> <span class='fa'>٠ ١ ٢ ٣ ٤ ٥ ٦ ٧ ٨ ٩</span> (0–9). Yazı sağdan sola gitse de <b>sayılar soldan sağa</b> okunur: <span class='fa'>١٣١٦</span> = 1316.</p><p><b>Hicrî takvim</b> aya göredir; yılı güneş yılından yaklaşık 11 gün kısadır, bu yüzden 33 yılda bir yıl fark eder. Aylar: <span class='fa'>محرم</span> Muharrem, <span class='fa'>صفر</span> Safer, <span class='fa'>ربیع‌الاول</span> Rebîülevvel, <span class='fa'>ربیع‌الآخر</span> Rebîülâhir, <span class='fa'>جمادی‌الاولی</span> Cemâziyelevvel, <span class='fa'>جمادی‌الآخره</span> Cemâziyelâhir, <span class='fa'>رجب</span> Receb, <span class='fa'>شعبان</span> Şa'bân, <span class='fa'>رمضان</span> Ramazân, <span class='fa'>شوال</span> Şevvâl, <span class='fa'>ذی‌القعده</span> Zilka'de, <span class='fa'>ذی‌الحجه</span> Zilhicce.</p><p><b>Rûmî (malî) takvim</b> güneşe göredir ve <b>Mart</b>la başlar: <span class='fa'>مارت</span>، <span class='fa'>نیسان</span>، <span class='fa'>مایس</span>، <span class='fa'>حزیران</span>، <span class='fa'>تموز</span>، <span class='fa'>اغستوس</span>، <span class='fa'>ایلول</span>، <span class='fa'>تشرین اول</span>، <span class='fa'>تشرین ثانی</span>، <span class='fa'>كانون اول</span>، <span class='fa'>كانون ثانی</span>، <span class='fa'>شباط</span>. Rûmî yıla <b>584</b> eklenince milâdî yıl çıkar; 1900'lerde güne de 13 eklenir.</p><p><b>Tarih yazılışı:</b> <span class='fa'>فی ٢٥ تشرین اول ١٣١٦</span> «fî 25 Teşrîn-i evvel 1316». Ayın ilk günü <span class='fa'>غره</span> gurre, son günü <span class='fa'>سلخ</span> selh; ilk on gün evâil, ortası evâsıt, son on gün evâhir.</p>",
tablolar=[dict(baslik="Rakamlar",satirlar=[["٠","١","٢","٣","٤","٥","٦","٧","٨","٩"],["0","1","2","3","4","5","6","7","8","9"]]),
 dict(baslik="Rûmî aylar",satirlar=[["Rûmî","Okunuş","Bugün"],["مارت","Mart","Mart"],["نیسان","Nîsân","Nisan"],["مایس","Mayıs","Mayıs"],["حزیران","Haziran","Haziran"],["تموز","Temmuz","Temmuz"],["ایلول","Eylül","Eylül"],["تشرین اول","Teşrîn-i evvel","Ekim"],["كانون ثانی","Kânûn-ı sânî","Ocak"],["شباط","Şubat","Şubat"]])],
kartBaslik="Yeni bilgiler (dokun, dinle)",
kartlar=[["١٣١٦","soldan sağa","1316"],["هجری","aya göre","hicrî"],["رومی","Mart'la başlar","rûmî"],["+٥٨٤","rûmî → milâdî","584"],["غره","ayın ilk günü","gurre"],["سلخ","ayın son günü","selh"]],
notlar=["<b>Hicrî mi, rûmî mi?</b> Ay adına bak: Muharrem, Receb, Ramazân gibi adlar hicrî; Mart, Nîsân, Teşrîn gibi adlar rûmîdir. Belgelerde çoğu zaman ikisi birlikte yazılır.","<b>Hicrîden milâdîye:</b> Kesin hesap için Türk Tarih Kurumu'nun tarih çevirme kılavuzu kullanılır; ay yılı kısa olduğu için basit toplama yetmez."],
ornekler=C("""
١٣١٦|1316|
رقم|rakam|
سنه|sene|
هجری|hicrî|
رومی|rûmî|
میلادی|mîlâdî|
غره|gurre|
رمضان|Ramazân|
مارت|Mart|
تشرین|Teşrîn|""")),
bosluk=bosluk("""
رومی سنه‌یه ___ اكلنیر.|٥٨٤|٦٢٢|٣٣|Rûmî seneye 584 eklenir.
رومی تقویم ___ آییله باشلار.|مارت|محرم|كانون|Rûmî takvim Mart ayıyla başlar.
هجری تقویم ___ آییله باشلار.|محرم|مارت|شباط|Hicrî takvim Muharrem ayıyla başlar.
آیڭ ایلك كونی ___ در.|غره|سلخ|اواسط|Ayın ilk günü gurredir.
اوروج آیی ___ در.|رمضان|شوال|صفر|Oruç ayı Ramazândır.
رمضاندن صوكره‌كی آی ___ در.|شوال|شعبان|رجب|Ramazândan sonraki ay Şevvâldir.
رمضاندن اولكی آی ___ در.|شعبان|شوال|صفر|Ramazândan evvelki ay Şa'bândır.
بوكونكی ایلول رومیده ده ___ در.|ایلول|تشرین|تموز|Bugünkü Eylül rûmîde de Eylüldür."""),
secim=secim("""
میلادی|ملادی|Mîlâd: doğum; mîlâdî.|«Mîlâdî» hangisi?
تقویم|تقویمی|Takvim: ay ve günler cetveli.|«Takvîm» hangisi?
رجب|ربج|Hicrî yedinci ay.|«Receb» hangisi?
صفر|سفر|Hicrî ikinci ay ص ile.|«Safer» (ay adı) hangisi?
نیسان|نسیان|Rûmî ikinci ay.|«Nîsân» hangisi?
حزیران|هزیران|Rûmî dördüncü ay ح ile.|«Haziran» hangisi?
تموز|طموز|Rûmî beşinci ay ت ile.|«Temmuz» hangisi?
كانون|قانون|Kânûn ayı ك ile.|«Kânûn» (ay adı) hangisi?"""),
diyaloglar=[dict(baslik="Kitabın Tarihi",durum="Ali eski bir kitabın son sayfasında bir tarih buluyor; Ahmed Efendi yardım ediyor.",kisiler={"Ali":1,"Ahmed Efendi":4},satirlar=D("""
Ali|بابا، بو كتابڭ صوڭنده بر تاریخ وار: فی ٢٥ تشرین اول ١٣١٦.|Baba, bu kitabın sonunda bir târih var: fî 25 Teşrîn-i evvel 1316.|Baba, bu kitabın sonunda bir tarih var: 25 Teşrîn-i evvel 1316.
Ahmed Efendi|تشرین رومی بر آیدر. اویله ایسه سنه رومیدر.|Teşrîn rûmî bir aydır. Öyle ise sene rûmîdir.
Ali|میلادی‌یه ناصل چویریرز؟|Mîlâdîye nasıl çeviririz?
Ahmed Efendi|١٣١٦یه ٥٨٤ اكله.|1316'ya 584 ekle.
Ali|بیڭ طقوز یوز! یعنی ١٩٠٠.|Bin dokuz yüz! Yani 1900.
Ahmed Efendi|اوت. كونه ده ١٣ اكله.|Evet. Güne de 13 ekle.
Ali|٢٥ و ١٣، ٣٨ ایدر. آی ٣١ كوندر...|25 ve 13, 38 eder. Ay 31 gündür...
Ahmed Efendi|اویله ایسه بر صوكره‌كی آیڭ ٧سی.|Öyle ise bir sonraki ayın 7'si.|Öyleyse bir sonraki ayın 7'si.
Ali|٧ تشرین ثانی، یعنی ٧ قاسم ١٩٠٠!|7 Teşrîn-i sânî, yani 7 Kasım 1900!
Ahmed Efendi|آفرین. یا شو مكتوبده‌كی تاریخ؟|Aferin. Ya şu mektûbdaki târih?
Ali|غره رمضان ١٣٢٠. بو هجری، چونكه رمضان وار.|Gurre Ramazân 1320. Bu hicrî, çünkü Ramazân var.|Ramazanın ilk günü 1320. Bu hicrî, çünkü Ramazan var.
Ahmed Efendi|طوغرو. غره آیڭ ایلك كونیدر.|Doğru. Gurre ayın ilk günüdür."""))],
esle=esle("""
هجری|آیه كوره تقویم
رومی|مارتله باشلایان تقویم
غره|آیڭ ایلك كونی
سلخ|آیڭ صوڭ كونی
٥٨٤|رومیدن میلادی‌یه فرق
رمضان|اوروج آیی"""),
okuma=dict(baslik="تقویملر",baslikTr="Takvimler",paragraflar=P("""
عثمانلیجه‌ده رقملر ٠ ١ ٢ ٣ ٤ ٥ ٦ ٧ ٨ ٩ شكلنده‌در. یازی صاغدن صوله كیتسه ده رقملر صولدن صاغه اوقونور: ١٣١٦.|Osmanlıcada rakamlar 0 1 2 3 4 5 6 7 8 9 şeklindedir. Yazı sağdan sola gitse de rakamlar soldan sağa okunur: 1316.
هجری تقویم آیه كوره‌در. سنه‌سی كونش سنه‌سندن اون بر كون قیصه‌در. آیلری محرمله باشلار، رمضان و شوال ایله دوام ایدر.|Hicrî takvim aya göredir. Senesi güneş senesinden on bir gün kısadır. Ayları Muharremle başlar, Ramazân ve Şevvâl ile devâm eder.
رومی تقویم كونشه كوره‌در و مارتله باشلار: مارت، نیسان، مایس، حزیران، تموز. رومی سنه‌یه ٥٨٤ اكلنیرسه میلادی سنه بولونور.|Rûmî takvim güneşe göredir ve Martla başlar: Mart, Nîsân, Mayıs, Haziran, Temmuz. Rûmî seneye 584 eklenirse mîlâdî sene bulunur."""),
sorular=Q("""
رقملر ناصل اوقونور؟|Rakamlar nasıl okunur?|صولدن صاغه|صاغدن صوله|یوقاریدن آشاغی
هجری تقویم نه‌یه كوره‌در؟|Hicrî takvim neye göredir?|آیه|كونشه|ییلدیزه
هجری آیلر هانكی آیله باشلار؟|Hicrî aylar hangi ayla başlar?|محرم|مارت|رمضان
رومی تقویم هانكی آیله باشلار؟|Rûmî takvim hangi ayla başlar?|مارت|محرم|كانون
رومی سنه‌یه قاچ اكلنیر؟|Rûmî seneye kaç eklenir?|٥٨٤|٦٢٢|١٣""")),
kur=kur("""
Rakamlar soldan sağa okunur.|رقملر صولدن صاغه اوقونور.|صاغدن یازیلیر
Rûmî takvim Martla başlar.|رومی تقویم مارتله باشلار.|هجری محرمله
Gurre ayın ilk günüdür.|غره آیڭ ایلك كونیدر.|سلخ صوڭ
Bu sene hicrîdir.|بو سنه هجریدر.|رومیدر میلادیدر"""),
kelimeler=kelime("""
رقم|rakam|rakam|isim|Arapça|صایی ایشارتی|sayı işareti|رقملری اوقو.|Rakamları oku.||رقم رقملر رقملری
سنه|sene|yıl|isim|Arapça|ییل|yıl|بو سنه.|Bu sene.|Bu yıl.|سنه سنه‌یه سنه‌سی
هجری|hicrî|hicretten başlayan|sıfat|Arapça|هجرتدن باشلایان|hicretten başlayan|هجری تقویم.|Hicrî takvim.||هجری هجریدر
رومی|rûmî|Rûmî (malî takvim)|sıfat|Arapça|مارتله باشلایان|Martla başlayan|رومی بر آی.|Rûmî bir ay.||رومی رومیدر رومیده
میلادی|mîlâdî|milâttan başlayan|sıfat|Arapça|عیسی علیه السلامڭ دوغومندن|Îsâ aleyhisselâmın doğumundan|میلادی ١٩٠٠.|Mîlâdî 1900.||میلادی میلادی‌یه
تقویم|takvîm|takvim|isim|Arapça|آی و كون جدولی|ay ve gün cetveli|اسكی بر تقویم.|Eski bir takvîm.|Eski bir takvim.|تقویم تقویمی
غره|gurre|ayın ilk günü|isim|Arapça|آیڭ ایلك كونی|ayın ilk günü|غره رمضان.|Gurre Ramazân.|Ramazanın ilk günü.|غره
صفر|Safer|hicrî ikinci ay|isim|Arapça|محرمدن صوكره‌كی آی|Muharremden sonraki ay|صفر آیی.|Safer ayı.||صفر
رمضان|Ramazân|Ramazan|isim|Arapça|اوروج آیی|oruç ayı|رمضان كلدی.|Ramazân geldi.||رمضان
شوال|Şevvâl|hicrî onuncu ay|isim|Arapça|رمضاندن صوكره‌كی آی|Ramazândan sonraki ay|شوالده بایرام.|Şevvâlde bayram.||شوال شوالده
شعبان|Şa'bân|hicrî sekizinci ay|isim|Arapça|رمضاندن اولكی آی|Ramazândan evvelki ay|شعبان آیی.|Şa'bân ayı.||شعبان
رجب|Receb|hicrî yedinci ay|isim|Arapça|اوچ آیلرڭ ایلكی|üç ayların ilki|رجب آیی.|Receb ayı.||رجب
مارت|Mart|Mart|isim|Latince|رومی سنه‌نڭ ایلك آیی|rûmî senenin ilk ayı|مارتده باهار.|Martta bahar.||مارت مارتله
نیسان|Nîsân|Nisan|isim|Süryanice|رومی ایكنجی آی|rûmî ikinci ay|نیسان یاغموری.|Nîsân yağmuru.|Nisan yağmuru.|نیسان
مایس|Mayıs|Mayıs|isim|Latince|رومی اوچنجی آی|rûmî üçüncü ay|مایسده چیچكلر.|Mayısta çiçekler.||مایس مایسده
حزیران|Haziran|Haziran|isim|Süryanice|رومی دردنجی آی|rûmî dördüncü ay|حزیرانده مكتب بیتر.|Haziranda mektep biter.|Haziranda okul biter.|حزیران حزیرانده
تموز|Temmuz|Temmuz|isim|Süryanice|رومی بشنجی آی|rûmî beşinci ay|تموز صیجاغی.|Temmuz sıcağı.||تموز
ایلول|Eylül|Eylül|isim|Süryanice|رومی یدنجی آی|rûmî yedinci ay|ایلولده مكتب آچیلیر.|Eylülde mektep açılır.|Eylülde okul açılır.|ایلول ایلولده
تشرین|Teşrîn|Teşrin (Ekim, Kasım)|isim|Süryanice|ایكی رومی آیڭ آدی|iki rûmî ayın adı|تشرین اول.|Teşrîn-i evvel.|Ekim.|تشرین
كانون|Kânûn|Kânun (Aralık, Ocak)|isim|Süryanice|ایكی قیش آیڭ آدی|iki kış ayının adı|كانون ثانی.|Kânûn-ı sânî.|Ocak.|كانون"""),
hikaye=dict(baslik="كتابڭ تاریخی",baslikTr="Kitabın Tarihi",paragraflar=P("""
بر مارت كونی علی اسكی بر كتابڭ صوڭ صحیفه‌سنده رقملر كوردی: فی ٢٥ تشرین اول ١٣١٦. «بابا، بو رقملری ناصل اوقورم؟» دیدی.|Bir Mart günü Ali eski bir kitabın son sahîfesinde rakamlar gördü: fî 25 Teşrîn-i evvel 1316. «Baba, bu rakamları nasıl okurum?» dedi.|Bir Mart günü Ali eski bir kitabın son sayfasında rakamlar gördü: 25 Teşrîn-i evvel 1316. «Baba, bu rakamları nasıl okurum?» dedi.
احمد افندی: «یازی صاغدن صوله كیدر، امّا رقملر صولدن صاغه اوقونور: ١٣١٦. تشرین رومی بر آیدر؛ اویله ایسه بو سنه رومیدر» دیدی.|Ahmed Efendi: «Yazı sağdan sola gider, ammâ rakamlar soldan sağa okunur: 1316. Teşrîn rûmî bir aydır; öyle ise bu sene rûmîdir» dedi.|Ahmed Efendi: «Yazı sağdan sola gider ama rakamlar soldan sağa okunur: 1316. Teşrin rûmî bir aydır; öyleyse bu yıl rûmîdir» dedi.
«رومی تقویم مارتله باشلار: مارت، نیسان، مایس، حزیران، تموز، اغستوس، ایلول، تشرین، كانون، شباط. رومی سنه‌یه ٥٨٤ اكلرسڭ میلادی‌یی بولورسڭ.»|«Rûmî takvim Martla başlar: Mart, Nîsân, Mayıs, Haziran, Temmuz, Ağustos, Eylül, Teşrîn, Kânûn, Şubat. Rûmî seneye 584 eklersen mîlâdîyi bulursun.»
علی حساب ایتدی: ١٣١٦ و ٥٨٤، ١٩٠٠. «بو كتاب ١٩٠٠ ده بیتمش!» دیدی.|Ali hesâb etti: 1316 ve 584, 1900. «Bu kitap 1900 de bitmiş!» dedi.|Ali hesap etti: 1316 ve 584, 1900. «Bu kitap 1900'de bitmiş!» dedi.
صوكره دده‌نڭ اسكی بر مكتوبنی بولدی: «غره رمضان ١٣٢٠». احمد افندی: «بو هجریدر؛ رمضان هجری بر آیدر. غره آیڭ ایلك كونی دیمكدر» دیدی.|Sonra Dedenin eski bir mektûbunu buldu: «Gurre Ramazân 1320». Ahmed Efendi: «Bu hicrîdir; Ramazân hicrî bir aydır. Gurre ayın ilk günü demektir» dedi.|Sonra Dede'nin eski bir mektubunu buldu: «Gurre Ramazân 1320». Ahmed Efendi: «Bu hicrîdir; Ramazan hicrî bir aydır. Gurre ayın ilk günü demektir» dedi.
«هجری آیلر محرم، صفر ایله باشلار؛ رجب، شعبان، رمضان، شوال... هجری سنه آیه كوره‌در، اونڭ ایچون هر سنه اون بر كون كری كلیر.»|«Hicrî aylar Muharrem, Safer ile başlar; Receb, Şa'bân, Ramazân, Şevvâl... Hicrî sene aya göredir, onun için her sene on bir gün geri gelir.»|«Hicrî aylar Muharrem, Safer ile başlar; Receb, Şaban, Ramazan, Şevval... Hicrî yıl aya göredir, onun için her yıl on bir gün geri gelir.»
علی دیوارده‌كی تقویمه باقدی: اوزرنده هم هجری، هم رومی، هم میلادی تاریخ واردی. «آرتق اوچنی ده اوقویابیلیرم!» دیدی.|Ali duvardaki takvîme baktı: üzerinde hem hicrî, hem rûmî, hem mîlâdî târih vardı. «Artık üçünü de okuyabilirim!» dedi.|Ali duvardaki takvime baktı: üzerinde hem hicrî, hem rûmî, hem milâdî tarih vardı. «Artık üçünü de okuyabilirim!» dedi."""),
sorular=Q("""
علی رقملری نره‌ده كوردی؟|Ali rakamları nerede gördü?|كتابڭ صوڭ صحیفه‌سنده|دیوارده|غزته‌ده
رقملر ناصل اوقونور؟|Rakamlar nasıl okunur?|صولدن صاغه|صاغدن صوله|ایكی كره
تشرین هانكی تقویمڭ آییدر؟|Teşrîn hangi takvimin ayıdır?|رومی|هجری|فارسی
١٣١٦ رومی میلادی قاچدر؟|1316 rûmî mîlâdî kaçtır?|١٩٠٠|١٨٨٨|١٩٢٠
دده‌نڭ مكتوبنده هانكی آی وار؟|Dedenin mektûbunda hangi ay var?|رمضان|تموز|مارت
غره نه دیمكدر؟|Gurre ne demektir?|آیڭ ایلك كونی|آیڭ صوڭ كونی|سنه‌نڭ صوڭی
دیوارده‌كی تقویمده قاچ تاریخ واردی؟|Duvardaki takvimde kaç târih vardı?|اوچ|بر|ایكی"""),
ozet=dict(tr="Ali eski bir kitapta rûmî, Dede'nin mektubunda hicrî tarih buldu; babası rakamları, hicrî ve rûmî ayları ve 584 farkını öğretti.",parca="علی رومی و هجری تاریخلری اوقودی.".split(),sahte=["میلادی","یازدی"])))
yaz(U)
