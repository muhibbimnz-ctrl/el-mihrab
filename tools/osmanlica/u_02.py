# Ünite 2 — Bitişen ve Bitişmeyen Harfler.
# Kaide kaynakları: Ankara Üniv. açık ders «Osmanlı Alfabesi» (yedi harf: ا د ذ ر ز ژ و; örnekler برر، ادرنه، اودن، كوز، ابه، دده، بلده)
# ve Anadolu Üniv. «Osmanlı Türkçesi» 1. ünite (bitişmeyenlere he ه de eklenir). Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
BIT="ب پ ت ث ج چ ح خ س ش ص ض ط ظ ع غ ف ق ك ل م ن ی".split();YOK="ا د ذ ر ز ژ و".split()
def sek(x): return [x,x+"ـ","ـ"+x+"ـ","ـ"+x] if x in BIT else [x,x,"ـ"+x,"ـ"+x]
U=dict(id="u-02",
giris=dict(baslik="Harfler El Ele Tutuşur",cumleler=C("""
دده كلدی.|Dede geldi.
آنه سفره‌یی حاضرلادی.|Ana sofrayı hazırladı.|Anne sofrayı hazırladı.
بابا اكمك كتیردی.|Baba ekmek getirdi.
قیز قارداشم صو ایچدی.|Kız kardeşim su içti.
هپمز سفره‌یه اوطوردق.|Hepimiz sofraya oturduk.""")),
gramer=dict(baslik="Harflerin Şekilleri: Başta, Ortada, Sonda",
aciklama="<p>Osmanlıcada harfler kelimenin içinde <b>birbirine bağlanır</b>. Bu yüzden bir harfin dört şekli olur: <b>tek</b> (yalnız), <b>başta</b>, <b>ortada</b> ve <b>sonda</b>. Çoğu harf başta ve ortada «kuyruğunu» bırakır, yalnız sonda ve tek başına tam şeklini alır: <span class='fa'>ب → بـ ـبـ ـب</span>.</p><p><b>Kaide 1.</b> Şu <b>yedi harf</b> kendinden önceki harfe bitişir, ama <b>sonraki harfe bitişmez</b>: <span class='fa'>ا د ذ ر ز ژ و</span> (elif, dal, zel, re, ze, je, vav). Kolay hatırlamak için: «baştan elif, sondan vav, arada dal-zel-re-ze-je».</p><p><b>Kaide 2.</b> Bitişmeyen bir harften sonra gelen harf, kelimenin ortasında olsa bile <b>baştaki şekliyle</b> yazılır: <span class='fa'>اودن</span> (evden) kelimesinde <span class='fa'>د</span> elif-vavdan sonra yeniden başlar.</p><p><b>Kaide 3.</b> Türkçe kelimelerin sonunda «e» ve «a» sesini gösteren <b>he</b> (<span class='fa'>ه</span>, hâ-i resmiye) de sonrasına bitişmez; ek gelince ek ayrı başlar: <span class='fa'>سفره → سفره‌یه</span> (sofraya).</p><p><b>Kaide 4.</b> Lam ile elif yan yana gelince <b>lamelif</b> denen özel bir şekil alır: <span class='fa'>ل + ا = لا</span>.</p>",
tablolar=[dict(baslik="Harflerin dört şekli (bağlanan çizgi ـ ile gösterildi)",satirlar=[["Tek","Başta","Ortada","Sonda"]]+[sek(x) for x in "ا ب ت ج ح د ر س ص ط ع ف ق ك ل م ن و ه ی".split()]),
 dict(baslik="Sonraki harfe bitişmeyen yedi harf (ve he)",satirlar=[["ا","د","ذ","ر","ز","ژ","و","ه"],["elif","dal","zel","re","ze","je","vav","he"]]),
 dict(baslik="Harflerden kelimeye",satirlar=[["Harfler","Kelime","Okunuşu"],["د + د + ه","دده","dede"],["ب + ر + ر","برر","birer"],["ا + و + د + ن","اودن","evden"],["ك + و + ز","كوز","göz"],["ا + د + ر + ن + ه","ادرنه","Edirne"],["ل + ا","لا","lâ (lamelif)"]])],
kartBaslik="Bitişmeyen harfler (dokun, dinle)",
kartlar=[["ا","elif · sonrakine bitişmez","elif"],["د","dal · sonrakine bitişmez","dal"],["ذ","zel · sonrakine bitişmez","zel"],["ر","re · sonrakine bitişmez","re"],["ز","ze · sonrakine bitişmez","ze"],["ژ","je · sonrakine bitişmez","je"],["و","vav · sonrakine bitişmez","vav"],["ه","he · kelime sonunda e/a; sonrakine bitişmez","he"],["لا","lamelif · lam ile elif","lamelif"]],
notlar=["<b>Ara boşluk mu, kelime boşluğu mu?</b> <span class='fa'>اودن</span> içindeki küçük aralıklar harflerin bitişmemesinden doğar; kelimeler arasındaki boşluk daha geniştir. Okurken bu farka dikkat et.","<b>He ile ek:</b> <span class='fa'>سفره‌یه</span>, <span class='fa'>اوطه‌ده</span> gibi yazılışlarda he'den sonra ek yeniden başlar. Bazı baskılarda ek bitişik görünmez; aynı kelimedir.","Kelime sonunda tek başına duran <span class='fa'>ی</span> ve <span class='fa'>ن</span> uzun kuyruklu, kelime içinde ise kısa dişli yazılır."],
ornekler=C("""
دده|dede|
برر|birer|
اودن|evden|
كوز|göz|
ابه|ebe|
بلده|belde|şehir, kasaba
آنه كلدی.|Ana geldi.|Anne geldi.
دده اوطه‌ده.|Dede odada.
قاپی آچیق.|Kapı açık.
پنجره‌دن باقدی.|Pencereden baktı.""")),
bosluk=bosluk("""
___ كلدی.|دده|ددة|دد|Dede geldi.
آنه ___ حاضرلادی.|سفره‌یی|سفرة‌یی|سفریی|Ana sofrayı hazırladı.
بابا ___ كتیردی.|اكمك|اكمڭ|اكمكك|Baba ekmek getirdi.
قیز قارداشم ___ ایچدی.|صو|سو|ضو|Kız kardeşim su içti.
دده ___ اوطوردی.|اوطه‌ده|اوتطه‌ده|اوضه‌ده|Dede odada oturdu.
___ آچیق.|قاپی|فاپی|قابی|Kapı açık.
___ دن باقدی.|پنجره|بنجره|پنجرة|Pencereden baktı.
هپمز سفره‌یه ___.|اوطوردق|اوطوردك|اوتوردقق|Hepimiz sofraya oturduk."""),
secim=secim("""
دده|ددی|Dal sonraki harfe bitişmez; «dede» üç ayrı parça görünür: د د ه.|«Dede» hangisi?
اودن|اودـن|Dal sonrakine bitişmediği için nun baştaki şekliyle başlar.|«Evden» hangisi?
كوز|كوـز|Vav sonrakine bitişmez; ze ayrı yazılır.|«Göz» hangisi?
برر|بـرـر|Re sonrakine bitişmez: ب + ر + ر.|«Birer» hangisi?
دیوار|دـیوار|Dal sonrakine bitişmez, ye baştaki şekliyle başlar.|«Duvar» hangisi?
لا|لـا|Lam ile elif yan yana gelince lamelif (لا) olur.|«Lâ» hangisi?
اوطه‌ده|اوطهده|He'den sonra gelen ek ayrı başlar.|«Odada» hangisi?
قارداش|قـارداش|Kaf ile elif bitişir; elif sonraki re'ye bitişmez.|«Kardeş» hangisi?"""),
diyaloglar=[dict(baslik="Akşam Sofrası",durum="Ahmed Efendi'nin evinde akşam yemeği. Dede de gelmiş.",kisiler={"Fatma Hanım":0,"Ali":1,"Dede":3,"Ayşe":2},satirlar=D("""
Fatma Hanım|سفره حاضر، كلڭ!|Sofra hazır, gelin!
Ali|كلیورز آنه.|Geliyoruz ana.|Geliyoruz anne.
Dede|علی، بوكون مكتبده نه اوكرندڭ؟|Ali, bugün mektepte ne öğrendin?
Ali|بیتیشمه‌ین حرفلری اوكرندم دده.|Bitişmeyen harfleri öğrendim dede.
Dede|قاچ تانه‌در؟|Kaç tanedir?
Ali|یدی تانه: الف، دال، ذال، را، زا، ژا، واو.|Yedi tane: elif, dal, zel, re, ze, je, vav.
Dede|آفرین! «دده» ناصل یازیلیر؟|Aferin! «Dede» nasıl yazılır?
Ali|دال، دال، ها. اوچی ده آیری.|Dal, dal, he. Üçü de ayrı.
Ayşe|بن ده یازارم!|Ben de yazarım!
Fatma Hanım|اول طعامكزی ییڭ، صوكره یازارسڭز.|Evvel yemeğinizi yiyin, sonra yazarsınız.|Önce yemeğinizi yiyin, sonra yazarsınız.
Ali|بر بارداق صو ویرر میسڭ آنه؟|Bir bardak su verir misin ana?|Bir bardak su verir misin anne?
Fatma Hanım|بویور اوغلم.|Buyur oğlum."""))],
esle=esle("""
سفره حاضر، كلڭ!|كلیورز.
قاچ تانه‌در؟|یدی تانه.
بر بارداق صو ویرر میسڭ؟|بویور.
دده نره‌ده؟|اوطه‌ده.
قاپی آچیق می؟|اوت، آچیق.
آفرین!|تشكر ایدرم."""),
okuma=dict(baslik="بیتیشن و بیتیشمه‌ین حرفلر",baslikTr="Bitişen ve Bitişmeyen Harfler",paragraflar=P("""
حرفلر كلمه‌نك ایچنده برر برر بیتیشیر. بو یوزدن بر حرفك باشده، اورته‌ده و صوكده شكلی باشقه‌در.|Harfler kelimenin içinde birer birer bitişir. Bu yüzden bir harfin başta, ortada ve sonda şekli başkadır.
یدی حرف كندیسندن صوكره كلن حرفه بیتیشمز: الف، دال، ذال، را، زا، ژا، واو.|Yedi harf kendisinden sonra gelen harfe bitişmez: elif, dal, zel, re, ze, je, vav.
بو حرفلردن صوكره كلن حرف یڭیدن باشلار. «دده» و «اودن» كلمه‌لرینه دقت ایدڭ.|Bu harflerden sonra gelen harf yeniden başlar. «Dede» ve «evden» kelimelerine dikkat edin."""),
sorular=Q("""
حرفلر كلمه‌نك ایچنده نه یاپار؟|Harfler kelimenin içinde ne yapar?|بیتیشیر|كیزله‌نیر|بویویور
قاچ حرف صوكره‌كی حرفه بیتیشمز؟|Kaç harf sonraki harfe bitişmez?|یدی|ایكی|اون
هانكیسی بیتیشمه‌ین حرفدر؟|Hangisi bitişmeyen harftir?|دال|بی|میم
بیتیشمه‌ین حرفدن صوكره كلن حرف ناصل یازیلیر؟|Bitişmeyen harften sonra gelen harf nasıl yazılır?|یڭیدن باشلار|صوكده‌كی شكلیله|یازیلماز
هانكی كلمه‌یه دقت ایتمه‌لی؟|Hangi kelimeye dikkat etmeli?|دده|قلم|كتاب""")),
kur=kur("""
Dede geldi.|دده كلدی.|كیتدی قاپی
Ana sofrayı hazırladı.|آنه سفره‌یی حاضرلادی.|اكمك اوطه‌ده
Kız kardeşim su içti.|قیز قارداشم صو ایچدی.|ییدی اوغلم
Dede odada.|دده اوطه‌ده.|قاپیده سفره"""),
kelimeler=kelime("""
بابا|baba|baba|isim|Türkçe|چوجوغك ارككی|çocuğun erkeği|بابا اكمك كتیردی.|Baba ekmek getirdi.||بابا بابام باباسی
آنه|ana|ana, anne|isim|Türkçe|چوجوغی دوغوران خانم|çocuğu doğuran hanım|آنه سفره‌یی حاضرلادی.|Ana sofrayı hazırladı.|Anne sofrayı hazırladı.|آنه آنه‌سی آنه‌م
دده|dede|dede|isim|Türkçe|بابانك یا آنه‌نك باباسی|babanın ya ananın babası|دده كلدی.|Dede geldi.||دده دده‌سی دده‌یه
اوغل|oğul|oğul, erkek evlat|isim|Türkçe|ارككی اولان چوجوق|erkeği olan çocuk|بویور اوغلم.|Buyur oğlum.||اوغل اوغلم اوغلی
قیز|kız|kız; kız evlat|isim|Türkçe|قیزی اولان چوجوق|kızı olan çocuk|قیز قارداشم كلدی.|Kız kardeşim geldi.||قیز قیزی
قارداش|kardeş|kardeş|isim|Türkçe|عینی آنه و بابادن دوغان|aynı ana ve babadan doğan|قارداشم اوطه‌ده.|Kardeşim odada.||قارداش قارداشم قارداشی
اوطه|oda|oda|isim|Türkçe|اوك بر بولمه‌سی|evin bir bölmesi|دده اوطه‌ده.|Dede odada.||اوطه اوطه‌ده اوطه‌یه
قاپی|kapı|kapı|isim|Türkçe|اوه كیریلن یر|eve girilen yer|قاپی آچیق.|Kapı açık.||قاپی قاپیدن قاپییی
پنجره|pencere|pencere|isim|Farsça|دیوارده‌كی جاملی یر|duvardaki camlı yer|پنجره‌دن باقدی.|Pencereden baktı.||پنجره پنجره‌دن پنجره‌نك
دیوار|duvar|duvar|isim|Farsça|اوطه‌یی چوین طاش یا تخته|odayı çeviren taş ya tahta|دیوارده بر ساعت وار.|Duvarda bir saat var.||دیوار دیوارده دیواره
یاتاق|yatak|yatak|isim|Türkçe|اویونان یر|uyunan yer|یاتاق اوطه‌ده.|Yatak odada.||یاتاق یاتاغه یاتاقده
سفره|sofra|sofra|isim|Arapça|طعام ییلن یر|yemek yenilen yer|سفره حاضر.|Sofra hazır.||سفره سفره‌یی سفره‌یه
اكمك|ekmek|ekmek|isim|Türkçe|اونله پیشن طعام|unla pişen yemek|اكمك صیجاق.|Ekmek sıcak.||اكمك اكمكی
صو|su|su|isim|Türkçe|ایچیلن شی|içilen şey|بر بارداق صو.|Bir bardak su.||صو صویی
طعام|taam|yemek|isim|Arapça|ییلن شی|yenilen şey|طعام حاضر.|Taam hazır.|Yemek hazır.|طعام طعامكزی طعامی
ایچمك|içmek|içmek|fiil|Türkçe|صو یا سود كبی شیلری آغزه آلمق|su ya süt gibi şeyleri ağza almak|قیز صو ایچدی.|Kız su içti.||ایچمك ایچدی ایچدیلر
ییمك|yemek|yemek (fiil)|fiil|Türkçe|طعامی آغزه آلوب یوتمق|taamı ağza alıp yutmak|اكمك ییدی.|Ekmek yedi.||ییمك ییدی ییڭ ییدیلر
اوطورمق|oturmak|oturmak|fiil|Türkçe|بر یره چوكمك|bir yere çökmek|سفره‌یه اوطوردق.|Sofraya oturduk.||اوطورمق اوطوردق اوطوردی
كلمك|gelmek|gelmek|fiil|Türkçe|بر یره یاقلاشمق|bir yere yaklaşmak|دده كلدی.|Dede geldi.||كلمك كلدی كلڭ كلیورز
آقشام|akşam|akşam|isim|Türkçe|كونك صوڭی|günün sonu|آقشام اوده‌یز.|Akşam evdeyiz.||آقشام"""),
hikaye=dict(baslik="آقشام سفره‌سی",baslikTr="Akşam Sofrası",paragraflar=P("""
آقشام اولدی. احمد افندینك اوینده هركس حاضر. دده ده كلدی، اوطه‌ده پنجره‌نك یاننده اوطوردی.|Akşam oldu. Ahmed Efendi'nin evinde herkes hazır. Dede de geldi, odada pencerenin yanında oturdu.
آنه فاطمه خانم سفره‌یی قوردی. سفره‌یه اكمك، طعام و صو قویدی.|Ana Fatma Hanım sofrayı kurdu. Sofraya ekmek, taam ve su koydu.|Anne Fatma Hanım sofrayı kurdu. Sofraya ekmek, yemek ve su koydu.
بابا احمد افندی قاپیدن كیردی. «اكمك صیجاق، طعام حاضر!» دیدی. هپسی سفره‌یه اوطوردیلر.|Baba Ahmed Efendi kapıdan girdi. «Ekmek sıcak, taam hazır!» dedi. Hepsi sofraya oturdular.
علی و قیز قارداشی عائشه طعامی ییدیلر، صو ایچدیلر. دده: «اوغلم علی، بوكون نه اوكرندڭ؟» دیدی.|Ali ve kız kardeşi Ayşe taamı yediler, su içtiler. Dede: «Oğlum Ali, bugün ne öğrendin?» dedi.
علی: «بیتیشمه‌ین حرفلری اوكرندم. "دده" كلمه‌سنده اوچ حرف آیری آیری طورر.» دیدی.|Ali: «Bitişmeyen harfleri öğrendim. "Dede" kelimesinde üç harf ayrı ayrı durur.» dedi.
دده كولدی و دیواره باقدی. دیوارده بر لوحه واردی. لوحه‌ده «لا» یازیلی ایدی. «بو نه؟» دیدی.|Dede güldü ve duvara baktı. Duvarda bir levha vardı. Levhada «lâ» yazılı idi. «Bu ne?» dedi.
علی: «لام ایله الف، یعنی لامالف!» دیدی. یمكدن صوكره قارداشلر یاتاغه كیتدیلر.|Ali: «Lam ile elif, yani lamelif!» dedi. Yemekten sonra kardeşler yatağa gittiler."""),
sorular=Q("""
دده اوطه‌ده نره‌ده اوطوردی؟|Dede odada nerede oturdu?|پنجره‌نك یاننده|قاپینك یاننده|یاتاقده
آنه سفره‌یه نه قویدی؟|Ana sofraya ne koydu?|اكمك، طعام و صو|كتاب و قلم|یالڭز صو
احمد افندی نره‌دن كیردی؟|Ahmed Efendi nereden girdi?|قاپیدن|پنجره‌دن|دیواردن
علینك قیز قارداشینك آدی نه؟|Ali'nin kız kardeşinin adı ne?|عائشه|فاطمه|زینب
«دده» كلمه‌سنده قاچ حرف وار؟|«Dede» kelimesinde kaç harf var?|اوچ|بش|ایكی
دیوارده‌كی لوحه‌ده نه یازیلی ایدی؟|Duvardaki levhada ne yazılı idi?|لا|دده|اكمك
یمكدن صوكره قارداشلر نره‌یه كیتدیلر؟|Yemekten sonra kardeşler nereye gittiler?|یاتاغه|مكتبه|چارشی‌یه"""),
ozet=dict(tr="Akşam sofrasında Ali dedesine bitişmeyen harfleri ve lamelifi anlattı.",parca="علی آقشام سفره‌سنده دده‌سنه بیتیشمه‌ین حرفلری آڭلاتدی.".split(),sahte=["صباح","پنجره‌دن"])))
yaz(U)
