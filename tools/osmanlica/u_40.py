# Ünite 40 (Bölüm V, 2) — Ebced Hesabı ve Tarih Düşürme.
# Kaynaklar: Ankara Üniv. açık ders 40384 (AÖF Osmanlı Türkçesi, «Transkripsiyon ve Ebced Hesabı», Ali Yılmaz): ebced kelimeleri
#  ابجد، هوز، حطی، كلمن، سعفص، قرشت، ثخذ، ضظغ; değerler ا=1 … ی=10, ك=20 … ق=100, ر=200, ش=300, ت=400, ث=500, خ=600, ذ=700, ض=800,
#  ظ=900, غ=1000; Farsça/Türkçe harfler benzer Arapça harfin değerini alır (پ=ب، چ=ج، ژ=ز، گ/ڭ=ك); yuvarlak te ت değerindedir (400).
#  Örnekler: الله = 66; عبرت = 672 Mevlânâ'nın vefatı; خراب = 803 Timur'un Sivas'ı tahribi; بلدة طیبة = 857 İstanbul'un fethi;
#  عشق 470 + كمال 91 = 561 Abdülkâdir-i Geylânî'nin vefatı (hicrî). Tarih türleri: tam; mücevher/mu'cem (yalnız noktalı harfler);
#  mühmel/sâde (yalnız noktasız harfler); ta'miyeli (sayı eklenir ya da çıkarılır).
#  İÜ AUZEF «Osmanlı Türkçesi» 8. ünite: ebced, tarih düşürme; Mevlânâ örneği «ibret». Toplamlar bu betikte hesapla denetlendi. Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
E=dict(zip('ابجدهوزحطیكلمنسعفصقرشتثخذضظغ',[1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400,500,600,700,800,900,1000]));E['ة']=400
for w,n in [('الله',66),('عبرت',672),('خراب',803),('بلدة طیبة',857),('عشق',470),('كمال',91),('ابجد',10),('علی',110)]: assert sum(E.get(c,0) for c in w)==n,(w,n)
U=dict(id="u-40",
giris=dict(baslik="Harflerin Sayısı",cumleler=C("""
عربی حرفلرڭ هر بیرینڭ بر صایی قیمتی واردر.|Arabî harflerin her birinin bir sayı kıymeti vardır.|Arap harflerinin her birinin bir sayı değeri vardır.
بو حسابه ابجد حسابی دینیر.|Bu hesaba ebced hesabı denir.
ا بر، ب ایكی، ج اوچ، د درتدر.|Elif bir, be iki, cim üç, dal dörttür.
بر كلمه‌نڭ حرفلری طوپلانیر و بر عدد چیقار.|Bir kelimenin harfleri toplanır ve bir aded çıkar.|Bir kelimenin harfleri toplanır ve bir sayı çıkar.
بو عدد بر حادثه‌نڭ تاریخنی ویریرسه تاریخ دوشورولمش اولور.|Bu aded bir hâdisenin târihini verirse târih düşürülmüş olur.|Bu sayı bir olayın tarihini verirse tarih düşürülmüş olur.
كمال بك علی‌یه بر جامعڭ كتابه‌سنی كوستردی.|Kemal Bey Ali'ye bir câmiin kitâbesini gösterdi.|Kemal Bey Ali'ye bir caminin kitabesini gösterdi.""")),
gramer=dict(baslik="Ebced Hesabı",
aciklama="<p><b>Ebced</b>, harflere sayı değeri veren eski bir sistemdir. Harfler sekiz kelimeye dizilir: <span class='fa'>ابجد هوز حطی كلمن سعفص قرشت ثخذ ضظغ</span>. Birler, onlar, yüzler ve bin bu sırayla gider (tablo).</p><p>Farsça ve Türkçe harfler benzedikleri Arapça harfin değerini alır: <span class='fa'>پ</span> = <span class='fa'>ب</span> = 2, <span class='fa'>چ</span> = <span class='fa'>ج</span> = 3, <span class='fa'>ژ</span> = <span class='fa'>ز</span> = 7, <span class='fa'>ڭ</span> = <span class='fa'>ك</span> = 20. Yuvarlak te <span class='fa'>ة</span> = 400.</p><p><b>Tarih düşürmek:</b> Bir kelimenin ya da mısraın harfleri toplanınca bir olayın yılı çıkıyorsa, o söz bir <b>tarih</b>tir. Mevlânâ'nın vefatı: <span class='fa'>عبرت</span> = 70 + 2 + 200 + 400 = <b>672</b>. İstanbul'un fethi: <span class='fa'>بلدة طیبة</span> = <b>857</b>. Bu yıllar hicrîdir.</p><p><b>Tarih çeşitleri:</b> <b>tam</b> (bütün harfler sayılır), <b>mücevher</b> (yalnız noktalı harfler), <b>mühmel</b> (yalnız noktasız harfler), <b>ta'miyeli</b> (toplama bir sayı eklenir ya da çıkarılır; şair bunu sözle işaret eder).</p>",
tablolar=[dict(baslik="Harflerin değeri",satirlar=[["ا 1","ب 2","ج 3","د 4","ه 5","و 6","ز 7","ح 8","ط 9","ی 10"],["ك 20","ل 30","م 40","ن 50","س 60","ع 70","ف 80","ص 90","ق 100","ر 200"],["ش 300","ت 400","ث 500","خ 600","ذ 700","ض 800","ظ 900","غ 1000","",""]]),
 dict(baslik="Ünlü tarihler (hicrî)",satirlar=[["Söz","Toplam","Olay"],["عبرت","672","Mevlânâ'nın vefatı"],["خراب","803","Timur'un Sivas'ı yıkışı"],["بلدة طیبة","857","İstanbul'un fethi"],["عشق + كمال","470 + 91 = 561","Abdülkâdir-i Geylânî'nin vefatı"]])],
kartBaslik="Yeni bilgiler (dokun, dinle)",
kartlar=[["ابجد","1+2+3+4","ebced = 10"],["الله","1+30+30+5","66"],["عبرت","Mevlânâ","672"],["بلدة طیبة","İstanbul'un fethi","857"],["غ","en büyük harf","1000"],["ة","ت gibi","400"]],
notlar=["<b>Hesap yaparken</b> yalnız yazılı harfleri say: hareke, şedde ve med sayılmaz. Şeddeli harf bir kere sayılır.","<b>Tarihler hicrîdir:</b> Ebcedle düşürülen yıllar çoğu zaman hicrîdir; milâdîye çevirmek için 39. üniteye bak."],
ornekler=C("""
ابجد|ebced|
هوز|hevvez|
حطی|huttî|
كلمن|kelemen|
سعفص|sa'fes|
قرشت|karaşet|
ثخذ|sehaz|
ضظغ|dazığ|
عبرت|ibret|
خراب|harâb|""")),
bosluk=bosluk("""
ابجده كوره ب ___ در.|٢|١|٣|Ebcede göre be ikidir.
ابجده كوره ی ___ در.|١٠|٥|١٠٠|Ebcede göre ye ondur.
ابجده كوره ق ___ در.|١٠٠|١٠|٢٠٠|Ebcede göre kaf yüzdür.
ابجده كوره غ ___ در.|١٠٠٠|٩٠٠|٧٠|Ebcede göre gayın bindir.
عبرت كلمه‌سنڭ مجموعی ___ در.|٦٧٢|٦٠٢|٧٧٢|İbret kelimesinin mecmûu 672'dir.
خراب كلمه‌سنڭ مجموعی ___ در.|٨٠٣|٦٠٣|٨٣٠|Harâb kelimesinin mecmûu 803'tür.
یالڭز نوقطه‌لی حرفلر صاییلیرسه ___ تاریخ اولور.|مجوهر|مهمل|تمام|Yalnız noktalı harfler sayılırsa mücevher târih olur.
بوتون حرفلر صاییلیرسه ___ تاریخ اولور.|تمام|مجوهر|مهمل|Bütün harfler sayılırsa tam târih olur."""),
secim=secim("""
ابجد|ابجه|Ebced dizisinin ilk kelimesi.|«Ebced» hangisi?
٦٦|٦٥|الله = 1 + 30 + 30 + 5.|«Allah» kelimesinin ebcedi hangisi?
٨٥٧|١٤٥٣|بلدة طیبة hicrî 857'yi verir.|İstanbul'un fethinin ebced tarihi hangisi?
٥٦١|٤٧٠|عشق 470 + كمال 91.|«Aşk» ile «kemâl»in toplamı hangisi?
٢|٣|Pe, be gibi sayılır.|Ebcedde پ kaçtır?
٤٠٠|٥|Yuvarlak te, te gibi sayılır.|Ebcedde ة kaçtır?
٢٠|٥٠|Sağır kef, kef gibi sayılır.|Ebcedde ڭ kaçtır?
مهمل|مجوهر|Mühmel: yalnız noktasız harfler.|Yalnız noktasız harflerin sayıldığı tarih hangisi?"""),
diyaloglar=[dict(baslik="Kitabe Önünde",durum="Kemal Bey ile Ali bir caminin kapısındaki kitabeye bakıyor.",kisiler={"Kemal Bey":3,"Ali":1},satirlar=D("""
Kemal Bey|علی، بو كتابه‌نڭ صوڭ مصراعی بر تاریخدر.|Ali, bu kitâbenin son mısraı bir târihtir.|Ali, bu kitabenin son mısraı bir tarihtir.
Ali|تاریخ نره‌ده؟ هیچ رقم یوق.|Târih nerede? Hiç rakam yok.
Kemal Bey|رقملر حرفلرڭ ایچنده. ابجد حسابنی بیلیر میسڭ؟|Rakamlar harflerin içinde. Ebced hesabını bilir misin?
Ali|خیر. ابجد نه؟|Hayır. Ebced ne?
Kemal Bey|ا بر، ب ایكی، ج اوچ، د درت. ابجد اوندر.|Elif bir, be iki, cim üç, dal dört. Ebced ondur.
Ali|یا ی؟|Ya ye?
Kemal Bey|ی اون، ق یوز، غ بیڭ.|Ye on, kaf yüz, gayın bin.
Ali|اویله ایسه الله كلمه‌سی ٦٦ ایدر!|Öyle ise Allah kelimesi 66 eder!
Kemal Bey|آفرین. عبرت كلمه‌سنی حساب ایت.|Aferin. İbret kelimesini hesâb et.
Ali|ع ٧٠، ب ٢، ر ٢٠٠، ت ٤٠٠... ٦٧٢!|Ayın 70, be 2, re 200, te 400... 672!
Kemal Bey|بو، مولانانڭ وفات تاریخیدر.|Bu, Mevlânânın vefât târihidir.|Bu, Mevlânâ'nın vefat tarihidir.
Ali|بر كلمه‌ده بر تاریخ! نه كوزل بر هنر!|Bir kelimede bir târih! Ne güzel bir hüner!|Bir kelimede bir tarih! Ne güzel bir hüner!"""))],
esle=esle("""
ابجد|١٠
الله|٦٦
عبرت|٦٧٢
خراب|٨٠٣
بلدة طیبة|٨٥٧
غ|١٠٠٠"""),
okuma=dict(baslik="ابجد",baslikTr="Ebced",paragraflar=P("""
ابجد حسابنده هر حرفڭ بر عددی واردر. حرفلر سكز كلمه‌یه دیزیلیر: ابجد، هوز، حطی، كلمن، سعفص، قرشت، ثخذ، ضظغ.|Ebced hesâbında her harfin bir adedi vardır. Harfler sekiz kelimeye dizilir: ebced, hevvez, huttî, kelemen, sa'fes, karaşet, sehaz, dazığ.|Ebced hesabında her harfin bir sayısı vardır. Harfler sekiz kelimeye dizilir: ebced, hevvez, huttî, kelemen, sa'fes, karaşet, sehaz, dazığ.
بر سوزڭ حرفلری طوپلانیر. مجموع بر حادثه‌نڭ سنه‌سنی ویریرسه بو سوز بر تاریخدر. عبرت كلمه‌سی ٦٧٢ ایدر؛ مولانانڭ وفاتی بو سنه‌ده‌در.|Bir sözün harfleri toplanır. Mecmû' bir hâdisenin senesini verirse bu söz bir târihtir. İbret kelimesi 672 eder; Mevlânânın vefâtı bu senededir.|Bir sözün harfleri toplanır. Toplam bir olayın yılını verirse bu söz bir tarihtir. İbret kelimesi 672 eder; Mevlânâ'nın vefatı bu yıldadır.
بلدة طیبة سوزی ٨٥٧ ایدر؛ استانبولڭ فتحی بو هجری سنه‌ده‌در. شاعرلر جامع، سبیل و چشمه كتابه‌لرینه بویله تاریخلر یازارلردی.|Belde-i tayyibe sözü 857 eder; İstanbulun fethi bu hicrî senededir. Şâirler câmi, sebîl ve çeşme kitâbelerine böyle târihler yazarlardı.|Belde-i tayyibe sözü 857 eder; İstanbul'un fethi bu hicrî yıldadır. Şairler cami, sebil ve çeşme kitabelerine böyle tarihler yazarlardı."""),
sorular=Q("""
ابجدده حرفلر قاچ كلمه‌یه دیزیلیر؟|Ebcedde harfler kaç kelimeye dizilir?|سكز|اون|یدی
عبرت كلمه‌سی قاچ ایدر؟|İbret kelimesi kaç eder?|٦٧٢|٨٥٧|٦٦
عبرت كیمڭ وفات تاریخیدر؟|İbret kimin vefât târihidir?|مولانانڭ|فاتحڭ|تیمورڭ
بلدة طیبة نه‌نڭ تاریخیدر؟|Belde-i tayyibe neyin târihidir?|استانبولڭ فتحی|بر جامعڭ بناسی|بر ولادت
شاعرلر تاریخلری نره‌یه یازاردی؟|Şâirler târihleri nereye yazardı?|كتابه‌لره|مكتوبلره|تقویمه""")),
kur=kur("""
Her harfin bir sayısı vardır.|هر حرفڭ بر عددی واردر.|ابجد رقمی
İbret 672 eder.|عبرت ٦٧٢ ایدر.|خراب ٨٠٣
Bu söz bir târihtir.|بو سوز بر تاریخدر.|كتابه حساب
Elif bir, be ikidir.|ا بر، ب ایكیدر.|ج اوچ"""),
kelimeler=kelime("""
ابجد|ebced|harflerin sayı değeri sistemi|isim|Arapça|حرفلرڭ صایی حسابی|harflerin sayı hesabı|ابجد حسابی.|Ebced hesâbı.|Ebced hesabı.|ابجد
عدد|aded|sayı|isim|Arapça|صایی|sayı|هر حرفڭ بر عددی وار.|Her harfin bir adedi var.|Her harfin bir sayısı var.|عدد عددی
مجموع|mecmû'|toplam|isim|Arapça|طوپلام|toplam|مجموعی ٦٧٢.|Mecmûu 672.|Toplamı 672.|مجموع مجموعی
كتابه|kitâbe|yazıt|isim|Arapça|طاش اوزرنده یازی|taş üzerinde yazı|جامعڭ كتابه‌سی.|Câmiin kitâbesi.|Caminin kitabesi.|كتابه كتابه‌سی كتابه‌لرینه
فتح|feth|fetih|isim|Arapça|آلمه، آچمه|alma, açma|استانبولڭ فتحی.|İstanbulun fethi.|İstanbul'un fethi.|فتح فتحی
وفات|vefât|ölüm|isim|Arapça|اولوم|ölüm|مولانانڭ وفاتی.|Mevlânânın vefâtı.|Mevlânâ'nın vefatı.|وفات وفاتی
ولادت|velâdet|doğum|isim|Arapça|دوغوم|doğum|ولادت تاریخی.|Velâdet târihi.|Doğum tarihi.|ولادت ولادتنه
بنا|binâ|yapı; yapma|isim|Arapça|یاپی|yapı|جامعڭ بناسی.|Câmiin binâsı.|Caminin yapılışı.|بنا بناسی بناسنه
جامع|câmi|cami|isim|Arapça|بیوك مسجد|büyük mescid|اسكی بر جامع.|Eski bir câmi.|Eski bir cami.|جامع جامعڭ جامعه جامعلرڭ
سبیل|sebîl|sebil|isim|Arapça|یولجی‌یه صو ویریلن یر|yolcuya su verilen yer|سبیلڭ كتابه‌سی.|Sebîlin kitâbesi.|Sebilin kitabesi.|سبیل سبیلڭ سبیللرڭ
وقف|vakf|vakıf|isim|Arapça|خیر ایچون ویریلن مال|hayır için verilen mal|بو چشمه بر وقفدر.|Bu çeşme bir vakfdır.|Bu çeşme bir vakıftır.|وقف وقفدر وقفنه
مرحوم|merhûm|rahmetli|sıfat|Arapça|وفات ایتمش|vefât etmiş|مرحوم دده‌مڭ وقفی.|Merhûm dedemin vakfı.|Rahmetli dedemin vakfı.|مرحوم مرحومڭ
رمز|remz|gizli işaret|isim|Arapça|ایچی كیزلی اشارت|içi gizli işaret|تاریخ بر رمزدر.|Târih bir remzdir.|Tarih gizli bir işarettir.|رمز رمزدر
بلده|belde|şehir|isim|Arapça|شهر|şehir|بلدة طیبة.|Belde-i tayyibe.|Güzel şehir.|بلده بلدة
طیبه|tayyibe|güzel, temiz|sıfat|Arapça|كوزل|güzel|بلدة طیبة.|Belde-i tayyibe.|Güzel şehir.|طیبه طیبة
خراب|harâb|yıkık; yıkım|sıfat|Arapça|ییقیق|yıkık|خراب ٨٠٣ ایدر.|Harâb 803 eder.||خراب
عشق|aşk|aşk|isim|Arapça|بیوك سوكی|büyük sevgi|عشق ٤٧٠ ایدر.|Aşk 470 eder.||عشق
كمال|kemâl|olgunluk|isim|Arapça|اولغونلق|olgunluk|كمال ٩١ ایدر.|Kemâl 91 eder.||كمال
تمام|tamâm|tam|sıfat|Arapça|اكسیكسز|eksiksiz|تمام تاریخ.|Tamâm târih.|Tam tarih.|تمام
هنر|hüner|ustalık|isim|Farsça|اوستالق|ustalık|نه كوزل بر هنر!|Ne güzel bir hüner!||هنر"""),
hikaye=dict(baslik="طاشده‌كی رقملر",baslikTr="Taştaki Sayılar",paragraflar=P("""
بر جمعه كمال بك علی‌یی اسكی بر جامعه كوتوردی. قاپینڭ اوستنده بر كتابه واردی. «بونڭ صوڭ مصراعی بر تاریخدر» دیدی.|Bir cuma Kemal Bey Ali'yi eski bir câmie götürdü. Kapının üstünde bir kitâbe vardı. «Bunun son mısraı bir târihtir» dedi.|Bir cuma Kemal Bey Ali'yi eski bir camiye götürdü. Kapının üstünde bir kitabe vardı. «Bunun son mısraı bir tarihtir» dedi.
علی شاشیردی: «امّا هیچ رقم یوق!» كمال بك كولدی: «رقملر حرفلرڭ ایچنده كیزلیدر. تاریخ بر رمزدر. بوڭا ابجد حسابی دینیر.»|Ali şaşırdı: «Ammâ hiç rakam yok!» Kemal Bey güldü: «Rakamlar harflerin içinde gizlidir. Târih bir remzdir. Buna ebced hesâbı denir.»|Ali şaşırdı: «Ama hiç rakam yok!» Kemal Bey güldü: «Rakamlar harflerin içinde gizlidir. Tarih gizli bir işarettir. Buna ebced hesabı denir.»
«هر حرفڭ بر عددی وار: ا بر، ب ایكی، ج اوچ، د درت. ی اون، ق یوز، غ بیڭ. حرفلری طوپلارسڭ، مجموع بر سنه ویریر.»|«Her harfin bir adedi var: elif bir, be iki, cim üç, dal dört. Ye on, kaf yüz, gayın bin. Harfleri toplarsan, mecmû' bir sene verir.»|«Her harfin bir sayısı var: elif bir, be iki, cim üç, dal dört. Ye on, kaf yüz, gayın bin. Harfleri toplarsan, toplam bir yıl verir.»
«ایشته عبرت: ٦٧٢. مولانانڭ وفاتی بو سنه‌ده‌در. خراب ٨٠٣ ایدر؛ عشق ایله كمال ٥٦١ ایدر. بلدة طیبة ایسه ٨٥٧؛ استانبولڭ فتحی!»|«İşte ibret: 672. Mevlânânın vefâtı bu senededir. Harâb 803 eder; aşk ile kemâl 561 eder. Belde-i tayyibe ise 857; İstanbulun fethi!»|«İşte ibret: 672. Mevlânâ'nın vefatı bu yıldadır. Harâb 803 eder; aşk ile kemâl 561 eder. Belde-i tayyibe ise 857; İstanbul'un fethi!»
«شاعرلر جامعلرڭ بناسنه، سبیللرڭ، چشمه‌لرڭ وقفنه، بر چوجوغڭ ولادتنه، بر مرحومڭ وفاتنه تاریخ یازارلردی.»|«Şâirler câmilerin binâsına, sebîllerin, çeşmelerin vakfına, bir çocuğun velâdetine, bir merhûmun vefâtına târih yazarlardı.»|«Şairler camilerin yapılışına, sebillerin, çeşmelerin vakfına, bir çocuğun doğumuna, bir rahmetlinin vefatına tarih yazarlardı.»
«تمام تاریخده بوتون حرفلر صاییلیر. بعضاً یالڭز نوقطه‌لی حرفلر صاییلیر؛ بوڭا مجوهر تاریخ دینیر.»|«Tamâm târihte bütün harfler sayılır. Ba'zan yalnız noktalı harfler sayılır; buna mücevher târih denir.»|«Tam tarihte bütün harfler sayılır. Bazen yalnız noktalı harfler sayılır; buna mücevher tarih denir.»
اوه دونركن علی كندی آدینی حساب ایتدی: ع ٧٠، ل ٣٠، ی ١٠؛ ١١٠. «بر كلمه‌ده بر سنه! نه كوزل بر هنر!» دیدی.|Eve dönerken Ali kendi adını hesâb etti: ayın 70, lâm 30, ye 10; 110. «Bir kelimede bir sene! Ne güzel bir hüner!» dedi.|Eve dönerken Ali kendi adını hesapladı: ayın 70, lâm 30, ye 10; 110. «Bir kelimede bir yıl! Ne güzel bir hüner!» dedi."""),
sorular=Q("""
كمال بك علی‌یی نره‌یه كوتوردی؟|Kemal Bey Ali'yi nereye götürdü?|اسكی بر جامعه|بر مطبعه‌یه|بر مكتبه
كتابه‌نڭ صوڭ مصراعی نه‌در؟|Kitâbenin son mısraı nedir?|بر تاریخ|بر دعا|بر آد
ابجده كوره ق قاچدر؟|Ebcede göre kaf kaçtır?|١٠٠|١٠|١٠٠٠
عبرت كیمڭ وفاتنی ویریر؟|İbret kimin vefâtını verir?|مولانانڭ|فاتحڭ|تیمورڭ
بلدة طیبة قاچ ایدر؟|Belde-i tayyibe kaç eder?|٨٥٧|٦٧٢|٨٠٣
یالڭز نوقطه‌لی حرفلر صاییلیرسه نه دینیر؟|Yalnız noktalı harfler sayılırsa ne denir?|مجوهر تاریخ|تمام تاریخ|مهمل تاریخ
علینڭ آدی قاچ ایدر؟|Alinin adı kaç eder?|١١٠|٦٦|١٠"""),
ozet=dict(tr="Kemal Bey bir caminin kitabesinde Ali'ye ebced hesabını ve tarih düşürmeyi öğretti; ibret, harâb ve belde-i tayyibe örneklerini hesapladılar.",parca="علی ابجد ایله تاریخ حساب ایتمكی اوكرندی.".split(),sahte=["رقم","یازمغی"])))
yaz(U)
