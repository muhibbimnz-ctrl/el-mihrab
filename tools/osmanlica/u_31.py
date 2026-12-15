# Ünite 31 (Bölüm III, 9) — Müennes, Tesniye, Cem'-i Sâlim.
# Kaynaklar: İÜ AUZEF «Osmanlı Türkçesi» 6. ünite: müennes işaretleri — yuvarlak te (Osmanlıcada ه ile): كاتبه kâtibe, مدرسه, ملكیه, مدیره;
#  elif-i maksûre (بشری، فتوی); فعلی (كبری kübrâ); فعلاء (renk); semâî müennesler (شمس، قمر); kadın adları; ülke ve şehir adları.
#  Tesniye ان / ین: طرف → طرفین tarafeyn, حرم → حرمین Haremeyn, والد → والدین vâlideyn, ابوین ebeveyn, بلده → بلدتین.
#  Cem'-i müzekker sâlim ون/ین, Osmanlıcada ین yaygın: مؤمنین mü'minîn, مأمورین me'mûrîn, مفسرین, معلمین muallimîn.
#  Cem'-i müennes sâlim ات: وقوعات, تسلیمات, موجودات mevcûdât, محلات mahallât, زیارات, تجارات; sondaki ه/ة düşer (مكالمه → مكالمات).
#  Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-31",
giris=dict(baslik="Dişil, İkil, Çoğul",cumleler=C("""
عربیده كلمه‌لر مذكر یا مؤنث اولور.|Arabîde kelimeler müzekker ya müennes olur.|Arapçada kelimeler eril ya da dişil olur.
معلم ار، معلمه قادین اوكرتمندر.|Muallim er, muallime kadın öğretmendir.|Muallim erkek, muallime kadın öğretmendir.
ایكی شیء ایچون ین كتیریلیر: طرفین.|İki şey için yn getirilir: tarafeyn.|İki şey için -eyn getirilir: tarafeyn.
چوق ار ایچون ین، چوق شیء ایچون ات كلیر.|Çok er için în, çok şey için ât gelir.|Çok erkek için -în, çok şey için -ât gelir.
معلمین، موجودات بویله یاپیلمشدر.|Muallimîn, mevcûdât böyle yapılmıştır.
عائشه‌نڭ مكتبنه یڭی بر معلمه كلدی.|Ayşe'nin mektebine yeni bir muallime geldi.|Ayşe'nin okuluna yeni bir kadın öğretmen geldi.""")),
gramer=dict(baslik="Müennes, Tesniye, Cem'-i Sâlim",
aciklama="<p><b>Müennes (dişil):</b> Arapçada en sık müennes işareti yuvarlak tedir; Osmanlıcada <span class='fa'>ه</span> ile yazılır: <span class='fa'>معلم</span> → <span class='fa'>معلمه</span> muallime, <span class='fa'>كاتب</span> → <span class='fa'>كاتبه</span> kâtibe, <span class='fa'>ملك</span> → <span class='fa'>ملكه</span> melike. Elif-i maksûre (<span class='fa'>كبری</span> kübrâ) de müennes işaretidir. İşareti olmayan müennesler de vardır (semâî): <span class='fa'>شمس</span>, kadın adları, şehir adları.</p><p><b>Tesniye (ikil):</b> Sona <span class='fa'>ان</span> ya da <span class='fa'>ین</span> getirilir; Osmanlıcada çoğu zaman <span class='fa'>ین</span> (-eyn) kullanılır: <span class='fa'>طرفین</span> tarafeyn (iki taraf), <span class='fa'>والدین</span> vâlideyn (anne ve baba), <span class='fa'>حرمین</span> Haremeyn (Mekke ve Medine), <span class='fa'>ابوین</span> ebeveyn.</p><p><b>Cem'-i müzekker sâlim:</b> Erkekler için sona <span class='fa'>ون</span> ya da <span class='fa'>ین</span>; Osmanlıcada <span class='fa'>ین</span> (-în) yaygındır: <span class='fa'>معلمین</span> muallimîn, <span class='fa'>مأمورین</span> me'mûrîn.</p><p><b>Cem'-i müennes sâlim:</b> Sona <span class='fa'>ات</span> (-ât) gelir; sondaki <span class='fa'>ه</span> düşer: <span class='fa'>معلمه</span> → <span class='fa'>معلمات</span>, <span class='fa'>كلمه</span> → <span class='fa'>كلمات</span>, <span class='fa'>حركه</span> → <span class='fa'>حركات</span>. Osmanlıcada eşya ve kavramların çokluğunda da çok kullanılır: <span class='fa'>موجودات</span>, <span class='fa'>معلومات</span>.</p>",
tablolar=[dict(baslik="Ekler",satirlar=[["Çeşit","Ek","Örnek"],["müennes","ـه","معلمه muallime"],["tesniye","ـین (ـان)","طرفین tarafeyn"],["cem'-i müzekker","ـین (ـون)","معلمین muallimîn"],["cem'-i müennes","ـات","كلمات kelimât"]]),
 dict(baslik="Bir kelimenin hâlleri",satirlar=[["Tekil","İkil","Çoğul"],["معلم","معلمین (-eyn)","معلمین (-în)"],["والد","والدین","—"],["كلمه","—","كلمات"],["حیوان","—","حیوانات"]])],
kartBaslik="Yeni bilgiler (dokun, dinle)",
kartlar=[["ـه","müennes","muallime"],["ـین","ikil: -eyn","tarafeyn"],["ـین","çoğul: -în","muallimîn"],["ـات","çoğul: -ât","kelimât"],["والدین","anne ve baba","vâlideyn"],["حرمین","Mekke ve Medine","Haremeyn"]],
notlar=["<b>Aynı yazı, iki okunuş:</b> <span class='fa'>معلمین</span> ikil olursa muallimeyn, çoğul olursa muallimîn okunur. Osmanlıca metinlerde çoğul anlamı çok daha sıktır.","<b>Türkçe çokluk ekiyle karışmaz:</b> Arapça kelime Türkçe <span class='fa'>ـلر</span> da alabilir: <span class='fa'>معلملر</span>."],
ornekler=C("""
معلمه|muallime|
كاتبه|kâtibe|
طرفین|tarafeyn|
والدین|vâlideyn|
حرمین|Haremeyn|
معلمین|muallimîn|
حاضرین|hâzırîn|
موجودات|mevcûdât|
كلمات|kelimât|
حیوانات|hayvânât|""")),
bosluk=bosluk("""
قادین اوكرتمنه ___ دینیر.|معلمه|معلمات|معلمین|Kadın öğretmene muallime denir.
آنا ایله بابایه ___ دینیر.|والدین|والده|والد|Ana ile babaya vâlideyn denir.
ایكی طرفه ___ دینیر.|طرفین|اطراف|طرفات|İki tarafa tarafeyn denir.
مكه ایله مدینه‌یه ___ دینیر.|حرمین|حرم|محرم|Mekke ile Medine'ye Haremeyn denir.
مجلسده بولونانلره ___ دینیر.|حاضرین|حاضرات|حضور|Mecliste bulunanlara hâzırîn denir.
كلمه‌نڭ چوقلغی ___ در.|كلمات|كلمین|كلم|Kelimenin çokluğu kelimâttır.
حركه‌نڭ چوقلغی ___ در.|حركات|حركین|محرك|Harekenin çokluğu harekâttır.
بیتكیلره ___ دینیر.|نباتات|حیوانات|مخلوقات|Bitkilere nebâtât denir."""),
secim=secim("""
كاتبه|كاتبات|Tek kadın kâtip: ـه.|«Kâtibe» hangisi?
ملكه|ملوك|Kraliçe: müennes ـه.|«Melike» hangisi?
ابوین|آبا|Anne ve baba: tesniye.|«Ebeveyn» hangisi?
مأمورین|مأمورات|Erkek memurlar: ـین.|«Me'mûrîn» hangisi?
مسلمین|مسلمات|Müslüman erkekler: ـین.|«Müslimîn» hangisi?
مؤمنات|مؤمنین|İnanan kadınlar: ـات.|«Mü'minât» hangisi?
محلات|محلین|Yerler, mahalleler: ـات.|«Mahallât» hangisi?
مخلوقات|مخلوقین|Yaratılmışlar: ـات.|«Mahlûkât» hangisi?"""),
diyaloglar=[dict(baslik="Yeni Muallime",durum="Akşam yemeğinde Ayşe okuldaki yeni hanım öğretmeni anlatıyor.",kisiler={"Ayşe":2,"Fatma Hanım":4,"Ali":1},satirlar=D("""
Ayşe|آنه، مكتبه یڭی بر معلمه كلدی!|Anne, mektebe yeni bir muallime geldi!
Fatma Hanım|نه كوزل. ناصل بر خانم؟|Ne güzel. Nasıl bir hanım?
Ayşe|چوق ایو. والدینمزی سلاملادی.|Çok iyi. Vâlideynimizi selâmladı.|Çok iyi. Annemizle babamızı selamladı.
Ali|والدین ایكی كیشیدر، آنه ایله بابا.|Vâlideyn iki kişidir, anne ile baba.
Fatma Hanım|اوت، بو بر تثنیه‌در. طرفین ده اویله.|Evet, bu bir tesniyedir. Tarafeyn de öyle.
Ayşe|معلمه بزه حیوانات و نباتات اوكرتدی.|Muallime bize hayvânât ve nebâtât öğretti.|Hanım öğretmen bize hayvanları ve bitkileri öğretti.
Ali|ایكیسی ده ات ایله: جمع مؤنث سالم!|İkisi de ât ile: cem'-i müennes sâlim!
Fatma Hanım|سن ده خواجه‌لره بڭزه‌یورسڭ.|Sen de hocalara benziyorsun.
Ali|یارین بزم مكتبده معلمین اجتماعی وار.|Yarın bizim mektepte muallimîn ictimâ'ı var.|Yarın bizim okulda öğretmenler toplantısı var.
Ayşe|معلمین نه دیمك؟|Muallimîn ne demek?
Ali|معلملر؛ ین چوقلق بیلدیریر.|Muallimler; în çokluk bildirir.|Öğretmenler; -în çokluk bildirir.
Fatma Hanım|هایدی، شیمدی یمكلر صوغومادن ییه‌لم.|Haydi, şimdi yemekler soğumadan yiyelim."""))],
esle=esle("""
معلمه|قادین اوكرتمن
والدین|آنه ایله بابا
طرفین|ایكی طرف
معلمین|اوكرتمنلر
كلمات|كلمه‌لر
نباتات|بیتكیلر"""),
okuma=dict(baslik="مؤنث، تثنیه، جمع سالم",baslikTr="Müennes, Tesniye, Cem'-i Sâlim",paragraflar=P("""
عربیده مؤنث كلمه‌لرڭ چوغی ة ایله بیتر. عثمانلیجه‌ده بو ة ه ایله یازیلیر: معلمه، كاتبه، ملكه.|Arabîde müennes kelimelerin çoğu te ile biter. Osmanlıcada bu te he ile yazılır: muallime, kâtibe, melike.|Arapçada dişil kelimelerin çoğu yuvarlak te ile biter. Osmanlıcada bu te he ile yazılır: muallime, kâtibe, melike.
ایكی شیء ایچون كلمه‌نڭ صوڭنه ین كتیریلیر: طرفین، والدین، حرمین، ابوین. بوڭا تثنیه دینیر.|İki şey için kelimenin sonuna yn getirilir: tarafeyn, vâlideyn, Haremeyn, ebeveyn. Buna tesniye denir.|İki şey için kelimenin sonuna -eyn getirilir: tarafeyn, vâlideyn, Haremeyn, ebeveyn. Buna tesniye denir.
چوق ار ایچون ین كلیر: معلمین، مأمورین، مسلمین. چوق قادین و چوق شیء ایچون ات كلیر: مؤمنات، كلمات، موجودات، معلومات.|Çok er için în gelir: muallimîn, me'mûrîn, müslimîn. Çok kadın ve çok şey için ât gelir: mü'minât, kelimât, mevcûdât, ma'lûmât.|Çok erkek için -în gelir: muallimîn, me'mûrîn, müslimîn. Çok kadın ve çok şey için -ât gelir: mü'minât, kelimât, mevcûdât, ma'lûmât."""),
sorular=Q("""
عثمانلیجه‌ده ة ناصل یازیلیر؟|Osmanlıcada yuvarlak te nasıl yazılır?|ه ایله|ی ایله|و ایله
ایكی شیء ایچون صوڭه نه كتیریلیر؟|İki şey için sona ne getirilir?|ین|ات|لر
حرمین نه دیمكدر؟|Haremeyn ne demektir?|مكه ایله مدینه|ایكی شهر قاپیسی|بر مسجد
معلمین نه دیمكدر؟|Muallimîn ne demektir?|معلملر|بر معلمه|معلم
كلماتڭ تكی نه‌در؟|Kelimâtın teki nedir?|كلمه|كلام|متكلم""")),
kur=kur("""
Yeni bir muallime geldi.|یڭی بر معلمه كلدی.|معلمین اسكی
Vâlideyn anne ile babadır.|والدین آنه ایله بابادر.|طرفین قارداش
Kelimâtı öğrendik.|كلماتی اوكرندك.|حركاتی اونوتدق
Muallimîn ictimâ' etti.|معلمین اجتماع ایتدی.|مأمورین كیتدی"""),
kelimeler=kelime("""
معلمه|muallime|kadın öğretmen|isim|Arapça|قادین اوكرتمن|kadın öğretmen|یڭی بر معلمه كلدی.|Yeni bir muallime geldi.|Yeni bir kadın öğretmen geldi.|معلمه
كاتبه|kâtibe|kadın kâtip|isim|Arapça|یازی یازان قادین|yazı yazan kadın|مكتبڭ كاتبه‌سی.|Mektebin kâtibesi.|Okulun kadın kâtibi.|كاتبه كاتبه‌سی
ملكه|melike|kraliçe|isim|Arapça|قادین حكمدار|kadın hükümdar|ماصالده بر ملكه.|Masalda bir melike.|Masalda bir kraliçe.|ملكه
طرفین|tarafeyn|iki taraf|isim|Arapça|ایكی طرف|iki taraf|طرفین راضی اولدی.|Tarafeyn râzı oldu.|İki taraf razı oldu.|طرفین
والدین|vâlideyn|anne ve baba|isim|Arapça|آنه ایله بابا|anne ile baba|والدینمزی سلاملادی.|Vâlideynimizi selâmladı.|Annemizle babamızı selamladı.|والدین والدینمزی
حرمین|Haremeyn|Mekke ve Medine|isim|Arapça|مكه ایله مدینه|Mekke ile Medine|دده حرمینی زیارت ایتدی.|Dede Haremeyni ziyâret etti.|Dede Mekke ve Medine'yi ziyaret etti.|حرمین حرمینی
ابوین|ebeveyn|anne ve baba|isim|Arapça|آنه ایله بابا|anne ile baba|ابوینه حرمت لازم.|Ebeveyne hürmet lâzım.|Anne babaya saygı gerekir.|ابوین ابوینه
مأمورین|me'mûrîn|memurlar|isim|Arapça|مأمورلر|memurlar|مأمورین كلدی.|Me'mûrîn geldi.|Memurlar geldi.|مأمورین
معلمین|muallimîn|öğretmenler|isim|Arapça|معلملر|muallimler|معلمین اجتماعی.|Muallimîn ictimâ'ı.|Öğretmenler toplantısı.|معلمین
حاضرین|hâzırîn|orada bulunanlar|isim|Arapça|حاضر اولانلر|hâzır olanlar|حاضرینه تشكر ایتدی.|Hâzırîne teşekkür etti.|Orada bulunanlara teşekkür etti.|حاضرین حاضرینه
مسلمین|müslimîn|Müslümanlar|isim|Arapça|مسلمانلر|Müslümanlar|مسلمین ایچون دعا.|Müslimîn için duâ.|Müslümanlar için dua.|مسلمین
مؤمنات|mü'minât|inanan kadınlar|isim|Arapça|ایمانلی قادینلر|imanlı kadınlar|مؤمنات و مؤمنین.|Mü'minât ve mü'minîn.|İnanan kadınlar ve erkekler.|مؤمنات
موجودات|mevcûdât|var olanlar|isim|Arapça|وار اولان شیلر|var olan şeyler|موجوداتڭ هپسی.|Mevcûdâtın hepsi.|Var olanların hepsi.|موجودات موجوداتڭ
محلات|mahallât|yerler, mahalleler|isim|Arapça|یرلر|yerler|محلاتده‌كی دكانلر.|Mahallâtdaki dükkânlar.|Mahallelerdeki dükkânlar.|محلات
معلومات|ma'lûmât|bilgiler|isim|Arapça|بیلكیلر|bilgiler|چوق معلومات ویردی.|Çok ma'lûmât verdi.|Çok bilgi verdi.|معلومات
مخلوقات|mahlûkât|yaratılmışlar|isim|Arapça|یاراتیلمش شیلر|yaratılmış şeyler|بوتون مخلوقات.|Bütün mahlûkât.|Bütün yaratılmışlar.|مخلوقات مخلوقاتنه
حیوانات|hayvânât|hayvanlar|isim|Arapça|حیوانلر|hayvanlar|حیوانات و نباتات.|Hayvânât ve nebâtât.|Hayvanlar ve bitkiler.|حیوانات
نباتات|nebâtât|bitkiler|isim|Arapça|بیتكیلر|bitkiler|نباتات درسی.|Nebâtât dersi.|Bitkiler dersi.|نباتات
كلمات|kelimât|kelimeler|isim|Arapça|كلمه‌لر|kelimeler|یڭی كلمات.|Yeni kelimât.|Yeni kelimeler.|كلمات كلماتی
حركات|harekât|hareketler; harekeler|isim|Arapça|حركه‌لر|harekeler|حركاتی اونوتمه.|Harekâtı unutma.|Harekeleri unutma.|حركات حركاتی"""),
hikaye=dict(baslik="عائشه‌نڭ معلمه‌سی",baslikTr="Ayşe'nin Hanım Öğretmeni",paragraflar=P("""
عائشه‌نڭ مكتبنه یڭی بر معلمه كلدی. ایلك كون مكتبڭ كاتبه‌سی اونی صنفه كتیردی و حاضرینه طانیتدی.|Ayşe'nin mektebine yeni bir muallime geldi. İlk gün mektebin kâtibesi onu sınıfa getirdi ve hâzırîne tanıttı.|Ayşe'nin okuluna yeni bir kadın öğretmen geldi. İlk gün okulun kadın kâtibi onu sınıfa getirdi ve orada bulunanlara tanıttı.
معلمه خانم ایلك درسده حیوانات و نباتات آڭلاتدی: «الله‌ڭ بوتون مخلوقاتنه باقڭ؛ موجوداتڭ هر بیری بر نعمتدر.»|Muallime Hanım ilk derste hayvânât ve nebâtât anlattı: «Allah'ın bütün mahlûkâtına bakın; mevcûdâtın her biri bir nimettir.»|Hanım öğretmen ilk derste hayvanları ve bitkileri anlattı: «Allah'ın bütün yarattıklarına bakın; var olanların her biri bir nimettir.»
صوكره بر ماصال اوقودی: بر ملكه فقیر بر قیزه یاردیم ایدر، و طرفین بیرر دوست اولور.|Sonra bir masal okudu: Bir melike fakîr bir kıza yardım eder, ve tarafeyn birer dost olur.|Sonra bir masal okudu: Bir kraliçe yoksul bir kıza yardım eder ve iki taraf dost olur.
آقشام عائشه بونلری آنه‌سنه آڭلاتدی. «معلمه خانم والدینمزی سلاملادی» دیدی. علی: «ابوینه حرمت لازم؛ معلمه خانم ایو بر خانم» دیدی.|Akşam Ayşe bunları annesine anlattı. «Muallime Hanım vâlideynimizi selâmladı» dedi. Ali: «Ebeveyne hürmet lâzım; Muallime Hanım iyi bir hanım» dedi.|Akşam Ayşe bunları annesine anlattı. «Hanım öğretmen annemizle babamızı selamladı» dedi. Ali: «Anne babaya saygı gerekir; hanım öğretmen iyi bir hanım» dedi.
علی ده كندی درسنی سویله‌دی: «بوكون خواجه افندی جمع سالمی اوكرتدی: معلمین، مأمورین، مسلمین؛ مؤمنات، كلمات، حركات، محلات، معلومات.»|Ali de kendi dersini söyledi: «Bugün Hoca Efendi cem'-i sâlimi öğretti: muallimîn, me'mûrîn, müslimîn; mü'minât, kelimât, harekât, mahallât, ma'lûmât.»
یمكدن صوكره دده‌نڭ مكتوبی اوقوندی. دده یازمشدی: «بو ییل الله نصیب ایدرسه حرمینی زیارت ایده‌جكم؛ مكه ایله مدینه‌یی.»|Yemekten sonra Dedenin mektûbu okundu. Dede yazmıştı: «Bu yıl Allah nasîb ederse Haremeyni ziyâret edeceğim; Mekke ile Medine'yi.»|Yemekten sonra Dede'nin mektubu okundu. Dede yazmıştı: «Bu yıl Allah nasip ederse Mekke ve Medine'yi ziyaret edeceğim.»
عائشه صوردی: «حرمین نه دیمك؟» علی كولدی: «ایكی حرم؛ بو بر تثنیه‌در. طرفین، والدین كبی.»|Ayşe sordu: «Haremeyn ne demek?» Ali güldü: «İki harem; bu bir tesniyedir. Tarafeyn, vâlideyn gibi.»|Ayşe sordu: «Haremeyn ne demek?» Ali güldü: «İki harem; bu bir ikildir. Tarafeyn, vâlideyn gibi.»"""),
sorular=Q("""
عائشه‌نڭ مكتبنه كیم كلدی؟|Ayşe'nin mektebine kim geldi?|یڭی بر معلمه|یڭی بر معلم|بر ملكه
معلمه‌یی صنفه كیم كتیردی؟|Muallimeyi sınıfa kim getirdi?|كاتبه|عائشه|علی
معلمه خانم نه آڭلاتدی؟|Muallime Hanım ne anlattı?|حیوانات و نباتات|حركات|حرمین
ماصالده ملكه كیمه یاردیم ایدر؟|Masalda melike kime yardım eder?|فقیر بر قیزه|بر سیاحه|بر تاجره
علی‌یه كوره ابوینه نه لازم؟|Ali'ye göre ebeveyne ne lâzım?|حرمت|هدیه|مكتوب
دده نره‌یی زیارت ایده‌جك؟|Dede nereyi ziyâret edecek?|حرمینی|استانبولی|قونیه‌یی
حرمین نه‌در؟|Haremeyn nedir?|تثنیه|جمع|مؤنث"""),
ozet=dict(tr="Ayşe'nin okuluna yeni bir muallime geldi ve hayvânât ile nebâtâtı anlattı; akşam Ali cem'-i sâlimi, Dede'nin mektubu da Haremeyni anlattı.",parca="عائشه‌نڭ مكتبنه یڭی بر معلمه كلدی.".split(),sahte=["معلمین","حرمین"])))
yaz(U)
