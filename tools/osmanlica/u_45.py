# Ünite 45 (Bölüm V, 7) — Dinî Metinler: İlmihal ve Mevlid Dili.
# Kaynaklar: Diyanet «İslâm İlmihali» (islamveihsan.com aktarımı) ve Yeni Şafak: İslâm'ın şartları beştir — kelime-i şehâdet getirmek,
#  namaz kılmak, oruç tutmak, zekât vermek, hacca gitmek; hadeethenc.com: «İslâm beş esas üzerine bina edilmiştir» hadisi (Abdullah b. Ömer).
#  Mevlid: TDV İslâm Ansiklopedisi «Mevlid (Süleyman Çelebi)» — fâilâtün fâilâtün fâilün vezni, mesnevî, 1409'da Bursa'da tamamlandı;
#  ilk beyit «Allah adın zikr idelim evvelâ / Vâcib oldur cümle işde her kula» (dergipark article-file/2208807 ve 5700978).
#  Arap harfli yazılış basılı mevlid yazımına göre bu derste yapıldı. İlmihal paragrafları bu derste yazılmış örneklerdir; fıkhî ayrıntı
#  (abdest ve guslün farzları gibi) verilmedi.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-45",
giris=dict(baslik="İlmihal ve Mevlid",cumleler=C("""
عثمانلیجه‌ده چوق اوقونان دینی كتابلر علمحال و مولددر.|Osmanlıcada çok okunan dînî kitaplar ilmihâl ve mevliddir.
علمحال دینڭ ایلك بیلكیلرینی صاده بر دیلله آڭلاتیر.|İlmihâl dînin ilk bilgilerini sâde bir dille anlatır.
مولدی سلیمان چلبی ١٤٠٩ ده بروسه‌ده بیتیردی.|Mevlidi Süleymân Çelebi 1409 da Bursada bitirdi.|Mevlid'i Süleyman Çelebi 1409'da Bursa'da bitirdi.
مولد فاعلاتن فاعلاتن فاعلن وزننده‌در.|Mevlid fâilâtün fâilâtün fâilün veznindedir.
ایلك بیتی: الله آدین ذكر ایده‌لم اولا.|İlk beyti: Allah adın zikr idelim evvelâ.
رمضانده دده ایله ننه استانبوله كلدیلر.|Ramazânda Dede ile Nine İstanbula geldiler.|Ramazanda Dede ile Nine İstanbul'a geldiler.""")),
gramer=dict(baslik="Dinî Metinlerin Dili",
aciklama="<p>Osmanlıcada en çok okunan metinlerin başında dinî kitaplar gelir. İki türünü tanı:</p><p><b>İlmihal:</b> Dinin temel bilgilerini (iman, ibadet, helal-haram) sade bir dille anlatan kitaptır. Dili kısa cümlelerden kurulur; Arapça terimler çoktur: <span class='fa'>ایمان</span>، <span class='fa'>اسلام</span>، <span class='fa'>طهارت</span>، <span class='fa'>آبدست</span>، <span class='fa'>غسل</span>، <span class='fa'>فرض</span>، <span class='fa'>سنت</span>، <span class='fa'>حلال</span>، <span class='fa'>حرام</span>. Örnek bir ilmihal cümlesi: <span class='fa'>اسلامڭ شرطی بشدر</span> «İslâmın şartı beştir»: kelime-i şehâdet getirmek, namaz kılmak, oruç tutmak, zekât vermek, hacca gitmek.</p><p><b>Mevlid:</b> Süleymân Çelebi'nin <i>Vesîletü'n-Necât</i> adlı eseri halk arasında «Mevlid» diye bilinir; 1409'da Bursa'da tamamlandı. <b>Mesnevî</b> şeklindedir (her beyit kendi arasında kafiyeli) ve <b>fâilâtün fâilâtün fâilün</b> vezniyle yazılmıştır. İlk beyti:</p><p class='fa' style='text-align:center'>الله آدین ذكر ایده‌لم اولا<br>واجب اولدر جمله ایشده هر قولا</p><p>«Allah adın zikr idelim evvelâ / Vâcib oldur cümle işde her kula» — Önce Allah'ın adını analım; her işte bu, her kula gereklidir. Eski Türkçede <b>idelim</b> (edelim), <b>işde</b> (işte) gibi söyleyişlere dikkat et.</p>",
tablolar=[dict(baslik="İslâm'ın beş şartı",satirlar=[["Şart","Osmanlıca"],["kelime-i şehâdet getirmek","كلمۀ شهادت كتیرمك"],["namaz kılmak","نماز قیلمق"],["oruç tutmak","اوروج طوتمق"],["zekât vermek","زكات ویرمك"],["hacca gitmek","حجه كیتمك"]]),
 dict(baslik="Mevlid'in ilk beyti",satirlar=[["Mısra","Okunuş"],["الله آدین ذكر ایده‌لم اولا","Allah adın zikr idelim evvelâ"],["واجب اولدر جمله ایشده هر قولا","Vâcib oldur cümle işde her kula"],["Vezin","fâilâtün fâilâtün fâilün"]])],
kartBaslik="Yeni bilgiler (dokun, dinle)",
kartlar=[["علمحال","dinin ilk bilgileri","ilmihâl"],["مولد","Süleymân Çelebi","Mevlid"],["فاعلاتن","vezin","fâilâtün"],["فرض","kesin emir","farz"],["سنت","Peygamber'in yolu","sünnet"],["ثواب","sevap","sevâb"]],
notlar=["<b>Eski söyleyiş:</b> Mevlid'de ve eski ilmihallerde <span class='fa'>ایده‌لم</span> «idelim», <span class='fa'>اولدر</span> «oldur» gibi eski Anadolu Türkçesi biçimleri görülür; bugünkü karşılıklarıyla oku.","<b>Hürmet:</b> Dinî metinlerde Allah'ın ve Peygamber'in adından sonra dua kalıpları gelir; Peygamber'in adı geçince <span class='fa'>صلوات</span> getirilir."],
ornekler=C("""
ایمان|îmân|
اسلام|İslâm|
نماز|namaz|
اوروج|oruç|
زكات|zekât|
حج|hac|
آبدست|abdest|
قبله|kıble|
سنت|sünnet|
صلوات|salavât|""")),
bosluk=bosluk("""
اسلامڭ شرطی ___ .|بشدر|اوچدر|اوندر|İslâmın şartı beştir.
رمضانده ___ طوتولور.|اوروج|زكات|قبله|Ramazânda oruç tutulur.
نمازدن اول ___ آلینیر.|آبدست|غسل|زكات|Namazdan evvel abdest alınır.
نماز ___ یه طوغرو قیلینیر.|قبله|امام|جماعت|Namaz kıbleye doğru kılınır.
جامعده نمازی ___ قیلدیریر.|امام|جماعت|سنت|Câmide namazı imâm kıldırır.
مولدی ___ یازدی.|سلیمان چلبی|احمد مدحت|فضولی|Mevlidi Süleymân Çelebi yazdı.
مولدڭ وزنی ___ فاعلاتن فاعلن.|فاعلاتن|مفاعیلن|فعولن|Mevlidin vezni fâilâtün fâilâtün fâilün.
پیغمبرڭ آدی كچنجه ___ كتیریلیر.|صلوات|زكات|غسل|Peygamberin adı geçince salavât getirilir."""),
secim=secim("""
طهارت|تهارت|Tahâret: ط ile.|«Tahâret» (temizlik) hangisi?
غسل|قسل|Gusül: غ ile.|«Gusül» hangisi?
جماعت|جماعه|Cemâat: te ile.|«Cemâat» hangisi?
فرض|فرز|Farz: ض ile.|«Farz» hangisi?
حلال|هلال|Helâl: ح ile.|«Helâl» hangisi?
حرام|هرام|Harâm: ح ile.|«Harâm» hangisi?
ثواب|سواب|Sevâb: ث ile.|«Sevâb» hangisi?
كناه|گناح|Günâh: he ile biter.|«Günâh» hangisi?"""),
diyaloglar=[dict(baslik="Mevlid Gecesi",durum="Ramazanda Dede ile Nine İstanbul'a gelmiş; Ali onlarla camiden dönüyor.",kisiler={"Dede":5,"Ali":1,"Nine":2},satirlar=D("""
Dede|بو آقشام جامعده مولد اوقوندی. ناصل بولدڭ؟|Bu akşam câmide mevlid okundu. Nasıl buldun?
Ali|چوق كوزل ایدی، دده. ایلك بیتی ازبرله‌دم.|Çok güzel idi, dede. İlk beyti ezberledim.
Nine|اوقو باقه‌لم، كوزم.|Oku bakalım, gözüm.
Ali|الله آدین ذكر ایده‌لم اولا / واجب اولدر جمله ایشده هر قولا.|Allah adın zikr idelim evvelâ / Vâcib oldur cümle işde her kula.
Dede|آفرین. واجب بوراده لازم دیمكدر.|Aferin. Vâcib burada lâzım demektir.
Ali|كمال بك وزنی ده سویله‌دی: فاعلاتن فاعلاتن فاعلن.|Kemal Bey vezni de söyledi: fâilâtün fâilâtün fâilün.
Nine|بز وزن بیلمیز؛ امّا هر رمضان دیڭله‌رز.|Biz vezin bilmeyiz; ammâ her Ramazân dinleriz.|Biz vezin bilmeyiz; ama her Ramazan dinleriz.
Dede|امام افندی ده كوزل اوقودی؛ جماعت آغلادی.|İmâm Efendi de güzel okudu; cemâat ağladı.
Ali|پیغمبرڭ آدی كچنجه هركس صلوات كتیردی.|Peygamberin adı geçince herkes salavât getirdi.
Nine|اوت. بو بر ثوابدر.|Evet. Bu bir sevâbdır.
Ali|یارین بابامڭ دكانندن بر علمحال آله‌جغم.|Yarın babamın dükkânından bir ilmihâl alacağım.
Dede|ایو ایدرسڭ؛ دینڭی اوقویه‌رق اوكرن.|İyi edersin; dînini okuyarak öğren."""))],
esle=esle("""
علمحال|دینڭ ایلك بیلكیلری
مولد|سلیمان چلبینڭ اثری
آبدست|نماز ایچون یویونمه
قبله|نمازده دونولن یون
جماعت|برابر نماز قیلانلر
صلوات|پیغمبره دعا"""),
okuma=dict(baslik="علمحال و مولد",baslikTr="İlmihal ve Mevlid",paragraflar=P("""
علمحال دینڭ ایلك بیلكیلرینی آڭلاتان كتابدر. ایمان، عبادت، حلال و حرام بو كتابده صاده بر دیلله یازیلیر.|İlmihâl dînin ilk bilgilerini anlatan kitaptır. Îmân, ibâdet, helâl ve harâm bu kitapta sâde bir dille yazılır.
اسلامڭ شرطی بشدر: كلمۀ شهادت كتیرمك، نماز قیلمق، اوروج طوتمق، زكات ویرمك، حجه كیتمك.|İslâmın şartı beştir: kelime-i şehâdet getirmek, namaz kılmak, oruç tutmak, zekât vermek, hacca gitmek.
مولدی سلیمان چلبی یازدی و ١٤٠٩ ده بروسه‌ده بیتیردی. مثنوی شكلنده و فاعلاتن فاعلاتن فاعلن وزننده‌در. ایلك بیتی الله آدینی آڭمقله باشلار.|Mevlidi Süleymân Çelebi yazdı ve 1409 da Bursada bitirdi. Mesnevî şeklinde ve fâilâtün fâilâtün fâilün veznindedir. İlk beyti Allah adını anmakla başlar.|Mevlid'i Süleyman Çelebi yazdı ve 1409'da Bursa'da bitirdi. Mesnevî şeklinde ve fâilâtün fâilâtün fâilün veznindedir. İlk beyti Allah'ın adını anmakla başlar."""),
sorular=Q("""
علمحال نه آڭلاتیر؟|İlmihâl ne anlatır?|دینڭ ایلك بیلكیلرینی|شعری|تاریخی
اسلامڭ شرطی قاچدر؟|İslâmın şartı kaçtır?|بش|اوچ|یدی
مولدی كیم یازدی؟|Mevlidi kim yazdı?|سلیمان چلبی|فضولی|شناسی
مولد هانكی شهرده بیتدی؟|Mevlid hangi şehirde bitti?|بروسه|قونیه|ادرنه
مولدڭ شكلی نه‌در؟|Mevlidin şekli nedir?|مثنوی|غزل|قصیده""")),
kur=kur("""
İslâmın şartı beştir.|اسلامڭ شرطی بشدر.|ایمانڭ اوچدر
Namazdan evvel abdest alınır.|نمازدن اول آبدست آلینیر.|صوكره غسل
İmâm namazı kıldırdı.|امام نمازی قیلدیردی.|جماعت اوروجی
Herkes salavât getirdi.|هركس صلوات كتیردی.|زكات ویردی"""),
kelimeler=kelime("""
ایمان|îmân|inanç|isim|Arapça|اینانمه|inanma|ایمان قلبده‌در.|Îmân kalbdedir.|İman kalptedir.|ایمان ایمانی
اسلام|İslâm|İslâm|isim|Arapça|الله‌ه تسلیم اولمه|Allah'a teslîm olma|اسلامڭ شرطی.|İslâmın şartı.||اسلام اسلامڭ
نماز|namaz|namaz|isim|Farsça|بش وقت عبادت|beş vakit ibâdet|نماز قیلدی.|Namaz kıldı.||نماز نمازی نمازدن
اوروج|oruç|oruç|isim|Türkçe|رمضانده طوتولان عبادت|Ramazânda tutulan ibâdet|اوروج طوتدی.|Oruç tuttu.||اوروج
زكات|zekât|zekât|isim|Arapça|مالدن ویریلن حق|maldan verilen hak|زكات ویردی.|Zekât verdi.||زكات
حج|hac|hac|isim|Arapça|كعبه‌یی زیارت عبادتی|Kâbeyi ziyâret ibâdeti|حجه كیتدی.|Hacca gitti.||حج حجه
طهارت|tahâret|temizlik|isim|Arapça|تمیزلك|temizlik|طهارت نمازڭ شرطیدر.|Tahâret namazın şartıdır.|Temizlik namazın şartıdır.|طهارت
آبدست|abdest|abdest|isim|Farsça|نماز ایچون یویونمه|namaz için yıkanma|آبدست آلدی.|Abdest aldı.||آبدست
غسل|gusül|boy abdesti|isim|Arapça|بوتون بدنی یوقامه|bütün bedeni yıkama|غسل ایتدی.|Gusül etti.|Boy abdesti aldı.|غسل
قبله|kıble|kıble|isim|Arapça|نمازده دونولن یون|namazda dönülen yön|قبله‌یه دوندی.|Kıbleye döndü.||قبله قبله‌یه
امام|imâm|imam|isim|Arapça|نماز قیلدیران|namaz kıldıran|امام افندی اوقودی.|İmâm Efendi okudu.|İmam Efendi okudu.|امام
جماعت|cemâat|cemaat|isim|Arapça|برابر نماز قیلانلر|beraber namaz kılanlar|جماعت آغلادی.|Cemâat ağladı.||جماعت جماعتله جماعتڭ
سنت|sünnet|sünnet|isim|Arapça|پیغمبرڭ یولی|Peygamberin yolu|بو بر سنتدر.|Bu bir sünnettir.||سنت سنتدر
فرض|farz|kesin emir|isim|Arapça|قطعی امر|kat'î emir|نماز فرضدر.|Namaz farzdır.||فرض فرضدر
واجب|vâcib|gerekli|sıfat|Arapça|لازم|lâzım|واجب اولدر.|Vâcib oldur.|Gereklidir.|واجب
حلال|helâl|helal|sıfat|Arapça|دینده ایزن ویریلن|dînde izin verilen|حلال لقمه.|Helâl lokma.||حلال
حرام|harâm|haram|sıfat|Arapça|دینده یاساق|dînde yasak|حرامدن صاقین.|Harâmdan sakın.|Haramdan sakın.|حرام حرامدن
ثواب|sevâb|sevap|isim|Arapça|ایو ایشڭ قارشیلغی|iyi işin karşılığı|بو بر ثوابدر.|Bu bir sevâbdır.|Bu bir sevaptır.|ثواب ثوابدر ثوابی
كناه|günâh|günah|isim|Farsça|دینه كوره صوچ|dîne göre suç|كناهدن صاقین.|Günâhtan sakın.|Günahtan sakın.|كناه كناهدن كناهی
صلوات|salavât|salavat|isim|Arapça|پیغمبره دعا|Peygambere duâ|صلوات كتیردی.|Salavât getirdi.||صلوات"""),
hikaye=dict(baslik="رمضانده مولد",baslikTr="Ramazanda Mevlid",paragraflar=P("""
رمضان كلمشدی. دده ایله ننه كویدن استانبوله كلدیلر. هر آقشام اوروج آچیلدی، صوكره جامعده جماعتله نماز قیلیندی.|Ramazân gelmişti. Dede ile Nine köyden İstanbula geldiler. Her akşam oruç açıldı, sonra câmide cemâatle namaz kılındı.|Ramazan gelmişti. Dede ile Nine köyden İstanbul'a geldiler. Her akşam oruç açıldı, sonra camide cemaatle namaz kılındı.
بر كیجه جامعده مولد اوقوندی. امام افندی قبله‌یه دونوب باشلادی: «الله آدین ذكر ایده‌لم اولا / واجب اولدر جمله ایشده هر قولا».|Bir gece câmide mevlid okundu. İmâm Efendi kıbleye dönüp başladı: «Allah adın zikr idelim evvelâ / Vâcib oldur cümle işde her kula».|Bir gece camide mevlid okundu. İmam Efendi kıbleye dönüp başladı: «Allah adın zikr idelim evvelâ / Vâcib oldur cümle işde her kula».
پیغمبرڭ آدی كچنجه هركس صلوات كتیردی. جماعتڭ بعضیسی آغلادی. علی ده بو سسدن چوق متأثر اولدی.|Peygamberin adı geçince herkes salavât getirdi. Cemâatin bazısı ağladı. Ali de bu sesten çok müteessir oldu.|Peygamber'in adı geçince herkes salavat getirdi. Cemaatin bazısı ağladı. Ali de bu sesten çok etkilendi.
ارتسی كون علی باباسنڭ دكانندن اسكی بر علمحال آلدی. ایلك صحیفه‌ده یازیلیدی: «اسلامڭ شرطی بشدر: كلمۀ شهادت، نماز، اوروج، زكات، حج.»|Ertesi gün Ali babasının dükkânından eski bir ilmihâl aldı. İlk sahîfede yazılıydı: «İslâmın şartı beştir: kelime-i şehâdet, namaz, oruç, zekât, hac.»|Ertesi gün Ali babasının dükkânından eski bir ilmihal aldı. İlk sayfada yazılıydı: «İslâm'ın şartı beştir: kelime-i şehadet, namaz, oruç, zekât, hac.»
صوكره طهارت بابی كلیوردی: آبدست و غسل. علی بونلری دقتله اوقودی. علی دده‌سنه صوردی: «فرض و سنت نه دیمك؟»|Sonra tahâret bâbı geliyordu: abdest ve gusül. Ali bunları dikkatle okudu. Ali dedesine sordu: «Farz ve sünnet ne demek?»|Sonra temizlik bölümü geliyordu: abdest ve gusül. Ali bunları dikkatle okudu. Ali dedesine sordu: «Farz ve sünnet ne demek?»
دده: «فرض الله‌ڭ قطعی امریدر. سنت پیغمبرمزڭ یولیدر. حلال ایزن ویریلن، حرام یاساق اولاندر. ایو ایشڭ ثوابی، فنا ایشڭ كناهی واردر» دیدی.|Dede: «Farz Allah'ın kat'î emridir. Sünnet Peygamberimizin yoludur. Helâl izin verilen, harâm yasak olandır. İyi işin sevâbı, fena işin günâhı vardır» dedi.|Dede: «Farz Allah'ın kesin emridir. Sünnet Peygamberimizin yoludur. Helal izin verilen, haram yasak olandır. İyi işin sevabı, kötü işin günahı vardır» dedi.
ننه ده اكلدی: «بونلری بیلمك ایمانی قوتلندیریر. امّا اڭ كوزلی، بیلدیكڭله عمل ایتمكدر.» علی علمحالی رفنه دكل، یاصدیغنڭ یاننه قویدی.|Nine de ekledi: «Bunları bilmek îmânı kuvvetlendirir. Ammâ en güzeli, bildiğinle amel etmektir.» Ali ilmihâli rafına değil, yastığının yanına koydu.|Nine de ekledi: «Bunları bilmek imanı kuvvetlendirir. Ama en güzeli, bildiğinle amel etmektir.» Ali ilmihali rafına değil, yastığının yanına koydu."""),
sorular=Q("""
دده ایله ننه نه زمان كلدیلر؟|Dede ile Nine ne zaman geldiler?|رمضانده|قیشده|بایرامده
جامعده نه اوقوندی؟|Câmide ne okundu?|مولد|غزته|دیوان
امام افندی هانكی یونه دوندی؟|İmâm Efendi hangi yöne döndü?|قبله‌یه|قاپی‌یه|جماعته
پیغمبرڭ آدی كچنجه نه كتیریلدی؟|Peygamberin adı geçince ne getirildi?|صلوات|زكات|كتاب
علی دكاندن نه آلدی؟|Ali dükkândan ne aldı?|بر علمحال|بر دیوان|بر غزته
دده‌یه كوره فرض نه‌در؟|Dedeye göre farz nedir?|الله‌ڭ قطعی امری|پیغمبرڭ یولی|یاساق
ننه‌یه كوره اڭ كوزلی نه‌در؟|Nineye göre en güzeli nedir?|بیلدیكڭله عمل ایتمك|چوق اوقومق|ازبرله‌مك"""),
ozet=dict(tr="Ramazanda Dede ve Nine İstanbul'a geldi; camide mevlid dinlediler; ertesi gün Ali bir ilmihal aldı ve dedesinden farz, sünnet, helal, haram kavramlarını öğrendi.",parca="علی جامعده مولد دیڭله‌دی و بر علمحال آلدی.".split(),sahte=["غزته","صاتدی"])))
yaz(U)
