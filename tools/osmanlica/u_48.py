# Ünite 48 (Bölüm VI, 2) — Rik'ada Harfler ve Karışan Şekiller. Kaynak: Mehmet Kanar, «Paleografyada Rik'a Yazılı
# Metinlerin Öğretimi Üzerine Düşünceler», A Journal of Iranology Studies 16 (2022) (dergipark.org.tr/en/download/article-file/2201170):
# elif ve lam nesihe göre kısa; iki nokta düz çizgi, üç nokta üstte ters «v»; noktalar çoğu zaman yerinde değil (sola kayar);
# ha ile sad karıştırılmamalı (حتی); sondaki te sondaki nuna çok benzer, metnin akışına bakılır (شدت); ze kısa eğik çizgi (براز);
# nun göbeği üçgenleşir, nokta yerine sola çentik (ایدیلن); ye noktaları solda (ایجاب); dal/zel re/ze ile karışabilir, zel daha eğik (اخذ);
# kaf noktası harfin sonunda aşağı inen çizgi (چوق); dal + güzel he (ده) ve فندی (efendi) resim gibi ezberlenir.
# Gösterim Aref Ruqaa yazı tipi: el yazısındaki çentik ve kaymalar yazı tipinde hafif görünür (notta söylendi). Sağır kef düz ك.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-48",hat="rika",
giris=dict(baslik="Karışan Harfler",cumleler=C("""
كمال بك علی‌یه حرفلری كوستردی.|Kemal Bey Ali'ye harfleri gösterdi.
رقعه‌ده «ح» ایله «ص» بربرینه بكزر.|Rik'ada «h» ile «s» birbirine benzer.
«ز» قیصه و یاتیق بر چیزكیدر.|«Z» kısa ve yatık bir çizgidir.
نونك نقطه‌سی صولده بر اشارت اولور.|Nunun noktası solda bir işaret olur.
بعض شكللری ازبر ایتمك لازم.|Bazı şekilleri ezber etmek lazım.""")),
gramer=dict(baslik="Rik'ada Harfler ve Karışan Şekiller",
aciklama="<p>Rik'ada bazı harfler kısaldıkça birbirine benzer. Okurken tek harfe değil, <b>kelimenin bütününe ve cümlenin akışına</b> bakılır.</p><p><b>1. Ha ile sad:</b> <span class='fa nesih'>ح</span> ile <span class='fa nesih'>ص</span> rik'ada birbirine benzer; dikkatle ayrılır: <span class='fa'>حتی</span> «hattâ», <span class='fa'>صاحب</span> «sâhib».</p><p><b>2. Sondaki te ile nun:</b> Kelime sonunda <span class='fa nesih'>ت</span> ile <span class='fa nesih'>ن</span> çok benzer; kelimeden anlaşılır: <span class='fa'>شدت</span> «şiddet», <span class='fa'>ایدیلن</span> «edilen».</p><p><b>3. Ze:</b> Kısa, eğik bir çizgi gibidir: <span class='fa'>براز</span> «biraz».</p><p><b>4. Nun:</b> Göbeği üçgenleşir; el yazısında nokta yerine sola doğru küçük bir <b>çentik</b> olur.</p><p><b>5. Noktalar kayar:</b> Noktalar çoğu zaman yerinde durmaz, sola kayar; ye'nin noktaları da sola düşer: <span class='fa'>ایجاب</span> «îcâb».</p><p><b>6. Dal ve zel:</b> Re ve ze ile karışabilir; zel nesihtekinden daha eğiktir: <span class='fa'>اخذ</span> «ahz».</p><p><b>7. Kaf:</b> Noktası harfin sonunda aşağı inen bir çizgiye döner: <span class='fa'>چوق</span> «çok».</p><p><b>8. Ezber kalıplar:</b> Bazı birleşmeler harf harf değil, <b>resim gibi</b> tanınır: dal + he <span class='fa'>ده</span> «da, de», <span class='fa'>افندی</span> «efendi».</p>",
tablolar=[dict(baslik="Karışan harfler",satirlar=[["Harf","Nesih","Rik'a","Okunuşu"],["ha","ن:حتی","حتی","hattâ"],["sad","ن:صاحب","صاحب","sâhib"],["sonda te","ن:شدت","شدت","şiddet"],["sonda nun","ن:ایدیلن","ایدیلن","edilen"],["ze","ن:براز","براز","biraz"],["zel","ن:اخذ","اخذ","ahz"],["kaf","ن:چوق","چوق","çok"],["ye","ن:ایجاب","ایجاب","îcâb"]]),
 dict(baslik="Ezber kalıplar",satirlar=[["Kalıp","Nesih","Rik'a","Okunuşu"],["dal + he","ن:ده","ده","da, de"],["efendi","ن:افندی","افندی","efendi"],["ile","ن:ایله","ایله","ile"],["halde","ن:حالده","حالده","halde"]])],
kartBaslik="Karışan harfler (dokun, dinle)",
kartlar=[["ح","ha: sad'a benzer","ha"],["ص","sad: ha'ya benzer","sad"],["ت","sonda: nun'a benzer","te"],["ن","sonda: te'ye benzer","nun"],["ز","kısa eğik çizgi","ze"],["ق","noktası kuyrukta çizgi","kaf"]],
notlar=["<b>Kelimeye bak:</b> Bir harfte takılırsan kelimenin tamamını ve cümlenin anlamını düşün; «şiddet» mi, «şiddin» mi? Türkçede ikincisi yoktur.","<b>Yazı tipi ile el yazısı:</b> Nun'un çentiği, noktaların kayması ve harflerin bağlanması gerçek el yazısında çok daha belirgindir. Burada yazı tipi bunları hafifçe gösterir; asıl alıştırmayı 50. ünitedeki mektuplarla yapacaksın.","<b>Ezber kalıplar</b> 49. ünitede «kırma» ile birlikte genişleyecek."],
ornekler=C("""
حتی|hattâ|
صاحب|sâhib|
شدت|şiddet|
ایدیلن|edilen|
براز|biraz|
چوق|çok|
ده|de|
افندی|efendi|
رقعه‌ده «ح» ایله «ص» بربرینه بكزر.|Rik'ada «h» ile «s» birbirine benzer.
«ز» قیصه و یاتیق بر چیزكیدر.|«Z» kısa ve yatık bir çizgidir.""")),
bosluk=bosluk("""
صحیفه‌ده «___» یازیلی ایدی.|حتی|حتا|هتی|Sahifede «hattâ» yazılı idi.
«ز» قیصه و ___ بر چیزكیدر.|یاتیق|یاطیق|یاتق|«Z» kısa ve yatık bir çizgidir.
دقت ایت! فرقی آز، ___ ایتمك قولای.|خطا|حطا|خطه|Dikkat et! Farkı az, hata etmek kolay.
علی بر ___ حرفلری چیزدی.|مسوده‌یه|مسودیه|مصوده‌یه|Ali bir müsveddeye harfleri çizdi.
بعض شكللری ___ ایتمك لازم.|ازبر|ازبار|عزبر|Bazı şekilleri ezber etmek lazım.
___ ایله هر شی قولای اولور.|تمرین|تمرن|طمرین|Temrin ile her şey kolay olur.
قافك نقطه‌سی ___ بر چیزكی اولور.|اكری|اكرو|عكری|Kaf'ın noktası eğri bir çizgi olur.
كلمه‌نك هپسنه باق. «___» یازیلمش.|شدت|شدن|شضت|Kelimenin hepsine bak. «Şiddet» yazılmış."""),
secim=secim("""
«ص»|«ط»|Rik'ada ha ile sad birbirine benzer; dikkatle ayrılır.|Rik'ada «ح» hangi harfle karışır?
«ن»|«ب»|Kelime sonunda te ile nun çok benzer.|Rik'ada sondaki «ت» hangisine benzer?
یاتیق بر چیزكی|اوچ نقطه|Ze kısa, eğik bir çizgi gibidir.|Rik'ada «ز» neye benzer?
صوله|صاغه|Noktalar çoğu zaman yerinde durmaz, sola kayar.|Rik'ada noktalar hangi yana kayar?
بر اشارت|ایكی نقطه|Nun'un noktası yerine solda küçük bir çentik olur.|Rik'ada nun'un noktası neye döner?
اكری بر چیزكی|دوز بر نقطه|Kaf'ın noktası harfin sonunda aşağı inen bir çizgi olur.|Rik'ada kaf'ın noktası nasıl olur?
ازبر|هجه|«ده», «افندی» gibi kalıplar resim gibi ezberlenir.|«ده» ve «افندی» kalıpları nasıl öğrenilir?
«ر»|«م»|Dal ve zel, re ve ze ile karışabilir.|Rik'ada «د» hangisiyle karışabilir?"""),
diyaloglar=[dict(baslik="İlk Ders",durum="Ali, Kemal Bey'in evinde rik'a dersinde; Ahmed Efendi de yanlarında.",kisiler={"Ali":1,"Kemal Bey":5,"Ahmed Efendi":3},satirlar=D("""
Ali|كمال بك، بو كلمه‌یی اوقویه‌مییورم.|Kemal Bey, bu kelimeyi okuyamıyorum.
Kemal Bey|باق، باشنده «ح» وار، «ص» دكل. «حتی» اوقونور.|Bak, başında «h» var, «s» değil. «Hattâ» okunur.
Ali|ایكیسی ده بربرینه بكزیور!|İkisi de birbirine benziyor!
Kemal Bey|اوت، فرقی آز. دقت ایتمك لازم.|Evet, farkı az. Dikkat etmek lazım.
Ali|بو صوكده‌كی حرف «ت» می، «ن» می؟|Bu sondaki harf «t» mi, «n» mi?
Kemal Bey|كلمه‌نك هپسنه باق. «شدت» یازیلمش.|Kelimenin hepsine bak. «Şiddet» yazılmış.
Ahmed Efendi|بن ده كنجلكمده چوق خطا ایدردم.|Ben de gençliğimde çok hata ederdim.
Ali|بو قیصه یاتیق چیزكی نه؟|Bu kısa yatık çizgi ne?
Kemal Bey|او «ز»در. «براز» دیه اوقو.|O «z»dir. «Biraz» diye oku.
Ali|«ده» و «افندی» ده باشقه یازیلیر.|«De» ve «efendi» de başka yazılır.
Kemal Bey|بونلری ازبر ایت. هر كون تمرین ایت.|Bunları ezber et. Her gün temrin et.
Ahmed Efendi|آفرین اوغلم! یاقینده مكتوبلری سن اوقویه‌جقسك.|Aferin oğlum! Yakında mektupları sen okuyacaksın."""))],
esle=esle("""
«حتی» نك ایلك حرفی نه؟|«ح».
«شدت» ك صوك حرفی نه؟|«ت».
قیصه یاتیق چیزكی هانكی حرف؟|«ز».
«افندی» ناصل اوكرنیلیر؟|ازبر ایله.
نونك نقطه‌سی نه اولور؟|بر اشارت.
هر شی نه ایله قولای اولور؟|تمرین ایله."""),
okuma=dict(baslik="قاریشان حرفلر",baslikTr="Karışan Harfler",paragraflar=P("""
رقعه‌ده بعض حرفلر بربرینه چوق بكزر: «ح» ایله «ص»، صوكده «ت» ایله «ن»، «د» ایله «ر». بونلری كلمه‌نك هپسنه باقه‌رق آییرمالی.|Rik'ada bazı harfler birbirine çok benzer: «h» ile «s», sonda «t» ile «n», «d» ile «r». Bunları kelimenin hepsine bakarak ayırmalı.
نقطه‌لر چوغی زمان صوله قایار. نونك نقطه‌سی صولده كوچك بر اشارت، قافك نقطه‌سی قویروغنده اكری بر چیزكی اولور. «ز» قیصه، یاتیق بر چیزكیدر.|Noktalar çoğu zaman sola kayar. Nunun noktası solda küçük bir işaret, Kaf'ın noktası kuyruğunda eğri bir çizgi olur. «Z» kısa, yatık bir çizgidir.
بعض شكللر ازبر ایدیلیر: «ده»، «افندی»، «ایله». رقعه یازان كیمسه بونلری قلمی قالدیرمادن یازار.|Bazı şekiller ezber edilir: «de», «efendi», «ile». Rik'a yazan kimse bunları kalemi kaldırmadan yazar."""),
sorular=Q("""
رقعه‌ده «ح» هانكی حرفه بكزر؟|Rik'ada «h» hangi harfe benzer?|«ص»|«ط»|«ع»
قاریشان حرفلری ناصل آییرمالی؟|Karışan harfleri nasıl ayırmalı?|كلمه‌نك هپسنه باقه‌رق|نقطه‌لری صایه‌رق|حركه‌لره باقه‌رق
نقطه‌لر هانكی یانه قایار؟|Noktalar hangi yana kayar?|صوله|صاغه|یوقاری
«ز» ناصل بر چیزكیدر؟|«Z» nasıl bir çizgidir?|قیصه و یاتیق|اوزون و دیك|یووارلاق
«افندی» ناصل اوكرنیلیر؟|«Efendi» nasıl öğrenilir?|ازبر ایدیلیر|هجه‌لنیر|هیچ اوقونماز""")),
kur=kur("""
Kemal Bey Ali'ye harfleri gösterdi.|كمال بك علی‌یه حرفلری كوستردی.|نقطه‌لری صاقلادی
«Z» kısa ve yatık bir çizgidir.|«ز» قیصه و یاتیق بر چیزكیدر.|اوزون دیك
Bazı şekilleri ezber etmek lazım.|بعض شكللری ازبر ایتمك لازم.|حركه یازمق
Rik'ada «h» ile «s» birbirine benzer.|رقعه‌ده «ح» ایله «ص» بربرینه بكزر.|«ط» آییرر"""),
kelimeler=kelime("""
شكل|şekil|şekil|isim|Arapça|بر شیئك كورینوشی|bir şeyin görünüşü|بعض شكللری ازبر ایتدی.|Bazı şekilleri ezber etti.||شكل شكلی شكللری شكللر
قویروق|kuyruk|kuyruk|isim|Türkçe|حرفك صوكنده آشاغی اینن قسمی|harfin sonunda aşağı inen kısmı|قافك قویروغنده اكری بر چیزكی وار.|Kaf'ın kuyruğunda eğri bir çizgi var.||قویروق قویروغنده قویروقلری
چانق|çanak|çanak|isim|Türkçe|حرفك آلتده‌كی یووارلاق قسمی|harfin alttaki yuvarlak kısmı|نونك چانغی رقعه‌ده یاییلیر.|Nunun çanağı rik'ada yayılır.||چانق چانقلری
اشارت|işaret|işaret|isim|Arapça|بر شیئی كوسترن علامت|bir şeyi gösteren alâmet|نونك نقطه‌سی صولده بر اشارت اولور.|Nunun noktası solda bir işaret olur.||اشارت
قیوریق|kıvrık|kıvrık|sıfat|Türkçe|دوز اولمایان، بوكولمش|düz olmayan, bükülmüş|دوز و قیوریق چیزكیلری آییر.|Düz ve kıvrık çizgileri ayır.||قیوریق
اكری|eğri|eğri|sıfat|Türkçe|دوغرو اولمایان|doğru olmayan|قویروغنده اكری بر چیزكی وار.|Kuyruğunda eğri bir çizgi var.||اكری
دوز|düz|düz|sıfat|Türkçe|اكری اولمایان|eğri olmayan|سینك یرینده دوز بر چیزكی وار.|Sinin yerinde düz bir çizgi var.||دوز
یاتیق|yatık|yatık|sıfat|Türkçe|بر یانه اكیلمش|bir yana eğilmiş|«ز» قیصه و یاتیق بر چیزكیدر.|«Z» kısa ve yatık bir çizgidir.||یاتیق
فرق|fark|fark|isim|Arapça|ایكی شی آراسنده‌كی آیریلق|iki şey arasındaki ayrılık|ایكی حرفك فرقی آزدر.|İki harfin farkı azdır.||فرق فرقی
خطا|hata|hata|isim|Arapça|دوغرو اولمایان ایش|doğru olmayan iş|خطا ایتمك قولای.|Hata etmek kolay.||خطا
دقت|dikkat|dikkat|isim|Arapça|بر ایشه ذهنی ویرمك|bir işe zihni vermek|دقت ایت!|Dikkat et!||دقت
ازبر|ezber|ezber|isim|Farsça|عقلده طوتولان شی|akılda tutulan şey|بعض شكللری ازبر ایتمك لازم.|Bazı şekilleri ezber etmek lazım.||ازبر
صحیفه|sahife|sayfa|isim|Arapça|كاغدك بر یوزی|kâğıdın bir yüzü|صحیفه‌ده «حتی» یازیلی ایدی.|Sahifede «hattâ» yazılı idi.||صحیفه صحیفه‌ده
مسوده|müsvedde|müsvedde|isim|Arapça|تمیزه چكیلمه‌مش یازی|temize çekilmemiş yazı|علی بر مسوده‌یه حرفلری چیزدی.|Ali bir müsveddeye harfleri çizdi.||مسوده مسوده‌یه
تمرین|temrin|alıştırma|isim|Arapça|بر ایشی تكرار تكرار یاپمق|bir işi tekrar tekrar yapmak|تمرین ایله هر شی قولای اولور.|Temrin ile her şey kolay olur.||تمرین
قاریشمق|karışmak|karışmak|fiil|Türkçe|بری اوبوری صانیلمق|biri öbürü sanılmak|قاریشان حرفلری اوكرنه‌جكز.|Karışan harfleri öğreneceğiz.||قاریشمق قاریشان
آییرمق|ayırmak|ayırmak|fiil|Türkçe|بربرندن فرق ایتمك|birbirinden fark etmek|چیزكیلری آییرمغی اوكرنه‌جكسك.|Çizgileri ayırmayı öğreneceksin.||آییرمق آییرمغی
طانیمق|tanımak|tanımak|fiil|Türkçe|كوروب بیلمك|görüp bilmek|بونلری طانیمق كوچ!|Bunları tanımak güç!||طانیمق
چیزمك|çizmek|çizmek|fiil|Türkçe|قلمله چیزكی یاپمق|kalemle çizgi yapmak|علی حرفلری چیزدی.|Ali harfleri çizdi.||چیزمك چیزدی
كوچ|güç|zor|sıfat|Türkçe|قولای اولمایان|kolay olmayan|بونلری طانیمق كوچ!|Bunları tanımak güç!||كوچ"""),
hikaye=dict(baslik="ایلك درس",baslikTr="İlk Ders",paragraflar=P("""
ایرتسی كون علی قلمنی آلوب كمال بكك اوینه كیتدی. كمال بك اونی بر صحیفه ایله بكلیوردی.|Ertesi gün Ali kalemini alıp Kemal Bey'in evine gitti. Kemal Bey onu bir sahife ile bekliyordu.
«بو كون قاریشان حرفلری اوكرنه‌جكز» دیدی. صحیفه‌ده «حتی» و «صاحب» یازیلی ایدی. علی ایكیسنی ده «ص» اوقودی.|«Bu gün karışan harfleri öğreneceğiz» dedi. Sahifede «hattâ» ve «sâhib» yazılı idi. Ali ikisini de «s» okudu.
كمال بك كولدی: «دقت ایت! رقعه‌ده «ح» ایله «ص» بربرینه چوق بكزر. فرقی آز، خطا ایتمك قولای.»|Kemal Bey güldü: «Dikkat et! Rik'ada «h» ile «s» birbirine çok benzer. Farkı az, hata etmek kolay.»
صوكره «شدت» و «ایدیلن» كلمه‌لرینی كوستردی: «صوكده «ت» ایله «ن» ده بربرینه بكزر. «ز» ایسه قیصه و یاتیق بر چیزكیدر: براز.»|Sonra «şiddet» ve «edilen» kelimelerini gösterdi: «Sonda «t» ile «n» de birbirine benzer. «Z» ise kısa ve yatık bir çizgidir: biraz.»
«نونك نقطه‌سی صولده كوچك بر اشارت اولور. قافك نقطه‌سی ده قویروغنده اكری بر چیزكی اولور: چوق.»|«Nunun noktası solda küçük bir işaret olur. Kaf'ın noktası da kuyruğunda eğri bir çizgi olur: çok.»
علی بر مسوده‌یه بو حرفلری چیزدی. «ده» و «افندی» كبی بعض شكللری ازبر ایتدی. «دال ایله ها بربرینه یاپیشیق، بونلری طانیمق كوچ!» دیدی.|Ali bir müsveddeye bu harfleri çizdi. «De» ve «efendi» gibi bazı şekilleri ezber etti. «Dal ile he birbirine yapışık, bunları tanımak güç!» dedi.
كمال بك: «تمرین ایله هر شی قولای اولور. چانقلری، قویروقلری، دوز و قیوریق چیزكیلری آییرمغی اوكرنه‌جكسك» دیدی. علی سوینه‌رك اوینه دوندی.|Kemal Bey: «Temrin ile her şey kolay olur. Çanakları, kuyrukları, düz ve kıvrık çizgileri ayırmayı öğreneceksin» dedi. Ali sevinerek evine döndü."""),
sorular=Q("""
علی ایرتسی كون نره‌یه كیتدی؟|Ali ertesi gün nereye gitti?|كمال بكك اوینه|مكتبه|چارشویه
صحیفه‌ده هانكی كلمه‌لر یازیلی ایدی؟|Sahifede hangi kelimeler yazılı idi?|«حتی» و «صاحب»|«شدت» و «براز»|«ده» و «افندی»
علی ایكیسنی ده ناصل اوقودی؟|Ali ikisini de nasıl okudu?|«ص» ایله|«ح» ایله|«ط» ایله
صوكده هانكی ایكی حرف بربرینه بكزر؟|Sonda hangi iki harf birbirine benzer?|«ت» ایله «ن»|«ب» ایله «پ»|«م» ایله «ل»
قافك نقطه‌سی نه اولور؟|Kaf'ın noktası ne olur?|اكری بر چیزكی|اوچ نقطه|یووارلاق بر كوز
علی مسوده‌یه نه یاپدی؟|Ali müsveddeye ne yaptı?|حرفلری چیزدی|بر رسم یاپدی|مكتوب یازدی
كمال بكه كوره هر شی نه ایله قولای اولور؟|Kemal Bey'e göre her şey ne ile kolay olur?|تمرین ایله|پاره ایله|اویقو ایله"""),
ozet=dict(tr="Kemal Bey Ali'ye rik'ada karışan harfleri ve ezber kalıpları gösterdi; Ali temrin yaptı.",parca="كمال بك علی‌یه قاریشان حرفلری كوستردی.".split(),sahte=["نقطه‌لری","یازدی"])))
yaz(U)
