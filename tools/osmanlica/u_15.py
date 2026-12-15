# Ünite 15 (Bölüm II, 6) — İsimden Yapım Ekleri. Kaide kaynağı: İÜ AUZEF «Osmanlı Türkçesi» ders kitabı
# (kevserhavuzu.com/documents/1-osmanli-turkcesi-185.pdf: -lık/-lik قالینلق، باشلق, kalın kelimede lam-kaf, ince kelimede lam-kef;
# -lı/-li قونیه لی، طاتلی، كیرلی; -cı/-ci آریجی، دكیزجی، كتابجی; -sız/-siz قلبسز، كدرسز، صوكسز).
# Sağır kef Bölüm II usulüyle ڭ (صوڭسز). He ile biten kelimede ek ayrı (10. ünite kaidesi). Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-15",
giris=dict(baslik="Mahallenin Esnafı",cumleler=C("""
اكمكجی صیجاق اكمك صاتیور.|Ekmekçi sıcak ekmek satıyor.
سودجی هر صباح سود كتیریر.|Sütçü her sabah süt getirir.
بابامڭ دكانی بر كتابجی دكانیدر.|Babamın dükkânı bir kitapçı dükkânıdır.
علی پاره‌سز چیقمش.|Ali parasız çıkmış.
دمیرجینڭ كوزلكی وار.|Demircinin gözlüğü var.""")),
gramer=dict(baslik="İsimden Yapım Ekleri: -lı, -lık, -cı, -sız",
aciklama="<p>Bu ekler isimden yeni kelime yapar. Hepsinin yazılışı <b>kalıplaşmıştır</b>; araya giren ünlüler yazılmaz.</p><p><b>Kaide 1 — -lı, -li (sahiplik):</b> <span class='fa'>ـلی</span>: <span class='fa'>طاتلی</span> «tatlı», <span class='fa'>كیرلی</span> «kirli», <span class='fa'>عقللی</span> «akıllı». He ile biten kelimede ek ayrı durur: <span class='fa'>قونیه‌لی</span> «Konyalı».</p><p><b>Kaide 2 — -lık, -lik:</b> Kalın kelimede <b>kaf</b> ile <span class='fa'>ـلق</span>: <span class='fa'>طوزلق</span> «tuzluk», <span class='fa'>قالینلق</span> «kalınlık», <span class='fa'>باشلق</span> «başlık». İnce kelimede <b>kef</b> ile <span class='fa'>ـلك</span>: <span class='fa'>كوزلك</span> «gözlük».</p><p><b>Kaide 3 — -cı, -ci, -çı, -çi (meslek):</b> Her zaman <span class='fa'>ـجی</span>; «çı, çi» okunsa da cim yazılır: <span class='fa'>اكمكجی</span> «ekmekçi», <span class='fa'>سودجی</span> «sütçü», <span class='fa'>كتابجی</span> «kitapçı», <span class='fa'>آریجی</span> «arıcı».</p><p><b>Kaide 4 — -sız, -siz, -suz, -süz (yokluk):</b> Her zaman <span class='fa'>ـسز</span>: <span class='fa'>پاره‌سز</span> «parasız», <span class='fa'>قلبسز</span> «kalpsiz», <span class='fa'>صوڭسز</span> «sonsuz».</p>",
tablolar=[dict(baslik="Dört ek, yazılışlarıyla",satirlar=[["Ek","Yazılış","Okunuşu"],["-lı, -li","طاتلی","tatlı"],["-lı, he'den sonra","قونیه‌لی","Konyalı"],["-lık (kalın)","طوزلق","tuzluk"],["-lik (ince)","كوزلك","gözlük"],["-cı, -ci","اكمكجی","ekmekçi"],["-çı, -çi","سودجی","sütçü"],["-sız, -siz","پاره‌سز","parasız"],["-suz, -süz","صوڭسز","sonsuz"]]),
 dict(baslik="Mahallenin esnafı",satirlar=[["Kök","Esnaf","Okunuşu"],["اكمك","اكمكجی","ekmekçi"],["سود","سودجی","sütçü"],["بالق","بالقجی","balıkçı"],["دمیر","دمیرجی","demirci"],["قاپی","قاپیجی","kapıcı"],["كتاب","كتابجی","kitapçı"]])],
kartBaslik="Dört yapım eki (dokun, dinle)",
kartlar=[["ـلی","-lı, -li: sahiplik","tatlı"],["ـلق","-lık: kalın kelimede","tuzluk"],["ـلك","-lik: ince kelimede","gözlük"],["ـجی","-cı, -çı: meslek","ekmekçi"],["ـسز","-sız: yokluk","parasız"]],
notlar=["<b>Cim hep cim:</b> Eşitlik ekinde (ـجه) olduğu gibi, meslek ekinde de «çı» okunduğu hâlde <span class='fa'>چ</span> yazılmaz: <span class='fa'>سودجی</span>.","<b>Kaf mı, kef mi?</b> -lık ekinde kelimenin kalın ya da ince oluşuna bak: <span class='fa'>طوزلق</span> ama <span class='fa'>كوزلك</span>.","<b>Ekler üst üste:</b> <span class='fa'>كوزلكجی</span> «gözlükçü», <span class='fa'>ایشسزلك</span> «işsizlik»."],
ornekler=C("""
طاتلی|tatlı|
كیرلی|kirli|
طوزلق|tuzluk|
كوزلك|gözlük|
اكمكجی|ekmekçi|
سودجی|sütçü|
پاره‌سز|parasız|
قالینلق|kalınlık|
اكمكجی صیجاق اكمك صاتیور.|Ekmekçi sıcak ekmek satıyor.
علی پاره‌سز چیقمش.|Ali parasız çıkmış.""")),
bosluk=bosluk("""
___ صیجاق اكمك صاتیور.|اكمكجی|اكمكچی|اكمكلی|Ekmekçi sıcak ekmek satıyor.
___ هر صباح سود كتیریر.|سودجی|سودچی|سودلی|Sütçü her sabah süt getirir.
علی ___ چیقمش.|پاره‌سز|پاره‌سیز|پاره‌لق|Ali parasız çıkmış.
دمیرجینڭ ___ وار.|كوزلكی|كوزلقی|كوزجی|Demircinin gözlüğü var.
سفره‌ده بر ___ واردی.|طوزلق|طوزلك|طوزجی|Sofrada bir tuzluk vardı.
بو كوملك ___، ییقامالی.|كیرلی|كیرلك|كیرجی|Bu gömlek kirli, yıkamalı.
باقلاوا چوق ___.|طاتلی|طاتلیق|طاتلیجی|Baklava çok tatlı.
بالقجی ___ بالق صاتار.|تازه|تازه‌لق|تازه‌جی|Balıkçı taze balık satar."""),
secim=secim("""
اكمكجی|اكمكچی|Meslek eki «çi» okunsa da cim ile yazılır.|«Ekmekçi» hangisi?
طوزلق|طوزلك|Kalın kelimede -lık eki kaf ile yazılır.|«Tuzluk» hangisi?
كوزلك|كوزلق|İnce kelimede -lik eki kef ile yazılır.|«Gözlük» hangisi?
پاره‌سز|پاره‌سیز|-sız ekinde ünlü yazılmaz: ـسز.|«Parasız» hangisi?
طاتلی|طاتیلی|-lı eki ـلی yazılır; araya ünlü girmez.|«Tatlı» hangisi?
قونیه‌لی|قونیه‌یلی|He ile biten kelimeye ek ayrı ve doğrudan gelir.|«Konyalı» hangisi?
صوڭسز|صوڭسیز|-suz eki de ـسز yazılır.|«Sonsuz» hangisi?
قالینلق|قالینلك|«Kalın» kalın kelimedir; -lık kaf ile yazılır.|«Kalınlık» hangisi?"""),
diyaloglar=[dict(baslik="Ekmekçide",durum="İstanbul'a dönüldü. Fatma Hanım Ali'yi mahalledeki ekmekçiye gönderiyor.",kisiler={"Fatma Hanım":2,"Ali":1,"Ekmekçi":5},satirlar=D("""
Fatma Hanım|علی، اكمكجییه كیت، ایكی اكمك آل.|Ali, ekmekçiye git, iki ekmek al.
Ali|پاره ویردڭ می آنا؟|Para verdin mi ana?
Fatma Hanım|اوت، آل. پاره‌سز چیقمه!|Evet, al. Parasız çıkma!
Ekmekçi|خوش كلدڭ علی! نه ایستیورسڭ؟|Hoş geldin Ali! Ne istiyorsun?
Ali|ایكی اكمك لطفاً. صیجاق می؟|İki ekmek lütfen. Sıcak mı?
Ekmekçi|اوت، فریندن یڭی چیقدی.|Evet, fırından yeni çıktı.
Ali|بو باقلاوا ده طاتلی كورونیور.|Bu baklava da tatlı görünüyor.
Ekmekçi|باقلاوا بنده یوق، طاتلیجیده وار.|Baklava bende yok, tatlıcıda var.
Ali|نه قدر اودیه‌یم؟|Ne kadar ödeyeyim?
Ekmekçi|ایكی اكمك، اون پاره.|İki ekmek, on para.
Ali|بویورڭ. صاغ اولڭ!|Buyurun. Sağ olun!
Ekmekçi|عقللی چوجوق! باباڭه سلام سویله.|Akıllı çocuk! Babana selam söyle."""))],
esle=esle("""
اكمكجی نه صاتار؟|اكمك.
سودجی نه كتیریر؟|سود.
بالقجی نه صاتار؟|بالق.
دمیرجی نه ایله ایشلر؟|دمیر ایله.
پاره‌سی اولمایان كیمسه ناصلدر؟|پاره‌سز.
طوز نره‌یه قونور؟|طوزلغه."""),
okuma=dict(baslik="یاپیم اكلری",baslikTr="Yapım Ekleri",paragraflar=P("""
«ـلی» اكی بر شیئڭ اولدیغنی بیلدیریر: طاتلی، كیرلی، عقللی. «ـسز» اكی ایسه اولمادیغنی بیلدیریر: پاره‌سز، صوڭسز.|«-lı» eki bir şeyin olduğunu bildirir: tatlı, kirli, akıllı. «-sız» eki ise olmadığını bildirir: parasız, sonsuz.
«ـجی» اكی مسلك بیلدیریر: اكمكجی، سودجی، كتابجی. «چی» اوقونسه ده هپ جیم ایله یازیلیر.|«-cı» eki meslek bildirir: ekmekçi, sütçü, kitapçı. «Çi» okunsa da hep cim ile yazılır.
«ـلق» اكی قالین كلمه‌لرده قاف ایله، اینجه كلمه‌لرده كاف ایله یازیلیر: طوزلق، كوزلك.|«-lık» eki kalın kelimelerde kaf ile, ince kelimelerde kef ile yazılır: tuzluk, gözlük."""),
sorular=Q("""
«ـلی» اكی نه بیلدیریر؟|«-lı» eki ne bildirir?|بر شیئڭ اولدیغنی|بر شیئڭ اولمادیغنی|مسلك
«پاره‌سز» ده هانكی اك وار؟|«Parasız»da hangi ek var?|«ـسز»|«ـلی»|«ـجی»
«سودجی» ده «چی» ناصل یازیلیر؟|«Sütçü»de «çi» nasıl yazılır?|جیم ایله|چیم ایله|شین ایله
«كوزلك» ده اك نه ایله یازیلمش؟|«Gözlük»te ek ne ile yazılmış?|كاف ایله|قاف ایله|غین ایله
«طوزلق» قالین می، اینجه می؟|«Tuzluk» kalın mı, ince mi?|قالین|اینجه|ایكیسی ده""")),
kur=kur("""
Ekmekçi sıcak ekmek satıyor.|اكمكجی صیجاق اكمك صاتیور.|سودجی صوغوق
Sütçü her sabah süt getirir.|سودجی هر صباح سود كتیریر.|آقشام اكمكجی
Ali parasız çıkmış.|علی پاره‌سز چیقمش.|پاره‌لی كیرمش
Demircinin gözlüğü var.|دمیرجینڭ كوزلكی وار.|كوزلقی یوق"""),
kelimeler=kelime("""
اصناف|esnaf|esnaf|isim|Arapça|چارشوده دكانی اولان ایشجیلر|çarşıda dükkânı olan işçiler|محله‌نڭ اصنافی ایرتندن ایشه باشلار.|Mahallenin esnafı erkenden işe başlar.||اصناف اصنافی
محله|mahalle|mahalle|isim|Arapça|شهرڭ بر پارچه‌سی|şehrin bir parçası|بزم محله‌ده هر كس بربرینی طانیر.|Bizim mahallede herkes birbirini tanır.||محله محله‌نڭ محله‌ده
دكان|dükkân|dükkân|isim|Arapça|بر شی صاتیلان یر|bir şey satılan yer|بابامڭ دكانی بر كتابجی دكانیدر.|Babamın dükkânı bir kitapçı dükkânıdır.||دكان دكانی دكانیدر دكاننده
اكمكجی|ekmekçi|fırıncı|isim|Türkçe|اكمك یاپوب صاتان|ekmek yapıp satan|اكمكجی صیجاق اكمك صاتیور.|Ekmekçi sıcak ekmek satıyor.||اكمكجی اكمكجییه
بالقجی|balıkçı|balıkçı|isim|Türkçe|بالق طوتان یا صاتان|balık tutan ya satan|بالقجی تازه بالق صاتار.|Balıkçı taze balık satar.||بالقجی
دمیرجی|demirci|demirci|isim|Türkçe|دمیری قیزدیروب ایشله‌ین|demiri kızdırıp işleyen|دمیرجینڭ كوزلكی وار.|Demircinin gözlüğü var.||دمیرجی دمیرجینڭ
سودجی|sütçü|sütçü|isim|Türkçe|سود صاتان|süt satan|سودجی هر صباح سود كتیریر.|Sütçü her sabah süt getirir.||سودجی سودجینڭ سودجییه
قاپیجی|kapıcı|kapıcı|isim|Türkçe|بر یرڭ قاپیسنی بكله‌ین|bir yerin kapısını bekleyen|قاپیجی علییه ال صاللادی.|Kapıcı Ali'ye el salladı.||قاپیجی
ایشجی|işçi|işçi|isim|Türkçe|پاره ایله ایشله‌ین|para ile işleyen|دمیرجینڭ ایكی ایشجیسی وار.|Demircinin iki işçisi var.||ایشجی ایشجیسی
طوزلق|tuzluk|tuzluk|isim|Türkçe|ایچنه طوز قونیلان قاب|içine tuz konulan kap|سفره‌ده بر طوزلق واردی.|Sofrada bir tuzluk vardı.||طوزلق
كوزلك|gözlük|gözlük|isim|Türkçe|ایو كورمك ایچون كوزه طاقیلان جام|iyi görmek için göze takılan cam|دمیرجینڭ كوزلكی وار.|Demircinin gözlüğü var.||كوزلك كوزلكی
یاغلی|yağlı|yağlı|sıfat|Türkçe|ایچنده یاغ اولان|içinde yağ olan|بو چورك چوق یاغلی.|Bu çörek çok yağlı.||یاغلی
كیرلی|kirli|kirli|sıfat|Türkçe|تمیز اولمایان|temiz olmayan|دمیرجینڭ اللری كیرلی ایدی.|Demircinin elleri kirli idi.||كیرلی
تمیز|temiz|temiz|sıfat|Arapça|كیری اولمایان|kiri olmayan|سودجینڭ كوكومی تمیز.|Sütçünün güğümü temiz.||تمیز
عقللی|akıllı|akıllı|sıfat|Arapça|عقلی ایو ایشله‌ین|aklı iyi işleyen|عقللی چوجوق!|Akıllı çocuk!||عقللی
قیمتلی|kıymetli|değerli|sıfat|Arapça|پاهالی و اهمیتلی|pahalı ve ehemmiyetli|بابامڭ كتابلری قیمتلیدر.|Babamın kitapları kıymetlidir.||قیمتلی قیمتلیدر
پاره‌سز|parasız|parasız|sıfat|Farsça|پاره‌سی اولمایان|parası olmayan|علی پاره‌سز چیقمش.|Ali parasız çıkmış.||پاره‌سز
چالیشمق|çalışmak|çalışmak|fiil|Türkçe|بر ایش ایچون اوغراشمق|bir iş için uğraşmak|اصناف صباحدن آقشامه چالیشیر.|Esnaf sabahtan akşama çalışır.||چالیشمق چالیشیر
صورمق|sormak|sormak|fiil|Türkçe|بیلمدیكی بر شیئی آڭلامق ایچون سویله‌مك|bilmediği bir şeyi anlamak için söylemek|علی بر كوزلك صوردی.|Ali bir gözlük sordu.||صورمق صوردی
اودمك|ödemek|ödemek|fiil|Türkçe|بورجنی ویرمك|borcunu vermek|علی اكمكلرڭ پاره‌سنی اودیدی.|Ali ekmeklerin parasını ödedi.||اودمك اودیدی اودیه‌یم"""),
hikaye=dict(baslik="محله‌نڭ اصنافی",baslikTr="Mahallenin Esnafı",paragraflar=P("""
استانبولده صباح اولدی. محله‌نڭ اصنافی ایرتندن ایشه باشلادی. آنا علییی اكمكجییه كوندردی.|İstanbul'da sabah oldu. Mahallenin esnafı erkenden işe başladı. Ana Ali'yi ekmekçiye gönderdi.
علی یولده سودجییه راست كلدی. سودجینڭ كوكومی تمیز، سودی تازه ایدی. «اصناف صباحدن آقشامه چالیشیر» دیدی.|Ali yolda sütçüye rast geldi. Sütçünün güğümü temiz, sütü taze idi. «Esnaf sabahtan akşama çalışır» dedi.
اكمكجی صیجاق اكمكلری قویدی. علی اكمكلرڭ پاره‌سنی اودیدی. اكمكجی: «عقللی چوجوق!» دیه بر یاغلی چورك ده ویردی.|Ekmekçi sıcak ekmekleri koydu. Ali ekmeklerin parasını ödedi. Ekmekçi: «Akıllı çocuk!» diye bir yağlı çörek de verdi.
صوكره دمیرجینڭ دكاننه اوغرادی. دمیرجی ایله ایكی ایشجیسی آتش باشنده ایدی. اللری كیرلی، یوزلری قاپ قره ایدی.|Sonra demircinin dükkânına uğradı. Demirci ile iki işçisi ateş başında idi. Elleri kirli, yüzleri kap kara idi.
دمیرجینڭ كوزلكی قیریلمشدی. علی: «بابامڭ دكاننده اسكی بر كوزلك وار» دیدی. بالقجی ده یاندن كچیوردی: «بو كون بالق چوق!» دیه باغیریوردی.|Demircinin gözlüğü kırılmıştı. Ali: «Babamın dükkânında eski bir gözlük var» dedi. Balıkçı da yandan geçiyordu: «Bu gün balık çok!» diye bağırıyordu.
علی ایوه دونونجه آناسنه هر شیئی آڭلاتدی. آنا كولدی: «او بر كتابجی دكانیدر، كوزلكجی دكل!» دیدی. علی باباسنه كوزلكی صوردی.|Ali eve dönünce anasına her şeyi anlattı. Ana güldü: «O bir kitapçı dükkânıdır, gözlükçü değil!» dedi. Ali babasına gözlüğü sordu.
بابا اسكی كوزلكی بولدی و دمیرجییه كوندردی. دمیرجی چوق سویندی. آقشام قاپیجی بر طوزلق كتیردی: «دمیرجیدن، پاره‌سز! قیمتلی بر هدیه» دیدی.|Baba eski gözlüğü buldu ve demirciye gönderdi. Demirci çok sevindi. Akşam kapıcı bir tuzluk getirdi: «Demirciden, parasız! Kıymetli bir hediye» dedi."""),
sorular=Q("""
آنا علییی نره‌یه كوندردی؟|Ana Ali'yi nereye gönderdi?|اكمكجییه|بالقجییه|مكتبه
سودجینڭ كوكومی ناصل ایدی؟|Sütçünün güğümü nasıl idi?|تمیز|كیرلی|بوش
اكمكجی علییه نه ده ویردی؟|Ekmekçi Ali'ye ne de verdi?|بر یاغلی چورك|بر باقلاوا|بر بالق
دمیرجینڭ نه‌سی قیریلمشدی؟|Demircinin nesi kırılmıştı?|كوزلكی|چكیچی|قاپیسی
بالقجی نه دیه باغیریوردی؟|Balıkçı ne diye bağırıyordu?|«بو كون بالق چوق!»|«سود وار!»|«اكمك صیجاق!»
بابانڭ دكانی نه دكانیدر؟|Babanın dükkânı ne dükkânıdır?|كتابجی دكانی|كوزلكجی دكانی|اكمكجی دكانی
آقشام قاپیجی نه كتیردی؟|Akşam kapıcı ne getirdi?|بر طوزلق|بر كوزلك|بر اكمك"""),
ozet=dict(tr="Ali mahallenin esnafını gezdi; demircinin gözlüğü kırılmıştı, babasının eski gözlüğünü gönderdiler ve demirci bir tuzluk hediye etti.",parca="علی دمیرجییه اسكی بر كوزلك كوندردی.".split(),sahte=["بالقجییه","صاتدی"])))
yaz(U)
