# Ünite 1 — Elif ile «a» sesi. Biçim Selîka ile aynı; cümle = [Osmanlıca, okunuş, ""]. Metinler özgün.
import json,os,re
K=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
def C(s): return [[*x.split("|"),""] for x in s.strip().split("\n")]
def D(s): return [[k,a,o,""] for k,a,o in (x.split("|") for x in s.strip().split("\n"))]
def Q(s): # soru|okunuş|doğru|yanlış|yanlış
    return [dict(s=a,tr=b,c=list(c),d=0) for a,b,*c in (x.split("|") for x in s.strip().split("\n"))]

giris=C("""
بو بر آت.|Bu bir at.
آت آق.|At ak.
بابام آتی آلدی.|Babam atı aldı.
آنام طاباغی آلدی.|Anam tabağı aldı.
قاپیده بر بایراق وار.|Kapıda bir bayrak var.""")

harf=[["Harf","Adı","Sonda","Ortada","Başta"]]+[x.split() for x in """ا elif ـا ـا ا
ب be ـب ـبـ بـ
پ pe ـپ ـپـ پـ
ت te ـت ـتـ تـ
ج cim ـج ـجـ جـ
چ çim ـچ ـچـ چـ
د dal ـد ـد د
ر rı ـر ـر ر
ز ze ـز ـز ز
س sin ـس ـسـ سـ
ش şın ـش ـشـ شـ
ص sad ـص ـصـ صـ
ط tı ـط ـطـ طـ
غ gayın ـغ ـغـ غـ
ق kaf ـق ـقـ قـ
ك kef ـك ـكـ كـ
ل lam ـل ـلـ لـ
م mim ـم ـمـ مـ
ن nun ـن ـنـ نـ
و vav ـو ـو و
ه he ـه ـهـ هـ
ی ye ـی ـيـ يـ""".split("\n")]

gramer=dict(baslik="Elif Okutucusu ve «a» Sesinin Yazılışı",
aciklama="<p>Osmanlı Türkçesi <b>sağdan sola</b> yazılır. Türkçe kelimelerde ünlüleri göstermek için dört <b>okutucu harf</b> kullanılır: <b>elif, he, vav, ye</b>. Bu ünitede elifi ve «a» sesini öğreniyoruz.</p><p><b>Kaide 1.</b> Kelime başındaki «a» medli elifle (آ) yazılır ve uzatılmadan okunur: آت (at).</p><p><b>Kaide 2.</b> Kelime ortasındaki «a» çoğu zaman elifle (ا) gösterilir: قاپی (kapı).</p><p><b>Kaide 3.</b> Kelime sonundaki «a» elifle (ا) ya da güzel he ile (ه) yazılır: بابا (baba), پاره (para).</p><p><b>Kaide 4.</b> Elif kendinden sonraki harfe <b>bitişmez</b>.</p>",
tablolar=[dict(baslik="Kaide tablosu: «a» nerede nasıl yazılır?",satirlar=[["Yeri","Harf","Örnek","Okunuşu"],["Başta","آ","آرپا","arpa"],["Ortada","ا","طاش","taş"],["Sonda","ا","قایا","kaya"],["Sonda","ه","پاره","para"]]),
 dict(baslik="Harfler ve aldıkları şekiller (sağdan sola birleşir)",satirlar=harf),
 dict(baslik="Sonrasına bitişmeyen harfler",satirlar=[["ا","د","ذ","ر","ز","ژ","و"],["elif","dal","zel","rı","ze","je","vav"]])],
notlar=["<b>İpucu:</b> ق (kaf), ص (sad), ط (tı), غ (gayın) Türkçe kelimelerde <b>kalın</b> ünlülü okumayı gösterir: قار (kar), طاش (taş), صاری (sarı).","Bitişmeyen harften sonra gelen harf, kelimenin ortasında olsa da <b>başta</b> şekliyle yazılır."],
ornekler=C("""
آق آت.|Ak at.
صاری آرپا.|Sarı arpa.
قاچ پاره؟|Kaç para?
آی دوغدی.|Ay doğdu.
قاپی آچیق.|Kapı açık.
بایراق آل.|Bayrak al.
طاش آغیر.|Taş ağır.
قار یاغدی.|Kar yağdı.
بابا، آتی آل.|Baba, atı al.
آنا، قاباق آل.|Ana, kabak al."""))

