# Ünite 13 (Bölüm II, 4) — İyelik Ekleri. Kaide kaynağı: İÜ AUZEF «Osmanlı Türkçesi» ders kitabı
# (kevserhavuzu.com/documents/1-osmanli-turkcesi-185.pdf: ماصه م، ماصه ك، ماصه سی، ماصه مز، ماصه كز، ماصه لری;
# ünsüzden sonra aradaki ünlü yazılmaz; 3. kişiden sonra ünlüyle başlayan hâl ekinde n girer, ı/i yazılmaz: قلمنی؛
# bitişmeyen harften sonra ی yazılır: دفترینی، كتابلرینی). Metinler özgün. Yazılırken ~ = ZWNJ.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-13",
giris=dict(baslik="Dedemin Bahçesi",cumleler=C("""
دده‌مڭ باغچه‌سی بویوك.|Dedemin bahçesi büyük.
باغچه‌نڭ آغاجلری یشیل.|Bahçenin ağaçları yeşil.
آیشه‌نڭ سپتی میوه ایله طولو.|Ayşe'nin sepeti meyve ile dolu.
دده علی‌یه: «اوغلم، كل!» دیدی.|Dede Ali'ye: «Oğlum, gel!» dedi.
«باغچه‌ڭز نه كوزل!» دیدك.|«Bahçeniz ne güzel!» dedik.""")),
gramer=dict(baslik="İyelik Ekleri: -ım, -ın, -ı, -ımız, -ınız, -ları",
aciklama="<p>«Benim kitabım, senin kitabın…» derken kelimeye gelen eklere <b>iyelik ekleri</b> denir.</p><p><b>Kaide 1 — Ünlüden sonra:</b> Ek doğrudan gelir: <span class='fa'>ماصه‌م</span> «masam», <span class='fa'>ماصه‌ڭ</span> «masan», <span class='fa'>ماصه‌سی</span> «masası», <span class='fa'>ماصه‌مز</span> «masamız», <span class='fa'>ماصه‌ڭز</span> «masanız», <span class='fa'>ماصه‌لری</span> «masaları».</p><p><b>Kaide 2 — Ünsüzden sonra:</b> Araya giren ı, i, u, ü <b>yazılmaz</b>: <span class='fa'>كتابم</span> «kitabım», <span class='fa'>كتابڭ</span> «kitabın», <span class='fa'>كتابمز</span> «kitabımız». 3. kişide yalnız <span class='fa'>ـی</span>: <span class='fa'>كتابی</span> «kitabı».</p><p><b>Kaide 3 — Sağır kef:</b> «-ın» ve «-ınız» eklerindeki n, ilgi ekindeki gibi <span class='fa'>ڭ</span> ile yazılır. Bu yüzden <span class='fa'>كتابڭ</span> hem «(senin) kitabın» hem «kitabın (kapağı)» okunabilir; cümleden anlaşılır.</p><p><b>Kaide 4 — 3. kişiden sonra hâl eki:</b> Araya <b>n</b> girer, ı/i yazılmaz: <span class='fa'>باغچه‌سنده</span> «bahçesinde», <span class='fa'>قلمنی</span> «kalemini». Kelime bitişmeyen bir harfle (ر، د، و…) bitiyorsa i yazılır: <span class='fa'>دفترینی</span> «defterini», <span class='fa'>كتابلرینی</span> «kitaplarını».</p>",
tablolar=[dict(baslik="Ünlüyle biten kelime: masa",satirlar=[["Kişi","Yazılış","Okunuşu"],["benim","ماصه‌م","masam"],["senin","ماصه‌ڭ","masan"],["onun","ماصه‌سی","masası"],["bizim","ماصه‌مز","masamız"],["sizin","ماصه‌ڭز","masanız"],["onların","ماصه‌لری","masaları"]]),
 dict(baslik="Ünsüzle biten kelime: kitap",satirlar=[["Kişi","Yazılış","Okunuşu"],["benim","كتابم","kitabım"],["senin","كتابڭ","kitabın"],["onun","كتابی","kitabı"],["bizim","كتابمز","kitabımız"],["sizin","كتابڭز","kitabınız"],["onların","كتابلری","kitapları"]]),
 dict(baslik="3. kişiden sonra hâl eki",satirlar=[["Yazılış","Okunuşu","Not"],["باغچه‌سنده","bahçesinde","n girer"],["باغچه‌سنی","bahçesini","n girer, ı yazılmaz"],["قلمنی","kalemini","i yazılmaz"],["دفترینی","defterini","ر bitişmez, i yazılır"],["كتابلرینی","kitaplarını","ر bitişmez, ı yazılır"]])],
kartBaslik="Altı iyelik eki (dokun, dinle)",
kartlar=[["ـم","benim: -m, -ım","kitabım"],["ـڭ","senin: -n, -ın","kitabın"],["ـی / ـسی","onun: -ı, -sı","kitabı"],["ـمز","bizim: -mız","kitabımız"],["ـڭز","sizin: -nız","kitabınız"],["ـلری","onların: -ları","kitapları"]],
notlar=["<b>İki ekin yan yana gelişi:</b> <span class='fa'>دده‌مڭ باغچه‌سی</span> «dedemin bahçesi»: önce iyelik (ـم), sonra ilgi (ـڭ).","<b>Çokluktan sonra:</b> <span class='fa'>چیچكلرم</span> «çiçeklerim», <span class='fa'>چیچكلرڭ</span> «çiçeklerin», <span class='fa'>چیچكلری</span> «çiçekleri».","<b>K yumuşaması yazıda görünmez:</b> «erik» → «eriğimiz» yine <span class='fa'>اریكمز</span>; «ağaç» → «ağacı» <span class='fa'>آغاجی</span>."],
ornekler=C("""
ماصه‌م|masam|
ماصه‌سی|masası|
كتابم|kitabım|
كتابڭ|kitabın|
كتابمز|kitabımız|
كتابڭز|kitabınız|
كتابلری|kitapları|
باغچه‌سنده|bahçesinde|
دده‌مڭ باغچه‌سی بویوك.|Dedemin bahçesi büyük.
علی دفترینی اونوتدی.|Ali defterini unuttu.""")),
bosluk=bosluk("""
دده‌مڭ ___ بویوك.|باغچه‌سی|باغچه‌سنی|باغچه‌ده|Dedemin bahçesi büyük.
«___ نه كوزل!»|باغچه‌ڭز|باغچه‌ڭزی|باغچه‌لر|«Bahçeniz ne güzel!»
آیشه‌نڭ ___ طولو.|سپتی|سپتم|سپتده|Ayşe'nin sepeti dolu.
بن ___ صولادم.|چیچكلرمی|چیچكلرمز|چیچكلری|Ben çiçeklerimi suladım.
دده ___ بر اریك آغاجی دیكدی.|باغچه‌سنه|باغچه‌سینه|باغچه‌سنی|Dede bahçesine bir erik ağacı dikti.
علی ___ اونوتدی.|دفترینی|دفترنی|دفترده|Ali defterini unuttu.
«بو بزم ___.»|اریكمز|اریكلرم|اریكڭ|«Bu bizim eriğimiz.»
چوجوقلر ___ قوشدیلر.|دده‌لرینه|دده‌لرنه|دده‌سیده|Çocuklar dedelerine koştular."""),
secim=secim("""
كتابم|كتابیم|Ünsüzden sonra araya giren ı yazılmaz.|«Kitabım» hangisi?
ماصه‌سی|ماصه‌ی|Ünlüyle biten kelimede 3. kişi eki ـسی olur.|«Masası» hangisi?
كتابی|كتابسی|Ünsüzden sonra 3. kişi eki yalnız ـی'dir.|«Kitabı (onun)» hangisi?
ماصه‌ڭز|ماصه‌نز|«-nız» eki sağır kef ile yazılır.|«Masanız» hangisi?
كتابلری|كتابی لر|«-ları» eki bitişik ـلری yazılır.|«Kitapları (onların)» hangisi?
قلمنی|قلمینی|3. kişiden sonra n gelir, i yazılmaz.|«Kalemini» hangisi?
دفترینی|دفترنی|ر bitişmediği için i yazılır.|«Defterini» hangisi?
باغچه‌سنده|باغچه‌ده‌سی|3. kişi ekinden sonra hâl eki n ile gelir.|«Bahçesinde» hangisi?"""),
diyaloglar=[dict(baslik="Dedenin Bahçesinde",durum="Köyde bir yaz sabahı; Dede, Ali ile Ayşe'yi bahçesini gezdiriyor.",kisiler={"Dede":3,"Ali":1,"Ayşe":2},satirlar=D("""
Dede|كلڭ یاوروملر، باغچه‌مزی كوره‌لم.|Gelin yavrularım, bahçemizi görelim.
Ali|دده، بو آغاجڭ آدی نه؟|Dede, bu ağacın adı ne?
Dede|بو اریك آغاجی. میوه‌لری هنوز یشیل.|Bu erik ağacı. Meyveleri henüz yeşil.
Ayşe|دده، شو بویوك آغاج نه؟|Dede, şu büyük ağaç ne?
Dede|او جویز آغاجی. كولكه‌سی چوق كنیش.|O ceviz ağacı. Gölgesi çok geniş.
Ali|بنم چیچكلرم نره‌ده؟|Benim çiçeklerim nerede?
Dede|شوراده. سنڭ چیچكلرڭ صو ایستیور.|Şurada. Senin çiçeklerin su istiyor.
Ali|بن اونلری هر صباح صولارم.|Ben onları her sabah sularım.
Ayşe|دده، قاوونلرڭز ده اولغون می؟|Dede, kavunlarınız da olgun mu?
Dede|بعضیلری اولغون. بر دانه‌سنی قوپاره‌لم.|Bazıları olgun. Bir tanesini koparalım.
Ali|یاشاسین! قاوونڭ قوقوسی نه كوزل!|Yaşasın! Kavunun kokusu ne güzel!
Ayşe|دده‌مزڭ باغچه‌سی دنیانڭ اڭ كوزل باغچه‌سی!|Dedemizin bahçesi dünyanın en güzel bahçesi!"""))],
esle=esle("""
آغاجڭ آدی نه؟|اریك آغاجی.
جویزڭ كولكه‌سی ناصل؟|چوق كنیش.
علی‌نڭ چیچكلری نه ایستیور؟|صو ایستیور.
علی چیچكلرینی نه وقت صولار؟|هر صباح.
قاوونلرڭ هپسی اولغون می؟|بعضیلری اولغون.
بو كیمڭ باغچه‌سی؟|دده‌نڭ باغچه‌سی."""),
okuma=dict(baslik="ایالق اكلری",baslikTr="İyelik Ekleri",paragraflar=P("""
«بنم كتابم»، «سنڭ كتابڭ»، «اونڭ كتابی» دیرز. بو اكلره ایالق اكلری دینیر.|«Benim kitabım», «senin kitabın», «onun kitabı» deriz. Bu eklere iyelik ekleri denir.
سسلی ایله بیتن كلمه‌یه اك دوغرودن كلیر: ماصه‌م، ماصه‌سی. سسسزدن صوكره آراده‌كی سس یازیلماز: كتابم، كتابمز.|Sesli ile biten kelimeye ek doğrudan gelir: masam, masası. Sessizden sonra aradaki ses yazılmaz: kitabım, kitabımız.
اوچنجی شخص اكندن صوكره حال اكی كلیرسه آرایه «ن» كیریر: باغچه‌سنده، قلمنی. «ر» بیتیشمدیكی ایچون «دفترینی» یازیلیر.|Üçüncü şahıs ekinden sonra hâl eki gelirse araya «n» girer: bahçesinde, kalemini. «R» bitişmediği için «defterini» yazılır."""),
sorular=Q("""
«كتابم» كلمه‌سنده هانكی اك وار؟|«Kitabım» kelimesinde hangi ek var?|بنم ایالق اكی|سنڭ ایالق اكی|ایلكی اكی
«ماصه» كلمه‌سنه «اونڭ» اكی ناصل كلیر؟|«Masa» kelimesine «onun» eki nasıl gelir?|ماصه‌سی|ماصه‌ی|ماصه‌م
«كتابمز» ده آراده‌كی سس یازیلیر می؟|«Kitabımız»da aradaki ses yazılır mı?|یازیلماز|یازیلیر|ایكی دفعه یازیلیر
«باغچه‌سنده» كلمه‌سنده آرایه هانكی حرف كیرمش؟|«Bahçesinde» kelimesinde araya hangi harf girmiş?|ن|م|ی
«دفترینی» ده نیچون «ی» یازیلیر؟|«Defterini»de niçin «y» yazılır?|«ر» بیتیشمدیكی ایچون|كلمه اوزون اولدیغی ایچون|«ك» اولدیغی ایچون""")),
kur=kur("""
Dedemin bahçesi büyük.|دده‌مڭ باغچه‌سی بویوك.|باغچه‌لر كوچك
Bahçenin ağaçları yeşil.|باغچه‌نڭ آغاجلری یشیل.|آغاجم قره
Ayşe'nin sepeti meyve ile dolu.|آیشه‌نڭ سپتی میوه ایله طولو.|سپتم بوش
Ali defterini unuttu.|علی دفترینی اونوتدی.|دفترنی بولدی"""),
kelimeler=kelime("""
باغچه|bahçe|bahçe|isim|Farsça|آغاج و چیچك اكیلن یر|ağaç ve çiçek ekilen yer|دده‌مڭ باغچه‌سی بویوك.|Dedemin bahçesi büyük.||باغچه باغچه‌سی باغچه‌سنه باغچه‌نڭ باغچه‌مزڭ
چیچك|çiçek|çiçek|isim|Türkçe|بیتكینڭ رنكلی و قوقولی پارچه‌سی|bitkinin renkli ve kokulu parçası|علی‌نڭ چیچكلری صو ایستیور.|Ali'nin çiçekleri su istiyor.||چیچك چیچكلری چیچكلرڭ چیچكلرینی
یاپراق|yaprak|yaprak|isim|Türkçe|آغاجڭ دالنده بیتن یشیل پارچه|ağacın dalında biten yeşil parça|جویزڭ یاپراقلری یشیل.|Cevizin yaprakları yeşil.||یاپراق یاپراقلری
دال|dal|dal|isim|Türkçe|آغاجڭ كوده‌سندن چیقان قولی|ağacın gövdesinden çıkan kolu|دوت آغاجنڭ داللری میوه‌لی ایدی.|Dut ağacının dalları meyveli idi.||دال داللری
میوه|meyve|meyve|isim|Farsça|آغاجده بیتن و یینن شی|ağaçta biten ve yenen şey|آیشه‌نڭ سپتی میوه ایله طولو.|Ayşe'nin sepeti meyve ile dolu.||میوه میوه‌لری میوه‌لی
اریك|erik|erik|isim|Türkçe|اكشیجه، یووارلاق بر میوه|ekşice, yuvarlak bir meyve|اریكلر هنوز یشیل ایدی.|Erikler henüz yeşil idi.||اریك اریكلر
جویز|ceviz|ceviz|isim|Arapça|قابوغی سرت، ایچی یاغلی بر میوه|kabuğu sert, içi yağlı bir meyve|جویزڭ كولكه‌سنده اوطوردیلر.|Cevizin gölgesinde oturdular.||جویز جویزڭ
دوت|dut|dut|isim|Farsça|اوفاق، یوموشاق و طاتلی بر میوه|ufak, yumuşak ve tatlı bir meyve|آیشه دوتلری سپتنه طوپلادی.|Ayşe dutları sepetine topladı.||دوت دوتلری
قاوون|kavun|kavun|isim|Türkçe|صاری، قوقولی و طاتلی بر میوه|sarı, kokulu ve tatlı bir meyve|قاوونڭ قوقوسی نه كوزل!|Kavunun kokusu ne güzel!||قاوون قاوونڭ قاوونلر قاوونی
قارپوز|karpuz|karpuz|isim|Farsça|ایچی قیرمزی، صولی و بویوك بر میوه|içi kırmızı, sulu ve büyük bir meyve|ننه‌لری قارپوزی كسدی.|Nineleri karpuzu kesti.||قارپوز قارپوزلر قارپوزی
خیار|hıyar|salatalık|isim|Farsça|یشیل و اوزون بر سبزه|yeşil ve uzun bir sebze|بوستانده خیارلر واردی.|Bostanda hıyarlar vardı.||خیار خیارلر
آری|arı|arı|isim|Türkçe|بال یاپان اوچان بوجك|bal yapan uçan böcek|آریلر چیچكلرڭ اوستنده اوچیوردی.|Arılar çiçeklerin üstünde uçuyordu.||آری آریلر
كولكه|gölge|gölge|isim|Türkçe|كونشڭ دوشمدیكی سرین یر|güneşin düşmediği serin yer|كولكه‌سی چوق كنیش.|Gölgesi çok geniş.||كولكه كولكه‌سی كولكه‌سنده
یشیل|yeşil|yeşil|sıfat|Türkçe|یاپراقلرڭ رنكی|yaprakların rengi|میوه‌لری هنوز یشیل.|Meyveleri henüz yeşil.||یشیل
اولغون|olgun|olgun|sıfat|Türkçe|ییمكه حاضر اولان|yemeğe hazır olan|بعضیلری اولغون.|Bazıları olgun.||اولغون
كنیش|geniş|geniş|sıfat|Türkçe|طار اولمایان|dar olmayan|باغچه‌سی چوق كنیش ایدی.|Bahçesi çok geniş idi.||كنیش
صولامق|sulamak|sulamak|fiil|Türkçe|بیتكی‌یه صو ویرمك|bitkiye su vermek|علی چیچكلرینی صولادی.|Ali çiçeklerini suladı.||صولامق صولادی صولا صولارم
دیكمك|dikmek|dikmek|fiil|Türkçe|بیتكی‌یی طوپراغه یرلشدیرمك|bitkiyi toprağa yerleştirmek|بو آغاجی بنم بابام دیكدی.|Bu ağacı benim babam dikti.||دیكمك دیكدی دیك
قوپارمق|koparmak|koparmak|fiil|Türkçe|میوه‌یی دالندن آییرمق|meyveyi dalından ayırmak|دده بر قاوونی قوپاردی.|Dede bir kavunu kopardı.||قوپارمق قوپاردی قوپاره‌لم
سوینمك|sevinmek|sevinmek|fiil|Türkçe|شاد اولمق|şad olmak|علی چوق سویندی.|Ali çok sevindi.||سوینمك سویندی"""),
hikaye=dict(baslik="دده‌نڭ باغچه‌سی",baslikTr="Dedenin Bahçesi",paragraflar=P("""
كویده صباح اولدی. دده چوجوقلری باغچه‌سنه كوتوردی. باغچه‌سی چوق كنیش ایدی.|Köyde sabah oldu. Dede çocukları bahçesine götürdü. Bahçesi çok geniş idi.
باغچه‌نڭ اورته‌سنده بر جویز آغاجی واردی. یاپراقلری یشیل، كولكه‌سی سرین ایدی. دده: «بو آغاجی بنم بابام دیكدی» دیدی.|Bahçenin ortasında bir ceviz ağacı vardı. Yaprakları yeşil, gölgesi serin idi. Dede: «Bu ağacı benim babam dikti» dedi.
علی‌نڭ چیچكلری آچمشدی. آریلر چیچكلرڭ اوستنده اوچیوردی. علی چیچكلرینی صولادی و چوق سویندی.|Ali'nin çiçekleri açmıştı. Arılar çiçeklerin üstünde uçuyordu. Ali çiçeklerini suladı ve çok sevindi.
آیشه اریك آغاجنه باقدی. اریكلر هنوز یشیل ایدی، فقط دوت آغاجنڭ داللری میوه‌لی ایدی. آیشه دوتلری سپتنه طوپلادی.|Ayşe erik ağacına baktı. Erikler henüz yeşil idi, fakat dut ağacının dalları meyveli idi. Ayşe dutları sepetine topladı.
بوستانده قاوونلر، قارپوزلر و خیارلر واردی. دده بر قاوونی قوقلادی: «بو اولغون» دیدی و قوپاردی.|Bostanda kavunlar, karpuzlar ve hıyarlar vardı. Dede bir kavunu kokladı: «Bu olgun» dedi ve kopardı.
صوكره هپسی جویزڭ كولكه‌سنده اوطوردیلر. ننه‌لری قارپوزی كسدی. علی: «بو بزم باغچه‌مزڭ قارپوزی!» دیدی.|Sonra hepsi cevizin gölgesinde oturdular. Nineleri karpuzu kesti. Ali: «Bu bizim bahçemizin karpuzu!» dedi.
آقشام دده علی‌یه كوچك بر اریك آغاجی كوستردی: «بو آغاج سنڭ اولسون. اونی سن دیك، سن صولا!» علی آغاجنی دیكدی و چوق سویندی.|Akşam Dede Ali'ye küçük bir erik ağacı gösterdi: «Bu ağaç senin olsun. Onu sen dik, sen sula!» Ali ağacını dikti ve çok sevindi."""),
sorular=Q("""
دده چوجوقلری نره‌یه كوتوردی؟|Dede çocukları nereye götürdü?|باغچه‌سنه|چارشویه|مكتبه
جویز آغاجنی كیم دیكمش؟|Ceviz ağacını kim dikmiş?|دده‌نڭ باباسی|علی|ننه
آریلر نره‌ده اوچیوردی؟|Arılar nerede uçuyordu?|چیچكلرڭ اوستنده|دڭزڭ اوستنده|اوڭ ایچنده
اریكلر ناصل ایدی؟|Erikler nasıl idi?|هنوز یشیل|اولغون|قیرمزی
آیشه سپتنه نه طوپلادی؟|Ayşe sepetine ne topladı?|دوتلری|اریكلری|جویزلری
دده هانكی میوه‌یی قوپاردی؟|Dede hangi meyveyi kopardı?|بر قاوونی|بر قارپوزی|بر خیاری
آقشام علی نه دیكدی؟|Akşam Ali ne dikti?|كوچك بر اریك آغاجی|بر جویز آغاجی|بر خیار"""),
ozet=dict(tr="Dede çocukları bahçesine götürdü; meyve topladılar, gölgede karpuz yediler ve Ali kendi erik ağacını dikti.",parca="دده چوجوقلری باغچه‌سنه كوتوردی و علی آغاجنی دیكدی.".split(),sahte=["مكتبه","صاتدی"])))
yaz(U)
