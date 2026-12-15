# Ünite 5 — Vav: o, ö, u, ü. Kaide kaynakları: İÜ AUZEF «Osmanlı Türkçesi» 2.2 (başta elif+vav: اوڭ، اوچ;
# ortada vav: كور، توپ; ilk hecedeki bazı o/u/ö/ü yazılmayabilir: طوشان، بیوك) ve Ankara Üniv. açık ders
# (ilk harf o, ö, u, ü ise elif-vav: اوتوز otuz, اوزون uzun, اوركك ürkek). Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-05",
giris=dict(baslik="Dedenin Köyünde",cumleler=C("""
كوی بویوك دكل.|Köy büyük değil.
چوبان قویونلری كوتوریور.|Çoban koyunları götürüyor.
قوشلر اورمانه اوچدی.|Kuşlar ormana uçtu.
قویونك صویی صوغوق.|Kuyunun suyu soğuk.
علی اوچ اوكوز كوردی.|Ali üç öküz gördü.""")),
gramer=dict(baslik="Vav ile o, ö, u, ü Seslerinin Yazılışı",
aciklama="<p>Türkçedeki dört yuvarlak ünlü — <b>o, ö, u, ü</b> — tek bir harfle, <b>vav</b> (<span class='fa'>و</span>) ile gösterilir. Vav ayrıca ünsüz <b>«v»</b> sesini de karşılar.</p><p><b>Kaide 1 — Başta:</b> Kelime o, ö, u ya da ü ile başlıyorsa <b>elif + vav</b> (<span class='fa'>او</span>) yazılır: <span class='fa'>اوچ</span> «üç», <span class='fa'>اوزون</span> «uzun», <span class='fa'>اوتوز</span> «otuz», <span class='fa'>اوكوز</span> «öküz».</p><p><b>Kaide 2 — İlk hecede:</b> İlk hecedeki yuvarlak ünlü <b>vav</b> ile yazılır: <span class='fa'>قوش</span> «kuş», <span class='fa'>كوز</span> «göz», <span class='fa'>سود</span> «süt», <span class='fa'>كوی</span> «köy».</p><p><b>Kaide 3 — Sonraki hecelerde:</b> «u» ve «ü» de çoğunlukla vav ile yazılır: <span class='fa'>صوغوق</span> «soğuk», <span class='fa'>یورغون</span> «yorgun», <span class='fa'>بویوك</span> «büyük». Bazı kelimelerde vav yazılmayabilir; aynı kelimenin iki yazılışı da görülür: <span class='fa'>بویوك / بیوك</span> «büyük», <span class='fa'>طوشان</span> «tavşan».</p><p><b>Hangisi okunacak?</b> Vavı o mu, u mu, ö mü, ü mü okuyacağını kelimenin öbür harfleri gösterir: kelimede <span class='fa'>ق ط ص غ</span> gibi <b>kalın</b> harfler varsa vav çoğunlukla <b>o / u</b> okunur (<span class='fa'>قوش، طوپ</span>); <span class='fa'>ك</span> ve <span class='fa'>س</span> gibi <b>ince</b> harflerle çoğunlukla <b>ö / ü</b> okunur (<span class='fa'>كوز، سود</span>). Kalın ve ince harfleri 7. ünitede ayrıntılı öğreneceğiz.</p>",
tablolar=[dict(baslik="Kaide tablosu: vav nerede nasıl?",satirlar=[["Yeri","Örnek","Okunuşu"],["Başta (او)","اوچ","üç"],["Başta (او)","اوزون","uzun"],["Başta (او)","اورمان","orman"],["İlk hecede (و)","قوش","kuş"],["İlk hecede (و)","كوز","göz"],["Sonraki hecede (و)","صوغوق","soğuk"],["Yazılmayan","طوشان","tavşan"],["Ünsüz v","ویردی","verdi"]]),
 dict(baslik="Bir harf, dört ünlü",satirlar=[["Ünlü","Örnek","Okunuşu"],["o","قویون","koyun"],["ö","كوی","köy"],["u","قویو","kuyu"],["ü","سود","süt"]])],
kartBaslik="Vavın sesleri (dokun, dinle)",
kartlar=[["او","başta: o, ö, u, ü","üç"],["و","ilk hecede: o, ö, u, ü","kuş"],["و","ünsüz: v","verdi"]],
notlar=["<b>او bir kelime de olabilir:</b> Tek başına <span class='fa'>او</span> «o» (zamir) okunur. Cümledeki yerinden anlaşılır.","<b>Vav sonrakine bitişmez:</b> <span class='fa'>قوش</span> kelimesinde şın vavdan sonra yeniden başlar.","Aynı yazılış iki kelime olabilir: <span class='fa'>كوز</span> «göz», <span class='fa'>كول</span> «göl» ya da «gül». Cümle hangisi olduğunu söyler."],
ornekler=C("""
اوچ|üç|
اوزون|uzun|
اوتوز|otuz|
قوش|kuş|
كوز|göz|
سود|süt|
صوغوق|soğuk|
بویوك|büyük|
چوبان قویونلری كوتوریور.|Çoban koyunları götürüyor.
قوشلر اورمانه اوچدی.|Kuşlar ormana uçtu.""")),
bosluk=bosluk("""
___ بویوك دكل.|كوی|كی|اكوی|Köy büyük değil.
چوبان ___ كوتوریور.|قویونلری|قیونلری|كویونلری|Çoban koyunları götürüyor.
قوشلر ___ اوچدی.|اورمانه|ورمانه|آرمانه|Kuşlar ormana uçtu.
قویونك صویی ___.|صوغوق|صغق|سوغوق|Kuyunun suyu soğuk.
علی ___ اوكوز كوردی.|اوچ|وچ|آچ|Ali üç öküz gördü.
بر بارداق ___ ایچدی.|سود|صود|سد|Bir bardak süt içti.
علی ___ ایدی.|یورغون|یرغن|یورغان|Ali yorgun idi.
___ آغاجده اوطوردی.|قوش|قش|كوش|Kuş ağaçta oturdu."""),
secim=secim("""
اوچ|وچ|Kelime ü ile başlıyorsa elif + vav yazılır.|«Üç» hangisi?
اوزون|وزون|Başta «u» sesi için او yazılır.|«Uzun» hangisi?
قوش|قش|İlk hecedeki «u» vav ile gösterilir.|«Kuş» hangisi?
كوز|كز|İlk hecedeki «ö» vav ile yazılır.|«Göz» hangisi?
صوغوق|سوغوق|«Soğuk» kalın ünlülü olduğu için sad ile yazılır.|«Soğuk» hangisi?
اورمان|ورمان|Baştaki «o» için elif + vav gerekir.|«Orman» hangisi?
اوكوز|وكوز|Baştaki «ö» için elif + vav yazılır.|«Öküz» hangisi?
قویو|قیو|«Kuyu» kelimesindeki iki «u» da vav ile yazılır.|«Kuyu» hangisi?"""),
diyaloglar=[dict(baslik="Köy Yolunda",durum="Ali yaz tatilinde dedesinin köyüne gitmiş. Sabah ikisi birlikte dışarı çıkıyor.",kisiler={"Dede":3,"Ali":1},satirlar=D("""
Dede|علی، كل، كویی كوستره‌یم.|Ali, gel, köyü göstereyim.
Ali|كوی بویوك می دده؟|Köy büyük mü dede?
Dede|بویوك دكل، كوچوك و كوزل.|Büyük değil, küçük ve güzel.
Ali|شو قوشلر نره‌یه اوچیور؟|Şu kuşlar nereye uçuyor?
Dede|اورمانه اوچیورلر.|Ormana uçuyorlar.
Ali|اورمان اوزاق می؟|Orman uzak mı?
Dede|اوزاق دكل، شو تپه‌نك آرقه‌سنده.|Uzak değil, şu tepenin arkasında.
Ali|او آدم كیم؟|O adam kim?
Dede|او چوباندر. اوتوز قویونی وار.|O çobandır. Otuz koyunu var.
Ali|بن یورغونم، صو ایچه‌بیلیر میم؟|Ben yorgunum, su içebilir miyim?
Dede|اوت، شو قویودن ایچ. صویی صوغوقدر.|Evet, şu kuyudan iç. Suyu soğuktur.
Ali|اوه، پك صوغوق! تشكر ایدرم.|Oh, pek soğuk! Teşekkür ederim.|Oh, çok soğuk! Teşekkür ederim."""))],
esle=esle("""
كوی بویوك می؟|بویوك دكل، كوچوك.
قوشلر نره‌یه اوچیور؟|اورمانه.
او آدم كیم؟|او چوباندر.
اورمان اوزاق می؟|اوزاق دكل.
صو ایچه‌بیلیر میم؟|اوت، قویودن ایچ.
قاچ قویونی وار؟|اوتوز قویونی وار."""),
okuma=dict(baslik="واو حرفی",baslikTr="Vav Harfi",paragraflar=P("""
تركجه‌ده o، ö، u و ü سسلری واو ایله یازیلیر. كلمه بو سسلردن بریله باشلارسه الف و واو یازیلیر: اوچ، اوزون، اوتوز.|Türkçede o, ö, u ve ü sesleri vav ile yazılır. Kelime bu seslerden biriyle başlarsa elif ve vav yazılır: üç, uzun, otuz.
ایلك هجاده‌كی سس ده واو ایله یازیلیر: قوش، كوز، سود. صوكره‌كی هجالرده ده چوغی زمان واو واردر: صوغوق، بویوك.|İlk hecedeki ses de vav ile yazılır: kuş, göz, süt. Sonraki hecelerde de çoğu zaman vav vardır: soğuk, büyük.
واوی ناصل اوقویه‌جغمزی كلمه‌نك اوبور حرفلری كوستریر. قالین حرفلرله o یا u، اینجه حرفلرله ö یا ü اوقونور.|Vavı nasıl okuyacağımızı kelimenin öbür harfleri gösterir. Kalın harflerle o ya u, ince harflerle ö ya ü okunur."""),
sorular=Q("""
o، ö، u، ü سسلری هانكی حرفله یازیلیر؟|O, ö, u, ü sesleri hangi harfle yazılır?|واو|الف|ها
كلمه بو سسلرله باشلارسه نه یازیلیر؟|Kelime bu seslerle başlarsa ne yazılır?|الف و واو|یالڭز الف|یالڭز ها
«قوش» كلمه‌سنده واو نره‌ده؟|«Kuş» kelimesinde vav nerede?|ایلك هجاده|صوڭده|یوق
واوی ناصل اوقویه‌جغمزی نه كوستریر؟|Vavı nasıl okuyacağımızı ne gösterir?|اوبور حرفلر|نقطه‌لر|مدلی الف
قالین حرفلرله واو ناصل اوقونور؟|Kalın harflerle vav nasıl okunur?|o یا u|ö یا ü|e یا a""")),
kur=kur("""
Köy büyük değil.|كوی بویوك دكل.|كوچوك وار
Kuşlar ormana uçtu.|قوشلر اورمانه اوچدی.|قوشدی كویه
Ali üç öküz gördü.|علی اوچ اوكوز كوردی.|درت بولدی
Kuyunun suyu soğuk.|قویونك صویی صوغوق.|سودی بویوك"""),
kelimeler=kelime("""
كوی|köy|köy|isim|Türkçe|كوچوك قصبه، تارلالر آراسنده‌كی یر|küçük kasaba, tarlalar arasındaki yer|كوی بویوك دكل.|Köy büyük değil.||كوی كویی كویه كوینده
قویو|kuyu|kuyu|isim|Türkçe|یردن صو چیقاریلان چوقور|yerden su çıkarılan çukur|قویونك صویی صوغوق.|Kuyunun suyu soğuk.||قویو قویودن قویونك
چوبان|çoban|çoban|isim|Farsça|قویون كودن آدم|koyun güden adam|چوبان قویونلری كوتوریور.|Çoban koyunları götürüyor.||چوبان چوباندر چوبانك
قویون|koyun|koyun|isim|Türkçe|سودی و اتی ایچون بسله‌نن حیوان|sütü ve eti için beslenen hayvan|اوتوز قویونی وار.|Otuz koyunu var.||قویون قویونلری قویونی
قوش|kuş|kuş|isim|Türkçe|قنادلریله اوچان حیوان|kanatlarıyla uçan hayvan|قوشلر اورمانه اوچدی.|Kuşlar ormana uçtu.||قوش قوشلر
اوكوز|öküz|öküz|isim|Türkçe|تارلا سورن ارككك صیغیر|tarla süren erkek sığır|علی اوچ اوكوز كوردی.|Ali üç öküz gördü.||اوكوز اوكوزلر
سود|süt|süt|isim|Türkçe|اینكدن صاغیلان آق ایچكی|inekten sağılan ak içki|بر بارداق سود ایچدی.|Bir bardak süt içti.||سود سودی
اوزوم|üzüm|üzüm|isim|Türkçe|باغده بیتن طاتلی میوه|bağda biten tatlı meyve|اوزوملر طاتلی.|Üzümler tatlı.||اوزوم اوزوملر
اورمان|orman|orman|isim|Türkçe|آغاجلری چوق اولان یر|ağaçları çok olan yer|قوشلر اورمانه اوچدی.|Kuşlar ormana uçtu.||اورمان اورمانه اورمانده
كوز|göz|göz|isim|Türkçe|كورمكه یارایان عضو|görmeğe yarayan uzuv|علینك كوزلری یورولدی.|Ali'nin gözleri yoruldu.||كوز كوزلری
اوچ|üç|üç|sayı|Türkçe|ایكیدن صوكره كلن صایی|ikiden sonra gelen sayı|علی اوچ اوكوز كوردی.|Ali üç öküz gördü.||اوچ
درت|dört|dört|sayı|Türkçe|اوچدن صوكره كلن صایی|üçten sonra gelen sayı|درت قوش اوچدی.|Dört kuş uçtu.||درت
بویوك|büyük|büyük|sıfat|Türkçe|كوچوك اولمایان|küçük olmayan|كوی بویوك دكل.|Köy büyük değil.||بویوك
كوچوك|küçük|küçük|sıfat|Türkçe|بویوك اولمایان|büyük olmayan|كوچوك بر قوش.|Küçük bir kuş.||كوچوك
صوغوق|soğuk|soğuk|sıfat|Türkçe|صیجاق اولمایان|sıcak olmayan|صویی صوغوقدر.|Suyu soğuktur.||صوغوق صوغوقدر
یورغون|yorgun|yorgun|sıfat|Türkçe|چالیشوب قوتی آزالمش|çalışıp kuvveti azalmış|بن یورغونم.|Ben yorgunum.||یورغون یورغونم
قوشمق|koşmak|koşmak|fiil|Türkçe|چابوق یورومك|çabuk yürümek|علی قویونلرك آرقه‌سندن قوشدی.|Ali koyunların arkasından koştu.||قوشمق قوشدی قوشیور
اوچمق|uçmak|uçmak|fiil|Türkçe|هواده كیتمك|havada gitmek|قوشلر اوچدی.|Kuşlar uçtu.||اوچمق اوچدی اوچیور اوچدیلر اوچان
كورمك|görmek|görmek|fiil|Türkçe|كوزله آڭلامق|gözle anlamak|علی اوكوزلری كوردی.|Ali öküzleri gördü.||كورمك كوردی كوردك
بولمق|bulmak|bulmak|fiil|Türkçe|آرانان شیئه راست كلمك|aranan şeye rast gelmek|علی اوزوم بولدی.|Ali üzüm buldu.||بولمق بولدی بولدق"""),
hikaye=dict(baslik="كویده بر كون",baslikTr="Köyde Bir Gün",paragraflar=P("""
یاز كلدی. علی دده‌سنك كویینه كیتدی. كوی بویوك دكلدی، فقط پك كوزلدی. هر طرفده آغاجلر و قوشلر واردی.|Yaz geldi. Ali dedesinin köyüne gitti. Köy büyük değildi, fakat pek güzeldi. Her tarafta ağaçlar ve kuşlar vardı.
صباح اركندن دده و علی دیشاری چیقدیلر. یولده بر چوبان كوردیلر. چوبانك اوتوز قویونی واردی.|Sabah erkenden dede ve Ali dışarı çıktılar. Yolda bir çoban gördüler. Çobanın otuz koyunu vardı.
تارلاده اوچ اوكوز واردی. علی قویونلرك آرقه‌سندن قوشدی، قوشلر قورقوب اورمانه اوچدیلر.|Tarlada üç öküz vardı. Ali koyunların arkasından koştu, kuşlar korkup ormana uçtular.
علی یورغون اولدی. دده: «كل، شو قویودن صو ایچ.» دیدی. قویونك صویی پك صوغوق ایدی.|Ali yorgun oldu. Dede: «Gel, şu kuyudan su iç.» dedi. Kuyunun suyu pek soğuk idi.
صوكره بر باغه كیردیلر. علی بویوك و كوچوك اوزوملر بولدی. اوزوملر طاتلی ایدی.|Sonra bir bağa girdiler. Ali büyük ve küçük üzümler buldu. Üzümler tatlı idi.
آقشام چوبانك قاریسی اونلره درت بارداق سود ویردی. علی سودی ایچدی و دده‌سنه تشكر ایتدی.|Akşam çobanın karısı onlara dört bardak süt verdi. Ali sütü içti ve dedesine teşekkür etti.
كیجه علینك كوزلری قاپاندی. رؤیاسنده اوزون بر اورمان، اوچان قوشلر و بیاض قویونلر كوردی.|Gece Ali'nin gözleri kapandı. Rüyasında uzun bir orman, uçan kuşlar ve beyaz koyunlar gördü."""),
sorular=Q("""
علی نره‌یه كیتدی؟|Ali nereye gitti?|دده‌سنك كویینه|استانبوله|مكتبه
چوبانك قاچ قویونی واردی؟|Çobanın kaç koyunu vardı?|اوتوز|اوچ|درت
تارلاده نه واردی؟|Tarlada ne vardı?|اوچ اوكوز|بش آت|بر عربه
قوشلر نره‌یه اوچدیلر؟|Kuşlar nereye uçtular?|اورمانه|كویه|دكزه
قویونك صویی ناصل ایدی؟|Kuyunun suyu nasıl idi?|پك صوغوق|صیجاق|طاتلی
علی باغده نه بولدی؟|Ali bağda ne buldu?|اوزوم|آلمه|بالق
چوبانك قاریسی نه ویردی؟|Çobanın karısı ne verdi?|درت بارداق سود|اوچ اكمك|ایكی قاشیق"""),
ozet=dict(tr="Ali dedesinin köyünde çobanı, öküzleri ve kuşları gördü; kuyudan su, akşam süt içti.",parca="علی كویده چوبانی، اوكوزلری و قوشلری كوردی.".split(),sahte=["پازارده","آلدی"])))
yaz(U)
