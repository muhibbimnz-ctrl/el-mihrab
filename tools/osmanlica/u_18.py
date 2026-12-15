# Ünite 18 (Bölüm II, 9) — Şimdiki ve Geniş Zaman. Kaide kaynağı: İÜ AUZEF «Osmanlı Türkçesi» ders kitabı
# (kevserhavuzu.com/documents/1-osmanli-turkcesi-185.pdf: -yor كلیورم; kök bitişmeyen harfle bitiyorsa ی eklenir كیدییور;
# geniş zaman -ar ار، -er ر، -ır/-ir یر، -ur ور: آلیرم، ویریرم، بولورم; eski dönemde -ır yerine -ur yazılmış).
# Olumsuz geniş zaman tanıkla (kaynak/tanik.json): اولماز (16)، اولمز (11)، كلمز (7)، بیلمز (5); كیدر (12)، ایدر (75)، كلیر، اوقور.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-18",
giris=dict(baslik="Sahaf Dükkânında",cumleler=C("""
علی دكانه كلیور.|Ali dükkâna geliyor.
احمد افندی هر صباح دكانی آچار.|Ahmed Efendi her sabah dükkânı açar.
بن ده یاردیم ایدییورم!|Ben de yardım ediyorum!
یازمه‌لری صیق آلیرم.|Yazmaları sık alırım.
بو كتاب صاتیلماز.|Bu kitap satılmaz.""")),
gramer=dict(baslik="Şimdiki ve Geniş Zaman",
aciklama="<p><b>Kaide 1 — Şimdiki zaman (-yor):</b> <span class='fa'>ـیور</span>: <span class='fa'>كلیور</span> «geliyor», <span class='fa'>اوقویور</span> «okuyor». Fiilin kökü <b>bitişmeyen</b> bir harfle (د، ر، ز، و…) bitiyorsa bir <span class='fa'>ی</span> daha yazılır: <span class='fa'>كیدییور</span> «gidiyor», <span class='fa'>ایدییور</span> «ediyor», <span class='fa'>كیرییور</span> «giriyor». Kişi ekleri: <span class='fa'>كلیورم</span>، <span class='fa'>كلیورسڭ</span>، <span class='fa'>كلیور</span>، <span class='fa'>كلیورز</span>، <span class='fa'>كلیورسڭز</span>، <span class='fa'>كلیورلر</span>.</p><p><b>Kaide 2 — Geniş zaman:</b> -ar <span class='fa'>ـار</span>: <span class='fa'>یازار</span> «yazar»; -er yalnız <span class='fa'>ـر</span>: <span class='fa'>كچر</span> «geçer», <span class='fa'>كیدر</span> «gider»; -ır, -ir <span class='fa'>ـیر</span>: <span class='fa'>آلیر</span> «alır», <span class='fa'>ویریر</span> «verir»; -ur, -ür <span class='fa'>ـور</span>: <span class='fa'>بولور</span> «bulur», <span class='fa'>اولور</span> «olur». Ünlüden sonra yalnız <span class='fa'>ر</span>: <span class='fa'>اوقور</span> «okur». Eski metinlerde -ır yerine -ur yazıldığı da görülür.</p><p><b>Kaide 3 — Olumsuz geniş zaman:</b> Kalın fiilde <span class='fa'>ـماز</span>: <span class='fa'>اولماز</span> «olmaz»; ince fiilde <span class='fa'>ـمز</span>: <span class='fa'>كلمز</span> «gelmez». «Ben» için: <span class='fa'>آلمام</span> «almam».</p>",
tablolar=[dict(baslik="Şimdiki zaman",satirlar=[["Kişi","gelmek","gitmek"],["ben","كلیورم","كیدییورم"],["sen","كلیورسڭ","كیدییورسڭ"],["o","كلیور","كیدییور"],["biz","كلیورز","كیدییورز"],["siz","كلیورسڭز","كیدییورسڭز"],["onlar","كلیورلر","كیدییورلر"]]),
 dict(baslik="Geniş zaman",satirlar=[["Ek","Yazılış","Okunuşu"],["-ar","یازار","yazar"],["-er","كچر","geçer"],["-ır","آلیر","alır"],["-ir","ویریر","verir"],["-ur","بولور","bulur"],["ünlüden sonra -r","اوقور","okur"],["olumsuz, kalın","اولماز","olmaz"],["olumsuz, ince","كلمز","gelmez"]])],
kartBaslik="Zaman ekleri (dokun, dinle)",
kartlar=[["ـیور","şimdiki zaman","geliyor"],["ـار","geniş: -ar","yazar"],["ـر","geniş: -er","geçer"],["ـیر","geniş: -ır, -ir","alır"],["ـور","geniş: -ur, -ür","bulur"],["ـماز / ـمز","olumsuz geniş","olmaz"]],
notlar=["<b>Bitişmeyen harften sonra iki ی:</b> <span class='fa'>كلیور</span> ama <span class='fa'>كیدییور</span>. Lam bitişir, dal bitişmez.","<b>Geniş zaman ne anlatır?</b> Hep olan işi: <span class='fa'>احمد افندی هر صباح دكانی آچار</span>. Şimdiki zaman şu anı: <span class='fa'>علی دكانه كلیور</span>.","<b>-ar mı, -ır mı?</b> Yazılış söyleyişi izler: <span class='fa'>یازار</span>، <span class='fa'>آلیر</span>. Bilmediğin fiilde sözlüğe ya da tanığa bak."],
ornekler=C("""
كلیور|geliyor|
كیدییور|gidiyor|
یازار|yazar|
كچر|geçer|
آلیر|alır|
بولور|bulur|
اولماز|olmaz|
كلمز|gelmez|
علی دكانه كلیور.|Ali dükkâna geliyor.
احمد افندی هر صباح دكانی آچار.|Ahmed Efendi her sabah dükkânı açar.""")),
bosluk=bosluk("""
علی مكتبدن چیقوب دكانه ___.|كلیور|كلییور|كلیوز|Ali mektepten çıkıp dükkâna geliyor.
«بابا، بن ده یاردیم ___!»|ایدییورم|ایدیورم|ایدییوریم|«Baba, ben de yardım ediyorum!»
بر افندی ایچری ___.|كیرییور|كیریور|كیرور|Bir efendi içeri giriyor.
احمد افندی هر صباح دكانی اركن ___.|آچار|آچر|آچیر|Ahmed Efendi her sabah dükkânı erken açar.
اول توزلری ___.|سیلر|سیلار|سیلیر|Evvel tozları siler.
«بو اثری ییللردر ___!»|آرارم|آراریم|آریرم|«Bu eseri yıllardır ararım!»
«یازمه‌لری صیق آلیرم، باصمه‌لری ___!»|آلمام|آلمم|آلمازم|«Yazmaları sık alırım, basmaları almam!»
«بن ده صحاف ___!»|اولورم|اولیرم|اولارم|«Ben de sahaf olurum!»"""),
secim=secim("""
كلیور|كلییور|Kök bitişen harfle bitiyorsa -yor'dan önce tek ی yazılır.|«Geliyor» hangisi?
كیدییور|كیدیور|Kök bitişmeyen harfle bitince bir ی daha yazılır.|«Gidiyor» hangisi?
یازار|یازر|-ar eki ـار yazılır.|«Yazar» hangisi?
كچر|كچار|-er eki yalnız ـر yazılır.|«Geçer» hangisi?
آلیر|آلر|-ır eki ـیر yazılır.|«Alır» hangisi?
بولور|بولیر|-ur eki ـور yazılır.|«Bulur» hangisi?
اوقور|اوقویر|Ünlüden sonra geniş zaman eki yalnız ر.|«Okur» hangisi?
اولماز|اولمه‌ز|Olumsuz geniş zaman kalın fiilde ـماز.|«Olmaz» hangisi?"""),
diyaloglar=[dict(baslik="Bir Müşteri",durum="Cumartesi öğleden sonra sahaf dükkânı; Ali babasına yardım ediyor, bir efendi içeri giriyor.",kisiler={"Müşteri":5,"Ahmed Efendi":3,"Ali":1},satirlar=D("""
Müşteri|سلام علیكم. اسكی یازمه‌لر صاتیور میسڭز؟|Selâmün aleyküm. Eski yazmalar satıyor musunuz?
Ahmed Efendi|علیكم السلام. اوت، بعضاً یازمه نسخه‌لر ده بولورز.|Aleyküm selâm. Evet, bazen yazma nüshalar da buluruz.
Müşteri|بن قدیم بر اثر آرارم. مؤلفی بللی دكل.|Ben kadîm bir eser ararım. Müellifi belli değil.
Ahmed Efendi|علی، شو صاندیغی آچ. اوراده نادر كتابلر وار.|Ali, şu sandığı aç. Orada nadir kitaplar var.
Ali|بابا، صاندیق چوق توزلی!|Baba, sandık çok tozlu!
Ahmed Efendi|سوپوركه‌یی كتیر، اول توزی سیل.|Süpürgeyi getir, evvel tozu sil.
Müşteri|بو ورقلر نه قدر اسكی!|Bu varaklar ne kadar eski!
Ahmed Efendi|اوت، ایكی یوز ییللق بر نسخه.|Evet, iki yüz yıllık bir nüsha.
Müşteri|بهاسی نه قدر؟|Bahası ne kadar?
Ahmed Efendi|بش یوز غروش. نادر بر اثر.|Beş yüz kuruş. Nadir bir eser.
Müşteri|براز پازارلق ایده‌لم می؟|Biraz pazarlık edelim mi?
Ahmed Efendi|سزڭ ایچون درت یوز اولسون.|Sizin için dört yüz olsun."""))],
esle=esle("""
دكانی هر صباح كیم آچار؟|احمد افندی.
افندی نه ایستیور؟|اسكی بر یازمه.
صاندیق ناصل؟|چوق توزلی.
نسخه قاچ ییللق؟|ایكی یوز ییللق.
بهاسی نه قدر؟|بش یوز غروش.
علی بویوك اولنجه نه اولور؟|صحاف."""),
okuma=dict(baslik="حال و مضارع",baslikTr="Şimdiki ve Geniş Zaman",paragraflar=P("""
شمدی اولان ایشلری «ـیور» ایله سویلرز: كلیور، اوقویور. فعلك كوكی بیتیشمه‌ین بر حرفله بیترسه بر «ی» داها یازیلیر: كیدییور، ایدییور.|Şimdi olan işleri «-yor» ile söyleriz: geliyor, okuyor. Fiilin kökü bitişmeyen bir harfle biterse bir «y» daha yazılır: gidiyor, ediyor.
هر زمان اولان ایشلری كنیش زمان ایله سویلرز: یازار، كچر، آلیر، بولور. سسلیدن صوكره یالڭز «ر» كلیر: اوقور.|Her zaman olan işleri geniş zaman ile söyleriz: yazar, geçer, alır, bulur. Sesliden sonra yalnız «r» gelir: okur.
كنیش زمانڭ اولومسزی «ـماز» و «ـمز»در: اولماز، كلمز. «بن» ایچون: آلمام.|Geniş zamanın olumsuzu «-maz» ve «-mez»dir: olmaz, gelmez. «Ben» için: almam."""),
sorular=Q("""
شمدی اولان ایشلری هانكی اك ایله سویلرز؟|Şimdi olan işleri hangi ek ile söyleriz?|«ـیور»|«ـدی»|«ـمش»
«كیدییور» ده نیچون ایكی «ی» وار؟|«Gidiyor»da niçin iki «y» var?|كوك بیتیشمه‌ین حرفله بیتر|كلمه اوزوندر|كلمه اینجه‌در
«یازار» هانكی زماندر؟|«Yazar» hangi zamandır?|كنیش زمان|شمدیكی زمان|ماضی
سسلیدن صوكره كنیش زمان اكی نه‌در؟|Sesliden sonra geniş zaman eki nedir?|«ر»|«ار»|«ور»
«كلمز» نه دیمكدر؟|«Gelmez» ne demektir?|كلمك عادتی یوق|كلدی|كلیور""")),
kur=kur("""
Ali dükkâna geliyor.|علی دكانه كلیور.|كلدی مكتبه
Ahmed Efendi her sabah dükkânı açar.|احمد افندی هر صباح دكانی آچار.|آچدی آقشام
Ben de yardım ediyorum!|بن ده یاردیم ایدییورم!|ایدیورم سن
Yazmaları sık alırım.|یازمه‌لری صیق آلیرم.|آلارم صاتارم"""),
kelimeler=kelime("""
صحاف|sahaf|sahaf|isim|Arapça|اسكی كتاب آلوب صاتان|eski kitap alıp satan|بن ده صحاف اولورم!|Ben de sahaf olurum!||صحاف
نسخه|nüsha|nüsha|isim|Arapça|بر كتابڭ یازیلمش یا باصیلمش بر طانه‌سی|bir kitabın yazılmış ya basılmış bir tanesi|اسكی بر یازمه نسخه ایستیورم.|Eski bir yazma nüsha istiyorum.||نسخه نسخه‌لر
یازمه|yazma|el yazması|isim|Türkçe|ال ایله یازیلمش كتاب|el ile yazılmış kitap|یازمه‌لر نادردر.|Yazmalar nadirdir.||یازمه یازمه‌لر یازمه‌لری
باصمه|basma|basma|isim|Türkçe|مطبعه‌ده باصیلمش كتاب|matbaada basılmış kitap|باصمه‌لری آلمام!|Basmaları almam!||باصمه باصمه‌لری
توز|toz|toz|isim|Türkçe|اوفاجق قورو طوپراق|ufacık kuru toprak|اول توزلری سیلر.|Evvel tozları siler.||توز توزلری
سوپوركه|süpürge|süpürge|isim|Türkçe|یری تمیزله‌مكه یارایان آلت|yeri temizlemeğe yarayan alet|یری سوپوركه ایله سوپورور.|Yeri süpürge ile süpürür.||سوپوركه
ورق|varak|yaprak|isim|Arapça|كتابڭ بر یاپراغی|kitabın bir yaprağı|ورقلری اینجه‌لر.|Varakları inceler.||ورق ورقلری
مؤلف|müellif|yazar|isim|Arapça|بر كتابی یازان كیمسه|bir kitabı yazan kimse|مؤلفی بللی دكل.|Müellifi belli değil.||مؤلف مؤلفی
اثر|eser|eser|isim|Arapça|یازیلمش كتاب، ایش|yazılmış kitap, iş|بو اثری ییللردر آرارم!|Bu eseri yıllardır ararım!||اثر اثری
قدیم|kadîm|çok eski|sıfat|Arapça|پك اسكی|pek eski|چوق قدیم بر اثر.|Çok kadîm bir eser.||قدیم
نادر|nadir|nadir|sıfat|Arapça|آز بولونان|az bulunan|یازمه‌لر نادردر.|Yazmalar nadirdir.||نادر نادردر
بها|baha|fiyat|isim|Farsça|بر شیئڭ پاره‌سی|bir şeyin parası|بهالری ده یوكسكدر.|Bahaları da yüksektir.||بها بهالری
پازارلق|pazarlık|pazarlık|isim|Farsça|بها اوزرینه قونوشمه|baha üzerine konuşma|ایكیسی بر آز پازارلق ایدرلر.|İkisi bir az pazarlık ederler.||پازارلق
صیق|sık|sık|sıfat|Türkçe|چوق كره|çok kere|یازمه‌لری صیق آلیرم.|Yazmaları sık alırım.||صیق
آرامق|aramak|aramak|fiil|Türkçe|بولمق ایچون باقمق|bulmak için bakmak|احمد افندی رفلری آرار.|Ahmed Efendi rafları arar.||آرامق آرار آرارم
سوپورمك|süpürmek|süpürmek|fiil|Türkçe|یری سوپوركه ایله تمیزله‌مك|yeri süpürge ile temizlemek|یری سوپوركه ایله سوپورور.|Yeri süpürge ile süpürür.||سوپورمك سوپورور
دیزمك|dizmek|dizmek|fiil|Türkçe|بر شیلری صیره ایله قویمق|bir şeyleri sıra ile koymak|كتابلری رفلره دیزر.|Kitapları raflara dizer.||دیزمك دیزر
اینجه‌له‌مك|incelemek|incelemek|fiil|Türkçe|دقتله باقوب آڭلامغه چالیشمق|dikkatle bakıp anlamağa çalışmak|ورقلری اینجه‌لر.|Varakları inceler.||اینجه‌له‌مك اینجه‌لر
قاپامق|kapamak|kapamak|fiil|Türkçe|آچیق اولانی قاپاتمق|açık olanı kapatmak|احمد افندی دكانی قاپار.|Ahmed Efendi dükkânı kapar.||قاپامق قاپار
ایستمك|istemek|istemek|fiil|Türkçe|بر شیئه احتیاج دویمق|bir şeye ihtiyaç duymak|اسكی بر یازمه ایستیورم.|Eski bir yazma istiyorum.||ایستمك ایستیورم"""),
hikaye=dict(baslik="صحاف دكاننده",baslikTr="Sahaf Dükkânında",paragraflar=P("""
احمد افندی هر صباح دكانی اركن آچار. اول یری سوپوركه ایله سوپورور، صوكره توزلری سیلر و كتابلری رفلره دیزر.|Ahmed Efendi her sabah dükkânı erken açar. Evvel yeri süpürge ile süpürür, sonra tozları siler ve kitapları raflara dizer.
بو كون جمعه ایرتسی. علی مكتبدن چیقوب دكانه كلیور. «بابا، بن ده یاردیم ایدییورم!» دییور.|Bu gün Cuma ertesi. Ali mektepten çıkıp dükkâna geliyor. «Baba, ben de yardım ediyorum!» diyor.
قاپی آچیلیور، بر افندی ایچری كیرییور. «اسكی بر یازمه نسخه ایستیورم. مؤلفی بللی دكل، فقط چوق قدیم بر اثر» دییور.|Kapı açılıyor, bir efendi içeri giriyor. «Eski bir yazma nüsha istiyorum. Müellifi belli değil, fakat çok kadîm bir eser» diyor.
احمد افندی رفلری آرار، ورقلری اینجه‌لر. «یازمه‌لر نادردر، بهالری ده یوكسكدر» دیر.|Ahmed Efendi rafları arar, varakları inceler. «Yazmalar nadirdir, bahaları da yüksektir» der.
صوكره بر صاندیقدن اسكی بر یازمه چیقاریر. افندی صحیفه‌لری چویریر و سوینیر. «بو اثری ییللردر آرارم!» دیر. ایكیسی بر آز پازارلق ایدرلر.|Sonra bir sandıktan eski bir yazma çıkarır. Efendi sahifeleri çevirir ve sevinir. «Bu eseri yıllardır ararım!» der. İkisi bir az pazarlık ederler.
علی باباسنه باقیور: «بابا، بو باصمه كتابلری ده آلماز می؟» افندی كولر: «یازمه‌لری صیق آلیرم، باصمه‌لری آلمام!»|Ali babasına bakıyor: «Baba, bu basma kitapları da almaz mı?» Efendi güler: «Yazmaları sık alırım, basmaları almam!»
آقشام اولور. احمد افندی دكانی قاپار. علی: «صحاف اولمق چوق كوزل، بن ده بویوك اولنجه صحاف اولورم!» دییور.|Akşam olur. Ahmed Efendi dükkânı kapar. Ali: «Sahaf olmak çok güzel, ben de büyük olunca sahaf olurum!» diyor."""),
sorular=Q("""
احمد افندی هر صباح نه یاپار؟|Ahmed Efendi her sabah ne yapar?|دكانی اركن آچار|مكتبه كیدر|كویه كیدر
علی نره‌دن كلیور؟|Ali nereden geliyor?|مكتبدن|كویدن|چارشودن
افندی نه ایستیور؟|Efendi ne istiyor?|اسكی بر یازمه نسخه|یڭی بر باصمه|بر قلم
یازمه‌لرڭ بهالری ناصلدر؟|Yazmaların bahaları nasıldır?|یوكسك|اوجوز|هیچ پاره ایستنمز
یازمه نره‌دن چیقیور؟|Yazma nereden çıkıyor?|بر صاندیقدن|رفڭ اوستندن|پنجره‌دن
افندی باصمه كتابلری آلیر می؟|Efendi basma kitapları alır mı?|آلماز|صیق آلیر|هپسنی آلیر
علی بویوك اولنجه نه اولور؟|Ali büyük olunca ne olur?|صحاف|بالقجی|دمیرجی"""),
ozet=dict(tr="Ahmed Efendi'nin sahaf dükkânına eski bir yazma arayan bir efendi geliyor; Ahmed Efendi sandıktan nadir bir nüsha çıkarıyor, Ali de büyüyünce sahaf olmak istiyor.",parca="احمد افندی صاندیقدن اسكی بر یازمه چیقاریر.".split(),sahte=["باصمه","صاتماز"])))
yaz(U)
