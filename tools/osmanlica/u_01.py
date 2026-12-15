# Ünite 1 — Osmanlı Alfabesi. Kaide kaynağı: İÜ AUZEF «Osmanlı Türkçesi» ders kitabı, Bölüm 1
# (33 harf = Arap alfabesinin 28 harfi + Farsçadan پ چ ژ گ + kâf-ı Türkî ڭ). Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
H=[x.split("|") for x in """ا|elif|a, e (Arapça kelimede uzun â)
ب|be|b
پ|pe|p
ت|te|t
ث|se|s (Arapça kelimelerde)
ج|cim|c
چ|çim|ç
ح|ha (hâ-i hutti)|h (Arapça kelimelerde)
خ|hı|h (hırıltılı)
د|dal|d
ذ|zel|z (Arapça kelimelerde)
ر|re|r
ز|ze|z
ژ|je|j
س|sin|s (ince)
ش|şın|ş
ص|sad|s (kalın)
ض|dad|z, d
ط|tı|t (kalın)
ظ|zı|z
ع|ayın|ayın (boğazdan)
غ|gayın|ğ, g (kalın)
ف|fe|f
ق|kaf|k (kalın)
ك|kef|k, g, ğ, n, y
گ|gef (kâf-ı Fârisî)|g
ڭ|sağır kef (kâf-ı nûnî)|n (genizden)
ل|lam|l
م|mim|m
ن|nun|n
و|vav|v, o, ö, u, ü
ه|he|h, e, a
ی|ye|y, ı, i""".split("\n")]
U=dict(id="u-01",
giris=dict(baslik="Sağdan Sola İlk Satırlar",cumleler=C("""
بو بر كتاب.|Bu bir kitap.
بو بر قلم.|Bu bir kalem.
بو بر دفتر.|Bu bir defter.
علی مكتبه كیدیور.|Ali mektebe gidiyor.
خواجه افندی درس ویریور.|Hoca Efendi ders veriyor.
بوكون ایلك درس.|Bugün ilk ders.""")),
gramer=dict(baslik="Osmanlı Türkçesi Alfabesi: 33 Harf",
aciklama="<p>Osmanlı Türkçesi Arap harfleriyle, <b>sağdan sola</b> yazılır. Alfabede <b>33 harf</b> vardır: Arap alfabesinin <b>28 harfi</b>, Farsçadan alınan <b>dört harf</b> (<span class='fa'>پ چ ژ گ</span>) ve Türkçeye mahsus <b>kâf-ı Türkî</b> (<span class='fa'>ڭ</span>, sağır kef).</p><p>Harflerin çoğu <b>ünsüz</b>dür. Türkçedeki ünlüleri göstermek için dört harf kullanılır: <b>elif, vav, he, ye</b> (<span class='fa'>ا و ه ی</span>). Bunlara <b>imlâ harfleri</b> (okutucular) denir; 3–6. ünitelerde tek tek öğreneceğiz.</p><p>Birçok harf <b>aynı gövdeyi</b> paylaşır, yalnız <b>noktaları</b> farklıdır: <span class='fa'>ب پ ت ث</span> bir gövde; noktanın yeri (altta mı, üstte mi) ve sayısı harfi belirler. Okurken önce gövdeye, sonra noktaya bak.</p><p>Bazı harfler yalnız <b>Arapça ve Farsça</b> kelimelerde bulunur: <span class='fa'>ث ح ذ ص ض ط ظ ع</span> ve hemze (<span class='fa'>ء</span>). Bir kelimede bunlardan biri varsa kelime çoğunlukla Arapçadır; ama <span class='fa'>ص ط</span> kalın sesli Türkçe kelimelerde de kullanılır (7. ünite).</p>",
tablolar=[dict(baslik="Harfler, adları ve karşıladıkları sesler",satirlar=[["Harf","Adı","Sesi"]]+H),
 dict(baslik="Aynı gövde, farklı nokta",satirlar=[["Gövde","Harfler","Fark"],["ٮ","ب پ ت ث","altta 1 / altta 3 / üstte 2 / üstte 3 nokta"],["ح","ج چ ح خ","ortada 1 / ortada 3 / noktasız / üstte 1"],["د","د ذ","noktasız / üstte 1"],["ر","ر ز ژ","noktasız / üstte 1 / üstte 3"],["س","س ش","noktasız / üstte 3"],["ص","ص ض","noktasız / üstte 1"],["ط","ط ظ","noktasız / üstte 1"],["ع","ع غ","noktasız / üstte 1"],["ك","ك گ ڭ","tek çizgi / çift çizgi / üç nokta"]]),
 dict(baslik="Harflerin kaynağına göre grupları",satirlar=[["Grup","Harfler"],["Arapçaya mahsus","ث ح ذ ص ض ط ظ ع"],["Farsçadan gelen","پ چ ژ گ"],["Türkçeye mahsus","ڭ"],["Ünlü gösteren (imlâ harfleri)","ا و ه ی"]])],
kartBaslik="Harf Kartları (dokun, adını dinle)",
kartlar=[[a,b+" · "+c,b.split(" (")[0]] for a,b,c in H],
notlar=["<b>Yön:</b> Satır sağdan başlar; kitabın ilk sayfası da Latin harfli kitabın son sayfasının yerindedir.","<b>Büyük harf yoktur.</b> Özel isimler de aynı harflerle yazılır: <span class='fa'>علی</span> (Ali), <span class='fa'>استانبول</span> (İstanbul).","<b>Nokta hatası anlamı değiştirir:</b> <span class='fa'>بش</span> «beş», <span class='fa'>تش</span> diye bir kelime yoktur. Noktaları yazmayı unutma.","Eski matbu metinlerin çoğunda <span class='fa'>گ</span> ve <span class='fa'>ڭ</span> ayrıca gösterilmez, hepsi <span class='fa'>ك</span> yazılır. Bu derslerde okumayı kolaylaştırmak için <b>sağır kef</b> (<span class='fa'>ڭ</span>) metinlerde gösterilir; «g» sesi ise matbaa usulüyle <span class='fa'>ك</span> yazılır (8. ünite)."],
ornekler=C("""
ب پ ت ث|be pe te se|aynı gövde, farklı noktalar
ج چ ح خ|cim çim ha hı|aynı gövde, farklı noktalar
د ذ ر ز ژ|dal zel re ze je|sonraki harfe bitişmeyenler
س ش ص ض|sin şın sad dad|dişli harfler
ط ظ ع غ|tı zı ayın gayın|
ف ق ك ل|fe kaf kef lam|
م ن و ه ی|mim nun vav he ye|
بابا|baba|
كتاب|kitap|
قلم|kalem|""")),
bosluk=bosluk("""
بو بر ___.|كتاب|كتب|كتاپ|Bu bir kitap.
خواجه افندی ___ ویریور.|درس|درز|ذرس|Hoca Efendi ders veriyor.
بو بر ___.|قلم|فلم|قلمم|Bu bir kalem.
علی ___ كیدیور.|مكتبه|مكنبه|مكتپه|Ali mektebe gidiyor.
بوكون ___ درس.|ایلك|ایلق|ایلنك|Bugün ilk ders.
بو بر ___.|دفتر|دفنر|ذفتر|Bu bir defter.
الفباده اوتوز اوچ ___ وار.|حرف|خرف|جرف|Elifbâda otuz üç harf var.
«ب» حرفنك آلتنده بر ___ وار.|نقطه|نقطلر|نقظه|«be» harfinin altında bir nokta var."""),
secim=secim("""
كتاب|كتاپ|«Kitap» kelimesinin sonunda tek noktalı be (ب) vardır.|«Kitap» hangisi?
قلم|فلم|«Kalem» iki noktalı kaf (ق) ile başlar; tek noktalı olan fe'dir (ف).|«Kalem» hangisi?
بش|تش|«Beş» kelimesinin ilk harfi altta tek noktalı be'dir.|«Beş» hangisi?
درس|ذرس|«Ders» noktasız dal (د) ile başlar.|«Ders» hangisi?
چوجوق|جوجوق|«Çocuk» üç noktalı çim (چ) ile başlar.|«Çocuk» hangisi?
علی|عالی|«Ali» ayın, lam ve ye ile yazılır.|«Ali» hangisi?
پاره|باره|«Para» altta üç noktalı pe (پ) ile başlar.|«Para» hangisi?
نقطه|نقظه|«Nokta» kelimesinde noktasız tı (ط) vardır.|«Nokta» hangisi?"""),
diyaloglar=[dict(baslik="Mektepte İlk Gün",durum="Ali ilk defa mektebe geliyor. Hoca Efendi onu kapıda karşılıyor.",kisiler={"Hoca Efendi":1,"Ali":3},satirlar=D("""
Ali|سلام علیكم خواجه افندی.|Selâmün aleyküm Hoca Efendi.
Hoca Efendi|علیكم سلام اوغلم. آدڭ نه؟|Aleyküm selâm oğlum. Adın ne?|Ve aleyküm selâm oğlum. Adın ne?
Ali|آدم علی.|Adım Ali.
Hoca Efendi|خوش كلدڭ علی.|Hoş geldin Ali.
Ali|خوش بولدق.|Hoş bulduk.
Hoca Efendi|بوكون حرفلری اوكرنه‌جكز.|Bugün harfleri öğreneceğiz.
Ali|قاچ حرف وار؟|Kaç harf var?
Hoca Efendi|اوتوز اوچ حرف وار.|Otuz üç harf var.
Ali|چوق می؟|Çok mu?
Hoca Efendi|چوق دكل، قولای.|Çok değil, kolay.
Ali|صاغدن می یازیلیر؟|Sağdan mı yazılır?
Hoca Efendi|اوت، صاغدن صوله یازیلیر.|Evet, sağdan sola yazılır.""")),
 dict(baslik="Evde Akşam",durum="Ali eve dönüyor; babası Ahmed Efendi ile konuşuyor.",kisiler={"Ahmed Efendi":3,"Ali":1},satirlar=D("""
Ahmed Efendi|علی، مكتب ناصل ایدی؟|Ali, mektep nasıl idi?|Ali, okul nasıldı?
Ali|چوق كوزل ایدی بابا.|Çok güzel idi baba.|Çok güzeldi baba.
Ahmed Efendi|نه اوكرندڭ؟|Ne öğrendin?
Ali|ایلك حرفلری اوكرندم.|İlk harfleri öğrendim.
Ahmed Efendi|هانكی حرفلر؟|Hangi harfler?
Ali|«ا»، «ب»، «ت».|«elif», «be», «te».
Ahmed Efendi|آفرین اوغلم.|Aferin oğlum.
Ali|بابا، بڭا بر دفتر لازم.|Baba, bana bir defter lâzım.
Ahmed Efendi|یارین بر دفتر آلیرز.|Yarın bir defter alırız.
Ali|بر ده قلم.|Bir de kalem.
Ahmed Efendi|پك ایو، بر ده قلم.|Pek iyi, bir de kalem.|Çok iyi, bir de kalem.
Ali|تشكر ایدرم بابا.|Teşekkür ederim baba."""))],
esle=esle("""
سلام علیكم.|علیكم سلام.
آدڭ نه؟|آدم علی.
خوش كلدڭ.|خوش بولدق.
قاچ حرف وار؟|اوتوز اوچ حرف وار.
مكتب ناصل ایدی؟|چوق كوزل ایدی.
تشكر ایدرم.|بر شی دكل."""),
okuma=dict(baslik="یازیمز",baslikTr="Yazımız",paragraflar=P("""
عثمانلی تركجه‌سی عرب حرفلریله یازیلیر. یازی صاغدن صوله كیدر.|Osmanlı Türkçesi Arap harfleriyle yazılır. Yazı sağdan sola gider.
الفباده اوتوز اوچ حرف وار. بونلرك یكرمی سكزی عربیدر، دردی فارسیدر، بری تركجه‌یه مخصوصدر.|Elifbâda otuz üç harf var. Bunların yirmi sekizi Arabîdir, dördü Fârisîdir, biri Türkçeye mahsustur.|Alfabede otuz üç harf var. Bunların yirmi sekizi Arapçadır, dördü Farsçadır, biri Türkçeye özgüdür.
بعضی حرفلرك كوده‌سی بردر، یالڭز نقطه‌لری باشقه‌در. اوقوركن نقطه‌لره دقت ایتملی.|Bazı harflerin gövdesi birdir, yalnız noktaları başkadır. Okurken noktalara dikkat etmeli.|Bazı harflerin gövdesi aynıdır, yalnız noktaları farklıdır. Okurken noktalara dikkat etmek gerekir."""),
sorular=Q("""
عثمانلی تركجه‌سی هانكی حرفلرله یازیلیر؟|Osmanlı Türkçesi hangi harflerle yazılır?|عرب حرفلریله|لاتین حرفلریله|یونان حرفلریله
یازی نره‌دن باشلار؟|Yazı nereden başlar?|صاغدن|صولدن|آشاغیدن
الفباده قاچ حرف وار؟|Elifbâda kaç harf var?|اوتوز اوچ|یكرمی سكز|درت
قاچ حرف فارسیدر؟|Kaç harf Fârisîdir?|درت|بر|اوتوز
اوقوركن نیه دقت ایتملی؟|Okurken neye dikkat etmeli?|نقطه‌لره|رنكلره|صحیفه‌لره""")),
kur=kur("""
Bu bir kitap.|بو بر كتاب.|قلم دفتر
Bugün ilk ders.|بوكون ایلك درس.|یارین صوكره
Ali mektebe gidiyor.|علی مكتبه كیدیور.|اوه كلیور
Otuz üç harf var.|اوتوز اوچ حرف وار.|یوق نقطه"""),
kelimeler=kelime("""
حرف|harf|harf, yazı işareti|isim|Arapça|یازینك هر بر اشارتی|yazının her bir işareti|الفباده اوتوز اوچ حرف وار.|Elifbâda otuz üç harf var.||حرف حرفلری حرفلرك حرفی
نقطه|nokta|nokta|isim|Arapça|حرفك اوستنده یا آلتنده‌كی كوچوك اشارت|harfin üstünde ya altındaki küçük işaret|«ب» حرفنك بر نقطه‌سی وار.|«be» harfinin bir noktası var.||نقطه نقطه‌لری نقطه‌لره
الفبا|elifbâ|alfabe; harfleri öğreten ilk kitap|isim|Arapça|حرفلرك هپسی|harflerin hepsi|الفبا كتابی كوزل.|Elifbâ kitabı güzel.||الفبا الفبایی
كتاب|kitap|kitap|isim|Arapça|اوقونان صحیفه‌لر|okunan sahifeler|بو بر كتاب.|Bu bir kitap.||كتاب كتابی كتابك
قلم|kalem|kalem|isim|Arapça|یازی یازیلان آلت|yazı yazılan alet|قلم ماصه‌نك اوستنده.|Kalem masanın üstünde.||قلم قلمی
دفتر|defter|defter|isim|Arapça|ایچنه یازی یازیلان كاغد|içine yazı yazılan kâğıt|دفترمه یازدم.|Defterime yazdım.||دفتر دفتره دفترینه
درس|ders|ders|isim|Arapça|مكتبده اوكرنیلن شی|mektepte öğrenilen şey|بوكون ایلك درس.|Bugün ilk ders.||درس درسی درسه
مكتب|mektep|mektep, okul|isim|Arapça|چوجوقلرك اوقودیغی یر|çocukların okuduğu yer|علی مكتبه كیدیور.|Ali mektebe gidiyor.|Ali okula gidiyor.|مكتب مكتبه مكتبده
خواجه|hoca|öğretmen, hoca|isim|Farsça|درس ویرن ذات|ders veren zât|خواجه افندی كلدی.|Hoca Efendi geldi.||خواجه
چوجوق|çocuk|çocuk|isim|Türkçe|كوچوك یاشده‌كی انسان|küçük yaştaki insan|چوجوقلر مكتبده.|Çocuklar mektepte.||چوجوق چوجوقدر چوجوقلر
صاغ|sağ|sağ (yön)|isim|Türkçe|صولك قارشیسی|solun karşısı|یازی صاغدن باشلار.|Yazı sağdan başlar.||صاغ صاغدن
صول|sol|sol (yön)|isim|Türkçe|صاغك قارشیسی|sağın karşısı|یازی صوله كیدر.|Yazı sola gider.||صول صوله
اوقومق|okumak|okumak|fiil|Türkçe|یازییه باقوب سویله‌مك|yazıya bakıp söylemek|علی كتاب اوقویور.|Ali kitap okuyor.||اوقومق اوقویور اوقودی اوقویه‌بیلیرم اوقورسڭ
یازمق|yazmak|yazmak|fiil|Türkçe|قلمله حرف چیزمك|kalemle harf çizmek|علی دفترینه یازیور.|Ali defterine yazıyor.||یازمق یازیور یازدی یازدیلر
اوكرنمك|öğrenmek|öğrenmek|fiil|Türkçe|بیلمدیكنی بیلیر اولمق|bilmediğini bilir olmak|بوكون حرفلری اوكرندك.|Bugün harfleri öğrendik.||اوكرنمك اوكرندی اوكرندك اوكرنیرسڭ
كوزل|güzel|güzel|sıfat|Türkçe|كوزه خوش كلن|göze hoş gelen|بو كتاب پك كوزل.|Bu kitap pek güzel.|Bu kitap çok güzel.|كوزل كوزلدی
قولای|kolay|kolay|sıfat|Türkçe|زور اولمایان|zor olmayan|حرفلر قولای.|Harfler kolay.||قولای قولایدر
ایلك|ilk|ilk|sıfat|Türkçe|هر شیدن اول كلن|her şeyden evvel gelen|بوكون ایلك درس.|Bugün ilk ders.||ایلك
بوكون|bugün|bugün|zarf|Türkçe|ایچنده بولندیغمز كون|içinde bulunduğumuz gün|بوكون مكتبه كیتدم.|Bugün mektebe gittim.||بوكون
صوكره|sonra|sonra|zarf|Türkçe|بر شیدن آرقه‌ده|bir şeyden arkada|درسدن صوكره اوه كلدی.|Dersten sonra eve geldi.||صوكره"""),
hikaye=dict(baslik="علینك الفباسی",baslikTr="Ali'nin Elifbâsı",paragraflar=P("""
علی یدی یاشنده بر چوجوقدر. باباسی احمد افندی استانبولده صحافدر. بوكون علینك مكتبده ایلك كونی.|Ali yedi yaşında bir çocuktur. Babası Ahmed Efendi İstanbul'da sahaftır. Bugün Ali'nin mektepte ilk günü.|Ali yedi yaşında bir çocuk. Babası Ahmed Efendi İstanbul'da sahaf. Bugün Ali'nin okulda ilk günü.
صباح احمد افندی علی‌یه بر كتاب، بر دفتر و بر قلم ویردی. كتابك آدی «الفبا» ایدی.|Sabah Ahmed Efendi Ali'ye bir kitap, bir defter ve bir kalem verdi. Kitabın adı «Elifbâ» idi.
مكتبده خواجه افندی چوجوقلره درس ویردی. «بو یازی صاغدن باشلار، صوله كیدر.» دیدی.|Mektepte Hoca Efendi çocuklara ders verdi. «Bu yazı sağdan başlar, sola gider.» dedi.
صوكره تخته‌یه اوچ حرف یازدی: «ا»، «ب»، «ت». «ب حرفنك آلتنده بر نقطه وار، ت حرفنك اوستنده ایكی نقطه وار.» دیدی.|Sonra tahtaya üç harf yazdı: «elif», «be», «te». «Be harfinin altında bir nokta var, te harfinin üstünde iki nokta var.» dedi.
چوجوقلر حرفلری دفترلرینه یازدیلر. علی ده یازدی. قلمی كوزل یازیوردی.|Çocuklar harfleri defterlerine yazdılar. Ali de yazdı. Kalemi güzel yazıyordu.
آقشام علی باباسنه الفبایی آچدی: «بابا، حرفلر قولای. بن ده اوقویه‌بیلیرم!» دیدی.|Akşam Ali babasına elifbâyı açtı: «Baba, harfler kolay. Ben de okuyabilirim!» dedi.
احمد افندی كولدی: «آفرین اوغلم. هر كون بر درس اوكرنیرسڭ، بر كون بنم دكانمده‌كی كتابلری ده اوقورسڭ.» دیدی.|Ahmed Efendi güldü: «Aferin oğlum. Her gün bir ders öğrenirsen, bir gün benim dükkânımdaki kitapları da okursun.» dedi."""),
sorular=Q("""
علی قاچ یاشنده؟|Ali kaç yaşında?|یدی|اون|اوچ
احمد افندی نه ایش یاپار؟|Ahmed Efendi ne iş yapar?|صحافدر|خواجه‌در|طبیبدر
كتابك آدی نه ایدی؟|Kitabın adı ne idi?|الفبا|دفتر|قلم
یازی نره‌دن باشلار؟|Yazı nereden başlar?|صاغدن|صولدن|اورته‌دن
ب حرفنك آلتنده قاچ نقطه وار؟|Be harfinin altında kaç nokta var?|بر|ایكی|اوچ
چوجوقلر حرفلری نره‌یه یازدیلر؟|Çocuklar harfleri nereye yazdılar?|دفترلرینه|كتابلرینه|دیواره
علی آقشام نه دیدی؟|Ali akşam ne dedi?|حرفلر قولای|حرفلر زور|مكتب اوزاق"""),
ozet=dict(tr="Ali mektepte ilk gün harfleri öğrendi ve onları kolay buldu.",parca="علی مكتبده ایلك كون حرفلری اوكرندی.".split(),sahte=["دكانده","یارین"])))
yaz(U)
