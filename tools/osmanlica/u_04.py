# Ünite 4 — He: «e» ve «a» sesleri. Kaide kaynakları: İÜ AUZEF «Osmanlı Türkçesi» 2.2
# (kelime sonundaki e/a hâ-i resmiye ile yazılır: كوپه، دده، آرابه; bu he sonrakine bitişmez; aslî he okunur: فقه;
# başta «e» elif ile yazılır) ve Ankara Üniv. açık ders (كلم kelem, تپه لمه tepeleme, كله جك gelecek). Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-04",
giris=dict(baslik="Tepedeki Çeşme",cumleler=C("""
كیجه اولدی.|Gece oldu.
تپه‌ده بر چشمه وار.|Tepede bir çeşme var.
ننه‌م اسكی بر شیشه آلدی.|Ninem eski bir şişe aldı.
كدی هپ بكله‌دی.|Kedi hep bekledi.
هر كس اوه كیتدی.|Her kes eve gitti.|Herkes eve gitti.""")),
gramer=dict(baslik="He Harfi: «h» Ünsüzü, «e» ve «a» Ünlüleri",
aciklama="<p><b>He</b> (<span class='fa'>ه</span>) iki işte kullanılır: <b>ünsüz «h»</b> ve kelime sonunda <b>ünlü «e» / «a»</b>.</p><p><b>Kaide 1 — Ünsüz h:</b> Kelimenin başında ve ortasında he «h» okunur: <span class='fa'>هر</span> «her», <span class='fa'>هپ</span> «hep». Arapça kelimenin sonunda yazılan <b>aslî he</b> de okunur: <span class='fa'>فقه</span> «fıkh».</p><p><b>Kaide 2 — Sonda e/a (hâ-i resmiye):</b> Türkçe kelimenin sonundaki «e» ya da «a» he ile yazılır: <span class='fa'>دده</span> «dede», <span class='fa'>تپه</span> «tepe», <span class='fa'>كیجه</span> «gece», <span class='fa'>قره</span> «kara». Bu he'ye <b>hâ-i resmiye</b> (yazıda görünen he) denir; «h» okunmaz ve <b>sonraki harfe bitişmez</b>: <span class='fa'>تپه‌ده</span> «tepede».</p><p><b>Kaide 3 — Başta e:</b> Kelime «e» ile başlıyorsa yalnız <b>elif</b> yazılır (medsiz): <span class='fa'>ال</span> «el», <span class='fa'>ات</span> «et», <span class='fa'>اسكی</span> «eski». Medli elif (<span class='fa'>آ</span>) «a» içindir.</p><p><b>Kaide 4 — Ortada e:</b> Kelimenin içindeki «e» çoğu zaman <b>yazılmaz</b>: <span class='fa'>بش</span> «beş», <span class='fa'>سكز</span> «sekiz», <span class='fa'>كلم</span> «kelem». Bir ekten önce hece sonunda kalan «e» ise he ile gösterilebilir: <span class='fa'>كله‌جك</span> «gelecek», <span class='fa'>تپه‌لمه</span> «tepeleme».</p>",
tablolar=[dict(baslik="Kaide tablosu: he ve «e» sesi",satirlar=[["Durum","Örnek","Okunuşu"],["Başta h","هر","her"],["Başta h","هپ","hep"],["Sonda e (hâ-i resmiye)","تپه","tepe"],["Sonda a (hâ-i resmiye)","قره","kara"],["Başta e (elif)","ال","el"],["Başta e (elif)","اسكی","eski"],["Ortada e (yazılmaz)","بش","beş"],["Ek öncesi e (he)","كله‌جك","gelecek"]]),
 dict(baslik="Başta «a» mı, «e» mi?",satirlar=[["Başta","Harf","Örnek"],["a","آ","آت (at)"],["e","ا","ات (et)"],["a","آ","آل (al!)"],["e","ا","ال (el)"]])],
kartBaslik="He'nin işleri (dokun, dinle)",
kartlar=[["ه","başta/ortada: h","her"],["ـه","sonda: e (hâ-i resmiye)","tepe"],["ـه","sonda: a (hâ-i resmiye)","kara"],["ا","başta e: yalnız elif","el"]],
notlar=["<b>آت mı, ات mı?</b> Medli elif «at», medsiz elif «et» okunur. Med işaretini unutmak kelimeyi değiştirir.","<b>Ortadaki e yazılmadığı için</b> okurken kelimeyi tanımak gerekir: <span class='fa'>كلدی</span> «geldi», <span class='fa'>سن</span> «sen». Bol okumak bu yüzden önemlidir.","<b>Hâ-i resmiye ile ek:</b> Ek he'den sonra ayrı başlar: <span class='fa'>كیجه</span> → <span class='fa'>كیجه‌لری</span> «geceleri»."],
ornekler=C("""
هر|her|
هپ|hep|
تپه|tepe|
كیجه|gece|
ال|el|
ات|et|
بش|beş|
سكز|sekiz|
تپه‌ده بر چشمه وار.|Tepede bir çeşme var.
ننه‌م اسكی بر شیشه آلدی.|Ninem eski bir şişe aldı.""")),
bosluk=bosluk("""
___ اولدی.|كیجه|كیج|كیجا|Gece oldu.
تپه‌ده بر ___ وار.|چشمه|چشم|چشما|Tepede bir çeşme var.
ننه‌م ___ بر شیشه آلدی.|اسكی|آسكی|سكی|Ninem eski bir şişe aldı.
كدی ___ بكله‌دی.|هپ|حپ|اهپ|Kedi hep bekledi.
___ كس اوه كیتدی.|هر|حر|اهر|Herkes eve gitti.
علی ___ صو آلدی.|شیشه‌یه|شیشیه|شیشه‌ه|Ali şişeye su aldı.
___ یورغون.|اللرم|آللرم|اللریم|Ellerim yorgun.
___ كدی كلدی.|بش|بیش|آبش|Beş kedi geldi."""),
secim=secim("""
تپه|تپ|Sondaki «e» he (hâ-i resmiye) ile yazılır.|«Tepe» hangisi?
كیجه|كیج|«Gece» kelimesinin sonundaki «e» he ile gösterilir.|«Gece» hangisi?
ال|آل|Kelime «e» ile başlıyorsa medsiz elif yazılır.|«El» hangisi?
ات|آت|Medsiz elif «e», medli elif «a» okunur.|«Et» hangisi?
بش|بیش|Ortadaki «e» yazılmaz.|«Beş» hangisi?
هر|حر|Türkçe kelimede «h» sesi he ile yazılır.|«Her» hangisi?
تپه‌ده|تپهده|Hâ-i resmiye sonrakine bitişmez; ek ayrı başlar.|«Tepede» hangisi?
اسكی|آسكی|«Eski» e ile başladığı için medsiz elifle yazılır.|«Eski» hangisi?"""),
diyaloglar=[dict(baslik="Çeşme Başında",durum="Ayşe ninesiyle akşamüstü tepedeki çeşmeye su almaya gidiyor.",kisiler={"Ayşe":0,"Nine":2},satirlar=D("""
Ayşe|ننه، چشمه نره‌ده؟|Nine, çeşme nerede?
Nine|تپه‌ده قیزم، یاقین.|Tepede kızım, yakın.
Ayşe|شیشه‌لری بن طاشیرم.|Şişeleri ben taşırım.
Nine|آفرین، فقط دقت ایت.|Aferin, fakat dikkat et.
Ayşe|كدیمز ده كله‌جك می؟|Kedimiz de gelecek mi?
Nine|اوت، او هپ آرقه‌مزدن كلیر.|Evet, o hep arkamızdan gelir.
Ayşe|ننه، صو صوغوق می؟|Nine, su soğuk mu?
Nine|پك صوغوق، ایچ ده باق.|Pek soğuk, iç de bak.|Çok soğuk, iç de bak.
Ayşe|اوف! اللرم اوشودی.|Of! Ellerim üşüdü.
Nine|هایدی، كیجه اولمادن دونه‌لم.|Haydi, gece olmadan dönelim.
Ayşe|كدی نره‌ده؟ كورونمیور!|Kedi nerede? Görünmüyor!
Nine|مراق ایتمه، او یولی بیلیر.|Merak etme, o yolu bilir."""))],
esle=esle("""
چشمه نره‌ده؟|تپه‌ده.
صو صوغوق می؟|پك صوغوق.
كدیمز ده كله‌جك می؟|اوت، هپ كلیر.
شیشه‌لری كیم طاشیر؟|بن طاشیرم.
كیجه اولدی می؟|اوت، هایدی دونه‌لم.
اللرڭ اوشودی می؟|اوت، اوشودی."""),
okuma=dict(baslik="ها حرفی",baslikTr="He Harfi",paragraflar=P("""
ها حرفی ایكی ایشه یارار. كلمه‌نك باشنده «h» اوقونور: هر، هپ.|He harfi iki işe yarar. Kelimenin başında «h» okunur: her, hep.
تركجه كلمه‌نك صوڭنده ایسه «e» یا «a» اوقونور: دده، تپه، قره. بو هایه هاء رسمیه دینیر.|Türkçe kelimenin sonunda ise «e» ya «a» okunur: dede, tepe, kara. Bu he'ye hâ-i resmiye denir.
كلمه «e» ایله باشلارسه یالڭز الف یازیلیر: ال، ات، اسكی. اورته‌ده‌كی «e» چوغی زمان یازیلماز: بش، سكز.|Kelime «e» ile başlarsa yalnız elif yazılır: el, et, eski. Ortadaki «e» çoğu zaman yazılmaz: beş, sekiz."""),
sorular=Q("""
ها حرفی قاچ ایشه یارار؟|He harfi kaç işe yarar?|ایكی|بش|بر
كلمه‌نك باشنده ها ناصل اوقونور؟|Kelimenin başında he nasıl okunur?|h|e|a
صوڭده‌كی هایه نه دینیر؟|Sondaki he'ye ne denir?|هاء رسمیه|مدلی الف|نقطه
«e» ایله باشلایان كلمه‌یه نه یازیلیر؟|«e» ile başlayan kelimeye ne yazılır?|یالڭز الف|مدلی الف|ها
«بش» كلمه‌سنده «e» یازیلمش می؟|«Beş» kelimesinde «e» yazılmış mı?|یازیلمامش|یازیلمش|ایكی دفعه یازیلمش""")),
kur=kur("""
Gece oldu.|كیجه اولدی.|صباح كلدی
Tepede bir çeşme var.|تپه‌ده بر چشمه وار.|یوق دره‌ده
Kedi hep bekledi.|كدی هپ بكله‌دی.|هر كیتدی
Herkes eve gitti.|هر كس اوه كیتدی.|كلدی هپ"""),
kelimeler=kelime("""
كیجه|gece|gece|isim|Türkçe|كونشك باتدیغی زمان|güneşin battığı zaman|كیجه اولدی.|Gece oldu.||كیجه
تپه|tepe|tepe|isim|Türkçe|یوكسك یر|yüksek yer|تپه‌ده بر چشمه وار.|Tepede bir çeşme var.||تپه تپه‌ده تپه‌یه
چشمه|çeşme|çeşme|isim|Farsça|صو آقان یر|su akan yer|چشمه‌نك صویی صوغوق.|Çeşmenin suyu soğuk.||چشمه چشمه‌یه چشمه‌نك
شیشه|şişe|şişe|isim|Farsça|جامدن قاب|camdan kap|شیشه‌یه صو آلدی.|Şişeye su aldı.||شیشه شیشه‌لری شیشه‌یه
ننه|nine|nine, büyükanne|isim|Türkçe|بابانك یا آنه‌نك آنه‌سی|babanın ya ananın anası|ننه‌م كلدی.|Ninem geldi.||ننه ننه‌م ننه‌سی
كدی|kedi|kedi|isim|Türkçe|میاولایان اهلی حیوان|miyavlayan ehlî hayvan|كدی هپ بكله‌دی.|Kedi hep bekledi.||كدی كدیسی كدیمز
ال|el|el|isim|Türkçe|قولك اوجی|kolun ucu|اللرم اوشودی.|Ellerim üşüdü.||ال اللرم اللری
ات|et|et|isim|Türkçe|حیوانك ییلن قسمی|hayvanın yenilen kısmı|بابا ات آلدی.|Baba et aldı.||ات
اسكی|eski|eski|sıfat|Türkçe|یڭی اولمایان|yeni olmayan|اسكی بر شیشه.|Eski bir şişe.||اسكی
یڭی|yeni|yeni|sıfat|Türkçe|اسكی اولمایان|eski olmayan|یڭی بر قلم.|Yeni bir kalem.||یڭی
سكز|sekiz|sekiz|sayı|Türkçe|یدیدن صوكره كلن صایی|yediden sonra gelen sayı|سكز شیشه وار.|Sekiz şişe var.||سكز
بش|beş|beş|sayı|Türkçe|دردن صوكره كلن صایی|dörtten sonra gelen sayı|بش كدی كلدی.|Beş kedi geldi.||بش
هر|her|her|sıfat|Türkçe|بری بیله قالمامق اوزره|biri bile kalmamak üzere|هر كس اوه كیتدی.|Her kes eve gitti.|Herkes eve gitti.|هر
هپ|hep|hep, daima; hepsi|zarf|Türkçe|هر زمان|her zaman|كدی هپ بكله‌دی.|Kedi hep bekledi.||هپ هپسی
نره|nere|nere, ne yer|zamir|Türkçe|هانكی یر|hangi yer|چشمه نره‌ده؟|Çeşme nerede?||نره نره‌ده نره‌یه
كیتمك|gitmek|gitmek|fiil|Türkçe|بر یردن آیریلمق|bir yerden ayrılmak|هر كس اوه كیتدی.|Herkes eve gitti.||كیتمك كیتدی كیتدیلر
بكلمك|beklemek|beklemek|fiil|Türkçe|بر شیئك كلمسنی كوزلمك|bir şeyin gelmesini gözlemek|كدی هپ بكله‌دی.|Kedi hep bekledi.||بكلمك بكله‌دی بكلیوردی
سومك|sevmek|sevmek|fiil|Türkçe|كوڭلی بر شیئه باغلامق|gönlü bir şeye bağlamak|عائشه كدیسنی سویور.|Ayşe kedisini seviyor.||سومك سویور سودی
كسمك|kesmek|kesmek|fiil|Türkçe|بیچاق ایله ایكی‌یه آییرمق|bıçak ile ikiye ayırmak|ننه اكمك كسدی.|Nine ekmek kesti.||كسمك كسدی
دمك|demek|demek|fiil|Türkçe|سویله‌مك|söylemek|ننه‌م «كل» دیدی.|Ninem «gel» dedi.||دمك دیدی دیدیلر"""),
hikaye=dict(baslik="ننه‌نك كدیسی",baslikTr="Ninenin Kedisi",paragraflar=P("""
عائشه‌نك ننه‌سی تپه‌ده اسكی بر اوده اوطورور. ننه‌نك بش یاشنده صاری بر كدیسی وار. عائشه كدی‌یی چوق سویور.|Ayşe'nin ninesi tepede eski bir evde oturur. Ninenin beş yaşında sarı bir kedisi var. Ayşe kediyi çok seviyor.
بر آقشام ننه: «قیزم، چشمه‌یه كیده‌لم. سكز شیشه صو لازم.» دیدی. عائشه شیشه‌لری آلدی.|Bir akşam nine: «Kızım, çeşmeye gidelim. Sekiz şişe su lâzım.» dedi. Ayşe şişeleri aldı.
چشمه تپه‌نك آرقه‌سنده ایدی. كدی هپ آرقه‌لرندن كلدی. چشمه‌نك صویی پك صوغوق ایدی؛ عائشه‌نك اللری اوشودی.|Çeşme tepenin arkasında idi. Kedi hep arkalarından geldi. Çeşmenin suyu pek soğuk idi; Ayşe'nin elleri üşüdü.
شیشه‌لری طولدیروب اوه كیتدیلر. فقط كدی یوقدی! عائشه: «ننه، كدی نره‌ده؟» دیدی.|Şişeleri doldurup eve gittiler. Fakat kedi yoktu! Ayşe: «Nine, kedi nerede?» dedi.
ننه اكمك و ات كسدی، قاپینك اوكنه قویدی. «مراق ایتمه، كیجه اولنجه كلیر.» دیدی.|Nine ekmek ve et kesti, kapının önüne koydu. «Merak etme, gece olunca gelir.» dedi.
عائشه پنجره‌نك اوكنده هپ بكله‌دی. كیجه اولدی، آی دوغدی. بردن قاپیده «میاو!» دییه بر سس ایشیتدی.|Ayşe pencerenin önünde hep bekledi. Gece oldu, ay doğdu. Birden kapıda «miyav!» diye bir ses işitti.
صاری كدی كلمشدی! آغزنده یڭی بر طوپ واردی. هر كس كولدی. ننه: «ایشته، هپ یولنی بولور.» دیدی.|Sarı kedi gelmişti! Ağzında yeni bir top vardı. Her kes güldü. Nine: «İşte, hep yolunu bulur.» dedi.|Sarı kedi gelmişti! Ağzında yeni bir top vardı. Herkes güldü. Nine: «İşte, hep yolunu bulur.» dedi."""),
sorular=Q("""
ننه نره‌ده اوطورور؟|Nine nerede oturur?|تپه‌ده|دره‌ده|چارشیده
ننه‌نك كدیسی قاچ یاشنده؟|Ninenin kedisi kaç yaşında?|بش|سكز|ایكی
قاچ شیشه صو لازم ایدی؟|Kaç şişe su lâzım idi?|سكز|بش|اون
چشمه نره‌ده ایدی؟|Çeşme nerede idi?|تپه‌نك آرقه‌سنده|اوك ایچنده|یولك صوڭنده
ننه قاپینك اوكنه نه قویدی؟|Nine kapının önüne ne koydu?|اكمك و ات|صو و شیشه|بر طوپ
عائشه نره‌ده بكله‌دی؟|Ayşe nerede bekledi?|پنجره‌نك اوكنده|چشمه‌ده|یاتاقده
كدینك آغزنده نه واردی؟|Kedinin ağzında ne vardı?|یڭی بر طوپ|بر بالق|اسكی بر شیشه"""),
ozet=dict(tr="Ninenin kedisi çeşme dönüşü kayboldu ama gece yolunu bulup geri geldi.",parca="ننه‌نك كدیسی كیجه یولنی بولوب اوه كلدی.".split(),sahte=["چشمه‌ده","قالدی"])))
yaz(U)
