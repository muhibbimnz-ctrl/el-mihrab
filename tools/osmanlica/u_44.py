# Ünite 44 (Bölüm V, 6) — Şiir Okuma ve Aruza Giriş.
# Kaynaklar: Fuzûlî'nin «usanmaz mı» redifli gazelinin matlaı ve vezni: turkedebiyati.org «Seçme Gazeller» ve «Gazel Nazım Şekli»
#  (vezin 4 × mefâîlün; matla, makta/mahlas beyti, Fuzûlî adı makta beytinde), listelist ve 1000kitap metinleri (beyit: «Beni cândan
#  usandırdı cefâdan yâr usanmaz mı / Felekler yandı âhımdan murâdım şem'i yanmaz mı»). dergipark article-file/794383: mesnevîde her beyit
#  kendi arasında kafiyelidir. Mevlid'in vezni fâilâtün fâilâtün fâilün (TDV «Mevlid»). Aruz: hecelerin uzunluk-kısalığına dayanan vezin;
#  kalıplar tef'ilelerle (فاعلاتن، مفاعیلن، فاعلن) gösterilir. Beyit 16. yüzyıldan (Fuzûlî, ö. 1556), telif hakkı yoktur. Arap harfli yazılış
#  basılı divan yazımına göre bu derste yapıldı; soru eki okunuş eşleşmesi için ayrı yazıldı (bk. 9. ünite).
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-44",
giris=dict(baslik="Beyit ve Vezin",cumleler=C("""
دیوان شعری بیتلرله یازیلیر؛ هر بیت ایكی مصراعدر.|Dîvân şiiri beyitlerle yazılır; her beyit iki mısradır.
مصراعلرڭ صوڭنده قافیه و ردیف اولور.|Mısraların sonunda kâfiye ve redîf olur.
دیوان شعرینڭ وزنی عروضدر.|Dîvân şiirinin vezni arûzdur.
عروض اوزون و قیصه هجالره دایانیر.|Arûz uzun ve kısa hecelere dayanır.
وزن تفعیله‌لرله كوستریلیر: مفاعیلن، فاعلاتن.|Vezin tef'îlelerle gösterilir: mefâîlün, fâilâtün.
كمال بك بو آقشام علی‌یه فضولینڭ بر بیتنی اوقودی.|Kemal Bey bu akşam Ali'ye Fuzûlînin bir beytini okudu.|Kemal Bey bu akşam Ali'ye Fuzûlî'nin bir beytini okudu.""")),
gramer=dict(baslik="Şiir Okuma ve Aruz",
aciklama="<p><b>Beyit ve mısra:</b> Divan şiirinin birimi <span class='fa'>بیت</span> beyittir; her beyit iki <span class='fa'>مصراع</span> mısradan oluşur.</p><p><b>Kafiye ve redif:</b> Mısra sonunda tekrar eden ses benzerliğine <span class='fa'>قافیه</span> kâfiye, kafiyeden sonra aynen tekrar eden ek ya da kelimeye <span class='fa'>ردیف</span> redîf denir. Fuzûlî'nin beytinde «usan-<b>maz mı</b>» ile «yan-<b>maz mı</b>»: <b>-an</b> kafiye, <b>maz mı</b> rediftir.</p><p><b>Aruz:</b> Hecelerin <b>uzun</b> ve <b>kısa</b> oluşuna dayanan vezindir. Kalıplar <span class='fa'>تفعیله</span> tef'îlelerle gösterilir: <span class='fa'>مفاعیلن</span> mefâîlün (kısa-uzun-uzun-uzun), <span class='fa'>فاعلاتن</span> fâilâtün, <span class='fa'>فاعلن</span> fâilün. Fuzûlî'nin bu gazeli dört kere mefâîlün vezniyle yazılmıştır. Türk halk şiirinde ise <span class='fa'>هجا</span> hece sayısına dayanan <b>hece vezni</b> kullanılır.</p><p><b>Nazım şekilleri:</b> <span class='fa'>غزل</span> gazel (ilk beyti <span class='fa'>مطلع</span> matla, son beyti <span class='fa'>مقطع</span> makta; şair adını, <span class='fa'>تخلص</span> tahallusunu çoğu zaman son beyitte söyler), <span class='fa'>قصیده</span> kaside, <span class='fa'>مثنوی</span> mesnevî (her beyit kendi arasında kafiyeli; uzun hikâyeler için). Şiirlerin toplandığı kitaba <span class='fa'>دیوان</span> dîvân denir.</p>",
tablolar=[dict(baslik="Fuzûlî'nin beyti",satirlar=[["Mısra","Okunuş"],["بنی جاندن اوصاندیردی جفادن یار اوصانماز می","Beni cândan usandırdı cefâdan yâr usanmaz mı"],["فلكلر یاندی آهمدن مرادم شمعی یانماز می","Felekler yandı âhımdan murâdım şem'i yanmaz mı"],["Vezin","mefâîlün mefâîlün mefâîlün mefâîlün"],["Kafiye / redif","-an / maz mı"]]),
 dict(baslik="Nazım şekilleri",satirlar=[["Şekil","Kafiye","Not"],["غزل gazel","aa ba ca …","ilk beyit matla, son beyit makta"],["قصیده kaside","aa ba ca …","gazelden uzun"],["مثنوی mesnevî","aa bb cc …","uzun hikâyeler"]])],
kartBaslik="Yeni bilgiler (dokun, dinle)",
kartlar=[["بیت","iki mısra","beyit"],["قافیه","ses benzerliği","kâfiye"],["ردیف","aynen tekrar","redîf"],["مفاعیلن","tef'île","mefâîlün"],["مطلع","ilk beyit","matla"],["تخلص","şairin adı","tahallus"]],
notlar=["<b>Şiiri okurken:</b> Önce beyti iki mısraya ayır; sonra mısra sonlarındaki redifi bul; en son kelime kelime anlamı çöz. Farsça tamlamaları (35. ünite) tek nefeste oku.","<b>Aruzda uzun hece:</b> Uzun ünlülü (â, î, û) ya da ünsüzle biten hecedir; vezin gereği bazen kısa hece uzatılır (imâle)."],
ornekler=C("""
شعر|şiir|
بیت|beyit|
مصراع|mısra|
قافیه|kâfiye|
ردیف|redîf|
عروض|arûz|
مفاعیلن|mefâîlün|
فاعلاتن|fâilâtün|
غزل|gazel|
مثنوی|mesnevî|""")),
bosluk=bosluk("""
هر بیت ایكی ___ در.|مصراع|غزل|دیوان|Her beyit iki mısradır.
مصراع صوڭنده آینن تكرار ایدن سوزه ___ دینیر.|ردیف|قافیه|مطلع|Mısra sonunda aynen tekrar eden söze redîf denir.
دیوان شعرینڭ وزنی ___ در.|عروض|هجا|نثر|Dîvân şiirinin vezni arûzdur.
فضولینڭ بو غزلی درت كره ___ وزننده‌در.|مفاعیلن|فاعلاتن|فاعلن|Fuzûlînin bu gazeli dört kere mefâîlün veznindedir.
غزلڭ ایلك بیتنه ___ دینیر.|مطلع|مقطع|تخلص|Gazelin ilk beytine matla denir.
غزلڭ صوڭ بیتنه ___ دینیر.|مقطع|مطلع|قافیه|Gazelin son beytine makta denir.
شعرلرڭ طوپلاندیغی كتابه ___ دینیر.|دیوان|مثنوی|قصیده|Şiirlerin toplandığı kitaba dîvân denir.
هر بیتی كندی آراسنده قافیه‌لی اولان شكل ___ در.|مثنوی|غزل|قصیده|Her beyti kendi arasında kâfiyeli olan şekil mesnevîdir."""),
secim=secim("""
قافیه|قافیت|Kâfiye: he ile biter.|«Kâfiye» hangisi?
عروض|عروز|Arûz: ض ile.|«Arûz» hangisi?
تفعیله|تفعل|Tef'île: vezin parçası.|«Tef'île» hangisi?
نظم|نثر|Nazım: vezinli söz.|«Nazım» hangisi?
نثر|نظم|Nesir: vezinsiz söz.|«Nesir» hangisi?
قصیده|قسیده|Kaside: ص ile.|«Kaside» hangisi?
شاعر|شعر|Şâir: fâil vezni.|«Şâir» hangisi?
هجا|حجا|Hecâ: he ile başlar.|«Hece» hangisi?"""),
diyaloglar=[dict(baslik="Bir Beyit",durum="Kemal Bey Ali'ye Fuzûlî'nin bir beytini okuyor ve açıklıyor.",kisiler={"Kemal Bey":3,"Ali":1},satirlar=D("""
Kemal Bey|دیڭله: «بنی جاندن اوصاندیردی جفادن یار اوصانماز می»|Dinle: «Beni cândan usandırdı cefâdan yâr usanmaz mı»
Ali|بو بر مصراع می؟|Bu bir mısra mı?
Kemal Bey|اوت. ایكنجیسی: «فلكلر یاندی آهمدن مرادم شمعی یانماز می»|Evet. İkincisi: «Felekler yandı âhımdan murâdım şem'i yanmaz mı»
Ali|ایكی مصراع بر بیت ایدر!|İki mısra bir beyit eder!
Kemal Bey|آفرین. صوڭلرنده نه تكرار ایدیور؟|Aferin. Sonlarında ne tekrar ediyor?
Ali|ماز می... ماز می! بو ردیف می؟|Maz mı... maz mı! Bu redîf mi?
Kemal Bey|اوت. اوصان و یان ایسه قافیه‌در.|Evet. Usan ve yan ise kâfiyedir.
Ali|وزنی ناصل؟|Vezni nasıl?
Kemal Bey|درت كره مفاعیلن: بنی جاندن، اوصاندیردی...|Dört kere mefâîlün: Beni cândan, usandırdı...
Ali|جفا نه دیمك؟|Cefâ ne demek?
Kemal Bey|اذیت. فلك ده كوك دیمكدر.|Eziyet. Felek de gök demektir.
Ali|شاعرڭ آدی بیتده یوق.|Şâirin adı beyitte yok.|Şairin adı beyitte yok.
Kemal Bey|اوت؛ تخلص غزلڭ صوڭ بیتنده‌در. بو بیت مطلعدر.|Evet; tahallus gazelin son beytindedir. Bu beyit matladır."""))],
esle=esle("""
بیت|ایكی مصراع
قافیه|سس بڭزرلكی
ردیف|آینن تكرار
عروض|اوزون قیصه هجا وزنی
مطلع|غزلڭ ایلك بیتی
تخلص|شاعرڭ شعرده‌كی آدی"""),
okuma=dict(baslik="عروض",baslikTr="Aruz",paragraflar=P("""
دیوان شعری بیتلرله یازیلیر. هر بیت ایكی مصراعدر. مصراعلرڭ صوڭنده‌كی سس بڭزرلكنه قافیه، آینن تكرار ایدن سوزه ردیف دینیر.|Dîvân şiiri beyitlerle yazılır. Her beyit iki mısradır. Mısraların sonundaki ses benzerliğine kâfiye, aynen tekrar eden söze redîf denir.
دیوان شعرینڭ وزنی عروضدر. عروض اوزون و قیصه هجالره دایانیر و تفعیله‌لرله كوستریلیر: مفاعیلن، فاعلاتن، فاعلن. خلق شعرنده ایسه هجا وزنی قوللانیلیر.|Dîvân şiirinin vezni arûzdur. Arûz uzun ve kısa hecelere dayanır ve tef'îlelerle gösterilir: mefâîlün, fâilâtün, fâilün. Halk şiirinde ise hecâ vezni kullanılır.|Divan şiirinin vezni aruzdur. Aruz uzun ve kısa hecelere dayanır ve tef'ilelerle gösterilir: mefâîlün, fâilâtün, fâilün. Halk şiirinde ise hece vezni kullanılır.
غزلڭ ایلك بیتی مطلع، صوڭ بیتی مقطعدر. شاعر چوغی زمان آدینی، یعنی تخلصنی صوڭ بیتده سویلر. مثنویده هر بیت كندی آراسنده قافیه‌لیدر.|Gazelin ilk beyti matla, son beyti maktadır. Şâir çoğu zaman adını, yani tahallusunu son beyitte söyler. Mesnevîde her beyit kendi arasında kâfiyelidir."""),
sorular=Q("""
هر بیت قاچ مصراعدر؟|Her beyit kaç mısradır?|ایكی|درت|بر
دیوان شعرینڭ وزنی نه‌در؟|Dîvân şiirinin vezni nedir?|عروض|هجا|نثر
عروض نه‌یه دایانیر؟|Arûz neye dayanır?|اوزون و قیصه هجالره|هجا صاییسنه|قافیه‌یه
غزلڭ صوڭ بیتنه نه دینیر؟|Gazelin son beytine ne denir?|مقطع|مطلع|ردیف
مثنویده هر بیت ناصلدر؟|Mesnevîde her beyit nasıldır?|كندی آراسنده قافیه‌لی|قافیه‌سز|ردیفسز""")),
kur=kur("""
Her beyit iki mısradır.|هر بیت ایكی مصراعدر.|درت غزل
Dîvân şiirinin vezni arûzdur.|دیوان شعرینڭ وزنی عروضدر.|هجادر نثردر
Gazelin ilk beyti matladır.|غزلڭ ایلك بیتی مطلعدر.|صوڭ مقطعدر
Şâir adını son beyitte söyler.|شاعر آدینی صوڭ بیتده سویلر.|ایلك یازار"""),
kelimeler=kelime("""
شعر|şiir|şiir|isim|Arapça|وزنلی سوز|vezinli söz|كوزل بر شعر.|Güzel bir şiir.||شعر شعری شعرینڭ شعرنده
بیت|beyit|beyit|isim|Arapça|ایكی مصراع|iki mısra|بر بیت اوقودی.|Bir beyit okudu.||بیت بیتی بیتده بیتنی بیتلرله
مصراع|mısra|dize|isim|Arapça|شعرڭ بر صطری|şiirin bir satırı|ایلك مصراع.|İlk mısra.|İlk dize.|مصراع مصراعدر مصراعلرڭ
قافیه|kâfiye|uyak|isim|Arapça|سس بڭزرلكی|ses benzerliği|قافیه‌لی بیت.|Kâfiyeli beyit.|Uyaklı beyit.|قافیه قافیه‌در
ردیف|redîf|redif|isim|Arapça|آینن تكرار ایدن سوز|aynen tekrar eden söz|ردیفی ماز می.|Redîfi maz mı.||ردیف ردیفی ردیفدر
عروض|arûz|aruz|isim|Arapça|هجا اوزونلغی وزنی|hecâ uzunluğu vezni|عروض وزنی.|Arûz vezni.|Aruz ölçüsü.|عروض عروضدر
تفعیله|tef'île|aruz kalıbı parçası|isim|Arapça|وزن پارچه‌سی|vezin parçası|مفاعیلن بر تفعیله‌در.|Mefâîlün bir tef'îledir.||تفعیله تفعیله‌لرله تفعیله‌ده
هجا|hecâ|hece|isim|Arapça|سسڭ بر پارچه‌سی|sesin bir parçası|هجا وزنی.|Hecâ vezni.|Hece ölçüsü.|هجا هجالره
شاعر|şâir|şair|isim|Arapça|شعر یازان|şiir yazan|بیوك بر شاعر.|Büyük bir şâir.|Büyük bir şair.|شاعر شاعرڭ
نظم|nazm|şiir, vezinli söz|isim|Arapça|وزنلی سوز|vezinli söz|نظم و نثر.|Nazm ve nesr.|Şiir ve düzyazı.|نظم
نثر|nesr|düzyazı|isim|Arapça|وزنسز سوز|vezinsiz söz|نثر یازیسی.|Nesr yazısı.|Düzyazı.|نثر
دیوان|dîvân|şiir kitabı|isim|Farsça|شعرلرڭ طوپلاندیغی كتاب|şiirlerin toplandığı kitap|فضولینڭ دیوانی.|Fuzûlînin dîvânı.|Fuzûlî'nin divanı.|دیوان دیوانی
غزل|gazel|gazel|isim|Arapça|عشق شعری|aşk şiiri|بر غزل اوقودی.|Bir gazel okudu.||غزل غزلڭ غزلی
قصیده|kasîde|kaside|isim|Arapça|اوزون بر شعر|uzun bir şiir|بر قصیده یازدی.|Bir kasîde yazdı.|Bir kaside yazdı.|قصیده قصیده‌ده
مثنوی|mesnevî|mesnevi|isim|Arapça|هر بیتی قافیه‌لی اوزون شعر|her beyti kâfiyeli uzun şiir|مثنویده حكایه.|Mesnevîde hikâye.||مثنوی مثنویده
مطلع|matla|ilk beyit|isim|Arapça|ایلك بیت|ilk beyit|بو بیت مطلعدر.|Bu beyit matladır.||مطلع مطلعدر مطلعیدر
مقطع|makta|son beyit|isim|Arapça|صوڭ بیت|son beyit|مقطعده تخلص.|Maktada tahallus.|Son beyitte şairin adı.|مقطع مقطعده
تخلص|tahallus|şairin şiir adı|isim|Arapça|شاعرڭ شعرده‌كی آدی|şâirin şiirdeki adı|تخلصی فضولیدر.|Tahallusu Fuzûlîdir.||تخلص تخلصی
جفا|cefâ|eziyet|isim|Arapça|اذیت|eziyet|جفادن اوصانماز.|Cefâdan usanmaz.|Eziyetten usanmaz.|جفا جفادن
فلك|felek|gök; talih|isim|Arapça|كوك|gök|فلكلر یاندی.|Felekler yandı.|Gökler yandı.|فلك فلكلر"""),
hikaye=dict(baslik="بر غزلڭ مطلعی",baslikTr="Bir Gazelin Matlaı",paragraflar=P("""
بر آقشام كمال بك اسكی بر دیوان كتیردی. «بو فضولینڭ دیوانیدر. فضولی اون آلتنجی عصرڭ بیوك بر شاعریدر» دیدی.|Bir akşam Kemal Bey eski bir dîvân getirdi. «Bu Fuzûlînin dîvânıdır. Fuzûlî on altıncı asrın büyük bir şâiridir» dedi.|Bir akşam Kemal Bey eski bir divan getirdi. «Bu Fuzûlî'nin divanıdır. Fuzûlî on altıncı yüzyılın büyük bir şairidir» dedi.
بر غزل آچدی و ایلك بیتی اوقودی: «بنی جاندن اوصاندیردی جفادن یار اوصانماز می / فلكلر یاندی آهمدن مرادم شمعی یانماز می»|Bir gazel açtı ve ilk beyti okudu: «Beni cândan usandırdı cefâdan yâr usanmaz mı / Felekler yandı âhımdan murâdım şem'i yanmaz mı»
«بو غزلڭ مطلعیدر. هر بیت ایكی مصراعدر. مصراعلرڭ صوڭنده ماز می تكرار ایدیور؛ بو ردیفدر. اوصان و یان ایسه قافیه‌در.»|«Bu gazelin matlaıdır. Her beyit iki mısradır. Mısraların sonunda maz mı tekrar ediyor; bu redîftir. Usan ve yan ise kâfiyedir.»
«وزنی عروضدر: درت كره مفاعیلن. هر تفعیله‌ده بر قیصه، اوچ اوزون هجا وار.» علی پارمقلریله صایدی: «بنی جاندن، اوصاندیردی، جفادن یار...»|«Vezni arûzdur: dört kere mefâîlün. Her tef'îlede bir kısa, üç uzun hecâ var.» Ali parmaklarıyla saydı: «Beni cândan, usandırdı, cefâdan yâr...»|«Vezni aruzdur: dört kere mefâîlün. Her tef'ilede bir kısa, üç uzun hece var.» Ali parmaklarıyla saydı: «Beni cândan, usandırdı, cefâdan yâr...»
«جفا اذیت، فلك كوك دیمكدر. شاعر دییور كه: سوكیلی بنی جانمدن اوصاندیردی، كندیسی جفادن اوصانماز می؟»|«Cefâ eziyet, felek gök demektir. Şâir diyor ki: Sevgili beni canımdan usandırdı, kendisi cefâdan usanmaz mı?»|«Cefâ eziyet, felek gök demektir. Şair diyor ki: Sevgili beni canımdan usandırdı, kendisi eziyetten usanmaz mı?»
علی صوردی: «شاعرڭ آدی نره‌ده؟» كمال بك: «غزلڭ صوڭ بیتنده، مقطعده؛ بوڭا تخلص دینیر. قصیده‌ده ده بویله‌در. مثنویده ایسه هر بیت كندی آراسنده قافیه‌لیدر» دیدی.|Ali sordu: «Şâirin adı nerede?» Kemal Bey: «Gazelin son beytinde, maktada; buna tahallus denir. Kasîdede de böyledir. Mesnevîde ise her beyit kendi arasında kâfiyelidir» dedi.|Ali sordu: «Şairin adı nerede?» Kemal Bey: «Gazelin son beytinde, maktada; buna tahallus denir. Kasidede de böyledir. Mesnevîde ise her beyit kendi arasında kâfiyelidir» dedi.
«نظم وزنلی سوز، نثر وزنسز سوزدر. خلق شعرنده عروض دكل، هجا صاییلیر.» علی او كیجه بیتی ازبرله‌دی؛ شعرڭ موسیقیسنی ایلك دفعه دویدی.|«Nazm vezinli söz, nesr vezinsiz sözdür. Halk şiirinde arûz değil, hecâ sayılır.» Ali o gece beyti ezberledi; şiirin mûsıkîsini ilk defa duydu.|«Nazım vezinli söz, nesir vezinsiz sözdür. Halk şiirinde aruz değil, hece sayılır.» Ali o gece beyti ezberledi; şiirin musikisini ilk defa duydu."""),
sorular=Q("""
كمال بك نه كتیردی؟|Kemal Bey ne getirdi?|بر دیوان|بر غزته|بر تقویم
فضولی هانكی عصرڭ شاعریدر؟|Fuzûlî hangi asrın şâiridir?|اون آلتنجی|اون طقوزنجی|یكرمنجی
ردیف هانكیسیدر؟|Redîf hangisidir?|ماز می|اوصان|جفا
غزلڭ وزنی نه‌در؟|Gazelin vezni nedir?|درت كره مفاعیلن|فاعلاتن فاعلن|هجا
فلك نه دیمكدر؟|Felek ne demektir?|كوك|یر|دڭز
شاعرڭ آدی نره‌ده اولور؟|Şâirin adı nerede olur?|مقطعده|مطلعده|ردیفده
خلق شعرنده نه صاییلیر؟|Halk şiirinde ne sayılır?|هجا|تفعیله|بیت"""),
ozet=dict(tr="Kemal Bey Fuzûlî'nin divanından bir gazelin matlaını okudu; Ali beyit, mısra, kafiye, redif, aruz ve nazım şekillerini öğrendi.",parca="علی فضولینڭ بر بیتنی ازبرله‌دی.".split(),sahte=["غزته","اونوتدی"])))
yaz(U)
