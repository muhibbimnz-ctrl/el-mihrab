# Ünite 46 (Bölüm V, 8) — Genel Tekrar.
# Kaynak: Bu ünite yeni kaide getirmez; 1–45. ünitelerin kaideleri (her birinin başındaki kaynaklar) karışık metinlerle tekrar edilir:
#  Türkçe ekler (II), Arapça vezinler ve çokluklar (III), Farsça terkip ve ekler (IV), tarih, ebced, mektup, gazete, şiir (V).
#  Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-46",
giris=dict(baslik="Büyük Tekrar",cumleler=C("""
بر كلمه‌یی اوقومق ایچون اول اصلنی بول: تركجه می، عربی می، فارسی می؟|Bir kelimeyi okumak için evvel aslını bul: Türkçe mi, Arabî mi, Fârisî mi?|Bir kelimeyi okumak için önce aslını bul: Türkçe mi, Arapça mı, Farsça mı?
تركجه كلمه‌ده كوكی بول، اكلری آییر.|Türkçe kelimede kökü bul, ekleri ayır.
عربی كلمه‌ده كوكی بول، وزنی طانی.|Arabî kelimede kökü bul, vezni tanı.|Arapça kelimede kökü bul, vezni tanı.
فارسی تركیبده اسره‌یی اونوتمه.|Fârisî terkîbde esreyi unutma.|Farsça tamlamada esreyi unutma.
اڭ ایوسی چوق اوقومق و تكرار ایتمكدر.|En iyisi çok okumak ve tekrâr etmektir.
بو هفته مكتبده ییل صوڭی امتحانی واردی.|Bu hafta mektepte yıl sonu imtihânı vardı.|Bu hafta okulda yıl sonu sınavı vardı.""")),
gramer=dict(baslik="Bir Metni Çözme Yolu",
aciklama="<p>Artık Osmanlıca bir metinde karşına çıkacak unsurların hepsini gördün. Bilmediğin bir kelimeyle karşılaşınca şu sırayı izle:</p><p><b>1) Kökeni:</b> <span class='fa'>ث ح خ ذ ص ض ط ظ ع</span> gibi harfler varsa kelime büyük ihtimalle <b>Arapçadır</b> (23. ünite). <span class='fa'>پ چ ژ</span> ya da <span class='fa'>ـستان، ـدار، ـكار</span> gibi ekler Farsçayı gösterir (IV. bölüm). Türkçe ekler (<span class='fa'>ـلر، ـده، ـدی، ـیور</span>) kelimenin sonundadır (II. bölüm).</p><p><b>2) Arapça kelimede vezin:</b> Kökü bul, vezne vur: <span class='fa'>مكتوب</span> = <span class='fa'>مفعول</span> (yazılmış), <span class='fa'>معلم</span> = mezîd ism-i fâil, <span class='fa'>علما</span> = kırık çokluk.</p><p><b>3) Tamlama:</b> İki Arapça-Farsça kelime yan yanaysa araya esre koyup dene: <span class='fa'>باب عالی</span> bâb-ı âlî. <span class='fa'>ال</span> görürsen Arapça tamlama ya da kalıp ifade düşün: <span class='fa'>دارالفنون</span>، <span class='fa'>فی‌الحال</span>.</p><p><b>4) Cümle:</b> Önce sondaki fiili bul, sonra özneyi; aradaki uzun tamlamaları en son çöz (42. ünite).</p><p><b>5) Lügat:</b> Kelimeyi lügatte ararken Arapça kelimeyi çoğu zaman kökünden, Farsça ve Türkçe kelimeyi yazıldığı gibi ara.</p>",
tablolar=[dict(baslik="Ne nereden?",satirlar=[["İşaret","Köken","Ünite"],["ث ح خ ذ ض ظ ع","Arapça","23"],["م + vezin (مفعول، مفعل)","Arapça","27–30"],["ـات، ـین، kırık çokluk","Arapça","31–32"],["ـان، ـها","Farsça","34"],["ـِ izafet","Farsça kural","35"],["ـدار، ـستان، بی، نا","Farsça","36–37"],["ـلر، ـده، ـدی، ـیور","Türkçe","10–22"]])],
kartBaslik="Hatırla (dokun, dinle)",
kartlar=[["مكتوب","مفعول","mektûb"],["علما","kırık çokluk","ulemâ"],["معلمین","-în çokluğu","muallimîn"],["باب عالی","Farsça terkip","bâb-ı âlî"],["فی‌الحال","Arapça kalıp","fi'l-hâl"],["اوقویور","Türkçe ek","okuyor"]],
notlar=["<b>Sabır:</b> Osmanlıca okuma, bir dil gibi zamanla gelişir. Her gün birkaç satır oku; bilmediğin kelimeyi lügatten bul, defterine yaz.","<b>Rik'a:</b> Nesihi rahat okuyabiliyorsan Bölüm VI'ya (rik'a) geçebilirsin; mektup ve belgeler çoğu zaman rik'a ile yazılmıştır."],
ornekler=C("""
تكرار|tekrâr|
امتحان|imtihân|
مطالعه|mütâlaa|
لغت|lügat|
قاموس|kâmûs|
ترجمه|tercüme|
تلفظ|telaffuz|
اشتباه|iştibâh|
شهادتنامه|şehâdetnâme|
مكافات|mükâfât|""")),
bosluk=bosluk("""
مكتوب كلمه‌سی ___ وزننده‌در.|مفعول|فاعل|افعل|Mektûb kelimesi mef'ûl veznindedir.
علما بر ___ دیر.|جمع مكسر|تثنیه|مصدر|Ulemâ bir cem'-i mükesserdir.
باب عالی بر ___ در.|تركیب وصفی|جمع سالم|اسم آلت|Bâb-ı âlî bir terkîb-i vasfîdir.
كلستانده‌كی ستان ___ بیلدیریر.|یر|زمان|چوقلق|Gülistândaki istân yer bildirir.
رومی ١٣٢٤ میلادی ___ در.|١٩٠٨|١٩٠٠|١٣٢٤|Rûmî 1324 mîlâdî 1908'dir.
عبرت كلمه‌سنڭ ابجدی ___ در.|٦٧٢|٨٥٧|٦٦|İbret kelimesinin ebcedi 672'dir.
عرضحال «اول بابده امر و ___» ایله بیتر.|فرمان|سلام|دعا|Arzuhâl «ol bâbda emr ü fermân» ile biter.
غزلڭ صوڭ بیتنه ___ دینیر.|مقطع|مطلع|ردیف|Gazelin son beytine makta denir."""),
secim=secim("""
مطالعه|مطالعت|Mütâlaa: he ile biter.|«Mütâlaa» hangisi?
قاموس|قاموص|Kâmûs: sin ile.|«Kâmûs» (lügat) hangisi?
ترجمه|ترجمت|Tercüme: he ile biter.|«Tercüme» hangisi?
اشتباه|اشتبا|İştibâh: he ile biter.|«İştibâh» (şüphe) hangisi?
موفقیت|موفقیه|Muvaffakiyet: te ile biter.|«Muvaffakiyet» hangisi?
تبریك|تبریق|Tebrîk: kef ile.|«Tebrîk» hangisi?
اجتهاد|اجتهات|İctihâd: dal ile biter.|«İctihâd» hangisi?
ماهر|مهیر|Mâhir: fâil vezni.|«Mâhir» (usta) hangisi?"""),
diyaloglar=[dict(baslik="Yıl Sonu İmtihanı",durum="Okulda yıl sonu sınavı; mümtehin Ali'ye bir metin okutuyor, Hoca Efendi dinliyor.",kisiler={"Mümtehin":3,"Ali":1,"Hoca Efendi":5},satirlar=D("""
Mümtehin|علی افندی، بو متنی اوقو و آڭلات.|Ali Efendi, bu metni oku ve anlat.
Ali|«باب عالیده یڭی بر مكتب افتتاح اولونمشدر.»|«Bâb-ı Âlîde yeni bir mektep iftitâh olunmuştur.»
Mümtehin|باب عالی ناصل بر تركیبدر؟|Bâb-ı Âlî nasıl bir terkîbdir?
Ali|تركیب وصفیدر: باب قاپی، عالی یوجه.|Terkîb-i vasfîdir: bâb kapı, âlî yüce.
Mümtehin|افتتاح هانكی بابدندر؟|İftitâh hangi bâbdandır?
Ali|افتعال بابندندر؛ آچیلیش دیمكدر.|İfti'âl bâbındandır; açılış demektir.
Mümtehin|یا مكتب؟|Ya mekteb?
Ali|اسم مكاندر: یازی اوكرنیلن یر.|İsm-i mekândır: yazı öğrenilen yer.
Hoca Efendi|آفرین. تلفظی ده طوغرو.|Aferin. Telaffuzu da doğru.
Mümtehin|صوڭ سؤال: ١٣١٦ رومی هانكی میلادی سنه‌در؟|Son suâl: 1316 rûmî hangi mîlâdî senedir?|Son soru: 1316 rûmî hangi milâdî yıldır?
Ali|٥٨٤ اكلرز: ١٩٠٠.|584 ekleriz: 1900.
Mümtehin|تبریك ایدرم؛ شهادتنامه‌ڭی آله‌بیلیرسڭ.|Tebrîk ederim; şehâdetnâmeni alabilirsin.|Tebrik ederim; diplomanı alabilirsin."""))],
esle=esle("""
تكرار|یڭیدن یاپمه
امتحان|صینامه
لغت|كلمه، سوزلك
ترجمه|بر دلدن باشقه دله چویرمه
شهادتنامه|دیپلوما
مكافات|اودول"""),
okuma=dict(baslik="بر متنی چوزمك",baslikTr="Bir Metni Çözmek",paragraflar=P("""
بیلمدیكڭ بر كلمه‌یی كوردیكڭده اول اصلنی دوشون. ث، ح، ذ، ض، ظ، ع كبی حرفلر عربی‌یی، پ، چ و ستان، دار كبی اكلر فارسی‌یی كوستریر.|Bilmediğin bir kelimeyi gördüğünde evvel aslını düşün. Se, ha, zel, dad, zı, ayın gibi harfler Arabîyi, pe, çe ve istân, dâr gibi ekler Fârisîyi gösterir.|Bilmediğin bir kelimeyi gördüğünde önce aslını düşün. Se, ha, zel, dad, zı, ayın gibi harfler Arapçayı, pe, çe ve -istân, -dâr gibi ekler Farsçayı gösterir.
عربی كلمه‌ده كوكی بول و وزنه اور: مكتوب مفعول، معلم مزید فاعل، علما جمع مكسر. فارسی تركیبده آرایه اسره قوی: باب عالی.|Arabî kelimede kökü bul ve vezne vur: mektûb mef'ûl, muallim mezîd fâil, ulemâ cem'-i mükesser. Fârisî terkîbde araya esre koy: bâb-ı âlî.|Arapça kelimede kökü bul ve vezne vur: mektûb mef'ûl, muallim mezîd fâil, ulemâ kırık çokluk. Farsça tamlamada araya esre koy: bâb-ı âlî.
اوزون بر جمله‌ده اول صوڭنده‌كی فعلی بول. صوكره كیم، نره‌ده، نه زمان صورولرینی صور. بیلمدیكڭ كلمه‌یی لغتدن آرا و دفترڭه یاز.|Uzun bir cümlede evvel sonundaki fiili bul. Sonra kim, nerede, ne zaman sorularını sor. Bilmediğin kelimeyi lügatten ara ve defterine yaz.|Uzun bir cümlede önce sonundaki fiili bul. Sonra kim, nerede, ne zaman sorularını sor. Bilmediğin kelimeyi lügatten ara ve defterine yaz."""),
sorular=Q("""
ع حرفی هانكی دیلی كوستریر؟|Ayın harfi hangi dili gösterir?|عربی|فارسی|تركجه
ستان اكی هانكی دیلدندر؟|İstân eki hangi dildendir?|فارسی|عربی|تركجه
علما نه‌در؟|Ulemâ nedir?|جمع مكسر|تثنیه|مصدر
اوزون جمله‌ده اول نه بولونور؟|Uzun cümlede evvel ne bulunur?|صوڭنده‌كی فعل|ایلك كلمه|بر صفت
بیلینمین كلمه نره‌دن آرانیر؟|Bilinmeyen kelime nereden aranır?|لغتدن|غزته‌دن|تقویمدن""")),
kur=kur("""
Önce kökü bul.|اول كوكی بول.|صوكره اكی
Ulemâ bir kırık çokluktur.|علما بر جمع مكسردر.|تثنیه مصدر
Ali imtihânı kazandı.|علی امتحانی قازاندی.|غائب ایتدی
Kelimeyi lügatten ara.|كلمه‌یی لغتدن آرا.|قاموسه یاز"""),
kelimeler=kelime("""
تكرار|tekrâr|yineleme|isim|Arapça|یڭیدن یاپمه|yeniden yapma|درسی تكرار ایت.|Dersi tekrâr et.|Dersi tekrarla.|تكرار
امتحان|imtihân|sınav|isim|Arapça|صینامه|sınama|ییل صوڭی امتحانی.|Yıl sonu imtihânı.|Yıl sonu sınavı.|امتحان امتحانی
مطالعه|mütâlaa|okuyup inceleme|isim|Arapça|دقتله اوقومه|dikkatle okuma|هر كون مطالعه ایدر.|Her gün mütâlaa eder.|Her gün okuyup inceler.|مطالعه
لغت|lügat|kelime; sözlük|isim|Arapça|سوزلك|sözlük|لغتدن آرادی.|Lügatten aradı.|Sözlükten aradı.|لغت لغتدن لغته لغتی
قاموس|kâmûs|büyük sözlük|isim|Arapça|بیوك لغت|büyük lügat|قاموسه باقدی.|Kâmûsa baktı.|Sözlüğe baktı.|قاموس قاموسه
ترجمه|tercüme|çeviri|isim|Arapça|بر دلدن باشقه دله چویرمه|bir dilden başka dile çevirme|بو بر ترجمه‌در.|Bu bir tercümedir.|Bu bir çeviridir.|ترجمه ترجمه‌سنی
تلفظ|telaffuz|söyleyiş|isim|Arapça|سویله‌ییش|söyleyiş|تلفظی طوغرو.|Telaffuzu doğru.||تلفظ تلفظی
اشتباه|iştibâh|şüphe; yanılma|isim|Arapça|شبهه|şüphe|بر اشتباه اولدی.|Bir iştibâh oldu.|Bir yanılma oldu.|اشتباه
موفقیت|muvaffakiyet|başarı|isim|Arapça|باشاری|başarı|موفقیتڭی تبریك ایدرم.|Muvaffakiyetini tebrîk ederim.|Başarını kutlarım.|موفقیت موفقیتڭی
غیرت|gayret|çaba|isim|Arapça|چالیشمه|çalışma|غیرت ایت.|Gayret et.||غیرت غیرتله غیرتڭی
شهادتنامه|şehâdetnâme|diploma|isim|Arapça-Farsça|بیتیرمه كاغدی|bitirme kâğıdı|شهادتنامه‌سنی آلدی.|Şehâdetnâmesini aldı.|Diplomasını aldı.|شهادتنامه شهادتنامه‌ڭی شهادتنامه‌سنی شهادتنامه‌سی
مكافات|mükâfât|ödül|isim|Arapça|اودول|ödül|بر مكافات آلدی.|Bir mükâfât aldı.|Bir ödül aldı.|مكافات
تحسین|tahsîn|beğenme, övme|isim|Arapça|بكنمه|beğenme|هركس تحسین ایتدی.|Herkes tahsîn etti.|Herkes beğendi.|تحسین
تبریك|tebrîk|kutlama|isim|Arapça|قوتلامه|kutlama|تبریك ایدرم.|Tebrîk ederim.|Kutlarım.|تبریك
سعی|sa'y|çalışma, emek|isim|Arapça|چالیشمه|çalışma|سعی و غیرت.|Sa'y ve gayret.|Emek ve çaba.|سعی سعیڭ سعیڭڭ
ممتحن|mümtehin|sınav yapan|isim|Arapça|امتحان ایدن|imtihân eden|ممتحن صوردی.|Mümtehin sordu.|Sınav yapan sordu.|ممتحن
جدیت|ciddiyet|ciddilik|isim|Arapça|جدی اولمه|ciddî olma|جدیتله چالیشدی.|Ciddiyetle çalıştı.|Ciddiyetle çalıştı.|جدیت جدیتله
اجتهاد|ictihâd|çabalama|isim|Arapça|چوق چالیشمه|çok çalışma|اجتهاد ایله.|İctihâd ile.|Çok çalışarak.|اجتهاد اجتهادڭڭ
ماهر|mâhir|usta|sıfat|Arapça|اوستا|usta|ماهر بر اوقویوجی.|Mâhir bir okuyucu.|Usta bir okuyucu.|ماهر
املا|imlâ|yazım|isim|Arapça|یازی قاعده‌لری|yazı kaideleri|املاسی طوغرو.|İmlâsı doğru.|Yazımı doğru.|املا املاسی"""),
hikaye=dict(baslik="ییل صوڭی",baslikTr="Yıl Sonu",paragraflar=P("""
حزیران كلمشدی. مكتبده ییل صوڭی امتحانی واردی. علی بوتون ییل جدیتله چالیشمشدی؛ هر آقشام كمال بكله مطالعه ایتمش، درسلری تكرار ایتمشدی.|Haziran gelmişti. Mektepte yıl sonu imtihânı vardı. Ali bütün yıl ciddiyetle çalışmıştı; her akşam Kemal Beyle mütâlaa etmiş, dersleri tekrâr etmişti.|Haziran gelmişti. Okulda yıl sonu sınavı vardı. Ali bütün yıl ciddiyetle çalışmıştı; her akşam Kemal Bey'le okuyup incelemiş, dersleri tekrarlamıştı.
ممتحن اوڭا اسكی بر غزته‌دن بر پارچه ویردی: «باب عالیده یڭی بر مكتب افتتاح اولونمشدر.» علی آغیر آغیر اوقودی؛ تلفظی طوغرو ایدی.|Mümtehin ona eski bir gazeteden bir parça verdi: «Bâb-ı Âlîde yeni bir mektep iftitâh olunmuştur.» Ali ağır ağır okudu; telaffuzu doğru idi.|Sınav yapan ona eski bir gazeteden bir parça verdi: «Babıâli'de yeni bir okul açılmıştır.» Ali ağır ağır okudu; telaffuzu doğruydu.
«باب عالی فارسی بر تركیبدر؛ افتتاح افتعال بابندندر؛ مكتب اسم مكاندر» دیدی. بر كلمه‌ده بر اشتباه ایتدی، امّا لغته باقمه‌دن كندیسی دوزلتدی.|«Bâb-ı Âlî Fârisî bir terkîbdir; iftitâh ifti'âl bâbındandır; mekteb ism-i mekândır» dedi. Bir kelimede bir iştibâh etti, ammâ lügate bakmadan kendisi düzeltti.|«Babıâli Farsça bir tamlamadır; iftitâh ifti'âl bâbındandır; mekteb ism-i mekândır» dedi. Bir kelimede yanıldı ama sözlüğe bakmadan kendisi düzeltti.
صوكره بر بیتڭ ترجمه‌سنی ایسته‌دیلر. علی فضولینڭ مطلعنی اوقودی و بوكونكی تركجه‌یه چویردی. املاسی ده، معناسی ده طوغرو ایدی.|Sonra bir beytin tercümesini istediler. Ali Fuzûlînin matlaını okudu ve bugünkü Türkçeye çevirdi. İmlâsı da, mânâsı da doğru idi.|Sonra bir beytin çevirisini istediler. Ali Fuzûlî'nin matlaını okudu ve bugünkü Türkçeye çevirdi. İmlası da anlamı da doğruydu.
ممتحن تحسین ایتدی: «ماهر بر اوقویوجی اولمشسڭ. بو موفقیت سعیڭڭ و اجتهادڭڭ نتیجه‌سیدر.» خواجه افندی ده: «غیرتڭی تبریك ایدرم» دیدی.|Mümtehin tahsîn etti: «Mâhir bir okuyucu olmuşsun. Bu muvaffakiyet sa'yinin ve ictihâdının netîcesidir.» Hoca Efendi de: «Gayretini tebrîk ederim» dedi.|Sınav yapan beğendi: «Usta bir okuyucu olmuşsun. Bu başarı emeğinin ve çabanın sonucudur.» Hoca Efendi de: «Gayretini kutlarım» dedi.
علی‌یه شهادتنامه‌سی ایله برابر بر مكافات ویریلدی: بیوك بر عثمانلیجه قاموس. علی: «آرتق هر لغتی بوراده آرارم» دیدی.|Ali'ye şehâdetnâmesi ile beraber bir mükâfât verildi: büyük bir Osmanlıca kâmûs. Ali: «Artık her lügati burada ararım» dedi.|Ali'ye diplomasıyla beraber bir ödül verildi: büyük bir Osmanlıca sözlük. Ali: «Artık her kelimeyi burada ararım» dedi.
آقشام كمال بك كلدی: «نسخی آرتق راحت اوقویورسڭ. شیمدی صیره رقعه‌ده؛ دده‌ڭه رقعه ایله بر مكتوب یازمغی اوكره‌نه‌جكسڭ.»|Akşam Kemal Bey geldi: «Nesihi artık rahat okuyorsun. Şimdi sıra rik'ada; dedene rik'a ile bir mektûb yazmayı öğreneceksin.»|Akşam Kemal Bey geldi: «Nesihi artık rahat okuyorsun. Şimdi sıra rik'ada; dedene rik'a ile bir mektup yazmayı öğreneceksin.»"""),
sorular=Q("""
امتحان هانكی آیده ایدی؟|İmtihân hangi ayda idi?|حزیران|مارت|رمضان
علی هر آقشام كیمله مطالعه ایتمشدی؟|Ali her akşam kimle mütâlaa etmişti?|كمال بكله|حسنله|دده‌سیله
ممتحن علی‌یه نه ویردی؟|Mümtehin Ali'ye ne verdi?|غزته‌دن بر پارچه|بر مكتوب|بر تقویم
علی اشتباهنی ناصل دوزلتدی؟|Ali iştibâhını nasıl düzeltti?|لغته باقمه‌دن كندیسی|قاموسه باقه‌رق|خواجه‌یه صوره‌رق
علی هانكی بیتی ترجمه ایتدی؟|Ali hangi beyti tercüme etti?|فضولینڭ مطلعنی|مولدڭ بیتنی|بر غزلڭ مقطعنی
علی‌یه نه مكافات ویریلدی؟|Ali'ye ne mükâfât verildi?|بر قاموس|بر قلم|بر ساعت
شیمدی صیره نه‌ده؟|Şimdi sıra nede?|رقعه‌ده|عربیده|فارسیده"""),
ozet=dict(tr="Ali yıl sonu sınavında eski bir gazete parçasını ve Fuzûlî'nin beytini doğru okuyup çözdü; ödül olarak bir Osmanlıca sözlük aldı ve rik'aya geçmeye hazırlandı.",parca="علی امتحانده اسكی بر متنی طوغرو اوقودی.".split(),sahte=["غائب","یڭلیش"])))
yaz(U)
