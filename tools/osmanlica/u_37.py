# Ünite 37 (Bölüm IV, 4) — Ön ve Son Ekler.
# Kaynaklar: İÜ AUZEF «Osmanlı Türkçesi» 7. ünite, başa gelen edatlar: bî- (olumsuzluk: bî-çâre, bî-pervâ), nâ- (nâ-tüvân, nâ-hoş),
#  ez- (ez-cümle), der- (der-akab), ber- (ber-devâm), bâ- (bâ-safâ), hem- (birliktelik: hem-derd, hem-râh, hem-şehr), tâ- (tâ-be-sabâh);
#  sona gelen ekler: -gâh (seher-gâh), -istân (bîmâr-istân hastane, gül-istân, zem-istân kış), -zâr (çemen-zâr, gül-zâr), -gede (âteş-gede),
#  -bân (bâğ-bân, pâs-bân bekçi), -ger (âhen-ger demirci, zer-ger kuyumcu), -dân (nemek-dân tuzluk, cüz-dân), -mend (derd-mend),
#  -nâk (ferah-nâk), -vâr (ümîd-vâr), -veş (meh-veş), -âsâ, -çe küçültme (derî-çe pencere). U. Gürsu (dergipark 158286): -kâr, -gâh,
#  -dân, -bân, -çe Türkçeye geçmiş isimden isim yapma ekleri. -hâne: AUZEF izafet-i maklûb örneği eczâ-hâne; tanıkta كتابخانه (40).
#  Yazım: gef ك (كلستان، آتشكده، آهنكر، زركر). Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-37",
giris=dict(baslik="Başa ve Sona Gelenler",cumleler=C("""
فارسیده بعض اكلر كلمه‌نڭ باشنه، بعضیلری صوڭنه كلیر.|Fârisîde bazı ekler kelimenin başına, bazıları sonuna gelir.|Farsçada bazı ekler kelimenin başına, bazıları sonuna gelir.
بی و نا اولومسزلق بیلدیریر: بیچاره، ناتوان.|Bî ve nâ olumsuzluk bildirir: bîçâre, nâtüvân.|Bî- ve nâ- olumsuzluk bildirir: bîçâre, nâtüvân.
هم برابرلك بیلدیریر: همراه، همدرد.|Hem beraberlik bildirir: hemrâh, hemderd.|Hem- beraberlik bildirir: hemrâh, hemderd.
ستان، زار، كده یر بیلدیریر: كلستان، چمنزار.|İstân, zâr, gede yer bildirir: gülistân, çemenzâr.|-istân, -zâr, -gede yer bildirir: gülistân, çemenzâr.
بان و كر ایش صاحبنی كوستریر: باغبان، آهنكر.|Bân ve ger iş sâhibini gösterir: bâğbân, âhenger.|-bân ve -ger meslek sahibini gösterir: bahçıvan, demirci.
علی بوكون حسنڭ خسته آرقداشنی بیمارستانده زیارت ایتدی.|Ali bugün Hasanın hasta arkadaşını bîmâristânda ziyâret etti.|Ali bugün Hasan'ın hasta arkadaşını hastanede ziyaret etti.""")),
gramer=dict(baslik="Farsça Ön ve Son Ekler",
aciklama="<p><b>Başa gelenler (edatlar):</b> <span class='fa'>بی</span> bî- «-sız»: <span class='fa'>بیچاره</span> bîçâre (çaresiz); <span class='fa'>نا</span> nâ- «değil»: <span class='fa'>ناتوان</span> nâtüvân (güçsüz), <span class='fa'>ناخوش</span> nâhoş; <span class='fa'>هم</span> hem- «beraber, aynı»: <span class='fa'>همراه</span> hemrâh (yoldaş), <span class='fa'>همدرد</span> hemderd, <span class='fa'>همشهری</span> hemşehrî. Ayrıca <span class='fa'>با</span> bâ- «ile», <span class='fa'>در</span> der- «-de», <span class='fa'>بر</span> ber- «üzere», <span class='fa'>تا</span> tâ- «-e kadar».</p><p><b>Sona gelenler:</b></p><p>Yer: <span class='fa'>ستان</span> -istân (<span class='fa'>كلستان</span> gülistân, <span class='fa'>بیمارستان</span> bîmâristân), <span class='fa'>زار</span> -zâr (<span class='fa'>چمنزار</span> çemenzâr), <span class='fa'>كده</span> -gede (<span class='fa'>آتشكده</span> âteşgede), <span class='fa'>كاه</span> -gâh, <span class='fa'>خانه</span> -hâne (<span class='fa'>كتابخانه</span> kitâbhâne). Zaman da bildirebilir: <span class='fa'>زمستان</span> zemistân (kış).</p><p>Meslek: <span class='fa'>بان</span> -bân (<span class='fa'>باغبان</span> bâğbân, <span class='fa'>پاسبان</span> pâsbân), <span class='fa'>كر</span> -ger (<span class='fa'>آهنكر</span> âhenger, <span class='fa'>زركر</span> zerger). Kap, alet: <span class='fa'>دان</span> -dân (<span class='fa'>نمكدان</span> nemekdân). Sahiplik: <span class='fa'>مند</span> -mend (<span class='fa'>دردمند</span> derdmend), <span class='fa'>وار</span> -vâr (<span class='fa'>امیدوار</span> ümîdvâr), <span class='fa'>ناك</span> -nâk. Küçültme: <span class='fa'>چه</span> -çe (<span class='fa'>دریچه</span> derîçe, küçük kapı, pencere).</p>",
tablolar=[dict(baslik="Başa gelenler",satirlar=[["Ek","Anlam","Örnek"],["بی","-sız","بیچاره bîçâre"],["نا","değil","ناتوان nâtüvân · ناخوش nâhoş"],["هم","beraber","همراه hemrâh · همدرد hemderd"],["با","ile","باصفا bâsafâ"]]),
 dict(baslik="Sona gelenler",satirlar=[["Ek","Anlam","Örnek"],["ستان","yer, zaman","كلستان · زمستان"],["زار","yer (bol)","چمنزار çemenzâr"],["كده","yer","آتشكده âteşgede"],["خانه","ev, yer","كتابخانه kitâbhâne"],["بان","bekleyen","باغبان · پاسبان"],["كر","yapan","آهنكر · زركر"],["دان","kap","نمكدان nemekdân"],["مند / وار","sahip","دردمند · امیدوار"],["چه","küçültme","دریچه derîçe"]])],
kartBaslik="Yeni bilgiler (dokun, dinle)",
kartlar=[["بی","-sız","bîçâre"],["نا","değil","nâtüvân"],["هم","beraber","hemrâh"],["ستان","yer","gülistân"],["بان","bekleyen","bâğbân"],["كر","yapan","âhenger"]],
notlar=["<b>Türkçede yaşayanlar:</b> bahçıvan (bâğbân), demirci (âhenger), kuyumcu (zerger), hemşeri (hemşehrî), biçare, dertmend, ümitvar... Çoğu bugün de kullanılır.","<b>Yazım:</b> Ön ekler çoğu zaman kelimeye bitişik yazılır (<span class='fa'>بیچاره</span>); bazen araya boşluk ya da yarım boşluk konur (<span class='fa'>بی‌پروا</span>)."],
ornekler=C("""
بیچاره|bîçâre|
ناتوان|nâtüvân|
همراه|hemrâh|
همشهری|hemşehrî|
بیمارستان|bîmâristân|
كلستان|gülistân|
چمنزار|çemenzâr|
باغبان|bâğbân|
آهنكر|âhenger|
امیدوار|ümîdvâr|""")),
bosluk=bosluk("""
چاره‌سز آدم ___ در.|بیچاره|ناچاره|همچاره|Çaresiz adam bîçâredir.
یول آرقداشی ___ در.|همراه|بیراه|ناراه|Yol arkadaşı hemrâhdır.
خسته‌لرڭ یاتدیغی یر ___ در.|بیمارستان|بیمارزار|بیماردان|Hastaların yattığı yer bîmâristândır.
كوللرڭ چوق اولدیغی یر ___ در.|كلستان|كلبان|كلكر|Güllerin çok olduğu yer gülistândır.
باغچه‌یه باقان ___ در.|باغبان|باغكر|باغدان|Bahçeye bakan bâğbândır.
دمیرجی‌یه ___ دینیر.|آهنكر|آهنبان|آهندان|Demirciye âhenger denir.
طوز قویولان قاب ___ در.|نمكدان|نمكبان|نمكزار|Tuz koyulan kap nemekdândır.
امیدی اولان ___ در.|امیدوار|بی‌امید|ناامید|Ümidi olan ümîdvârdır."""),
secim=secim("""
ناتوان|بی‌توانستان|Nâ- + tüvân: güçsüz.|«Nâtüvân» hangisi?
ناخوش|همخوش|Nâ- + hoş: hoş olmayan, hasta.|«Nâhoş» hangisi?
همدرد|بی‌دردمند|Hem- + derd: aynı dertten.|«Hemderd» hangisi?
همشهری|شهرهم|Hem- + şehr: aynı şehirden.|«Hemşehrî» hangisi?
زمستان|زمكده|Zem + -istân: kış.|«Zemistân» (kış) hangisi?
آتشكده|آتشدان|-gede: yer.|«Âteşgede» hangisi?
پاسبان|پاسكر|-bân: bekleyen.|«Pâsbân» (bekçi) hangisi?
دریچه|درستان|-çe: küçültme.|«Derîçe» hangisi?"""),
diyaloglar=[dict(baslik="Hastane Ziyareti",durum="Ali ile Hasan, hastanede yatan sınıf arkadaşları Mehmed'i ziyaret ediyor.",kisiler={"Ali":1,"Hasan":2,"Mehmed":3},satirlar=D("""
Hasan|مكتب آرقداشمز محمد بیمارستانده یاتیور.|Mektep arkadaşımız Mehmed bîmâristânda yatıyor.|Okul arkadaşımız Mehmed hastanede yatıyor.
Ali|بیمارستان؛ بیمار خسته، ستان یر. خسته‌لر یری!|Bîmâristân; bîmâr hasta, istân yer. Hastalar yeri!
Mehmed|خوش كلدڭز! بن ناتوانم، امّا ایوییم.|Hoş geldiniz! Ben nâtüvânım, ammâ iyiyim.|Hoş geldiniz! Ben güçsüzüm ama iyiyim.
Hasan|بز سنڭ همدردڭز. سنی اونوتمادق.|Biz senin hemderdiniz. Seni unutmadık.|Biz senin dert ortağınız. Seni unutmadık.
Ali|سڭا بر كلستاندن كوللر كتیردك.|Sana bir gülistândan güller getirdik.|Sana bir gül bahçesinden güller getirdik.
Mehmed|نه كوزل! باغبانه تشكر ایدرم.|Ne güzel! Bâğbâna teşekkür ederim.|Ne güzel! Bahçıvana teşekkür ederim.
Hasan|دریچه‌دن چمنزاری كوریور میسڭ؟|Derîçeden çemenzârı görüyor musun?|Pencereden çayırlığı görüyor musun?
Mehmed|اوت؛ زمستان بیتنجه اوراده اوینارز.|Evet; zemistân bitince orada oynarız.|Evet; kış bitince orada oynarız.
Ali|امیدوار اول؛ یاقینده چیقارسڭ.|Ümîdvâr ol; yakında çıkarsın.|Ümitli ol; yakında çıkarsın.
Mehmed|سز ایو همراهلرسڭز.|Siz iyi hemrâhlarsınız.|Siz iyi yol arkadaşlarısınız.
Hasan|كتابخانه‌دن سڭا بر كتاب ده كتیردم.|Kitâbhâneden sana bir kitap da getirdim.|Kütüphaneden sana bir kitap da getirdim.
Mehmed|بیچاره دكلم آرتق؛ دوستلرم وار!|Bîçâre değilim artık; dostlarım var!|Artık çaresiz değilim; dostlarım var!"""))],
esle=esle("""
بیچاره|چاره‌سز
همراه|یول آرقداشی
بیمارستان|خسته‌لر یری
باغبان|باغچه‌یه باقان
آهنكر|دمیرجی
نمكدان|طوزلق"""),
okuma=dict(baslik="فارسی اكلر",baslikTr="Farsça Ekler",paragraflar=P("""
فارسیده بعض اكلر كلمه‌نڭ باشنه كلیر. بی و نا اولومسزلق، هم برابرلك بیلدیریر: بیچاره، ناتوان، ناخوش؛ همراه، همدرد، همشهری.|Fârisîde bazı ekler kelimenin başına gelir. Bî ve nâ olumsuzluk, hem beraberlik bildirir: bîçâre, nâtüvân, nâhoş; hemrâh, hemderd, hemşehrî.|Farsçada bazı ekler kelimenin başına gelir. Bî- ve nâ- olumsuzluk, hem- beraberlik bildirir: bîçâre, nâtüvân, nâhoş; hemrâh, hemderd, hemşehrî.
بعض اكلر صوڭه كلیر و یر بیلدیریر: بیمارستان، كلستان، چمنزار، آتشكده، كتابخانه. زمستان ایسه زمان بیلدیریر.|Bazı ekler sona gelir ve yer bildirir: bîmâristân, gülistân, çemenzâr, âteşgede, kitâbhâne. Zemistân ise zaman bildirir.
بان و كر ایش صاحبنی، دان قابی، مند و وار صاحبلكی، چه كوچوكلگی بیلدیریر: باغبان، پاسبان، آهنكر، زركر، نمكدان، دردمند، امیدوار، دریچه.|Bân ve ger iş sâhibini, dân kabı, mend ve vâr sâhibliği, çe küçüklüğü bildirir: bâğbân, pâsbân, âhenger, zerger, nemekdân, derdmend, ümîdvâr, derîçe.|-bân ve -ger meslek sahibini, -dân kabı, -mend ve -vâr sahipliği, -çe küçüklüğü bildirir: bâğbân, pâsbân, âhenger, zerger, nemekdân, derdmend, ümîdvâr, derîçe."""),
sorular=Q("""
بی نه بیلدیریر؟|Bî ne bildirir?|اولومسزلق|برابرلك|یر
همراه نه دیمكدر؟|Hemrâh ne demektir?|یول آرقداشی|یولسز|یول كوسترن
كلستان نه‌در؟|Gülistân nedir?|كول باغچه‌سی|كول صاتان|كوچوك كول
آهنكر كیمدر؟|Âhenger kimdir?|دمیرجی|بكچی|باغچوان
دریچه‌ده چه نه بیلدیریر؟|Derîçede çe ne bildirir?|كوچوكلك|یر|صاحبلك""")),
kur=kur("""
Mehmed bîmâristânda yatıyor.|محمد بیمارستانده یاتیور.|كلستانده چمنزارده
Biz senin hemderdiniz.|بز سنڭ همدردڭز.|همراهڭز بیچاره
Ümîdvâr ol.|امیدوار اول.|ناتوان دكل
Bâğbân gülleri suladı.|باغبان كوللری صولادی.|آهنكر دمیری"""),
kelimeler=kelime("""
بیچاره|bîçâre|çaresiz|sıfat|Farsça|چاره‌سز|çaresiz|بیچاره دكلم.|Bîçâre değilim.|Çaresiz değilim.|بیچاره
ناتوان|nâtüvân|güçsüz|sıfat|Farsça|كوچسز|güçsüz|ناتوانم امّا ایوییم.|Nâtüvânım ammâ iyiyim.|Güçsüzüm ama iyiyim.|ناتوان ناتوانم
ناخوش|nâhoş|hoş olmayan; hasta|sıfat|Farsça|خوش اولمایان|hoş olmayan|ناخوش بر خبر.|Nâhoş bir haber.|Hoş olmayan bir haber.|ناخوش
همدرد|hemderd|dert ortağı|isim|Farsça|دردی بر اولان|derdi bir olan|بز سنڭ همدردڭز.|Biz senin hemderdiniz.|Biz senin dert ortağınız.|همدرد همدردڭز
همراه|hemrâh|yol arkadaşı|isim|Farsça|یول آرقداشی|yol arkadaşı|ایو بر همراه.|İyi bir hemrâh.|İyi bir yol arkadaşı.|همراه همراهلرسڭز همراهڭزز
همشهری|hemşehrî|hemşeri|isim|Farsça|عینی شهردن اولان|aynı şehirden olan|بز همشهرییز.|Biz hemşehrîyiz.|Biz hemşeriyiz.|همشهری همشهرییز همشهریسی
بیمارستان|bîmâristân|hastane|isim|Farsça|خسته‌لر یری|hastalar yeri|بیمارستانده یاتیور.|Bîmâristânda yatıyor.|Hastanede yatıyor.|بیمارستان بیمارستانده بیمارستانه بیمارستانڭ
كلستان|gülistân|gül bahçesi|isim|Farsça|كول باغچه‌سی|gül bahçesi|بر كلستان كوردك.|Bir gülistân gördük.|Bir gül bahçesi gördük.|كلستان كلستاندن كلستانه
زمستان|zemistân|kış|isim|Farsça|قیش|kış|زمستان بیتنجه.|Zemistân bitince.|Kış bitince.|زمستان
چمنزار|çemenzâr|çayırlık|isim|Farsça|چایرلق|çayırlık|چمنزارده اوینارز.|Çemenzârda oynarız.|Çayırlıkta oynarız.|چمنزار چمنزاری چمنزارده
آتشكده|âteşgede|ateşgede|isim|Farsça|آتش یری|ateş yeri|اسكی بر آتشكده.|Eski bir âteşgede.|Eski bir ateşgede.|آتشكده آتشكده‌نڭ
باغبان|bâğbân|bahçıvan|isim|Farsça|باغچه‌یه باقان|bahçeye bakan|باغبان كوللری صولادی.|Bâğbân gülleri suladı.|Bahçıvan gülleri suladı.|باغبان باغبانه
پاسبان|pâsbân|bekçi|isim|Farsça|بكچی|bekçi|بیمارستانڭ پاسبانی.|Bîmâristânın pâsbânı.|Hastanenin bekçisi.|پاسبان پاسبانی
آهنكر|âhenger|demirci|isim|Farsça|دمیرجی|demirci|آهنكر دمیری دوكر.|Âhenger demiri döğer.|Demirci demiri döver.|آهنكر
زركر|zerger|kuyumcu|isim|Farsça|آلتون ایشلین|altın işleyen|زركرڭ دكانی.|Zergerin dükkânı.|Kuyumcunun dükkânı.|زركر زركرڭ
نمكدان|nemekdân|tuzluk|isim|Farsça|طوز قابی|tuz kabı|كوموش بر نمكدان.|Gümüş bir nemekdân.|Gümüş bir tuzluk.|نمكدان
دردمند|derdmend|dertli|sıfat|Farsça|دردلی|dertli|دردمند بر آنه.|Derdmend bir anne.|Dertli bir anne.|دردمند
امیدوار|ümîdvâr|umutlu|sıfat|Farsça|امیدی اولان|ümidi olan|امیدوار اول.|Ümîdvâr ol.|Umutlu ol.|امیدوار
دریچه|derîçe|küçük kapı, pencere|isim|Farsça|كوچوك قاپی، پنجره|küçük kapı, pencere|دریچه‌دن باقدی.|Derîçeden baktı.|Pencereden baktı.|دریچه دریچه‌دن
كتابخانه|kitâbhâne|kütüphane|isim|Farsça|كتاب اوی|kitap evi|كتابخانه‌دن بر كتاب.|Kitâbhâneden bir kitap.|Kütüphaneden bir kitap.|كتابخانه كتابخانه‌دن"""),
hikaye=dict(baslik="بیمارستانده بر زیارت",baslikTr="Hastanede Bir Ziyaret",paragraflar=P("""
زمستانڭ صوڭ كونلرنده حسنڭ همشهریسی و صنف آرقداشلری محمد خسته‌لندی. ناخوش بر خبر ایدی؛ محمدی بیمارستانه كوتوردیلر.|Zemistânın son günlerinde Hasanın hemşehrîsi ve sınıf arkadaşları Mehmed hastalandı. Nâhoş bir haber idi; Mehmedi bîmâristâna götürdüler.|Kışın son günlerinde Hasan'ın hemşerisi ve sınıf arkadaşları Mehmed hastalandı. Hoş olmayan bir haberdi; Mehmed'i hastaneye götürdüler.
علی ایله حسن اونی زیارته كیتمك ایسته‌دیلر. یولده بر كلستانه اوغرادیلر. باغبان اونلره بر دمت كول ویردی: «خسته‌یه سلامی ایلت» دیدی.|Ali ile Hasan onu ziyârete gitmek istediler. Yolda bir gülistâna uğradılar. Bâğbân onlara bir demet gül verdi: «Hastaya selâmı ilet» dedi.|Ali ile Hasan onu ziyarete gitmek istediler. Yolda bir gül bahçesine uğradılar. Bahçıvan onlara bir demet gül verdi: «Hastaya selamı ilet» dedi.
چارشودن كچركن بر آهنكر دمیر دوكیوردی؛ یانده بر زركرڭ دكاننده كوموش بر نمكدان پارلایوردی. علی: «آهنكر، زركر؛ هپسی كر ایله!» دیدی.|Çarşıdan geçerken bir âhenger demir döğüyordu; yanda bir zergerin dükkânında gümüş bir nemekdân parlıyordu. Ali: «Âhenger, zerger; hepsi ger ile!» dedi.|Çarşıdan geçerken bir demirci demir dövüyordu; yanda bir kuyumcunun dükkânında gümüş bir tuzluk parlıyordu. Ali: «Âhenger, zerger; hepsi -ger ile!» dedi.
بیمارستانڭ قاپیسنده پاسبان اونلری ایچری آلدی. محمدڭ آنه‌سی دردمند ایدی؛ امّا محمد كولدی: «ناتوانم، امّا بیچاره دكلم» دیدی.|Bîmâristânın kapısında pâsbân onları içeri aldı. Mehmedin annesi derdmend idi; ammâ Mehmed güldü: «Nâtüvânım, ammâ bîçâre değilim» dedi.|Hastanenin kapısında bekçi onları içeri aldı. Mehmed'in annesi dertliydi; ama Mehmed güldü: «Güçsüzüm ama çaresiz değilim» dedi.
حسن كتابخانه‌دن بر كتاب كتیرمشدی: اسكی بر آتشكده‌نڭ حكایه‌سی. «بز سنڭ همدردڭز و همراهڭزز» دیدی.|Hasan kitâbhâneden bir kitap getirmişti: eski bir âteşgedenin hikâyesi. «Biz senin hemderdiniz ve hemrâhınızız» dedi.|Hasan kütüphaneden bir kitap getirmişti: eski bir ateşgedenin hikâyesi. «Biz senin dert ortağın ve yol arkadaşınız» dedi.
محمد دریچه‌دن دیشاری باقدی. چمنزار ایلك یشیللكله دولمشدی. «باهار كلیور» دیدی.|Mehmed derîçeden dışarı baktı. Çemenzâr ilk yeşillikle dolmuştu. «Bahar geliyor» dedi.|Mehmed pencereden dışarı baktı. Çayırlık ilk yeşillikle dolmuştu. «Bahar geliyor» dedi.
علی: «امیدوار اول؛ زمستان بیتنجه چمنزارده برابر اوینارز» دیدی. اوچی ده كولدیلر.|Ali: «Ümîdvâr ol; zemistân bitince çemenzârda beraber oynarız» dedi. Üçü de güldüler.|Ali: «Umutlu ol; kış bitince çayırlıkta beraber oynarız» dedi. Üçü de güldüler."""),
sorular=Q("""
محمد نره‌یه كوتورولدی؟|Mehmed nereye götürüldü?|بیمارستانه|كتابخانه‌یه|كلستانه
كوللری كیم ویردی؟|Gülleri kim verdi?|باغبان|پاسبان|آهنكر
زركرڭ دكاننده نه پارلایوردی؟|Zergerin dükkânında ne parlıyordu?|نمكدان|دمیر|كول
قاپیده كیم واردی؟|Kapıda kim vardı?|پاسبان|باغبان|زركر
محمد كندینی ناصل آڭلاتدی؟|Mehmed kendini nasıl anlattı?|ناتوان امّا بیچاره دكل|امیدسز|دلشاد
حسن نه كتیرمشدی؟|Hasan ne getirmişti?|بر كتاب|بر نمكدان|كوللر
محمد دریچه‌دن نه كوردی؟|Mehmed derîçeden ne gördü?|چمنزار|دڭز|قار"""),
ozet=dict(tr="Ali ile Hasan hastanedeki arkadaşları Mehmed'i bahçıvanın verdiği güllerle ziyaret ettiler; yolda ve hastanede Farsça ön ve son ekli kelimeleri gördüler.",parca="علی ایله حسن محمدی بیمارستانده زیارت ایتدیلر.".split(),sahte=["كلستانده","كیتمدیلر"])))
yaz(U)
