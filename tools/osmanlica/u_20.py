# Ünite 20 (Bölüm II, 11) — Fiilimsiler. Kaide kaynağı: İÜ AUZEF «Osmanlı Türkçesi» ders kitabı
# (kevserhavuzu.com/documents/1-osmanli-turkcesi-185.pdf: -an/-en قاچان، كچن, ünlüden sonra یان: یاشایان; -ınca/-ince باغیرنجه، دویرنجه;
# -ıp/-ip قاچوب، كچوب; -arak/-erek ـه رق / ـه رك (دله رك); -dığı/-diği قیردیغی، كیردیكی).
# Tanık: اولان (146)، اولوب (168)، كلوب، كلنجه، كلدیكی، ایتدیكی، اولدیغی، كوره‌رك (kaynak/tanik.json). dalga = طالغه, doğru = طوغرو (7. ünite).
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-20",
giris=dict(baslik="Boğaz'da Bir Gün",cumleler=C("""
بوغازه كیدن واپوره بیندیلر.|Boğaz'a giden vapura bindiler.
علی اوسته چیقوب منظره‌یی سیر ایتدی.|Ali üste çıkıp manzarayı seyir etti.
قایق طالغه‌لرڭ اوستنده صاللانه‌رق كیدییوردی.|Kayık dalgaların üstünde sallanarak gidiyordu.
صباح اولنجه هپسی اسكله‌یه كیتدیلر.|Sabah olunca hepsi iskeleye gittiler.
بو كون كوردیكم شیلری هیچ اونوتمیه‌جغم!|Bu gün gördüğüm şeyleri hiç unutmayacağım!""")),
gramer=dict(baslik="Fiilimsiler: -an, -dığı, -ıp, -arak, -ınca",
aciklama="<p>Fiilden yapılıp cümlede sıfat ya da zarf gibi kullanılan kelimelere <b>fiilimsi</b> denir.</p><p><b>Kaide 1 — -an, -en:</b> Kalın fiilde <span class='fa'>ـان</span>: <span class='fa'>قاچان</span> «kaçan»; ince fiilde yalnız <span class='fa'>ـن</span>: <span class='fa'>كچن</span> «geçen», <span class='fa'>كیدن</span> «giden». Ünlüyle biten fiilde <span class='fa'>ـیان</span>: <span class='fa'>یاشایان</span> «yaşayan», <span class='fa'>بكله‌ین</span> «bekleyen».</p><p><b>Kaide 2 — -dığı, -diği:</b> Kalın fiilde <b>gayn</b> ile <span class='fa'>ـدیغی</span>: <span class='fa'>قیردیغی</span> «kırdığı», <span class='fa'>اولدیغی</span> «olduğu»; ince fiilde <b>kef</b> ile <span class='fa'>ـدیكی</span>: <span class='fa'>كیردیكی</span> «girdiği». Başka iyelik ekleriyle: <span class='fa'>كوردیكم</span> «gördüğüm», <span class='fa'>كوردیكڭز</span> «gördüğünüz».</p><p><b>Kaide 3 — -ıp, -ip:</b> Ünlü <b>vav</b> ile: <span class='fa'>قاچوب</span> «kaçıp», <span class='fa'>كچوب</span> «geçip», <span class='fa'>چیقوب</span> «çıkıp».</p><p><b>Kaide 4 — -arak, -erek:</b> Başındaki a/e he ile: kalın <span class='fa'>ـه‌رق</span>: <span class='fa'>یاره‌رق</span> «yararak»; ince <span class='fa'>ـه‌رك</span>: <span class='fa'>كوره‌رك</span> «görerek».</p><p><b>Kaide 5 — -ınca, -ince:</b> Araya giren ünlü yazılmaz: <span class='fa'>ـنجه</span>: <span class='fa'>باغیرنجه</span> «bağırınca», <span class='fa'>كلنجه</span> «gelince».</p>",
tablolar=[dict(baslik="Sıfat gibi kullanılanlar",satirlar=[["Ek","Kalın","İnce"],["-an, -en","قاچان","كچن"],["ünlüden sonra","یاشایان","بكله‌ین"],["-dığı, -diği","قیردیغی","كیردیكی"],["-dığım, -diğim","اولدیغم","كوردیكم"]]),
 dict(baslik="Zarf gibi kullanılanlar",satirlar=[["Ek","Yazılış","Okunuşu"],["-ıp","قاچوب","kaçıp"],["-ip","كچوب","geçip"],["-arak","یاره‌رق","yararak"],["-erek","كوره‌رك","görerek"],["-ınca","باغیرنجه","bağırınca"],["-ince","كلنجه","gelince"]])],
kartBaslik="Fiilimsi ekleri (dokun, dinle)",
kartlar=[["ـان / ـن","-an, -en","giden"],["ـدیغی / ـدیكی","-dığı, -diği","olduğu"],["ـوب","-ıp, -ip","çıkıp"],["ـه‌رق / ـه‌رك","-arak, -erek","görerek"],["ـنجه","-ınca, -ince","gelince"]],
notlar=["<b>-ıp'ta vav:</b> Okunuşu ı, i olsa da eski imlâ <span class='fa'>و</span> yazar: <span class='fa'>اولوب</span> «olup», <span class='fa'>كلوب</span> «gelip». Gerçek metinlerde en sık geçen kelimelerdendir.","<b>Kaf mı, gayn mı, kef mi?</b> <span class='fa'>اولدیغی</span> (kalın, gayn) – <span class='fa'>كلدیكی</span> (ince, kef).","<b>Olumsuzda he düşer:</b> <span class='fa'>اونوتمیه‌جغم</span> «unutmayacağım», <span class='fa'>یورولمدی</span> «yorulmadı»."],
ornekler=C("""
كیدن|giden|
یاشایان|yaşayan|
اولدیغی|olduğu|
كوردیكم|gördüğüm|
چیقوب|çıkıp|
یاره‌رق|yararak|
كوره‌رك|görerek|
كلنجه|gelince|
بوغازه كیدن واپوره بیندیلر.|Boğaz'a giden vapura bindiler.
علی اوسته چیقوب منظره‌یی سیر ایتدی.|Ali üste çıkıp manzarayı seyir etti.""")),
bosluk=bosluk("""
بوغازه ___ واپوره بیندیلر.|كیدن|كیدان|كیدیكی|Boğaz'a giden vapura bindiler.
علی اوسته ___ منظره‌یی سیر ایتدی.|چیقوب|چیقیب|چیقه‌جق|Ali üste çıkıp manzarayı seyir etti.
واپور ماوی صولری ___ ایلرله‌دی.|یاره‌رق|یارارق|یاره‌رك|Vapur mavi suları yararak ilerledi.
صباح ___ هپسی اسكله‌یه كیتدیلر.|اولنجه|اولونجه|اولنجا|Sabah olunca hepsi iskeleye gittiler.
«شو ___ قلعه چوق اسكیدر.»|كوردیكڭز|كوردیغڭز|كوره‌رك|«Şu gördüğünüz kale çok eskidir.»
«هوانڭ صیجاق ___ بر كون بكله.»|اولدیغی|اولدیكی|اولوب|«Havanın sıcak olduğu bir gün bekle.»
«بو كون ___ شیلری هیچ اونوتمیه‌جغم!»|كوردیكم|كوردیغم|كوروب|«Bu gün gördüğüm şeyleri hiç unutmayacağım!»
كورك ___ بالقجیلر ال صاللادیلر.|چكن|چكان|چكوب|Kürek çeken balıkçılar el salladılar."""),
secim=secim("""
قاچان|قاچن|Kalın fiilde -an eki ـان.|«Kaçan» hangisi?
كچن|كچان|İnce fiilde -en eki yalnız ـن.|«Geçen» hangisi?
یاشایان|یاشان|Ünlüden sonra ـیان.|«Yaşayan» hangisi?
قیردیغی|قیردیكی|Kalın fiilde -dığı gayn ile.|«Kırdığı» hangisi?
كیردیكی|كیردیغی|İnce fiilde -diği kef ile.|«Girdiği» hangisi?
قاچوب|قاچیب|-ıp ekinde vav yazılır.|«Kaçıp» hangisi?
باغیرنجه|باغیرینجه|-ınca'da araya giren ünlü yazılmaz.|«Bağırınca» hangisi?
كوره‌رك|كوره‌رق|İnce fiilde -erek kef ile.|«Görerek» hangisi?"""),
diyaloglar=[dict(baslik="Vapurda",durum="Dede, Nine ve Ali Boğaz vapurunun üst katında; manzarayı seyrediyorlar.",kisiler={"Ali":1,"Dede":3,"Nine":4},satirlar=D("""
Ali|دده، شو كوردیكم بویوك بنا نه؟|Dede, şu gördüğüm büyük bina ne?
Dede|او اسكی بر سرای. پادشاهلرڭ اوطوردیغی یر ایمش.|O eski bir saray. Padişahların oturduğu yer imiş.
Nine|باق علی، یلكنی آچیق بر قایق كچیور.|Bak Ali, yelkeni açık bir kayık geçiyor.
Ali|قایقده‌كی آدملر كورك چكه‌رك ایلرلیور.|Kayıktaki adamlar kürek çekerek ilerliyor.
Dede|طالغه‌لر بویوك، دقت ایده‌رك اوطور.|Dalgalar büyük, dikkat ederek otur.
Ali|صو نه قدر درین و ماوی!|Su ne kadar derin ve mavi!
Nine|بن كنجكن بو منظره‌یی سیر ایتمكی چوق سوردم.|Ben gençken bu manzarayı seyir etmeyi çok severdim.
Ali|ننه، یوزمكی بیلیر میسڭز؟|Nine, yüzmeyi bilir misiniz?
Nine|كنجكن بیلیردم، شمدی یورولورم.|Gençken bilirdim, şimdi yorulurum.
Dede|كونش باتمغه باشلادی. كوك قیزیل اولدی.|Güneş batmağa başladı. Gök kızıl oldu.
Ali|ساحلده‌كی آدملر بزه ال صاللیور!|Sahildeki adamlar bize el sallıyor!
Dede|اسكله‌یه یاناشنجه بز ده اینوب اوه دونه‌جكز.|İskeleye yanaşınca biz de inip eve döneceğiz."""))],
esle=esle("""
هپسی نره‌یه كیتدیلر؟|اسكله‌یه.
ساحلده نه واردی؟|سرایلر و قوناقلر.
قایقده‌كی آدملر نه یاپیوردی؟|كورك چكیوردی.
صو ناصل ایدی؟|درین و ماوی.
آقشامه طوغرو نه اولدی؟|كونش باتدی.
دده یورولنجه نه یاپدی؟|صیره‌یه اوزاندی."""),
okuma=dict(baslik="صفت فعل",baslikTr="Fiilimsiler",paragraflar=P("""
«ـان» و «ـن» اكلری فعلدن صفت یاپار: قاچان، كچن، كیدن. سسلیدن صوكره «ـیان» اولور: یاشایان، بكله‌ین.|«-an» ve «-en» ekleri fiilden sıfat yapar: kaçan, geçen, giden. Sesliden sonra «-yan» olur: yaşayan, bekleyen.
«ـدیغی» و «ـدیكی» اكلری ده بویله‌در: قیردیغی، كیردیكی، اولدیغی. قالین فعلده غین، اینجه فعلده كاف یازیلیر.|«-dığı» ve «-diği» ekleri de böyledir: kırdığı, girdiği, olduğu. Kalın fiilde gayn, ince fiilde kef yazılır.
«ـوب»، «ـه‌رق» و «ـنجه» ایكی ایشی باغلار: چیقوب، كوره‌رك، كلنجه. «ـوب» اكنده هپ واو یازیلیر: قاچوب، كچوب.|«-ıp», «-arak» ve «-ınca» iki işi bağlar: çıkıp, görerek, gelince. «-ıp» ekinde hep vav yazılır: kaçıp, geçip."""),
sorular=Q("""
«كیدن» كلمه‌سنده هانكی اك وار؟|«Giden» kelimesinde hangi ek var?|«ـن»|«ـوب»|«ـنجه»
سسلیدن صوكره «ـان» ناصل اولور؟|Sesliden sonra «-an» nasıl olur?|«ـیان»|«ـن»|«ـوان»
«قیردیغی» ده نیچون غین وار؟|«Kırdığı»nda niçin gayn var?|فعل قالین اولدیغی ایچون|فعل اینجه اولدیغی ایچون|كلمه قیصه اولدیغی ایچون
«ـوب» اكنده هانكی حرف یازیلیر؟|«-ıp» ekinde hangi harf yazılır?|واو|یا|الف
«كلنجه» ده هانكی اك وار؟|«Gelince»de hangi ek var?|«ـنجه»|«ـه‌رق»|«ـدیكی»""")),
kur=kur("""
Boğaz'a giden vapura bindiler.|بوغازه كیدن واپوره بیندیلر.|كلن اینمدیلر
Ali üste çıkıp manzarayı seyir etti.|علی اوسته چیقوب منظره‌یی سیر ایتدی.|چیقه‌رق اینوب
Kayık dalgaların üstünde sallanarak gidiyordu.|قایق طالغه‌لرڭ اوستنده صاللانه‌رق كیدییوردی.|صاللانوب كلدی
Bu gün gördüğüm şeyleri hiç unutmayacağım!|بو كون كوردیكم شیلری هیچ اونوتمیه‌جغم!|كوردیغم اونوتدم"""),
kelimeler=kelime("""
بوغاز|boğaz|boğaz|isim|Türkçe|ایكی دڭزی باغلایان طار صو یولی|iki denizi bağlayan dar su yolu|هپسی بوغازی كزمك ایچون كیتدیلر.|Hepsi Boğaz'ı gezmek için gittiler.||بوغاز بوغازی
قایق|kayık|kayık|isim|Türkçe|كوچك صو طاشیتی|küçük su taşıtı|بر قایق یلكنلرینی آچمش.|Bir kayık yelkenlerini açmış.||قایق قایقله
طالغه|dalga|dalga|isim|Türkçe|دڭزڭ قالقوب اینن صویی|denizin kalkıp inen suyu|قایق طالغه‌لرڭ اوستنده صاللانیوردی.|Kayık dalgaların üstünde sallanıyordu.||طالغه طالغه‌لرڭ
سرای|saray|saray|isim|Farsça|پادشاهلرڭ اوطوردیغی بویوك او|padişahların oturduğu büyük ev|ساحلده اسكی سرایلر واردی.|Sahilde eski saraylar vardı.||سرای سرایلر
قلعه|kale|kale|isim|Arapça|دیواری بویوك، اسكی بر بنا|duvarı büyük, eski bir bina|دده تپه‌ده‌كی بر قلعه‌یی كوستردی.|Dede tepedeki bir kaleyi gösterdi.||قلعه قلعه‌یی
منظره|manzara|manzara|isim|Arapça|كوزڭ كوردیكی كوزل یر|gözün gördüğü güzel yer|علی منظره‌یی سیر ایتدی.|Ali manzarayı seyir etti.||منظره منظره‌یی
ساحل|sahil|kıyı|isim|Arapça|دڭزڭ كناری|denizin kenarı|ساحلده اسكی قوناقلر واردی.|Sahilde eski konaklar vardı.||ساحل ساحلده
یلكن|yelken|yelken|isim|Türkçe|قایغی روزكارله یوریتن بز|kayığı rüzgârla yürüten bez|قایق یلكنلرینی آچمش.|Kayık yelkenlerini açmış.||یلكن یلكنلرینی
كورك|kürek|kürek|isim|Türkçe|قایغی یوریتمكه یارایان اوزون آغاج|kayığı yürütmeğe yarayan uzun ağaç|كورك چكن بالقجیلر ال صاللادیلر.|Kürek çeken balıkçılar el salladılar.||كورك
ماوی|mavi|mavi|sıfat|Arapça|كوكڭ رنكی|göğün rengi|صو درین و ماوی ایدی.|Su derin ve mavi idi.||ماوی
درین|derin|derin|sıfat|Türkçe|دیبی چوق آشاغیده اولان|dibi çok aşağıda olan|صو درین ایدی.|Su derin idi.||درین
قیزیل|kızıl|kızıl|sıfat|Türkçe|قیرمزی‌یه یاقین|kırmızıya yakın|آقشام كوك قیزیل اولدی.|Akşam gök kızıl oldu.||قیزیل
سیر|seyir|seyir|isim|Arapça|ذوقله باقمه|zevkle bakma|علی منظره‌یی سیر ایتدی.|Ali manzarayı seyir etti.||سیر
كزمك|gezmek|gezmek|fiil|Türkçe|بر یری دولاشمق|bir yeri dolaşmak|بوغازی كزمك ایچون كیتدیلر.|Boğaz'ı gezmek için gittiler.||كزمك
یوزمك|yüzmek|yüzmek|fiil|Türkçe|صو ایچنده ایلرله‌مك|su içinde ilerlemek|دڭزده یوزمك ایستردم!|Denizde yüzmek isterdim!||یوزمك
باتمق|batmak|batmak|fiil|Türkçe|كونش ایچون: كوزدن غائب اولمق|güneş için: gözden gâib olmak|كونش باتمغه باشلادی.|Güneş batmağa başladı.||باتمق باتمغه
صاللامق|sallamak|sallamak|fiil|Türkçe|بر شیئی صاغه صوله اویناتمق|bir şeyi sağa sola oynatmak|بالقجیلر ال صاللادیلر.|Balıkçılar el salladılar.||صاللامق صاللادیلر
یورولمق|yorulmak|yorulmak|fiil|Türkçe|قوتی آزالمق|kuvveti azalmak|دده یورولمشدی.|Dede yorulmuştu.||یورولمق یورولمشدی
اوزانمق|uzanmak|uzanmak|fiil|Türkçe|بویلو بویینه یاتمق|boylu boyuna yatmak|دده صیره‌یه اوزانوب كوزلرینی قاپادی.|Dede sıraya uzanıp gözlerini kapadı.||اوزانمق اوزانوب
قوناق|konak|konak|isim|Türkçe|بویوك و كنیش او|büyük ve geniş ev|ساحلده اسكی قوناقلر واردی.|Sahilde eski konaklar vardı.||قوناق قوناقلر"""),
hikaye=dict(baslik="بوغازده بر كون",baslikTr="Boğaz'da Bir Gün",paragraflar=P("""
صباح اولنجه هپسی بوغازی كزمك ایچون اسكله‌یه كیتدیلر. اوراده بكله‌ین واپوره بیندیلر.|Sabah olunca hepsi Boğaz'ı gezmek için iskeleye gittiler. Orada bekleyen vapura bindiler.
واپور ماوی صولری یاره‌رق ایلرله‌دی. علی اوسته چیقوب منظره‌یی سیر ایتدی. ساحلده اسكی سرایلر و قوناقلر واردی.|Vapur mavi suları yararak ilerledi. Ali üste çıkıp manzarayı seyir etti. Sahilde eski saraylar ve konaklar vardı.
دده تپه‌ده‌كی بر قلعه‌یی كوستردی: «شو كوردیكڭز قلعه چوق اسكیدر» دیدی.|Dede tepedeki bir kaleyi gösterdi: «Şu gördüğünüz kale çok eskidir» dedi.
صو درین و ماوی ایدی. بر قایق یلكنلرینی آچمش، طالغه‌لرڭ اوستنده صاللانه‌رق كیدییوردی. كورك چكن بالقجیلر ال صاللادیلر.|Su derin ve mavi idi. Bir kayık yelkenlerini açmış, dalgaların üstünde sallanarak gidiyordu. Kürek çeken balıkçılar el salladılar.
علی: «بن ده بویله بر قایقله دڭزده یوزمك ایستردم!» دیدی. ننه: «یوزمك ایچون هوانڭ صیجاق اولدیغی بر كون بكله» دیدی.|Ali: «Ben de böyle bir kayıkla denizde yüzmek isterdim!» dedi. Nine: «Yüzmek için havanın sıcak olduğu bir gün bekle» dedi.
آقشامه طوغرو كونش باتمغه باشلادی. كوك قیزیل اولدی. دده یورولمشدی، صیره‌یه اوزانوب كوزلرینی قاپادی.|Akşama doğru güneş batmağa başladı. Gök kızıl oldu. Dede yorulmuştu, sıraya uzanıp gözlerini kapadı.
واپور اسكله‌یه یاناشنجه هپسی اینوب اوه دوندیلر. علی: «بو كون كوردیكم شیلری هیچ اونوتمیه‌جغم!» دیدی.|Vapur iskeleye yanaşınca hepsi inip eve döndüler. Ali: «Bu gün gördüğüm şeyleri hiç unutmayacağım!» dedi."""),
sorular=Q("""
هپسی نه ایچون اسكله‌یه كیتدیلر؟|Hepsi ne için iskeleye gittiler?|بوغازی كزمك ایچون|بالق آلمق ایچون|كویه كیتمك ایچون
علی اوسته چیقوب نه یاپدی؟|Ali üste çıkıp ne yaptı?|منظره‌یی سیر ایتدی|اویودی|كتاب اوقودی
ساحلده نه واردی؟|Sahilde ne vardı?|اسكی سرایلر و قوناقلر|یالڭز آغاجلر|بویوك واپورلر
قایق ناصل كیدییوردی؟|Kayık nasıl gidiyordu?|طالغه‌لرڭ اوستنده صاللانه‌رق|چوق تیز|هیچ قیمیلدامادن
ننه یوزمك ایچون نه دیدی؟|Nine yüzmek için ne dedi?|صیجاق بر كون بكله|شمدی یوز|هیچ یوزمه
آقشامه طوغرو كوك ناصل اولدی؟|Akşama doğru gök nasıl oldu?|قیزیل|ماوی|قره
دده یورولنجه نه یاپدی؟|Dede yorulunca ne yaptı?|صیره‌یه اوزاندی|یوزدی|قایغه بیندی"""),
ozet=dict(tr="Aile Dede ve Nine ile Boğaz'da vapur gezisi yaptı; saraylar, kale, yelkenli kayıklar gördüler, akşam güneş batarken eve döndüler.",parca="هپسی واپورله بوغازی كزدیلر و آقشام اوه دوندیلر.".split(),sahte=["قایقله","یوزدیلر"])))
yaz(U)
