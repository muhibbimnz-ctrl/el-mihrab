# Ünite 10 (Bölüm II, 1) — Çokluk Eki. Kaide kaynağı: İÜ AUZEF «Osmanlı Türkçesi» 3. ünite (kevserhavuzu.com/documents/
# 1-osmanli-turkcesi-185.pdf): ekler Türkçedir ve kendine özgü yazılır, ünlü harf kuralları eklere uygulanmaz; çokluk eki ـلر
# (زنكینلر); ünsüz benzeşmesi yazıya yansımaz; he ile biten kelimede ek ayrı (ماصه سی). Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-10",
giris=dict(baslik="Bayram Çarşısı",cumleler=C("""
بایرام كلیور، چارشولر قالابالق.|Bayram geliyor, çarşılar kalabalık.
بقاللرده زیتونلر و شكرلر وار.|Bakkallarda zeytinler ve şekerler var.
چوجوقلر اویونجاقلره باقیور.|Çocuklar oyuncaklara bakıyor.
آنه‌لر سپتلری طاشیور.|Anneler sepetleri taşıyor.
هدیه‌لر پك كوزل!|Hediyeler pek güzel!""")),
gramer=dict(baslik="Çokluk Eki: ـلر",
aciklama="<p>Bölüm II'de Türkçe eklerin yazılışını öğreneceksin. İlk kural: <b>ekler kendine özgü yazılır</b>; Bölüm I'deki okutucu kuralları eklere uygulanmaz. Ekin ünlüsü çoğu zaman yazılmaz, okunuşu kelimenin kalınlığına göre bulunur.</p><p><b>Kaide 1 — Tek yazılış:</b> Çokluk eki her kelimede <span class='fa'>ـلر</span> yazılır: <span class='fa'>كتابلر</span> «kitaplar», <span class='fa'>اولر</span> «evler».</p><p><b>Kaide 2 — İki okunuş:</b> Kalın kelimede «-lar», ince kelimede «-ler» okunur: <span class='fa'>قوشلر</span> «kuşlar», <span class='fa'>كللر</span> «güller». Arapça ve Farsça kelimelerde son heceye bakılır: <span class='fa'>بقاللر</span> «bakkallar».</p><p><b>Kaide 3 — Bitişme:</b> Kelimenin son harfi bitişen bir harfse ek ona bitişir: <span class='fa'>كتابلر</span>. Bitişmeyen harften (<span class='fa'>ا د ذ ر ز ژ و</span>) sonra ek kendi başına başlar: <span class='fa'>بابالر</span>، <span class='fa'>چارشولر</span>.</p><p><b>Kaide 4 — He ile biten kelime:</b> Sondaki he düşmez; ek küçük bir aralıkla ayrı yazılır: <span class='fa'>كلمه‌لر</span> «kelimeler», <span class='fa'>هدیه‌لر</span> «hediyeler», <span class='fa'>آنه‌لر</span> «anneler».</p><p><b>Kaide 5 — Sayıdan sonra:</b> Sayıdan sonra isim çoğul olmaz: <span class='fa'>ایكی مندیل</span> «iki mendil».</p><p><b>Kaide 6 — Ardından gelen ekler:</b> Çokluk ekinden sonra başka ekler gelebilir: <span class='fa'>سپتلری</span> «sepetleri», <span class='fa'>چارشولرده</span> «çarşılarda». Bunları sonraki ünitelerde göreceksin.</p>",
tablolar=[dict(baslik="Tek yazılış, iki okunuş",satirlar=[["Kelime","Çoğulu","Okunuşu"],["كتاب","كتابلر","kitaplar"],["قوش","قوشلر","kuşlar"],["ال","اللر","eller"],["كل","كللر","güller"],["بابا","بابالر","babalar"],["قاپی","قاپیلر","kapılar"],["كلمه","كلمه‌لر","kelimeler"]]),
 dict(baslik="Okunuş nasıl bulunur?",satirlar=[["Kelimenin son ünlüsü","Ek okunur","Örnek"],["a, ı, o, u","-lar","kuzular"],["e, i, ö, ü","-ler","güvercinler"],["Arapça, Farsça kelime","son heceye göre","bakkallar"]])],
kartBaslik="Çokluk eki (dokun, dinle)",
kartlar=[["قوشلر","kalın kelime: -lar","kuşlar"],["كللر","ince kelime: -ler","güller"],["بابالر","bitişmeyen harften sonra","babalar"],["كلمه‌لر","he ile biten kelime","kelimeler"]],
notlar=["<b>Ekin ünlüsü yok:</b> <span class='fa'>ـلر</span> yalnız lam ve re'dir. «-lar» mı «-ler» mi olduğunu kelimenin kendisi söyler.","<b>Bitişik mi, ayrı mı?</b> Ekler kelimeye bitişik yazılır; he ile biten kelimede ek ayrı durur. Soru eki ise bu derslerde ayrı yazılıyor (9. ünite).","Arapçanın kendi çokluk şekilleri de vardır: <span class='fa'>كتب</span> «kütüb» (kitaplar), <span class='fa'>علما</span> «ulemâ» (âlimler). Bunları Bölüm III'te göreceksin."],
ornekler=C("""
كتابلر|kitaplar|
اولر|evler|
قوشلر|kuşlar|
كللر|güller|
بابالر|babalar|
آنه‌لر|anneler|
هدیه‌لر|hediyeler|
چارشولر|çarşılar|
چوجوقلر اویونجاقلره باقیور.|Çocuklar oyuncaklara bakıyor.
هدیه‌لر پك كوزل!|Hediyeler pek güzel!""")),
bosluk=bosluk("""
بایرام كلیور، ___ قالابالق.|چارشولر|چارشولار|چارشولرر|Bayram geliyor, çarşılar kalabalık.
بقاللرده ___ و شكرلر وار.|زیتونلر|زیتونلار|زیتونلرر|Bakkallarda zeytinler ve şekerler var.
چوجوقلر ___ باقیور.|اویونجاقلره|اویونجاقلاره|اویونجاقره|Çocuklar oyuncaklara bakıyor.
آنه‌لر ___ طاشیور.|سپتلری|سپتلاری|سپتری|Anneler sepetleri taşıyor.
___ پك كوزل!|هدیه‌لر|هدیلر|هدیه‌لار|Hediyeler pek güzel!
قصابلرده ___ وار.|اتلر|اتلار|اتلری|Kasaplarda etler var.
فاطمه خانم ایكی ___ آلدی.|مندیل|مندیللر|مندیلر|Fatma Hanım iki mendil aldı.
علی طاتلی ___ سودی.|چوركلری|چوركلاری|چوركری|Ali tatlı çörekleri sevdi."""),
secim=secim("""
كتابلر|كتابلار|Çokluk eki her zaman ـلر yazılır; ekin ünlüsü gösterilmez.|«Kitaplar» hangisi?
قوشلر|قوشلار|Kalın kelimede de ek ـلر yazılır, «-lar» okunur.|«Kuşlar» hangisi?
قاپیلر|قاپلر|Kelimenin sonundaki ı'yı gösteren ye, ekten önce korunur.|«Kapılar» hangisi?
بابالر|بابلر|Kelimenin sonundaki elif korunur; ek ondan sonra başlar.|«Babalar» hangisi?
ایكی مندیل|ایكی مندیللر|Sayıdan sonra isim çoğul olmaz.|«İki mendil» hangisi?
اویونجاقلر|اویونجاقلق|Çokluk eki ـلر'dir; ـلق başka bir ektir.|«Oyuncaklar» hangisi?
سپتلر|صپتلر|«Sepet» ince kelimedir, sin ile yazılır.|«Sepetler» hangisi?
هدیه‌لر|هدیلر|He ile biten kelimede he düşmez; ek ayrı yazılır.|«Hediyeler» hangisi?"""),
diyaloglar=[dict(baslik="Çarşıda",durum="Bayramdan önce Fatma Hanım, Ali ve Ayşe çarşıda alışveriş yapıyorlar.",kisiler={"Fatma Hanım":0,"Ali":1,"Ayşe":2,"Bakkal":5},satirlar=D("""
Ayşe|آنه، چارشولر نه قدر قالابالق!|Anne, çarşılar ne kadar kalabalık!
Fatma Hanım|بایرام كلیور قیزم. هركس هدیه آلیور.|Bayram geliyor kızım. Herkes hediye alıyor.
Ali|بن اویونجاقلره باقمق ایستیورم!|Ben oyuncaklara bakmak istiyorum!
Fatma Hanım|اول بقاله اوغرایالم. زیتون و شكر لازم.|Evvel bakkala uğrayalım. Zeytin ve şeker lâzım.
Bakkal|بویورڭ خانم افندی! زیتونلر تازه كلدی.|Buyurun Hanım Efendi! Zeytinler taze geldi.
Fatma Hanım|بر اوقه زیتون ویرڭ. شكرلر ده اوجوز می؟|Bir okka zeytin verin. Şekerler de ucuz mu?
Bakkal|اوت، بو هفته اوجوز. چایلر ایسه بر آز پاهالی.|Evet, bu hafta ucuz. Çaylar ise bir az pahalı.
Ayşe|آنه، شو مندیللره باق! نه كوزل رنكلر!|Anne, şu mendillere bak! Ne güzel renkler!
Fatma Hanım|ننه‌ڭز ایچون ایكی مندیل آلالم.|Nineniz için iki mendil alalım.
Ali|بابام ایچون ده بر قماش سچه‌لم!|Babam için de bir kumaş seçelim!
Bakkal|قماشلر قارشیده‌كی دكانلرده.|Kumaşlar karşıdaki dükkânlarda.
Fatma Hanım|صاغ اولڭ! هایدی چوجوقلر، سپتلری آلڭ.|Sağ olun! Haydi çocuklar, sepetleri alın."""))],
esle=esle("""
چارشولر ناصل؟|پك قالابالق.
نه لازم؟|زیتون و شكر.
شكرلر اوجوز می؟|اوت، بو هفته اوجوز.
چایلر ناصل؟|بر آز پاهالی.
مندیللر كیمك ایچون؟|ننه‌ڭز ایچون.
قماشلر نره‌ده؟|قارشیده‌كی دكانلرده."""),
okuma=dict(baslik="چوقلق اكی",baslikTr="Çokluk Eki",paragraflar=P("""
تركجه‌ده چوقلق اكی «ـلر»در. بو اك هر كلمه‌ده عینی یازیلیر: كتابلر، اولر، قوشلر.|Türkçede çokluk eki «-ler»dir. Bu ek her kelimede aynı yazılır: kitaplar, evler, kuşlar.
یازیسی بر، اوقونوشی ایكیدر. قالین كلمه‌ده «lar»، اینجه كلمه‌ده «ler» اوقونور. اكك سسلیسی یازیلماز.|Yazısı bir, okunuşu ikidir. Kalın kelimede «lar», ince kelimede «ler» okunur. Ekin seslisi yazılmaz.
«ه» ایله بیتن كلمه‌لرده «ه» دوشمز، اك آیری طورور: كلمه‌لر، هدیه‌لر. صاییدن صوكره ایسه چوقلق اكی كلمز: ایكی مندیل.|«He» ile biten kelimelerde «he» düşmez, ek ayrı durur: kelimeler, hediyeler. Sayıdan sonra ise çokluk eki gelmez: iki mendil."""),
sorular=Q("""
تركجه‌ده چوقلق اكی نه‌در؟|Türkçede çokluk eki nedir?|ـلر|ـده|ـدن
اكك سسلیسی یازیلیر می؟|Ekin seslisi yazılır mı?|یازیلماز|یازیلیر|هپ یازیلیر
قالین كلمه‌ده اك ناصل اوقونور؟|Kalın kelimede ek nasıl okunur?|«lar»|«ler»|«lir»
«ه» ایله بیتن كلمه‌ده «ه» دوشر می؟|«He» ile biten kelimede «he» düşer mi?|دوشمز|دوشر|ایكی اولور
صاییدن صوكره چوقلق اكی كلیر می؟|Sayıdan sonra çokluk eki gelir mi?|كلمز|كلیر|هپ كلیر""")),
kur=kur("""
Bayram geliyor, çarşılar kalabalık.|بایرام كلیور، چارشولر قالابالق.|كویلر بوش
Çocuklar oyuncaklara bakıyor.|چوجوقلر اویونجاقلره باقیور.|آنه‌لر صاتیور
Anneler sepetleri taşıyor.|آنه‌لر سپتلری طاشیور.|بابالر قماشلری
Hediyeler pek güzel!|هدیه‌لر پك كوزل!|اوجوز چوق"""),
kelimeler=kelime("""
چارشو|çarşı|çarşı|isim|Farsça|دكانلرك طوپلو اولدیغی یر|dükkânların toplu olduğu yer|بایرام كلیور، چارشولر قالابالق.|Bayram geliyor, çarşılar kalabalık.||چارشو چارشولر چارشویه چارشوده
بقال|bakkal|bakkal|isim|Arapça|یییجك و ایچه‌جك صاتان دكانجی|yiyecek ve içecek satan dükkâncı|اول بقاله اوغرایالم.|Evvel bakkala uğrayalım.||بقال بقاله بقاللرده
قصاب|kasap|kasap|isim|Arapça|ات صاتان كیمسه|et satan kimse|قصابلرده اتلر وار.|Kasaplarda etler var.||قصاب قصابلرك قصابلرده
آرمود|armut|armut|isim|Farsça|صاری و طاتلی بر میوه|sarı ve tatlı bir meyve|آرمودلر پك اوجوز!|Armutlar pek ucuz!||آرمود آرمودلر
زیتون|zeytin|zeytin|isim|Arapça|یاغی چیقاریلان كوچوك میوه|yağı çıkarılan küçük meyve|بر اوقه زیتون ویرڭ.|Bir okka zeytin verin.||زیتون زیتونلر
شكر|şeker|şeker|isim|Farsça|طعامی طاتلی ایدن آق طانه‌لر|taamı tatlı eden ak taneler|شكرلر ده اوجوز می؟|Şekerler de ucuz mu?||شكر شكرلر
چای|çay|çay|isim|Farsça|صیجاق ایچیلن یاپراق صویی|sıcak içilen yaprak suyu|چایلر بر آز پاهالی.|Çaylar bir az pahalı.||چای چایلر
قماش|kumaş|kumaş|isim|Arapça|البسه یاپیلان طوقومه|elbise yapılan dokuma|بابالری ایچون بر قماش آلدیلر.|Babaları için bir kumaş aldılar.||قماش قماشلر
بایرام|bayram|bayram|isim|Türkçe|سوینج و عبادت كونی|sevinç ve ibadet günü|بو بایرام پك كوزل اوله‌جق!|Bu bayram pek güzel olacak!||بایرام بایرامدن
هدیه|hediye|hediye|isim|Arapça|سوكی ایله ویریلن شی|sevgi ile verilen şey|هدیه‌لر پك كوزل!|Hediyeler pek güzel!||هدیه هدیه‌لر هدیه‌لرله
مندیل|mendil|mendil|isim|Arapça|ال و یوز سیلینن بز|el ve yüz silinen bez|ننه ایچون ایكی مندیل سچدی.|Nine için iki mendil seçti.||مندیل مندیللر مندیللره
چورك|çörek|çörek|isim|Türkçe|یومشاق و طاتلی اكمك|yumuşak ve tatlı ekmek|علی طاتلی چوركلری سودی.|Ali tatlı çörekleri sevdi.||چورك چوركلر چوركلری
اویونجاق|oyuncak|oyuncak|isim|Türkçe|چوجوقلرك اوینادیغی شی|çocukların oynadığı şey|چوجوقلر اویونجاقلره باقیور.|Çocuklar oyuncaklara bakıyor.||اویونجاق اویونجاقلر اویونجاقلره
سپت|sepet|sepet|isim|Farsça|ایچینه شی قونولان اورمه قاب|içine şey konulan örme kap|آنه‌لر سپتلری طاشیور.|Anneler sepetleri taşıyor.||سپت سپتلر سپتلری
اوجوز|ucuz|ucuz|sıfat|Türkçe|پاهالی اولمایان|pahalı olmayan|آرمودلر پك اوجوز!|Armutlar pek ucuz!||اوجوز
پاهالی|pahalı|pahalı|sıfat|Farsça|پاره‌سی چوق اولان|parası çok olan|قماش بر آز پاهالی ایدی.|Kumaş bir az pahalı idi.||پاهالی
صاتمق|satmak|satmak|fiil|Türkçe|پاره‌یه بر شی ویرمك|paraya bir şey vermek|بقال زیتون صاتیوردی.|Bakkal zeytin satıyordu.||صاتمق صاتیوردی
طولاشمق|dolaşmak|dolaşmak|fiil|Türkçe|بر یرده كزمك|bir yerde gezmek|آقشامه قدر چارشوده طولاشدیلر.|Akşama kadar çarşıda dolaştılar.||طولاشمق طولاشدیلر
سچمك|seçmek|seçmek|fiil|Türkçe|ایچلرندن برینی آلمق|içlerinden birini almak|علی كوچوك بر عربه سچدی.|Ali küçük bir araba seçti.||سچمك سچدی سچه‌لم
طاشیمق|taşımak|taşımak|fiil|Türkçe|بر شیئی بر یردن بر یره كوتورمك|bir şeyi bir yerden bir yere götürmek|سپتلری برابر طاشیدیلر.|Sepetleri beraber taşıdılar.||طاشیمق طاشیور طاشیدیلر"""),
hikaye=dict(baslik="بایرام چارشوسی",baslikTr="Bayram Çarşısı",paragraflar=P("""
بایرامدن ایكی كون اول، فاطمه خانم چوجوقلریله چارشویه كیتدی. چارشولر پك قالابالق ایدی.|Bayramdan iki gün evvel, Fatma Hanım çocuklarıyla çarşıya gitti. Çarşılar pek kalabalık idi.
اول بقاله اوغرادیلر. بقال زیتون، شكر و چای صاتیوردی. فاطمه خانم بر اوقه زیتون و ایكی پاكت شكر آلدی.|Evvel bakkala uğradılar. Bakkal zeytin, şeker ve çay satıyordu. Fatma Hanım bir okka zeytin ve iki paket şeker aldı.
صوكره قصابلرك اوكندن كچدیلر. اورادن میوه‌جیلره كلدیلر. آرمودلر صاری صاری پارلیوردی. علی: «آرمودلر پك اوجوز!» دیدی.|Sonra kasapların önünden geçtiler. Oradan meyvecilere geldiler. Armutlar sarı sarı parlıyordu. Ali: «Armutlar pek ucuz!» dedi.
آیشه ایسه بر دكانده مندیللره باقیوردی. مندیللر رنك رنك ایدی. فاطمه خانم ننه ایچون ایكی مندیل سچدی.|Ayşe ise bir dükkânda mendillere bakıyordu. Mendiller renk renk idi. Fatma Hanım Nine için iki mendil seçti.
قماشجیلرده قماشلر طوپ طوپ دیزیلی ایدی. بابالری ایچون بر قماش آلدیلر. فقط قماش بر آز پاهالی ایدی.|Kumaşçılarda kumaşlar top top dizili idi. Babaları için bir kumaş aldılar. Fakat kumaş bir az pahalı idi.
علی اویونجاقلره قوشدی. اوراده تخته‌دن آتلر، تنكه‌دن عربه‌لر واردی. بر كوچوك عربه سچدی.|Ali oyuncaklara koştu. Orada tahtadan atlar, tenekeden arabalar vardı. Bir küçük araba seçti.
آقشامه قدر چارشوده طولاشدیلر. سپتلری چوركلر و هدیه‌لرله طولدی. اوه قدر سپتلری برابر طاشیدیلر. آیشه: «بو بایرام پك كوزل اوله‌جق!» دیدی.|Akşama kadar çarşıda dolaştılar. Sepetleri çörekler ve hediyelerle doldu. Eve kadar sepetleri beraber taşıdılar. Ayşe: «Bu bayram pek güzel olacak!» dedi."""),
sorular=Q("""
فاطمه خانم چوجوقلریله نره‌یه كیتدی؟|Fatma Hanım çocuklarıyla nereye gitti?|چارشویه|كویه|جامعه
بقال نه‌لر صاتیوردی؟|Bakkal neler satıyordu?|زیتون، شكر و چای|آت و عربه|قماش و مندیل
آرمودلر ناصل ایدی؟|Armutlar nasıl idi?|اوجوز|پاهالی|چوروك
فاطمه خانم ننه ایچون نه سچدی؟|Fatma Hanım Nine için ne seçti?|ایكی مندیل|بر قماش|بر اوقه زیتون
قماش ناصل ایدی؟|Kumaş nasıl idi?|بر آز پاهالی|پك اوجوز|یرتیق
علی نه سچدی؟|Ali ne seçti?|كوچوك بر عربه|تخته‌دن بر آت|بر مندیل
آیشه آقشام نه دیدی؟|Ayşe akşam ne dedi?|بو بایرام پك كوزل اوله‌جق|چارشو بوش ایدی|بن یورولدم"""),
ozet=dict(tr="Bayramdan önce Fatma Hanım çocuklarıyla çarşıyı dolaştı; zeytin, şeker, mendiller, kumaş ve bir oyuncak aldılar.",parca="فاطمه خانم چوجوقلریله چارشوده طولاشدی.".split(),sahte=["كویده","اوقودی"])))
yaz(U)
