# Ünite 21 (Bölüm II, 12) — Ek-fiil ve Soru. AUZEF ders kitabında ek-fiil bölümü bulunamadı (PDF tamamı tarandı);
# kaideler yalnız tanık derlemine dayanır (kaynak/tanik.json, gerçek Osmanlıca metinler): ایدی (67)، ایمش (7)، ایسه (39)، ایدم (5)،
# ایدك، ایسه‌ده (7)، ایكن (74)؛ در tek başına (103) ve bitişik: واردر (25)، یوقدر (30)، اولمشدر (17)؛ «fevkalade idi» = فوق العاده ایدی;
# bitişik yazılışta ی: اولسه یدی، دیمسه یدی، میدی «mıydı»؛ soru eki + kişi: میم (5)، میز (4)، میدر (6).
# ایدیلر، ایمشلر، كیشی ekli ایسه tanıksız: yalnız ایسه‌م، ایسه‌ڭز hikâyede (kontrol edilecek). Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-21",
giris=dict(baslik="Dedenin Hikâyesi",cumleler=C("""
بن كنجلكمده عسكر ایدم.|Ben gençliğimde asker idim.
دده عسكر ایمش!|Dede asker imiş!
یول چوق اوزون ایدی.|Yol çok uzun idi.
صاغلغمز ایو ایسه، یازین ینه كلیرز.|Sağlığımız iyi ise, yazın yine geliriz.
حربده قورقدیڭز می دده؟|Harpte korktunuz mu Dede?""")),
gramer=dict(baslik="Ek-fiil: -dır, idi, imiş, ise; Soru",
aciklama="<p>İsimlere ve fiillere «-dır, idi, imiş, ise» ekleri gelir; bunlara <b>ek-fiil</b> denir.</p><p><b>Kaide 1 — -dır, -dir, -dur, -dür, -tır…:</b> Hep dal-re ile <span class='fa'>ـدر</span>: <span class='fa'>واردر</span> «vardır», <span class='fa'>یوقدر</span> «yoktur», <span class='fa'>اولمشدر</span> «olmuştur». He ile biten kelimeden sonra ayrı durur: <span class='fa'>خسته‌در</span> «hastadır». Gerçek metinlerde <span class='fa'>در</span> kelimeden ayrı da yazılır.</p><p><b>Kaide 2 — idi, imiş, ise:</b> Çoğu zaman <b>ayrı</b> yazılır: <span class='fa'>عسكر ایدی</span> «asker idi», <span class='fa'>عسكر ایمش</span> «asker imiş», <span class='fa'>ایو ایسه</span> «iyi ise». Kişi ekleri alır: <span class='fa'>ایدم</span> «idim», <span class='fa'>ایدك</span> «idik», <span class='fa'>ایدیڭز</span> «idiniz». Aynı kökten: <span class='fa'>ایكن</span> «iken».</p><p><b>Kaide 3 — Bitişik yazılınca:</b> Ünlüden sonra araya <span class='fa'>ی</span> girer: <span class='fa'>اولسه‌یدی</span> «olsaydı», <span class='fa'>میدی</span> «mıydı».</p><p><b>Kaide 4 — Soru eki:</b> <span class='fa'>می</span> ayrı yazılır (9. ünite) ve kişi eki alır: <span class='fa'>میم</span> «mıyım», <span class='fa'>میز</span> «mıyız», <span class='fa'>میدر</span> «mıdır», <span class='fa'>میسڭز</span> «mısınız».</p>",
tablolar=[dict(baslik="Ek-fiil",satirlar=[["Ek","Yazılış","Okunuşu"],["-dır","واردر","vardır"],["-tur","یوقدر","yoktur"],["he'den sonra","خسته‌در","hastadır"],["idi","عسكر ایدی","asker idi"],["imiş","عسكر ایمش","asker imiş"],["ise","ایو ایسه","iyi ise"],["iken","كنج ایكن","genç iken"],["bitişik","اولسه‌یدی","olsaydı"]]),
 dict(baslik="idi ve soru eki, kişilerle",satirlar=[["Kişi","idi","soru"],["ben","ایدم","میم"],["sen","ایدڭ","میسڭ"],["o","ایدی","میدر"],["biz","ایدك","میز"],["siz","ایدیڭز","میسڭز"]])],
kartBaslik="Ek-fiil (dokun, dinle)",
kartlar=[["ـدر","-dır, -tır","vardır"],["ایدی","idi","idi"],["ایمش","imiş","imiş"],["ایسه","ise","ise"],["ایكن","iken","iken"],["میدر","mıdır","mıdır"]],
notlar=["<b>Ayrı mı, bitişik mi?</b> Bu derslerde ek-fiil gerçek metinlerdeki en yaygın biçimiyle gösterilir: <span class='fa'>ـدر</span> bitişik, <span class='fa'>ایدی، ایمش، ایسه</span> ayrı. Bitişik biçimlerle karşılaşınca araya giren <span class='fa'>ی</span>'yi tanı.","<b>-ken:</b> «Gençken» de bir ek-fiildir: <span class='fa'>كنجكن</span> = <span class='fa'>كنج ایكن</span>.","<b>-dı / idi farkı:</b> <span class='fa'>كلدی</span> «geldi» fiil çekimidir (17. ünite); <span class='fa'>كوزل ایدی</span> «güzel idi» ek-fiildir."],
ornekler=C("""
واردر|vardır|
یوقدر|yoktur|
ایدم|idim|
ایدیڭز|idiniz|
ایمش|imiş|
ایسه|ise|
اولسه‌یدی|olsaydı|
میدر|mıdır|
بن كنجلكمده عسكر ایدم.|Ben gençliğimde asker idim.
یول چوق اوزون ایدی.|Yol çok uzun idi.""")),
bosluk=bosluk("""
بن كنجلكمده عسكر ___.|ایدم|ایدیم|ایدك|Ben gençliğimde asker idim.
«دده عسكر ___!»|ایمش|ایمیش|امش|«Dede asker imiş!»
یول چوق اوزون ___.|ایدی|ایدڭ|ایدك|Yol çok uzun idi.
صاغلغمز ایو ___، یازین ینه كلیرز.|ایسه|ایسا|اسه|Sağlığımız iyi ise, yazın yine geliriz.
«دده، سز كنجكن نه ___؟»|ایدیڭز|ایدینز|ایدیسز|«Dede, siz gençken ne idiniz?»
بو كون هوا ___.|صوغوقدر|صوغوقتر|صوغوقدیر|Bu gün hava soğuktur.
«بن ده ___ قورقاردم!»|اولسه‌یدم|اولسه‌دم|اولسیدم|«Ben de olsaydım korkardım!»
«حربده قورقدیڭز ___ دده؟»|می|میم|میز|«Harpte korktunuz mu Dede?»"""),
secim=secim("""
واردر|وارتر|-dır eki hep ـدر yazılır.|«Vardır» hangisi?
یوقدر|یوقتر|«tur» okunsa da dal yazılır.|«Yoktur» hangisi?
خسته‌در|خسته‌دیر|He'den sonra ek ayrı durur ve ـدر yazılır.|«Hastadır» hangisi?
عسكر ایدی|عسكر ایده|«İdi» ayrı ve ایدی yazılır.|«Asker idi» hangisi?
ایمش|امش|«İmiş» elif-ye ile başlar.|«İmiş» hangisi?
ایسه|اسه|«İse» de ای ile başlar.|«İse» hangisi?
اولسه‌یدی|اولسه‌دی|Bitişik yazılınca araya ی girer.|«Olsaydı» hangisi?
میدر|میتر|Soru ekine -dır gelince میدر.|«Mıdır» hangisi?"""),
diyaloglar=[dict(baslik="İskelede Uğurlama",durum="Dede ile Nine köye dönüyor; aile onları iskelede uğurluyor.",kisiler={"Ali":1,"Dede":3,"Ayşe":2,"Nine":4},satirlar=D("""
Ali|دده، دون آقشام آڭلاتدیغڭز حكایه چوق كوزل ایدی.|Dede, dün akşam anlattığınız hikâye çok güzel idi.
Dede|صاغ اول. او زمانلر چوق كوچ ایدی.|Sağ ol. O zamanlar çok güç idi.
Ayşe|ننه، سز ده او زمان كنج ایدیڭز، دكل می؟|Nine, siz de o zaman genç idiniz, değil mi?
Nine|اوت، بن اون یدی یاشنده ایدم.|Evet, ben on yedi yaşında idim.
Ali|دده‌مڭ عسكر اولدیغنی هیچ بیلمیوردم.|Dedemin asker olduğunu hiç bilmiyordum.
Dede|هر شیئی بیلمك لازم دكلدر.|Her şeyi bilmek lâzım değildir.
Ayşe|ینه كله‌جك میسڭز؟|Yine gelecek misiniz?
Nine|صاغلغمز ایو ایسه، یازین ینه كلیرز.|Sağlığımız iyi ise, yazın yine geliriz.
Ali|واپور كلیور! آرتق آیریلمق زمانی.|Vapur geliyor! Artık ayrılmak zamanı.
Dede|حكایه‌لری اونوتمیڭ؛ اونلر سزڭدر.|Hikâyeleri unutmayın; onlar sizindir.
Nine|كندیڭزه ایو باقڭ یاوروملر!|Kendinize iyi bakın yavrularım!
Ayşe|كوروشورز ننه! هر هفته مكتوب یازه‌جغز.|Görüşürüz nine! Her hafta mektup yazacağız."""))],
esle=esle("""
دده كنجكن نه ایدی؟|عسكر.
ننه او زمان قاچ یاشنده ایدی؟|اون یدی.
قهرمان اولانلر كیم ایدی؟|دده‌نڭ آرقداشلری.
دده ایله ننه نه وقت ینه كله‌جك؟|یازین.
ننه هر كون نه یاپاردی؟|یولی كوزلردی.
مسافرلری نره‌ده اوغورلادیلر؟|اسكله‌ده."""),
okuma=dict(baslik="اك فعل",baslikTr="Ek-fiil",paragraflar=P("""
«ـدر» اكی هپ دال و را ایله یازیلیر: واردر، یوقدر، اولمشدر. ها ایله بیتن كلمه‌دن صوكره آیری دورر: خسته‌در.|«-dır» eki hep dal ve re ile yazılır: vardır, yoktur, olmuştur. He ile biten kelimeden sonra ayrı durur: hastadır.
«ایدی»، «ایمش»، «ایسه» چوغی زمان آیری یازیلیر: عسكر ایدی، عسكر ایمش، ایو ایسه. كیشی اكلری ده كلیر: ایدم، ایدك، ایدیڭز.|«İdi», «imiş», «ise» çoğu zaman ayrı yazılır: asker idi, asker imiş, iyi ise. Kişi ekleri de gelir: idim, idik, idiniz.
بیتیشیك یازیلنجه آرایه «ی» كیریر: اولسه‌یدی، میدی. صورو اكی «می» ده كیشی اكی آلیر: میم، میز، میدر.|Bitişik yazılınca araya «y» girer: olsaydı, mıydı. Soru eki «mi» de kişi eki alır: mıyım, mıyız, mıdır."""),
sorular=Q("""
«ـدر» اكی نه ایله یازیلیر؟|«-dır» eki ne ile yazılır?|دال و را ایله|تا و را ایله|دال و یا ایله
«خسته‌در» ده اك نیچون آیری؟|«Hastadır»da ek niçin ayrı?|كلمه ها ایله بیتدیكی ایچون|كلمه اوزون اولدیغی ایچون|كلمه عربی اولدیغی ایچون
«ایدی» ناصل یازیلیر؟|«İdi» nasıl yazılır?|چوغی زمان آیری|هپ بیتیشیك|هیچ یازیلماز
«ایدیڭز» هانكی كیشی ایچوندر؟|«İdiniz» hangi kişi içindir?|سز|بز|اونلر
بیتیشیك یازیلنجه آرایه نه كیریر؟|Bitişik yazılınca araya ne girer?|«ی»|«ن»|«و»""")),
kur=kur("""
Ben gençliğimde asker idim.|بن كنجلكمده عسكر ایدم.|ایدی سز
Dede asker imiş!|دده عسكر ایمش!|ایدیڭز ننه
Yol çok uzun idi.|یول چوق اوزون ایدی.|قیصه ایسه
Sağlığımız iyi ise, yazın yine geliriz.|صاغلغمز ایو ایسه، یازین ینه كلیرز.|ایمش قیشین"""),
kelimeler=kelime("""
كنجلك|gençlik|gençlik|isim|Türkçe|انسانڭ كنج اولدیغی زمان|insanın genç olduğu zaman|بن كنجلكمده عسكر ایدم.|Ben gençliğimde asker idim.||كنجلك كنجلكمده
آرقداش|arkadaş|arkadaş|isim|Türkçe|برابر ایشله‌ین، برابر یاشایان|beraber işleyen, beraber yaşayan|قهرمان اولانلر آرقداشلرم ایدی.|Kahraman olanlar arkadaşlarım idi.||آرقداش آرقداشلرم
زمان|zaman|zaman|isim|Arapça|وقت|vakit|ننه او زمانلری خاطرلادی.|Nine o zamanları hatırladı.||زمان زمانلری
دور|devir|devir|isim|Arapça|تاریخڭ بر پارچه‌سی|tarihin bir parçası|او دور چوق كوچ ایدی.|O devir çok güç idi.||دور
حكایه|hikâye|hikâye|isim|Arapça|آڭلاتیلان بر واقعه|anlatılan bir vak'a|آیشه بو حكایه‌یی دیڭلیوردی.|Ayşe bu hikâyeyi dinliyordu.||حكایه حكایه‌یی حكایه‌لر حكایه‌سنه
قهرمان|kahraman|kahraman|isim|Farsça|یوركلی و فداكار كیمسه|yürekli ve fedakâr kimse|قهرمان اولان بن دكلدم.|Kahraman olan ben değildim.||قهرمان
عسكر|asker|asker|isim|Arapça|وطنی قوروین كیمسه|vatanı koruyan kimse|دده كنجلكنده عسكر ایمش.|Dede gençliğinde asker imiş.||عسكر
سفر|sefer|sefer|isim|Arapça|اوزون یولجیلق، عسكری یوریش|uzun yolculuk, askerî yürüyüş|بر سفره كیتمشدك.|Bir sefere gitmiştik.||سفر سفره
حرب|harp|savaş|isim|Arapça|ایكی طرفڭ دوكوشمه‌سی|iki tarafın dövüşmesi|حربده قورقدیڭز می؟|Harpte korktunuz mu?||حرب حربده
ممكن|mümkün|mümkün|sıfat|Arapça|اولابیلیر|olabilir|قورقممق ممكن دكل ایدی.|Korkmamak mümkün değil idi.||ممكن
كنج|genç|genç|sıfat|Türkçe|یاشی آز اولان|yaşı az olan|سز كنجكن نه ایدیڭز؟|Siz gençken ne idiniz?||كنج كنجكن
یاشلی|yaşlı|yaşlı|sıfat|Türkçe|یاشی چوق اولان|yaşı çok olan|یاشلی ایسه‌م ده ینه كلیرم.|Yaşlı isem de yine gelirim.||یاشلی
مسعود|mesut|mutlu|sıfat|Arapça|سوینجلی|sevinçli|هپسی مسعود ایدی.|Hepsi mesut idi.||مسعود
شاشقین|şaşkın|şaşkın|sıfat|Türkçe|بر شیئه حیرت ایتمش|bir şeye hayret etmiş|علی شاشقین ایدی.|Ali şaşkın idi.||شاشقین
خاطرلامق|hatırlamak|hatırlamak|fiil|Arapça|اسكی بر شیئی عقله كتیرمك|eski bir şeyi akla getirmek|ننه او زمانلری خاطرلادی.|Nine o zamanları hatırladı.||خاطرلامق خاطرلادی
دیڭله‌مك|dinlemek|dinlemek|fiil|Türkçe|قولاق ویروب ایشیتمك|kulak verip işitmek|آیشه حكایه‌یی دیڭلیوردی.|Ayşe hikâyeyi dinliyordu.||دیڭله‌مك دیڭلیوردی
كولومسه‌مك|gülümsemek|gülümsemek|fiil|Türkçe|سسسزجه كولمك|sessizce gülmek|دده كولومسه‌دی.|Dede gülümsedi.||كولومسه‌مك كولومسه‌دی
اوزاقلاشمق|uzaklaşmak|uzaklaşmak|fiil|Türkçe|اوزاغه كیتمك|uzağa gitmek|واپور یاواش یاواش اوزاقلاشدی.|Vapur yavaş yavaş uzaklaştı.||اوزاقلاشمق اوزاقلاشدی
آڭمق|anmak|anmak|fiil|Türkçe|بر كیمسه‌یی خیرله خاطرلامق|bir kimseyi hayırla hatırlamak|بویوك آدملری هر زمان آڭارز.|Büyük adamları her zaman anarız.||آڭمق آڭارز
اینانمق|inanmak|inanmak|fiil|Türkçe|بر شیئڭ طوغرو اولدیغنی قبول ایتمك|bir şeyin doğru olduğunu kabul etmek|حكایه‌سنه حالا اینانه‌میورم!|Hikâyesine hâlâ inanamıyorum!||اینانمق اینانه‌میورم"""),
hikaye=dict(baslik="دده‌نڭ حكایه‌سی",baslikTr="Dedenin Hikâyesi",paragraflar=P("""
مسافرلرڭ صوڭ آقشامی ایدی. هپسی صوبه‌نڭ یاننده اوطوریوردی. علی: «دده، سز كنجكن نه ایدیڭز؟» دیه صوردی.|Misafirlerin son akşamı idi. Hepsi sobanın yanında oturuyordu. Ali: «Dede, siz gençken ne idiniz?» diye sordu.
دده كولومسه‌دی: «بن كنجلكمده عسكر ایدم. بر سفره كیتمشدك. یول چوق اوزون ایدی» دیدی. علی شاشقین ایدی: «دده عسكر ایمش!»|Dede gülümsedi: «Ben gençliğimde asker idim. Bir sefere gitmiştik. Yol çok uzun idi» dedi. Ali şaşkın idi: «Dede asker imiş!»
«حربده قورقدیڭز می دده؟» دده: «قورقممق ممكن دكل ایدی. فقط قهرمان اولان بن دكلدم؛ آرقداشلرم ایدی.»|«Harpte korktunuz mu Dede?» Dede: «Korkmamak mümkün değil idi. Fakat kahraman olan ben değildim; arkadaşlarım idi.»
ننه ده او زمانلری خاطرلادی: «دده‌ڭز كلنجه‌یه قدر هر كون یولی كوزلردم. او دور چوق كوچ ایدی.»|Nine de o zamanları hatırladı: «Dedeniz gelinceye kadar her gün yolu gözlerdim. O devir çok güç idi.»
آیشه بو حكایه‌یی دیڭلیوردی. «بن ده اولسه‌یدم قورقاردم!» دیدی. دده: «سز كوچك ایسه‌ڭز ده، بو حكایه‌لر سزڭدر» دیدی.|Ayşe bu hikâyeyi dinliyordu. «Ben de olsaydım korkardım!» dedi. Dede: «Siz küçük iseniz de, bu hikâyeler sizindir» dedi.
ایرتسی صباح هپسی اسكله‌یه كیتدیلر. ننه: «یاشلی ایسه‌م ده یازین ینه كلیرم» دیدی.|Ertesi sabah hepsi iskeleye gittiler. Nine: «Yaşlı isem de yazın yine gelirim» dedi.
واپور یاواش یاواش اوزاقلاشدی. علی: «دده‌مڭ حكایه‌سنه حالا اینانه‌میورم!» دیدی. بابا: «بویوك آدملری هر زمان آڭارز» دیدی. هپسی مسعود ایدی.|Vapur yavaş yavaş uzaklaştı. Ali: «Dedemin hikâyesine hâlâ inanamıyorum!» dedi. Baba: «Büyük adamları her zaman anarız» dedi. Hepsi mesut idi."""),
sorular=Q("""
علی دده‌یه نه صوردی؟|Ali Dede'ye ne sordu?|كنجكن نه ایدیڭز؟|نره‌یه كیدییورسڭز؟|نه ییدیڭز؟
دده كنجلكنده نه ایدی؟|Dede gençliğinde ne idi?|عسكر|بالقجی|معلم
دده‌یه كوره قهرمان اولانلر كیم ایدی؟|Dede'ye göre kahraman olanlar kim idi?|آرقداشلری|كندیسی|ننه
ننه هر كون نه یاپاردی؟|Nine her gün ne yapardı?|یولی كوزلردی|مكتوب یازاردی|بالق طوتاردی
دده حكایه‌لر ایچون نه دیدی؟|Dede hikâyeler için ne dedi?|سزڭدر|اونوتڭ|یالاندر
ننه نه وقت ینه كله‌جك؟|Nine ne vakit yine gelecek?|یازین|قیشین|هیچ كلمیه‌جك
واپور اوزاقلاشنجه علی نه دیدی؟|Vapur uzaklaşınca Ali ne dedi?|حكایه‌یه حالا اینانه‌میورم|آچیقدم|اویومق ایستیورم"""),
ozet=dict(tr="Son akşam Dede gençliğinde asker olduğunu ve sefere gittiğini anlattı; ertesi sabah Dede ile Nine iskeleden uğurlandı.",parca="دده كنجلكنده عسكر ایمش و ایرتسی صباح اوغورلاندیلر.".split(),sahte=["بالقجی","قالدیلر"])))
yaz(U)
