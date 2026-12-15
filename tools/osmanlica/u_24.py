# Ünite 24 (Bölüm III, 2) — Hareke, Şedde, Tenvin, Med.
# Kaynaklar: Anadolu Üniv. AÖF «Osmanlı Türkçesi I» (yayın 2381, ed. N. Öztoprak) 1. ünite: üstün harfin üstüne a/e, esre altına ı/i,
#  ötre üstüne o/ö/u/ü okutur; üstünlü tenvin -an/-en (sona tenvin elifi getirilir), esreli -ın/-in, ötreli -un/-ün; med elif üstüne, â;
#  ilk sesi a olan Türkçe kelimelerde de; şedde Arapçada aynı ünsüzü tek yazıp iki okutur, Türkçede umumiyetle harf iki kez yazılır.
#  AÖF TDE103U 5. ünite: iki üstün hemze, yuvarlak te ve ى dışında elif üstüne konur; zarf olarak kullanılan kelimeler.
#  MEB 10. sınıf Osmanlı Türkçesi: ötre محرم muharrem, cezm مرهم merhem, şedde ملت millet.
#  Ankara Üniv. açık ders 88517: آ Türkçe kelimede a, Arapça/Farsçada â.
#  Sakarya Üniv. S. Yılmaz «Osmanlı Türkçesi» hafta 7: Türkçede şedde yerine harf iki kez (بللی، اللی، تللر); cezm ve şedde imlada gösterilmez.
#  Tenvinli örnekler (نظراً، قیاساً) dedemindili.blogspot (Osmanlıca tenvinli kelimeler). Metinler özgün.
# Not: hikâye ve kelimelerde şedde işareti konmadı (matbu metin usulü ve hikâye vurgusu harf işaretlerini kelime sayar).
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-24",
giris=dict(baslik="Harfin Üstündeki İşaretler",cumleler=C("""
اوستون، اسره، اوتره حركه‌لردر.|Üstün, esre, ötre harekelerdir.
حركه بر حرفڭ ناصل اوقوندیغنی كوسترر.|Hareke bir harfin nasıl okunduğunu gösterir.
شدّه بر حرفی ایكی كره اوقوتور: ملّت.|Şedde bir harfi iki kere okutur: millet.
تنوین كلمه‌نڭ صوڭنی ن ایله اوقوتور: تقریباً.|Tenvin kelimenin sonunu n ile okutur: takrîben.
مدّ الفی اوزون اوقوتور: آدم.|Med elifi uzun okutur: âdem.
باصمه كتابلرده بو اشارتلر چوغی زمان یازیلماز.|Basma kitaplarda bu işaretler çoğu zaman yazılmaz.""")),
gramer=dict(baslik="Hareke, Şedde, Tenvin, Med",
aciklama="<p>Arapça kelimelerde kısa ünlüler harfle yazılmaz; gerektiğinde harfin üstüne ya da altına konan <b>hareke</b>lerle gösterilir.</p><p><b>Harekeler:</b> <b>üstün</b> (<span class='fa'>ـَ</span>) harfin üstüne konur, a/e okutur; <b>esre</b> (<span class='fa'>ـِ</span>) altına konur, ı/i okutur; <b>ötre</b> (<span class='fa'>ـُ</span>) üstüne konur, o/ö/u/ü okutur: <span class='fa'>مُحَرَّم</span> muharrem. <b>Cezm</b> (<span class='fa'>ـْ</span>) harfi ünlüsüz okutur: <span class='fa'>مَرْهَم</span> merhem.</p><p><b>Şedde</b> (<span class='fa'>ـّ</span>): Arapça kelimelerde yan yana gelen aynı ünsüz tek yazılır, üstüne şedde konur ve iki kere okunur: <span class='fa'>ملّت</span> millet. <b>Türkçe kelimelerde şedde konmaz, harf iki kere yazılır:</b> <span class='fa'>اللی</span> elli, <span class='fa'>بللی</span> belli.</p><p><b>Tenvin:</b> Harekenin kelimenin son harfinde çift yazılmasıdır; sona bir n sesi katar. İki üstün -an/-en, iki esre -ın/-in, iki ötre -un/-ün okutur. İki üstün; hemze, yuvarlak te ve <span class='fa'>ى</span> dışında bir <b>elif</b> üzerine konur: <span class='fa'>تقریباً</span> takrîben, <span class='fa'>نظراً</span> nazaran. Bu kelimeler işaret yazılmasa da tenvinli okunur.</p><p><b>Med</b> (<span class='fa'>آ</span>): Elifin üstüne konur. Arapça ve Farsça kelimede uzun â okutur (<span class='fa'>آدم</span> âdem); 3. ünitede gördüğün gibi Türkçe kelimenin başında a sesini gösterir (<span class='fa'>آت</span> at).</p>",
tablolar=[dict(baslik="Harekeler ve cezm",satirlar=[["Adı","İşaret","Yeri","Okutur","Örnek"],["üstün","بَ","üstte","a / e","مَرْهَم merhem"],["esre","بِ","altta","ı / i","بِ bi"],["ötre","بُ","üstte","o / ö / u / ü","مُحَرَّم muharrem"],["cezm","بْ","üstte","ünlüsüz","مَرْهَم merhem"]]),
 dict(baslik="Şedde, tenvin, med",satirlar=[["Adı","İşaret","Okutur","Örnek"],["şedde","ـّ","harfi iki kere","ملّت millet"],["iki üstün","ـاً","-an / -en","تقریباً takrîben"],["iki esre","ـٍ","-ın / -in","—"],["iki ötre","ـٌ","-un / -ün","—"],["med","آ","uzun â","آدم âdem"]])],
kartBaslik="İşaretler (dokun, dinle)",
kartlar=[["بَ","üstün — a/e","be"],["بِ","esre — ı/i","bi"],["بُ","ötre — o/ö/u/ü","bu"],["بْ","cezm — ünlüsüz","merhem"],["بّ","şedde — iki kere","millet"],["آ","med — â","âdem"]],
notlar=["<b>Basma kitaplarda:</b> Hareke, cezm ve şedde Osmanlıca imlada çoğu zaman gösterilmez; <span class='fa'>ملت</span> yazılır, millet okunur. Kelimeyi tanımak gerekir.","<b>Türkçe – Arapça farkı:</b> <span class='fa'>اللی</span> (Türkçe, iki lam) ama <span class='fa'>ملّت</span> (Arapça, bir lam + şedde).","<b>Tenvinde n yazılmaz:</b> <span class='fa'>تقریباً</span> doğru, <span class='fa'>تقریبن</span> yanlış. Yuvarlak te ile yazılanlar (<span class='fa'>حقیقةً</span> hakikaten) gelecek ünitede."],
ornekler=C("""
ملّت|millet|
محبّت|muhabbet|
جنّت|cennet|
مدّت|müddet|
مَرْهَم|merhem|
تقریباً|takrîben|
نظراً|nazaran|
ابداً|ebeden|
آدم|âdem|
آثار|âsâr|""")),
bosluk=bosluk("""
___ بر حرفی ایكی كره اوقوتور.|شدّه|مدّ|جزم|Şedde bir harfi iki kere okutur.
آدم كلمه‌سنڭ باشنده ___ وار.|مدّ|شدّه|تنوین|Âdem kelimesinin başında med var.
اسره حرفڭ ___ یازیلیر.|آلتنه|اوستنه|یانینه|Esre harfin altına yazılır.
اوستون ایله اوتره حرفڭ ___ یازیلیر.|اوستنه|آلتنه|ایچنه|Üstün ile ötre harfin üstüne yazılır.
ایكی اوستون چوغی زمان ___ اوزرنده دورر.|الف|واو|دال|İki üstün çoğu zaman elif üzerinde durur.
تركجه كلمه‌لرده شدّه یرینه حرف ___ یازیلیر.|ایكی كره|اوچ كره|هیچ|Türkçe kelimelerde şedde yerine harf iki kere yazılır.
جزم حرفی ___ اوقوتور.|سسسز|ایكی كره|اوزون|Cezm harfi sessiz okutur.
بو ایش ___ بر ساعت سوردی.|تقریباً|تقریبن|تقریبان|Bu iş takrîben bir saat sürdü.
بن ___ یالان سویله‌مم.|ابداً|ابدن|آبدان|Ben ebeden yalan söylemem."""),
secim=secim("""
آدم|ادم|Arapça kelimedeki uzun â med ile gösterilir.|«Âdem» hangisi?
آثار|اثار|Baştaki uzun â, medli elif ile yazılır.|«Âsâr» hangisi?
تقریباً|تقریبن|Tenvinde n yazılmaz; elif üstüne iki üstün konur.|«Takrîben» hangisi?
نظراً|نظرن|Tenvinde n yazılmaz; elif üstüne iki üstün konur.|«Nazaran» hangisi?
اللی|الّی|Türkçe kelimede şedde konmaz, harf iki kere yazılır.|«Elli» hangisi?
بللی|بلّی|Türkçe kelimede şedde konmaz, harf iki kere yazılır.|«Belli» hangisi?
محبّت|محببت|Arapça kelimede aynı harf iki kere yazılmaz, şedde konur.|«Muhabbet» (harekeli) hangisi?
جنّت|جننت|Arapça kelimede aynı harf iki kere yazılmaz, şedde konur.|«Cennet» (harekeli) hangisi?"""),
diyaloglar=[dict(baslik="Küçük İşaretler",durum="Hoca Efendi harekeli bir kitabı açmış, Ali ile Hasan'a işaretleri soruyor.",kisiler={"Hoca Efendi":5,"Ali":1,"Hasan":2},satirlar=D("""
Hoca Efendi|بو كوچك اشارتلری كیم طانیر؟|Bu küçük işaretleri kim tanır?
Ali|بن طانیرم! بونلر حركه‌لردر.|Ben tanırım! Bunlar harekelerdir.
Hoca Efendi|آفرین. اسره نره‌ده دورر؟|Aferin. Esre nerede durur?
Hasan|حرفڭ آلتنده، خواجه افندی.|Harfin altında, Hoca Efendi.
Hoca Efendi|طوغرو. بو نه؟ ملّت.|Doğru. Bu ne? Millet.
Ali|لامڭ اوستنده شدّه وار؛ ایكی لام اوقونور.|Lâmın üstünde şedde var; iki lâm okunur.
Hasan|اللی كلمه‌سنده نیچون شدّه یوق؟|Elli kelimesinde niçin şedde yok?
Hoca Efendi|چونكه تركجه‌در. تركجه‌ده حرف ایكی كره یازیلیر.|Çünkü Türkçedir. Türkçede harf iki kere yazılır.
Ali|بو كلمه‌نڭ صوڭنده ایكی اوستون وار: تقریباً.|Bu kelimenin sonunda iki üstün var: takrîben.
Hoca Efendi|اوت، او تنویندر. ن یازیلماز امّا اوقونور.|Evet, o tenvindir. N yazılmaz ama okunur.
Hasan|آدم كلمه‌سنڭ الفی ده اوزون.|Âdem kelimesinin elifi de uzun.
Hoca Efendi|اوت، اوستنده مدّ وار. بوكون ایو چالیشدیڭز.|Evet, üstünde med var. Bugün iyi çalıştınız."""))],
esle=esle("""
شدّه|حرفی ایكی كره اوقوتور.
جزم|حرفی سسسز اوقوتور.
مدّ|الفی اوزون اوقوتور.
اسره|حرفڭ آلتنه یازیلیر.
ایكی اوستون|صوڭه ن سسی قاتار.
اوتره|حرفڭ اوستنه یازیلیر، او اوقوتور."""),
okuma=dict(baslik="حركه‌لر و اشارتلر",baslikTr="Harekeler ve İşaretler",paragraflar=P("""
عربی كلمه‌لرده قیصه سسلر چوغی زمان یازیلماز؛ اونلری حركه‌لر كوسترر. اوستون و اوتره حرفڭ اوستنه، اسره آلتنه یازیلیر. جزم ایسه حرفڭ سسسز اوقوندیغنی كوسترر.|Arabî kelimelerde kısa sesler çoğu zaman yazılmaz; onları harekeler gösterir. Üstün ve ötre harfin üstüne, esre altına yazılır. Cezm ise harfin sessiz okunduğunu gösterir.|Arapça kelimelerde kısa sesler çoğu zaman yazılmaz; onları harekeler gösterir. Üstün ve ötre harfin üstüne, esre altına yazılır. Cezm ise harfin ünlüsüz okunduğunu gösterir.
شدّه بر حرفڭ ایكی كره اوقوندیغنی كوسترر: ملّت. تركجه كلمه‌لرده شدّه قونماز، حرف ایكی كره یازیلیر: اللی، بللی.|Şedde bir harfin iki kere okunduğunu gösterir: millet. Türkçe kelimelerde şedde konmaz, harf iki kere yazılır: elli, belli.
تنوین كلمه‌نڭ صوڭنی ن ایله اوقوتور. ایكی اوستون چوغی زمان بر الف اوزرنده یازیلیر: تقریباً. مدّ الفڭ اوستنه قونور و اونی اوزون اوقوتور: آدم.|Tenvin kelimenin sonunu n ile okutur. İki üstün çoğu zaman bir elif üzerinde yazılır: takrîben. Med elifin üstüne konur ve onu uzun okutur: âdem."""),
sorular=Q("""
عربی كلمه‌لرده قیصه سسلری نه كوسترر؟|Arapça kelimelerde kısa sesleri ne gösterir?|حركه‌لر|نقطه‌لر|رقملر
جزم نه كوسترر؟|Cezm ne gösterir?|حرفڭ سسسز اوقوندیغنی|حرفڭ ایكی كره اوقوندیغنی|الفڭ اوزون اوقوندیغنی
تركجه‌ده «اللی» ناصل یازیلیر؟|Türkçede «elli» nasıl yazılır?|ایكی لام ایله|شدّه ایله|مدّ ایله
تنوین كلمه‌نڭ صوڭنی ناصل اوقوتور؟|Tenvin kelimenin sonunu nasıl okutur?|ن ایله|م ایله|الف ایله
مدّ نره‌یه قونور؟|Med nereye konur?|الفڭ اوستنه|واوڭ آلتنه|ن اوزرینه""")),
kur=kur("""
Şedde bir harfi iki kere okutur.|شدّه بر حرفی ایكی كره اوقوتور.|مدّ اوچ
Esre harfin altına yazılır.|اسره حرفڭ آلتنه یازیلیر.|اوستنه اوتره
Elifin üstünde med var.|الفڭ اوستنده مدّ وار.|شدّه یوق
Türkçede harf iki kere yazılır.|تركجه‌ده حرف ایكی كره یازیلیر.|شدّه اوچ"""),
kelimeler=kelime("""
حركه|hareke|hareke, ünlü işareti|isim|Arapça|حرفڭ سسنی كوسترن اشارت|harfin sesini gösteren işaret|اسره بر حركه‌در.|Esre bir harekedir.||حركه حركه‌لردر حركه‌لر
جزم|cezm|cezm, sükûn işareti|isim|Arapça|حرفی سسسز اوقوتان اشارت|harfi sessiz okutan işaret|جزم حرفڭ اوستنه قونور.|Cezm harfin üstüne konur.||جزم
تنوین|tenvin|tenvin|isim|Arapça|كلمه‌نڭ صوڭنی ن ایله اوقوتان اشارت|kelimenin sonunu n ile okutan işaret|تقریباً كلمه‌سنده تنوین وار.|Takrîben kelimesinde tenvin var.||تنوین تنوینلیدر
ملت|millet|millet, ulus|isim|Arapça|بر یرده یاشایان بیوك طوپلولق|bir yerde yaşayan büyük topluluk|ملت بایرامی قوتلادی.|Millet bayramı kutladı.||ملت
محبت|muhabbet|sevgi; sohbet|isim|Arapça|سوكی|sevgi|آناسنه محبتی بیوكدر.|Anasına muhabbeti büyüktür.|Annesine sevgisi büyüktür.|محبت محبتی
جنت|cennet|cennet|isim|Arapça|آخرتده ایولرڭ یری|âhirette iyilerin yeri|جنت كوزل بر یردر.|Cennet güzel bir yerdir.||جنت
مدت|müddet|süre|isim|Arapça|بر ایشڭ سوردیكی زمان|bir işin sürdüğü zaman|بر مدت بكلدی.|Bir müddet bekledi.|Bir süre bekledi.|مدت
قوت|kuvvet|güç|isim|Arapça|كوچ، طاقت|güç, takat|علینڭ قوتی آرتدی.|Ali'nin kuvveti arttı.|Ali'nin gücü arttı.|قوت قوتی
همت|himmet|gayret, çaba|isim|Arapça|چالیشمه آرزوسی|çalışma arzusu|همت ایدن اوكرنیر.|Himmet eden öğrenir.|Çaba gösteren öğrenir.|همت
شدت|şiddet|sertlik, kuvvet|isim|Arapça|سرتلك|sertlik|روزكارڭ شدتی آرتدی.|Rüzgârın şiddeti arttı.|Rüzgârın sertliği arttı.|شدت شدتی
محرم|muharrem|Muharrem ayı|isim|Arapça|هجری ییلڭ ایلك آیی|Hicrî yılın ilk ayı|محرم آیی كلدی.|Muharrem ayı geldi.||محرم
مرهم|merhem|merhem|isim|Arapça|یاره‌یه سورولن ایلاج|yaraya sürülen ilaç|یاره‌یه مرهم سوردی.|Yaraya merhem sürdü.||مرهم
آدم|âdem|insan|isim|Arapça|انسان|insan|ایو بر آدم.|İyi bir âdem.|İyi bir insan.|آدم
آخر|âhir|son|sıfat|Arapça|صوڭ|son|كتابڭ آخرینه كلدی.|Kitabın âhirine geldi.|Kitabın sonuna geldi.|آخر
آثار|âsâr|eserler, izler|isim|Arapça|اثرلر|eserler|اسكی آثاری سور.|Eski âsârı sever.|Eski eserleri sever.|آثار آثاری
آیت|âyet|âyet|isim|Arapça|قرآنڭ بر جمله‌سی|Kur'ân'ın bir cümlesi|هر كون بر آیت اوقور.|Her gün bir âyet okur.||آیت
تقریباً|takrîben|yaklaşık|zarf|Arapça|آشاغی یوقاری|aşağı yukarı|تقریباً بر ساعت سوردی.|Takrîben bir saat sürdü.|Yaklaşık bir saat sürdü.|تقریبا
نظراً|nazaran|göre|edat|Arapça|كوره|göre|دونه نظراً بوكون صیجاق.|Düne nazaran bugün sıcak.|Düne göre bugün sıcak.|نظرا
ابداً|ebeden|asla, ebediyen|zarf|Arapça|هیچ بر زمان|hiçbir zaman|ابداً یالان سویله‌مم.|Ebeden yalan söylemem.|Asla yalan söylemem.|ابدا
اصلاً|aslen|aslında, köken olarak|zarf|Arapça|كوك اعتباریله|kök itibarıyla|دده اصلاً كویلیدر.|Dede aslen köylüdür.||اصلا"""),
hikaye=dict(baslik="حركه‌لی كتاب",baslikTr="Harekeli Kitap",paragraflar=P("""
بر صباح خواجه افندی صنفه اسكی بر كتاب كتیردی. كتابڭ حرفلری اوستنده و آلتنده كوچك اشارتلر واردی.|Bir sabah Hoca Efendi sınıfa eski bir kitap getirdi. Kitabın harfleri üstünde ve altında küçük işaretler vardı.
«بونلر حركه‌لردر» دیدی. «اوستون حرفڭ اوستنه، اسره آلتنه یازیلیر. اوتره ده اوستده دورر. جزم ایسه حرفی سسسز اوقوتور: مرهم.»|«Bunlar harekelerdir» dedi. «Üstün harfin üstüne, esre altına yazılır. Ötre de üstte durur. Cezm ise harfi sessiz okutur: merhem.»|«Bunlar harekelerdir» dedi. «Üstün harfin üstüne, esre altına yazılır. Ötre de üstte durur. Cezm ise harfi ünlüsüz okutur: merhem.»
صوكره تخته‌یه ملت یازدی و لامڭ اوستنه بر شدّه قویدی: «شدّه بر حرفی ایكی كره اوقوتور: ملت، محبت، جنت، مدت، قوت، شدت.»|Sonra tahtaya millet yazdı ve lâmın üstüne bir şedde koydu: «Şedde bir harfi iki kere okutur: millet, muhabbet, cennet, müddet, kuvvet, şiddet.»
حسن: «اللی ده اویله دكل می؟» دیدی. خواجه افندی: «اوت، فقط تركجه كلمه‌لرده شدّه قونماز، حرف ایكی كره یازیلیر» دیدی. «بوڭا دقت ایدیڭز؛ همت ایدن اوكرنیر.»|Hasan: «Elli de öyle değil mi?» dedi. Hoca Efendi: «Evet, fakat Türkçe kelimelerde şedde konmaz, harf iki kere yazılır» dedi. «Buna dikkat ediniz; himmet eden öğrenir.»|Hasan: «Elli de öyle değil mi?» dedi. Hoca Efendi: «Evet, fakat Türkçe kelimelerde şedde konmaz, harf iki kere yazılır» dedi. «Buna dikkat ediniz; çalışan öğrenir.»
«صوڭنده ایكی اوستون اولان كلمه‌لر تنوینلیدر: تقریباً، نظراً، ابداً، اصلاً. بونلرڭ صوڭی ن اوقونور، فقط ن یازیلماز؛ ایكی اوستون الف اوزرنده دورر.»|«Sonunda iki üstün olan kelimeler tenvinlidir: takrîben, nazaran, ebeden, aslen. Bunların sonu n okunur, fakat n yazılmaz; iki üstün elif üzerinde durur.»
«الفڭ اوستنده‌كی بو اوزون اشارت مدّدر: آدم، آخر، آثار، آیت. الف اوزون اوقونور.»|«Elifin üstündeki bu uzun işaret meddir: âdem, âhir, âsâr, âyet. Elif uzun okunur.»
آقشام علی، كمال بكڭ دكاننده محرم آینده باصیلمش بر كتاب بولدی. حرفلرینده هیچ حركه یوقدی. كمال بك: «باصمه كتابلرده حركه چوغی زمان یازیلماز؛ صحتله اوقومق ایچون كلمه‌یی بیلمك لازم» دیدی.|Akşam Ali, Kemal Bey'in dükkânında Muharrem ayında basılmış bir kitap buldu. Harflerinde hiç hareke yoktu. Kemal Bey: «Basma kitaplarda hareke çoğu zaman yazılmaz; sıhhatle okumak için kelimeyi bilmek lâzım» dedi.|Akşam Ali, Kemal Bey'in dükkânında Muharrem ayında basılmış bir kitap buldu. Harflerinde hiç hareke yoktu. Kemal Bey: «Basma kitaplarda hareke çoğu zaman yazılmaz; doğru okumak için kelimeyi bilmek lâzım» dedi."""),
sorular=Q("""
خواجه افندی صنفه نه كتیردی؟|Hoca Efendi sınıfa ne getirdi?|اسكی بر كتاب|بر دفتر|بر قلم
اسره حرفڭ نره‌سنه یازیلیر؟|Esre harfin neresine yazılır?|آلتنه|اوستنه|یانینه
خواجه افندی لامڭ اوستنه نه قویدی؟|Hoca Efendi lâmın üstüne ne koydu?|شدّه|مدّ|جزم
تركجه كلمه‌لرده شدّه یرینه نه یاپیلیر؟|Türkçe kelimelerde şedde yerine ne yapılır?|حرف ایكی كره یازیلیر|حرف سیلینیر|الف قونور
ایكی اوستون نه‌نڭ اوزرنده دورر؟|İki üstün neyin üzerinde durur?|الف|واو|ن
آدم كلمه‌سنده‌كی اوزون اشارت نه‌در؟|Âdem kelimesindeki uzun işaret nedir?|مدّ|تنوین|اسره
باصمه كتابلرده حركه ناصلدر؟|Basma kitaplarda hareke nasıldır?|چوغی زمان یازیلماز|هپ یازیلیر|قیرمزی یازیلیر"""),
ozet=dict(tr="Hoca Efendi harekeleri, şeddeyi, tenvini ve meddi öğretti; akşam Ali sahafta harekesiz basılmış bir kitap buldu.",parca="خواجه افندی صنفه حركه‌لری اوكرتدی.".split(),sahte=["سیلدی","دفتر"])))
yaz(U)