bosluk=[dict(s=a,c=[b,c,d],d=0,tr=e) for a,b,c,d,e in (x.split("|") for x in """بو بر ___.|آت|آل|آچ|Bu bir at.
___ قوش اوچدی.|آق|آی|آت|Ak kuş uçtu.
قاپیی ___.|آچ|آق|آت|Kapıyı aç.
کیجه ___ دوغدی.|آی|آل|آق|Gece ay doğdu.
___ پازاره کیتدی.|بابا|طابا|قایا|Baba pazara gitti.
آته ___ ویر.|آرپا|قاپی|قایا|Ata arpa ver.
ماصاده بر ___ وار.|طاباق|بایراق|قاباق|Masada bir tabak var.
قارپوز ___ پاره؟|قاچ|قار|قاپ|Karpuz kaç para?""".split("\n"))]

secim=[dict(c=[a,b],d=0,neden=n,tr=t) for a,b,n,t in (x.split("|") for x in """آت|ات|Kelime başındaki «a» medli elifle (آ) yazılır.|at
آنا|انه|Başta «a» sesi آ ile gösterilir.|ana
بابا|بب|Ortadaki ve sondaki «a» elifle gösterilir.|baba
قاپی|قپی|Ortadaki «a» elifle yazılır.|kapı
آرپا|ارپ|Başta آ, sonda ا gerekir.|arpa
طاش|تاش|Kalın ünlülü kelimede «t» tı ile yazılır.|taş
صاری|ساری|Kalın ünlülü kelimede «s» sad ile yazılır.|sarı
قایا|كایا|Kalın ünlülü kelimede «k» kaf ile yazılır.|kaya""".split("\n"))]

diy=[dict(baslik="پازارده (Pazarda)",durum="Ali pazarda satıcıyla konuşuyor.",kisiler={"Ali":1,"Satıcı":3},satirlar=D("""
Ali|سلام علیكم.|Selâmün aleyküm.
Satıcı|علیكم سلام، بویورك.|Aleyküm selâm, buyurun.
Ali|قارپوز قاچ پاره؟|Karpuz kaç para?
Satıcı|بر قارپوز اون پاره.|Bir karpuz on para.
Ali|قاباق وار می؟|Kabak var mı?
Satıcı|وار، چوق تازه.|Var, çok taze.
Ali|ایكی قاباق ویرك.|İki kabak verin.
Satıcı|باشقه؟|Başka?
Ali|آتم ایچون آرپا آلاجغم.|Atım için arpa alacağım.
Satıcı|آرپا قارشیده.|Arpa karşıda.
Ali|تشكر ایدرم.|Teşekkür ederim.
Satıcı|كوله كوله.|Güle güle.""")),
 dict(baslik="اوده (Evde)",durum="Ali eve dönüyor.",kisiler={"Ana":0,"Ali":1},satirlar=D("""
Ana|علی، كلدك می؟|Ali, geldin mi?
Ali|كلدم آنا.|Geldim ana.
Ana|نه آلدك؟|Ne aldın?
Ali|بر قارپوز، ایكی قاباق آلدم.|Bir karpuz, iki kabak aldım.
Ana|طاباق آلدك می؟|Tabak aldın mı?
Ali|اوت، صاری بر طاباق.|Evet, sarı bir tabak.
Ana|چوق كوزل.|Çok güzel.
Ali|بابام نره‌ده؟|Babam nerede?
Ana|باغچه‌ده، آغاجك آلتنده.|Bahçede, ağacın altında.
Ali|آت ده اوراده می؟|At da orada mı?
Ana|اوت، طای ده یاننده.|Evet, tay da yanında.
Ali|آرپایی اوكا كوتوره‌یم.|Arpayı ona götüreyim."""))]

