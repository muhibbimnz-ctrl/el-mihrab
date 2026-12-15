# Ünite 49 (Bölüm VI, 3) — Bitişme ve Kırma. Kaynak: Mehmet Kanar, «Paleografyada Rik'a Yazılı Metinlerin Öğretimi Üzerine
# Düşünceler», A Journal of Iranology Studies 16 (2022) (dergipark.org.tr/en/download/article-file/2201170): soldan bitişmeyen harfler
# zaman kazanmak için bağlanır: elif-lam (ایله), elif-dal (حالده), vav-be (اوچوب), zel-kef (مذكوره‌دن); kalem kaldırılmadan yazılan
# kelimeler (بو كون، اولوب); şın elifin üstünde (باشه); cimden sonra re düz çizgi (اجرا); re aşağı eğik çizgi (ایده‌رك); ortadaki mim
# zor seçilir (اهمیتی); kef elif gibi başlar (امكانی); ezber kalıplar (ده، فندی). «Kırma / Bâbıâli kırması» adı 47. ünitedeki gibi.
# -madan yazılışı tanıkla: اویانمادن (kaynak/tanik.json). Yazı tipi bu bağlamaları göstermez; notta söylendi. Sağır kef düz ك.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-49",hat="rika",
giris=dict(baslik="Bitişik Harfler",cumleler=C("""
رقعه‌ده بعضاً آیری حرفلر ده بیتیشیر.|Rik'ada bazen ayrı harfler de bitişir.
«ایله» كلمه‌سنده الف لامه باغلانیر.|«İle» kelimesinde elif lama bağlanır.
«بوكون» قلم قالدیریلمادن یازیلیر.|«Bugün» kalem kaldırılmadan yazılır.
بو یازییه قیرمه دینیر.|Bu yazıya kırma denir.
قالبلری تجربه ایله اوكرنیرز.|Kalıpları tecrübe ile öğreniriz.""")),
gramer=dict(baslik="Bitişme ve Kırma",
aciklama="<p>Rik'a yazan kâtip <b>kalemini az kaldırır</b>. Bu yüzden el yazısında nesihte hiç bitişmeyen harfler bile birbirine bağlanır; harfler komşusuna göre şekil değiştirir. Böyle hızlı, bitişik yazıya <b>kırma</b> denir.</p><p><b>1. Bitişmeyen harfler bağlanır:</b> elif-lam <span class='fa'>ایله</span> «ile», elif-dal <span class='fa'>حالده</span> «halde», vav-be <span class='fa'>اوچوب</span> «uçup», zel-kef <span class='fa'>مذكوره‌دن</span> «mezkûreden».</p><p><b>2. Kalem kalkmaz:</b> Bazı kelimeler tek çekişte yazılır: <span class='fa'>بوكون</span> «bugün», <span class='fa'>اولوب</span> «olup».</p><p><b>3. Komşuya göre değişen harfler:</b> Cimden sonra re neredeyse düz bir çizgidir: <span class='fa'>اجرا</span> «icrâ». Re bazen aşağı inen kısa bir çizgi olur: <span class='fa'>ایده‌رك</span> «ederek».</p><p><b>4. Üst üste:</b> Şın elifin üstüne çıkar: <span class='fa'>باشه</span> «başa».</p><p><b>5. Gizlenen harfler:</b> İki yandan bitişen mim zor seçilir: <span class='fa'>اهمیتی</span> «ehemmiyeti». Kef elif gibi başlar, kuyruğu sonradan çekilir: <span class='fa'>امكانی</span> «imkânı».</p><p><b>6. Ezber kalıplar:</b> <span class='fa'>ده</span>، <span class='fa'>افندی</span>، <span class='fa'>بوكون</span>، <span class='fa'>ایله</span> gibi sık geçen kelimeleri resim gibi tanı; metnin yarısı onlardır.</p>",
tablolar=[dict(baslik="Bitişmeyen harfler bağlanınca",satirlar=[["Bağlanan","Nesih","Rik'a","Okunuşu"],["elif + lam","ن:ایله","ایله","ile"],["elif + dal","ن:حالده","حالده","halde"],["vav + be","ن:اوچوب","اوچوب","uçup"],["zel + kef","ن:مذكوره‌دن","مذكوره‌دن","mezkûreden"],["kalem kalkmaz","ن:بوكون","بوكون","bugün"],["kalem kalkmaz","ن:اولوب","اولوب","olup"]]),
 dict(baslik="Komşuya göre değişen harfler",satirlar=[["Durum","Nesih","Rik'a","Okunuşu"],["cimden sonra re","ن:اجرا","اجرا","icrâ"],["aşağı inen re","ن:ایده‌رك","ایده‌رك","ederek"],["şın elifin üstünde","ن:باشه","باشه","başa"],["ortada mim","ن:اهمیتی","اهمیتی","ehemmiyeti"],["elif gibi başlayan kef","ن:امكانی","امكانی","imkânı"]])],
kartBaslik="Kalıplar (dokun, dinle)",
kartlar=[["ایله","elif-lam bağlı","ile"],["حالده","elif-dal bağlı","halde"],["بوكون","kalem kalkmaz","bugün"],["اولوب","kalem kalkmaz","olup"],["باشه","şın elifin üstünde","başa"],["افندی","ezber kalıp","efendi"]],
notlar=["<b>Yazı tipi bunu yapamaz:</b> Ekrandaki rik'a bir yazı tipidir; elifi lama, vavı bee bağlayamaz. Tablodaki şekiller harflerin <i>yerini</i> gösterir; gerçek kırmada bu harfler tek çizgi gibi akar. 50. ünitede mektup okurken bunu aklında tut.","<b>Önce kalıplar:</b> Bir belgeye başlarken önce <span class='fa'>ایله</span>، <span class='fa'>ده</span>، <span class='fa'>افندی</span>، <span class='fa'>اولوب</span> gibi kalıpları bul; geri kalan kelimeler arada kalır, daha kolay çözülür.","<b>Kırma adı:</b> Bâbıâli kâtiplerinin bu hızlı eline <i>Bâbıâli kırması</i> da denir (47. ünite)."],
ornekler=C("""
ایله|ile|
حالده|halde|
اوچوب|uçup|
بوكون|bugün|
اولوب|olup|
اجرا|icrâ|
باشه|başa|
افندی|efendi|
رقعه‌ده بعضاً آیری حرفلر ده بیتیشیر.|Rik'ada bazen ayrı harfler de bitişir.
بو یازییه قیرمه دینیر.|Bu yazıya kırma denir.""")),
bosluk=bosluk("""
رقعه‌ده بعضاً ___ حرفلر ده بیتیشیر.|آیری|آیرو|عیری|Rik'ada bazen ayrı harfler de bitişir.
«ایله» كلمه‌سنده الف لامه ___.|باغلانیر|باغلانر|بغلانیر|«İle» kelimesinde elif lama bağlanır.
بو یازییه ___ دینیر.|قیرمه|قرمه|قیرما|Bu yazıya kırma denir.
___ تجربه ایله اوكرنیرز.|قالبلری|قالبلاری|قلبلری|Kalıpları tecrübe ile öğreniriz.
مهارت ___ ایله كلیر.|تجربه|تجربا|تجریبه|Mahâret tecrübe ile gelir.
«___» قلم قالدیریلمادن یازیلیر.|بوكون|بوكوین|بوغون|«Bugün» kalem kaldırılmadan yazılır.
بو ایشك ___ تجربه‌در.|اصولی|اوصولی|اصوللی|Bu işin usulü tecrübedir.
بوكا ___ دینیر.|اختصار|اختسار|احتصار|Buna ihtisar denir."""),
secim=secim("""
باغلانیر|آیری قالیر|Rik'ada elif ile lam (ایله) birbirine bağlanır.|Rik'ada «ایله»de elif ile lam ne olur?
قیرمه|نسخ|Harfleri bitiştirip hızla yazılan rik'aya kırma denir.|Bitişik ve hızlı yazılan rik'aya ne denir?
دوز بر چیزكی|اوزون بر قویروق|Cimden sonra re düzleşir (اجرا).|Rik'ada cimden sonra gelen re nasıl olur?
الفك اوستنه|سطرك آلتنه|«باشه»de şın elifin üstüne çıkar.|«باشه»de şın nereye çıkar?
بر قالب|ایكی آیری كلمه|Rik'ada «bugün» kalem kalkmadan tek kalıp gibi yazılır.|Rik'ada «bugün» nasıl görünür?
تجربه|ازبر ایتمه‌مك|Kalıpları tanımak tecrübe ile gelir.|Kırmayı okumanın usulü nedir?
سرعت|زینت|Kâtipler kalemi az kaldırarak hız kazanırdı.|Kâtipler kalemi niçin az kaldırırdı?
اوچوب|او چوب|Vav ile be bile bağlanabilir: «uçup».|«Uçup» rik'ada nasıl görülebilir?"""),
diyaloglar=[dict(baslik="Kırma",durum="Ali, büyük dedesinin eski bir tezkiresini Kemal Bey'e getirdi; Ahmed Efendi de yanlarında.",kisiler={"Ali":1,"Kemal Bey":5,"Ahmed Efendi":3},satirlar=D("""
Ali|كمال بك، بو مكتوبده حرفلر هپ بیتیشیك!|Kemal Bey, bu mektupta harfler hep bitişik!
Kemal Bey|اوت، بوكا قیرمه دینیر. كاتبلر قلمی قالدیرمادن یازاردی.|Evet, buna kırma denir. Kâtipler kalemi kaldırmadan yazardı.
Ali|الف هیچ بیتیشمز دیمشدیكز!|Elif hiç bitişmez demiştiniz!
Kemal Bey|نسخده بیتیشمز. رقعه‌ده عادت بویله: «ایله»ده الف لامه باغلانیر.|Nesihte bitişmez. Rik'ada âdet böyle: «İle»de elif lama bağlanır.
Ali|بو كلمه نه؟ «بوكون» می؟|Bu kelime ne? «Bugün» mü?
Kemal Bey|اوت. «بو» ایله «كون» بر قالب اولمش.|Evet. «Bu» ile «gün» bir kalıp olmuş.
Ahmed Efendi|بویوك دده‌م ده هپ بویله یازاردی.|Büyük dedem de hep böyle yazardı.
Ali|بو شین الفك اوستنده می؟|Bu şın elifin üstünde mi?
Kemal Bey|اوت، «باشه» بویله یازیلیر. مثال چوق.|Evet, «başa» böyle yazılır. Misal çok.
Ali|بونلری اوقومق ایچون مهارت لازم.|Bunları okumak için mahâret lâzım.
Kemal Bey|مهارت تجربه ایله كلیر. هر كون بر صحیفه اوقو.|Mahâret tecrübe ile gelir. Her gün bir sahife oku.
Ahmed Efendi|كوردك می علی؟ كمال بكك سوزینی طوت!|Gördün mü Ali? Kemal Bey'in sözünü tut!"""))],
esle=esle("""
بیتیشیك و سرعتلی یازییه نه دینیر؟|قیرمه.
«ایله»ده الف نه‌یه باغلانیر؟|لامه.
«بوكون» ناصل یازیلیر؟|قلم قالدیریلمادن.
«باشه»ده شین نره‌ده؟|الفك اوستنده.
مهارت نه ایله كلیر؟|تجربه ایله.
كیم هپ بویله یازاردی؟|بویوك دده."""),
okuma=dict(baslik="قیرمه",baslikTr="Kırma",paragraflar=P("""
رقعه‌ده یازان كیمسه سرعتله یازار، قلمنی آز قالدیریر. بونك ایچون آیری حرفلر ده بربرینه باغلانیر: ایله، حالده، اوچوب.|Rik'ada yazan kimse süratle yazar, kalemini az kaldırır. Bunun için ayrı harfler de birbirine bağlanır: ile, halde, uçup.
بعض حرفلرك شكلی یاننده‌كی حرفه كوره دكیشیر. جیمدن صوكره را دوز بر چیزكی اولور: اجرا. شین بعضاً الفك اوستنه چیقار: باشه.|Bazı harflerin şekli yanındaki harfe göre değişir. Cimden sonra re düz bir çizgi olur: icrâ. Şın bazen elifin üstüne çıkar: başa.
«بوكون»، «اولوب»، «افندی» كبی قالبلر چوق كچر. بونلری اول ازبرله‌مك، اوقومغی قولایلاشدیریر.|«Bugün», «olup», «efendi» gibi kalıplar çok geçer. Bunları evvel ezberlemek, okumayı kolaylaştırır."""),
sorular=Q("""
رقعه یازان كیمسه قلمنی ناصل قالدیریر؟|Rik'a yazan kimse kalemini nasıl kaldırır?|آز|چوق|هر حرفده
«ایله»ده هانكی حرفلر باغلانیر؟|«İle»de hangi harfler bağlanır?|الف ایله لام|لام ایله ها|یا ایله لام
جیمدن صوكره را ناصل اولور؟|Cimden sonra re nasıl olur?|دوز بر چیزكی|یووارلاق|اوزون و اكری
«باشه»ده شین نره‌یه چیقار؟|«Başa»da şın nereye çıkar?|الفك اوستنه|بانك آلتنه|سطرك صوكنه
قالبلری اول ازبرله‌مك نه یاپار؟|Kalıpları evvel ezberlemek ne yapar?|اوقومغی قولایلاشدیریر|یازییی بوزار|هیچ ایشه یارامز""")),
kur=kur("""
Rik'ada bazen ayrı harfler de bitişir.|رقعه‌ده بعضاً آیری حرفلر ده بیتیشیر.|دائماً آیریلیر
«Bugün» kalem kaldırılmadan yazılır.|«بوكون» قلم قالدیریلمادن یازیلیر.|اوقونور قالدیریلیر
Bu yazıya kırma denir.|بو یازییه قیرمه دینیر.|نسخ دیرز
Kalıpları tecrübe ile öğreniriz.|قالبلری تجربه ایله اوكرنیرز.|مهارت اونوتورز"""),
kelimeler=kelime("""
قیرمه|kırma|kırma|isim|Türkçe|حرفلری بیتیشدیروب سرعتله یازیلان یازی|harfleri bitiştirip süratle yazılan yazı|بوكا قیرمه دینیر.|Buna kırma denir.||قیرمه
قالب|kalıp|kalıp|isim|Arapça|هپ عینی شكلده یازیلان كلمه|hep aynı şekilde yazılan kelime|قالبلری ازبرله.|Kalıpları ezberle.||قالب قالبلری قالبلر
مثال|misal|örnek|isim|Arapça|بر قاعده‌یی كوسترن نمونه|bir kaideyi gösteren numune|هر كون بر مثال اوقو.|Her gün bir misal oku.||مثال
عادت|âdet|âdet|isim|Arapça|هپ بویله یاپیلان ایش|hep böyle yapılan iş|رقعه‌ده باغلامق عادتدر.|Rik'ada bağlamak âdettir.||عادت عادتدر
تجربه|tecrübe|tecrübe|isim|Arapça|یاپه یاپه اوكرنیلن بیلكی|yapa yapa öğrenilen bilgi|بو ایشك اصولی تجربه‌در.|Bu işin usulü tecrübedir.||تجربه تجربه‌در
مهارت|mahâret|ustalık|isim|Arapça|بر ایشی ایو یاپه‌بیلمك|bir işi iyi yapabilmek|مهارت یاواش یاواش كلیر.|Mahâret yavaş yavaş gelir.||مهارت
دفعه|defa|kere|isim|Arapça|كره|kere|بر دفعه‌ده اوكرنیلمز.|Bir defada öğrenilmez.||دفعه دفعه‌ده
پارمق|parmak|parmak|isim|Türkçe|الك اوجنده‌كی بش پارچه‌دن بری|elin ucundaki beş parçadan biri|پارمغیله سطری كوستردی.|Parmağıyla satırı gösterdi.||پارمق پارمغیله
اوج|uç|uç|isim|Türkçe|بر شیئك صوكی|bir şeyin sonu|را دوز بر اوج اولمش.|Re düz bir uç olmuş.||اوج
بیتیشیك|bitişik|bitişik|sıfat|Türkçe|بربرینه یاپیشمش|birbirine yapışmış|حرفلر هپ بیتیشیك.|Harfler hep bitişik.||بیتیشیك
آیری|ayrı|ayrı|sıfat|Türkçe|بیتیشیك اولمایان|bitişik olmayan|نسخده بو حرفلر آیری یازیلیر.|Nesihte bu harfler ayrı yazılır.||آیری
قاریشیق|karışık|karışık|sıfat|Türkçe|دوزنسز، آكلاشیلمز|düzensiz, anlaşılmaz|بو یازی چوق قاریشیق!|Bu yazı çok karışık!||قاریشیق
اوقونقلی|okunaklı|okunaklı|sıfat|Türkçe|قولای اوقونان|kolay okunan|هیچ اوقونقلی دكل.|Hiç okunaklı değil.||اوقونقلی
یوقاری|yukarı|yukarı|isim|Türkçe|اوست طرف|üst taraf|شین یوقاری چیقمش.|Şın yukarı çıkmış.||یوقاری
آشاغی|aşağı|aşağı|isim|Türkçe|آلت طرف|alt taraf|را آشاغی اینممش.|Re aşağı inmemiş.||آشاغی
اختصار|ihtisar|kısaltma|isim|Arapça|بر سوزی قیصالتمق|bir sözü kısaltmak|بوكا اختصار دینیر.|Buna ihtisar denir.||اختصار
اصول|usul|yol, yöntem|isim|Arapça|بر ایشی یاپمه یولی|bir işi yapma yolu|بو ایشك اصولی تجربه‌در.|Bu işin usulü tecrübedir.||اصول اصولی
باغلامق|bağlamak|bağlamak|fiil|Türkçe|ایكی شیئی بربرینه طوتدیرمق|iki şeyi birbirine tutturmak|حرفلری باغلادی.|Harfleri bağladı.||باغلامق باغلادی باغلانمش
قالدیرمق|kaldırmak|kaldırmak|fiil|Türkçe|یوقاری آلمق|yukarı almak|قلمنی هیچ قالدیرمدی.|Kalemini hiç kaldırmadı.||قالدیرمق قالدیرمدی قالدیریردی
اوزاتمق|uzatmak|uzatmak|fiil|Türkçe|اوزون یاپمق|uzun yapmak|حرفلری اوزاتدی.|Harfleri uzattı.||اوزاتمق اوزاتدی"""),
hikaye=dict(baslik="قیرمه",baslikTr="Kırma",paragraflar=P("""
بر هفته صوكره علی ینه كمال بكك اوینه كیتدی. النده بویوك دده‌سنك اسكی بر تذكره‌سی واردی.|Bir hafta sonra Ali yine Kemal Bey'in evine gitti. Elinde büyük dedesinin eski bir tezkiresi vardı.
«بو یازی چوق قاریشیق! حرفلر هپ بیتیشیك، هیچ اوقونقلی دكل» دیدی. كمال بك كولدی: «بوكا قیرمه دینیر. كاتبلر سرعت ایچون قلمی آز قالدیریردی.»|«Bu yazı çok karışık! Harfler hep bitişik, hiç okunaklı değil» dedi. Kemal Bey güldü: «Buna kırma denir. Kâtipler sürat için kalemi az kaldırırdı.»
پارمغیله ایلك سطری كوستردی: «باق، بوراده الف لامه باغلانمش: «ایله». بو ده «حالده». نسخده بو حرفلر آیری یازیلیر؛ رقعه‌ده باغلامق عادتدر.»|Parmağıyla ilk satırı gösterdi: «Bak, burada elif lama bağlanmış: «ile». Bu da «halde». Nesihte bu harfler ayrı yazılır; rik'ada bağlamak âdettir.»
«شو كلمه‌ده شین یوقاری چیقمش، الفك اوستنه اوطورمش: «باشه». جیمدن صوكره كلن را ایسه آشاغی اینممش، دوز بر اوج اولمش: «اجرا».»|«Şu kelimede şın yukarı çıkmış, elifin üstüne oturmuş: «başa». Cimden sonra gelen re ise aşağı inmemiş, düz bir uç olmuş: «icrâ».»
علی صوردی: «بونلری بر دفعه‌ده ناصل اوكرنه‌جكم؟» كمال بك: «بر دفعه‌ده اوكرنیلمز. بو ایشك اصولی تجربه‌در. هر كون بر مثال اوقو» دیدی.|Ali sordu: «Bunları bir defada nasıl öğreneceğim?» Kemal Bey: «Bir defada öğrenilmez. Bu işin usulü tecrübedir. Her gün bir misal oku» dedi.
«اسكی كاتبلر بعض كلمه‌لری قیصالتیرلردی، بوكا اختصار دینیر. «افندی»، «بوكون»، «اولوب» كبی قالبلری ازبرله؛ كوزك اونلره آلیشیر.»|«Eski kâtipler bazı kelimeleri kısaltırlardı, buna ihtisar denir. «Efendi», «bugün», «olup» gibi kalıpları ezberle; gözün onlara alışır.»
علی اوینه دونونجه قلمنی آلدی و كندی آدینی قیرمه ایله یازمغه چالیشدی. حرفلری اوزاتدی، باغلادی، قلمنی هیچ قالدیرمدی. «مهارت یاواش یاواش كلیر» دیه كولومسه‌دی.|Ali evine dönünce kalemini aldı ve kendi adını kırma ile yazmağa çalıştı. Harfleri uzattı, bağladı, kalemini hiç kaldırmadı. «Mahâret yavaş yavaş gelir» diye gülümsedi."""),
sorular=Q("""
علی كمال بكه نه كوتوردی؟|Ali Kemal Bey'e ne götürdü?|اسكی بر تذكره|بر كتاب|بر قلم
علییه كوره یازی ناصل ایدی؟|Ali'ye göre yazı nasıl idi?|قاریشیق|اوقونقلی|ایری
كاتبلر قلمی نیچون آز قالدیریردی؟|Kâtipler kalemi niçin az kaldırırdı?|سرعت ایچون|زینت ایچون|مركب آز اولدیغی ایچون
«ایله»ده الف نه‌یه باغلانمش؟|«İle»de elif neye bağlanmış?|لامه|داله|میمه
«باشه»ده شین نره‌یه اوطورمش؟|«Başa»da şın nereye oturmuş?|الفك اوستنه|بانك آلتنه|سطرك صوكنه
بو ایشك اصولی نه‌در؟|Bu işin usulü nedir?|تجربه|سرعت|هیچ اوقومامق
علی اوده نه یاپدی؟|Ali evde ne yaptı?|آدینی قیرمه ایله یازدی|مكتوب اوقودی|اویودی"""),
ozet=dict(tr="Kemal Bey Ali'ye kırmayı gösterdi: ayrı harfler bağlanır, bazı harfler şekil değiştirir; Ali evde adını kırma ile yazdı.",parca="علی آدینی قیرمه ایله یازمغه چالیشدی.".split(),sahte=["نسخ","اوقودی"])))
yaz(U)
