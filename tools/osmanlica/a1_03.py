# Ünite 3 — Bitişen ve bitişmeyen harfler. Metinler özgün.
from ortak import *
U=dict(id="a1-03",
giris=dict(baslik="Deniz, Orman, Köprü",cumleler=C("""
دكز كنیش.|Deniz geniş.
اورمان یشیل.|Orman yeşil.
كوپری اوزون.|Köprü uzun.
قوش دوارده.|Kuş duvarda.
صو صوغوق.|Su soğuk.""")),
gramer=dict(baslik="Bitişen ve Bitişmeyen Harfler",
aciklama="<p><b>Kaide 1.</b> Harflerin çoğu hem önceki hem sonraki harfe bitişir: ب پ ت ج چ س ش ق ك ل م ن ی.</p><p><b>Kaide 2.</b> <b>ا د ذ ر ز ژ و</b> yalnız kendinden önceki harfe bitişir, sonrakine bitişmez.</p><p><b>Kaide 3.</b> Bitişmeyen harften sonra gelen harf <b>başta</b> şekliyle yazılır: دوار (duvar) kelimesinde hiçbir harf sonrakine bağlanmaz.</p><p><b>Kaide 4.</b> Güzel he okutucu olduğunda ekle bitişmez: اوده (evde), دره‌لر (dereler).</p>",
tablolar=[dict(baslik="Ezber kaidesi: yedi harf sola bitişmez",satirlar=[["ا","د","ذ","ر","ز","ژ","و"],["elif","dal","zel","rı","ze","je","vav"]]),
 dict(baslik="Harfleri birleştirelim",satirlar=[["Harfler","Kelime","Okunuşu"],["د + ی + ش","دیش","diş"],["ق + و + ش","قوش","kuş"],["ی + و + ل","یول","yol"],["ب + ل + ب + ل","بلبل","bülbül"]])],
notlar=["<b>İpucu:</b> Kelime içinde boşluk gibi görünen kesinti, bitişmeyen harften gelir; yeni kelime başlamış değildir."],
ornekler=C("""
دیشم آغرییور.|Dişim ağrıyor.
كوزم كورییور.|Gözüm görüyor.
یول اوزون.|Yol uzun.
قیش صوغوق.|Kış soğuk.
یاز سیجاق.|Yaz sıcak.
چیچك آچدی.|Çiçek açtı.
ییلدز پارلاق.|Yıldız parlak.
بلبل اوتویور.|Bülbül ötüyor.
قویون ملییور.|Koyun meliyor.
روزكار اسییور.|Rüzgâr esiyor.""")),
bosluk=bosluk("""
___ ده بالق وار.|دكز|دوار|دیش|Denizde balık var.
___ ده آغاچ چوق.|اورمان|قوش|صو|Ormanda ağaç çok.
___ اوتویور.|بلبل|زیتون|دوار|Bülbül ötüyor.
كیجه ___ پارلایور.|ییلدز|یول|قاوون|Gece yıldız parlıyor.
صباح ___ ییدم.|زیتون|روزكار|كوپری|Sabah zeytin yedim.
___ ده قار یاغار.|قیش|یاز|دیش|Kışta kar yağar.
___ یمورطه ویرر.|طاوق|قویون|دوار|Tavuk yumurta verir.
___ دن سوت صاغیلیر.|قویون|چیچك|وادی|Koyundan süt sağılır."""),
secim=secim("""
دوار|دو ار بر|«duvar» tek kelimedir; harfleri sonrakine bitişmez.|duvar
قوش|قو ش‌ق|Vavdan sonra şın başta (yalın) yazılır.|kuş
یول|یلو|Sıra: ye, vav, lam.|yol
دیش|شید|Sıra: dal, ye, şın.|diş
اورمان|اورنام|Sıra: elif, vav, rı, mim, elif, nun.|orman
بلبل|بلبك|Sonda lam gelir.|bülbül
وادی|ودای|Vavdan sonra elif gelir.|vadi
دكز|دزك|Sıra: dal, kef, ze.|deniz"""),
diyaloglar=[dict(baslik="یولده (Yolda)",durum="Bir yolcu yol soruyor.",kisiler={"Yolcu":1,"Çoban":3},satirlar=D("""
Yolcu|سلام علیكم چوبان.|Selâmün aleyküm çoban.
Çoban|علیكم سلام یولجی.|Aleyküm selâm yolcu.
Yolcu|دكز اوزاقده می؟|Deniz uzakta mı?
Çoban|خیر، اورمانك آرقه‌سنده.|Hayır, ormanın arkasında.
Yolcu|هانگی یولدن كیده‌یم؟|Hangi yoldan gideyim?
Çoban|كوپریدن كچ، صاغه دون.|Köprüden geç, sağa dön.
Yolcu|صو وار می؟|Su var mı?
Çoban|وار، بویور ایچ.|Var, buyur iç.
Yolcu|اللّٰه راضی اولسون.|Allah razı olsun.
Çoban|آقشام اولویور، چابوق اول.|Akşam oluyor, çabuk ol.
Yolcu|ییلدز چیقمادن واریرم.|Yıldız çıkmadan varırım.
Çoban|یولك آچیق اولسون.|Yolun açık olsun.""")),
dict(baslik="باغچه‌ده (Bahçede)",durum="Fatma ile annesi bahçede.",kisiler={"Ana":0,"Fatma":2},satirlar=D("""
Fatma|آنا، باق چیچك آچمش.|Ana, bak çiçek açmış.
Ana|اوت، یاز كلدی.|Evet, yaz geldi.
Fatma|دوارده بر قوش وار.|Duvarda bir kuş var.
Ana|او بلبلدر.|O bülbüldür.
Fatma|نه كوزل اوتویور.|Ne güzel ötüyor.
Ana|طاوقلره صو ویردك می؟|Tavuklara su verdin mi?
Fatma|هنوز ویرمدم.|Henüz vermedim.
Ana|هاوا سیجاق، چابوق ویر.|Hava sıcak, çabuk ver.
Fatma|صوكره قاوون كسه‌لم می؟|Sonra kavun keselim mi?
Ana|كسه‌لم، زیتون ده كتیر.|Keselim, zeytin de getir.
Fatma|باش اوستنه.|Baş üstüne.
Ana|آفرین قیزم.|Aferin kızım."""))],
esle=esle("""
دكز اوزاقده می؟|اورمانك آرقه‌سنده.
صو وار می؟|وار، بویور ایچ.
یولك آچیق اولسون.|اللّٰه راضی اولسون.
دوارده نه وار؟|بر قوش وار.
صو ویردك می؟|هنوز ویرمدم.
زیتون ده كتیر.|باش اوستنه."""),
okuma=dict(baslik="درت موسم",baslikTr="Dört Mevsim",paragraflar=P("""
سنه‌ده درت موسم وار. ایلكبهارده چیچكلر آچار. قوشلر اوتر.|Senede dört mevsim var. İlkbaharda çiçekler açar. Kuşlar öter.
یازده هاوا سیجاق اولور. انسانلر دكزه كیدر. قاوون و قارپوز ییرلر.|Yazda hava sıcak olur. İnsanlar denize gider. Kavun ve karpuz yerler.
صوك بهارده روزكار اسر، یاپراقلر دوشر. قیشده قار یاغار، یوللر قاپانیر. اوده اوطورمق كوزل اولور.|Son baharda rüzgâr eser, yapraklar düşer. Kışta kar yağar, yollar kapanır. Evde oturmak güzel olur."""),
sorular=Q("""
سنه‌ده قاچ موسم وار؟|Senede kaç mevsim var?|درت|ایكی|سكز
چیچكلر نه زمان آچار؟|Çiçekler ne zaman açar?|ایلكبهارده|قیشده|صوك بهارده
یازده انسانلر نره‌یه كیدر؟|Yazda insanlar nereye gider?|دكزه|مكتبه|پازاره
یاپراقلر نه زمان دوشر؟|Yapraklar ne zaman düşer?|صوك بهارده|یازده|ایلكبهارده
قیشده نه یاغار؟|Kışta ne yağar?|قار|طاش|شكر""")),
kur=kur("""
Deniz ormanın arkasında.|دكز اورمانك آرقه‌سنده.|دوار دیش
Duvarda bir kuş var.|دوارده بر قوش وار.|كوپری یاز
Yazda hava sıcak olur.|یازده هاوا سیجاق اولور.|قیش ییلدز
Tavuklara su ver.|طاوقلره صو ویر.|زیتون یول"""),
kelimeler=kelime("""
دكز|deniz|büyük tuzlu su|isim|كنیش و طوزلی صو|geniş ve tuzlu su|دكز ماوی.|Deniz mavi.|دكز دكزه دكزك
اورمان|orman|ağaçlık yer|isim|آغاجی چوق اولان یر|ağacı çok olan yer|اورمان سسسز.|Orman sessiz.|اورمان اورمانده اورمانك
كوپری|köprü|üstünden geçilen yapı|isim|ایرماقدن كچمك ایچون یاپی|ırmaktan geçmek için yapı|كوپری اسكی.|Köprü eski.|كوپری كوپریدن كوپرینك
دوار|duvar|taştan örülen|isim|طاشدن اوریلن پرده|taştan örülen perde|دوار یوكسك.|Duvar yüksek.|دوار دوارده دواره دوارك
روزكار|rüzgâr|esen hava|isim|اسن هاوا|esen hava|روزكار صوغوق.|Rüzgâr soğuk.|روزكار
زیتون|zeytin|yağı çıkarılan meyve|isim|یاغی چیقاریلان میوه|yağı çıkarılan meyve|زیتون سیاه.|Zeytin siyah.|زیتون
قاوون|kavun|kokulu yaz meyvesi|isim|قوقولی بر یاز میوه‌سی|kokulu bir yaz meyvesi|قاوون طاتلی.|Kavun tatlı.|قاوون
قوش|kuş|kanatlı canlı|isim|قنادلی حیوان|kanatlı hayvan|قوش اوچدی.|Kuş uçtu.|قوش قوشلر
صو|su|içilen|isim|ایچیلن شی|içilen şey|صو تمیز.|Su temiz.|صو صویی صویه
چیچك|çiçek|bitkinin süsü|isim|نباتك سوسی|nebatın süsü|چیچك قیرمزی.|Çiçek kırmızı.|چیچك چیچكلر چیچكلرك
ییلدز|yıldız|gökte parlayan|isim|كیجه كوكده پارلایان|gece gökte parlayan|ییلدز اوزاق.|Yıldız uzak.|ییلدز ییلدزلر
قویون|koyun|yünlü hayvan|isim|یوكی قیرقیلان حیوان|yünü kırkılan hayvan|قویون اوتلایور.|Koyun otluyor.|قویون قویونلر قویونلرینی
طاوق|tavuk|yumurtlayan hayvan|isim|یمورطه ویرن حیوان|yumurta veren hayvan|طاوق آچ.|Tavuk aç.|طاوق طاوقلر
یول|yol|üstünde yürünen|isim|اوزرنده یورونن یر|üzerinde yürünen yer|یول طار.|Yol dar.|یول یولی یولده
بلبل|bülbül|güzel öten kuş|isim|سسی كوزل قوش|sesi güzel kuş|بلبل سوسدی.|Bülbül sustu.|بلبل بلبلك
قیش|kış|soğuk mevsim|isim|صوغوق موسم|soğuk mevsim|قیش كلدی.|Kış geldi.|قیش قیشده
یاز|yaz|sıcak mevsim; «yazmak» emri|isim|سیجاق موسم|sıcak mevsim|یاز بیتدی.|Yaz bitti.|یاز یازده
دیش|diş|ağızda çiğneyen|isim|آغزده چیكنه‌ین|ağızda çiğneyen|دیشم صاغلام.|Dişim sağlam.|دیش دیشی دیشیله
كوز|göz|görme uzvu|isim|كورمك عضوی|görmek uzvu|كوزم آچیق.|Gözüm açık.|كوز كوزی كوزینی
وادی|vadi|dağlar arası çukur|isim|طاغلر آراسنده‌كی چوقور|dağlar arasındaki çukur|وادی درین.|Vadi derin.|وادی وادیده وادی‌یه"""),
hikaye=dict(baslik="قایب قوزی",baslikTr="Kayıp Kuzu",paragraflar=P("""
حسن چوباندی. قویونلرینی هر یاز وادیده اوتلاتیردی. وادینك یاننده بویوك بر اورمان، اورمانك آرقه‌سنده ایسه دكز واردی.|Hasan çobandı. Koyunlarını her yaz vadide otlatırdı. Vadinin yanında büyük bir orman, ormanın arkasında ise deniz vardı.
بر كون حسن بر دوارك كولكه‌سنده اوطوردی. اكمك، زیتون و قاوون ییدی. بلبلك سسنی دیكله‌دی، كوزینی قاپادی. اویاندیغنده كونش باتمشدی.|Bir gün Hasan bir duvarın gölgesinde oturdu. Ekmek, zeytin ve kavun yedi. Bülbülün sesini dinledi, gözünü kapadı. Uyandığında güneş batmıştı.
قویونلری صایدی: بر قوزی اكسیك! روزكار اسییور، هاوا قیش كبی صوغویوردی. حسن یولی طوتدی، كوپریدن كچدی. چیچكلرك آراسنه، آغاجلرك آلتنه باقدی.|Koyunları saydı: bir kuzu eksik! Rüzgâr esiyor, hava kış gibi soğuyordu. Hasan yolu tuttu, köprüden geçti. Çiçeklerin arasına, ağaçların altına baktı.
كوكده ایلك ییلدز كوروندی. بر قوش اوتدی. صوكره اینجه بر سس كلدی. قوزی صو كنارنده، بر طاشك دیبنده تیتره‌یوردی. آیاغنه بر دیكن باتمشدی.|Gökte ilk yıldız göründü. Bir kuş öttü. Sonra ince bir ses geldi. Kuzu su kenarında, bir taşın dibinde titriyordu. Ayağına bir diken batmıştı.
حسن دیكنی دیشیله چكدی، قوزی‌یی قوجاغنه آلدی. اوه دوندیكنده طاوقلر چوقدن اویومشدی. آناسی قاپیده بكلیوردی: «شكر، ایكیكز ده صاغ كلدیكز» دیدی.|Hasan dikeni dişiyle çekti, kuzuyu kucağına aldı. Eve döndüğünde tavuklar çoktan uyumuştu. Anası kapıda bekliyordu: «Şükür, ikiniz de sağ geldiniz» dedi.
ایرته‌سی صباح قوزی یینه سوری‌یه قاتلدی. حسن اونی هیچ كوزندن آییرمادی. او كوندن صوكره دوارك كولكه‌سنده اویومادی.|Ertesi sabah kuzu yine sürüye katıldı. Hasan onu hiç gözünden ayırmadı. O günden sonra duvarın gölgesinde uyumadı."""),
sorular=Q("""
حسن نه ایدی؟|Hasan ne idi?|چوبان|بالقجی|معلم
اورمانك آرقه‌سنده نه واردی؟|Ormanın arkasında ne vardı?|دكز|كوی|پازار
حسن نره‌ده اویودی؟|Hasan nerede uyudu?|دوارك كولكه‌سنده|اوده|كوپریده
نه اكسیكدی؟|Ne eksikti?|بر قوزی|بر طاوق|بر كچی
قوزی نره‌ده بولوندی؟|Kuzu nerede bulundu?|صو كنارنده|اورمانده|دامده
قوزینك آیاغنه نه باتمشدی؟|Kuzunun ayağına ne batmıştı?|دیكن|طاش|دیش
قاپیده كیم بكلیوردی؟|Kapıda kim bekliyordu?|آناسی|باباسی|دده‌سی"""),
ozet=dict(tr="Hasan kuzuyu su kenarında buldu.",parca="حسن قوزی‌یی صو كنارنده بولدی.".split(),sahte="طاوق اوچدی".split())))
yaz(U)