esle=[x.split("|") for x in """سلام علیكم.|علیكم سلام.
قارپوز قاچ پاره؟|اون پاره.
كلدك می؟|كلدم.
نه آلدك؟|بر قارپوز.
بابام نره‌ده؟|باغچه‌ده.
تشكر ایدرم.|كوله كوله.""".split("\n")]

def P(L): return [[a,"",b] for a,b in (x.split("|") for x in L.strip().split("\n"))]
okuma=dict(baslik="علینك اوی",baslikTr="Ali'nin Evi",paragraflar=P("""
علینك اوی كوچوك فقط كوزل. قاپیده بر بایراق وار. اوك اوكنده بویوك بر آغاچ وار.|Ali'nin evi küçük fakat güzel. Kapıda bir bayrak var. Evin önünde büyük bir ağaç var.
اوده بر ماصا وار. ماصاده بر صاری طاباق و بر قارپوز وار. آناسی آش پیشیریور.|Evde bir masa var. Masada bir sarı tabak ve bir karpuz var. Anası aş pişiriyor.
اوك آرقه‌سنده باغچه وار. باغچه‌ده آق بر آت و كوچوك بر طای وار. بابا آته آرپا ویریور.|Evin arkasında bahçe var. Bahçede ak bir at ve küçük bir tay var. Baba ata arpa veriyor."""),
sorular=Q("""
اوده نه وار؟|Evde ne var?|ماصا|قایا|طاش
بایراق نره‌ده؟|Bayrak nerede?|قاپیده|ماصاده|باغچه‌ده
طاباغك رنگی نه؟|Tabağın rengi ne?|صاری|آق|قارا
آت نره‌ده؟|At nerede?|باغچه‌ده|پازارده|اوده
آته كیم آرپا ویریور؟|Ata kim arpa veriyor?|بابا|آنا|طای"""))

kur=[dict(tr=t,parca=a.split(),sahte=b.split()) for t,a,b in (x.split("|") for x in """Ali'nin evi küçük.|علینك اوی كوچوك.|بویوك آت
Kapıda bir bayrak var.|قاپیده بر بایراق وار.|ماصاده یوق
Masada bir tabak var.|ماصاده بر طاباق وار.|قاپیده آت
Baba ata arpa veriyor.|بابا آته آرپا ویریور.|طاشی آنا""".split("\n"))]

