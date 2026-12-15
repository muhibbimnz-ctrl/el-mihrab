# Ünite 26 (Bölüm III, 4) — Kök ve Vezin; Sülâsî Mastar.
# Kaynaklar: Ankara Üniv. açık ders 52894 (Ömer Acar, «Arapça Fiil Kalıpları»): vezin = kalıp; kalıp فعل ile gösterilir;
#  ilk harf fâü'l-fiil, ikinci aynü'l-fiil, üçüncü lâmü'l-fiil; dört harflide فعلل. Kalıp dışındaki harfler ziyade harflerdir.
#  İÜ AUZEF «Osmanlı Türkçesi» 5. ünite: Arapça kelimeyi kök harflerinin etrafındaki kalıbı değiştirerek türetir (Türkçe ek ile);
#  sülâsî mastarın 40'tan çok vezni vardır, kaidesi yoktur, duyarak öğrenilir (semâî): ضرب darb, فكر fikr, حسن hüsn, ضرر zarar,
#  غفلت gaflet, غروب gurûb, قربان kurbân, غریب garîb; rubâî mastar tek vezin: زلزله zelzele; mimli mastar: مقصد maksad, منطق mantık.
#  Ankara 88582: aslî harfler; sâlim (علم، مكر)، muzâaf (رد، حد) örnekleri. Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-26",
giris=dict(baslik="Üç Harfli Kök",cumleler=C("""
عربی كلمه‌لرڭ چوغی اوچ حرفلی بر كوكدن یاپیلیر.|Arabî kelimelerin çoğu üç harfli bir kökten yapılır.|Arapça kelimelerin çoğu üç harfli bir kökten yapılır.
ك ت ب كوكندن كتاب، كاتب، مكتوب كلیر.|Kef te be kökünden kitâb, kâtib, mektûb gelir.
بو كلمه‌لرڭ هپسنده یازی معناسی واردر.|Bu kelimelerin hepsinde yazı mânâsı vardır.|Bu kelimelerin hepsinde yazı anlamı vardır.
كوكڭ اوزرینه كیدیریلن قالبه وزن دینیر.|Kökün üzerine giydirilen kalıba vezin denir.
وزنی كوسترمك ایچون فعل كلمه‌سی قوللانیلیر.|Vezni göstermek için fi'l kelimesi kullanılır.
علی ایله حسن بوكون كوك بولمغی اوكرنیرلر.|Ali ile Hasan bugün kök bulmayı öğrenirler.""")),
gramer=dict(baslik="Kök, Vezin ve Sülâsî Mastar",
aciklama="<p>Türkçe kelime türetirken köke <b>ek</b> getirir (<span class='fa'>یاز</span> → <span class='fa'>یازیجی</span>). Arapça ise kökün harflerini bir <b>kalıba</b> döker. Kökün harflerine <b>aslî harfler</b>, kalıba <b>vezin</b> denir.</p><p>Vezin, <span class='fa'>فعل</span> kelimesiyle gösterilir: birinci kök harfin yerine <span class='fa'>ف</span> (fâü'l-fiil), ikincinin yerine <span class='fa'>ع</span> (aynü'l-fiil), üçüncünün yerine <span class='fa'>ل</span> (lâmü'l-fiil) konur. Kalıba eklenen öbür harfler <b>ziyade</b> (fazla) harflerdir. Mesela <span class='fa'>كاتب</span> kelimesinin kökü <span class='fa'>ك ت ب</span>, vezni <span class='fa'>فاعل</span>dir; araya giren elif ziyade harftir.</p><p><b>Sülâsî mastar:</b> Üç harfli kökün mastarı (iş adı). Osmanlıcada kırktan çok vezni vardır ve bir kaideye bağlı değildir; kelimeyi duyarak öğrenirsin (<i>semâî</i>). En sık görülenler tabloda.</p><p>Dört harfli köke <b>rubâî</b> denir; mastarı tek vezindir: <span class='fa'>زلزله</span> zelzele. Başında <span class='fa'>م</span> olan mastara <b>mimli mastar</b> denir: <span class='fa'>مقصد</span> maksad.</p>",
tablolar=[dict(baslik="Bir kök, çok kelime",satirlar=[["Kelime","Vezin","Okunuş"],["كتاب","فعال","kitâb"],["كاتب","فاعل","kâtib"],["مكتوب","مفعول","mektûb"]]),
 dict(baslik="Sık görülen sülâsî mastar vezinleri",satirlar=[["Vezin","Örnek","Okunuş"],["فعل (fa'l)","عدل · صبر","adl · sabr"],["فعل (fi'l)","علم · فكر","ilm · fikr"],["فعل (fu'l)","حسن","hüsn"],["فعل (fa'al)","كرم · شرف","kerem · şeref"],["فعلت (fa'let)","غفلت","gaflet"],["فعول (fu'ûl)","غروب · دخول","gurûb · duhûl"],["فعول (fa'ûl)","قبول","kabûl"],["فعالت (fi'âlet)","عبادت","ibâdet"]])],
kartBaslik="Yeni bilgiler (dokun, dinle)",
kartlar=[["فعل","vezin ölçüsü","fi'l"],["ف","1. kök harf","fâü'l-fiil"],["ع","2. kök harf","aynü'l-fiil"],["ل","3. kök harf","lâmü'l-fiil"],["كاتب","فاعل","kâtib"],["زلزله","rubâî mastar","zelzele"]],
notlar=["<b>Kökü bulmak için</b> kelimeden ziyade harfleri (çoğu zaman <span class='fa'>ا و ی م ت</span>) çıkar, kalan üç harf köktür: <span class='fa'>مكتوب</span> → <span class='fa'>ك ت ب</span>.","<b>Okumada kolaylık:</b> Vezni tanıdığın kelimenin harekesi yazılmasa da nasıl okunacağını tahmin edersin.","<b>Mastarlar Osmanlıcada isim gibi kullanılır:</b> <span class='fa'>صبر ایتمك</span>، <span class='fa'>قبول ایتمك</span>."],
ornekler=C("""
علم|ilim|
فكر|fikir|
حسن|hüsn|
صبر|sabır|
كرم|kerem|
غفلت|gaflet|
غروب|gurûb|
قبول|kabûl|
عبادت|ibâdet|
زلزله|zelzele|""")),
bosluk=bosluk("""
كاتب كلمه‌سنڭ كوكی ___.|كتب|كاتب|تب|Kâtib kelimesinin kökü kef te be.
كوكه كیدیریلن قالبه ___ دینیر.|وزن|كوك|حرف|Köke giydirilen kalıba vezin denir.
وزنده بیرنجی حرفڭ یرینه ___ قونور.|ف|ع|ل|Vezinde birinci harfin yerine fe konur.
وزنده اوچنجی حرفڭ یرینه ___ قونور.|ل|ف|ع|Vezinde üçüncü harfin yerine lâm konur.
كونش آقشام ___ ایدر.|غروب|طلوع|دخول|Güneş akşam gurûb eder.
علی بو تكلیفی ___ ایتدی.|قبول|غروب|غفلت|Ali bu teklifi kabûl etti.
درت حرفلی مصدر: ___|زلزله|علم|عدل|Dört harfli mastar: zelzele.
میملی مصدر: ___|مقصد|صبر|فكر|Mimli mastar: maksad."""),
secim=secim("""
فعل|فعال|Vezin ölçüsü فعل kelimesidir.|Vezni gösteren ölçü hangisi?
كتب|كتا|Kökte üç aslî harf vardır: ك ت ب.|«Kâtib»in kökü hangisi?
فاعل|مفعول|كاتب = ك ا ت ب → ف ا ع ل.|«Kâtib»in vezni hangisi?
مفعول|فاعل|مكتوب = م ك ت و ب → م ف ع و ل.|«Mektûb»un vezni hangisi?
غفلت|غفلات|Fa'let vezni: غفلت.|«Gaflet» hangisi?
عبادت|عبادات|Fi'âlet vezni: عبادت.|«İbâdet» hangisi?
طلوع|طالع|Fu'ûl vezni: طلوع.|«Tulû'» (doğuş) hangisi?
خدمت|خادم|Mastar iş adıdır; خادم iş yapandır.|«Hizmet» hangisi?"""),
diyaloglar=[dict(baslik="Kökü Bul",durum="Hoca Efendi tahtaya ك ت ب harflerini yazmış; Ali ile Hasan kelime arıyor.",kisiler={"Hoca Efendi":5,"Ali":1,"Hasan":2},satirlar=D("""
Hoca Efendi|تخته‌ده اوچ حرف وار: ك ت ب. بونلردن كلمه بولڭز.|Tahtada üç harf var: kef te be. Bunlardan kelime bulunuz.
Ali|كتاب! ایچنده ك ت ب وار.|Kitâb! İçinde kef te be var.
Hasan|كاتب ده اویله: ك، الف، ت، ب.|Kâtib de öyle: kef, elif, te, be.
Hoca Efendi|آفرین. كاتبده الف زیاده حرفدر.|Aferin. Kâtibde elif ziyade harftir.
Ali|یا مكتوب؟ اوراده م ایله و زیاده.|Ya mektûb? Orada mim ile vav ziyade.
Hoca Efendi|طوغرو. كوك هپ ك ت ب در.|Doğru. Kök hep kef te be dir.|Doğru. Kök hep kef-te-be'dir.
Hasan|بو قالبلره نه دیرز؟|Bu kalıplara ne deriz?
Hoca Efendi|وزن دیرز. وزنی فعل ایله كوستریرز.|Vezin deriz. Vezni fi'l ile gösteririz.
Ali|اویله ایسه كاتب فاعل وزننده‌در.|Öyle ise kâtib fâil vezninde'dir.|Öyle ise kâtib, fâil veznindedir.
Hoca Efendi|اوت. شیمدی صبر و فكر كلمه‌لرینه باقڭ.|Evet. Şimdi sabr ve fikr kelimelerine bakın.
Hasan|بونلر مصدردر، ایش آدیدر.|Bunlar masdardır, iş adıdır.
Hoca Efendi|تمام. مصدرڭ وزنلرینی دیڭله‌یه‌رك اوكرنیرز.|Tamam. Masdarın vezinlerini dinleyerek öğreniriz."""))],
esle=esle("""
فعل|وزن اولچوسی
ف|بیرنجی كوك حرفی
ع|ایكنجی كوك حرفی
ل|اوچنجی كوك حرفی
مصدر|ایش آدی
زلزله|درت حرفلی مصدر"""),
okuma=dict(baslik="كوك و وزن",baslikTr="Kök ve Vezin",paragraflar=P("""
عربی كلمه‌لر اوچ حرفلی بر كوكدن یاپیلیر. كوكڭ حرفلرینه اصلی حرفلر دینیر. علم، عالم، معلوم كلمه‌لرینڭ كوكی ع ل م در.|Arabî kelimeler üç harfli bir kökten yapılır. Kökün harflerine aslî harfler denir. İlm, âlim, ma'lûm kelimelerinin kökü ayın lâm mim dir.|Arapça kelimeler üç harfli bir kökten yapılır. Kökün harflerine aslî harfler denir. İlim, âlim, malum kelimelerinin kökü ayın-lâm-mim'dir.
كوكه كیدیریلن قالبه وزن دینیر. وزن فعل ایله كوستریلیر: ف بیرنجی، ع ایكنجی، ل اوچنجی حرفڭ یرینه كچر.|Köke giydirilen kalıba vezin denir. Vezin fi'l ile gösterilir: fe birinci, ayın ikinci, lâm üçüncü harfin yerine geçer.
اوچ حرفلی كوكڭ مصدرینه سلاسی مصدر دینیر. بونلرڭ قرقدن چوق وزنی واردر: عدل، علم، حسن، كرم، غفلت، غروب، قبول، عبادت.|Üç harfli kökün masdarına sülâsî masdar denir. Bunların kırktan çok vezni vardır: adl, ilm, hüsn, kerem, gaflet, gurûb, kabûl, ibâdet."""),
sorular=Q("""
عربی كلمه‌لر چوغی زمان قاچ حرفلی كوكدن یاپیلیر؟|Arabî kelimeler çoğu zaman kaç harfli kökten yapılır?|اوچ|ایكی|بش
علم كلمه‌سنڭ كوكی هانكیسیدر؟|İlm kelimesinin kökü hangisidir?|ع ل م|ع ا ل|م ع ل
وزن هانكی كلمه ایله كوستریلیر؟|Vezin hangi kelime ile gösterilir?|فعل|كتب|مصدر
ع هانكی حرفڭ یرینه كچر؟|Ayın hangi harfin yerine geçer?|ایكنجی|بیرنجی|اوچنجی
سلاسی مصدرڭ قاچ وزنی وار؟|Sülâsî masdarın kaç vezni var?|قرقدن چوق|اوچ|بر""")),
kur=kur("""
Kökün harflerine aslî harfler denir.|كوكڭ حرفلرینه اصلی حرفلر دینیر.|وزن زیاده
Vezin fi'l ile gösterilir.|وزن فعل ایله كوستریلیر.|كتب مصدر
Kâtib fâil veznindedir.|كاتب فاعل وزننده‌در.|مفعول فعل
Güneş akşam gurûb eder.|كونش آقشام غروب ایدر.|طلوع صباح"""),
kelimeler=kelime("""
وزن|vezin|kalıp, ölçü|isim|Arapça|كلمه‌نڭ قالبی|kelimenin kalıbı|بو كلمه‌نڭ وزنی فاعلدر.|Bu kelimenin vezni fâildir.||وزن وزنی وزنده
مصدر|masdar|mastar, iş adı|isim|Arapça|ایش آدی|iş adı|صبر بر مصدردر.|Sabr bir masdardır.||مصدر مصدری مصدرڭ
علم|ilim|bilgi|isim|Arapça|بیلكی|bilgi|علم اوكرنمك كوزلدر.|İlim öğrenmek güzeldir.||علم علمی
فكر|fikir|düşünce|isim|Arapça|دوشونجه|düşünce|بو فكر ایودر.|Bu fikir iyidir.||فكر فكری
حسن|hüsn|güzellik|isim|Arapça|كوزللك|güzellik|یازینڭ حسنی.|Yazının hüsnü.|Yazının güzelliği.|حسن
صبر|sabır|katlanma, bekleme|isim|Arapça|طاقت كتیرمه|tâkat getirme|صبر ایت، اوكرنیرسڭ.|Sabır et, öğrenirsin.|Sabret, öğrenirsin.|صبر
عدل|adl, adalet|doğruluk, hak|isim|Arapça|حقی یرینه كتیرمه|hakkı yerine getirme|عدل ایله حكم ایتدی.|Adl ile hükmetti.|Adaletle hüküm verdi.|عدل
جهل|cehl|bilgisizlik|isim|Arapça|بیلمه‌مزلك|bilmemezlik|جهل بر خستهلقدر.|Cehl bir hastalıktır.|Bilgisizlik bir hastalıktır.|جهل
فهم|fehm|anlama|isim|Arapça|آڭلامه|anlama|بو درسڭ فهمی قولای.|Bu dersin fehmi kolay.|Bu dersi anlamak kolay.|فهم فهمی
قبول|kabûl|kabul|isim|Arapça|آلمه، راضی اولمه|alma, razı olma|هدیه‌یی قبول ایتدی.|Hediyeyi kabûl etti.|Hediyeyi kabul etti.|قبول
دخول|duhûl|girme|isim|Arapça|ایچری كیرمه|içeri girme|مكتبه دخول ساعتی.|Mektebe duhûl saati.|Okula giriş saati.|دخول
خروج|hurûc|çıkma|isim|Arapça|دیشاری چیقمه|dışarı çıkma|خروج قاپیسی.|Hurûc kapısı.|Çıkış kapısı.|خروج
غروب|gurûb|güneşin batması|isim|Arapça|كونشڭ باتمه‌سی|güneşin batması|غروبده اوه دوندك.|Gurûbda eve döndük.|Gün batarken eve döndük.|غروب غروبده
طلوع|tulû'|doğma|isim|Arapça|كونشڭ دوغمه‌سی|güneşin doğması|طلوعدن اول قالقدی.|Tulû'dan evvel kalktı.|Güneş doğmadan kalktı.|طلوع طلوعدن
كرم|kerem|cömertlik|isim|Arapça|آچیق الللك|açık ellilik|كرم صاحبی بر آدم.|Kerem sahibi bir adam.|Cömert bir adam.|كرم
شرف|şeref|onur|isim|Arapça|یوكسكلك، عزت|yükseklik, izzet|بو بزه شرفدر.|Bu bize şereftir.|Bu bizim için onurdur.|شرف شرفدر
غفلت|gaflet|dalgınlık|isim|Arapça|دقتسزلك|dikkatsizlik|غفلتله یولی شاشیردی.|Gafletle yolu şaşırdı.|Dalgınlıkla yolu şaşırdı.|غفلت غفلتله
عبادت|ibâdet|ibadet|isim|Arapça|الله‌ه قوللق|Allah'a kulluk|عبادت وقتی كلدی.|İbâdet vakti geldi.|İbadet vakti geldi.|عبادت
خدمت|hizmet|hizmet|isim|Arapça|بر ایشی كورمه|bir işi görme|مكتبه خدمت ایدر.|Mektebe hizmet eder.||خدمت
سعادت|saâdet|mutluluk|isim|Arapça|ممنونلق|memnunluk|علم سعادت كتیریر.|İlim saâdet getirir.|İlim mutluluk getirir.|سعادت"""),
hikaye=dict(baslik="اوچ حرف",baslikTr="Üç Harf",paragraflar=P("""
بر صباح خواجه افندی تخته‌یه اوچ حرف یازدی: ك ت ب. «بو اوچ حرف بر كوكدر. بوڭا وزن كیدیریرسه‌ڭز یڭی كلمه‌لر چیقار» دیدی.|Bir sabah Hoca Efendi tahtaya üç harf yazdı: kef te be. «Bu üç harf bir köktür. Buna vezin giydirirseniz yeni kelimeler çıkar» dedi.
علی كتاب، حسن كاتب دیدی. خواجه افندی: «وزنی فعل ایله كوستریرز؛ كاتب فاعل، مكتوب مفعول وزننده‌در» دیدی.|Ali kitâb, Hasan kâtib dedi. Hoca Efendi: «Vezni fi'l ile gösteririz; kâtib fâil, mektûb mef'ûl veznindedir» dedi.
صوكره بر مصدر لیستسی یازدی: علم، فكر، حسن، صبر، عدل، جهل، فهم. «بونلر ایش آدیدر، یعنی مصدر. سلاسی مصدرڭ وزنی چوقدر، دیڭله‌یه‌رك اوكرنیرز.»|Sonra bir masdar listesi yazdı: ilm, fikr, hüsn, sabr, adl, cehl, fehm. «Bunlar iş adıdır, yani masdar. Sülâsî masdarın vezni çoktur, dinleyerek öğreniriz.»
علی: «كرم، شرف، غفلت، عبادت، خدمت، سعادت ده مصدر می؟» دیدی. خواجه افندی: «اوت، هپسی ایش یا حال آدیدر» دیدی.|Ali: «Kerem, şeref, gaflet, ibâdet, hizmet, saâdet de masdar mı?» dedi. Hoca Efendi: «Evet, hepsi iş ya hâl adıdır» dedi.|Ali: «Kerem, şeref, gaflet, ibadet, hizmet, saadet de mastar mı?» dedi. Hoca Efendi: «Evet, hepsi iş ya da hâl adıdır» dedi.
حسن صوردی: «دخول، خروج، طلوع، غروب ده بر وزنده می؟» خواجه افندی: «اوت، فعول وزننده‌در؛ ایچلرینه و كیرر» دیدی.|Hasan sordu: «Duhûl, hurûc, tulû', gurûb da bir vezinde mi?» Hoca Efendi: «Evet, fu'ûl veznindedir; içlerine vav girer» dedi.|Hasan sordu: «Duhûl, hurûc, tulû', gurûb da aynı vezinde mi?» Hoca Efendi: «Evet, fu'ûl veznindedir; içlerine vav girer» dedi.
«قبول كلمه‌سنی ده یاز: او فعول وزننده‌در، قبول اوقونور. ایكیسی بڭزر، امّا حركه‌لری آیریدر.»|«Kabûl kelimesini de yaz: o fa'ûl veznindedir, kabûl okunur. İkisi benzer, ammâ harekeleri ayrıdır.»|«Kabul kelimesini de yaz: o fa'ûl veznindedir, kabûl okunur. İkisi benzer ama harekeleri ayrıdır.»
آقشام غروبده علی ایله حسن دڭز كنارنده اوطوردیلر. علی: «كونش غروب ایدیور؛ صباح طلوع ایده‌جك» دیدی و ایكیسی كولدیلر.|Akşam gurûbda Ali ile Hasan deniz kenarında oturdular. Ali: «Güneş gurûb ediyor; sabah tulû' edecek» dedi ve ikisi güldüler.|Akşam gün batarken Ali ile Hasan deniz kenarında oturdular. Ali: «Güneş batıyor; sabah doğacak» dedi ve ikisi güldüler."""),
sorular=Q("""
خواجه افندی تخته‌یه هانكی حرفلری یازدی؟|Hoca Efendi tahtaya hangi harfleri yazdı?|ك ت ب|ع ل م|ف ع ل
كاتب هانكی وزندهدر؟|Kâtib hangi vezindedir?|فاعل|مفعول|فعول
وزن هانكی كلمه ایله كوستریلیر؟|Vezin hangi kelime ile gösterilir?|فعل|كتب|علم
صبر، فكر، عدل نه‌در؟|Sabr, fikr, adl nedir?|مصدر|حرف|وزن
دخول، خروج، طلوع هانكی وزنده؟|Duhûl, hurûc, tulû' hangi vezinde?|فعول|فاعل|فعلت
قبول ناصل اوقونور؟|Kabûl nasıl okunur?|قبول|قبول دكل، قابل|قبلی
آقشام علی ایله حسن نره‌ده اوطوردیلر؟|Akşam Ali ile Hasan nerede oturdular?|دڭز كنارنده|مكتبده|دكانده"""),
ozet=dict(tr="Hoca Efendi ك ت ب kökünden kelimeler türetip vezni ve sülâsî mastarı öğretti; akşam Ali güneşin gurûbunu ve tulû'unu bu kelimelerle anlattı.",parca="علی غروب و طلوع كلمه‌لرینی اوكرندی.".split(),sahte=["كاتب","یازدی"])))
yaz(U)
