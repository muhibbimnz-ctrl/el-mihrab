# Ünite 17 (Bölüm II, 8) — Geçmiş Zaman. Kaide kaynağı: İÜ AUZEF «Osmanlı Türkçesi» ders kitabı
# (kevserhavuzu.com/documents/1-osmanli-turkcesi-185.pdf: -di dal-ye ile كلدی، پیشدی; -miş mim-şın ile اولمش، صاتمش).
# Kişi ekleri tanıkla denetlendi (kaynak/tanik.json): كلدڭ، كلدك، كلدیڭز (كلدڭز tanıksız)، كلدیلر، ایتدم، اوقودم، اولمشلر.
# -miş'in kişi ekleri (ـمشم…) tanık bulunmadığı için öğretilmedi; yalnız ـمش، ـمشلر، ـمشدی. Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-17",
giris=dict(baslik="Dededen Mektup",cumleler=C("""
دون آقشام كویدن بر مكتوب كلدی.|Dün akşam köyden bir mektup geldi.
مكتوبی دده یازمشدی.|Mektubu Dede yazmıştı.
كویه قار یاغمش.|Köye kar yağmış.
بز هیچ بیلمدك!|Biz hiç bilmedik!
خبریڭزی آلدق، چوق سویندك.|Haberinizi aldık, çok sevindik.""")),
gramer=dict(baslik="Geçmiş Zaman: -dı ve -mış",
aciklama="<p><b>Kaide 1 — Görülen geçmiş (-dı, -di, -du, -dü, -tı…):</b> Ek her zaman <b>dal</b> ile yazılır; «tı, ti» okunsa da <span class='fa'>ت</span> yazılmaz: <span class='fa'>كلدی</span> «geldi», <span class='fa'>پیشدی</span> «pişti», <span class='fa'>یاغدی</span> «yağdı».</p><p><b>Kaide 2 — Kişi ekleri:</b> <span class='fa'>كلدم</span> «geldim», <span class='fa'>كلدڭ</span> «geldin», <span class='fa'>كلدی</span> «geldi», <span class='fa'>كلدك</span> «geldik», <span class='fa'>كلدیڭز</span> «geldiniz», <span class='fa'>كلدیلر</span> «geldiler». «Biz» ekinde kalın fiilde kaf: <span class='fa'>قالدق</span> «kaldık», ince fiilde kef: <span class='fa'>كلدك</span>.</p><p><b>Kaide 3 — Duyulan geçmiş (-mış, -miş, -muş, -müş):</b> Her zaman <span class='fa'>ـمش</span>: <span class='fa'>اولمش</span> «olmuş», <span class='fa'>صاتمش</span> «satmış», <span class='fa'>یاغمش</span> «yağmış». «Onlar»: <span class='fa'>قویمشلر</span> «koymuşlar».</p><p><b>Kaide 4 — -mıştı:</b> İki ek üst üste: <span class='fa'>یازمشدی</span> «yazmıştı». Olumsuzda he yine düşer: <span class='fa'>بیلمدك</span> «bilmedik», <span class='fa'>اوشومدی</span> «üşümedi».</p>",
tablolar=[dict(baslik="Görülen geçmiş: kişi ekleri",satirlar=[["Kişi","gelmek","kalmak"],["ben","كلدم","قالدم"],["sen","كلدڭ","قالدڭ"],["o","كلدی","قالدی"],["biz","كلدك","قالدق"],["siz","كلدیڭز","قالدیڭز"],["onlar","كلدیلر","قالدیلر"]]),
 dict(baslik="Duyulan geçmiş ve -mıştı",satirlar=[["Yazılış","Okunuşu","Ek"],["اولمش","olmuş","ـمش"],["صاتمش","satmış","ـمش"],["كلمش","gelmiş","ـمش"],["قویمشلر","koymuşlar","ـمشلر"],["یازمشدی","yazmıştı","ـمشدی"],["اوشومدی","üşümedi","ـمه + ـدی"]])],
kartBaslik="Geçmiş zaman ekleri (dokun, dinle)",
kartlar=[["ـدی","görülen geçmiş","geldi"],["ـدم","ben","geldim"],["ـدك / ـدق","biz","geldik"],["ـدیڭز","siz","geldiniz"],["ـمش","duyulan geçmiş","olmuş"],["ـمشدی","-mıştı","yazmıştı"]],
notlar=["<b>Dal hep dal:</b> «sattı, pişti, kaçtı» — hepsi <span class='fa'>د</span> ile: <span class='fa'>صاتدی</span>، <span class='fa'>پیشدی</span>، <span class='fa'>قاچدی</span>.","<b>Gördün mü, duydun mu?</b> Ayşe pencereden baktı: <span class='fa'>یاغمور یاغیوردی</span>. Mektuptan öğrendi: <span class='fa'>قار یاغمش</span>.","<b>«Siz» ekinde ی:</b> Gerçek metinlerde <span class='fa'>كلدیڭز</span> yazılışı tanıklı; bu derslerde de böyle yazılır."],
ornekler=C("""
كلدی|geldi|
پیشدی|pişti|
كلدم|geldim|
قالدق|kaldık|
كلدیڭز|geldiniz|
اولمش|olmuş|
یازمشدی|yazmıştı|
بیلمدك|bilmedik|
كویه قار یاغمش.|Köye kar yağmış.
دون آقشام كویدن بر مكتوب كلدی.|Dün akşam köyden bir mektup geldi.""")),
bosluk=bosluk("""
دون آقشام كویدن بر مكتوب ___.|كلدی|كلتی|كلمك|Dün akşam köyden bir mektup geldi.
مكتوبی دده ___.|یازمشدی|یازمیشدی|یازمشتی|Mektubu Dede yazmıştı.
كویه قار ___.|یاغمش|یاغمیش|یاغمق|Köye kar yağmış.
بز هیچ ___!|بیلمدك|بیلمه‌دك|بیلمدق|Biz hiç bilmedik!
بوزاغی هیچ ___.|اوشومدی|اوشومه‌دی|اوشومتی|Buzağı hiç üşümedi.
آقشام هپسی ___.|ایصیندیلر|ایصینتیلر|ایصیندلر|Akşam hepsi ısındılar.
خبریڭزی ___، چوق سویندك.|آلدق|آلدك|آلتق|Haberinizi aldık, çok sevindik.
«بن مكتوبی ___.»|اوقودم|اوقوتم|اوقودیم|«Ben mektubu okudum.»"""),
secim=secim("""
كلدی|كلتی|Geçmiş zaman eki hep dal ile yazılır.|«Geldi» hangisi?
پیشدی|پیشتی|«Ti» okunsa da dal yazılır.|«Pişti» hangisi?
قالدق|قالدك|Kalın fiilde -dık kaf ile yazılır.|«Kaldık» hangisi?
كلدك|كلدق|İnce fiilde -dik kef ile yazılır.|«Geldik» hangisi?
كلدیڭز|كلدینز|«-dınız» ekindeki n sağır kef ile yazılır.|«Geldiniz» hangisi?
اولمش|اولمیش|-miş ekinde ünlü yazılmaz: ـمش.|«Olmuş» hangisi?
یازمشدی|یازمشتی|-mıştı'da da dal yazılır.|«Yazmıştı» hangisi?
اوشومدی|اوشومه‌دی|Olumsuzluk ekinin he'si ek gelince düşer.|«Üşümedi» hangisi?"""),
diyaloglar=[dict(baslik="Mektup Okunuyor",durum="İstanbul'daki evde akşam; Ahmed Efendi köyden gelen mektubu açıyor.",kisiler={"Ali":1,"Ayşe":2,"Ahmed Efendi":3,"Fatma Hanım":4},satirlar=D("""
Ali|بابا، مكتوب كیمدن كلدی؟|Baba, mektup kimden geldi?
Ahmed Efendi|دده‌ڭزدن. دون كلدی.|Dedenizden. Dün geldi.
Ayşe|نه یازمش؟ چابوق اوقو!|Ne yazmış? Çabuk oku!
Ahmed Efendi|كویه قار یاغمش، كول بوز طوتمش.|Köye kar yağmış, göl buz tutmuş.
Ali|بز كیتدیكمزده هوا صیجاق ایدی!|Biz gittiğimizde hava sıcak idi!
Ahmed Efendi|اوت، شمدی قیش كلمش. بر ده بوزاغی دوغمش.|Evet, şimdi kış gelmiş. Bir de buzağı doğmuş.
Ayşe|یاشاسین! آدینی نه قویمشلر؟|Yaşasın! Adını ne koymuşlar?
Ahmed Efendi|«یلدیز» قویمشلر.|«Yıldız» koymuşlar.
Fatma Hanım|دده نه ایچون بو قدر كچ یازمش؟|Dede ne için bu kadar geç yazmış?
Ahmed Efendi|خسته اولمش، اوچ كون یاتمش. شمدی ایو.|Hasta olmuş, üç gün yatmış. Şimdi iyi.
Ayşe|بز هیچ بیلمدك! چوق اوزولدم.|Biz hiç bilmedik! Çok üzüldüm.
Fatma Hanım|اوزولمه قیزم. هایدی، دده‌یه بر جواب یازالم.|Üzülme kızım. Haydi, Dede'ye bir cevap yazalım."""))],
esle=esle("""
مكتوب كیمدن كلدی؟|دده‌دن.
كویه نه یاغمش؟|قار.
كول نه طوتمش؟|بوز.
بوزاغینڭ آدی نه؟|یلدیز.
دده نیچون كچ یازمش؟|خسته اولمش.
آیشه نیچون اوزولدی؟|دده‌نڭ خسته‌لغنه."""),
okuma=dict(baslik="ماضی",baslikTr="Geçmiş Zaman",paragraflar=P("""
كوردیكمز ایشلری «ـدی» ایله سویلرز: كلدی، پیشدی. «تی» اوقونسه ده بو اك هپ دال ایله یازیلیر.|Gördüğümüz işleri «-di» ile söyleriz: geldi, pişti. «Ti» okunsa da bu ek hep dal ile yazılır.
كیشی اكلری: كلدم، كلدڭ، كلدی، كلدك، كلدیڭز، كلدیلر. قالین فعلده «ـدق» یازیلیر: قالدق.|Kişi ekleri: geldim, geldin, geldi, geldik, geldiniz, geldiler. Kalın fiilde «-dık» yazılır: kaldık.
ایشیتدیكمز ایشلری «ـمش» ایله سویلرز: قار یاغمش، بوزاغی دوغمش. «ـمشدی» ایسه داها اسكی بر ایشی بیلدیریر: یازمشدی.|İşittiğimiz işleri «-miş» ile söyleriz: kar yağmış, buzağı doğmuş. «-mişti» ise daha eski bir işi bildirir: yazmıştı."""),
sorular=Q("""
كوردیكمز ایشلری هانكی اك ایله سویلرز؟|Gördüğümüz işleri hangi ek ile söyleriz?|«ـدی»|«ـمش»|«ـمه»
«پیشدی» ده «تی» نه ایله یازیلمش؟|«Pişti»de «ti» ne ile yazılmış?|دال ایله|تا ایله|طا ایله
«قالدق» ده نیچون قاف وار؟|«Kaldık»ta niçin kaf var?|فعل قالین اولدیغی ایچون|فعل اینجه اولدیغی ایچون|كلمه اوزون اولدیغی ایچون
«یاغمش» نه بیلدیریر؟|«Yağmış» ne bildirir?|ایشیتدیكمز بر ایش|كوردیكمز بر ایش|بر امر
«ـمشدی» نه بیلدیریر؟|«-mişti» ne bildirir?|داها اسكی بر ایش|بو كونكی بر ایش|بر سؤال""")),
kur=kur("""
Dün akşam köyden bir mektup geldi.|دون آقشام كویدن بر مكتوب كلدی.|یارین كلدم
Köye kar yağmış.|كویه قار یاغمش.|یاغمور یاغدم
Biz hiç bilmedik!|بز هیچ بیلمدك!|بیلدم سز
Mektubu Dede yazmıştı.|مكتوبی دده یازمشدی.|ننه یازدیلر"""),
kelimeler=kelime("""
قیش|kış|kış|isim|Türkçe|ییلڭ اڭ صوغوق موسمی|yılın en soğuk mevsimi|كچن هفته كویه قیش كلدی.|Geçen hafta köye kış geldi.||قیش
یاغمور|yağmur|yağmur|isim|Türkçe|بولوتدن یاغان صو|buluttan yağan su|اینجه بر یاغمور یاغیوردی.|İnce bir yağmur yağıyordu.||یاغمور
روزكار|rüzgâr|rüzgâr|isim|Farsça|اسن هوا|esen hava|قار یاغدی، روزكار اسدی.|Kar yağdı, rüzgâr esti.||روزكار
بولوت|bulut|bulut|isim|Türkçe|كوكده یوزن بیاض یا قره كتله|gökte yüzen beyaz ya kara kütle|كوك بولوتلی ایدی.|Gök bulutlu idi.||بولوت بولوتلی
بوز|buz|buz|isim|Türkçe|طوڭمش صو|donmuş su|كولڭ اوستی بوز طوتدی.|Gölün üstü buz tuttu.||بوز
اینك|inek|inek|isim|Türkçe|سود ویرن دیشی صیغیر|süt veren dişi sığır|اینكمزڭ بر بوزاغیسی دوغدی.|İneğimizin bir buzağısı doğdu.||اینك اینكمزڭ
بوزاغی|buzağı|buzağı|isim|Türkçe|اینكڭ یاوروسی|ineğin yavrusu|بوزاغی هیچ اوشومدی.|Buzağı hiç üşümedi.||بوزاغی بوزاغیسی
آخور|ahır|ahır|isim|Farsça|حیوانلرڭ یاتدیغی یر|hayvanların yattığı yer|آخور صیجاقدر.|Ahır sıcaktır.||آخور
صمان|saman|saman|isim|Türkçe|قورو بغدای صاپی|kuru buğday sapı|ننه‌ڭز اوڭا صمان ویردی.|Nineniz ona saman verdi.||صمان
خبر|haber|haber|isim|Arapça|بر ایشدن ویریلن بیلكی|bir işten verilen bilgi|خبریڭزی آلدق.|Haberinizi aldık.||خبر خبریڭزی
خسته|hasta|hasta|sıfat|Farsça|صاغلغی بوزولمش|sağlığı bozulmuş|بن براز خسته اولدم.|Ben biraz hasta oldum.||خسته
صاغلق|sağlık|sağlık|isim|Türkçe|خسته اولمامق حالی|hasta olmamak hâli|شمدی صاغلغم ایودر.|Şimdi sağlığım iyidir.||صاغلق صاغلغم
كچن|geçen|geçen|sıfat|Türkçe|بوندن اولكی|bundan önceki|كچن هفته قار یاغدی.|Geçen hafta kar yağdı.||كچن
دون|dün|dün|isim|Türkçe|بو كوندن اولكی كون|bu günden önceki gün|دون آقشام بر مكتوب كلدی.|Dün akşam bir mektup geldi.||دون
یاغمق|yağmak|yağmak|fiil|Türkçe|كوكدن یره دوشمك|gökten yere düşmek|كویه قار یاغمش.|Köye kar yağmış.||یاغمق یاغدی یاغیوردی
اسمك|esmek|esmek|fiil|Türkçe|روزكار ایچون: هوانڭ حركت ایتمسی|rüzgâr için: havanın hareket etmesi|روزكار اسدی.|Rüzgâr esti.||اسمك اسدی
دوغمق|doğmak|doğmak|fiil|Türkçe|دنیایه كلمك|dünyaya gelmek|بر بوزاغی دوغدی.|Bir buzağı doğdu.||دوغمق دوغدی
اوشومك|üşümek|üşümek|fiil|Türkçe|صوغوقدن تیترمك|soğuktan titremek|بوزاغی هیچ اوشومدی.|Buzağı hiç üşümedi.||اوشومك اوشومدی
ایصینمق|ısınmak|ısınmak|fiil|Türkçe|صیجاق اولمق|sıcak olmak|هپسی صوبه‌نڭ یاننده ایصیندیلر.|Hepsi sobanın yanında ısındılar.||ایصینمق ایصیندیلر
اوزولمك|üzülmek|üzülmek|fiil|Türkçe|كدرلنمك|kederlenmek|آیشه چوق اوزولدی.|Ayşe çok üzüldü.||اوزولمك اوزولدی"""),
hikaye=dict(baslik="دده‌دن مكتوب",baslikTr="Dededen Mektup",paragraflar=P("""
دون آقشام كویدن بر مكتوب كلدی. مكتوبی دده یازمشدی. بابا مكتوبی یوكسك سسله اوقودی.|Dün akşam köyden bir mektup geldi. Mektubu Dede yazmıştı. Baba mektubu yüksek sesle okudu.
«كچن هفته كویه قیش كلدی. قار یاغدی، روزكار اسدی. كولڭ اوستی بوز طوتدی» دیه یازمشدی.|«Geçen hafta köye kış geldi. Kar yağdı, rüzgâr esti. Gölün üstü buz tuttu» diye yazmıştı.
«اینكمزڭ بر بوزاغیسی دوغدی. آخور صیجاقدر. ننه‌ڭز اوڭا صمان ویردی، بوزاغی هیچ اوشومدی.»|«İneğimizin bir buzağısı doğdu. Ahır sıcaktır. Nineniz ona saman verdi, buzağı hiç üşümedi.»
«فقط بن براز خسته اولدم. اوچ كون یاتدم. شمدی صاغلغم ایودر، مراق ایتمیڭ.»|«Fakat ben biraz hasta oldum. Üç gün yattım. Şimdi sağlığım iyidir, merak etmeyin.»
آیشه چوق اوزولدی: «دده خسته اولمش! بز هیچ بیلمیوردق.» آنا: «مراق ایتمه، شمدی ایو اولمش» دیدی.|Ayşe çok üzüldü: «Dede hasta olmuş! Biz hiç bilmiyorduk.» Ana: «Merak etme, şimdi iyi olmuş» dedi.
علی پنجره‌دن دیشاری باقدی. استانبولده ده كوك بولوتلی ایدی؛ اینجه بر یاغمور یاغیوردی. «بزه ده قیش كلدی» دیدی.|Ali pencereden dışarı baktı. İstanbul'da da gök bulutlu idi; ince bir yağmur yağıyordu. «Bize de kış geldi» dedi.
آقشام هپسی صوبه‌نڭ یاننده ایصیندیلر. علی ایله آیشه دده‌یه بر جواب یازدیلر: «خبریڭزی آلدق، چوق سویندك. یاز كلنجه ینه كله‌جكز!»|Akşam hepsi sobanın yanında ısındılar. Ali ile Ayşe Dede'ye bir cevap yazdılar: «Haberinizi aldık, çok sevindik. Yaz gelince yine geleceğiz!»"""),
sorular=Q("""
مكتوبی كیم یازمشدی؟|Mektubu kim yazmıştı?|دده|ننه|حسن
كویده كولڭ اوستی نه طوتدی؟|Köyde gölün üstü ne tuttu?|بوز|قار|طوز
آخورده نه دوغدی؟|Ahırda ne doğdu?|بر بوزاغی|بر قوزی|بر كدی
دده قاچ كون یاتدی؟|Dede kaç gün yattı?|اوچ كون|بر هفته|ایكی آی
آیشه نیچون اوزولدی؟|Ayşe niçin üzüldü?|دده خسته اولمش|بوزاغی اولمش|مكتوب كلممش
استانبولده هوا ناصل ایدی؟|İstanbul'da hava nasıl idi?|بولوتلی و یاغمورلی|كونشلی|قارلی
چوجوقلر دده‌یه نه یازدیلر؟|Çocuklar Dede'ye ne yazdılar?|بر جواب|بر شعر|هیچ بر شی"""),
ozet=dict(tr="Köyden Dede'nin mektubu geldi: köye kış gelmiş, bir buzağı doğmuş, Dede biraz hasta olmuş ama iyileşmiş; çocuklar cevap yazdılar.",parca="كویدن مكتوب كلدی و چوجوقلر دده‌یه جواب یازدیلر.".split(),sahte=["قار","اوقودیلر"])))
yaz(U)
