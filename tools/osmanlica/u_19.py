# Ünite 19 (Bölüm II, 10) — Gelecek, Şart, Gereklilik. Kaide kaynağı: İÜ AUZEF «Osmanlı Türkçesi» ders kitabı
# (kevserhavuzu.com/documents/1-osmanli-turkcesi-185.pdf: -acak آله جق، -ecek ویره جك, a/e he ile: باقه جغم، كوره جكم;
# şart ـسه: قاچسه، كچسه; gereklilik -malı قوشملی (قوشمالی)، -meli كچملی (كچمه لی), bu ek sonraki eklerle bitişmez).
# Tanık: اوله‌جق، ایده‌جك، ایده‌جكم، كله‌جك، اولسه، اولورسه، كلسه (kaynak/tanik.json). -malı'nın kişi ekleri öğretilmedi.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-19",
giris=dict(baslik="Misafir Gelecek",cumleler=C("""
دده ایله ننه بزه كله‌جك.|Dede ile Nine bize gelecek.
بن یورغانلری حاضرلایه‌جغم.|Ben yorganları hazırlayacağım.
اوی تمیزله‌ملی.|Evi temizlemeli.
قار یاغسه ده واپور ایشلر.|Kar yağsa da vapur işler.
هوا كوزل اولورسه، بوغازی كزه‌لم.|Hava güzel olursa, Boğaz'ı gezelim.""")),
gramer=dict(baslik="Gelecek, Şart, Gereklilik",
aciklama="<p><b>Kaide 1 — Gelecek zaman (-acak, -ecek):</b> Ekin başındaki a/e sesi <b>he</b> ile yazılır: kalın fiilde <span class='fa'>ـه‌جق</span>: <span class='fa'>آله‌جق</span> «alacak»; ince fiilde <span class='fa'>ـه‌جك</span>: <span class='fa'>ویره‌جك</span> «verecek». Ünlüyle biten fiilde araya <span class='fa'>ی</span> girer: <span class='fa'>اوقویه‌جق</span> «okuyacak». Ünlüyle başlayan ek gelince kalın fiilde kaf gayn olur: <span class='fa'>باقه‌جغم</span> «bakacağım», ince fiilde kef kalır: <span class='fa'>كوره‌جكم</span> «göreceğim».</p><p><b>Kaide 2 — Şart (-sa, -se):</b> <span class='fa'>ـسه</span>: <span class='fa'>قاچسه</span> «kaçsa», <span class='fa'>كچسه</span> «geçse», <span class='fa'>اولسه</span> «olsa». Geniş zamanla: <span class='fa'>اولورسه</span> «olursa», <span class='fa'>یاغارسه</span> «yağarsa».</p><p><b>Kaide 3 — Gereklilik (-malı, -meli):</b> <span class='fa'>ـملی</span>: <span class='fa'>قوشملی</span> «koşmalı», <span class='fa'>كچملی</span> «geçmeli». Ünlüyle yazılışları da vardır: <span class='fa'>قوشمالی</span>، <span class='fa'>كچمه‌لی</span>. Bu ek kendinden sonraki eklerle bitişmez.</p>",
tablolar=[dict(baslik="Gelecek zaman",satirlar=[["Kişi","almak","görmek"],["ben","آله‌جغم","كوره‌جكم"],["sen","آله‌جقسڭ","كوره‌جكسڭ"],["o","آله‌جق","كوره‌جك"],["biz","آله‌جغز","كوره‌جكز"],["siz","آله‌جقسڭز","كوره‌جكسڭز"],["onlar","آله‌جقلر","كوره‌جكلر"]]),
 dict(baslik="Şart ve gereklilik",satirlar=[["Yazılış","Okunuşu","Ek"],["قاچسه","kaçsa","ـسه"],["كچسه","geçse","ـسه"],["اولورسه","olursa","ـر + ـسه"],["قوشملی","koşmalı","ـملی"],["كچملی","geçmeli","ـملی"],["تمیزله‌ملی","temizlemeli","ـملی"]])],
kartBaslik="Üç ek (dokun, dinle)",
kartlar=[["ـه‌جق","gelecek, kalın","alacak"],["ـه‌جك","gelecek, ince","verecek"],["ـه‌جغم","kaf → gayn","bakacağım"],["ـسه","şart","olsa"],["ـملی","gereklilik","geçmeli"]],
notlar=["<b>He ve ZWNJ:</b> Gelecek ekindeki he kelimenin ortasında kalır ama sonra gelen cime bağlanmaz; bu derslerde <span class='fa'>آله‌جق</span> diye ayrık gösterilir. Baskılarda <span class='fa'>آله جق</span> gibi boşluklu da görülür.","<b>Kaf mı, gayn mı?</b> <span class='fa'>آله‌جق</span> → <span class='fa'>آله‌جغم</span>، <span class='fa'>آله‌جغز</span>; ama <span class='fa'>آله‌جقسڭ</span> (ünsüzle başlayan ek: kaf kalır).","<b>-malı / -meli</b> iki türlü yazılır; ikisi de doğrudur: <span class='fa'>كچملی</span> = <span class='fa'>كچمه‌لی</span>."],
ornekler=C("""
آله‌جق|alacak|
ویره‌جك|verecek|
باقه‌جغم|bakacağım|
كوره‌جكم|göreceğim|
قاچسه|kaçsa|
اولورسه|olursa|
قوشملی|koşmalı|
كچملی|geçmeli|
دده ایله ننه بزه كله‌جك.|Dede ile Nine bize gelecek.
اوی تمیزله‌ملی.|Evi temizlemeli.""")),
bosluk=bosluk("""
دده ایله ننه بزه ___.|كله‌جك|كله‌جق|كلجك|Dede ile Nine bize gelecek.
بن یورغانلری ___.|حاضرلایه‌جغم|حاضرلایه‌جقم|حاضرلایاجاغم|Ben yorganları hazırlayacağım.
اوی ___.|تمیزله‌ملی|تمیزله‌مه‌لی‌یی|تمیزلملیك|Evi temizlemeli.
قار ___ ده واپور ایشلر.|یاغسه|یاغسا|یاغرسه|Kar yağsa da vapur işler.
هوا كوزل ___، بوغازی كزه‌لم.|اولورسه|اولیرسه|اولورسا|Hava güzel olursa, Boğaz'ı gezelim.
بر هفته سزده ___.|قاله‌جغز|قاله‌جقز|قاله‌جكز|Bir hafta sizde kalacağız.
علی ده اوطه‌یی ___.|سوپوره‌جك|سوپوره‌جق|سوپورجك|Ali de odayı süpürecek.
حاضرلق ___ لازم.|یاپمق|یاپمك|یاپملی|Hazırlık yapmak lâzım."""),
secim=secim("""
آله‌جق|آلاجاق|Gelecek ekinin a'sı he ile, ek ـه‌جق yazılır.|«Alacak» hangisi?
ویره‌جك|ویره‌جق|İnce fiilde gelecek eki kef ile biter.|«Verecek» hangisi?
باقه‌جغم|باقه‌جقم|Ünlüyle başlayan ek gelince kaf gayn olur.|«Bakacağım» hangisi?
كوره‌جكم|كوره‌جغم|İnce fiilde kef kalır.|«Göreceğim» hangisi?
قاچسه|قاچسا|Şart eki ـسه yazılır.|«Kaçsa» hangisi?
اولورسه|اولسه‌ر|Geniş zamandan sonra şart eki gelir.|«Olursa» hangisi?
كچملی|كچملك|Gereklilik eki ـملی'dir.|«Geçmeli» hangisi?
اوقویه‌جق|اوقوه‌جق|Ünlüyle biten fiilde araya ی girer.|«Okuyacak» hangisi?"""),
diyaloglar=[dict(baslik="Hazırlık",durum="Dede ile Nine'nin İstanbul'a geleceği haberi geldi; aile hazırlık yapıyor.",kisiler={"Fatma Hanım":2,"Ali":1,"Ayşe":4,"Ahmed Efendi":3},satirlar=D("""
Fatma Hanım|مسافرلر كله‌جك! هر كس بر ایش یاپملی.|Misafirler gelecek! Her kes bir iş yapmalı.
Ayşe|بن یورغانلری و یاصدیقلری حاضرلایه‌جغم.|Ben yorganları ve yastıkları hazırlayacağım.
Ali|بن ده اوطه‌یی سوپوره‌جكم.|Ben de odayı süpüreceğim.
Fatma Hanım|آفرین. بن حلوا پیشیره‌جكم، شربت یاپه‌جغم.|Aferin. Ben helva pişireceğim, şerbet yapacağım.
Ali|آنا، قار یاغارسه دده یولده قالیر می؟|Ana, kar yağarsa Dede yolda kalır mı?
Ahmed Efendi|بلكه یاغار. یاغسه ده واپور ایشلر.|Belki yağar. Yağsa da vapur işler.
Ayşe|بابا، اسكله‌یه بن ده كله‌جكم!|Baba, iskeleye ben de geleceğim!
Ahmed Efendi|سن آناڭه یاردیم ایت. علی بنمله كله‌جك.|Sen anana yardım et. Ali benimle gelecek.
Ayşe|پكی. فنجانلری تپسییه بن دیزه‌جكم.|Peki. Fincanları tepsiye ben dizeceğim.
Fatma Hanım|سفره‌یه یڭی اورتویی ده سن اورته‌جكسڭ.|Sofraya yeni örtüyü de sen örteceksin.
Ali|یارین اركن قالقملی!|Yarın erken kalkmalı!
Ahmed Efendi|اوت. واپور صباح یتیشه‌جك.|Evet. Vapur sabah yetişecek."""))],
esle=esle("""
مسافرلر كیم؟|دده ایله ننه.
یورغانلری كیم حاضرلایه‌جق؟|آیشه.
اوطه‌یی كیم سوپوره‌جك؟|علی.
آنا نه پیشیره‌جك؟|حلوا.
قار یاغسه نه اولور؟|واپور ینه ایشلر.
واپور نه وقت یتیشه‌جك؟|صباح."""),
okuma=dict(baslik="استقبال، شرط، وجوب",baslikTr="Gelecek, Şart, Gereklilik",paragraflar=P("""
كله‌جك زمان اكی «ـه‌جق» و «ـه‌جك»در: آله‌جق، ویره‌جك. اكڭ باشنده‌كی سس «ه» ایله یازیلیر.|Gelecek zaman eki «-acak» ve «-ecek»tir: alacak, verecek. Ekin başındaki ses «e» ile yazılır.
شرط اكی «ـسه»در: قاچسه، كچسه. كنیش زمانله «اولورسه»، «یاغارسه» اولور.|Şart eki «-se»dir: kaçsa, geçse. Geniş zamanla «olursa», «yağarsa» olur.
وجوب اكی «ـملی»در: قوشملی، كچملی. بو اك آرقه‌سندن كلن اكلرله بیتیشمز.|Vücub eki «-meli»dir: koşmalı, geçmeli. Bu ek arkasından gelen eklerle bitişmez."""),
sorular=Q("""
كله‌جك زمان اكی نه‌در؟|Gelecek zaman eki nedir?|«ـه‌جق» و «ـه‌جك»|«ـسه»|«ـملی»
اكڭ باشنده‌كی سس نه ایله یازیلیر؟|Ekin başındaki ses ne ile yazılır?|«ه» ایله|«ا» ایله|«ی» ایله
شرط اكی نه‌در؟|Şart eki nedir?|«ـسه»|«ـدی»|«ـمش»
«اولورسه» ده هانكی ایكی اك وار؟|«Olursa»da hangi iki ek var?|كنیش زمان و شرط|ماضی و شرط|كله‌جك و وجوب
«ـملی» نه بیلدیریر؟|«-meli» ne bildirir?|وجوب|شرط|ماضی""")),
kur=kur("""
Dede ile Nine bize gelecek.|دده ایله ننه بزه كله‌جك.|كلدی بزدن
Evi temizlemeli.|اوی تمیزله‌ملی.|تمیزله‌دی اوده
Kar yağsa da vapur işler.|قار یاغسه ده واپور ایشلر.|یاغمش ایشله‌مز
Ben yorganları hazırlayacağım.|بن یورغانلری حاضرلایه‌جغم.|حاضرلادم یاصدیقلری"""),
kelimeler=kelime("""
مسافر|misafir|misafir|isim|Arapça|بر اوه زیارته كلن كیمسه|bir eve ziyarete gelen kimse|مسافرلر كله‌جك!|Misafirler gelecek!||مسافر مسافرلر مسافرلرڭ
ضیافت|ziyafet|ziyafet|isim|Arapça|مسافرلره ویریلن یمك|misafirlere verilen yemek|آقشام ضیافت باشلادی.|Akşam ziyafet başladı.||ضیافت
حاضرلق|hazırlık|hazırlık|isim|Arapça|بر ایشه اولدن حاضر اولمق|bir işe evvelden hazır olmak|حاضرلق یاپمق لازم.|Hazırlık yapmak lâzım.||حاضرلق
حلوا|helva|helva|isim|Arapça|شكر و اونله یاپیلان طاتلی|şeker ve unla yapılan tatlı|آنا حلوا پیشیردی.|Ana helva pişirdi.||حلوا
شربت|şerbet|şerbet|isim|Arapça|شكرلی و صوغوق ایچكی|şekerli ve soğuk içki|آنا شربت یاپدی.|Ana şerbet yaptı.||شربت
قهوه|kahve|kahve|isim|Arapça|فنجانله ایچیلن قره ایچكی|fincanla içilen kara içki|هپسی قهوه ایچدیلر.|Hepsi kahve içtiler.||قهوه
فنجان|fincan|fincan|isim|Arapça|قهوه ایچیلن كوچك قاب|kahve içilen küçük kap|آیشه فنجانلری دیزدی.|Ayşe fincanları dizdi.||فنجان فنجانلری
تپسی|tepsi|tepsi|isim|Türkçe|اوستنده فنجان طاشینان یاصی قاب|üstünde fincan taşınan yassı kap|فنجانلری تپسییه دیزدی.|Fincanları tepsiye dizdi.||تپسی تپسییه
اورتو|örtü|örtü|isim|Türkçe|سفره‌نڭ اوستنه اورتیلن بز|sofranın üstüne örtülen bez|سفره‌یه یڭی بر اورتو اورتدی.|Sofraya yeni bir örtü örttü.||اورتو
لازم|lâzım|gerekli|sıfat|Arapça|اولمسی كركن|olması gereken|حاضرلق یاپمق لازم.|Hazırlık yapmak lâzım.||لازم
زیارت|ziyaret|ziyaret|isim|Arapça|بر كیمسه‌یی كورمكه كیتمك|bir kimseyi görmeğe gitmek|سزی زیارته كله‌جكز.|Sizi ziyarete geleceğiz.||زیارت زیارته
بلكه|belki|belki|zarf|Farsça|اولسه ده اولماسه ده|olsa da olmasa da|بلكه قار یاغار.|Belki kar yağar.||بلكه
یارین|yarın|yarın|isim|Türkçe|بو كوندن صوكره‌كی كون|bu günden sonraki gün|یارین بوغازی كزه‌لم.|Yarın Boğaz'ı gezelim.||یارین
هفته|hafta|hafta|isim|Farsça|یدی كون|yedi gün|بر هفته سزده قاله‌جغز.|Bir hafta sizde kalacağız.||هفته
قارشیلامق|karşılamak|karşılamak|fiil|Türkçe|كلن كیمسه‌یی اوكنه چیقوب آلمق|gelen kimseyi önüne çıkıp almak|دده ایله ننه‌یی قارشیلادیلر.|Dede ile Nine'yi karşıladılar.||قارشیلامق قارشیلادیلر
اوغورلامق|uğurlamak|uğurlamak|fiil|Türkçe|كیدن كیمسه‌یی یوله چیقارمق|giden kimseyi yola çıkarmak|اوغورلامق هنوز اوزاقده ایدی.|Uğurlamak henüz uzakta idi.||اوغورلامق
حاضرلامق|hazırlamak|hazırlamak|fiil|Arapça|بر شیئی حاضر ایتمك|bir şeyi hazır etmek|بن یورغانلری حاضرلایه‌جغم.|Ben yorganları hazırlayacağım.||حاضرلامق حاضرلایه‌جغم
قورمق|kurmak|kurmak|fiil|Türkçe|سفره‌یی، چادری یرینه قویمق|sofrayı, çadırı yerine koymak|آقشام سفره‌یی قوردیلر.|Akşam sofrayı kurdular.||قورمق قوردیلر
یتیشمك|yetişmek|yetişmek|fiil|Türkçe|وقتنده كلوب وارمق|vaktinde gelip varmak|واپور وقتنده یتیشدی.|Vapur vaktinde yetişti.||یتیشمك یتیشدی
اویومق|uyumak|uyumak|fiil|Türkçe|كوزلری قاپایوب دیڭلنمك|gözleri kapayıp dinlenmek|علی سوینجله اویودی.|Ali sevinçle uyudu.||اویومق اویودی"""),
hikaye=dict(baslik="مسافرلر كله‌جك",baslikTr="Misafirler Gelecek",paragraflar=P("""
بر آقشام كویدن ینه بر مكتوب كلدی. دده یازمشدی: «كله‌جك هفته ننه‌ڭزله سزی زیارته كله‌جكز. بر هفته سزده قاله‌جغز.»|Bir akşam köyden yine bir mektup geldi. Dede yazmıştı: «Gelecek hafta ninenizle sizi ziyarete geleceğiz. Bir hafta sizde kalacağız.»
آنا: «مسافرلر كله‌جك! اوی تمیزله‌ملی، حاضرلق یاپمق لازم» دیدی.|Ana: «Misafirler gelecek! Evi temizlemeli, hazırlık yapmak lâzım» dedi.
آیشه: «بن یورغانلری حاضرلایه‌جغم. علی ده اوطه‌یی سوپوره‌جك» دیدی.|Ayşe: «Ben yorganları hazırlayacağım. Ali de odayı süpürecek» dedi.
علی صوردی: «اكر قار یاغارسه، دده ایله ننه یولده قالیرلر می؟» بابا: «بلكه یاغار. یاغسه ده واپور ایشلر، مراق ایتمه» دیدی.|Ali sordu: «Eğer kar yağarsa, Dede ile Nine yolda kalırlar mı?» Baba: «Belki yağar. Yağsa da vapur işler, merak etme» dedi.
مسافرلرڭ كلدیكی كون آنا حلوا پیشیردی، شربت یاپدی. آیشه تپسییه فنجانلری دیزدی؛ سفره‌یه یڭی بر اورتو اورتدی.|Misafirlerin geldiği gün Ana helva pişirdi, şerbet yaptı. Ayşe tepsiye fincanları dizdi; sofraya yeni bir örtü örttü.
علی ایله بابا اسكله‌یه كیتدیلر. واپور وقتنده یتیشدی. دده ایله ننه‌یی قارشیلادیلر و اوه كتیردیلر.|Ali ile Baba iskeleye gittiler. Vapur vaktinde yetişti. Dede ile Nine'yi karşıladılar ve eve getirdiler.
آقشام سفره‌یی قوردیلر، ضیافت باشلادی. هپسی قهوه ایچدیلر، حلوا ییدیلر. دده: «هوا كوزل اولورسه، یارین بوغازی كزه‌لم» دیدی. علی سوینجله اویودی؛ اوغورلامق ایسه هنوز اوزاقده ایدی.|Akşam sofrayı kurdular, ziyafet başladı. Hepsi kahve içtiler, helva yediler. Dede: «Hava güzel olursa, yarın Boğaz'ı gezelim» dedi. Ali sevinçle uyudu; uğurlamak ise henüz uzakta idi."""),
sorular=Q("""
دده مكتوبده نه یازمشدی؟|Dede mektupta ne yazmıştı?|سزی زیارته كله‌جكز|كویه كلڭ|خسته‌یم
آنایه كوره نه لازم؟|Ana'ya göre ne lâzım?|حاضرلق یاپمق|كویه كیتمك|اویومق
یورغانلری كیم حاضرلایه‌جق؟|Yorganları kim hazırlayacak?|آیشه|علی|بابا
قار یاغسه نه اولور؟|Kar yağsa ne olur?|واپور ینه ایشلر|واپور ایشله‌مز|دده كلمز
آیشه تپسییه نه دیزدی؟|Ayşe tepsiye ne dizdi?|فنجانلری|كتابلری|اكمكلری
مسافرلری كیملر قارشیلادی؟|Misafirleri kimler karşıladı?|علی ایله بابا|آیشه ایله آنا|قومشولر
دده یارین ایچون نه دیدی؟|Dede yarın için ne dedi?|بوغازی كزه‌لم|كویه دونه‌لم|اویویالم"""),
ozet=dict(tr="Dede ile Nine'nin geleceği haberi geldi; aile hazırlık yaptı, Ali ile Baba onları iskelede karşıladılar ve akşam ziyafet verildi.",parca="دده ایله ننه كلدی و آقشام ضیافت باشلادی.".split(),sahte=["كیتدی","صباح"])))
yaz(U)
