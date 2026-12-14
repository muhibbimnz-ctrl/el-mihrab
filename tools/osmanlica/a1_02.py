# Ünite 2 — Elif ile «e» sesi. Metinler özgün.
from ortak import *
U=dict(id="a1-02",
giris=dict(baslik="Ev, El, Ekmek",cumleler=C("""
بو بر او.|Bu bir ev.
او كوچوك.|Ev küçük.
الده اكمك وار.|Elde ekmek var.
دده اوه كلدی.|Dede eve geldi.
كدی پنجره‌ده.|Kedi pencerede.""")),
gramer=dict(baslik="«e» Sesinin Yazılışı",
aciklama="<p><b>Kaide 1.</b> Kelime başındaki «e» <b>medsiz</b> elifle (ا) yazılır: ال (el), ات (et). Med (آ) yalnız «a» içindir.</p><p><b>Kaide 2.</b> Kelime ortasındaki «e» çoğunlukla <b>yazılmaz</b>: كل (gel), سپت (sepet).</p><p><b>Kaide 3.</b> Kelime sonundaki «e» güzel he ile (ه) yazılır: دوه (deve), دره (dere).</p><p><b>Kaide 4.</b> Sonu okutucu he ile biten kelimeye ek gelirse he ekle bitiştirilmez: دره‌ده (derede).</p>",
tablolar=[dict(baslik="Kaide tablosu: «e» nerede nasıl yazılır?",satirlar=[["Yeri","Harf","Örnek","Okunuşu"],["Başta","ا","ال","el"],["Ortada","—","سپت","sepet"],["Sonda","ه","دوه","deve"]]),
 dict(baslik="«a» ile «e» farkı (kelime başı)",satirlar=[["Yazılış","Okunuş","Yazılış","Okunuş"],["آل","al","ال","el"],["آت","at","ات","et"],["آر","ar","ار","er"]])],
notlar=["<b>İpucu:</b> Arapça ve Farsça asıllı kelimeler (دفتر defter, مكتب mektep) kendi dillerindeki yazılışını korur; okutucu harf eklenmez."],
ornekler=C("""
ال آچیق.|El açık.
ات تازه.|Et taze.
ننه اوده.|Nine evde.
دوه بویوك.|Deve büyük.
دره آقییور.|Dere akıyor.
تپه یشیل.|Tepe yeşil.
سپت طولو.|Sepet dolu.
اریك اكشی.|Erik ekşi.
شكر طاتلی.|Şeker tatlı.
كچی قاچدی.|Keçi kaçtı.""")),
bosluk=bosluk("""
بو بر ___.|او|آو|آی|Bu bir ev.
___ سیجاق.|اكمك|آغاچ|آرپا|Ekmek sıcak.
___ دامه چیقدی.|كدی|دره|تپه|Kedi dama çıktı.
سپتده سكز ___ وار.|اریك|دوه|دره|Sepette sekiz erik var.
___ كیتاب اوقویور.|دده|دره|تپه|Dede kitap okuyor.
___ آچیق.|پنجره|پكمز|دوه|Pencere açık.
طاغده بر ___ وار.|كچی|مكتب|دفتر|Dağda bir keçi var.
___ دالده اوتویور.|سرچه|دوه|سپت|Serçe dalda ötüyor."""),
secim=secim("""
ال|آل|«el» medsiz elifle yazılır; آل «al» okunur.|el
دوه|دوا|Sondaki «e» he ile yazılır.|deve
دره|درا|Sondaki «e» he ile gösterilir.|dere
ات|آت|آت «at» okunur.|et
ننه|ننا|Sondaki «e» he ile yazılır.|nine
تپه|تپا|Sonda «e» için he kullanılır.|tepe
سپت|ساپات|Ortadaki «e» için harf yazılmaz.|sepet
اكمك|آكمك|Baştaki «e» medsizdir.|ekmek"""),
diyaloglar=[dict(baslik="مكتبده (Mektepte)",durum="Ayşe ile Emine sınıfta konuşuyor.",kisiler={"Ayşe":0,"Emine":2},satirlar=D("""
Ayşe|امینه، دفترك نره‌ده؟|Emine, defterin nerede?
Emine|دفترم اوده قالدی.|Defterim evde kaldı.
Ayşe|درس باشلایور.|Ders başlıyor.
Emine|بكا بر كاغد ویرر میسك؟|Bana bir kâğıt verir misin?
Ayşe|البته، بویور.|Elbette, buyur.
Emine|تشكر ایدرم.|Teşekkür ederim.
Ayşe|چانته‌كده نه وار؟|Çantanda ne var?
Emine|اكمك و سكز اریك وار.|Ekmek ve sekiz erik var.
Ayşe|اریك اكشی می؟|Erik ekşi mi?
Emine|خیر، طاتلی.|Hayır, tatlı.
Ayşe|درسدن صوكره ییه‌لم.|Dersten sonra yiyelim.
Emine|پكی، برابر ییه‌لم.|Peki, beraber yiyelim.""")),
dict(baslik="دده‌نك اوی (Dedenin Evi)",durum="Torun dedesine geliyor.",kisiler={"Dede":1,"Ali":3},satirlar=D("""
Ali|دده، بن كلدم.|Dede, ben geldim.
Dede|خوش كلدك اوغلم.|Hoş geldin oğlum.
Ali|خوش بولدق. ننه‌م نره‌ده؟|Hoş bulduk. Ninem nerede?
Dede|ننه‌ك پكمز یاپییور.|Ninen pekmez yapıyor.
Ali|كدی نره‌ده؟|Kedi nerede?
Dede|پنجره‌نك اوكنده اویویور.|Pencerenin önünde uyuyor.
Ali|كچی ده وار می؟|Keçi de var mı?
Dede|وار، تپه‌ده اوتلایور.|Var, tepede otluyor.
Ali|كیدوب باقه‌بیلیر میم؟|Gidip bakabilir miyim?
Dede|اول اكمك یه.|Evvel ekmek ye.
Ali|پكی دده.|Peki dede.
Dede|آفرین.|Aferin."""))],
esle=esle("""
خوش كلدك.|خوش بولدق.
دفترك نره‌ده؟|اوده قالدی.
اریك اكشی می؟|خیر، طاتلی.
كدی نره‌ده؟|پنجره‌نك اوكنده.
تشكر ایدرم.|بر شی دكل.
ننه‌م نه یاپییور؟|پكمز یاپییور."""),
okuma=dict(baslik="كویمز",baslikTr="Köyümüz",paragraflar=P("""
كویمز كوچوك و یشیل. اوكده بر دره آقییور. آرقه‌ده بر تپه وار.|Köyümüz küçük ve yeşil. Önde bir dere akıyor. Arkada bir tepe var.
هر اوك بر باغچه‌سی وار. باغچه‌لرده اریك آغاجلری وار. سرچه‌لر دالده اوتویور.|Her evin bir bahçesi var. Bahçelerde erik ağaçları var. Serçeler dalda ötüyor.
صباح كویلی تارلایه كیدر. آقشام اوه دونر. ننه‌لر اكمك پیشیریر، دده‌لر مثل آکلاتیر.|Sabah köylü tarlaya gider. Akşam eve döner. Nineler ekmek pişirir, dedeler masal anlatır."""),
sorular=Q("""
كوی ناصل؟|Köy nasıl?|یشیل|صاری|قیزیل
اوكده نه آقییور؟|Önde ne akıyor?|دره|دكز|پكمز
باغچه‌لرده نه وار؟|Bahçelerde ne var?|اریك آغاجلری|دوه‌لر|قایالر
سرچه‌لر نره‌ده اوتویور؟|Serçeler nerede ötüyor?|دالده|اوده|صوده
مثلی كیم آکلاتیر؟|Masalı kim anlatır?|دده‌لر|سرچه‌لر|كدیلر""")),
kur=kur("""
Köyümüz küçük ve yeşil.|كویمز كوچوك و یشیل.|دوه اوده
Sepette sekiz erik var.|سپتده سكز اریك وار.|دفتر كلدی
Kedi pencerede uyuyor.|كدی پنجره‌ده اویویور.|تپه اكمك
Dede eve geldi.|دده اوه كلدی.|دره ال"""),
kelimeler=kelime("""
ال|el|kolun ucundaki uzuv|isim|طوتمغه یارایان عضو|tutmağa yarayan uzuv|الم تمیز.|Elim temiz.|ال النده الده الندن الیله
ات|et|kasaptan alınan gıda|isim|قصابدن آلینان غدا|kasaptan alınan gıda|ات پیشدی.|Et pişti.|ات اتی
او|ev|içinde oturulan yapı|isim|ایچنده اوطوریلان یر|içinde oturulan yer|او كوچوك.|Ev küçük.|او اوه اوده اوك اودن
اریك|erik|bir meyve|isim|ایلكبهارده چیچك آچان میوه|ilkbaharda çiçek açan meyve|اریك یشیل.|Erik yeşil.|اریك اریكلر
اكمك|ekmek|undan yapılan temel gıda|isim|فرونده پیشن غدا|fırında pişen gıda|اكمك تازه.|Ekmek taze.|اكمك اكمكی
دوه|deve|çöl hayvanı|isim|چولده یورویه‌ن حیوان|çölde yürüyen hayvan|دوه صبرلی.|Deve sabırlı.|دوه دوه‌سی
كدی|kedi|miyavlayan hayvan|isim|فاره طوتان حیوان|fare tutan hayvan|كدی اویویور.|Kedi uyuyor.|كدی كدیسی
دره|dere|küçük akarsu|isim|كوچوك آقار صو|küçük akar su|دره بولانیق.|Dere bulanık.|دره دره‌نك دره‌یه دره‌ده دره‌نك
تپه|tepe|küçük yükselti|isim|طاغدن كوچوك یوكسكلك|dağdan küçük yükseklik|تپه یشیل.|Tepe yeşil.|تپه تپه‌ده تپه‌یه تپه‌ده
پنجره|pencere|ışık giren açıklık|isim|اوه ایشیق ویرن آچیقلق|eve ışık veren açıklık|پنجره آچیق.|Pencere açık.|پنجره پنجره‌دن پنجره‌ده پنجره‌نك
سپت|sepet|örme kap|isim|دالدن اوریلن قاب|daldan örülen kap|سپت طولو.|Sepet dolu.|سپت سپتی سپتنی
دده|dede|babanın babası|isim|بابانك باباسی|babanın babası|دده‌م كلدی.|Dedem geldi.|دده دده‌سی دده‌سنه
ننه|nine|annenin annesi|isim|آنانك آناسی|ananın anası|ننه‌م اوده.|Ninem evde.|ننه ننه‌سی ننه‌سنه
كچی|keçi|sakallı hayvan|isim|صقاللی، اینادجی حیوان|sakallı, inatçı hayvan|كچی قاچدی.|Keçi kaçtı.|كچی كچیسی كچیلرینی
سرچه|serçe|küçük bir kuş|isim|كوچوك بر قوش|küçük bir kuş|سرچه اوچدی.|Serçe uçtu.|سرچه
یشیل|yeşil|yaprağın rengi|sıfat|یاپراغك رنكی|yaprağın rengi|یشیل تپه.|Yeşil tepe.|یشیل
شكر|şeker|tatlandırıcı|isim|چایی طاتلیلاشدیران|çayı tatlılaştıran|شكر آز.|Şeker az.|شكر
دفتر|defter|yazı yazılan|isim|یازی یازیلان شی|yazı yazılan şey|دفترم ینی.|Defterim yeni.|دفتر دفترینه دفتری دفترینی
مكتب|mektep|ders okunan yer|isim|درس اوقونان یر|ders okunan yer|مكتب آچیق.|Mektep açık.|مكتب مكتبدن مكتبه
سكز|sekiz|yediden sonraki sayı|sayı|یدیدن صوكره‌كی عدد|yediden sonraki adet|سكز قلم.|Sekiz kalem.|سكز"""),
hikaye=dict(baslik="ننه‌نك سپتی",baslikTr="Ninenin Sepeti",paragraflar=P("""
زینب مكتبدن كلدی. دفترینی بر یانه براقدی. ننه‌سی پنجره‌نك اوكنده اوطورویوردی. «قیزم، بو سپتی دده‌كه كوتور» دیدی. سپتده اكمك، ات، شكر و سكز اریك واردی.|Zeynep mektepten geldi. Defterini bir yana bıraktı. Ninesi pencerenin önünde oturuyordu. «Kızım, bu sepeti dedene götür» dedi. Sepette ekmek, et, şeker ve sekiz erik vardı.
دده‌سی تپه‌ده كچیلرینی اوتلاتییوردی. زینب اودن چیقدی. كدی ده آرقه‌سندن كلدی. یشیل دره‌نك كنارندن یورودیلر.|Dedesi tepede keçilerini otlatıyordu. Zeynep evden çıktı. Kedi de arkasından geldi. Yeşil derenin kenarından yürüdüler.
یولده بر دوه كوردیلر. دوه صو ایچیوردی. زینب اوكا باقاركن سپت الندن دوشدی. اریكلر یره طاغلدی. بر سرچه كلدی، اكمكی دیدیكله‌مكه باشلادی. كدی سرچه‌یه طوغری آتلادی.|Yolda bir deve gördüler. Deve su içiyordu. Zeynep ona bakarken sepet elinden düştü. Erikler yere dağıldı. Bir serçe geldi, ekmeği didiklemeye başladı. Kedi serçeye doğru atladı.
سرچه اوچدی، كدی صویه دوشدی! زینب كولدی، كدیسنی الیله طوتوب چیقاردی. اریكلری برر برر طوپلادی.|Serçe uçtu, kedi suya düştü! Zeynep güldü, kedisini eliyle tutup çıkardı. Erikleri birer birer topladı.
تپه‌یه واردیغنده دده‌سی صوردی: «قاچ اریك وار؟» زینب صایدی: «یدی.» دده‌سی كولدی: «بری ده دره‌نك قسمتی!»|Tepeye vardığında dedesi sordu: «Kaç erik var?» Zeynep saydı: «Yedi.» Dedesi güldü: «Biri de derenin kısmeti!»
برابر بر آغاجك آلتنده اوطوردیلر. اكمك و ات ییدیلر. كچیلر یشیل اوتلر ییدی، كدی ده كونشده قوریدی. آقشام اولنجه زینب بوش سپتی آلدی، دده‌سنك الندن طوتدی و اوه دوندی.|Beraber bir ağacın altında oturdular. Ekmek ve et yediler. Keçiler yeşil otlar yedi, kedi de güneşte kurudu. Akşam olunca Zeynep boş sepeti aldı, dedesinin elinden tuttu ve eve döndü."""),
sorular=Q("""
سپتی كیم ویردی؟|Sepeti kim verdi?|ننه‌سی|دده‌سی|آناسی
دده‌سی نره‌ده ایدی؟|Dedesi nerede idi?|تپه‌ده|اوده|مكتبده
زینبك آرقه‌سندن كیم كلدی؟|Zeynep'in arkasından kim geldi?|كدی|كچی|دوه
دوه نه یاپیوردی؟|Deve ne yapıyordu?|صو ایچیوردی|اویویوردی|قوشویوردی
اكمكی كیم دیدیكله‌دی؟|Ekmeği kim didikledi?|سرچه|كچی|دوه
صویه كیم دوشدی؟|Suya kim düştü?|كدی|سرچه|زینب
دده‌سنه قاچ اریك اولاشدی؟|Dedesine kaç erik ulaştı?|یدی|سكز|اون"""),
ozet=dict(tr="Zeynep sepeti dedesine götürdü.",parca="زینب سپتی دده‌سنه كوتوردی.".split(),sahte="دوه اویودی".split())))
yaz(U)
