# Ünite 50 (Bölüm VI, 4) — Rik'a ile Mektup Okuma. Kaynaklar: mektubun bölümleri — elkâb, ibtidâ, tahallüs, talep, intihâ, dua,
# imza (Derdiyok 1999); besmele, elkâb, ibtidâ, tahallüs, talep, intihâ, duâ, tarih, imza, hâşiye (Çakır 2005), ikisi de
# dergipark.org.tr/tr/download/article-file/3711639'da; her mektupta hepsi bulunmaz. Elkâb: «Osmanlı belgelerinde muhatabın sıfatlarının
# sayıldığı hitap cümlesi» (TDV İslâm Ansiklopedisi, Kütükoğlu, «Elkâb»). Hitap örneği «Saâdetlü … peder-i vâlâ-şânum efendim …
# hazretleri» (dergipark article-file/202439), «Efendim Hazretleri» (article-file/28712). Mektup metni özgündür; yazımlar tanıkla:
# افندم، حضرتلری، عرض، حرمت، والده، پدر، القاب، خطاب. سعادتلو tanıksız (kontrol edilecek). Sağır kef düz ك.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-50",hat="rika",
giris=dict(baslik="Büyük Dedenin Mektubu",cumleler=C("""
علی صاندیقده بر مكتوب داها بولدی.|Ali sandıkta bir mektup daha buldu.
مكتوبك باشنده بر خطاب وار.|Mektubun başında bir hitap var.
خطابه القاب دینیر.|Hitaba elkâb denir.
صوكنده تاریخ و امضا اولور.|Sonunda tarih ve imza olur.
علی ده دده‌سنه بر مكتوب یازدی.|Ali de dedesine bir mektup yazdı.""")),
gramer=dict(baslik="Rik'a ile Mektup Okuma",
aciklama="<p>Osmanlı mektubu belli bir sırayla yazılır. Sırayı bilen, rik'ada takıldığı kelimeyi yerinden tahmin eder.</p><p><b>Mektubun bölümleri:</b> <b>elkâb</b> (hitap cümlesi; muhatabın sıfatları sayılır), <b>ibtidâ</b> (giriş: selam, hürmet), <b>talep</b> (asıl söz), <b>intihâ</b> (bitiş), <b>dua</b>, <b>tarih</b> ve <b>imza</b>. Her mektupta hepsi bulunmaz; kısa aile mektuplarında çoğu zaman hitap, selam, asıl söz, dua ve imza vardır.</p><p><b>Elkâb örnekleri:</b> <span class='fa'>سعادتلو پدرم افندم حضرتلری</span> «saadetlü pederim efendim hazretleri», kısaca <span class='fa'>افندم حضرتلری</span> «efendim hazretleri».</p><p><b>Selam ve hürmet:</b> <span class='fa'>مبارك اللریكزدن اوپر، عرض حرمت ایدرم</span> «mübarek ellerinizden öper, arz-ı hürmet ederim».</p><p><b>Dua ve imza:</b> <span class='fa'>سزی هپ صحتده و سلامتده كورمك دیلرم</span>; imzada yakınlık söylenir: <span class='fa'>اوغلكز</span> «oğlunuz», <span class='fa'>مخلص طورونكز</span> «muhlis torununuz».</p><p><b>Okuma yolu:</b> 1) En alttaki <b>imzayı ve tarihi</b> bul: mektup kimden, ne zaman? 2) En üstteki <b>hitabı</b> oku: kime? 3) <b>Kalıpları</b> işaretle (<span class='fa'>ایدرم</span>، <span class='fa'>افندم</span>، <span class='fa'>ایله</span>، <span class='fa'>اولوب</span>). 4) Arada kalan asıl sözü çöz.</p>",
tablolar=[dict(baslik="Mektubun bölümleri",satirlar=[["Bölüm","Ne yazılır","Örnek"],["elkâb","hitap","سعادتلو پدرم افندم حضرتلری"],["ibtidâ","selam, hürmet","عرض حرمت ایدرم"],["talep","asıl söz","سزی چوق اوزلدم"],["dua","iyi dilek","صحتده و سلامتده"],["tarih","gün, ay, yıl","تاریخ"],["imza","ad, yakınlık","اوغلكز محمد"]]),
 dict(baslik="Mektup kalıpları",satirlar=[["Kalıp","Nesih","Rik'a","Okunuşu"],["hitap","ن:افندم","افندم","efendim"],["hitap","ن:حضرتلری","حضرتلری","hazretleri"],["hürmet","ن:عرض حرمت","عرض حرمت","arz-ı hürmet"],["selam","ن:اللریكزدن اوپرم","اللریكزدن اوپرم","ellerinizden öperim"],["imza","ن:مخلص","مخلص","muhlis"]])],
kartBaslik="Mektup sözleri (dokun, dinle)",
kartlar=[["القاب","hitap cümlesi","elkâb"],["افندم","hitap","efendim"],["حضرتلری","hitap","hazretleri"],["عرض حرمت","selam","arz-ı hürmet"],["دعا","bitiş","dua"],["امضا","en altta","imza"]],
notlar=["<b>Önce alt, sonra üst:</b> İmza ve tarih kimin yazdığını ve ne zaman yazdığını söyler; hitap kime yazıldığını. Bunları bilince arada kalan sözü çözmek kolaylaşır.","<b>Kalem:</b> Mektupta geçen <span class='fa'>قلمده چالیشیورم</span> «kalemde çalışıyorum» sözündeki <i>kalem</i>, devlet dairesindeki yazı odası demektir.","<b>Bölüm VI bitti:</b> Artık rik'a ile yazılmış kısa bir aile mektubunu okuyabilirsin. Resmî yazışmaların kalıplarını V. bölümde (41. ünite «Mektup ve Arzuhal») göreceksin."],
ornekler=C("""
خطاب|hitap|
القاب|elkâb|
افندم|efendim|
حضرتلری|hazretleri|
دعا|dua|
تاریخ|tarih|
مخلص|muhlis|
عنوان|unvan|
مكتوبك باشنده بر خطاب وار.|Mektubun başında bir hitap var.
صوكنده تاریخ و امضا اولور.|Sonunda tarih ve imza olur.""")),
bosluk=bosluk("""
مكتوبك باشنده بر ___ وار.|خطاب|حطاب|خطاپ|Mektubun başında bir hitap var.
خطابه ___ دینیر.|القاب|الكاب|القب|Hitaba elkâb denir.
«سعادتلو پدرم افندم ___».|حضرتلری|حضرتلاری|حضرتری|«Saadetlü pederim efendim hazretleri».
صوكنده ___ و امضا اولور.|تاریخ|تاریح|طاریخ|Sonunda tarih ve imza olur.
«مبارك اللریكزدن اوپر، عرض ___ ایدرم.»|حرمت|حورمت|حرمه|«Mübarek ellerinizden öper, arz-ı hürmet ederim.»
«سزی هپ صحتده و ___ كورمك دیلرم.»|سلامتده|سلامتنده|صلامتده|«Sizi hep sıhhatte ve selamette görmek dilerim.»
آلتنه «___ طورونكز علی» دیه امضا آتدی.|مخلص|مخلیص|مخلس|Altına «Muhlis torununuz Ali» diye imza attı.
ظرفك اوستنده بر ___ واردی.|عنوان|عنوانی|انوان|Zarfın üstünde bir unvan vardı."""),
secim=secim("""
خطاب|دعا|Mektup hitap (elkâb) ile başlar.|Eski mektup ne ile başlar?
القاب|ختام|Hitap cümlesine elkâb denir.|Hitap cümlesinin adı nedir?
دعا|خطاب|Mektup dua ile biter.|Mektubun son sözü nedir?
آلتنده|باشنده|Tarih ve imza mektubun altındadır.|İmza nerede bulunur?
امضا|القاب|Rik'a mektubu okurken önce imza ve tarih bulunur.|Okumaya nereden başlanır?
حضرتلری|حضرتلاری|«Hazretleri» kalıbı böyle yazılır.|«Hazretleri» hangisi?
افندم|افندیم|«Efendim» eski yazıda ی'siz yazılır.|«Efendim» hangisi?
عرض حرمت|حرمت عرض|Kalıp: «arz-ı hürmet ederim».|«Arz-ı hürmet» hangisi?"""),
diyaloglar=[dict(baslik="Son Ders",durum="Ali sandıktan çıkan son mektubu Kemal Bey'le birlikte okuyor; Ahmed Efendi de yanlarında.",kisiler={"Ali":1,"Kemal Bey":5,"Ahmed Efendi":3},satirlar=D("""
Ali|كمال بك، بو مكتوبی سزكله اوقویالم می؟|Kemal Bey, bu mektubu sizinle okuyalım mı?
Kemal Bey|اول امضایه و تاریخه باق. مكتوب كیمدن؟|Evvel imzaya ve tarihe bak. Mektup kimden?
Ali|آلتنده «اوغلكز محمد» یازیلی.|Altında «Oğlunuz Mehmed» yazılı.
Kemal Bey|كوزل. شمدی باشه دون. خطابی اوقو.|Güzel. Şimdi başa dön. Hitabı oku.
Ali|«سعادتلو پدرم افندم حضرتلری».|«Saadetlü pederim efendim hazretleri».
Kemal Bey|آفرین! القابی طانیدك. صوكره نه كلیر؟|Aferin! Elkâbı tanıdın. Sonra ne gelir?
Ali|سلام و حرمت: «عرض حرمت ایدرم».|Selam ve hürmet: «Arz-ı hürmet ederim».
Ahmed Efendi|بو مكتوبی بنم دده‌م یازمش!|Bu mektubu benim dedem yazmış!
Ali|صوكنده بر دعا وار: «صحتده و سلامتده».|Sonunda bir dua var: «sıhhatte ve selamette».
Kemal Bey|هر مكتوب بویله ختام بولور.|Her mektup böyle hitam bulur.
Ali|بن ده دده‌مه رقعه ایله مكتوب یازه‌جغم!|Ben de dedeme rik'a ile mektup yazacağım!
Kemal Bey|«مخلص طورونكز» دیه امضا آتمغی اونوتمه!|«Muhlis torununuz» diye imza atmayı unutma!"""))],
esle=esle("""
مكتوبك باشنده نه وار؟|خطاب.
خطابه نه دینیر؟|القاب.
مكتوبك آلتنده نه وار؟|تاریخ و امضا.
مكتوبی كیم یازمش؟|محمد افندی.
محمد افندی كیملری اوزلمش؟|پدرینی و والده‌سنی.
علی امضایه نه یازدی؟|مخلص طورونكز علی."""),
okuma=dict(baslik="مكتوبك بولوملری",baslikTr="Mektubun Bölümleri",paragraflar=P("""
اسكی مكتوبلر خطاب ایله باشلار. بوكا القاب دینیر: «سعادتلو پدرم افندم حضرتلری» كبی.|Eski mektuplar hitap ile başlar. Buna elkâb denir: «Saadetlü pederim efendim hazretleri» gibi.
صوكره سلام و حرمت، داها صوكره اصل سوز كلیر. مكتوب دعا ایله بیتر؛ آلتنده تاریخ و امضا بولونور.|Sonra selam ve hürmet, daha sonra asıl söz gelir. Mektup dua ile biter; altında tarih ve imza bulunur.
رقعه مكتوبی اوقوركن اول امضایی و تاریخی بول، صوكره خطابی اوقو. قالبلری طانیدقجه كریسی قولایلاشیر.|Rik'a mektubu okurken evvel imzayı ve tarihi bul, sonra hitabı oku. Kalıpları tanıdıkça gerisi kolaylaşır."""),
sorular=Q("""
اسكی مكتوبلر نه ایله باشلار؟|Eski mektuplar ne ile başlar?|خطاب ایله|دعا ایله|امضا ایله
خطابه نه دینیر؟|Hitaba ne denir?|القاب|ختام|عنوان
مكتوب نه ایله بیتر؟|Mektup ne ile biter?|دعا ایله|خطاب ایله|سؤال ایله
امضا نره‌ده بولونور؟|İmza nerede bulunur?|آلتنده|باشنده|اورته‌سنده
رقعه مكتوبی اوقوركن اول نه‌یه باقملی؟|Rik'a mektubu okurken evvel neye bakmalı?|امضایه و تاریخه|القابه|اورته‌ده‌كی سطره""")),
kur=kur("""
Mektubun başında bir hitap var.|مكتوبك باشنده بر خطاب وار.|صوكنده امضا
Hitaba elkâb denir.|خطابه القاب دینیر.|دعایه ختام
Sonunda tarih ve imza olur.|صوكنده تاریخ و امضا اولور.|باشنده خطاب
Ali de dedesine bir mektup yazdı.|علی ده دده‌سنه بر مكتوب یازدی.|اوقودی باباسنه"""),
kelimeler=kelime("""
القاب|elkâb|hitap cümlesi|isim|Arapça|مكتوبك باشنده‌كی خطاب|mektubun başındaki hitap|خطابه القاب دینیر.|Hitaba elkâb denir.||القاب القابی
خطاب|hitap|hitap|isim|Arapça|بر كیمسه‌یه سوز یوكلتمه|bir kimseye söz yöneltme|مكتوبك باشنده بر خطاب وار.|Mektubun başında bir hitap var.||خطاب خطابدر خطابی
دعا|dua|dua|isim|Arapça|ایو دیلك|iyi dilek|مكتوبك صوكنده دعا واردی.|Mektubun sonunda dua vardı.||دعا
تاریخ|tarih|tarih|isim|Arapça|كون، آی و ییل|gün, ay ve yıl|آلتنده تاریخ و امضا وار.|Altında tarih ve imza var.||تاریخ
حرمت|hürmet|saygı|isim|Arapça|بویوكه كوسترلن سوكی و ادب|büyüğe gösterilen sevgi ve edep|عرض حرمت ایدرم.|Arz-ı hürmet ederim.||حرمت
سلام|selam|selam|isim|Arapça|كوروشنجه سویلنن ایو سوز|görüşünce söylenen iyi söz|صوكره سلام و حرمت كلیوردی.|Sonra selam ve hürmet geliyordu.||سلام
پدر|peder|baba|isim|Farsça|بابا|baba|«سعادتلو پدرم افندم حضرتلری».|«Saadetlü pederim efendim hazretleri».||پدر پدرم
والده|valide|anne|isim|Arapça|آنا|ana|سزی و والده‌می چوق اوزلدم.|Sizi ve validemi çok özledim.||والده والده‌می
حضرت|hazret|hazret|isim|Arapça|بویوك كیمسه‌لره حرمتله سویلنن سوز|büyük kimselere hürmetle söylenen söz|«افندم حضرتلری» دیه یازدی.|«Efendim hazretleri» diye yazdı.||حضرت حضرتلری
عرض|arz|arz|isim|Arapça|بویوكه سویله‌مه، صونمه|büyüğe söyleme, sunma|عرض حرمت ایدرم.|Arz-ı hürmet ederim.||عرض
حسرت|hasret|özlem|isim|Arapça|اوزاقده‌كی بر كیمسه‌یی اوزلمه|uzaktaki bir kimseyi özleme|ییلدن ییله حسرتم آرتیور.|Yıldan yıla hasretim artıyor.||حسرت حسرتم
سلامت|selamet|esenlik|isim|Arapça|هر تهلكه‌دن اوزاق اولمق|her tehlikeden uzak olmak|سزی سلامتده كورمك دیلرم.|Sizi selamette görmek dilerim.||سلامت سلامتده
ختام|hitam|son|isim|Arapça|بر شیئك صوكی|bir şeyin sonu|ختام بویله ایدی.|Hitam böyle idi.||ختام
مخلص|muhlis|içten bağlı|sıfat|Arapça|قلبدن باغلی|kalpten bağlı|«مخلص طورونكز علی».|«Muhlis torununuz Ali».||مخلص
عنوان|unvan|adres|isim|Arapça|ظرفك اوستنه یازیلان آد و یر|zarfın üstüne yazılan ad ve yer|ظرفك اوستنده بر عنوان واردی.|Zarfın üstünde bir unvan vardı.||عنوان
صحت|sıhhat|sağlık|isim|Arapça|خسته اولمامه|hasta olmama|بن بوراده صحتده‌یم.|Ben burada sıhhatteyim.||صحت صحتده صحتده‌یم
اوزلمك|özlemek|özlemek|fiil|Türkçe|اوزاقده‌كی بر كیمسه‌یی كورمك ایستمك|uzaktaki bir kimseyi görmek istemek|سزی چوق اوزلدم.|Sizi çok özledim.||اوزلمك اوزلدم
كوندرمك|göndermek|göndermek|fiil|Türkçe|بر شیئی بر یره یوللامق|bir şeyi bir yere yollamak|بو مكتوبی باباسنه كوندرمش.|Bu mektubu babasına göndermiş.||كوندرمك كوندرمش
باشلامق|başlamak|başlamak|fiil|Türkçe|بر ایشه ایلك آدیمی آتمق|bir işe ilk adımı atmak|مكتوب هپ بویله باشلار.|Mektup hep böyle başlar.||باشلامق باشلار باشلادی
بیتیرمك|bitirmek|bitirmek|fiil|Türkçe|بر ایشی صوكنه كتیرمك|bir işi sonuna getirmek|مكتوبی دعا ایله بیتیردی.|Mektubu dua ile bitirdi.||بیتیرمك بیتیردی"""),
hikaye=dict(baslik="بویوك دده‌نك مكتوبی",baslikTr="Büyük Dedenin Mektubu",paragraflar=P("""
علی آرتق رقعه اوقویه‌بیلیوردی. بر كون صاندیقده بر مكتوب داها بولدی. ظرفك اوستنده بر عنوان واردی: «استانبول، باب عالی».|Ali artık rik'a okuyabiliyordu. Bir gün sandıkta bir mektup daha buldu. Zarfın üstünde bir unvan vardı: «İstanbul, Bâb-ı Âlî».
مكتوبك باشنده بویله یازیلی ایدی: «سعادتلو پدرم افندم حضرتلری». كمال بك: «بو خطابدر، بوكا القاب دینیر. مكتوب هپ بویله باشلار» دیدی.|Mektubun başında böyle yazılı idi: «Saadetlü pederim efendim hazretleri». Kemal Bey: «Bu hitaptır, buna elkâb denir. Mektup hep böyle başlar» dedi.
صوكره سلام و حرمت كلیوردی: «مبارك اللریكزدن اوپر، عرض حرمت ایدرم.» علی «ایدرم» قالبنی همان طانیدی.|Sonra selam ve hürmet geliyordu: «Mübarek ellerinizden öper, arz-ı hürmet ederim.» Ali «ederim» kalıbını hemen tanıdı.
«بن بوراده صحتده‌یم. قلمده چالیشیورم. سزی و والده‌می چوق اوزلدم؛ ییلدن ییله حسرتم آرتیور.»|«Ben burada sıhhatteyim. Kalemde çalışıyorum. Sizi ve validemi çok özledim; yıldan yıla hasretim artıyor.»
مكتوبك صوكنده دعا واردی: «سزی هپ صحتده و سلامتده كورمك دیلرم.» آلتنده تاریخ و امضا: «اوغلكز محمد». ختام بویله ایدی.|Mektubun sonunda dua vardı: «Sizi hep sıhhatte ve selamette görmek dilerim.» Altında tarih ve imza: «Oğlunuz Mehmed». Hitam böyle idi.
احمد افندی: «محمد افندی بنم دده‌مدر. بو مكتوبی باباسنه كوندرمش. شمدی سن اوقودك!» دیدی. علی چوق سویندی.|Ahmed Efendi: «Mehmed Efendi benim dedemdir. Bu mektubu babasına göndermiş. Şimdi sen okudun!» dedi. Ali çok sevindi.
او آقشام علی ده كویده‌كی دده‌سنه رقعه ایله بر مكتوب یازدی. «سعادتلو دده‌م افندم» دیه باشلادی، دعا ایله بیتیردی. آلتنه «مخلص طورونكز علی» دیه امضا آتدی.|O akşam Ali de köydeki dedesine rik'a ile bir mektup yazdı. «Saadetlü dedem efendim» diye başladı, dua ile bitirdi. Altına «Muhlis torununuz Ali» diye imza attı."""),
sorular=Q("""
ظرفك اوستنده نه واردی؟|Zarfın üstünde ne vardı?|بر عنوان|بر رسم|هیچ بر شی
مكتوب ناصل باشلییوردی؟|Mektup nasıl başlıyordu?|«سعادتلو پدرم افندم حضرتلری»|«سلام علیكم»|«اوغلكز محمد»
علی هانكی قالبی همان طانیدی؟|Ali hangi kalıbı hemen tanıdı?|«ایدرم»|«افندی»|«بوكون»
محمد افندی نره‌ده چالیشیوردی؟|Mehmed Efendi nerede çalışıyordu?|قلمده|دكانده|طارلاده
مكتوبك صوكنده نه واردی؟|Mektubun sonunda ne vardı?|دعا، تاریخ و امضا|بر خطاب|بر سؤال
محمد افندی كیمدر؟|Mehmed Efendi kimdir?|احمد افندینك دده‌سی|كمال بكك اوغلی|بر قومشو
علی مكتوبنی ناصل امضالادی؟|Ali mektubunu nasıl imzaladı?|«مخلص طورونكز علی»|«اوغلكز علی»|«پدركز علی»"""),
ozet=dict(tr="Ali, büyük dedesinin rik'a ile yazdığı mektubu hitabından imzasına kadar okudu, sonra kendisi de dedesine rik'a ile bir mektup yazdı.",parca="علی مكتوبی اوقودی و دده‌سنه رقعه ایله بر مكتوب یازدی.".split(),sahte=["نسخ","صاتدی"])))
yaz(U)