# Osmanlıca|okunuş|anlam (kelimeyi söylemeden)|köken/tür|tanım|tanımın okunuşu|örnek|örneğin okunuşu|hikâyedeki biçimler
KEL="""آت|at|binek hayvanı|isim|بینیلن حیوان|binilen hayvan|آت قوشدی.|At koştu.|آت آتی آته
آق|ak|beyaz|sıfat|بیاض رنك|beyaz renk|آق قوش.|Ak kuş.|آق
آچ|aç|tok olmayan; «açmak» emri|sıfat|طوق اولمایان|tok olmayan|قارنم آچ.|Karnım aç.|آچ آچدی
آی|ay|geceleri gökte görünen|isim|كیجه‌یی آیدینلاتان|geceyi aydınlatan|آی دوغدی.|Ay doğdu.|آی
آل|al|kırmızı; «almak» emri|sıfat|قیرمزی رنك|kırmızı renk|آل بایراق.|Al bayrak.|آل آلدی
بابا|baba|erkek ebeveyn|isim|آنانك اشی|ananın eşi|بابام كلدی.|Babam geldi.|بابا باباسی
آنا|ana|kadın ebeveyn|isim|بابانك اشی|babanın eşi|آنام كلدی.|Anam geldi.|آنا آناسی
آرپا|arpa|bir tahıl|isim|آتك ییدیكی طانه|atın yediği tane|آرپا صاری.|Arpa sarı.|آرپا
قایا|kaya|iri taş kütlesi|isim|چوق بویوك طاش|çok büyük taş|قایا آغیر.|Kaya ağır.|قایا قایانك
قاباق|kabak|bir sebze|isim|اچی آچیق سبزه|içi açık sebze|قاباق تازه.|Kabak taze.|قاباق
طاباق|tabak|yemek kabı|isim|ایچنه یمك قونولان قاب|içine yemek konulan kap|طاباق ماصاده.|Tabak masada.|طاباق طاباغی
بایراق|bayrak|milletin sembolü|isim|ملتك علامتی|milletin alâmeti|بایراق قاپیده.|Bayrak kapıda.|بایراق
داها|daha|fazladan|zarf|بر آز زیاده|bir az ziyade|داها كل.|Daha gel.|داها
ماصا|masa|üstünde yemek yenen eşya|isim|اوستنده یمك یینن اشیا|üstünde yemek yenen eşya|ماصا كوچوك.|Masa küçük.|ماصا ماصاده
قاپی|kapı|eve giriş yeri|isim|اوه كیریلن یر|eve girilen yer|قاپی آچیق.|Kapı açık.|قاپی قاپیده قاپیی
طای|tay|atın yavrusu|isim|آتك یاوروسی|atın yavrusu|طای كوچوك.|Tay küçük.|طای
آغاچ|ağaç|gövdeli bitki|isim|دالی و یاپراغی اولان|dalı ve yaprağı olan|آغاچ بویوك.|Ağaç büyük.|آغاچ آغاجك
طاش|taş|sert madde|isim|سرت بر ماده|sert bir madde|طاش آغیر.|Taş ağır.|طاش
صاری|sarı|güneşin rengi|sıfat|كونشك رنكی|güneşin rengi|صاری طاباق.|Sarı tabak.|صاری
پاره|para|alışverişte verilen|isim|آلیش ویریشده ویریلن|alışverişte verilen|پاره وار.|Para var.|پاره"""
kel=[]
for x in KEL.split("\n"):
    k,ok,tr,t,tn,tnt,o,oo,b=x.split("|")
    kel.append(dict(k=k,ok=ok,tr=tr,t=t,kok="Türkçe",tanim=tn,tanimTr=tnt,ornek=o,ornekOk=oo,ornekTr="",bicim=b.split()))

