# Ünite 22 (Bölüm II, 13) — Türkçe Metin Okuma: Bölüm II tekrarı (masal ve mektup). Yeni kaide yok; 10–21. ünitelerin
# kaideleri (kaynakları o ünitelerde) bir arada: kökü bul, ekleri sırayla ayır. «karınca» = قرنجه (Wiktionary/kaikki, Redhouse 1890 s. 1450).
# Masal özgün yazıldı (karınca ile serçe). Ambar = انبار (Farsça anbār). Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-22",
giris=dict(baslik="Ninenin Masalı",cumleler=C("""
ننه‌دن بر مكتوب كلدی.|Nineden bir mektup geldi.
مكتوبڭ ایچنده بر ماصال واردی.|Mektubun içinde bir masal vardı.
قرنجه یاز بویونجه چالیشیردی.|Karınca yaz boyunca çalışırdı.
سرچه ایسه شرقی سویلردی.|Serçe ise şarkı söylerdi.
هر ایشڭ زمانی واردر.|Her işin zamanı vardır.""")),
gramer=dict(baslik="Ekleri Ayırarak Okumak (Bölüm II Tekrarı)",
aciklama="<p>Bölüm II'de Türkçe eklerin yazılışını öğrendin. Uzun bir kelimeyle karşılaşınca şöyle oku:</p><p><b>1. Kökü bul:</b> Kelimenin başında tanıdığın bir isim ya da fiil var mı? <span class='fa'>كتابلرمزدن</span> → <span class='fa'>كتاب</span>.</p><p><b>2. Ekleri sırayla ayır:</b> İsimde çokluk → iyelik → hâl: <span class='fa'>كتاب + لر + مز + دن</span> «kitaplarımızdan». Fiilde kök → olumsuzluk → zaman → kişi: <span class='fa'>اوقو + یه‌جق + لر</span> «okuyacaklar».</p><p><b>3. Yazılmayan ünlüleri sen söyle:</b> Araya giren ı, i, u, ü çoğu zaman yazılmaz (<span class='fa'>كتابم</span>، <span class='fa'>آچڭ</span>، <span class='fa'>كلنجه</span>); ünlüyü kalınlık-incelik uyumuna göre sen eklersin.</p><p><b>4. Hatırlatmalar:</b> He ile biten kelimede ek ayrı durur (<span class='fa'>باغچه‌سنده</span>); sağır kef «n» okunur (<span class='fa'>كتابڭ</span>); -ca, -cı, -dı, -dır eklerindeki sert ses yazıda değişmez (<span class='fa'>یاشجه</span>، <span class='fa'>سودجی</span>، <span class='fa'>پیشدی</span>، <span class='fa'>یوقدر</span>); olumsuzluğun he'si ek gelince düşer (<span class='fa'>قورقممق</span>).</p>",
tablolar=[dict(baslik="Bir kelime, birkaç ek",satirlar=[["Kelime","Ayrılışı","Okunuşu"],["كتابلرمزدن","كتاب + لر + مز + دن","kitaplarımızdan"],["باغچه‌سنده","باغچه + سی + ن + ده","bahçesinde"],["كلدیكنده","كل + دیك + ی + ن + ده","geldiğinde"],["یازمشدی","یاز + مش + دی","yazmıştı"],["اوقویه‌جقلر","اوقو + یه‌جق + لر","okuyacaklar"],["اكمكجیلرڭ","اكمك + جی + لر + ڭ","ekmekçilerin"],["قورقممق","قورق + مه + مق","korkmamak"]]),
 dict(baslik="Bölüm II'nin ekleri",satirlar=[["Ünite","Ek","Örnek"],["10 çokluk","ـلر","كتابلر"],["11 hâl","ـی ـه ـده ـدن","اوده"],["12 ilgi, vasıta, eşitlik","ـڭ ـله ـجه","كتابڭ"],["13 iyelik","ـم ـڭ ـی ـمز ـڭز ـلری","كتابم"],["14 zamir","بن بڭا بنم","بڭا"],["15 yapım","ـلی ـلق ـجی ـسز","طاتلی"],["16 mastar, emir","ـمق ـمك ـڭ ـمه","یازمق"],["17 geçmiş","ـدی ـمش","كلدی"],["18 şimdiki, geniş","ـیور ـار ـر ـیر ـور","كلیور"],["19 gelecek, şart","ـه‌جق ـسه ـملی","آله‌جق"],["20 fiilimsi","ـان ـدیغی ـوب ـه‌رق ـنجه","كیدن"],["21 ek-fiil","ـدر ایدی ایمش ایسه","واردر"]])],
kartBaslik="Tekrar (dokun, dinle)",
kartlar=[["ـلر","çokluk","kitaplar"],["ـڭ","ilgi / senin","kitabın"],["ـمز","bizim","kitabımız"],["ـدی","geçmiş","geldi"],["ـیور","şimdiki","geliyor"],["ـدر","ek-fiil","vardır"]],
notlar=["<b>Önce kalıplar:</b> <span class='fa'>ایله</span>، <span class='fa'>ایچون</span>، <span class='fa'>ده</span>، <span class='fa'>ایدی</span>، <span class='fa'>اولوب</span> gibi sık sözleri hemen tanı; geri kalanı çözmek kolaylaşır.","<b>Masal kalıbı:</b> <span class='fa'>بر وار ایمش، بر یوق ایمش</span> «bir var imiş, bir yok imiş» — duyulan geçmiş (-miş) masalın dilidir.","<b>Sırada:</b> Bölüm III'te Arapça kelimelerin yazılışına geçeceksin."],
ornekler=C("""
كتابلرمزدن|kitaplarımızdan|
باغچه‌سنده|bahçesinde|
كلدیكنده|geldiğinde|
یازمشدی|yazmıştı|
اوقویه‌جقلر|okuyacaklar|
اكمكجیلرڭ|ekmekçilerin|
قورقممق|korkmamak|
واردر|vardır|
مكتوبڭ ایچنده بر ماصال واردی.|Mektubun içinde bir masal vardı.
هر ایشڭ زمانی واردر.|Her işin zamanı vardır.""")),
bosluk=bosluk("""
ننه‌دن بر مكتوب ___.|كلدی|كلتی|كلدیلر|Nineden bir mektup geldi.
مكتوبڭ ___ بر ماصال واردی.|ایچنده|ایچینده|ایچده|Mektubun içinde bir masal vardı.
قرنجه یاز بویونجه ___.|چالیشیردی|چالیشردی|چالیشیرتی|Karınca yaz boyunca çalışırdı.
سرچه ___ شرقی سویلردی.|ایسه|ایسا|اسه|Serçe ise şarkı söylerdi.
هر ایشڭ زمانی ___.|واردر|وارتر|واردیر|Her işin zamanı vardır.
«قرنجه قارداش، كل ___!»|اوینایالم|اوینایالیم|اوینادم|«Karınca kardeş, gel oynayalım!»
قیش كلدی، هر یر قارله ___.|اورتولدی|اورتولتی|اورتیلدیلر|Kış geldi, her yer karla örtüldü.
«یاز بویونجه اوینادم، هیچ بر شی ___.»|طوپلامدم|طوپلامه‌دم|طوپلادم|«Yaz boyunca oynadım, hiç bir şey toplamadım.»"""),
secim=secim("""
كتابلرمزدن|كتابلریمیزدن|Araya giren ünlüler yazılmaz.|«Kitaplarımızdan» hangisi?
باغچه‌سنده|باغچه‌سیده|3. kişiden sonra hâl ekine n girer.|«Bahçesinde» hangisi?
اكمكجیلرڭ|اكمكچیلرڭ|Meslek eki «çi» okunsa da cim ile yazılır.|«Ekmekçilerin» hangisi?
یازمشدی|یازمشتی|-mıştı'da dal yazılır.|«Yazmıştı» hangisi?
آله‌جق|آلاجاق|Gelecek ekinin a'sı he ile: ـه‌جق.|«Alacak» hangisi?
قورقممق|قورقمه‌مق|Olumsuzluk ekine ek gelince he düşer.|«Korkmamak» hangisi?
واردر|وارتر|-dır eki hep ـدر.|«Vardır» hangisi?
بڭا|بنه|«Bana» düzensizdir: بڭا.|«Bana» hangisi?"""),
diyaloglar=[dict(baslik="Nineden Mektup",durum="Köydeki Nine'den bir mektup geldi; Ali rik'a ile yazılmış mektubu ailesine okuyor.",kisiler={"Ayşe":2,"Ali":1,"Fatma Hanım":4},satirlar=D("""
Ayşe|علی، ننه‌دن مكتوب كلمش!|Ali, nineden mektup gelmiş!
Ali|ویر، بن اوقویه‌یم. رقعه ایله یازیلمش.|Ver, ben okuyayım. Rik'a ile yazılmış.
Fatma Hanım|ننه‌ڭز نه یازمش؟|Nineniz ne yazmış?
Ali|«یاورولرم، سزی چوق اوزلدم» دییور.|«Yavrularım, sizi çok özledim» diyor.
Ayşe|باشقه نه وار؟|Başka ne var?
Ali|بر ده ماصال یازمش: «قرنجه ایله سرچه».|Bir de masal yazmış: «Karınca ile Serçe».
Fatma Hanım|اوقو باقالم، بز ده دیڭله‌یه‌لم.|Oku bakalım, biz de dinleyelim.
Ali|«بر وار ایمش، بر یوق ایمش…»|«Bir var imiş, bir yok imiş…»
Ayşe|سرچه یاز بویونجه اوینامش، دكل می؟|Serçe yaz boyunca oynamış, değil mi?
Ali|اوت، قیشین آچ قالمش. قرنجه اوڭا آجیمش.|Evet, kışın aç kalmış. Karınca ona acımış.
Fatma Hanım|ماصالڭ عبرتی نه ایمش؟|Masalın ibreti ne imiş?
Ali|«هر ایشڭ زمانی واردر!»|«Her işin zamanı vardır!»"""))],
esle=esle("""
مكتوب كیمدن كلمش؟|ننه‌دن.
ماصالڭ آدی نه؟|قرنجه ایله سرچه.
قرنجه یاز بویونجه نه یاپدی؟|بغدای طاشیدی.
سرچه یاز بویونجه نه یاپدی؟|شرقی سویله‌دی.
قیشین سرچه‌یه نه اولدی؟|آچ قالدی.
ماصالڭ عبرتی نه؟|هر ایشڭ زمانی واردر."""),
okuma=dict(baslik="اكلری آییره‌رق اوقومق",baslikTr="Ekleri Ayırarak Okumak",paragraflar=P("""
اوزون بر كلمه‌یی اوقومق ایچون اول كوكی بول. صوكره اكلری صیره ایله آییر: كتابلرمزدن = كتاب، لر، مز، دن.|Uzun bir kelimeyi okumak için evvel kökü bul. Sonra ekleri sıra ile ayır: kitaplarımızdan = kitap, lar, ımız, dan.
آراده‌كی سسلیلر چوغی زمان یازیلماز؛ بونی اوقویان كیمسه سویلر. ها ایله بیتن كلمه‌لرده اك آیری دورر: باغچه‌سنده، ننه‌دن.|Aradaki sesliler çoğu zaman yazılmaz; bunu okuyan kimse söyler. He ile biten kelimelerde ek ayrı durur: bahçesinde, nineden.
فعللرده كوكدن صوكره زمان، صوكره كیشی اكی كلیر: یاز، مش، دی = یازمشدی؛ اوقو، یه‌جق، لر = اوقویه‌جقلر.|Fiillerde kökten sonra zaman, sonra kişi eki gelir: yaz, mış, tı = yazmıştı; oku, yacak, lar = okuyacaklar."""),
sorular=Q("""
اوزون بر كلمه‌ده اول نه بولونور؟|Uzun bir kelimede evvel ne bulunur?|كوك|صوڭ اك|ایلك حرف
«كتابلرمزدن» ده قاچ اك وار؟|«Kitaplarımızdan»da kaç ek var?|اوچ|ایكی|درت
ها ایله بیتن كلمه‌ده اك ناصل دورر؟|He ile biten kelimede ek nasıl durur?|آیری|بیتیشیك|یازیلماز
«یازمشدی» ده كوك هانكیسی؟|«Yazmıştı»da kök hangisi?|یاز|مش|دی
«اوقویه‌جقلر» ده «لر» نه بیلدیریر؟|«Okuyacaklar»da «lar» ne bildirir?|كیشی|زمان|اولومسزلق""")),
kur=kur("""
Nineden bir mektup geldi.|ننه‌دن بر مكتوب كلدی.|ننه‌یه كیتدی
Mektubun içinde bir masal vardı.|مكتوبڭ ایچنده بر ماصال واردی.|یوقدی شعر
Karınca yaz boyunca çalışırdı.|قرنجه یاز بویونجه چالیشیردی.|قیش اویناردی
Her işin zamanı vardır.|هر ایشڭ زمانی واردر.|یوقدر یری"""),
kelimeler=kelime("""
ماصال|masal|masal|isim|Arapça|«بر وار ایمش» دیه باشلایان حكایه|«bir var imiş» diye başlayan hikâye|مكتوبڭ ایچنده بر ماصال واردی.|Mektubun içinde bir masal vardı.||ماصال ماصالی ماصالڭ
قرنجه|karınca|karınca|isim|Türkçe|چالیشقانلغیله بیلینن كوچك بوجك|çalışkanlığıyla bilinen küçük böcek|قرنجه یاز بویونجه چالیشیردی.|Karınca yaz boyunca çalışırdı.||قرنجه قرنجه‌نڭ
شن|şen|neşeli|sıfat|Türkçe|سوینجلی، كولر یوزلی|sevinçli, güler yüzlü|بر اورمانده شن بر سرچه یاشارمش.|Bir ormanda şen bir serçe yaşarmış.||شن
بغدای|buğday|buğday|isim|Türkçe|اونی اكمك اولان دانه|unu ekmek olan dane|قرنجه بغدای دانه‌لری طاشیردی.|Karınca buğday daneleri taşırdı.||بغدای
دانه|dane|tane|isim|Farsça|اوفاق یووارلاق پارچه|ufak yuvarlak parça|انبارندن بر آووچ دانه ویردی.|Ambarından bir avuç dane verdi.||دانه دانه‌لری
یووا|yuva|yuva|isim|Türkçe|حیوانلرڭ یاشادیغی یر|hayvanların yaşadığı yer|قرنجه‌نڭ یوواسنه كلدی.|Karıncanın yuvasına geldi.||یووا یوواسنه یوواسنده‌كی
انبار|ambar|ambar|isim|Farsça|ذخیره صاقلانان یر|zahire saklanan yer|دانه‌لری انباره دیزردی.|Daneleri ambara dizerdi.||انبار انباره انبارندن
ذخیره|zahire|zahire|isim|Arapça|قیش ایچون صاقلانان یییجك|kış için saklanan yiyecek|قیش ایچون ذخیره طوپلامق لازم.|Kış için zahire toplamak lâzım.||ذخیره
شرقی|şarkı|şarkı|isim|Farsça|سسله سویلنن كوزل سوز|sesle söylenen güzel söz|سرچه شرقیلر شاقیردی.|Serçe şarkılar şakırdı.||شرقی شرقیلر
آچلق|açlık|açlık|isim|Türkçe|آچ اولمه حالی|aç olma hâli|آچلقدن اوچه‌جق حالی یوقدی.|Açlıktan uçacak hâli yoktu.||آچلق آچلقدن
آچ|aç|aç|sıfat|Türkçe|قارنی بوش اولان|karnı boş olan|سرچه آچ قالدی.|Serçe aç kaldı.||آچ
پیشمان|pişman|pişman|sıfat|Farsça|یاپدیغی ایشه اوزولن|yaptığı işe üzülen|شمدی چوق پیشمانم.|Şimdi çok pişmanım.||پیشمان پیشمانم
عبرت|ibret|ibret|isim|Arapça|بر واقعه‌دن چیقاریلان درس|bir vak'adan çıkarılan ders|بو ماصالڭ عبرتی بودر.|Bu masalın ibreti budur.||عبرت عبرتی
یاردیم|yardım|yardım|isim|Türkçe|بر كیمسه‌نڭ ایشنه ال اوزاتمه|bir kimsenin işine el uzatma|بڭا یاردیم ایت!|Bana yardım et!||یاردیم
اوكود|öğüt|öğüt|isim|Türkçe|ایو یولی كوسترن سوز|iyi yolu gösteren söz|بو اوكودی اونوتمه.|Bu öğüdü unutma.||اوكود اوكودی
آووچ|avuç|avuç|isim|Türkçe|الڭ ایچی|elin içi|بر آووچ دانه ویردی.|Bir avuç dane verdi.||آووچ
اوینامق|oynamak|oynamak|fiil|Türkçe|اكلنمك ایچون بر شی یاپمق|eğlenmek için bir şey yapmak|یاز بویونجه اوینادم.|Yaz boyunca oynadım.||اوینامق اوینادم اوینایالم اوینا
آجیمق|acımak|acımak|fiil|Türkçe|بر كیمسه‌نڭ حالنه اوزولمك|bir kimsenin hâline üzülmek|قرنجه سرچه‌یه آجیدی.|Karınca serçeye acıdı.||آجیمق آجیدی
اوصانمق|usanmak|usanmak|fiil|Türkçe|بر ایشدن بیقمق|bir işten bıkmak|فقط اوصانمه.|Fakat usanma.||اوصانمق اوصانمه
شاقیمق|şakımak|şakımak|fiil|Türkçe|قوش ایچون: كوزل سسله اوتمك|kuş için: güzel sesle ötmek|سرچه شرقیلر شاقیردی.|Serçe şarkılar şakırdı.||شاقیمق شاقیردی"""),
hikaye=dict(baslik="قرنجه ایله سرچه",baslikTr="Karınca ile Serçe",paragraflar=P("""
بر وار ایمش، بر یوق ایمش. بر اورمانده چالیشقان بر قرنجه ایله شن بر سرچه یاشارمش.|Bir var imiş, bir yok imiş. Bir ormanda çalışkan bir karınca ile şen bir serçe yaşarmış.
یاز بویونجه قرنجه بغدای دانه‌لری طاشیردی. اونلری یوواسنده‌كی انباره دیزردی. سرچه ایسه دالدن داله اوچار، شرقیلر شاقیردی.|Yaz boyunca karınca buğday daneleri taşırdı. Onları yuvasındaki ambara dizerdi. Serçe ise daldan dala uçar, şarkılar şakırdı.
«قرنجه قارداش، كل اوینایالم! هوا بو قدر كوزل ایكن چالیشیلیر می؟» دیردی. قرنجه: «قیش ایچون ذخیره طوپلامق لازم» دیردی.|«Karınca kardeş, gel oynayalım! Hava bu kadar güzel iken çalışılır mı?» derdi. Karınca: «Kış için zahire toplamak lâzım» derdi.
قیش كلدی، هر یر قارله اورتولدی. سرچه آچ قالدی؛ آچلقدن اوچه‌جق حالی یوقدی. قرنجه‌نڭ یوواسنه كلدی و قاپیسنی چالدی.|Kış geldi, her yer karla örtüldü. Serçe aç kaldı; açlıktan uçacak hâli yoktu. Karıncanın yuvasına geldi ve kapısını çaldı.
«قرنجه قارداش، بڭا یاردیم ایت! یاز بویونجه اوینادم، هیچ بر شی طوپلامدم. شمدی چوق پیشمانم» دیدی.|«Karınca kardeş, bana yardım et! Yaz boyunca oynadım, hiç bir şey toplamadım. Şimdi çok pişmanım» dedi.
قرنجه سرچه‌یه آجیدی. انبارندن بر آووچ دانه ویردی: «آل، بو قیشی كچیر. فقط بو اوكودی اونوتمه: هر ایشڭ زمانی واردر.»|Karınca serçeye acıdı. Ambarından bir avuç dane verdi: «Al, bu kışı geçir. Fakat bu öğüdü unutma: Her işin zamanı vardır.»
علی ننه‌نڭ مكتوبنده‌كی ماصالی بیتیرنجه كولدی: «بن ده قرنجه كبی چالیشیرم، فقط سرچه كبی ده شرقی سویلرم!» مكتوبڭ صوكنده ننه یازمشدی: «هم چالیش، هم اوینا؛ فقط اوصانمه. بو ماصالڭ عبرتی بودر.»|Ali ninenin mektubundaki masalı bitirince güldü: «Ben de karınca gibi çalışırım, fakat serçe gibi de şarkı söylerim!» Mektubun sonunda Nine yazmıştı: «Hem çalış, hem oyna; fakat usanma. Bu masalın ibreti budur.»"""),
sorular=Q("""
ماصالده كیملر یاشارمش؟|Masalda kimler yaşarmış?|بر قرنجه ایله بر سرچه|ایكی قوش|بر كدی ایله بر كوپك
قرنجه یاز بویونجه نه یاپاردی؟|Karınca yaz boyunca ne yapardı?|بغدای دانه‌لری طاشیردی|شرقی سویلردی|اویوردی
سرچه قرنجه‌یه نه دیردی؟|Serçe karıncaya ne derdi?|كل اوینایالم|كل چالیشالم|كل یییه‌لم
قیش كلنجه سرچه‌یه نه اولدی؟|Kış gelince serçeye ne oldu?|آچ قالدی|خسته اولدی|اوزاغه اوچدی
سرچه قرنجه‌دن نه ایستدی؟|Serçe karıncadan ne istedi?|یاردیم|بر یووا|بر شرقی
قرنجه سرچه‌یه نه ویردی؟|Karınca serçeye ne verdi?|بر آووچ دانه|بر بالق|هیچ بر شی
ماصالڭ عبرتی نه‌در؟|Masalın ibreti nedir?|هر ایشڭ زمانی واردر|هیچ چالیشمه|هپ اوینا"""),
ozet=dict(tr="Yazın çalışan karınca ambarını doldurdu, oynayan serçe kışın aç kaldı; karınca ona acıyıp dane verdi ve «Her işin zamanı vardır» öğüdünü verdi.",parca="قرنجه یاز بویونجه چالیشدی، سرچه قیشین آچ قالدی.".split(),sahte=["اویودی","طوق"])))
yaz(U)
