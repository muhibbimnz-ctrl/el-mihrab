# Ünite 36 (Bölüm IV, 3) — Birleşik Sıfatlar.
# Kaynaklar: Ankara Üniv. açık ders 40491 (AÖF, Farsça unsurlar), birleşik sıfatlar: دلشاد dil-şâd, روسیاه rû-siyâh, سربلند ser-bülend,
#  بدبخت bed-baht, خوش‌اندام hoş-endâm, نیكخو nîk-hû, دلاور dil-âver, دلبر dil-ber, رهنما reh-nümâ, جهاندیده cihân-dîde,
#  سالخورد sâl-hurd. İÜ AUZEF 7. ünite: ـدار ile mensubiyet — خبردار haber-dâr, نامدار nâm-dâr; birleşik kelimeler.
#  U. Gürsu (dergipark article-file/158286): -kâr (günahkâr); Farsça fiillerin emir gövdeleri Türkçedeki -an/-en sıfat-fiiline
#  karşılık gelir ve isimlerin sonuna eklenerek birleşik sıfat yapar (menfaat-perest). -perver (besleyen), -bâz (oynayan) bu yolla.
#  Yazım: gef ك (كناهكار). Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-36",
giris=dict(baslik="İki Kelimeden Bir Sıfat",cumleler=C("""
فارسیده ایكی كلمه برلشه‌رك بر صفت یاپار.|Fârisîde iki kelime birleşerek bir sıfat yapar.|Farsçada iki kelime birleşerek bir sıfat yapar.
دل كوڭل، شاد سوینچلی؛ دلشاد كوڭلی سوینچلی دیمكدر.|Dil gönül, şâd sevinçli; dilşâd gönlü sevinçli demektir.
خبردار خبری اولان، نامدار آدی اولان دیمكدر.|Haberdâr haberi olan, nâmdâr adı olan demektir.|Haberdar haberi olan, namdar ünü olan demektir.
وطنپرور وطنی بسله‌ین، یعنی سون دیمكدر.|Vatanperver vatanı besleyen, yani seven demektir.
بو صفتلر عثمانلیجه‌ده چوق قوللانیلیر.|Bu sıfatlar Osmanlıcada çok kullanılır.
بایرامده علی بر جانباز سیر ایتدی.|Bayramda Ali bir cânbâz seyr etti.|Bayramda Ali bir cambaz seyretti.""")),
gramer=dict(baslik="Farsça Birleşik Sıfatlar",
aciklama="<p>Farsçada iki kelime yan yana gelip <b>tek bir sıfat</b> olur. Tamlamadan farkı: araya esre girmez, birlikte tek kelime gibi okunur.</p><p><b>İsim + sıfat:</b> <span class='fa'>دلشاد</span> dilşâd (gönlü sevinçli), <span class='fa'>روسیاه</span> rûsiyâh (yüzü kara), <span class='fa'>سربلند</span> serbülend (başı yüksek).</p><p><b>Sıfat + isim:</b> <span class='fa'>بدبخت</span> bedbaht (talihi kötü), <span class='fa'>نیكخو</span> nîkhû (iyi huylu), <span class='fa'>خوش‌اندام</span> hoşendâm (endamı güzel).</p><p><b>İsim + fiil kökü:</b> Farsça fiilin emir kökü Türkçedeki <b>-an/-en</b> gibi iş yapanı gösterir: <span class='fa'>دلبر</span> dilber (gönül alan), <span class='fa'>رهنما</span> rehnümâ (yol gösteren), <span class='fa'>وطنپرور</span> vatanperver (vatanı besleyen), <span class='fa'>جانباز</span> cânbâz (canını oynayan). Geçmiş köküyle: <span class='fa'>جهاندیده</span> cihândîde (dünya görmüş), <span class='fa'>سالخورد</span> sâlhurd (yaşlı).</p><p><b>İsim + ek gibi kullanılan kök:</b> <span class='fa'>ـدار</span> (tutan, sahip): <span class='fa'>خبردار</span> haberdâr, <span class='fa'>نامدار</span> nâmdâr, <span class='fa'>دیندار</span> dîndâr; <span class='fa'>ـكار</span> (yapan): <span class='fa'>فداكار</span> fedâkâr, <span class='fa'>كناهكار</span> günahkâr.</p>",
tablolar=[dict(baslik="Birleşik sıfat türleri",satirlar=[["Yapı","Örnek","Anlam"],["isim + sıfat","دلشاد dilşâd","gönlü sevinçli"],["sıfat + isim","بدبخت bedbaht","talihsiz"],["isim + emir kökü","رهنما rehnümâ","yol gösteren"],["isim + geçmiş kökü","جهاندیده cihândîde","dünya görmüş"],["isim + ـدار","خبردار haberdâr","haberli"],["isim + ـكار","فداكار fedâkâr","özveren"]]),
 dict(baslik="Sık kökler",satirlar=[["Kök","Anlam","Örnek"],["ـدار","tutan","نامدار nâmdâr"],["ـكار","yapan","كناهكار günahkâr"],["ـپرور","besleyen","مسافرپرور misâfirperver"],["ـباز","oynayan","جانباز cânbâz"],["ـبر","götüren","دلبر dilber"],["ـنما","gösteren","رهنما rehnümâ"]])],
kartBaslik="Yeni bilgiler (dokun, dinle)",
kartlar=[["ـدار","tutan, sahip","haberdâr"],["ـكار","yapan","fedâkâr"],["ـپرور","besleyen","vatanperver"],["ـباز","oynayan","cânbâz"],["دلبر","gönül alan","dilber"],["سربلند","başı yüksek","serbülend"]],
notlar=["<b>Tamlama mı, birleşik sıfat mı?</b> <span class='fa'>دل شاد</span> dil-i şâd (sevinçli gönül) bir tamlamadır; <span class='fa'>دلشاد</span> dilşâd (gönlü sevinçli olan kişi) bir sıfattır. Biri bir şeyi, öbürü bir kişiyi niteler.","<b>Arapça kelimeyle de olur:</b> <span class='fa'>وطنپرور</span>، <span class='fa'>مسافرپرور</span>، <span class='fa'>طرفدار</span> — ilk kelime Arapça, ikincisi Farsça."],
ornekler=C("""
دلشاد|dilşâd|
روسیاه|rûsiyâh|
سربلند|serbülend|
بدبخت|bedbaht|
دلاور|dilâver|
رهنما|rehnümâ|
جهاندیده|cihândîde|
خبردار|haberdâr|
فداكار|fedâkâr|
جانباز|cânbâz|""")),
bosluk=bosluk("""
كوڭلی سوینچلی آدم ___ در.|دلشاد|دلبر|دلاور|Gönlü sevinçli adam dilşâddır.
یول كوسترن ___ در.|رهنما|رهزن|راهب|Yol gösteren rehnümâdır.
دنیا كورمش ___ در.|جهاندیده|جهانكیر|جهاندار|Dünya görmüş cihândîdedir.
خبری اولان ___ در.|خبردار|خبركار|خبرباز|Haberi olan haberdârdır.
وطنی سون ___ در.|وطنپرور|وطندار|وطنباز|Vatanı seven vatanperverdir.
مسافری سون ___ در.|مسافرپرور|مسافركار|مسافرباز|Misafiri seven misâfirperverdir.
ایپ اوزرنده یورویه‌ن ___ در.|جانباز|جاندار|جانكار|İp üzerinde yürüyen cânbâzdır.
باشقه‌سی ایچون كندینی اونوتان ___ در.|فداكار|فدادار|فداباز|Başkası için kendini unutan fedâkârdır."""),
secim=secim("""
سربلند|بلندسر|İsim + sıfat: ser + bülend.|«Serbülend» hangisi?
بدبخت|بختبد|Sıfat + isim: bed + baht.|«Bedbaht» hangisi?
نیكخو|خونیك|Sıfat + isim: nîk + hû.|«Nîkhû» hangisi?
دلاور|آوردل|İsim + kök: dil + âver.|«Dilâver» hangisi?
نامدار|دارنام|İsim + dâr.|«Nâmdâr» hangisi?
كناهكار|كاركناه|İsim + kâr.|«Günahkâr» hangisi?
دیندار|داردین|İsim + dâr.|«Dîndâr» hangisi?
طرفدار|دارطرف|İsim + dâr.|«Taraftar» hangisi?"""),
diyaloglar=[dict(baslik="Bayram Yerinde",durum="Bayramda Ali, Hasan ve Dede bir cambaz gösterisini seyrediyor.",kisiler={"Ali":1,"Hasan":2,"Dede":5},satirlar=D("""
Hasan|باق، بر جانباز ایپ اوزرنده یورویور!|Bak, bir cânbâz ip üzerinde yürüyor!|Bak, bir cambaz ip üzerinde yürüyor!
Ali|جانباز، جانینی اوینایان دیمك؛ فارسی بر صفت.|Cânbâz, canını oynayan demek; Fârisî bir sıfat.|Cambaz, canını oynayan demek; Farsça bir sıfat.
Dede|اوت اوغلم. بو آدم دلاور بر آدمدر.|Evet oğlum. Bu adam dilâver bir adamdır.|Evet oğlum. Bu adam yürekli bir adamdır.
Hasan|دلاور ده یوركلی دیمك می؟|Dilâver de yürekli demek mi?
Dede|اوت. بن ده كنجلكمده چوق جانباز كوردم.|Evet. Ben de gençliğimde çok cânbâz gördüm.
Ali|سز جهاندیده بر آدمسڭز، دده.|Siz cihândîde bir adamsınız, dede.|Siz dünya görmüş bir adamsınız, dede.
Dede|سالخورده‌یم، اوت؛ امّا هنوز دلشادم.|Sâlhurdeyim, evet; ammâ henüz dilşâdım.|Yaşlıyım, evet; ama hâlâ gönlüm sevinçli.
Hasan|جانباز دوشمدی، سربلند اینیور!|Cânbâz düşmedi, serbülend iniyor!|Cambaz düşmedi, başı dik iniyor!
Dede|آلقیشلایڭ؛ فداكار بر صنعتكار.|Alkışlayın; fedâkâr bir san'atkâr.|Alkışlayın; özverili bir sanatçı.
Ali|بو آقشام بو صفتلری دفتره یازه‌جغم.|Bu akşam bu sıfatları deftere yazacağım.
Dede|یاز؛ امّا سن ایپه چیقمه!|Yaz; ammâ sen ipe çıkma!
Hasan|بز طرفدارز، او جانباز!|Biz tarafdârız, o cânbâz!|Biz taraftarız, o cambaz!"""))],
esle=esle("""
دلشاد|كوڭلی سوینچلی
روسیاه|یوزی قره
رهنما|یول كوسترن
جهاندیده|دنیا كورمش
خبردار|خبری اولان
جانباز|جانینی اوینایان"""),
okuma=dict(baslik="فارسی برلشیك صفتلر",baslikTr="Farsça Birleşik Sıfatlar",paragraflar=P("""
فارسیده ایكی كلمه یان یانه كلیر و بر صفت اولور: دلشاد، روسیاه، سربلند، بدبخت، نیكخو. آرایه اسره كیرمز.|Fârisîde iki kelime yan yana gelir ve bir sıfat olur: dilşâd, rûsiyâh, serbülend, bedbaht, nîkhû. Araya esre girmez.|Farsçada iki kelime yan yana gelir ve bir sıfat olur: dilşâd, rûsiyâh, serbülend, bedbaht, nîkhû. Araya esre girmez.
بر اسمه فارسی بر فعل كوكی كلیرسه یاپانی كوستریر: دلبر، رهنما، وطنپرور، مسافرپرور، جانباز. جهاندیده و سالخورد ده بویله‌در.|Bir isme Fârisî bir fiil kökü gelirse yapanı gösterir: dilber, rehnümâ, vatanperver, misâfirperver, cânbâz. Cihândîde ve sâlhurd de böyledir.|Bir isme Farsça bir fiil kökü gelirse yapanı gösterir: dilber, rehnümâ, vatanperver, misâfirperver, cânbâz. Cihândîde ve sâlhurd de böyledir.
دار و كار ده چوق قوللانیلیر: خبردار، نامدار، دیندار، طرفدار؛ فداكار، كناهكار.|Dâr ve kâr da çok kullanılır: haberdâr, nâmdâr, dîndâr, tarafdâr; fedâkâr, günahkâr.|-dâr ve -kâr da çok kullanılır: haberdâr, nâmdâr, dîndâr, taraftar; fedâkâr, günahkâr."""),
sorular=Q("""
برلشیك صفتده آرایه اسره كیرر می؟|Birleşik sıfatta araya esre girer mi?|خیر|اوت|بعضاً و ایكی كره
رهنما نه دیمكدر؟|Rehnümâ ne demektir?|یول كوسترن|یول كسن|یولجی
جهاندیده نه دیمكدر؟|Cihândîde ne demektir?|دنیا كورمش|دنیا آلان|دنیا یاپان
دار نه بیلدیریر؟|Dâr ne bildirir?|طوتان، صاحب|یاپان|بسله‌ین
فداكار نه دیمكدر؟|Fedâkâr ne demektir?|كندینی فدا ایدن|خبری اولان|آدی اولان""")),
kur=kur("""
Bu adam dilâverdir.|بو آدم دلاوردر.|بدبخت شو
Cânbâz serbülend indi.|جانباز سربلند ایندی.|روسیاه چیقدی
Dede cihândîde bir adamdır.|دده جهاندیده بر آدمدر.|سالخورد كنج
Ben haberdârım.|بن خبردارم.|نامدار سن"""),
kelimeler=kelime("""
دلشاد|dilşâd|gönlü sevinçli|sıfat|Farsça|كوڭلی سوینچلی|gönlü sevinçli|دلشاد اوه دوندی.|Dilşâd eve döndü.|Gönlü sevinçli eve döndü.|دلشاد دلشادم
روسیاه|rûsiyâh|yüzü kara|sıfat|Farsça|یوزی قره|yüzü kara|روسیاه اولمه.|Rûsiyâh olma.|Yüzü kara olma.|روسیاه
سربلند|serbülend|başı yüksek|sıfat|Farsça|باشی یوكسك|başı yüksek|سربلند ایندی.|Serbülend indi.|Başı dik indi.|سربلند
بدبخت|bedbaht|talihsiz|sıfat|Farsça|بختی كوتو|bahtı kötü|بدبخت بر آدم.|Bedbaht bir adam.|Talihsiz bir adam.|بدبخت
دلاور|dilâver|yürekli|sıfat|Farsça|یوركلی|yürekli|دلاور بر آدم.|Dilâver bir adam.|Yürekli bir adam.|دلاور
دلبر|dilber|gönül alan, güzel|sıfat|Farsça|كوڭل آلان|gönül alan|دلبر بر صدا.|Dilber bir sadâ.|Gönül alan bir ses.|دلبر
رهنما|rehnümâ|yol gösteren|sıfat|Farsça|یول كوسترن|yol gösteren|ایو بر رهنما.|İyi bir rehnümâ.|İyi bir yol gösterici.|رهنما
جهاندیده|cihândîde|dünya görmüş|sıfat|Farsça|دنیا كورمش|dünya görmüş|جهاندیده بر دده.|Cihândîde bir dede.|Dünya görmüş bir dede.|جهاندیده جهاندیده‌یم
سالخورد|sâlhurd|yaşlı|sıfat|Farsça|یاشلی|yaşlı|سالخورد بر آدم.|Sâlhurd bir adam.|Yaşlı bir adam.|سالخورد سالخورده‌یم
نیكخو|nîkhû|iyi huylu|sıfat|Farsça|ایو خویلی|iyi huylu|نیكخو بر چوجوق.|Nîkhû bir çocuk.|İyi huylu bir çocuk.|نیكخو
خبردار|haberdâr|haberli|sıfat|Farsça|خبری اولان|haberi olan|بن خبردارم.|Ben haberdârım.|Benim haberim var.|خبردار خبردارم
نامدار|nâmdâr|ünlü|sıfat|Farsça|آدی اولان|adı olan|نامدار بر جانباز.|Nâmdâr bir cânbâz.|Ünlü bir cambaz.|نامدار
فداكار|fedâkâr|özverili|sıfat|Farsça|كندینی فدا ایدن|kendini fedâ eden|فداكار بر آنه.|Fedâkâr bir anne.|Özverili bir anne.|فداكار
كناهكار|günahkâr|günahlı|sıfat|Farsça|كناهی اولان|günahı olan|كناهكار اولمه.|Günahkâr olma.||كناهكار
وطنپرور|vatanperver|vatansever|sıfat|Farsça|وطنی سون|vatanı seven|وطنپرور بر عسكر.|Vatanperver bir asker.|Vatansever bir asker.|وطنپرور
مسافرپرور|misâfirperver|konuksever|sıfat|Farsça|مسافری سون|misâfiri seven|مسافرپرور بر كوی.|Misâfirperver bir köy.|Konuksever bir köy.|مسافرپرور
جانباز|cânbâz|cambaz|isim|Farsça|جانینی اوینایان|canını oynayan|جانباز ایپده یورودی.|Cânbâz ipte yürüdü.|Cambaz ipte yürüdü.|جانباز
خوش‌اندام|hoşendâm|endamı güzel|sıfat|Farsça|بویی كوزل|boyu güzel|خوش‌اندام بر آت.|Hoşendâm bir at.|Endamı güzel bir at.|خوش‌اندام
دیندار|dîndâr|dindar|sıfat|Farsça|دینه باغلی|dîne bağlı|دیندار بر آدم.|Dîndâr bir adam.|Dindar bir adam.|دیندار
طرفدار|tarafdâr|taraftar|isim|Farsça|بر طرفی طوتان|bir tarafı tutan|بز طرفدارز.|Biz tarafdârız.|Biz taraftarız.|طرفدار طرفداریز طرفدارز طرفدارڭزز"""),
hikaye=dict(baslik="جانباز",baslikTr="Cambaz",paragraflar=P("""
بایرامده دده كویدن كلمشدی. علی ایله حسنی بایرام یرینه كوتوردی. اوراده نامدار بر جانباز واردی.|Bayramda Dede köyden gelmişti. Ali ile Hasanı bayram yerine götürdü. Orada nâmdâr bir cânbâz vardı.|Bayramda Dede köyden gelmişti. Ali ile Hasan'ı bayram yerine götürdü. Orada ünlü bir cambaz vardı.
جانباز ایپه چیقدی. هركس نفسنی طوتدی. حسن: «نه دلاور بر آدم!» دیدی. علی: «جانباز جانینی اوینایان دیمك» دیدی.|Cânbâz ipe çıktı. Herkes nefesini tuttu. Hasan: «Ne dilâver bir adam!» dedi. Ali: «Cânbâz canını oynayan demek» dedi.|Cambaz ipe çıktı. Herkes nefesini tuttu. Hasan: «Ne yürekli bir adam!» dedi. Ali: «Cambaz canını oynayan demek» dedi.
یانلرنده خوش‌اندام بر آت و نیكخو بر چوجوق واردی. چوجوق جانبازڭ اوغلی ایدی؛ دلبر بر صدا ایله شرقی سویله‌یوردی.|Yanlarında hoşendâm bir at ve nîkhû bir çocuk vardı. Çocuk cânbâzın oğlu idi; dilber bir sadâ ile şarkı söylüyordu.|Yanlarında endamı güzel bir at ve iyi huylu bir çocuk vardı. Çocuk cambazın oğluydu; gönül alan bir sesle şarkı söylüyordu.
جانباز ایپڭ صوڭنه واردی و سربلند ایندی. دده: «بن سالخورد بر آدمم، جهاندیده‌یم؛ امّا بویله‌سنی آز كوردم» دیدی.|Cânbâz ipin sonuna vardı ve serbülend indi. Dede: «Ben sâlhurd bir adamım, cihândîdeyim; ammâ böylesini az gördüm» dedi.|Cambaz ipin sonuna vardı ve başı dik indi. Dede: «Ben yaşlı bir adamım, dünya gördüm; ama böylesini az gördüm» dedi.
جانباز چوجوقلره دیدی: «بن بدبخت دكلم؛ صنعتمی سورم. امّا بو ایش فداكار اولمغی ایستر. سز اوقویڭ، دیندار و وطنپرور اولڭ.»|Cânbâz çocuklara dedi: «Ben bedbaht değilim; san'atımı severim. Ammâ bu iş fedâkâr olmayı ister. Siz okuyun, dîndâr ve vatanperver olun.»|Cambaz çocuklara dedi: «Ben talihsiz değilim; sanatımı severim. Ama bu iş özveri ister. Siz okuyun, dindar ve vatansever olun.»
دده‌نڭ كویی مسافرپرور بر كویدی؛ جانبازی ده اوراده كورمش. «بز سزڭ طرفدارڭزز» دیدی. جانباز ده خبردار اولدی و كولدی.|Dedenin köyü misâfirperver bir köydü; cânbâzı da orada görmüş. «Biz sizin tarafdârınızız» dedi. Cânbâz de haberdâr oldu ve güldü.|Dede'nin köyü konuksever bir köydü; cambazı da orada görmüş. «Biz sizin taraftarınızız» dedi. Cambaz da bunu öğrenip güldü.
آقشام علی بو صفتلری دفترینه یازدی. دده: «یاز، امّا روسیاه و كناهكار اولمقدن صاقین؛ یول ایچون ایو بر رهنما بول» دیدی. علی دلشاد ایدی.|Akşam Ali bu sıfatları defterine yazdı. Dede: «Yaz, ammâ rûsiyâh ve günahkâr olmaktan sakın; yol için iyi bir rehnümâ bul» dedi. Ali dilşâd idi.|Akşam Ali bu sıfatları defterine yazdı. Dede: «Yaz, ama yüzü kara ve günahkâr olmaktan sakın; yol için iyi bir yol gösterici bul» dedi. Ali'nin gönlü sevinçliydi."""),
sorular=Q("""
بایرام یرنده كیم واردی؟|Bayram yerinde kim vardı?|نامدار بر جانباز|بر سیاح|بر تاجر
حسن جانباز ایچون نه دیدی؟|Hasan cânbâz için ne dedi?|دلاور|بدبخت|كناهكار
جانبازڭ اوغلی ناصل بر صدا ایله سویله‌یوردی؟|Cânbâzın oğlu nasıl bir sadâ ile söylüyordu?|دلبر|روسیاه|سالخورد
جانباز ناصل ایندی؟|Cânbâz nasıl indi?|سربلند|روسیاه|بدبخت
دده كندینی ناصل آڭلاتدی؟|Dede kendini nasıl anlattı?|سالخورد و جهاندیده|كنج و دلبر|بدبخت
جانباز چوجوقلره نه اولمه‌لرینی سویله‌دی؟|Cânbâz çocuklara ne olmalarını söyledi?|دیندار و وطنپرور|جانباز|نامدار
دده‌نڭ كویی ناصلدی؟|Dedenin köyü nasıldı?|مسافرپرور|بدبخت|روسیاه"""),
ozet=dict(tr="Bayram yerinde Ali, Hasan ve Dede yürekli bir cambazı seyretti; cambaz onlara okuyup dindar ve vatansever olmayı öğütledi.",parca="علی، حسن و دده بر جانباز سیر ایتدیلر.".split(),sahte=["سیاح","كوردی"])))
yaz(U)
