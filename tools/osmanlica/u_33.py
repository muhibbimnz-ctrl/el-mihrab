# Ünite 33 (Bölüm III, 11) — Arapça Terkipler ve Kalıp İfadeler.
# Kaynaklar: Ankara Üniv. açık ders 67068 «Arapça İzafet»: Arapça tamlamada önce tamlanan (muzâf/mevsûf), sonra tamlayan gelir;
#  tamlayanın başında harf-i ta'rîf olur; tamlananın son harfi çoğu zaman ötreli okunur: دارالفنون dârü'l-fünûn, امیرالمؤمنین
#  emîrü'l-mü'minîn, دارالسعاده dârü's-saâde; sıfat tamlaması yapıca aynıdır.
#  İÜ AUZEF «Osmanlı Türkçesi» 6. ünite, kalıp ifadeler: بالعكس bi'l-aks, بالفعل bi'l-fi'l, بالطبع bi't-tab', بالخاصه bi'l-hâssa,
#  بالجمله bi'l-cümle; الی آخره ilâ âhirihi; علی العموم ale'l-umûm, علی الخصوص ale'l-husûs; فی الحال fi'l-hâl, فی الحقیقه fi'l-hakîka;
#  كذا kezâ, كذلك kezâlik; مع هذا maa hâzâ, مع الاسف maa'l-esef; من بعد min-ba'd, بعده ba'dehû; مشار الیه müşârün ileyh.
#  Uygulama notu: iki kelimeli kalıplar (فی‌الحال gibi) okunuş eşleşmesi için yarım boşlukla (ZWNJ) tek kelime yazıldı; basılı
#  metinlerde çoğu zaman araları boşluklu ya da bitişik görülür. Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-33",
giris=dict(baslik="Arapça Kalıplar",cumleler=C("""
عربی تركیبده اول مضاف، صوكره مضاف‌الیه كلیر.|Arabî terkîbde evvel muzâf, sonra muzâf-ileyh gelir.|Arapça tamlamada önce tamlanan (muzâf), sonra tamlayan (muzâf-ileyh) gelir.
دارالفنون فنلرڭ اوی دیمكدر.|Dârü'l-fünûn fenlerin evi demektir.|Darülfünun fenlerin evi, yani üniversite demektir.
عثمانلیجه‌ده بر چوق عربی قالب سوز واردر.|Osmanlıcada bir çok Arabî kalıp söz vardır.|Osmanlıcada birçok Arapça kalıp söz vardır.
فی‌الحال، بالعكس، مع‌الاسف بونلردندر.|Fi'l-hâl, bi'l-aks, maa'l-esef bunlardandır.
بو سوزلر هپ عینی معناده قوللانیلیر.|Bu sözler hep aynı mânâda kullanılır.|Bu sözler hep aynı anlamda kullanılır.
آقشام كمال بك علی‌یه اسكی بر وثیقه اوقوتدی.|Akşam Kemal Bey Ali'ye eski bir vesîka okuttu.|Akşam Kemal Bey Ali'ye eski bir belge okuttu.""")),
gramer=dict(baslik="Arapça Terkipler ve Kalıp İfadeler",
aciklama="<p><b>Arapça isim tamlaması:</b> Önce tamlanan, sonra tamlayan gelir; tamlayan çoğu zaman <span class='fa'>ال</span> alır. Tamlananın sonu ötre ile (-ü) okunur ve harf-i ta'rîfin elifi okunmaz: <span class='fa'>دارالفنون</span> dârü'l-fünûn (fenler evi, üniversite), <span class='fa'>دارالسعاده</span> dârü's-saâde (saadet evi), <span class='fa'>امیرالمؤمنین</span> emîrü'l-mü'minîn (mü'minlerin emîri). Şemsî harften önce lam okunmaz (25. ünite): dârü's-saâde.</p><p><b>Arapça sıfat tamlaması</b> da aynı yapıdadır; bu kez ikinci kelime sıfattır: <span class='fa'>البلدة الطیبه</span> el-beldetü't-tayyibe (güzel şehir).</p><p><b>Kalıp ifadeler:</b> Bir harf-i cer (<span class='fa'>ب</span> ile, <span class='fa'>فی</span> içinde, <span class='fa'>علی</span> üzere, <span class='fa'>مع</span> beraber, <span class='fa'>من</span> -den, <span class='fa'>الی</span> -e) ile başlayan, Osmanlıcaya kalıp hâlinde geçmiş sözlerdir: <span class='fa'>بالعكس</span> bi'l-aks (tersine), <span class='fa'>فی‌الحال</span> fi'l-hâl (hemen), <span class='fa'>علی‌العموم</span> ale'l-umûm (genellikle), <span class='fa'>مع‌الاسف</span> maa'l-esef (ne yazık ki), <span class='fa'>من‌بعد</span> min-ba'd (bundan sonra).</p>",
tablolar=[dict(baslik="Harf-i cerle kalıplar",satirlar=[["Harf","Anlam","Örnek"],["ب","ile","بالعكس bi'l-aks · بالفعل bi'l-fi'l · بالطبع bi't-tab'"],["فی","içinde","فی‌الحال fi'l-hâl · فی‌الحقیقه fi'l-hakîka"],["علی","üzere","علی‌العموم ale'l-umûm · علی‌الخصوص ale'l-husûs"],["مع","ile beraber","مع‌هذا maa-hâzâ · مع‌الاسف maa'l-esef"],["من","-den","من‌بعد min-ba'd"],["الی","-e","الی‌آخره ilâ-âhirihi"],["ك","gibi","كذا kezâ · كذلك kezâlik"]]),
 dict(baslik="Arapça tamlama",satirlar=[["Tamlama","Okunuş","Anlam"],["دارالفنون","dârü'l-fünûn","üniversite"],["دارالسعاده","dârü's-saâde","saadet evi"],["امیرالمؤمنین","emîrü'l-mü'minîn","mü'minlerin emîri"]])],
kartBaslik="Yeni bilgiler (dokun, dinle)",
kartlar=[["فی‌الحال","hemen","fi'l-hâl"],["بالعكس","tersine","bi'l-aks"],["مع‌الاسف","ne yazık ki","maa'l-esef"],["علی‌العموم","genellikle","ale'l-umûm"],["الی‌آخره","vesaire","ilâ-âhirihi"],["دارالفنون","üniversite","dârü'l-fünûn"]],
notlar=["<b>Kısaltma:</b> <span class='fa'>الی آخره</span> metinlerde çoğu zaman <span class='fa'>الخ</span> diye kısaltılır (ilh).","<b>Tanıma yolu:</b> Kelime <span class='fa'>بال</span>، <span class='fa'>فی ال</span>، <span class='fa'>علی ال</span> ile başlıyorsa büyük ihtimalle bir Arapça kalıp ifadedir.","<b>Yazımda:</b> Bu derste iki kelimeli kalıplar yarım boşlukla tek kelime gibi yazıldı; eski baskılarda araları boşluklu da görülür."],
ornekler=C("""
بالعكس|bi'l-aks|
بالفعل|bi'l-fi'l|
بالطبع|bi't-tab'|
فی‌الحال|fi'l-hâl|
علی‌العموم|ale'l-umûm|
مع‌الاسف|maa'l-esef|
كذلك|kezâlik|
من‌بعد|min-ba'd|
دارالفنون|dârü'l-fünûn|
امیرالمؤمنین|emîrü'l-mü'minîn|""")),
bosluk=bosluk("""
خبر كلنجه ___ یوله چیقدی.|فی‌الحال|مع‌الاسف|بالعكس|Haber gelince fi'l-hâl yola çıktı.
بن صیجاق دیدم، او ___ صوغوق دیدی.|بالعكس|بالطبع|كذلك|Ben sıcak dedim, o bi'l-aks soğuk dedi.
___ بو كتاب بولونمادی.|مع‌الاسف|بالفعل|من‌بعد|Maa'l-esef bu kitap bulunmadı.
بو مكتبده طلبه ___ چالیشقاندر.|علی‌العموم|الی‌آخره|بعده|Bu mektepte talebe ale'l-umûm çalışkandır.
كتاب، قلم، دفتر ___ آلدی.|الی‌آخره|فی‌الحقیقه|كذا|Kitap, kalem, defter ilâ-âhirihi aldı.
___ دقت ایده‌جكم.|من‌بعد|بعده|بالخاصه|Min-ba'd dikkat edeceğim.
اوغلی ___ ده اوقویور.|دارالفنون|دارالسعاده|امیرالمؤمنین|Oğlu dârü'l-fünûnda okuyor.
علی چالیشقاندر؛ حسن ___.|كذلك|بالعكس|مع‌الاسف|Ali çalışkandır; Hasan kezâlik."""),
secim=secim("""
بالطبع|طبعاً بال|Bi't-tab': elbette, doğal olarak.|«Elbette» anlamındaki kalıp hangisi?
فی‌الحقیقه|حقیقت‌فی|Fi'l-hakîka: gerçekte.|«Gerçekte» hangisi?
علی‌الخصوص|خصوص‌علی|Ale'l-husûs: özellikle.|«Özellikle» hangisi?
بالخاصه|خاصه‌بال|Bi'l-hâssa: bilhassa.|«Bilhassa» hangisi?
بالجمله|جمله‌بال|Bi'l-cümle: hepsi birden.|«Bilcümle» hangisi?
مشارالیه|الیه‌مشار|Müşârün-ileyh: adı geçen.|«Adı geçen» hangisi?
دارالسعاده|سعاده‌دار|Önce tamlanan, sonra tamlayan.|«Dârü's-saâde» hangisi?
بعده|قبله|Ba'dehû: ondan sonra.|«Ondan sonra» hangisi?"""),
diyaloglar=[dict(baslik="Eski Bir Vesîka",durum="Kemal Bey Ali'ye eski bir belge okutuyor; Ahmed Efendi de dinliyor.",kisiler={"Kemal Bey":3,"Ali":1,"Ahmed Efendi":4},satirlar=D("""
Kemal Bey|بو وثیقه‌ده عربی قالبلر چوق. اوقو باقه‌لم.|Bu vesîkada Arabî kalıplar çok. Oku bakalım.|Bu belgede Arapça kalıplar çok. Oku bakalım.
Ali|«مشارالیه افندی فی‌الحال كلسون.»|«Müşârün-ileyh Efendi fi'l-hâl gelsün.»|«Adı geçen efendi hemen gelsin.»
Kemal Bey|آفرین. مشارالیه، آدی كچن دیمكدر.|Aferin. Müşârün-ileyh, adı geçen demektir.
Ali|فی‌الحال ده همن دیمك، دكل می؟|Fi'l-hâl de hemen demek, değil mi?
Kemal Bey|اوت. دوام ایت.|Evet. Devâm et.
Ali|«مع‌الاسف كلمدی؛ بعده بر مكتوب كوندردی.»|«Maa'l-esef gelmedi; ba'dehû bir mektûb gönderdi.»|«Ne yazık ki gelmedi; ondan sonra bir mektup gönderdi.»
Ahmed Efendi|مع‌الاسف تأسف بیلدیریر، بعده صوكره دیمكدر.|Maa'l-esef teessüf bildirir, ba'dehû sonra demektir.
Kemal Bey|بو كلمه‌یی ده اوقو: دارالفنون.|Bu kelimeyi de oku: dârü'l-fünûn.
Ali|دارالفنون. فنلرڭ اوی!|Dârü'l-fünûn. Fenlerin evi!
Kemal Bey|بالطبع. اوغلم اوراده اوقودی.|Bi't-tab'. Oğlum orada okudu.|Elbette. Oğlum orada okudu.
Ali|من‌بعد بو قالبلری ازبرله‌یه‌جكم.|Min-ba'd bu kalıpları ezberleyeceğim.|Bundan sonra bu kalıpları ezberleyeceğim.
Kemal Bey|بالعكس، ازبرلمه؛ اوقودقجه كندیلكندن اوكرنیرسڭ.|Bi'l-aks, ezberleme; okudukça kendiliğinden öğrenirsin.|Tersine, ezberleme; okudukça kendiliğinden öğrenirsin."""))],
esle=esle("""
فی‌الحال|همن
بالعكس|ترسینه
مع‌الاسف|نه یازیق كه
علی‌العموم|چوغی زمان
من‌بعد|بوندن صوكره
دارالفنون|فنلرڭ اوی"""),
okuma=dict(baslik="عربی تركیبلر",baslikTr="Arapça Terkipler",paragraflar=P("""
عربی اسم تركیبنده اول مضاف، صوكره مضاف‌الیه كلیر. مضاف‌الیه چوغی زمان ال آلیر: دارالفنون، دارالسعاده، امیرالمؤمنین.|Arabî isim terkîbinde evvel muzâf, sonra muzâf-ileyh gelir. Muzâf-ileyh çoğu zaman el alır: dârü'l-fünûn, dârü's-saâde, emîrü'l-mü'minîn.|Arapça isim tamlamasında önce tamlanan (muzâf), sonra tamlayan (muzâf-ileyh) gelir. Tamlayan çoğu zaman «el» alır: dârü'l-fünûn, dârü's-saâde, emîrü'l-mü'minîn.
عثمانلیجه‌ده حرف جر ایله باشلایان قالب سوزلر چوقدر: بالعكس، بالفعل، بالطبع، فی‌الحال، فی‌الحقیقه، علی‌العموم، علی‌الخصوص.|Osmanlıcada harf-i cer ile başlayan kalıp sözler çoktur: bi'l-aks, bi'l-fi'l, bi't-tab', fi'l-hâl, fi'l-hakîka, ale'l-umûm, ale'l-husûs.
بونلر جمله‌نڭ ایچنده برر كلمه كبی قوللانیلیر: «مع‌الاسف كلمدی»، «من‌بعد دقت ایت»، «علی كلدی، حسن كذلك».|Bunlar cümlenin içinde birer kelime gibi kullanılır: «Maa'l-esef gelmedi», «Min-ba'd dikkat et», «Ali geldi, Hasan kezâlik»."""),
sorular=Q("""
عربی تركیبده اول هانكیسی كلیر؟|Arabî terkîbde evvel hangisi gelir?|مضاف|مضاف‌الیه|صفت
دارالفنون نه دیمكدر؟|Dârü'l-fünûn ne demektir?|فنلرڭ اوی|سعادت اوی|بر مسجد
فی‌الحال نه دیمكدر؟|Fi'l-hâl ne demektir?|همن|صوكره|ترسینه
مع‌الاسف نه بیلدیریر؟|Maa'l-esef ne bildirir?|تأسف|سوینج|امر
كذلك نه دیمكدر؟|Kezâlik ne demektir?|بویله‌جه، اویله|ترسینه|همن""")),
kur=kur("""
Fi'l-hâl yola çıktı.|فی‌الحال یوله چیقدی.|مع‌الاسف كلدی
Maa'l-esef gelmedi.|مع‌الاسف كلمدی.|فی‌الحال كیتدی
Oğlu dârü'l-fünûnda okudu.|اوغلی دارالفنونده اوقودی.|مكتبده یازدی
Min-ba'd dikkat edeceğim.|من‌بعد دقت ایده‌جكم.|بعده اونوته‌جغم"""),
kelimeler=kelime("""
بالعكس|bi'l-aks|tersine|zarf|Arapça|ترسینه|tersine|بالعكس، او حقلیدر.|Bi'l-aks, o haklıdır.|Tersine, o haklıdır.|بالعكس
بالفعل|bi'l-fi'l|fiilen|zarf|Arapça|كرچكدن یاپه‌رق|gerçekten yaparak|بالفعل چالیشدی.|Bi'l-fi'l çalıştı.|Fiilen çalıştı.|بالفعل
بالطبع|bi't-tab'|elbette|zarf|Arapça|البته|elbette|بالطبع كله‌جكم.|Bi't-tab' geleceğim.|Elbette geleceğim.|بالطبع
بالخاصه|bi'l-hâssa|özellikle|zarf|Arapça|اوزللكله|özellikle|بالخاصه بو كتابی اوقو.|Bi'l-hâssa bu kitabı oku.|Özellikle bu kitabı oku.|بالخاصه
بالجمله|bi'l-cümle|hepsi birden|zarf|Arapça|هپسی بردن|hepsi birden|بالجمله حاضرین.|Bi'l-cümle hâzırîn.|Orada bulunanların hepsi.|بالجمله
كذا|kezâ|aynı şekilde|zarf|Arapça|اویله‌جه|öylece|علی كلدی، حسن كذا.|Ali geldi, Hasan kezâ.|Ali geldi, Hasan da.|كذا
كذلك|kezâlik|böylece, keza|zarf|Arapça|بویله‌جه|böylece|حسن كذلك.|Hasan kezâlik.|Hasan da öyle.|كذلك
مع‌هذا|maa-hâzâ|bununla beraber|zarf|Arapça|بونكله برابر|bununla beraber|مع‌هذا كلدی.|Maa-hâzâ geldi.|Bununla beraber geldi.|مع‌هذا
مع‌الاسف|maa'l-esef|ne yazık ki|zarf|Arapça|نه یازیق كه|ne yazık ki|مع‌الاسف كلمدی.|Maa'l-esef gelmedi.|Ne yazık ki gelmedi.|مع‌الاسف
فی‌الحال|fi'l-hâl|hemen|zarf|Arapça|همن|hemen|فی‌الحال كلسون.|Fi'l-hâl gelsün.|Hemen gelsin.|فی‌الحال
فی‌الحقیقه|fi'l-hakîka|gerçekte|zarf|Arapça|كرچكده|gerçekte|فی‌الحقیقه قولایدر.|Fi'l-hakîka kolaydır.|Gerçekte kolaydır.|فی‌الحقیقه
علی‌العموم|ale'l-umûm|genellikle|zarf|Arapça|چوغی زمان|çoğu zaman|علی‌العموم چالیشقاندر.|Ale'l-umûm çalışkandır.|Genellikle çalışkandır.|علی‌العموم
علی‌الخصوص|ale'l-husûs|özellikle|zarf|Arapça|اوزللكله|özellikle|علی‌الخصوص صباحلری.|Ale'l-husûs sabahları.|Özellikle sabahları.|علی‌الخصوص
الی‌آخره|ilâ-âhirihi|vesaire|zarf|Arapça|وسائره|vesâire|كتاب، قلم الی‌آخره.|Kitap, kalem ilâ-âhirihi.|Kitap, kalem vesaire.|الی‌آخره
مشارالیه|müşârün-ileyh|adı geçen|sıfat|Arapça|آدی كچن|adı geçen|مشارالیه افندی.|Müşârün-ileyh Efendi.|Adı geçen efendi.|مشارالیه
دارالفنون|dârü'l-fünûn|üniversite|isim|Arapça|فنلرڭ اوی|fenlerin evi|دارالفنونده اوقودی.|Dârü'l-fünûnda okudu.|Üniversitede okudu.|دارالفنون دارالفنونده
دارالسعاده|dârü's-saâde|saadet evi; İstanbul|isim|Arapça|سعادت اوی|saadet evi|دارالسعاده‌یه كلدی.|Dârü's-saâdeye geldi.|İstanbul'a geldi.|دارالسعاده دارالسعاده‌یه
امیرالمؤمنین|emîrü'l-mü'minîn|mü'minlerin emîri|isim|Arapça|مؤمنلرڭ امیری|mü'minlerin emîri|امیرالمؤمنین عمر.|Emîrü'l-mü'minîn Ömer.||امیرالمؤمنین
بعده|ba'dehû|ondan sonra|zarf|Arapça|اوندن صوكره|ondan sonra|بعده بر مكتوب یازدی.|Ba'dehû bir mektûb yazdı.|Ondan sonra bir mektup yazdı.|بعده
من‌بعد|min-ba'd|bundan sonra|zarf|Arapça|بوندن صوكره|bundan sonra|من‌بعد دقت ایت.|Min-ba'd dikkat et.|Bundan sonra dikkat et.|من‌بعد"""),
hikaye=dict(baslik="اسكی بر وثیقه",baslikTr="Eski Bir Belge",paragraflar=P("""
بر آقشام كمال بك دكانه اسكی بر وثیقه كتیردی. «بونی علی اوقوسون؛ ایچنده عربی قالبلر چوق» دیدی.|Bir akşam Kemal Bey dükkâna eski bir vesîka getirdi. «Bunu Ali okusun; içinde Arabî kalıplar çok» dedi.|Bir akşam Kemal Bey dükkâna eski bir belge getirdi. «Bunu Ali okusun; içinde Arapça kalıplar çok» dedi.
علی اوقودی: «دارالسعاده‌یه كلن مشارالیه افندی فی‌الحال باب عالی‌یه كلسون.» كمال بك: «مشارالیه آدی كچن، فی‌الحال همن دیمكدر» دیدی.|Ali okudu: «Dârü's-saâdeye gelen müşârün-ileyh Efendi fi'l-hâl Bâb-ı Âlîye gelsün.» Kemal Bey: «Müşârün-ileyh adı geçen, fi'l-hâl hemen demektir» dedi.|Ali okudu: «İstanbul'a gelen adı geçen efendi hemen Babıâli'ye gelsin.» Kemal Bey: «Müşârün-ileyh adı geçen, fi'l-hâl hemen demektir» dedi.
«مع‌الاسف كلمدی؛ بعده بر مكتوب كوندردی. مكتوبده كتاب، قلم، كاغد الی‌آخره ایسته‌دی.»|«Maa'l-esef gelmedi; ba'dehû bir mektûb gönderdi. Mektûbda kitap, kalem, kâğıt ilâ-âhirihi istedi.»|«Ne yazık ki gelmedi; ondan sonra bir mektup gönderdi. Mektupta kitap, kalem, kâğıt vesaire istedi.»
احمد افندی كولدی: «فی‌الحقیقه بو وثیقه‌ده هر شی وار. علی‌العموم اسكی وثیقه‌لر بویله‌در؛ علی‌الخصوص باب عالینڭكیلر.»|Ahmed Efendi güldü: «Fi'l-hakîka bu vesîkada her şey var. Ale'l-umûm eski vesîkalar böyledir; ale'l-husûs Bâb-ı Âlînin'kiler.»|Ahmed Efendi güldü: «Gerçekte bu belgede her şey var. Genellikle eski belgeler böyledir; özellikle Babıâli'ninkiler.»
كمال بك اسكی بر تاریخ كتابی آچدی: «باق، بوراده امیرالمؤمنین عمر یازیلی. بو عربی بر تركیبدر؛ دارالفنون، دارالسعاده كذلك.»|Kemal Bey eski bir târih kitabı açtı: «Bak, burada emîrü'l-mü'minîn Ömer yazılı. Bu Arabî bir terkîbdir; dârü'l-fünûn, dârü's-saâde kezâlik.»|Kemal Bey eski bir tarih kitabı açtı: «Bak, burada emîrü'l-mü'minîn Ömer yazılı. Bu Arapça bir tamlamadır; dârü'l-fünûn, dârü's-saâde de öyle.»
«اوغلم دارالفنونده اوقودی. بالطبع اوراده بالجمله طلبه بو قالبلری بیلیردی؛ بالخاصه حقوق طلبه‌سی.»|«Oğlum dârü'l-fünûnda okudu. Bi't-tab' orada bi'l-cümle talebe bu kalıpları bilirdi; bi'l-hâssa hukûk talebesi.»|«Oğlum üniversitede okudu. Elbette orada bütün öğrenciler bu kalıpları bilirdi; özellikle hukuk öğrencileri.»
علی: «من‌بعد بونلری ازبرله‌یه‌جكم» دیدی. كمال بك: «بالعكس، اوقو؛ بالفعل اوقودقجه كندیلكندن اوكرنیرسڭ. مع‌هذا یازمق ده فائده‌لیدر» دیدی. احمد افندی ده كذا دیدی.|Ali: «Min-ba'd bunları ezberleyeceğim» dedi. Kemal Bey: «Bi'l-aks, oku; bi'l-fi'l okudukça kendiliğinden öğrenirsin. Maa-hâzâ yazmak da faydalıdır» dedi. Ahmed Efendi de kezâ dedi.|Ali: «Bundan sonra bunları ezberleyeceğim» dedi. Kemal Bey: «Tersine, oku; fiilen okudukça kendiliğinden öğrenirsin. Bununla beraber yazmak da faydalıdır» dedi. Ahmed Efendi de aynısını söyledi."""),
sorular=Q("""
وثیقه‌یی كیم كتیردی؟|Vesîkayı kim getirdi?|كمال بك|خواجه افندی|حسن
مشارالیه نه دیمكدر؟|Müşârün-ileyh ne demektir?|آدی كچن|همن|صوكره
افندی كلدی می؟|Efendi geldi mi?|خیر، بر مكتوب كوندردی|اوت، فی‌الحال كلدی|اوت، بعده كلدی
تاریخ كتابنده نه یازیلی؟|Târih kitabında ne yazılı?|امیرالمؤمنین عمر|دارالفنون|الی‌آخره
كمال بكڭ اوغلی نره‌ده اوقودی؟|Kemal Beyin oğlu nerede okudu?|دارالفنونده|مسجدده|مطبعه‌ده
كمال بك ازبره نه دیدی؟|Kemal Bey ezbere ne dedi?|بالعكس، اوقو|بالطبع، ازبرله|مع‌الاسف
بالجمله نه دیمكدر؟|Bi'l-cümle ne demektir?|هپسی بردن|همن|ترسینه"""),
ozet=dict(tr="Kemal Bey'in getirdiği eski bir belgede Ali Arapça kalıp ifadeleri ve tamlamaları okudu; Kemal Bey ezber yerine çok okumayı öğütledi.",parca="علی اسكی بر وثیقه‌ده عربی قالبلری اوقودی.".split(),sahte=["ازبرلدی","دارالفنون"])))
yaz(U)