hik=dict(baslik="آق آت",baslikTr="Ak At",paragraflar=P("""
علینك آق بر آتی واردی. آتك آدی «آی» ایدی. علی هر صباح قاپیی آچدی، باغچه‌یه چیقدی و آته صاری آرپا ویردی. آت ده باشنی صاللادی.|Ali'nin ak bir atı vardı. Atın adı «Ay» idi. Ali her sabah kapıyı açtı, bahçeye çıktı ve ata sarı arpa verdi. At da başını salladı.
بر صباح علی باغچه‌یه باقدی. آت یوقدی! بویوك آغاجك آلتی بوشدی. علی چوق قورقدی. «آنا، آتم نره‌ده؟» دیدی. آناسی ماصاده طاباق حاضرلایوردی. «بن كورمدم اوغلم، بابا‌كه صور» دیدی.|Bir sabah Ali bahçeye baktı. At yoktu! Büyük ağacın altı boştu. Ali çok korktu. «Ana, atım nerede?» dedi. Anası masada tabak hazırlıyordu. «Ben görmedim oğlum, babana sor» dedi.
باباسی پازاردن دونیوردی. النده بر قاباق و بر پاره كیسه‌سی واردی. «بابا، آت قاچدی!» دیدی علی. باباسی: «قورقمه، داها اوزاغه كیتمه‌مشدر. قایانك یاننه باقه‌لم» دیدی.|Babası pazardan dönüyordu. Elinde bir kabak ve bir para kesesi vardı. «Baba, at kaçtı!» dedi Ali. Babası: «Korkma, daha uzağa gitmemiştir. Kayanın yanına bakalım» dedi.
یولده بر طاش اوزرنده آتك ایزینی كوردیلر. علی قوشدی، باباسی ده آرقه‌سندن یورودی. كونش باتدی، آل بایراق كبی قیزیل بر آقشام اولدی. صوكره كوكده آی كوروندی.|Yolda bir taş üzerinde atın izini gördüler. Ali koştu, babası da arkasından yürüdü. Güneş battı, al bayrak gibi kızıl bir akşam oldu. Sonra gökte ay göründü.
بویوك قایانك آردنده بر سس ایشیتدیلر. آق آت اوراده ایدی! یاننده كوچوك بر طای واردی. طای آیاغه قالقمق ایستیوردی. علی كولدی: «آی، آرتق سنك ده بر یاوروك وار» دیدی.|Büyük kayanın ardında bir ses işittiler. Ak at orada idi! Yanında küçük bir tay vardı. Tay ayağa kalkmak istiyordu. Ali güldü: «Ay, artık senin de bir yavrun var» dedi.
هپسی برابر اوه دوندیلر. آناسی قاپیده بكلیوردی. آت آچ ایدی، علی اوكا آرپا ویردی. طای آناسنك یاننده اویودی. او كیجه علی چوق مسعود ایدی.|Hepsi beraber eve döndüler. Anası kapıda bekliyordu. At aç idi, Ali ona arpa verdi. Tay anasının yanında uyudu. O gece Ali çok mesut idi."""),
sorular=Q("""
آتك آدی نه ایدی؟|Atın adı ne idi?|آی|طای|قایا
علی آته نه ویردی؟|Ali ata ne verdi?|آرپا|قاباق|طاش
آت یوقكن آناسی نه یاپیوردی؟|At yokken anası ne yapıyordu?|طاباق حاضرلایوردی|پازاره كیدیوردی|اویویوردی
باباسی نره‌دن دونیوردی؟|Babası nereden dönüyordu?|پازاردن|باغچه‌دن|مكتبدن
آتك ایزی نره‌ده ایدی؟|Atın izi nerede idi?|طاشك اوزرنده|ماصاده|قاپیده
آت نره‌ده بولوندی؟|At nerede bulundu?|قایانك آردنده|پازارده|اوده
آتك یاننده نه واردی؟|Atın yanında ne vardı?|طای|قویون|قوش"""),
ozet=dict(tr="Ali atını kayanın ardında buldu.",parca="علی آتنی قایانك آردنده بولدی.".split(),sahte="ماصاده طاباغی".split()))

U=dict(id="a1-01",giris=dict(baslik="At, Ana, Baba",cumleler=giris),gramer=gramer,bosluk=bosluk,secim=secim,diyaloglar=diy,esle=esle,okuma=okuma,kur=kur,kelimeler=kel,hikaye=hik)
# denetim
tok=set(re.findall(r"[ء-يٱ-ۓ‌]+"," ".join(p[0] for p in hik["paragraflar"])))
eksik=[k["k"] for k in kel if not set(k["bicim"])&tok]
assert not eksik,("hikâyede yok",eksik)
assert len(kel)==20 and len({k["k"] for k in kel})==20
for L in (giris,gramer["ornekler"]):
    for c in L: assert len(c[0].split())==len(c[1].split()),c
json.dump(U,open(os.path.join(K,"data/osmanlica-ders/a1-01.json"),"w",encoding="utf-8"),ensure_ascii=False,separators=(",",":"))
print("hikâye kelime:",sum(len(p[0].split()) for p in hik["paragraflar"]))
