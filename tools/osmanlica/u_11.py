# Ünite 11 (Bölüm II, 2) — Hâl Ekleri I: belirtme, yönelme, bulunma, ayrılma. Kaide kaynağı: İÜ AUZEF «Osmanlı Türkçesi»
# 3. ünite (kevserhavuzu.com/documents/1-osmanli-turkcesi-185.pdf): belirtme ünsüzden sonra ـی (كتابی), ünlüden sonra ـیی
# (كوپه‌یی); yönelme ـه / ünlüden sonra ـیه (اوقوله); bulunma ـده (اوقولده); ayrılma ـدن (كوكدن «gökten»); ünsüz benzeşmesi
# yazıya yansımaz, ekler son harfe göre değişmez. Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-11",
giris=dict(baslik="Köye Yolculuk",cumleler=C("""
اودن چیقدیلر.|Evden çıktılar.
اسكله‌یه كیتدیلر.|İskeleye gittiler.
ایستاسیونده ترنی بكله‌دیلر.|İstasyonda treni beklediler.
علی بوغچه‌یی طاشیدی.|Ali bohçayı taşıdı.
ترن اوزاقدن كلدی.|Tren uzaktan geldi.""")),
gramer=dict(baslik="Hâl Ekleri I: -ı, -a, -da, -dan",
aciklama="<p>İsim cümlede dört sık ek alır: <b>belirtme</b> (-ı), <b>yönelme</b> (-a), <b>bulunma</b> (-da), <b>ayrılma</b> (-dan). Çokluk ekinde olduğu gibi bu eklerin de yazılışı sabittir.</p><p><b>Kaide 1 — Belirtme (-ı, -i, -u, -ü):</b> Ünsüzden sonra <span class='fa'>ـی</span>: <span class='fa'>كتابی</span> «kitabı», <span class='fa'>بیلتی</span> «bileti». Ünlüden sonra <span class='fa'>ـیی</span>: <span class='fa'>بابایی</span> «babayı», <span class='fa'>بوغچه‌یی</span> «bohçayı».</p><p><b>Kaide 2 — Yönelme (-a, -e):</b> Ünsüzden sonra <span class='fa'>ـه</span>: <span class='fa'>اوه</span> «eve», <span class='fa'>واپوره</span> «vapura». Ünlüden sonra <span class='fa'>ـیه</span>: <span class='fa'>بابایه</span> «babaya», <span class='fa'>اسكله‌یه</span> «iskeleye».</p><p><b>Kaide 3 — Bulunma (-da, -de, -ta, -te):</b> Her zaman <span class='fa'>ـده</span>: <span class='fa'>اوده</span> «evde», <span class='fa'>ترنده</span> «trende», <span class='fa'>كتابده</span> «kitapta».</p><p><b>Kaide 4 — Ayrılma (-dan, -den, -tan, -ten):</b> Her zaman <span class='fa'>ـدن</span>: <span class='fa'>اودن</span> «evden», <span class='fa'>كوكدن</span> «gökten», <span class='fa'>اوزاقدن</span> «uzaktan».</p><p><b>Kaide 5 — Benzeşme yazılmaz:</b> Okurken «t» sesi duyulsa da yazıda hep <span class='fa'>د</span> kalır: <span class='fa'>كتابده</span> «kitapta», <span class='fa'>اوزاقدن</span> «uzaktan». Ek, kelimenin son harfine göre değişmez.</p><p><b>Kaide 6 — He ile biten kelime:</b> He korunur, ek ayrı yazılır: <span class='fa'>اسكله‌یه</span>، <span class='fa'>اسكله‌ده</span>، <span class='fa'>اسكله‌دن</span>.</p>",
tablolar=[dict(baslik="Dört hâl eki",satirlar=[["Hâl","Ünsüzden sonra","Ünlüden sonra","He ile biten"],["belirtme -ı","بیلتی","بابایی","بوغچه‌یی"],["yönelme -a","اوه","بابایه","اسكله‌یه"],["bulunma -da","اوده","باباده","اسكله‌ده"],["ayrılma -dan","اودن","بابادن","اسكله‌دن"]]),
 dict(baslik="Benzeşme yazıya geçmez",satirlar=[["Yazılış","Okunuşu"],["كتابده","kitapta"],["اوزاقدن","uzaktan"],["كوكدن","gökten"],["بیلتدن","biletten"]])],
kartBaslik="Hâl ekleri (dokun, dinle)",
kartlar=[["ـی","belirtme: -ı, -i","kitabı"],["ـیی","ünlüden sonra: -yı, -yi","babayı"],["ـه","yönelme: -a, -e","eve"],["ـیه","ünlüden sonra: -ya, -ye","babaya"],["ـده","bulunma: -da, -de, -ta, -te","evde"],["ـدن","ayrılma: -dan, -den, -tan, -ten","evden"]],
notlar=["<b>Bir harf, iki iş:</b> Sondaki <span class='fa'>ه</span> bazen yönelme ekidir (<span class='fa'>اوه</span> «eve»), bazen kelimenin kendi harfidir (<span class='fa'>اوطه</span> «oda»). Hangisi olduğunu kelimeyi tanıyarak anlarsın.","<b>Ek sırası:</b> Çokluk eki önce, hâl eki sonra gelir: <span class='fa'>بیلتلری</span> «biletleri», <span class='fa'>باغلرده</span> «bağlarda».","Üçüncü kişi iyelikten sonra araya bir <span class='fa'>ن</span> girer: <span class='fa'>اونده</span> «evinde». Bunu 13. ünitede göreceksin."],
ornekler=C("""
كتابی|kitabı|
بابایی|babayı|
اوه|eve|
بابایه|babaya|
ترنده|trende|
كتابده|kitapta|
اودن|evden|
اوزاقدن|uzaktan|
علی بوغچه‌یی طاشیدی.|Ali bohçayı taşıdı.
ترن اوزاقدن كلدی.|Tren uzaktan geldi.""")),
bosluk=bosluk("""
احمد افندی ___ چیقدی.|اودن|اوتن|اوددن|Ahmed Efendi evden çıktı.
اول ___ كیتدیلر.|اسكله‌یه|اسكلیه|اسكله‌ه|Evvel iskeleye gittiler.
علی ___ طاشیدی.|بوغچه‌یی|بوغچی|بوغچه‌ای|Ali bohçayı taşıdı.
یولجیلر ___ بكلیوردی.|ترنی|ترنیی|ترننی|Yolcular treni bekliyordu.
احمد افندی درت ___ آلدی.|بیلت|بیلتلر|بیلتی|Ahmed Efendi dört bilet aldı.
ترن ___ دودوك چالدی.|اوزاقدن|اوزاقتن|اوزاقده|Tren uzaktan düdük çaldı.
آیشه ___ دیشاری باقدی.|پنجره‌دن|پنجره‌ده|پنجرتن|Ayşe pencereden dışarı baktı.
كویه یاقین بر ___ ایندیلر.|ایستاسیونده|ایستاسیونته|ایستاسیونه|Köye yakın bir istasyonda indiler."""),
secim=secim("""
كتابده|كتابته|Bulunma eki hep ـده yazılır; «kitapta» okunsa da benzeşme yazılmaz.|«Kitapta» hangisi?
اوزاقدن|اوزاقتن|Ayrılma eki hep ـدن yazılır.|«Uzaktan» hangisi?
بابایی|بابای|Ünlüyle biten kelimede belirtme eki ـیی olur.|«Babayı» hangisi?
بابایه|بابه|Ünlüyle biten kelimede yönelme eki ـیه olur.|«Babaya» hangisi?
بیلتی|بیلتیی|Ünsüzle biten kelimede belirtme eki ـی'dir.|«Bileti» hangisi?
اوه|اویه|Ünsüzle biten kelimede yönelme eki ـه'dir.|«Eve» hangisi?
اسكله‌ده|اسكلده|He ile biten kelimede he düşmez, ek ayrı yazılır.|«İskelede» hangisi?
بوغچه‌یی|بوغچه‌ی|He ile biten kelimede belirtme eki ـیی olur.|«Bohçayı» hangisi?"""),
diyaloglar=[dict(baslik="İstasyonda",durum="Aile köye gitmek için istasyona gelmiş; Ahmed Efendi gişeden bilet alıyor.",kisiler={"Ali":1,"Ahmed Efendi":3,"Ayşe":2,"Memur":5},satirlar=D("""
Ali|بابا، ترن نره‌ده؟|Baba, tren nerede?
Ahmed Efendi|هنوز كلمدی. اوزاقدن كله‌جك.|Henüz gelmedi. Uzaktan gelecek.
Ayşe|بیلتلری كیمدن آلاجغز؟|Biletleri kimden alacağız?
Ahmed Efendi|كیشه‌دن آلیرز. كلڭ، برابر كیده‌لم.|Gişeden alırız. Gelin, beraber gidelim.
Memur|بویورڭ افندم، نره‌یه؟|Buyurun efendim, nereye?
Ahmed Efendi|كویه، درت بیلت لطفاً.|Köye, dört bilet lütfen.
Memur|بویورڭ. ترن ایكینجی یولدن قالقه‌جق.|Buyurun. Tren ikinci yoldan kalkacak.
Ali|بابا، بوغچه‌یی بن طاشییه‌یم!|Baba, bohçayı ben taşıyayım!
Ayşe|بن ده پنجره‌نك یاننده اوطورمق ایستیورم.|Ben de pencerenin yanında oturmak istiyorum.
Ahmed Efendi|اولور. ترنده هركس پنجره‌دن باقار.|Olur. Trende herkes pencereden bakar.
Ali|ایشته ترن! دودوكی ایشیدیور میسڭز؟|İşte tren! Düdüğü işitiyor musunuz?
Ahmed Efendi|هایدی، بوغچه‌لری آلڭ و ترنه بینڭ!|Haydi, bohçaları alın ve trene binin!"""))],
esle=esle("""
ترن نره‌ده؟|هنوز كلمدی.
بیلتلری كیمدن آلیرز؟|كیشه‌دن.
نره‌یه؟|كویه، درت بیلت.
ترن هانكی یولدن قالقه‌جق؟|ایكینجی یولدن.
بوغچه‌یی كیم طاشیه‌جق؟|علی.
آیشه نره‌ده اوطورمق ایستیور؟|پنجره‌نك یاننده."""),
okuma=dict(baslik="حال اكلری",baslikTr="Hâl Ekleri",paragraflar=P("""
اسم جمله‌ده اك آلیر. «كتابی» «ـی» ایله، «بابایی» «ـیی» ایله یازیلیر. سسلی ایله بیتن كلمه‌یه «ـیی» كلیر.|İsim cümlede ek alır. «Kitabı» «-ı» ile, «babayı» «-yı» ile yazılır. Sesli ile biten kelimeye «-yı» gelir.
«اوه» و «بابایه» كلمه‌لرنده یونلمه اكی واردر. «اوده»، «اودن» كلمه‌لرنده ایسه بولونمه و آیریلمه اكلری واردر.|«Eve» ve «babaya» kelimelerinde yönelme eki vardır. «Evde», «evden» kelimelerinde ise bulunma ve ayrılma ekleri vardır.
«كتابده» و «اوزاقدن» كلمه‌لرنده «t» سسی ایشیدیلیر، فقط «د» یازیلیر. اكلر سسه كوره دكیشمز.|«Kitapta» ve «uzaktan» kelimelerinde «t» sesi işitilir, fakat «d» yazılır. Ekler sese göre değişmez."""),
sorular=Q("""
«كتابی» كلمه‌سنده هانكی اك وار؟|«Kitabı» kelimesinde hangi ek var?|«ـی»|«ـده»|«ـدن»
سسلی ایله بیتن كلمه‌یه هانكی اك كلیر؟|Sesli ile biten kelimeye hangi ek gelir?|«ـیی»|«ـی»|«ـده»
«اوه» كلمه‌سنده هانكی اك وار؟|«Eve» kelimesinde hangi ek var?|یونلمه اكی|بولونمه اكی|آیریلمه اكی
«كتابده» ناصل اوقونور؟|«Kitapta» nasıl okunur?|«kitapta»|«kitabı»|«kitaba»
اكلر سسه كوره دكیشیر می؟|Ekler sese göre değişir mi?|دكیشمز|دكیشیر|هپ دكیشیر""")),
kur=kur("""
Evden çıktılar.|اودن چیقدیلر.|اوده كیردیلر
İskeleye gittiler.|اسكله‌یه كیتدیلر.|اسكله‌ده كلدیلر
Ali bohçayı taşıdı.|علی بوغچه‌یی طاشیدی.|بوغچه‌ده آلدی
Tren uzaktan geldi.|ترن اوزاقدن كلدی.|اوزاغه كیتدی"""),
kelimeler=kelime("""
ترن|tren|tren|isim|Fransızca|راییلر اوزرنده كیدن عربه‌لر|raylar üzerinde giden arabalar|یولجیلر ترنی بكلیوردی.|Yolcular treni bekliyordu.||ترن ترنی ترنده ترنه
واپور|vapur|vapur|isim|Fransızca|بوخار ایله ایشله‌ین كمی|buhar ile işleyen gemi|واپوره بیندیلر.|Vapura bindiler.||واپور واپوره
ایستاسیون|istasyon|istasyon|isim|Fransızca|ترنك طوردیغی یر|trenin durduğu yer|ایستاسیونده یولجیلر واردی.|İstasyonda yolcular vardı.||ایستاسیون ایستاسیونده ایستاسیوندن
بیلت|bilet|bilet|isim|Fransızca|یولجینك آلدیغی كاغد|yolcunun aldığı kâğıt|احمد افندی درت بیلت آلدی.|Ahmed Efendi dört bilet aldı.||بیلت بیلتلری
بوغچه|bohça|bohça|isim|Türkçe|ایچینه اشیا باغلانان بز|içine eşya bağlanan bez|علی بوغچه‌یی طاشیدی.|Ali bohçayı taşıdı.||بوغچه بوغچه‌یی بوغچه‌لری
یولجی|yolcu|yolcu|isim|Türkçe|یوله چیقان كیمسه|yola çıkan kimse|یولجیلر ترنی بكلیوردی.|Yolcular treni bekliyordu.||یولجی یولجیلر
اسكله|iskele|iskele|isim|İtalyanca|كمیلرك یاناشدیغی یر|gemilerin yanaştığı yer|اول اسكله‌یه كیتدیلر.|Evvel iskeleye gittiler.||اسكله اسكله‌یه
یوقوش|yokuş|yokuş|isim|Türkçe|یوقاری‌یه چیقان یول|yukarıya çıkan yol|ایستاسیوندن كویه بر یوقوش واردی.|İstasyondan köye bir yokuş vardı.||یوقوش
باغ|bağ|bağ|isim|Farsça|اوزوم اكیلن یر|üzüm ekilen yer|ترن باغلرك یانندن كچدی.|Tren bağların yanından geçti.||باغ باغلرك
بوستان|bostan|bostan|isim|Farsça|قاوون و قارپوز اكیلن یر|kavun ve karpuz ekilen yer|بوستانلر یشیل ایدی.|Bostanlar yeşil idi.||بوستان بوستانلرك
اوزاق|uzak|uzak|sıfat|Türkçe|یاقین اولمایان|yakın olmayan|ترن اوزاقدن كلدی.|Tren uzaktan geldi.||اوزاق اوزاقدن
یاقین|yakın|yakın|sıfat|Türkçe|اوزاق اولمایان|uzak olmayan|كویه یاقین بر ایستاسیون.|Köye yakın bir istasyon.||یاقین
بینمك|binmek|binmek|fiil|Türkçe|بر عربه‌یه یا آته چیقمق|bir arabaya ya ata çıkmak|واپوره بیندیلر.|Vapura bindiler.||بینمك بیندیلر بینڭ
اینمك|inmek|inmek|fiil|Türkçe|یوقاریدن آشاغی‌یه كلمك|yukarıdan aşağıya gelmek|بر ایستاسیونده ایندیلر.|Bir istasyonda indiler.||اینمك ایندیلر
اولاشمق|ulaşmak|ulaşmak|fiil|Türkçe|كیدیلن یره وارمق|gidilen yere varmak|آقشام اوستی كویه اولاشدیلر.|Akşam üstü köye ulaştılar.||اولاشمق اولاشدیلر
آیریلمق|ayrılmak|ayrılmak|fiil|Türkçe|بر یردن یا كیمسه‌دن اوزاقلاشمق|bir yerden ya kimseden uzaklaşmak|شهردن آیریلدق.|Şehirden ayrıldık.||آیریلمق آیریلدق
دونمك|dönmek|dönmek|fiil|Türkçe|كلدیكی یره كری كیتمك|geldiği yere geri gitmek|شهره دونمك یوق!|Şehre dönmek yok!||دونمك
صباح|sabah|sabah|isim|Arapça|كونك ایلك ساعتلری|günün ilk saatleri|صباح اركندن اودن چیقدیلر.|Sabah erkenden evden çıktılar.||صباح
كونش|güneş|güneş|isim|Türkçe|كوكده پارلایان ایشیق|gökte parlayan ışık|كونش طاغلرك اوزرنده پارلیوردی.|Güneş dağların üzerinde parlıyordu.||كونش
هوا|hava|hava|isim|Arapça|نفس آلدیغمز شی|nefes aldığımız şey|هوا آچیق ایدی.|Hava açık idi.||هوا"""),
hikaye=dict(baslik="كویه یولجیلق",baslikTr="Köye Yolculuk",paragraflar=P("""
یاز كلدی. احمد افندی، فاطمه خانم و چوجوقلر صباح اركندن اودن چیقدیلر.|Yaz geldi. Ahmed Efendi, Fatma Hanım ve çocuklar sabah erkenden evden çıktılar.
اول اسكله‌یه كیتدیلر. علی بوغچه‌یی طاشیدی. واپوره بیندیلر و قارشی‌یه كچدیلر.|Evvel iskeleye gittiler. Ali bohçayı taşıdı. Vapura bindiler ve karşıya geçtiler.
ایستاسیونده یولجیلر ترنی بكلیوردی. احمد افندی كیشه‌دن درت بیلت آلدی. ترن اوزاقدن دودوك چالدی.|İstasyonda yolcular treni bekliyordu. Ahmed Efendi gişeden dört bilet aldı. Tren uzaktan düdük çaldı.
ترنده آیشه پنجره‌دن دیشاری باقدی. كونش طاغلرك اوزرنده پارلیوردی. هوا آچیق، كوك ماوی ایدی.|Trende Ayşe pencereden dışarı baktı. Güneş dağların üzerinde parlıyordu. Hava açık, gök mavi idi.
ترن باغلرك و بوستانلرك یانندن كچدی. طقوز ساعت صوكره كویه یاقین بر ایستاسیونده ایندیلر.|Tren bağların ve bostanların yanından geçti. Dokuz saat sonra köye yakın bir istasyonda indiler.
ایستاسیوندن كویه بر یوقوش واردی. دده عربه ایله اونلری بكلیوردی. «خوش كلدڭز!» دیدی و بوغچه‌لری عربه‌یه قویدی.|İstasyondan köye bir yokuş vardı. Dede araba ile onları bekliyordu. «Hoş geldiniz!» dedi ve bohçaları arabaya koydu.
آقشام اوستی كویه اولاشدیلر. علی: «شهردن آیریلدق، اما بوراده چوق مسعودز!» دیدی. دده كولدی: «یاز بیتمه‌دن شهره دونمك یوق!»|Akşam üstü köye ulaştılar. Ali: «Şehirden ayrıldık, ama burada çok mesuduz!» dedi. Dede güldü: «Yaz bitmeden şehre dönmek yok!»"""),
sorular=Q("""
عائله صباح اركندن نره‌دن چیقدی؟|Aile sabah erkenden nereden çıktı?|اودن|مكتبدن|جامعدن
علی نه طاشیدی؟|Ali ne taşıdı?|بوغچه‌یی|بیلتلری|چوركلری
احمد افندی قاچ بیلت آلدی؟|Ahmed Efendi kaç bilet aldı?|درت|ایكی|اوچ
ترنده آیشه نره‌دن باقدی؟|Trende Ayşe nereden baktı?|پنجره‌دن|قاپیدن|دامدن
ترن نه‌لرك یانندن كچدی؟|Tren nelerin yanından geçti?|باغلرك و بوستانلرك|دڭزك|بر جامعك
ایستاسیونده كیم بكلیوردی؟|İstasyonda kim bekliyordu?|دده|ننه|كمال بك
دده نه دیدی؟|Dede ne dedi?|یاز بیتمه‌دن شهره دونمك یوق|یارین دونڭ|هوا صوغوق"""),
ozet=dict(tr="Aile evden çıktı; vapurla karşıya geçip trenle köye gitti, Dede onları istasyonda karşıladı.",parca="عائله ترن ایله كویه كیتدی.".split(),sahte=["واپوردن","دوندی"])))
yaz(U)
