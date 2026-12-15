# Ünite 7 — Kalın ve İnce Ünsüzler. Kaide kaynakları: Ankara Üniv. açık ders «Osmanlı Alfabesi»
# (acikders.ankara.edu.tr/mod/resource/view.php?id=88544: ince t ت / kalın t ط, ince g-ğ ك / kalın غ, k: kalın ق, ince ك;
# örnekler اولمق/اولمك، قول/كول، طاش، طاغ، باغلی/بكلی، آغری/اكری، صرچه/سرچه) ve İÜ AUZEF «Osmanlı Türkçesi»
# (kalın s ص: صو، صیجاق; kalın t ط: طاراق، طوپ; d için de ط: طاغ، طویغو; Türkçe kelimelerde h hep ه: هپ، هوپلامق;
# ح ve خ yalnız Arapça/Farsça kelimelerde; ek ünsüzü: ـمق/ـمك). Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-07",
giris=dict(baslik="Köyde Yaz",cumleler=C("""
علی دده‌سیله طاغه چیقدی.|Ali dedesiyle dağa çıktı.
طاغده آغاجلر و طاشلر وار.|Dağda ağaçlar ve taşlar var.
دده طارلاده طوپراق قازدی.|Dede tarlada toprak kazdı.
بر سرچه كوپرینك اوستنه قوندی.|Bir serçe köprünün üstüne kondu.
هایدی، كوله كیده‌لم!|Haydi, göle gidelim!""")),
gramer=dict(baslik="Kalın ve İnce Ünsüzlerin Yazılışı",
aciklama="<p>Türkçe kelimeler çoğunlukla ya <b>kalın</b> (a, ı, o, u) ya <b>ince</b> (e, i, ö, ü) ünlülüdür. Osmanlı yazısında bazı sesler için iki harf vardır: biri kalın kelimede, öteki ince kelimede yazılır. Harfi görünce kelimenin kalın mı ince mi okunacağını anlarsın.</p><p><b>Kaide 1 — k:</b> Kalın kelimede <span class='fa'>ق</span> kaf, ince kelimede <span class='fa'>ك</span> kef: <span class='fa'>قول</span> «kul», <span class='fa'>كول</span> «göl, kül»; <span class='fa'>اولمق</span> «olmak», <span class='fa'>اولمك</span> «ölmek».</p><p><b>Kaide 2 — g, ğ:</b> Kalın kelimede <span class='fa'>غ</span> gayın, ince kelimede yine <span class='fa'>ك</span> kef: <span class='fa'>آغری</span> «ağrı», <span class='fa'>اكری</span> «eğri»; <span class='fa'>باغلی</span> «bağlı», <span class='fa'>بكلی</span> «beyli».</p><p><b>Kaide 3 — s:</b> Kalın kelimede <span class='fa'>ص</span> sad, ince kelimede <span class='fa'>س</span> sin: <span class='fa'>صو</span> «su», <span class='fa'>صیجاق</span> «sıcak»; <span class='fa'>سود</span> «süt», <span class='fa'>سرچه</span> «serçe». Dikkat: <span class='fa'>صرچه</span> «sırça» okunur.</p><p><b>Kaide 4 — t ve d:</b> Kalın kelimede <span class='fa'>ط</span> tı, ince kelimede <span class='fa'>ت</span> te: <span class='fa'>طاش</span> «taş», <span class='fa'>تر</span> «ter». <span class='fa'>ط</span> kalın kelimenin başında <b>«d»</b> de okunur: <span class='fa'>طاغ</span> «dağ», <span class='fa'>طوغرو</span> «doğru».</p><p><b>Kaide 5 — yeri:</b> <span class='fa'>ص</span> ve <span class='fa'>ط</span> Türkçe kelimelerde en çok <b>ilk hecede</b>, kalın ünlüyle görülür. Sonraki hecelerde çoğu zaman <span class='fa'>س</span> ve <span class='fa'>ت</span> yazılır: <span class='fa'>یاتاق</span> «yatak».</p><p><b>Kaide 6 — h:</b> Türkçe kelimelerdeki «h» hep <span class='fa'>ه</span> ile yazılır: <span class='fa'>هپ</span> «hep», <span class='fa'>هایدی</span> «haydi». <span class='fa'>ح</span> ve <span class='fa'>خ</span> yalnız Arapça ve Farsça kelimelerde bulunur: <span class='fa'>حرف</span>، <span class='fa'>خواجه</span>.</p><p><b>Ekler de uyar:</b> Kalın kelimeye kalın ek, ince kelimeye ince ek gelir: <span class='fa'>قازمق</span> «kazmak», <span class='fa'>كچمك</span> «geçmek».</p>",
tablolar=[dict(baslik="Kalın–ince çiftler",satirlar=[["Kalın","Okunuşu","İnce","Okunuşu"],["قول","kul","كول","göl"],["اولمق","olmak","اولمك","ölmek"],["آغری","ağrı","اكری","eğri"],["باغلی","bağlı","بكلی","beyli"],["صرچه","sırça","سرچه","serçe"],["طاش","taş","تر","ter"]]),
 dict(baslik="Hangi ses, hangi harf?",satirlar=[["Ses","Kalın kelimede","İnce kelimede"],["k","ق","ك"],["g, ğ","غ","ك"],["s","ص","س"],["t","ط","ت"],["d (başta)","ط","د"],["h (Türkçe)","ه","ه"]])],
kartBaslik="Kalın ve ince harfler (dokun, dinle)",
kartlar=[["ق","kalın k","kum"],["ك","ince k, g, ğ","keçi"],["غ","kalın g, ğ","ağaç"],["ص","kalın s","sıcak"],["ط","kalın t, d","dağ"],["ه","Türkçe h","haydi"]],
notlar=["<b>Okurken ipucu:</b> Kelimede <span class='fa'>ق غ ص ط</span> harflerinden biri varsa kelime çoğunlukla kalındır; <span class='fa'>ی</span> «ı», <span class='fa'>و</span> «o, u» okunur: <span class='fa'>قیز</span> «kız», <span class='fa'>طوز</span> «tuz».","<b>Kef çok iş görür:</b> İnce kelimede <span class='fa'>ك</span> «k», «g» ya da «ğ» okunabilir: <span class='fa'>كچی</span> «keçi», <span class='fa'>كول</span> «göl», <span class='fa'>اكری</span> «eğri». Kef'in öteki okunuşlarını 8. ünitede göreceksin.","Arapça ve Farsça kelimeler bu kurala uymaz: <span class='fa'>كتاب</span> «kitap» kalın ünlülüdür ama kef ile yazılır, çünkü Arapçadır."],
ornekler=C("""
طاغ|dağ|
طوپراق|toprak|
صیجاق|sıcak|
صوغان|soğan|
آغاج|ağaç|
كچی|keçi|
سرچه|serçe|
كوپری|köprü|
طاغده آغاجلر و طاشلر وار.|Dağda ağaçlar ve taşlar var.
هایدی، كوله كیده‌لم!|Haydi, göle gidelim!""")),
bosluk=bosluk("""
علی دده‌سیله ___ چیقدی.|طاغه|تاغه|طاكه|Ali dedesiyle dağa çıktı.
طاغده ___ و طاشلر وار.|آغاجلر|آكاجلر|اغاجلر|Dağda ağaçlar ve taşlar var.
دده طارلاده ___ قازدی.|طوپراق|توپراق|طوپراك|Dede tarlada toprak kazdı.
بر ___ كوپرینك اوستنه قوندی.|سرچه|صرچه|سرجه|Bir serçe köprünün üstüne kondu.
هایدی، ___ كیده‌لم!|كوله|قوله|كیله|Haydi, göle gidelim!
هوا پك ___ ایدی.|صیجاق|سیجاق|صیجاك|Hava pek sıcak idi.
دده كوركله ___ قازدی.|طوپراغی|طوپراكی|توپراغی|Dede kürekle toprağı kazdı.
آیشه ___ باقدی.|طاوقلره|تاوقلره|طاوكلره|Ayşe tavuklara baktı."""),
secim=secim("""
طاغ|تاغ|Kalın kelimenin başındaki d ve t için ط yazılır.|«Dağ» hangisi?
كول|قول|«Göl» ince ünlülüdür, kef ile yazılır; قول «kul» okunur.|«Göl» hangisi?
صیجاق|سیجاق|«Sıcak» kalın ünlülüdür; baştaki s sad ile yazılır.|«Sıcak» hangisi?
سرچه|صرچه|«Serçe» ince ünlülüdür, sin ile yazılır; صرچه «sırça» okunur.|«Serçe» hangisi?
آغاج|آكاج|Kalın kelimede ğ için غ yazılır.|«Ağaç» hangisi?
كچی|قچی|«Keçi» ince ünlülüdür; k için kef yazılır.|«Keçi» hangisi?
هایدی|حایدی|Türkçe kelimelerde h, he (ه) ile yazılır.|«Haydi» hangisi?
قازمق|قازمك|Kalın kelimeye kalın ek gelir: ـمق.|«Kazmak» hangisi?"""),
diyaloglar=[dict(baslik="Köprüde",durum="Ali ile Ayşe, Dede ile birlikte tarlaya giderken köprüden geçiyorlar.",kisiler={"Ali":1,"Dede":3,"Ayşe":2},satirlar=D("""
Ali|دده، بو كول نه قدر بویوك!|Dede, bu göl ne kadar büyük!
Dede|اوت اوغلم. شو طاش كوپریدن كچه‌جكز.|Evet oğlum. Şu taş köprüden geçeceğiz.
Ayşe|باق، كوپرینك اوستنده بر سرچه وار!|Bak, köprünün üstünde bir serçe var!
Ali|سرچه «س» ایله می یازیلیر؟|Serçe «sin» ile mi yazılır?
Dede|اوت، اینجه كلمه، اینجه حرف ایستر.|Evet, ince kelime, ince harf ister.
Ayşe|یا «صیجاق»؟ او قالین!|Ya «sıcak»? O kalın!
Dede|آفرین قیزم! اونك ایچون ص ایله یازیلیر.|Aferin kızım! Onun için sad ile yazılır.
Ali|طاغ ده قالین، ط ایله یازیلیر.|Dağ da kalın, tı ile yazılır.
Dede|هایدی، طارلایه طوغرو یورویه‌لم.|Haydi, tarlaya doğru yürüyelim.
Ayşe|دده، طاوقلر و كچی ده كلیور!|Dede, tavuklar ve keçi de geliyor!
Ali|كوپك ده آرقه‌مزدن قوشیور.|Köpek de arkamızdan koşuyor.
Dede|بز بر قافله‌یز! هایدی، یوله دوام!|Biz bir kafileyiz! Haydi, yola devam!"""))],
esle=esle("""
سرچه نره‌ده؟|كوپرینك اوستنده.
«صیجاق» قالین می؟|اوت، قالیندر.
طاغ هانكی حرفله یازیلیر؟|ط ایله.
طاوقلر نره‌ده؟|آغاجك آلتنده.
طوزی كیم ایستدی؟|علی.
كوپك نه یاپیور؟|آرقه‌مزدن قوشیور."""),
okuma=dict(baslik="قالین و اینجه حرفلر",baslikTr="Kalın ve İnce Harfler",paragraflar=P("""
تركجه كلمه‌لر یا قالین یا اینجه سسلیدر. قالین كلمه‌ده ق، غ، ص، ط؛ اینجه كلمه‌ده ك، س، ت یازیلیر.|Türkçe kelimeler ya kalın ya ince seslidir. Kalın kelimede kaf, gayın, sad, tı; ince kelimede kef, sin, te yazılır.
مثلا «قول» كلمه‌سی قالیندر، ق ایله یازیلیر. «كول» ایسه اینجه‌در، ك ایله یازیلیر. «صو» ص ایله، «سود» س ایله یازیلیر.|Meselâ «kul» kelimesi kalındır, kaf ile yazılır. «Göl» ise incedir, kef ile yazılır. «Su» sad ile, «süt» sin ile yazılır.
ط بعضاً «d» اوقونور: طاغ، طوغرو. تركجه كلمه‌لرده‌كی «h» ایسه هپ ه ایله یازیلیر: هپ، هایدی.|Tı bazen «d» okunur: dağ, doğru. Türkçe kelimelerdeki «h» ise hep he ile yazılır: hep, haydi."""),
sorular=Q("""
قالین كلمه‌ده «k» نه ایله یازیلیر؟|Kalın kelimede «k» ne ile yazılır?|ق ایله|ك ایله|ه ایله
«كول» كلمه‌سی قالین می؟|«Göl» kelimesi kalın mı?|خیر، اینجه‌در|اوت، قالیندر|ایكیسی ده
«صو» هانكی حرفله یازیلیر؟|«Su» hangi harfle yazılır?|ص ایله|س ایله|ث ایله
ط بعضاً هانكی سسی ویریر؟|Tı bazen hangi sesi verir?|«d»|«k»|«h»
تركجه كلمه‌لرده «h» نه ایله یازیلیر؟|Türkçe kelimelerde «h» ne ile yazılır?|ه ایله|ح ایله|خ ایله""")),
kur=kur("""
Ali dedesiyle dağa çıktı.|علی دده‌سیله طاغه چیقدی.|كوله ایندی
Dağda ağaçlar ve taşlar var.|طاغده آغاجلر و طاشلر وار.|یوق قوم
Dede tarlada toprak kazdı.|دده طارلاده طوپراق قازدی.|صوغان طوپلادی
Haydi, göle gidelim!|هایدی، كوله كیده‌لم!|طاغه كلدیلر"""),
kelimeler=kelime("""
طاغ|dağ|dağ|isim|Türkçe|یرك چوق یوكسك یری|yerin çok yüksek yeri|علی دده‌سیله طاغه چیقدی.|Ali dedesiyle dağa çıktı.||طاغ طاغك طاغه طاغده
آغاج|ağaç|ağaç|isim|Türkçe|اورمانده بیتن، دالی و یاپراغی اولان شی|ormanda biten, dalı ve yaprağı olan şey|طاغده آغاجلر وار.|Dağda ağaçlar var.||آغاج آغاجك آغاجه آغاجلر
طارلا|tarla|tarla|isim|Türkçe|اكین اكیلن یر|ekin ekilen yer|دده طارلاده ایشلیور.|Dede tarlada işliyor.||طارلا طارلایه طارلاده
طوپراق|toprak|toprak|isim|Türkçe|یرك اوستنی اورتن یومشاق قات|yerin üstünü örten yumuşak kat|دده طوپراق قازدی.|Dede toprak kazdı.||طوپراق طوپراغی
قوم|kum|kum|isim|Türkçe|اوفاق طاش طانه‌لری|ufak taş taneleri|طاوقلر قومده اوینایور.|Tavuklar kumda oynuyor.||قوم قومده
طوز|tuz|tuz|isim|Türkçe|طعامه قونولان آق طانه‌لر|taama konulan ak taneler|طوزی بڭا ویر!|Tuzu bana ver!||طوز طوزی
صوغان|soğan|soğan|isim|Türkçe|قات قات اولان آجی بر سبزه|kat kat olan acı bir sebze|علی صوغانلری طوپلادی.|Ali soğanları topladı.||صوغان صوغانلری
طاوق|tavuk|tavuk|isim|Türkçe|یومورطه ویرن قوش|yumurta veren kuş|آیشه طاوقلره باقدی.|Ayşe tavuklara baktı.||طاوق طاوقلر طاوقلره
كچی|keçi|keçi|isim|Türkçe|سودی و اتی ایچون بسله‌نن حیوان|sütü ve eti için beslenen hayvan|بر كچی ده كلیور.|Bir keçi de geliyor.||كچی
كوپك|köpek|köpek|isim|Türkçe|ایوی و سوری‌یی بكله‌ین حیوان|evi ve sürüyü bekleyen hayvan|كوپك آرقه‌مزدن قوشیور.|Köpek arkamızdan koşuyor.||كوپك كوپكله
سرچه|serçe|serçe|isim|Türkçe|كوچوك و قهوه رنكی بر قوش|küçük ve kahve rengi bir kuş|بر سرچه كوپری‌یه قوندی.|Bir serçe köprüye kondu.||سرچه سرچه‌یی
كوپری|köprü|köprü|isim|Türkçe|صو اوستندن كچمك ایچون یاپیلان یول|su üstünden geçmek için yapılan yol|شو طاش كوپریدن كچه‌جكز.|Şu taş köprüden geçeceğiz.||كوپری كوپرینك كوپریدن
كول|göl|göl|isim|Türkçe|ایچی صو ایله طولو چوقور یر|içi su ile dolu çukur yer|بو كول نه قدر بویوك!|Bu göl ne kadar büyük!||كول كولك كوله
صیجاق|sıcak|sıcak|sıfat|Türkçe|صوغوق اولمایان|soğuk olmayan|هوا پك صیجاق ایدی.|Hava pek sıcak idi.||صیجاق
طوغرو|doğru|doğru; -e doğru|sıfat|Türkçe|اكری اولمایان|eğri olmayan|طارلایه طوغرو یورویه‌لم.|Tarlaya doğru yürüyelim.||طوغرو
هایدی|haydi|haydi|ünlem|Türkçe|بر ایشه باشلامق ایچون سویلنیر|bir işe başlamak için söylenir|هایدی، كوله كیده‌لم!|Haydi, göle gidelim!||هایدی
قازمق|kazmak|kazmak|fiil|Türkçe|یری كورك ایله آچمق|yeri kürek ile açmak|دده طوپراغی قازدی.|Dede toprağı kazdı.||قازمق قازدی
طوپلامق|toplamak|toplamak|fiil|Türkçe|طاغینیق شیلری بر یره كتیرمك|dağınık şeyleri bir yere getirmek|علی صوغانلری طوپلادی.|Ali soğanları topladı.||طوپلامق طوپلادی
طوتمق|tutmak|tutmak|fiil|Türkçe|ال ایله آلمق، براقمامق|el ile almak, bırakmamak|علی سرچه‌یی النده طوتیوردی.|Ali serçeyi elinde tutuyordu.||طوتمق طوتیوردی طوتدی
كچمك|geçmek|geçmek|fiil|Türkçe|بر یاندن اوته یانه وارمق|bir yandan öte yana varmak|یول كولك كنارندن كچدی.|Yol gölün kenarından geçti.||كچمك كچدی كچه‌جكز"""),
hikaye=dict(baslik="دده‌نك طارلاسی",baslikTr="Dedenin Tarlası",paragraflar=P("""
یاز كلدی. علی ایله آیشه كویه، دده‌لرینك یانینه كیتدیلر. هوا پك صیجاق ایدی.|Yaz geldi. Ali ile Ayşe köye, dedelerinin yanına gittiler. Hava pek sıcak idi.
صباح اركن دده: «هایدی چوجوقلر، طارلایه كیدیورز!» دیدی. اللرینه بر كورك و بر سپت آلدیلر.|Sabah erken Dede: «Haydi çocuklar, tarlaya gidiyoruz!» dedi. Ellerine bir kürek ve bir sepet aldılar.
یول بر كول كنارندن كچدی. كولك اوستنده طاش بر كوپری واردی. كوپرینك اوزرنده بر سرچه اوطوریوردی.|Yol bir göl kenarından geçti. Gölün üstünde taş bir köprü vardı. Köprünün üzerinde bir serçe oturuyordu.
طارلا طاغك اتكنده ایدی. دده كوركله طوپراغی قازدی. علی ده صوغانلری بر بر طوپلادی.|Tarla dağın eteğinde idi. Dede kürekle toprağı kazdı. Ali de soğanları bir bir topladı.
آیشه ایسه طاوقلره باقدی. طاوقلر آغاجك آلتنده قومده اوینایوردی. بر كچی ده كوپكله برابر كزیوردی.|Ayşe ise tavuklara baktı. Tavuklar ağacın altında kumda oynuyordu. Bir keçi de köpekle beraber geziyordu.
اوكله‌ده آغاجك كولكه‌سنده اوطوردیلر. دده اكمك، صوغان و طوز كتیرمشدی. علی: «طوزی بڭا ویر!» دیدی.|Öğlede ağacın gölgesinde oturdular. Dede ekmek, soğan ve tuz getirmişti. Ali: «Tuzu bana ver!» dedi.
آقشامه طوغرو اوه دوندیلر. علی بر سرچه یاوروسنی النده طوتیوردی. دده: «اونی یووه‌سنه براق!» دیدی. علی سرچه‌یی آغاجه براقدی.|Akşama doğru eve döndüler. Ali bir serçe yavrusunu elinde tutuyordu. Dede: «Onu yuvasına bırak!» dedi. Ali serçeyi ağaca bıraktı."""),
sorular=Q("""
علی ایله آیشه نره‌یه كیتدیلر؟|Ali ile Ayşe nereye gittiler?|كویه، دده‌لرینك یانینه|مكتبه|پازاره
صباح دده نه دیدی؟|Sabah Dede ne dedi?|هایدی، طارلایه كیدیورز|كوله كیرمه|اوده قالڭ
یول نره‌دن كچدی؟|Yol nereden geçti?|بر كول كنارندن|طاغك باشندن|پازاردن
كوپرینك اوزرنده نه واردی؟|Köprünün üzerinde ne vardı?|بر سرچه|بر كچی|بر طاوق
علی طارلاده نه یاپدی؟|Ali tarlada ne yaptı?|صوغانلری طوپلادی|طاوقلره باقدی|آغاجه چیقدی
طاوقلر نره‌ده اوینایوردی؟|Tavuklar nerede oynuyordu?|آغاجك آلتنده قومده|كوپرینك اوستنده|كولك ایچنده
علی سرچه‌یی نره‌یه براقدی؟|Ali serçeyi nereye bıraktı?|آغاجه|كوله|اوه"""),
ozet=dict(tr="Ali ile Ayşe köyde Dede ile tarlaya gittiler; Ali soğanları topladı, akşam serçe yavrusunu ağaca bıraktı.",parca="علی ایله آیشه دده ایله طارلایه كیتدیلر.".split(),sahte=["كولده","صاتدیلر"])))
yaz(U)
