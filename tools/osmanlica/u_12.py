# Ünite 12 (Bölüm II, 3) — Hâl Ekleri II: ilgi, vasıta, eşitlik. Kaide kaynakları: İÜ AUZEF «Osmanlı Türkçesi» 3. ünite
# (kevserhavuzu.com/documents/1-osmanli-turkcesi-185.pdf: vasıta ـله, ünlüden sonra ـیله (كوزله); eşitlik ـجه, sert ünsüzden
# sonra «ça/çe» okunsa da cim (یاشجه)); Ankara Üniv. açık ders (acikders.ankara.edu.tr/mod/resource/view.php?id=66283: genizsi n'yi
# gösteren ك tamlayan ekinde, قلمك); Keleş (cuid 865033: kâf-ı nûnî tamlamada zorunlu, قلمك). Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-12",
giris=dict(baslik="Ninenin Mutfağı",cumleler=C("""
ننه‌نڭ اوی تپه‌ده.|Ninenin evi tepede.
علینڭ یوزی كولدی.|Ali'nin yüzü güldü.
ننه اوجاغی كبریتله یاقدی.|Nine ocağı kibritle yaktı.
چوربا یاواشجه پیشدی.|Çorba yavaşça pişti.
آیشه ننه‌سیله پیلاو پیشیردی.|Ayşe ninesiyle pilav pişirdi.""")),
gramer=dict(baslik="Hâl Ekleri II: -ın, ile, -ca",
aciklama="<p>Bu ünitede üç ek daha var: <b>ilgi</b> (-ın), <b>vasıta</b> (ile) ve <b>eşitlik</b> (-ca).</p><p><b>Kaide 1 — İlgi (-ın, -in, -un, -ün):</b> Ünsüzden sonra <span class='fa'>ـڭ</span>: <span class='fa'>كتابڭ</span> «kitabın», <span class='fa'>قلمڭ</span> «kalemin». Ünlüden sonra <span class='fa'>ـنڭ</span>: <span class='fa'>بابانڭ</span> «babanın», <span class='fa'>علینڭ</span> «Ali'nin». He ile biten kelimede: <span class='fa'>ننه‌نڭ</span> «ninenin». İlgi ekindeki «n» genizden söylenen eski sestir; bu yüzden <b>sağır kef</b> ile yazılır (8. ünite). Baskılarda düz kef de görülür: <span class='fa'>قلمك</span>.</p><p><b>Kaide 2 — Tamlama:</b> İlgi eki alan kelimeyi iyelik eki alan kelime izler: <span class='fa'>ننه‌نڭ اوی</span> «ninenin evi», <span class='fa'>مطبخڭ قاپیسی</span> «mutfağın kapısı».</p><p><b>Kaide 3 — Vasıta (ile):</b> Ayrı <span class='fa'>ایله</span> ya da bitişik <span class='fa'>ـله</span> yazılır: <span class='fa'>كبریتله</span> «kibritle», <span class='fa'>كوزله</span> «gözle». Ünlüden sonra <span class='fa'>ـیله</span>: <span class='fa'>ننه‌سیله</span> «ninesiyle».</p><p><b>Kaide 4 — Eşitlik (-ca, -ce, -ça, -çe):</b> Her zaman <span class='fa'>ـجه</span>; «ça, çe» okunsa da <span class='fa'>چ</span> yazılmaz: <span class='fa'>یاشجه</span> «yaşça», <span class='fa'>یاواشجه</span> «yavaşça», <span class='fa'>تركجه</span> «Türkçe».</p>",
tablolar=[dict(baslik="Üç ek, yazılışlarıyla",satirlar=[["Ek","Yazılış","Okunuşu"],["ilgi, ünsüzden sonra","كتابڭ","kitabın"],["ilgi, ünlüden sonra","بابانڭ","babanın"],["ilgi, he ile biten","ننه‌نڭ","ninenin"],["vasıta, bitişik","كبریتله","kibritle"],["vasıta, ünlüden sonra","ننه‌سیله","ninesiyle"],["vasıta, ayrı","چاتال ایله","çatal ile"],["eşitlik","یاواشجه","yavaşça"],["eşitlik, sert ünsüzden sonra","یاشجه","yaşça"]]),
 dict(baslik="İsim tamlaması",satirlar=[["Tamlayan","Tamlanan","Okunuşu"],["ننه‌نڭ","اوی","ninenin evi"],["علینڭ","یوزی","Ali'nin yüzü"],["مطبخڭ","قاپیسی","mutfağın kapısı"],["دنیانڭ","اڭ ایو پیلاوی","dünyanın en iyi pilavı"]])],
kartBaslik="Üç ek (dokun, dinle)",
kartlar=[["ـڭ","ilgi: -ın, -in","kitabın"],["ـنڭ","ünlüden sonra: -nın, -nin","babanın"],["ـله","vasıta: -la, -le","kibritle"],["ـیله","ünlüden sonra: -yla, -yle","ninesiyle"],["ـجه","eşitlik: -ca, -ce, -ça, -çe","yavaşça"]],
notlar=["<b>Sağır kef yine karşında:</b> «Senin», «kitabın», «bildin» kelimelerindeki n hep <span class='fa'>ڭ</span> ile yazılır. Sağır kef'i gördüğünde «n» oku.","<b>İki yazılış, ikisi de doğru:</b> <span class='fa'>چاتال ایله</span> = <span class='fa'>چاتالله</span> «çatal ile, çatalla».","<b>Eşitlik eki başka işler de görür:</b> <span class='fa'>اولدقجه</span> «oldukça», <span class='fa'>كوزلجه</span> «güzelce», <span class='fa'>آزجه</span> «azca»."],
ornekler=C("""
بابانڭ|babanın|
علینڭ|Ali'nin|
كتابڭ|kitabın|
كبریتله|kibritle|
ننه‌سیله|ninesiyle|
یاواشجه|yavaşça|
تركجه|Türkçe|
یاشجه|yaşça|
ننه‌نڭ اوی تپه‌ده.|Ninenin evi tepede.
ننه اوجاغی كبریتله یاقدی.|Nine ocağı kibritle yaktı.""")),
bosluk=bosluk("""
___ اوی تپه‌ده.|ننه‌نڭ|ننه‌ڭ|ننه‌نین|Ninenin evi tepede.
___ یوزی كولدی.|علینڭ|علیڭ|علینین|Ali'nin yüzü güldü.
ننه اوجاغی ___ یاقدی.|كبریتله|كبریتلا|كبریته|Nine ocağı kibritle yaktı.
چوربا ___ پیشدی.|یاواشجه|یاواشچه|یاواشده|Çorba yavaşça pişti.
آیشه ___ پیلاو پیشیردی.|ننه‌سیله|ننه‌سله|ننه‌سیدن|Ayşe ninesiyle pilav pişirdi.
علی صوغانلری ___ كسدی.|بیچاقله|بیچاقلا|بیچاقده|Ali soğanları bıçakla kesti.
مطبخڭ ___ آچیق ایدی.|قاپیسی|قاپیسنی|قاپیده|Mutfağın kapısı açık idi.
«بالدن ___ آل!»|آزجه|آزچه|آزده|«Baldan azca al!»"""),
secim=secim("""
كتابڭ|كتابین|İlgi eki sağır kef ile yazılır: ـڭ.|«Kitabın» hangisi?
بابانڭ|بابا ڭ|Ünlüyle biten kelimede ilgi eki ـنڭ olur.|«Babanın» hangisi?
كبریتله|كبریتلا|Vasıta eki ـله yazılır; ünlüsü he ile gösterilir.|«Kibritle» hangisi?
ننه‌سیله|ننه‌سله|Ünlüden sonra vasıta eki ـیله olur.|«Ninesiyle» hangisi?
یاشجه|یاشچه|Eşitlik eki «ça» okunsa da cim ile yazılır.|«Yaşça» hangisi?
یاواشجه|یاواشلیجه|Eşitlik eki ـجه'dir.|«Yavaşça» hangisi?
تركجه|تركچه|Eşitlik eki hep cim ile yazılır.|«Türkçe» hangisi?
چاتال ایله|چاتال ایلا|«İle» ayrı yazılınca ایله'dir.|«Çatal ile» hangisi?"""),
diyaloglar=[dict(baslik="Ninenin Mutfağında",durum="Ali ile Ayşe köyde, tepedeki evinde Nine'yi ziyaret ediyorlar; Nine akşam yemeğini hazırlıyor.",kisiler={"Nine":4,"Ali":1,"Ayşe":2},satirlar=D("""
Nine|خوش كلدڭز یاوروملر! مطبخه كلڭ.|Hoş geldiniz yavrularım! Mutfağa gelin.
Ayşe|ننه، بو تنجره‌ده نه وار؟|Nine, bu tencerede ne var?
Nine|چوربا. یاواشجه پیشیور.|Çorba. Yavaşça pişiyor.
Ali|ننه، اوجاغی بن یاقه‌بیلیر میم؟|Nine, ocağı ben yakabilir miyim?
Nine|كبریتله اوینامق اولماز! بن یاقارم.|Kibritle oynamak olmaz! Ben yakarım.
Ayşe|بن پیلاوی قاریشدیره‌یم می؟|Ben pilavı karıştırayım mı?
Nine|اولور. شو قاشیقله یاواشجه قاریشدیر.|Olur. Şu kaşıkla yavaşça karıştır.
Ali|ننه‌نڭ پیلاوی دنیانڭ اڭ ایو پیلاویدر!|Ninenin pilavı dünyanın en iyi pilavıdır!
Nine|صاغ اول! هایدی، طباقلری و چاتاللری كتیرڭ.|Sağ ol! Haydi, tabakları ve çatalları getirin.
Ayşe|بارداقلری ده ییقادم ننه.|Bardakları da yıkadım nine.
Nine|آفرین قیزم! یوغورتی ده بالله یییه‌جكز.|Aferin kızım! Yoğurdu da balla yiyeceğiz.
Ali|یاشاسین! بو كیجه پك طوق اوله‌جغز.|Yaşasın! Bu gece pek tok olacağız."""))],
esle=esle("""
تنجره‌ده نه وار؟|چوربا.
اوجاغی كیم یاقه‌جق؟|ننه یاقار.
پیلاوی ناصل قاریشدیره‌یم؟|یاواشجه.
یوغورتی نه ایله یییه‌جكز؟|بالله.
بارداقلری كیم ییقادی؟|آیشه.
ننه‌نڭ اوی نره‌ده؟|تپه‌ده."""),
okuma=dict(baslik="اوچ حال اكی",baslikTr="Üç Hâl Eki",paragraflar=P("""
«ننه‌نڭ اوی» دیدیكمزده «ـنڭ» ایلكی اكیدر. بو اك صاغر كاف ایله یازیلیر: كتابڭ، بابانڭ.|«Ninenin evi» dediğimizde «-nin» ilgi ekidir. Bu ek sağır kef ile yazılır: kitabın, babanın.
«ایله» اكی آیری ده، بیتیشیك ده یازیلیر: «چاتال ایله» یا «چاتالله». سسلیدن صوكره «ـیله» اولور: ننه‌سیله.|«İle» eki ayrı da, bitişik de yazılır: «çatal ile» ya «çatalla». Sesliden sonra «-yle» olur: ninesiyle.
«ـجه» اكی «یاواشجه»، «تركجه» كبی كلمه‌لرده واردر. «یاشجه» «ça» اوقونسه ده هپ جیم ایله یازیلیر.|«-ca» eki «yavaşça», «Türkçe» gibi kelimelerde vardır. «Yaşça» «ça» okunsa da hep cim ile yazılır."""),
sorular=Q("""
«ننه‌نڭ» كلمه‌سنده هانكی اك وار؟|«Ninenin» kelimesinde hangi ek var?|ایلكی اكی|ایله اكی|ـجه اكی
ایلكی اكی نه ایله یازیلیر؟|İlgi eki ne ile yazılır?|صاغر كاف ایله|نون ایله|غین ایله
«ایله» آیری یازیلیر می؟|«İle» ayrı yazılır mı?|آیری ده، بیتیشیك ده|هیچ آیری یازیلماز|هپ آیری
سسلیدن صوكره «ایله» ناصل اولور؟|Sesliden sonra «ile» nasıl olur?|«ـیله»|«ـله»|«ـجه»
«یاشجه» نه ایله یازیلیر؟|«Yaşça» ne ile yazılır?|جیم ایله|چیم ایله|شین ایله""")),
kur=kur("""
Ninenin evi tepede.|ننه‌نڭ اوی تپه‌ده.|بابانڭ آلتنده
Nine ocağı kibritle yaktı.|ننه اوجاغی كبریتله یاقدی.|اودونی صوندوردی
Çorba yavaşça pişti.|چوربا یاواشجه پیشدی.|تیز صوغودی
Ayşe ninesiyle pilav pişirdi.|آیشه ننه‌سیله پیلاو پیشیردی.|بابا یوغورت"""),
kelimeler=kelime("""
مطبخ|mutfak|mutfak|isim|Arapça|یمك پیشیریلن اوطه|yemek pişirilen oda|مطبخڭ قاپیسی آچیق ایدی.|Mutfağın kapısı açık idi.||مطبخ مطبخه مطبخڭ مطبخده
اوجاق|ocak|ocak|isim|Türkçe|آتش یاقیلان یر|ateş yakılan yer|ننه اوجاغی كبریتله یاقدی.|Nine ocağı kibritle yaktı.||اوجاق اوجاغی اوجاغنده اوجاغه
تنجره|tencere|tencere|isim|Arapça|یمك پیشیریلن قاب|yemek pişirilen kap|تنجره‌ده چوربا وار.|Tencerede çorba var.||تنجره تنجره‌ده
قازان|kazan|kazan|isim|Türkçe|بویوك تنجره|büyük tencere|اوجاقده بر قازان واردی.|Ocakta bir kazan vardı.||قازان
كبریت|kibrit|kibrit|isim|Arapça|آتش یاقمغه یارایان اینجه چوپ|ateş yakmağa yarayan ince çöp|كبریتله اوینامق اولماز!|Kibritle oynamak olmaz!||كبریت كبریتله
اودون|odun|odun|isim|Türkçe|یاقیلان آغاج پارچه‌سی|yakılan ağaç parçası|ننه اودونلری اوجاغه قویدی.|Nine odunları ocağa koydu.||اودون اودونلری
طومان|duman|duman|isim|Türkçe|آتشدن چیقان قره هوا|ateşten çıkan kara hava|باجادن اینجه بر طومان چیقدی.|Bacadan ince bir duman çıktı.||طومان
پیلاو|pilav|pilav|isim|Farsça|پیرینجدن پیشیریلن یمك|pirinçten pişirilen yemek|ننه پیلاو پیشیردی.|Nine pilav pişirdi.||پیلاو پیلاوی پیلاویدر
چوربا|çorba|çorba|isim|Farsça|صولی و صیجاق یمك|sulu ve sıcak yemek|چوربا یاواشجه پیشدی.|Çorba yavaşça pişti.||چوربا چوربایی
یوغورت|yoğurt|yoğurt|isim|Türkçe|سوددن یاپیلان اكشی یییجك|sütten yapılan ekşi yiyecek|یوغورتی بالله یییه‌جكز.|Yoğurdu balla yiyeceğiz.||یوغورت یوغورتی
بال|bal|bal|isim|Türkçe|آریلرك یاپدیغی طاتلی شی|arıların yaptığı tatlı şey|بالدن آزجه آل!|Baldan azca al!||بال بالله بالدن
چاتال|çatal|çatal|isim|Türkçe|یمك ییمكه یارایان اوچلی آلت|yemek yemeğe yarayan uçlu alet|طباقلری و چاتاللری كتیرڭ.|Tabakları ve çatalları getirin.||چاتال چاتاللری
بیچاق|bıçak|bıçak|isim|Türkçe|كسمكه یارایان كسكین آلت|kesmeğe yarayan keskin alet|علی بیچاقله صوغانلری كسدی.|Ali bıçakla soğanları kesti.||بیچاق بیچاقله
بارداق|bardak|bardak|isim|Türkçe|صو ایچیلن قاب|su içilen kap|بارداقلری ده ییقادم.|Bardakları da yıkadım.||بارداق بارداقلری
طباق|tabak|tabak|isim|Arapça|ایچنده یمك یینن یاصی قاب|içinde yemek yenen yassı kap|آیشه طباقلری سفره‌یه قویدی.|Ayşe tabakları sofraya koydu.||طباق طباقلری
یاواش|yavaş|yavaş|sıfat|Türkçe|تیز اولمایان|tez olmayan|چوربایی یاواشجه قاریشدیر.|Çorbayı yavaşça karıştır.||یاواش یاواشجه
پیشیرمك|pişirmek|pişirmek|fiil|Türkçe|آتشده یمك حاضرلامق|ateşte yemek hazırlamak|آیشه ننه‌سیله پیلاو پیشیردی.|Ayşe ninesiyle pilav pişirdi.||پیشیرمك پیشیردی
ییقامق|yıkamak|yıkamak|fiil|Türkçe|صو ایله تمیزله‌مك|su ile temizlemek|بارداقلری ییقادیلر.|Bardakları yıkadılar.||ییقامق ییقادم ییقادیلر
قاریشدیرمق|karıştırmak|karıştırmak|fiil|Türkçe|بر شیئی قاشیقله دوندورمك|bir şeyi kaşıkla döndürmek|آیشه چوربایی قاریشدیردی.|Ayşe çorbayı karıştırdı.||قاریشدیرمق قاریشدیردی قاریشدیر
یاقمق|yakmak|yakmak|fiil|Türkçe|آتش آلدیرمق|ateş aldırmak|ننه اوجاغی یاقدی.|Nine ocağı yaktı.||یاقمق یاقدی"""),
hikaye=dict(baslik="ننه‌نڭ مطبخی",baslikTr="Ninenin Mutfağı",paragraflar=P("""
كویده ننه‌نڭ اوی تپه‌ده ایدی. بر آقشام علی ایله آیشه ننه‌لرینه كیتدیلر. ننه اونلری قاپیده قارشیلادی.|Köyde ninenin evi tepede idi. Bir akşam Ali ile Ayşe ninelerine gittiler. Nine onları kapıda karşıladı.
مطبخڭ اوجاغنده بر قازان واردی. ننه اودونلری اوجاغه قویدی و كبریتله یاقدی. باجادن اینجه بر طومان چیقدی.|Mutfağın ocağında bir kazan vardı. Nine odunları ocağa koydu ve kibritle yaktı. Bacadan ince bir duman çıktı.
تنجره‌ده چوربا یاواشجه پیشیوردی. ننه آیشه‌یه بر قاشیق ویردی: «چوربایی یاواشجه قاریشدیر، قیزم.» آیشه چوربایی كوزلجه قاریشدیردی.|Tencerede çorba yavaşça pişiyordu. Nine Ayşe'ye bir kaşık verdi: «Çorbayı yavaşça karıştır, kızım.» Ayşe çorbayı güzelce karıştırdı.
صوكره ننه پیلاو پیشیردی. علی ده بیچاقله صوغانلری كسدی. «ننه‌نڭ پیلاوی دنیانڭ اڭ ایو پیلاویدر!» دیدی.|Sonra Nine pilav pişirdi. Ali de bıçakla soğanları kesti. «Ninenin pilavı dünyanın en iyi pilavıdır!» dedi.
آیشه طباقلری، چاتاللری و بارداقلری سفره‌یه قویدی. ننه یوغورتی بالله طاتلاندیردی.|Ayşe tabakları, çatalları ve bardakları sofraya koydu. Nine yoğurdu balla tatlandırdı.
دده ده كلدی. هپسی برابر سفره‌یه اوطوردیلر. دده: «عافیت اولسون!» دیدی. چوربایی، پیلاوی و یوغورتی ذوقله ییدیلر.|Dede de geldi. Hepsi beraber sofraya oturdular. Dede: «Âfiyet olsun!» dedi. Çorbayı, pilavı ve yoğurdu zevkle yediler.
یمكدن صوكره علی ایله آیشه بارداقلری و طباقلری ییقادیلر. ننه: «سزڭ كبی یاردیمجیلرم اولدقجه، مطبخده هیچ یورولمام!» دیدی.|Yemekten sonra Ali ile Ayşe bardakları ve tabakları yıkadılar. Nine: «Sizin gibi yardımcılarım oldukça, mutfakta hiç yorulmam!» dedi."""),
sorular=Q("""
ننه‌نڭ اوی نره‌ده ایدی؟|Ninenin evi nerede idi?|تپه‌ده|دڭز كنارنده|چارشوده
ننه اوجاغی نه ایله یاقدی؟|Nine ocağı ne ile yaktı?|كبریتله|طاشله|كونشله
باجادن نه چیقدی؟|Bacadan ne çıktı?|اینجه بر طومان|بر قوش|صو
آیشه چوربایی ناصل قاریشدیردی؟|Ayşe çorbayı nasıl karıştırdı?|كوزلجه|تیز تیز|هیچ قاریشدیرمادی
علی بیچاقله نه كسدی؟|Ali bıçakla ne kesti?|صوغانلری|اكمكی|اتی
ننه یوغورتی نه ایله طاتلاندیردی؟|Nine yoğurdu ne ile tatlandırdı?|بالله|شكرله|طوزله
یمكدن صوكره چوجوقلر نه یاپدیلر؟|Yemekten sonra çocuklar ne yaptılar?|بارداقلری و طباقلری ییقادیلر|اویودیلر|اویون اوینادیلر"""),
ozet=dict(tr="Ali ile Ayşe ninelerinin mutfağında ona yardım ettiler; çorba ve pilav pişirdiler, yemekten sonra bulaşıkları yıkadılar.",parca="علی ایله آیشه ننه‌لرینڭ مطبخنده یاردیم ایتدیلر.".split(),sahte=["طارلاده","اویودیلر"])))
yaz(U)
