# Ünite 9 — Kalıplaşmış Yazılışlar ve Tekrar. Kaide kaynakları: İÜ AUZEF «Osmanlı Türkçesi»
# (kevserhavuzu.com/documents/1-osmanli-turkcesi-185.pdf: ناصل «ne+asıl», نره‌ده، نیچون، كه bağlaç ayrı / ـكی ek bitişik,
# كبی «kef ile be arasında okutucu yok», آرتق، قوزی، قوری «sonda u için ye»; sayılar بر … بیڭ, طقوز/طوقوز, طقسان/طوقسان;
# soru eki bitişik: آزمی), Keleş (cuid 865033: دكل kâf-ı yâyî). Tanıklarda ayrı ve bitişik soru eki ikisi de var (وار می / وارمی، دكلمی).
# Tanıkta قوزو، قورو biçimleri de geçiyor; notta belirtildi. Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-09",
giris=dict(baslik="Mektup Geldi",cumleler=C("""
بو بر مكتوبدر.|Bu bir mektuptur.
مكتوب كویدن، دده‌دن كلدی.|Mektup köyden, Dede'den geldi.
ناصلسڭ علی؟|Nasılsın Ali?
قوزیلر شو آغاجك آلتنده.|Kuzular şu ağacın altında.
سنڭ ایچون یوز بورك وار.|Senin için yüz börek var.""")),
gramer=dict(baslik="Kalıplaşmış Yazılışlar, Sayılar ve Soru Eki",
aciklama="<p>Bazı kelimeler çok kullanıldığı için kaideye bakılmadan <b>hep aynı biçimde</b> yazılır. Bunları kelime gibi tanımak gerekir; okurken harf harf çözmeye çalışma.</p><p><b>Kaide 1 — Okutucusu eksik kelimeler:</b> <span class='fa'>بر</span> «bir», <span class='fa'>كبی</span> «gibi» (kef ile be arasına okutucu yazılmaz), <span class='fa'>آرتق</span> «artık».</p><p><b>Kaide 2 — Birleşmiş kelimeler:</b> <span class='fa'>ناصل</span> «nasıl» (ne + asıl), <span class='fa'>نیچون</span> «niçin» (ne + için), <span class='fa'>نره‌ده</span> «nerede».</p><p><b>Kaide 3 — Sık edatlar:</b> <span class='fa'>ایله</span> «ile», <span class='fa'>ایچون</span> «için», <span class='fa'>دكل</span> «değil», <span class='fa'>دخی</span> «dahi». Bağlaç olan «ki» ayrı yazılır: <span class='fa'>كه</span>; ek olan «-ki» bitişir: <span class='fa'>اوده‌كی</span> «evdeki».</p><p><b>Kaide 4 — Sondaki u için ye:</b> Bazı kelimelerde sondaki «u» <span class='fa'>ی</span> ile yazılır: <span class='fa'>قوزی</span> «kuzu», <span class='fa'>قوری</span> «kuru». Metinlerde <span class='fa'>قوزو</span>، <span class='fa'>قورو</span> yazılışları da görülür.</p><p><b>Kaide 5 — Sayılar:</b> Türkçe sayıların yazılışı tabloda. <span class='fa'>طقوز</span> «dokuz» ve <span class='fa'>طقسان</span> «doksan» çoğu zaman vavsız yazılır; <span class='fa'>طوقوز</span>، <span class='fa'>طوقسان</span> da görülür.</p><p><b>Kaide 6 — Soru eki:</b> Soru eki (eski adıyla <i>edat-ı istifhâm</i>) <span class='fa'>می</span> ile yazılır ve okunuşu ses uyumuna göre «mı, mi, mu, mü» olur. Metinlerde çoğu zaman kelimeye <b>bitişik</b> yazılır: <span class='fa'>وارمی</span> «var mı», <span class='fa'>دكلمی</span> «değil mi», <span class='fa'>آزمی</span> «az mı»; <b>ayrı</b> yazıldığı da olur: <span class='fa'>وار می</span>. Bu derslerde okumayı kolaylaştırmak için ayrı yazıyoruz.</p>",
tablolar=[dict(baslik="Kalıplaşmış yazılışlar",satirlar=[["Yazılış","Okunuşu","Dikkat"],["بر","bir","ye yok"],["كبی","gibi","kef ile be bitişik"],["آرتق","artık","ikinci hecede ye yok"],["ناصل","nasıl","ne + asıl"],["نیچون","niçin","ne + için"],["نره‌ده","nerede","nere + de"],["دكل","değil","kâf-ı yâyî"],["دخی","dahi","hı ile"],["كه","ki (bağlaç)","ayrı yazılır"],["قوزی","kuzu","sonda ye"]]),
 dict(baslik="Türkçe sayılar",satirlar=[["Sayı","Yazılış","Okunuşu"],["1","بر","bir"],["2","ایكی","iki"],["3","اوچ","üç"],["4","درت","dört"],["5","بش","beş"],["6","آلتی","altı"],["7","یدی","yedi"],["8","سكز","sekiz"],["9","طقوز","dokuz"],["10","اون","on"],["20","یكرمی","yirmi"],["30","اوتوز","otuz"],["40","قرق","kırk"],["50","اللی","elli"],["60","آلتمش","altmış"],["70","یتمش","yetmiş"],["80","سكسان","seksen"],["90","طقسان","doksan"],["100","یوز","yüz"],["1000","بیڭ","bin"]]),
 dict(baslik="Soru eki: ayrı ve bitişik",satirlar=[["Ayrı","Bitişik","Okunuşu"],["وار می","وارمی","var mı"],["دكل می","دكلمی","değil mi"],["آز می","آزمی","az mı"]])],
kartBaslik="Kalıp kelimeler (dokun, dinle)",
kartlar=[["بر","ye yazılmaz","bir"],["كبی","okutucusuz","gibi"],["ناصل","ne + asıl","nasıl"],["نیچون","ne + için","niçin"],["كه","bağlaç: ayrı","ki"],["ـكی","ek: bitişik","evdeki"]],
notlar=["<b>Bölüm I bitti:</b> Harfleri, bitişmeyi, dört okutucuyu (<span class='fa'>ا ه و ی</span>), kalın–ince ünsüzleri ve kef'in beş okunuşunu öğrendin. Artık Türkçe eklerin yazılışına geçebilirsin.","<b>Okurken:</b> <span class='fa'>اون</span> hem «on» hem «un» okunur; <span class='fa'>یوز</span> hem «yüz» (100) hem «yüz» (çehre) demektir. Anlamı cümle söyler.","<b>Sayı ile isim:</b> Türkçede sayıdan sonra isim çoğul olmaz: <span class='fa'>اوتوز قوزی</span> «otuz kuzu», <span class='fa'>قرق طاوق</span> «kırk tavuk»."],
ornekler=C("""
بر|bir|
ایله|ile|
ایچون|için|
دكل|değil|
كبی|gibi|
ناصل|nasıl|
نیچون|niçin|
نره‌ده|nerede|
قوزی|kuzu|
یول اوزون دكل.|Yol uzun değil.""")),
bosluk=bosluk("""
بو ___ مكتوبدر.|بر|بیر|ابر|Bu bir mektuptur.
سنڭ ___ یوز بورك وار.|ایچون|ایچین|اچون|Senin için yüz börek var.
یول اوزون ___.|دكل|دیكیل|دغل|Yol uzun değil.
كوی شهر ___ اولمش!|كبی|قبی|كوبی|Köy şehir gibi olmuş!
___ علی؟|ناصلسڭ|ناسیلسڭ|نه‌صلسڭ|Nasılsın Ali?
قوزیلر ___ آغاجك آلتنده.|شو|شوو|شی|Kuzular şu ağacın altında.
بو ییل ___ قوزی طوغدی.|اوتوز|اوتز|اوطز|Bu yıl otuz kuzu doğdu.
طارلادن ___ چوال بوغدای چیقدی.|اللی|الی|اللو|Tarladan elli çuval buğday çıktı."""),
secim=secim("""
بر|بیر|«Bir» kalıplaşmış yazılıştır; ye yazılmaz.|«Bir» hangisi?
كبی|كوبی|«Gibi» kelimesinde kef ile be arasına okutucu girmez.|«Gibi» hangisi?
ناصل|ناسل|«Nasıl», «ne + asıl» birleşmesidir; kalın s için sad yazılır.|«Nasıl» hangisi?
نیچون|نیجون|«Niçin», «ne + için» birleşmesidir: نیچون.|«Niçin» hangisi?
دكل|دیغیل|«Değil» kâf-ı yâyî ile kalıp olarak yazılır.|«Değil» hangisi?
آرتق|ارتك|«Artık» kalın kelimedir: medli elif ve kaf ile yazılır.|«Artık» hangisi?
طقوز|دوقوز|«Dokuz» kalın kelimenin başındaki d için ط ile yazılır.|«Dokuz» hangisi?
قرق|كرك|«Kırk» kalın kelimedir; k için kaf yazılır.|«Kırk» hangisi?"""),
diyaloglar=[dict(baslik="Mektup Geldi",durum="Köydeki Dede'den mektup gelmiş. Ali mektubu annesi Fatma Hanım'a ve kardeşi Ayşe'ye okuyor.",kisiler={"Fatma Hanım":0,"Ali":1,"Ayşe":2},satirlar=D("""
Fatma Hanım|علی، دده‌ڭدن بر مكتوب وار!|Ali, dedenden bir mektup var!
Ali|ویر آنه، بن اوقویه‌یم!|Ver anne, ben okuyayım!
Ayşe|دده ناصلمش؟|Dede nasılmış?
Ali|ایویمش. قوزیلر اوتوز اولمش!|İyiymiş. Kuzular otuz olmuş!
Ayşe|اوتوز می؟ بو چوق دكل می؟|Otuz mu? Bu çok değil mi?
Ali|اوت! بر ده قرق طاوق آلمشلر.|Evet! Bir de kırk tavuk almışlar.
Fatma Hanım|ماشاءالله! باشقه نه یازمش؟|Maşallah! Başka ne yazmış?
Ali|ننه‌م بزم ایچون یوز بورك پیشیره‌جكمش.|Ninem bizim için yüz börek pişirecekmiş.
Ayşe|یوز بورك! بن ده كیتمك ایستیورم!|Yüz börek! Ben de gitmek istiyorum!
Ali|دده «یول اوزون دكل، طقوز ساعت» دییور.|Dede «Yol uzun değil, dokuz saat» diyor.
Fatma Hanım|نیچون اولماسین؟ آقشام باباڭز ایله قونوشالم.|Niçin olmasın? Akşam babanız ile konuşalım.
Ayşe|یاشاسین! آرتق یاز كلسه!|Yaşasın! Artık yaz gelse!"""))],
esle=esle("""
ناصلسڭ؟|ایوییم، شكر.
دده ناصلمش؟|ایویمش.
قاچ قوزی وار؟|اوتوز قوزی.
یول اوزون می؟|خیر، اوزون دكل.
بورك كیمك ایچون؟|سنڭ ایچون.
كویه نه وقت كیده‌جكز؟|یازین."""),
okuma=dict(baslik="قالب یازیلیشلر",baslikTr="Kalıp Yazılışlar",paragraflar=P("""
بعضی كلمه‌لر هپ عینی شكلده یازیلیر، قاعده‌یه اویماز. «بر» كلمه‌سنده «i» یازیلماز. «كبی» كلمه‌سنده كاف ایله با آره‌سنده حرف یوقدر.|Bazı kelimeler hep aynı şekilde yazılır, kaideye uymaz. «Bir» kelimesinde «i» yazılmaz. «Gibi» kelimesinde kef ile be arasında harf yoktur.
«ناصل» كلمه‌سی «نه» و «اصل» كلمه‌لرندن یاپیلمشدر. «نیچون» ده «نه» و «ایچون»دن كلیر. اونك ایچون بویله یازیلیرلر.|«Nasıl» kelimesi «ne» ve «asıl» kelimelerinden yapılmıştır. «Niçin» de «ne» ve «için»den gelir. Onun için böyle yazılırlar.
استفهام اداتی «می» ایكی تورلو یازیلیر: آیری «وار می» یا بیتیشیك «وارمی». ایكیسی ده اسكی متنلرده كورولور.|İstifham edatı «mi» iki türlü yazılır: ayrı «var mı» ya bitişik «var-mı». İkisi de eski metinlerde görülür.|Soru eki «mi» iki türlü yazılır: ayrı «var mı» ya da bitişik «varmı». İkisi de eski metinlerde görülür."""),
sorular=Q("""
«بر» كلمه‌سنده نه یازیلماز؟|«Bir» kelimesinde ne yazılmaz?|«i»|«b»|«r»
«كبی» كلمه‌سنده كاف ایله با آره‌سنده نه وار؟|«Gibi» kelimesinde kef ile be arasında ne var?|هیچ حرف یوق|بر یا|بر واو
«ناصل» هانكی كلمه‌لردن یاپیلمش؟|«Nasıl» hangi kelimelerden yapılmış?|نه و اصل|نه و ایچون|بو و اصل
«نیچون» نره‌دن كلیر؟|«Niçin» nereden gelir?|نه و ایچون|نه و اصل|نره و ایچون
استفهام اداتی قاچ تورلو یازیلیر؟|İstifham edatı kaç türlü yazılır?|ایكی|بر|اوچ""")),
kur=kur("""
Bu bir mektuptur.|بو بر مكتوبدر.|شو اون
Senin için yüz börek var.|سنڭ ایچون یوز بورك وار.|بنم یوق
Yol uzun değil.|یول اوزون دكل.|قیصه
Kuzular şu ağacın altında.|قوزیلر شو آغاجك آلتنده.|بو اوستنده"""),
kelimeler=kelime("""
بر|bir|bir|sayı|Türkçe|صاییلرك ایلكی|sayıların ilki|بو بر مكتوبدر.|Bu bir mektuptur.||بر
بو|bu|bu|zamir|Türkçe|یاقینده‌كی شیئی كوستریر|yakındaki şeyi gösterir|بو ییل اوتوز قوزی طوغدی.|Bu yıl otuz kuzu doğdu.||بو
شو|şu|şu|zamir|Türkçe|بر آز اوزاقده‌كی شیئی كوستریر|bir az uzaktaki şeyi gösterir|قوزیلر شو آغاجك آلتنده.|Kuzular şu ağacın altında.||شو
ایله|ile|ile|edat|Türkçe|برابرلك بیلدیریر|beraberlik bildirir|بابان ایله قونوشالم.|Baban ile konuşalım.||ایله
ایچون|için|için|edat|Türkçe|سبب و مقصد بیلدیریر|sebep ve maksat bildirir|سنڭ ایچون یوز بورك وار.|Senin için yüz börek var.||ایچون
دكل|değil|değil|edat|Türkçe|نفی بیلدیریر|nefy bildirir|یول اوزون دكل.|Yol uzun değil.||دكل
كبی|gibi|gibi|edat|Türkçe|بڭزه‌یش بیلدیریر|benzeyiş bildirir|كوی شهر كبی اولمش!|Köy şehir gibi olmuş!||كبی
ناصل|nasıl|nasıl|zarf|Türkçe|نه شكلده|ne şekilde|ناصلسڭ علی؟|Nasılsın Ali?||ناصل ناصلسڭ ناصلمش
نیچون|niçin|niçin|zarf|Türkçe|نه سببله|ne sebeple|نیچون اولماسین؟|Niçin olmasın?||نیچون
آرتق|artık|artık|zarf|Türkçe|بوندن صوكره|bundan sonra|آرتق كوی پك قالابالق!|Artık köy pek kalabalık!||آرتق
قوزی|kuzu|kuzu|isim|Türkçe|قویونك یاوروسی|koyunun yavrusu|بو ییل اوتوز قوزی طوغدی.|Bu yıl otuz kuzu doğdu.||قوزی قوزیلر قوزیلرك
قوری|kuru|kuru|sıfat|Türkçe|یاش اولمایان|yaş olmayan|قوری اوتلرك آره‌سنده.|Kuru otların arasında.||قوری
دخی|dahi|dahi, de|bağlaç|Türkçe|«ده» معناسنه|«de» mânâsına|بز دخی كیده‌لم.|Biz dahi gidelim.||دخی
اوتوز|otuz|otuz|sayı|Türkçe|اوچ كره اون|üç kere on|اوتوز قوزی طوغدی.|Otuz kuzu doğdu.||اوتوز
قرق|kırk|kırk|sayı|Türkçe|درت كره اون|dört kere on|قرق طاوق آلدق.|Kırk tavuk aldık.||قرق
اللی|elli|elli|sayı|Türkçe|بش كره اون|beş kere on|اللی چوال بوغدای چیقدی.|Elli çuval buğday çıktı.||اللی
یوز|yüz|yüz (100)|sayı|Türkçe|اون كره اون|on kere on|یوز بورك پیشیره‌جك.|Yüz börek pişirecek.||یوز
بیڭ|bin|bin|sayı|Türkçe|اون كره یوز|on kere yüz|بیڭ سلام و دعا ایله.|Bin selâm ve dua ile.||بیڭ
طقوز|dokuz|dokuz|sayı|Türkçe|سكزدن صوكره كلن صایی|sekizden sonra gelen sayı|شهره طقوز ساعت.|Şehre dokuz saat.||طقوز
اون|on|on (10)|sayı|Türkçe|طقوزدن صوكره كلن صایی|dokuzdan sonra gelen sayı|قوزیلرك اونی قره.|Kuzuların onu kara.||اون اونی"""),
hikaye=dict(baslik="دده‌دن مكتوب",baslikTr="Dede'den Mektup",paragraflar=P("""
بر صباح پوسته‌جی بر مكتوب كتیردی. مكتوب كویدن، دده‌دن كلمشدی. علی: «بن اوقویه‌جغم!» دیدی.|Bir sabah postacı bir mektup getirdi. Mektup köyden, Dede'den gelmişti. Ali: «Ben okuyacağım!» dedi.
«سوكیلی علی، ناصلسڭ؟ بز بوراده ایوییز. بو ییل قویونلرمز اوتوز قوزی طوغوردی.»|«Sevgili Ali, nasılsın? Biz burada iyiyiz. Bu yıl koyunlarımız otuz kuzu doğurdu.»
«قوزیلرك اونی قره، یكرمیسی آق. كچن هفته قرق طاوق ده آلدق. آرتق كوی پك قالابالق!»|«Kuzuların onu kara, yirmisi ak. Geçen hafta kırk tavuk da aldık. Artık köy pek kalabalık!»
«طارلادن اللی چوال بوغدای چیقدی. دكیرمنده اون اولدی. ننه‌ڭ سنڭ ایچون یوز بورك پیشیره‌جك!»|«Tarladan elli çuval buğday çıktı. Değirmende un oldu. Ninen senin için yüz börek pişirecek!»
«یازین كویه كل! بورادن شهره طقوز ساعت. یول اوزون دكل. كوپك ده سنی صوریور. قوری اوتلرك آره‌سنده هپ سنی آرایور.»|«Yazın köye gel! Buradan şehre dokuz saat. Yol uzun değil. Köpek de seni soruyor. Kuru otların arasında hep seni arıyor.»
«بیڭ سلام و دعا ایله، دده‌ڭ.» علی مكتوبی بیتیردی. فاطمه خانم: «دده‌ڭ نه دیمش؟ قوزیلر نه قدر؟» دیه صوردی.|«Bin selâm ve dua ile, deden.» Ali mektubu bitirdi. Fatma Hanım: «Deden ne demiş? Kuzular ne kadar?» diye sordu.
علی: «اوتوز قوزی، قرق طاوق! كوی شهر كبی اولمش!» دیدی. «آنه، شو یاز بز دخی كویه كیده‌لم می؟» آنه‌سی كولدی: «نیچون اولماسین؟ بابان ایله قونوشالم.»|Ali: «Otuz kuzu, kırk tavuk! Köy şehir gibi olmuş!» dedi. «Anne, şu yaz biz dahi köye gidelim mi?» Annesi güldü: «Niçin olmasın? Baban ile konuşalım.»"""),
sorular=Q("""
مكتوبی كیم كتیردی؟|Mektubu kim getirdi?|پوسته‌جی|دده|خواجه افندی
مكتوب كیمدن كلمشدی؟|Mektup kimden gelmişti?|دده‌دن|ننه‌دن|كمال بكدن
بو ییل قاچ قوزی طوغدی؟|Bu yıl kaç kuzu doğdu?|اوتوز|قرق|اللی
قوزیلرك قاچی آق؟|Kuzuların kaçı ak?|یكرمیسی|اونی|هپسی
طارلادن نه چیقدی؟|Tarladan ne çıktı?|اللی چوال بوغدای|قرق طاوق|یوز بورك
شهردن كویه قاچ ساعت؟|Şehirden köye kaç saat?|طقوز|اون|اوتوز
آنه‌سی نه دیدی؟|Annesi ne dedi?|نیچون اولماسین؟|اولماز|یارین كیده‌جكز"""),
ozet=dict(tr="Dede köyden mektup yazdı: otuz kuzu doğmuş, kırk tavuk alınmış; Ali yazın köye gitmek istiyor.",parca="دده كویدن بر مكتوب یازدی.".split(),sahte=["شهردن","اوقودی"])))
yaz(U)
