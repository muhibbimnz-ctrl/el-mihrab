# Ünite 47 (Bölüm VI, 1) — Rik'aya Giriş. Kaynaklar: TDV İslâm Ansiklopedisi «Rik'a (Osmanlı)»
# (islamansiklopedisi.org.tr/rika--osmanli: dikey harfler kısalmış; fe, kaf, mim, vav gözleri kapanmış; sin dişleri düz çizgi;
# iki nokta çizgi, üç nokta kıvrık; şın, dad, nun çanağı «~»; harekesiz; XIX. yy gündelik ve resmî yazışma, Bâbıâli;
# Mümtaz Efendi (ö. 1872) kurala bağladı, Mehmed İzzet Efendi (ö. 1903) yeni üslup, Mümtaz Efendi rik'ası unutuldu;
# celî rik'a levha ve gazete başlıklarında) ve Mehmet Kanar, «Paleografyada Rik'a Yazılı Metinlerin Öğretimi Üzerine
# Düşünceler», A Journal of Iranology Studies 16 (2022), doi 10.54614/AJIS.2022.1060122 (elif-lam kısa, noktalar sola kayar).
# Gösterim: Aref Ruqaa yazı tipi (SIL OFL). Yazı tipinde ڭ olmadığı için bu bölümde sağır kef düz ك yazılır (baskılardaki gibi).
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-47",hat="rika",
giris=dict(baslik="Sandıktaki Mektuplar",cumleler=C("""
بو صاندیقده اسكی مكتوبلر وار.|Bu sandıkta eski mektuplar var.
مكتوبلر رقعه خطیله یازیلمش.|Mektuplar rik'a hattıyla yazılmış.
رقعه‌ده حرفلر قیصه و دیكدر.|Rik'ada harfler kısa ve diktir.
سینك دیشلری یوقدر.|Sinin dişleri yoktur.
ایكی نقطه بر چیزكی اولور.|İki nokta bir çizgi olur.""")),
gramer=dict(baslik="Rik'a Nedir, Nesihten Farkı Ne?",
aciklama="<p><b>Rik'a</b> (<span class='fa'>رقعه</span>) Osmanlıların mektup, dilekçe, tezkire ve resmî yazışmada kullandığı el yazısıdır. Şimdiye kadar okuduğun matbaa yazısı <b>nesih</b>tir (<span class='fa nesih'>نسخ</span>). Arşiv belgelerinin, mektupların ve defterlerin çoğu rik'a ile yazılmıştır; onları okumak için rik'ayı tanımak gerekir.</p><p><b>Kısa tarihi:</b> Rik'a XIX. yüzyılda Bâbıâli'deki devlet dairelerinde yaygınlaştı. Mümtaz Efendi (ö. 1872) memurların yazısını kurala bağladı; Mehmed İzzet Efendi (ö. 1903) harfleri daha ölçülü ve açık yazan yeni bir üslup geliştirdi ve zamanla bu üslup yerleşti. Bugün gazete başlıklarında ve dükkân levhalarında gördüğün iri yazı çoğu zaman <i>celî rik'a</i>dır.</p><p><b>Neden farklı görünür?</b> Rik'a <b>hızlı yazmak</b> için harfleri kısaltır:</p><p><b>1. Dikey harfler kısa:</b> elif, lam, kef'in boyu kısalır, dik ve köşeli durur: nesih <span class='fa nesih'>آلتی</span> → rik'a <span class='fa'>آلتی</span>.</p><p><b>2. Gözler kapalı:</b> fe, kaf, mim, vav'ın içi boş göz yerine dolu bir düğüm olur: <span class='fa nesih'>فقط</span> → <span class='fa'>فقط</span>.</p><p><b>3. Sin ve şın dişsiz:</b> üç diş kalkar, düz bir çizgi kalır: <span class='fa nesih'>سس</span> → <span class='fa'>سس</span>.</p><p><b>4. Noktalar:</b> küçülür; <b>iki nokta kısa bir çizgi</b>, <b>üç nokta kıvrık bir şapka</b> olur: <span class='fa nesih'>تپه</span> → <span class='fa'>تپه</span> ve <span class='fa nesih'>پاره</span> → <span class='fa'>پاره</span>. Noktalar çoğu zaman yerinden biraz <b>sola kayar</b>.</p><p><b>5. Çanaklar:</b> şın, dad ve nun'un çanağı «~» biçiminde yayvanlaşır.</p><p><b>6. Harekesiz:</b> rik'a hareke almaz; satıra hafif eğik oturur.</p><p>Bu bölümde Osmanlıca metinler <b>rik'a ile</b> görünür. Sol alttaki <b>«Nesih ile göster»</b> düğmesiyle aynı metni nesih ile karşılaştırabilirsin.</p>",
tablolar=[dict(baslik="Nesih ve rik'a yan yana",satirlar=[["Özellik","Nesih","Rik'a","Okunuşu"],["kısa elif, lam","ن:آلتی","آلتی","altı"],["dişsiz sin","ن:سس","سس","ses"],["dişsiz şın","ن:شیشه","شیشه","şişe"],["kapalı göz: fe, kaf","ن:فقط","فقط","fakat"],["kapalı göz: mim, vav","ن:مكتوب","مكتوب","mektup"],["iki nokta: çizgi","ن:تپه","تپه","tepe"],["üç nokta: şapka","ن:پاره","پاره","para"],["nun çanağı","ن:اون","اون","on"]]),
 dict(baslik="Noktalar rik'ada",satirlar=[["Nokta","Nesih","Rik'a","Okunuşu"],["bir nokta","ن:بابا","بابا","baba"],["iki nokta (te)","ن:تر","تر","ter"],["iki nokta (ye)","ن:یدی","یدی","yedi"],["üç nokta (pe)","ن:پنجره","پنجره","pencere"],["üç nokta (şın)","ن:باش","باش","baş"],["üç nokta (çe)","ن:چوجوق","چوجوق","çocuk"]])],
kartBaslik="Rik'a harfleri (dokun, dinle)",
kartlar=[["س","dişsiz sin","sin"],["ش","şapkalı şın","şın"],["ت","çizgili te","te"],["پ","şapkalı pe","pe"],["ف","kapalı gözlü fe","fe"],["م","kapalı gözlü mim","mim"]],
notlar=["<b>Karşılaştır:</b> Sol alttaki düğme metni nesih ile gösterir. Önce rik'ayı okumaya çalış, takılınca nesihe bak.","<b>Yazı tipi ile el yazısı:</b> Burada rik'a bir yazı tipiyle (Aref Ruqaa) gösteriliyor. Gerçek el yazısında harfler daha da kısalır, bitişmeyen harfler bile birbirine bağlanır; buna <i>rik'a kırması</i> ya da <i>Bâbıâli kırması</i> denir (49. ünite).","<b>Sağır kef:</b> Bu bölümde sağır kef baskılardaki gibi düz <span class='fa'>ك</span> ile yazılıyor: <span class='fa'>سینك</span> «sinin», <span class='fa'>اوكا</span> «ona»."],
ornekler=C("""
سس|ses|
شیشه|şişe|
فقط|fakat|
مكتوب|mektup|
تپه|tepe|
پاره|para|
آلتی|altı|
قوش|kuş|
رقعه‌ده حرفلر قیصه و دیكدر.|Rik'ada harfler kısa ve diktir.
ایكی نقطه بر چیزكی اولور.|İki nokta bir çizgi olur.""")),
bosluk=bosluk("""
بو ___ اسكی مكتوبلر وار.|صاندیقده|سندیقده|صاندیغده|Bu sandıkta eski mektuplar var.
مكتوبلر ___ خطیله یازیلمش.|رقعه|رقه|رقعا|Mektuplar rik'a hattıyla yazılmış.
رقعه‌ده حرفلر ___ و دیكدر.|قیصه|قیسه|كیصه|Rik'ada harfler kısa ve diktir.
سینك ___ یوقدر.|دیشلری|دیشری|دشلری|Sinin dişleri yoktur.
ایكی نقطه بر ___ اولور.|چیزكی|جیزكی|چیزقی|İki nokta bir çizgi olur.
كمال بك اسكی بر ___ ایدی.|مأمور|معمور|مأموور|Kemal Bey eski bir memur idi.
خطاط قامش ___ ایله یازار.|قلم|قالم|غلم|Hattat kamış kalem ile yazar.
مكتوبك آلتنده بر ___ وار.|امضا|امزا|امضه|Mektubun altında bir imza var."""),
secim=secim("""
قیصه|اوزون|Rik'ada elif, lam, kef gibi dikey harflerin boyu kısalmıştır.|Rik'ada dikey harfler nasıldır?
قاپالی|آچیق|Rik'ada fe, kaf, mim ve vav'ın gözleri kapanmıştır.|Rik'ada fe, kaf, mim, vav'ın gözleri nasıldır?
چیزكی|اوچ نقطه|Rik'ada iki nokta kısa bir çizgi olur.|Rik'ada iki nokta neye döner?
دیشسز|دیشلی|Rik'ada sin ile şın'ın dişleri kalkmış, düz çizgi olmuştur.|Rik'ada sin nasıl yazılır?
مكتوب|مصحف|Rik'a mektup ve resmî yazışma yazısıdır; mushaflar nesih ile yazılır.|Rik'a en çok hangisinde kullanılır?
باب عالی|كوی|Rik'a XIX. yüzyılda Bâbıâli'deki devlet dairelerinde yaygınlaştı.|Rik'a nerede yaygınlaştı?
حركه‌سز|حركه‌لی|Rik'a hareke almaz.|Rik'a harekeli mi yazılır?
سرعت|زینت|Rik'ada harfler hızlı yazmak için kısaltılmıştır.|Rik'ada harfler niçin kısaltılmıştır?"""),
diyaloglar=[dict(baslik="Sandığın Başında",durum="Ahmed Efendi dükkânda eski bir sandık açmış. Ali içinden çıkan mektupları okuyamıyor; eski kâtip Kemal Bey yardıma geliyor.",kisiler={"Ali":1,"Ahmed Efendi":3,"Kemal Bey":5},satirlar=D("""
Ali|بابا، بو صاندیقده نه وار؟|Baba, bu sandıkta ne var?
Ahmed Efendi|اسكی مكتوبلر. بیوك دده‌مك مكتوبلری.|Eski mektuplar. Büyük dedemin mektupları.
Ali|بونلری اوقویه‌مییورم! حرفلر باشقه.|Bunları okuyamıyorum! Harfler başka.
Kemal Bey|بو رقعه خطیدر اوغلم. مكتوب یازیسیدر.|Bu rik'a hattıdır oğlum. Mektup yazısıdır.
Ali|نیچون بویله قیصه یازمشلر؟|Niçin böyle kısa yazmışlar?
Kemal Bey|سرعتله یازمق ایچون. مأمورلر هر كون یوزلرجه كاغد یازاردی.|Süratle yazmak için. Memurlar her gün yüzlerce kâğıt yazardı.
Ahmed Efendi|كمال بك ده بر زمانلر بابعالیده مأمور ایدی.|Kemal Bey de bir zamanlar Bâbıâli'de memur idi.
Ali|سین حرفی نره‌ده؟ دیشلری یوق!|Sin harfi nerede? Dişleri yok!
Kemal Bey|رقعه‌ده سین دوز بر چیزكیدر. ایكی نقطه ده چیزكی اولور.|Rik'ada sin düz bir çizgidir. İki nokta da çizgi olur.
Ali|شو مكتوبك آلتنده بر امضا و بر مهر وار.|Şu mektubun altında bir imza ve bir mühür var.
Kemal Bey|اوت. بو بر تذكره‌در، رسمی بر كاغد.|Evet. Bu bir tezkiredir, resmî bir kâğıt.
Ahmed Efendi|علی، كمال بكدن رقعه اوكرن!|Ali, Kemal Bey'den rik'a öğren!"""))],
esle=esle("""
صاندیقده نه وار؟|اسكی مكتوبلر.
بو هانكی خط؟|رقعه خطی.
نیچون قیصه یازمشلر؟|سرعتله یازمق ایچون.
سینك دیشلری نره‌ده؟|رقعه‌ده دیش یوق.
ایكی نقطه نه اولور؟|بر چیزكی.
مكتوبك آلتنده نه وار؟|امضا و مهر."""),
okuma=dict(baslik="رقعه خطی",baslikTr="Rik'a Hattı",paragraflar=P("""
رقعه، مكتوب و رسمی كاغدلرده قوللانیلان بر خطدر. اون طقوزنجی عصرده بابعالیده‌كی دائره‌لرده یایغینلاشدی.|Rik'a, mektup ve resmî kâğıtlarda kullanılan bir hattır. On dokuzuncu asırda Bâbıâli'deki dairelerde yaygınlaştı.
ممتاز افندی بو یازی‌یی قاعده‌یه باغلادی. صوكره محمد عزت افندی یكی بر اسلوب یاپدی؛ بوكون اوقودیغمز رقعه اونك اسلوبیدر.|Mümtaz Efendi bu yazıyı kaideye bağladı. Sonra Mehmed İzzet Efendi yeni bir üslup yaptı; bugün okuduğumuz rik'a onun üslubudur.
رقعه‌ده الف و لام قیصه‌در، فا و میمك كوزلری قاپالیدر. سینك دیشی یوقدر. ایكی نقطه بر چیزكی، اوچ نقطه بر شاپقه اولور.|Rik'ada elif ve lam kısadır, fe ve mimin gözleri kapalıdır. Sinin dişi yoktur. İki nokta bir çizgi, üç nokta bir şapka olur."""),
sorular=Q("""
رقعه نره‌لرده قوللانیلیردی؟|Rik'a nerelerde kullanılırdı?|مكتوب و رسمی كاغدلرده|مصحفلرده|هیچ بر یرده
رقعه هانكی عصرده یایغینلاشدی؟|Rik'a hangi asırda yaygınlaştı?|اون طقوزنجی عصرده|اونجی عصرده|بو عصرده
رقعه‌یی قاعده‌یه كیم باغلادی؟|Rik'ayı kaideye kim bağladı?|ممتاز افندی|كمال بك|احمد افندی
رقعه‌ده سینك دیشی وار می؟|Rik'ada sinin dişi var mı?|یوقدر|واردر|اوچ دیشی وار
اوچ نقطه رقعه‌ده نه اولور؟|Üç nokta rik'ada ne olur?|بر شاپقه|بر چیزكی|بر نقطه""")),
kur=kur("""
Bu sandıkta eski mektuplar var.|بو صاندیقده اسكی مكتوبلر وار.|یكی یوق
Rik'ada harfler kısa ve diktir.|رقعه‌ده حرفلر قیصه و دیكدر.|اوزون
Sinin dişleri yoktur.|سینك دیشلری یوقدر.|واردر
İki nokta bir çizgi olur.|ایكی نقطه بر چیزكی اولور.|اوچ"""),
kelimeler=kelime("""
خط|hat|yazı, hat|isim|Arapça|یازینك شكلی و كوزللكی|yazının şekli ve güzelliği|مكتوبلر رقعه خطیله یازیلمش.|Mektuplar rik'a hattıyla yazılmış.||خط خطیله خطیدر خطله
خطاط|hattat|hattat|isim|Arapça|كوزل یازی یازان اوستا|güzel yazı yazan usta|خطاط قامش قلم ایله یازار.|Hattat kamış kalem ile yazar.||خطاط
رقعه|rik'a|rik'a yazısı|isim|Arapça|مكتوب و رسمی كاغدلرده قوللانیلان خط|mektup ve resmî kâğıtlarda kullanılan hat|بو رقعه خطیدر.|Bu rik'a hattıdır.||رقعه رقعه‌ده
نسخ|nesih|nesih yazısı|isim|Arapça|كتاب و مصحفلرده قوللانیلان خط|kitap ve mushaflarda kullanılan hat|نسخ كتابلرك خطیدر.|Nesih kitapların hattıdır.||نسخ
مركب|mürekkep|mürekkep|isim|Arapça|یازی یازمغه یارایان قره صو|yazı yazmağa yarayan kara su|مركبی بر آز صولمشدی.|Mürekkebi bir az solmuştu.||مركب مركبی
قامش|kamış|kamış|isim|Türkçe|ایچی بوش اینجه نبات؛ اوندن قلم یاپیلیر|içi boş ince nebat; ondan kalem yapılır|كمال بك بر قامش قلم ویردی.|Kemal Bey bir kamış kalem verdi.||قامش
صاندیق|sandık|sandık|isim|Arapça|قاپاقلی بویوك قوطی|kapaklı büyük kutu|بو صاندیقده اسكی مكتوبلر وار.|Bu sandıkta eski mektuplar var.||صاندیق صاندیقده صاندیغك
ظرف|zarf|zarf|isim|Arapça|مكتوب قونولان كاغد|mektup konulan kâğıt|صاندیغك ایچی ظرفلرله طولو ایدی.|Sandığın içi zarflarla dolu idi.||ظرف ظرفی ظرفلرله
امضا|imza|imza|isim|Arapça|بر كیمسه‌نك كندی النده یازدیغی آدی|bir kimsenin kendi elinde yazdığı adı|مكتوبك آلتنده بر امضا وار.|Mektubun altında bir imza var.||امضا
مهر|mühür|mühür|isim|Farsça|كاغده باصیلان آدلی طامغه|kâğıda basılan adlı damga|بر امضا و بر مهر واردی.|Bir imza ve bir mühür vardı.||مهر
تذكره|tezkire|tezkire, resmî yazı|isim|Arapça|بر ایش ایچون یازیلان رسمی كاغد|bir iş için yazılan resmî kâğıt|بو بر تذكره‌در.|Bu bir tezkiredir.||تذكره تذكره‌در
سطر|satır|satır|isim|Arapça|یازینك بر صیره‌سی|yazının bir sırası|بو تذكره اون ایكی سطر.|Bu tezkire on iki satır.||سطر
چیزكی|çizgi|çizgi|isim|Türkçe|قلمله چكیلن اوزون ایز|kalemle çekilen uzun iz|ایكی نقطه بر چیزكی اولور.|İki nokta bir çizgi olur.||چیزكی چیزكیدر
قیصه|kısa|kısa|sıfat|Türkçe|اوزون اولمایان|uzun olmayan|رقعه‌ده حرفلر قیصه‌در.|Rik'ada harfler kısadır.||قیصه قیصه‌در
دیك|dik|dik|sıfat|Türkçe|اكری اولمایان، طوغرو یوقاری|eğri olmayan, doğru yukarı|حرفلر قیصه و دیكدر.|Harfler kısa ve diktir.||دیك دیكدر
قاپالی|kapalı|kapalı|sıfat|Türkçe|آچیق اولمایان|açık olmayan|فانك كوزی قاپالیدر.|Fe'nin gözü kapalıdır.||قاپالی قاپالیدر
دیش|diş|diş|isim|Türkçe|سین كبی حرفلرده‌كی كوچوك اوجلر|sin gibi harflerdeki küçük uçlar|سینك دیشلری یوقدر.|Sinin dişleri yoktur.||دیش دیشلری دیشی
سرعت|sürat|hız|isim|Arapça|تیز اولمق|tez olmak|رقعه‌ده سرعت لازمدر.|Rik'ada sürat lâzımdır.||سرعت سرعتله
مأمور|memur|memur|isim|Arapça|دولت دائره‌سنده چالیشان كیمسه|devlet dairesinde çalışan kimse|كمال بك بابعالیده مأمور ایدی.|Kemal Bey Bâbıâli'de memur idi.||مأمور مأمورلر
استاد|üstat|üstat, usta|isim|Farsça|بر ایشی ایو بیلن كیمسه|bir işi iyi bilen kimse|هر خطاط بر استاددن اوكرنیر.|Her hattat bir üstattan öğrenir.||استاد استاددن"""),
hikaye=dict(baslik="صاندیقده‌كی مكتوبلر",baslikTr="Sandıktaki Mektuplar",paragraflar=P("""
بر یاغمورلی كون احمد افندی دكانده اسكی بر صاندیق آچدی. صاندیغك ایچی ظرفلرله طولو ایدی.|Bir yağmurlu gün Ahmed Efendi dükkânda eski bir sandık açtı. Sandığın içi zarflarla dolu idi.
علی بر ظرفی آچدی، ایچندن بر مكتوب چیقدی. فقط حرفلری طانیه‌مادی. «بو نه بیچیم یازی؟» دیدی.|Ali bir zarfı açtı, içinden bir mektup çıktı. Fakat harfleri tanıyamadı. «Bu ne biçim yazı?» dedi.
او آره‌ده كمال بك ایچری كیردی. مكتوبه باقدی و كولومسه‌دی: «بو رقعه خطیدر. بن بابعالیده مأمور ایكن هر كون بو خطله یازاردم.»|O arada Kemal Bey içeri girdi. Mektuba baktı ve gülümsedi: «Bu rik'a hattıdır. Ben Bâbıâli'de memur iken her gün bu hatla yazardım.»
«نسخ كتابلرك خطیدر، رقعه ایسه مكتوبك. رقعه‌ده سرعت لازمدر. اونك ایچون حرفلر قیصه و دیكدر.»|«Nesih kitapların hattıdır, rik'a ise mektubun. Rik'ada sürat lâzımdır. Onun için harfler kısa ve diktir.»
كمال بك پارمغیله كوستردی: «باق، سینك دیشی یوق، دوز بر چیزكی. فانك كوزی ده قاپالی. ایكی نقطه ایسه بر چیزكی اولمش.»|Kemal Bey parmağıyla gösterdi: «Bak, sinin dişi yok, düz bir çizgi. Fe'nin gözü de kapalı. İki nokta ise bir çizgi olmuş.»
مكتوبك صوكنده بر امضا و بر مهر واردی. مركبی بر آز صولمشدی. كمال بك: «بو بر تذكره، اون ایكی سطر.» دیدی.|Mektubun sonunda bir imza ve bir mühür vardı. Mürekkebi bir az solmuştu. Kemal Bey: «Bu bir tezkire, on iki satır.» dedi.
علی: «بن ده رقعه اوكرنمك ایستیورم!» دیدی. كمال بك اوكا بر قامش قلم ویردی: «هر خطاط بر استاددن اوكرنیر. یارین باشلارز.»|Ali: «Ben de rik'a öğrenmek istiyorum!» dedi. Kemal Bey ona bir kamış kalem verdi: «Her hattat bir üstattan öğrenir. Yarın başlarız.»"""),
sorular=Q("""
احمد افندی دكانده نه آچدی؟|Ahmed Efendi dükkânda ne açtı?|اسكی بر صاندیق|یكی بر كتاب|بر پنجره
صاندیغك ایچی نه ایله طولو ایدی؟|Sandığın içi ne ile dolu idi?|ظرفلرله|كتابلرله|قلملرله
علی نیچون مكتوبی اوقویه‌مادی؟|Ali niçin mektubu okuyamadı?|حرفلری طانیه‌مادی|مكتوب بوش ایدی|هوا قاراكلق ایدی
كمال بك اسكیدن نره‌ده چالیشیردی؟|Kemal Bey eskiden nerede çalışırdı?|بابعالیده|مكتبده|كویده
رقعه‌ده نیچون حرفلر قیصه‌در؟|Rik'ada niçin harfler kısadır?|سرعت لازم اولدیغی ایچون|كاغد آز اولدیغی ایچون|اوقونماسین دیه
مكتوبك صوكنده نه واردی؟|Mektubun sonunda ne vardı?|بر امضا و بر مهر|بر رسم|هیچ بر شی
كمال بك علی‌یه نه ویردی؟|Kemal Bey Ali'ye ne verdi?|بر قامش قلم|بر صاندیق|بر ظرف"""),
ozet=dict(tr="Ali sandıktan çıkan rik'a mektubu okuyamadı; Kemal Bey ona rik'anın nesihten farklarını gösterdi ve bir kamış kalem verdi.",parca="كمال بك علی‌یه رقعه خطینی كوستردی.".split(),sahte=["نسخ","صاتدی"])))
yaz(U)
