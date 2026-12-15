# Ünite 6 — Ye: ı, i ve «y». Kaide kaynakları: İÜ AUZEF «Osmanlı Türkçesi» 2.2 (ı/i için ye: başta ایش iş,
# ortada ایلیك ilik, sonda یدی yedi، دری deri; başta ı/i için elif ile ye birlikte) ve Ankara Üniv. açık ders. Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-06",
giris=dict(baslik="Sahaf Dükkânında",cumleler=C("""
علی دكانده ایش ایستدی.|Ali dükkânda iş istedi.
رفده یكرمی كتاب وار.|Rafta yirmi kitap var.
بو جلد قیرمزی دری.|Bu cilt kırmızı deri.
بر مشتری ایچری كیردی.|Bir müşteri içeri girdi.
كاغدلر اینجه، جلدلر قالین.|Kâğıtlar ince, ciltler kalın.""")),
gramer=dict(baslik="Ye ile ı, i ve «y» Seslerinin Yazılışı",
aciklama="<p><b>Ye</b> (<span class='fa'>ی</span>) iki işte kullanılır: ünsüz <b>«y»</b> ve ünlüler <b>«ı», «i»</b>. Arapça ve Farsça kelimelerde ayrıca <b>uzun «î»</b> okunur.</p><p><b>Kaide 1 — Başta:</b> Kelime «ı» ya da «i» ile başlıyorsa <b>elif + ye</b> (<span class='fa'>ای</span>) yazılır: <span class='fa'>ایش</span> «iş», <span class='fa'>ایكی</span> «iki», <span class='fa'>ایچری</span> «içeri», <span class='fa'>اینجه</span> «ince».</p><p><b>Kaide 2 — Ortada:</b> Kelimenin içindeki «ı, i» çoğunlukla ye ile yazılır: <span class='fa'>دیشاری</span> «dışarı», <span class='fa'>قیرمزی</span> «kırmızı», <span class='fa'>بیلمك</span> «bilmek». Bazı çok kullanılan kelimelerde yazılmaz: <span class='fa'>بر</span> «bir», <span class='fa'>سز</span> «siz».</p><p><b>Kaide 3 — Sonda:</b> Kelime sonundaki «ı, i» ye ile yazılır: <span class='fa'>یدی</span> «yedi», <span class='fa'>دری</span> «deri», <span class='fa'>آلتی</span> «altı».</p><p><b>Kaide 4 — Ünsüz y:</b> Kelimenin başında ünlüden önce gelen ye «y» okunur: <span class='fa'>ییل</span> «yıl», <span class='fa'>یكرمی</span> «yirmi», <span class='fa'>یدی</span> «yedi».</p><p><b>Yazılışta son ye:</b> Kelime sonundaki ye çoğu baskıda <b>noktasız</b> görünür (<span class='fa'>ى</span>); aynı harftir.</p>",
tablolar=[dict(baslik="Kaide tablosu: ye nerede nasıl?",satirlar=[["Yeri","Örnek","Okunuşu"],["Başta ı/i (ای)","ایش","iş"],["Başta ı/i (ای)","ایكی","iki"],["Ortada ı/i","قیرمزی","kırmızı"],["Ortada (yazılmayan)","بر","bir"],["Sonda ı/i","دری","deri"],["Sonda ı/i","آلتی","altı"],["Ünsüz y","ییل","yıl"],["Arapçada uzun î","مشتری","müşterî"]]),
 dict(baslik="Dört okutucu bir arada",satirlar=[["Harf","Türkçe kelimede gösterdiği ünlü","Örnek"],["ا","a (başta آ), başta e","آت، ال"],["ه","sonda e, a","تپه، قره"],["و","o, ö, u, ü","قوش، كوز"],["ی","ı, i","ایش، دری"]])],
kartBaslik="Ye'nin işleri (dokun, dinle)",
kartlar=[["ای","başta: ı, i","iş"],["ی","ortada ve sonda: ı, i","deri"],["ی","ünlüden önce: y","yıl"],["ى","sonda noktasız ye","yedi"]],
notlar=["<b>ای ile او:</b> Başta <span class='fa'>ای</span> «ı/i», <span class='fa'>او</span> «o/ö/u/ü», <span class='fa'>آ</span> «a», <span class='fa'>ا</span> «e» okunur. Kelimenin ilk iki harfi ünlüyü söyler.","<b>«ı» mı «i» mi?</b> Kalın harfli kelimede (<span class='fa'>ق ط ص غ</span>) ye çoğunlukla «ı», ince harfli kelimede «i» okunur: <span class='fa'>قیز</span> «kız», <span class='fa'>كیجه</span> «gece».","Dört okutucuyu (<span class='fa'>ا ه و ی</span>) öğrendin. Bundan sonra Türkçe kelimelerin hepsini bu dört harfin yardımıyla okuyacaksın."],
ornekler=C("""
ایش|iş|
ایكی|iki|
اینجه|ince|
قیرمزی|kırmızı|
دری|deri|
آلتی|altı|
ییل|yıl|
یكرمی|yirmi|
رفده یكرمی كتاب وار.|Rafta yirmi kitap var.
بو جلد قیرمزی دری.|Bu cilt kırmızı deri.""")),
bosluk=bosluk("""
علی دكانده ___ ایستدی.|ایش|یش|اش|Ali dükkânda iş istedi.
رفده ___ كتاب وار.|یكرمی|یكرم|ایكرمی|Rafta yirmi kitap var.
بو جلد قیرمزی ___.|دری|در|دیری|Bu cilt kırmızı deri.
بر مشتری ___ كیردی.|ایچری|ایچر|اچری|Bir müşteri içeri girdi.
كاغدلر ___، جلدلر قالین.|اینجه|انجه|ینجه|Kâğıtlar ince, ciltler kalın.
علی ___ كتاب صاتدی.|آلتی|التی|آلت|Ali altı kitap sattı.
بو كتاب ___ ییللق.|یدی|ایدی|یدیی|Bu kitap yedi yıllık.
باباسی ___ بر ایپ ویردی.|اوزون|وزون|اوزن|Babası uzun bir ip verdi."""),
secim=secim("""
ایش|یش|Kelime «i» ile başlıyorsa elif + ye yazılır.|«İş» hangisi?
ایكی|یكی|Baştaki «i» için ای gerekir; یكی «yeni» okunur.|«İki» hangisi?
دری|در|Sondaki «i» ye ile yazılır.|«Deri» hangisi?
قیرمزی|قرمز|Ortadaki ve sondaki «ı» ye ile gösterilir.|«Kırmızı» hangisi?
ییل|یل|«Yıl» kelimesinde y ve ı için iki ye yazılır.|«Yıl» hangisi?
آلتی|التی|«Altı» a ile başladığı için medli elif alır.|«Altı» hangisi?
اینجه|انجه|Baştaki «i» için elif + ye yazılır.|«İnce» hangisi?
بیلمك|بلمك|İlk hecedeki «i» ye ile yazılır.|«Bilmek» hangisi?"""),
diyaloglar=[dict(baslik="Dükkânda İlk İş",durum="Ali okuldan sonra babası Ahmed Efendi'nin sahaf dükkânına geliyor.",kisiler={"Ali":1,"Ahmed Efendi":3,"Müşteri":5},satirlar=D("""
Ali|بابا، بڭا بر ایش ویرر میسڭ؟|Baba, bana bir iş verir misin?
Ahmed Efendi|اولور اوغلم. شو كتابلری رفه دیز.|Olur oğlum. Şu kitapları rafa diz.
Ali|قاچ كتاب وار؟|Kaç kitap var?
Ahmed Efendi|یكرمی كتاب. ایكیشر ایكیشر دیز.|Yirmi kitap. İkişer ikişer diz.
Ali|بو قیرمزی جلدلی كتاب پك كوزل!|Bu kırmızı ciltli kitap pek güzel!
Ahmed Efendi|او دری جلددر، یدی ییللق.|O deri cilttir, yedi yıllık.
Müşteri|سلام علیكم، ایچری كیره‌بیلیر میم؟|Selâmün aleyküm, içeri girebilir miyim?
Ahmed Efendi|علیكم سلام، بویورڭ.|Aleyküm selâm, buyurun.
Müşteri|اسكی بر الفبا آرایورم.|Eski bir elifbâ arıyorum.
Ali|بن بیلیرم! ایكینجی رفده.|Ben bilirim! İkinci rafta.
Müşteri|آفرین، سن ایو بر صاتیجیسڭ!|Aferin, sen iyi bir satıcısın!
Ahmed Efendi|اوت، علی بوكون ایشه باشلادی.|Evet, Ali bugün işe başladı."""))],
esle=esle("""
بڭا بر ایش ویرر میسڭ؟|اولور اوغلم.
قاچ كتاب وار؟|یكرمی كتاب.
ایچری كیره‌بیلیر میم؟|بویورڭ.
بو جلد نه‌دن؟|دریدن.
الفبا نره‌ده؟|ایكینجی رفده.
كتاب قاچ ییللق؟|یدی ییللق."""),
okuma=dict(baslik="یا حرفی",baslikTr="Ye Harfi",paragraflar=P("""
یا حرفی تركجه‌ده «y» سسنی و «ı»، «i» سسلرینی كوستریر. كلمه «ı» یا «i» ایله باشلارسه الف و یا یازیلیر: ایش، ایكی.|Ye harfi Türkçede «y» sesini ve «ı», «i» seslerini gösterir. Kelime «ı» ya «i» ile başlarsa elif ve ye yazılır: iş, iki.
كلمه‌نك اورته‌سنده و صوڭنده‌كی «ı»، «i» ده یا ایله یازیلیر: قیرمزی، دری. یالڭز «بر» كبی بعضی كلمه‌لرده یازیلماز.|Kelimenin ortasında ve sonundaki «ı», «i» de ye ile yazılır: kırmızı, deri. Yalnız «bir» gibi bazı kelimelerde yazılmaz.
ایشته درت اوقوتیجی حرفی اوكرندك: الف، ها، واو، یا. آرتق تركجه كلمه‌لری اوقویه‌بیلیرز.|İşte dört okutucu harfi öğrendik: elif, he, vav, ye. Artık Türkçe kelimeleri okuyabiliriz."""),
sorular=Q("""
یا حرفی هانكی سسلری كوستریر؟|Ye harfi hangi sesleri gösterir?|y، ı، i|o، u|a، e
كلمه «i» ایله باشلارسه نه یازیلیر؟|Kelime «i» ile başlarsa ne yazılır?|الف و یا|الف و واو|مدلی الف
«دری» كلمه‌سنده «i» نره‌ده؟|«Deri» kelimesinde «i» nerede?|صوڭده|باشده|یوق
«بر» كلمه‌سنده «i» یازیلمش می؟|«Bir» kelimesinde «i» yazılmış mı?|یازیلمامش|یازیلمش|ایكی دفعه
قاچ اوقوتیجی حرف اوكرندك؟|Kaç okutucu harf öğrendik?|درت|ایكی|یدی""")),
kur=kur("""
Rafta yirmi kitap var.|رفده یكرمی كتاب وار.|اون یوق
Bu cilt kırmızı deri.|بو جلد قیرمزی دری.|صاری كاغد
Bir müşteri içeri girdi.|بر مشتری ایچری كیردی.|دیشاری چیقدی
Kâğıtlar ince, ciltler kalın.|كاغدلر اینجه، جلدلر قالین.|قیصه اوزون"""),
kelimeler=kelime("""
ایش|iş|iş|isim|Türkçe|یاپیلان چالیشمه|yapılan çalışma|علی دكانده ایش ایستدی.|Ali dükkânda iş istedi.||ایش ایشه
ایپ|ip|ip|isim|Türkçe|باغلامغه یارایان اینجه اورمه|bağlamağa yarayan ince örme|كتابلری ایپله باغلادی.|Kitapları iple bağladı.||ایپ ایپله
دری|deri|deri|isim|Türkçe|حیوانك اوستنی اورتن قات|hayvanın üstünü örten kat|بو جلد قیرمزی دری.|Bu cilt kırmızı deri.||دری دریدن
كاغد|kâğıt|kâğıt|isim|Farsça|اوزرینه یازی یازیلان اینجه یاپراق|üzerine yazı yazılan ince yaprak|كاغدلر اینجه.|Kâğıtlar ince.||كاغد كاغدلر كاغدلری
جلد|cilt|kitap kabı; cilt|isim|Arapça|كتابك قابی|kitabın kabı|جلدلر قالین.|Ciltler kalın.||جلد جلدلر جلدلی جلدی
رف|raf|raf|isim|Arapça|دیوارده‌كی تخته، اوستنه شی قونولور|duvardaki tahta, üstüne şey konulur|رفده یكرمی كتاب وار.|Rafta yirmi kitap var.||رف رفده رفه
مشتری|müşterî|müşteri, alıcı|isim|Arapça|بر شی صاتین آلان|bir şey satın alan|بر مشتری ایچری كیردی.|Bir müşteri içeri girdi.||مشتری
ییل|yıl|yıl|isim|Türkçe|اون ایكی آی|on iki ay|بو كتاب یدی ییللق.|Bu kitap yedi yıllık.||ییل ییللق
ایكی|iki|iki|sayı|Türkçe|بردن صوكره كلن صایی|birden sonra gelen sayı|ایكی كتاب آلدی.|İki kitap aldı.||ایكی ایكیشر ایكینجی
آلتی|altı|altı|sayı|Türkçe|بشدن صوكره كلن صایی|beşten sonra gelen sayı|علی آلتی كتاب صاتدی.|Ali altı kitap sattı.||آلتی
یدی|yedi|yedi|sayı|Türkçe|آلتیدن صوكره كلن صایی|altıdan sonra gelen sayı|یدی ییللق بر كتاب.|Yedi yıllık bir kitap.||یدی
یكرمی|yirmi|yirmi|sayı|Türkçe|ایكی كره اون|iki kere on|رفده یكرمی كتاب وار.|Rafta yirmi kitap var.||یكرمی
قیرمزی|kırmızı|kırmızı|sıfat|Türkçe|قان رنكنده|kan renginde|قیرمزی بر جلد.|Kırmızı bir cilt.||قیرمزی
اینجه|ince|ince|sıfat|Türkçe|قالین اولمایان|kalın olmayan|كاغدلر اینجه.|Kâğıtlar ince.||اینجه
قالین|kalın|kalın|sıfat|Türkçe|اینجه اولمایان|ince olmayan|جلدلر قالین.|Ciltler kalın.||قالین
ایو|iyi|iyi|sıfat|Türkçe|كوزل و فائده‌لی|güzel ve faydalı|سن ایو بر صاتیجیسڭ.|Sen iyi bir satıcısın.||ایو
ایچری|içeri|içeri|zarf|Türkçe|بر یرك ایچی|bir yerin içi|مشتری ایچری كیردی.|Müşteri içeri girdi.||ایچری
دیشاری|dışarı|dışarı|zarf|Türkçe|بر یرك دیشی|bir yerin dışı|علی دیشاری چیقدی.|Ali dışarı çıktı.||دیشاری دیشاریده
بیلمك|bilmek|bilmek|fiil|Türkçe|بر شیدن خبری اولمق|bir şeyden haberi olmak|بن بیلیرم!|Ben bilirim!||بیلمك بیلیرم بیلیر
سیلمك|silmek|silmek|fiil|Türkçe|توزی بز ایله آلمق|tozu bez ile almak|علی رفلری سیلدی.|Ali rafları sildi.||سیلمك سیلدی"""),
hikaye=dict(baslik="علینك ایلك ایشی",baslikTr="Ali'nin İlk İşi",paragraflar=P("""
بر كون علی مكتبدن صوكره باباسنك دكانینه كیتدی. «بابا، بن ده ایش ایستیورم.» دیدی.|Bir gün Ali mektepten sonra babasının dükkânına gitti. «Baba, ben de iş istiyorum.» dedi.
احمد افندی كولدی و بر بز ویردی. علی اول رفلری سیلدی. رفلرده یكرمی اسكی كتاب واردی.|Ahmed Efendi güldü ve bir bez verdi. Ali evvel rafları sildi. Raflarda yirmi eski kitap vardı.
بعضی كتابلرك جلدی قیرمزی دری ایدی، بعضیلرینك جلدی قالین كاغد ایدی. كاغدلری ایسه پك اینجه ایدی.|Bazı kitapların cildi kırmızı deri idi, bazılarının cildi kalın kâğıt idi. Kâğıtları ise pek ince idi.
علی كتابلری ایكیشر ایكیشر دیزدی. آلتی كتابی بر ایپله باغلادی. «بونلر یدی ییللق!» دیدی باباسی.|Ali kitapları ikişer ikişer dizdi. Altı kitabı bir iple bağladı. «Bunlar yedi yıllık!» dedi babası.
او آره‌ده بر مشتری ایچری كیردی. اسكی بر الفبا ایستدی. علی: «بن بیلیرم، ایكینجی رفده!» دیدی.|O arada bir müşteri içeri girdi. Eski bir elifbâ istedi. Ali: «Ben bilirim, ikinci rafta!» dedi.
مشتری كتابی آلدی، پاره‌یی ویردی و دیشاری چیقدی. قاپیدن: «اوغلڭز ایو بر صاتیجی!» دیدی.|Müşteri kitabı aldı, parayı verdi ve dışarı çıktı. Kapıdan: «Oğlunuz iyi bir satıcı!» dedi.
آقشام علی پك یورغون ایدی، فقط چوق سوینیوردی. باباسی: «یارین ده كل، ایشچیم!» دیدی.|Akşam Ali pek yorgun idi, fakat çok seviniyordu. Babası: «Yarın da gel, işçim!» dedi."""),
sorular=Q("""
علی مكتبدن صوكره نره‌یه كیتدی؟|Ali mektepten sonra nereye gitti?|باباسنك دكانینه|كویه|چشمه‌یه
علی اول نه یاپدی؟|Ali evvel ne yaptı?|رفلری سیلدی|كتاب اوقودی|یازی یازدی
رفلرده قاچ كتاب واردی؟|Raflarda kaç kitap vardı?|یكرمی|آلتی|یدی
بعضی جلدلر نه‌دن ایدی؟|Bazı ciltler neden idi?|قیرمزی دریدن|طاشدن|آغاجدن
علی قاچ كتابی ایپله باغلادی؟|Ali kaç kitabı iple bağladı?|آلتی|ایكی|یكرمی
مشتری نه ایستدی؟|Müşteri ne istedi?|اسكی بر الفبا|یڭی بر دفتر|بر قلم
مشتری قاپیدن نه دیدی؟|Müşteri kapıdan ne dedi?|اوغلڭز ایو بر صاتیجی|دكان پك اسكی|كتاب پاهالی"""),
ozet=dict(tr="Ali babasının dükkânında ilk işini yaptı: rafları sildi, kitapları dizdi ve bir müşteriye yardım etti.",parca="علی باباسنك دكاننده رفلری سیلدی و كتابلری دیزدی.".split(),sahte=["كویده","آلدی"])))
yaz(U)
