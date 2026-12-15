# Ünite 25 (Bölüm III, 3) — Tâ-yı Merbûta, Elif-i Maksûre, Harf-i Ta'rîf.
# Kaynaklar: İÜ AUZEF «Osmanlı Türkçesi» (kevserhavuzu.com/documents/1-osmanli-turkcesi-185.pdf): Osmanlı imlâsında yuvarlak te kullanılmaz,
#  telaffuzdaki te açık te (ت) yazılır; Arapça kelimelerin sonundaki yuvarlak te hâ-i resmiye (ه) ile yazılabilir.
#  Osmanlı Türkçesi Grameri (edizroma): sondaki te ya açık te ya ه (e/a); zaid te örneği شكایت.
#  AÖF TDE103U 5. ünite: elif-i maksûre — sondaki ی üstünlü harften sonra uzunluk, â: معنی/معنا، فتوی/فتوا، مصطفی/مصطفا;
#  iki üstün ء، ة، ى dışında elif üstüne; örnek «nisbeten». Tenvinli حقیقةً: dedemindili.blogspot.
#  AÖF Osmanlı Türkçesi 2, 3. ünite: harf-i ta'rîf, hurûf-ı şemsiyye/kameriyye: الشمس eş-şems, الوطن el-vatan, الملك el-mülk, الزمان ez-zamân;
#  Arapça tamlamada muzâf ه/ت ile bitiyorsa ة yazılır (ileride).
#  İSAM Çeviri Yazı Kılavuzu 13.2: kamerî ا ب ج ح خ ع غ ف ق ك م و ه ی, şemsî ت ث د ذ ر ز س ش ص ض ط ظ ل ن. Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-25",
giris=dict(baslik="Güneş ve Ay Harfleri",cumleler=C("""
عربی كلمه‌لرڭ صوڭنده‌كی ة عثمانلیجه‌ده ه یا ت ایله یازیلیر.|Arabî kelimelerin sonundaki te Osmanlıcada he ya te ile yazılır.|Arapça kelimelerin sonundaki yuvarlak te Osmanlıcada he ya da te ile yazılır.
مدرسه، صحیفه، قلعه ه ایله یازیلیر.|Medrese, sahîfe, kal'e he ile yazılır.
نعمت، دولت، رحمت ت ایله یازیلیر.|Nimet, devlet, rahmet te ile yazılır.
معنی ایله فتوی ی ایله یازیلیر، امّا الف كبی اوقونور.|Mânâ ile fetvâ ye ile yazılır, ammâ elif gibi okunur.|Mânâ ile fetvâ ye ile yazılır ama elif gibi okunur.
ال عربیجه‌ده حرف تعریفدر: الشمس، القمر.|El Arabîcede harf-i ta'rîftir: eş-şems, el-kamer.|«El» Arapçada harf-i ta'rîftir: eş-şems, el-kamer.
علی ایله حسن بوكون بو قاعده‌لری اوكرنیرلر.|Ali ile Hasan bugün bu kaideleri öğrenirler.""")),
gramer=dict(baslik="Tâ-yı Merbûta, Elif-i Maksûre, Harf-i Ta'rîf",
aciklama="<p><b>Tâ-yı merbûta</b> (yuvarlak te, <span class='fa'>ة</span>): Bazı Arapça kelimelerin sonunda bulunur. Osmanlı imlâsında çoğu zaman kullanılmaz; yerine iki yoldan biri seçilir: <b>hâ-i resmiye (<span class='fa'>ه</span>)</b> ile yazılır, -e/-a okunur (<span class='fa'>مدرسه</span> medrese, <span class='fa'>قلعه</span> kal'e); ya da <b>açık te (<span class='fa'>ت</span>)</b> ile yazılır, -t okunur (<span class='fa'>نعمت</span> nimet, <span class='fa'>دولت</span> devlet). Hangisi olduğunu kelimeyi tanıyarak bilirsin.</p><p><b>Yuvarlak te ile tenvin:</b> İki üstün <span class='fa'>ة</span> üzerine konursa elif yazılmaz: <span class='fa'>نسبةً</span> nisbeten, <span class='fa'>حقیقةً</span> hakîkaten.</p><p><b>Elif-i maksûre</b> (kısaltılmış elif): Bazı Arapça kelimelerin sonundaki <span class='fa'>ی</span>, üstünlü harften sonra uzunluk gösterir ve <b>â</b> okunur: <span class='fa'>معنی</span> mânâ, <span class='fa'>فتوی</span> fetvâ, <span class='fa'>مصطفی</span> Mustafâ. Osmanlıcada bunlar elif ile de yazılır: <span class='fa'>معنا</span>، <span class='fa'>فتوا</span>.</p><p><b>Harf-i ta'rîf</b> (<span class='fa'>ال</span>): Arapçada kelimeyi belirli yapar. <b>Kamerî</b> (ay) harfle başlayan kelimede lam okunur: <span class='fa'>القمر</span> el-kamer, <span class='fa'>الوطن</span> el-vatan. <b>Şemsî</b> (güneş) harfle başlayan kelimede lam yazılır ama okunmaz, sonraki harf iki kere okunur: <span class='fa'>الشمس</span> eş-şems, <span class='fa'>الزمان</span> ez-zamân.</p>",
tablolar=[dict(baslik="Yuvarlak te Osmanlıcada",satirlar=[["Yazılış","Okunuş","Örnek"],["ه","-e / -a","مدرسه medrese · قلعه kal'e"],["ت","-t","نعمت nimet · دولت devlet"],["ةً (tenvinli)","-ten","نسبةً nisbeten"]]),
 dict(baslik="Güneş ve ay harfleri",satirlar=[["Takım","Harfler","Lam","Örnek"],["kamerî","ا ب ج ح خ ع غ ف ق ك م و ه ی","okunur","القمر el-kamer"],["şemsî","ت ث د ذ ر ز س ش ص ض ط ظ ل ن","okunmaz","الشمس eş-şems"]]),
 dict(baslik="Elif-i maksûre",satirlar=[["Yazılış","Elifle","Okunuş"],["معنی","معنا","mânâ"],["فتوی","فتوا","fetvâ"],["مصطفی","مصطفا","Mustafâ"]])],
kartBaslik="Yeni bilgiler (dokun, dinle)",
kartlar=[["ة","yuvarlak te","nisbeten"],["ه","-e / -a","medrese"],["ت","-t","nimet"],["ی","elif-i maksûre — â","mânâ"],["القمر","kamerî — el-","el-kamer"],["الشمس","şemsî — eş-","eş-şems"]],
notlar=["<b>Yuvarlak te nerede kalır?</b> Tenvinde (<span class='fa'>حقیقةً</span>) ve Arapça tamlamalarda yazılır; tamlamaları Bölüm III'ün sonunda göreceksin.","<b>Okumada:</b> Şemsî harften önceki lamı okumazsın ama yazıda her zaman <span class='fa'>ال</span> durur.","<b>Elif-i maksûre</b> Osmanlıcada sık sık elif ile de yazılır; ikisini de tanı."],
ornekler=C("""
مدرسه|medrese|
نعمت|nimet|
دولت|devlet|
نسبةً|nisbeten|
معنی|mânâ|
فتوی|fetvâ|
القمر|el-kamer|
الشمس|eş-şems|
الوطن|el-vatan|""")),
bosluk=bosluk("""
بو كلمه‌نڭ ___ نه‌در؟|معناسی|معنسی|معنه‌سی|Bu kelimenin mânâsı nedir?
___ بیوك بر بنادر.|مدرسه|مدرست|مدرسة|Medrese büyük bir binadır.
بو ___ چوق اسكیدر.|قلعه|قلعت|قلاع|Bu kal'e çok eskidir.
الشمس كلمه‌سنده لام ___.|اوقونماز|اوقونور|ایكی كره اوقونور|Eş-şems kelimesinde lâm okunmaz.
القمر كلمه‌سنده لام ___.|اوقونور|اوقونماز|ایكی كره اوقونور|El-kamer kelimesinde lâm okunur.
بو ایش ___ قولای.|نسبةً|نسبه‌ن|نسبتن|Bu iş nisbeten kolay.
مفتی افندی بر ___ ویردی.|فتوی|فتوه|فتون|Müftü Efendi bir fetvâ verdi.
ت ایله یازیلان كلمه: ___|رحمت|مدرسه|قلعه|Te ile yazılan kelime: rahmet.
ه ایله یازیلان كلمه: ___|صحیفه|دولت|قدرت|He ile yazılan kelime: sahîfe."""),
secim=secim("""
مدرسه|مدرست|Medrese'nin sonundaki yuvarlak te Osmanlıcada he ile yazılır.|«Medrese» hangisi?
نعمت|نعمه|Nimet'in sonu t okunur, açık te ile yazılır.|«Nimet» hangisi?
دولت|دوله|Devlet'in sonu t okunur, açık te ile yazılır.|«Devlet» hangisi?
معنی|معنای|Elif-i maksûre: sondaki ye â okunur.|«Mânâ» hangisi?
فتوی|فتوای|Elif-i maksûre: sondaki ye â okunur.|«Fetvâ» hangisi?
نسبةً|نسبه‌ن|Tenvin yuvarlak te üstüne konur; elif de n de yazılmaz.|«Nisbeten» hangisi?
الشمس|اشمس|Harf-i ta'rîf yazılır; şemsî harften önce lam okunmaz.|«Eş-şems» hangisi?
القمر|اقمر|Harf-i ta'rîf yazılır ve kamerî harften önce okunur.|«El-kamer» hangisi?"""),
diyaloglar=[dict(baslik="Güneş Harfi mi, Ay Harfi mi?",durum="Hoca Efendi tahtaya Arapça kelimeler yazmış; Ali ile Hasan okuyor.",kisiler={"Hoca Efendi":5,"Ali":1,"Hasan":2},satirlar=D("""
Hoca Efendi|تخته‌ده‌كی كلمه‌یی كیم اوقویه‌جق؟ الشمس.|Tahtadaki kelimeyi kim okuyacak? Eş-şems.
Ali|بن اوقورم: الشمس!|Ben okurum: el-şems!|Ben okurum: el-şems! (yanlış)
Hoca Efendi|دقت ایت، ش شمسی بر حرفدر. لام اوقونماز.|Dikkat et, şın şemsî bir harftir. Lâm okunmaz.
Hasan|اویله ایسه الشمس اوقونور.|Öyle ise eş-şems okunur.
Hoca Efendi|آفرین. یا بو؟ القمر.|Aferin. Ya bu? El-kamer.
Ali|ق قمری بر حرفدر؛ لام اوقونور: القمر.|Kaf kamerî bir harftir; lâm okunur: el-kamer.
Hoca Efendi|طوغرو. شمس كونش، قمر آی دیمكدر.|Doğru. Şems güneş, kamer ay demektir.
Hasan|خواجه افندی، مدرسه نیچون ه ایله یازیلمش؟|Hoca Efendi, medrese niçin he ile yazılmış?
Hoca Efendi|عربیده صوڭی ة‌در؛ بز اونی ه ایله یازارز.|Arabîde sonu tedir; biz onu he ile yazarız.|Arapçada sonu yuvarlak tedir; biz onu he ile yazarız.
Ali|یا نعمت؟ او ت ایله یازیلمش.|Ya nimet? O te ile yazılmış.
Hoca Efendi|اوت، بعضیسی ت، بعضیسی ه ایله یازیلیر.|Evet, bazısı te, bazısı he ile yazılır.
Hasan|هر كلمه‌یی آیری آیری اوكرنمك لازم.|Her kelimeyi ayrı ayrı öğrenmek lâzım."""))],
esle=esle("""
مدرسه|صوڭی ه ایله یازیلیر.
نعمت|صوڭی ت ایله یازیلیر.
معنی|صوڭنده‌كی ی الف اوقونور.
نسبةً|ة اوزرنده تنوین وار.
الشمس|لام اوقونماز.
القمر|لام اوقونور."""),
okuma=dict(baslik="ة، ی و ال",baslikTr="Yuvarlak Te, Elif-i Maksûre ve Harf-i Ta'rîf",paragraflar=P("""
عربیده بعض كلمه‌لرڭ صوڭنده ة واردر. عثمانلیجه‌ده بو حرف چوغی زمان یازیلماز؛ یرینه ه یا ت یازیلیر. ه ایله یازیلان كلمه‌لر ه یا ا، ت ایله یازیلانلر ت ایله بیتر.|Arabîde bazı kelimelerin sonunda te vardır. Osmanlıcada bu harf çoğu zaman yazılmaz; yerine he ya te yazılır. He ile yazılan kelimeler e ya a, te ile yazılanlar t ile biter.|Arapçada bazı kelimelerin sonunda yuvarlak te vardır. Osmanlıcada bu harf çoğu zaman yazılmaz; yerine he ya da te yazılır. He ile yazılan kelimeler e ya da a, te ile yazılanlar t ile biter.
بعض عربی كلمه‌لرڭ صوڭنده‌كی ی الف كبی اوقونور: معنی، فتوی، مصطفی. بوڭا الف مقصوره دینیر. بو كلمه‌لر الف ایله ده یازیلیر: معنا.|Bazı Arabî kelimelerin sonundaki ye elif gibi okunur: mânâ, fetvâ, Mustafâ. Buna elif-i maksûre denir. Bu kelimeler elif ile de yazılır: mânâ.|Bazı Arapça kelimelerin sonundaki ye elif gibi okunur: mânâ, fetvâ, Mustafâ. Buna elif-i maksûre denir. Bu kelimeler elif ile de yazılır: mânâ.
ال حرف تعریفدر. قمری حرفلرده لام اوقونور: القمر، الوطن. شمسی حرفلرده لام اوقونماز، صوكره‌كی حرف ایكی كره اوقونور: الشمس، الزمان.|El harf-i ta'rîftir. Kamerî harflerde lâm okunur: el-kamer, el-vatan. Şemsî harflerde lâm okunmaz, sonraki harf iki kere okunur: eş-şems, ez-zamân."""),
sorular=Q("""
عثمانلیجه‌ده ة یرینه نه یازیلیر؟|Osmanlıcada yuvarlak te yerine ne yazılır?|ه یا ت|ی یا و|هیچ بر شی
معنی كلمه‌سنڭ صوڭنده‌كی ی ناصل اوقونور؟|Mânâ kelimesinin sonundaki ye nasıl okunur?|الف كبی|ی كبی|هیچ اوقونماز
صوڭده الف كبی اوقونان یه نه دینیر؟|Sonda elif gibi okunan yeye ne denir?|الف مقصوره|حرف تعریف|تنوین
شمسی حرفلرده لام ناصلدر؟|Şemsî harflerde lâm nasıldır?|اوقونماز|ایكی كره اوقونور|ه اولور
القمر ده لام اوقونور می؟|El-kamer'de lâm okunur mu?|اوت، ق قمریدر|خیر، ق شمسیدر|خیر، یازیلماز""")),
kur=kur("""
Medrese he ile yazılır.|مدرسه ه ایله یازیلیر.|ت ة
Lâm şemsî harflerde okunmaz.|لام شمسی حرفلرده اوقونماز.|قمری اوقونور
Mânâ elif ile de yazılır.|معنی الف ایله ده یازیلیر.|ی ت
Şems güneş demektir.|شمس كونش دیمكدر.|قمر آی"""),
kelimeler=kelime("""
مدرسه|medrese|medrese, okul|isim|Arapça|علم اوكرنیلن یر|ilim öğrenilen yer|اسكی بر مدرسه كوردك.|Eski bir medrese gördük.||مدرسه
حادثه|hâdise|olay|isim|Arapça|اولان ایش|olan iş|بیوك بر حادثه اولدی.|Büyük bir hâdise oldu.|Büyük bir olay oldu.|حادثه
ولایت|vilâyet|il, vilayet|isim|Arapça|بر والینڭ ایداره ایتدیكی یر|bir valinin idare ettiği yer|اسكی ولایت قوناغی.|Eski vilâyet konağı.||ولایت
صنعت|san'at|sanat, zanaat|isim|Arapça|ال ایله یاپیلان كوزل ایش|el ile yapılan güzel iş|خط بر صنعتدر.|Hat bir san'attir.|Hat bir sanattır.|صنعت
علامت|alâmet|işaret, belirti|isim|Arapça|نشان، ایز|nişan, iz|بو بر ایو علامتدر.|Bu bir iyi alâmettir.|Bu iyi bir işarettir.|علامت
مسافه|mesâfe|uzaklık|isim|Arapça|ایكی یر آراسی|iki yer arası|مسافه اوزوندر.|Mesâfe uzundur.|Uzaklık fazladır.|مسافه
نعمت|nimet|nimet|isim|Arapça|الله‌ڭ ویردیكی ایولك|Allah'ın verdiği iyilik|اكمك بر نعمتدر.|Ekmek bir nimettir.||نعمت
دولت|devlet|devlet|isim|Arapça|بر ملتڭ ایداره‌سی|bir milletin idaresi|دولت مكتبلر آچدی.|Devlet mektepler açtı.||دولت
رحمت|rahmet|merhamet; yağmur|isim|Arapça|مرحمت|merhamet|یاغمور رحمتدر.|Yağmur rahmettir.||رحمت
شكایت|şikâyet|yakınma|isim|Arapça|یاقینمه|yakınma|هیچ شكایت ایتمدی.|Hiç şikâyet etmedi.||شكایت
قدرت|kudret|güç|isim|Arapça|كوچ|güç|الله‌ڭ قدرتی بیوكدر.|Allah'ın kudreti büyüktür.||قدرت
نسبةً|nisbeten|görece, oranla|zarf|Arapça|باشقه‌سنه كوره|başkasına göre|بو درس نسبةً قولای.|Bu ders nisbeten kolay.|Bu ders görece kolay.|نسبة
حقیقةً|hakîkaten|gerçekten|zarf|Arapça|كرچكدن|gerçekten|حقیقةً كوزل بر كتاب.|Hakîkaten güzel bir kitap.|Gerçekten güzel bir kitap.|حقیقة
معنی|mânâ|anlam|isim|Arapça|بر كلمه‌نڭ آڭلاتدیغی|bir kelimenin anlattığı|بو كلمه‌نڭ معناسی نه؟|Bu kelimenin mânâsı ne?|Bu kelimenin anlamı ne?|معنی
فتوی|fetvâ|fetva|isim|Arapça|مفتینڭ ویردیكی دینی جواب|müftünün verdiği dînî cevap|مفتی افندی فتوی ویردی.|Müftü Efendi fetvâ verdi.||فتوی
تعریف|ta'rîf|tanım, tarif|isim|Arapça|بر شیئی آڭلاتمه|bir şeyi anlatma|یولی تعریف ایتدی.|Yolu tarif etti.||تعریف تعریفدر
شمس|şems|güneş|isim|Arapça|كونش|güneş|شمس دوغدی.|Şems doğdu.|Güneş doğdu.|شمس الشمس
قمر|kamer|ay|isim|Arapça|كیجه پارلایان آی|gece parlayan ay|قمر پارلاق ایدی.|Kamer parlak idi.|Ay parlaktı.|قمر القمر
وطن|vatan|vatan|isim|Arapça|طوغولان یر|doğulan yer|وطن سوكیسی.|Vatan sevgisi.||وطن الوطن
ملك|mülk|mal, mülk|isim|Arapça|بر كیمسه‌نڭ مالی|bir kimsenin malı|بو دكان اونڭ ملكیدر.|Bu dükkân onun mülküdür.||ملك الملك"""),
hikaye=dict(baslik="كونش حرفلری",baslikTr="Güneş Harfleri",paragraflar=P("""
بر صباح خواجه افندی تخته‌یه ایكی كلمه یازدی: مدرسه، نعمت. «ایكیسنڭ ده صوڭی عربیده ة ایدی» دیدی.|Bir sabah Hoca Efendi tahtaya iki kelime yazdı: medrese, nimet. «İkisinin de sonu Arabîde te idi» dedi.|Bir sabah Hoca Efendi tahtaya iki kelime yazdı: medrese, nimet. «İkisinin de sonu Arapçada yuvarlak te idi» dedi.
«بز بعضیسنی ه ایله یازارز: صحیفه، قلعه، حادثه، مسافه. بعضیسنی ده ت ایله: دولت، رحمت، عادت، شكایت، قدرت، صنعت، علامت، ولایت. هانكیسی اولدیغنی كلمه‌یی طانیه‌رق بیلیرز.»|«Biz bazısını he ile yazarız: sahîfe, kal'e, hâdise, mesâfe. Bazısını da te ile: devlet, rahmet, âdet, şikâyet, kudret, san'at, alâmet, vilâyet. Hangisi olduğunu kelimeyi tanıyarak biliriz.»
«ة اوزرنده تنوین اولورسه الف یازیلماز: نسبةً، حقیقةً.» علی: «حقیقةً قولای!» دیدی.|«Te üzerinde tenvin olursa elif yazılmaz: nisbeten, hakîkaten.» Ali: «Hakîkaten kolay!» dedi.|«Yuvarlak te üzerinde tenvin olursa elif yazılmaz: nisbeten, hakîkaten.» Ali: «Gerçekten kolay!» dedi.
صوكره خواجه افندی معنی و فتوی یازدی: «بونلرڭ صوڭنده‌كی ی الف كبی اوقونور: معنی، فتوی. بوڭا الف مقصوره دینیر.»|Sonra Hoca Efendi mânâ ve fetvâ yazdı: «Bunların sonundaki ye elif gibi okunur: mânâ, fetvâ. Buna elif-i maksûre denir.»
«ال حرف تعریفدر. قمری حرفده لام اوقونور: القمر، الوطن، الملك. شمسی حرفده اوقونماز: الشمس.» حسن: «شمس كونش، قمر آی دیمك دكل می؟» دیدی.|«El harf-i ta'rîftir. Kamerî harfte lâm okunur: el-kamer, el-vatan, el-mülk. Şemsî harfte okunmaz: eş-şems.» Hasan: «Şems güneş, kamer ay demek değil mi?» dedi.
خواجه افندی: «اوت. بونلری بیلن، اسكی كتابلرده‌كی عربی سوزلری قولای اوقور» دیدی.|Hoca Efendi: «Evet. Bunları bilen, eski kitaplardaki Arabî sözleri kolay okur» dedi.|Hoca Efendi: «Evet. Bunları bilen, eski kitaplardaki Arapça sözleri kolay okur» dedi.
آقشام كمال بك علییه اسكی بر كتابڭ ایلك صحیفه‌سنی كوستردی. علی اوراده الشمس كلمه‌سنی بولدی و طوغرو اوقودی: الشمس.|Akşam Kemal Bey Ali'ye eski bir kitabın ilk sahîfesini gösterdi. Ali orada eş-şems kelimesini buldu ve doğru okudu: eş-şems.|Akşam Kemal Bey Ali'ye eski bir kitabın ilk sayfasını gösterdi. Ali orada eş-şems kelimesini buldu ve doğru okudu: eş-şems."""),
sorular=Q("""
خواجه افندی تخته‌یه ایلك اول هانكی كلمه‌لری یازدی؟|Hoca Efendi tahtaya ilk önce hangi kelimeleri yazdı?|مدرسه، نعمت|شمس، قمر|معنی، فتوی
قلعه هانكی حرفله بیتر؟|Kal'e hangi harfle biter?|ه|ت|ة
دولت هانكی حرفله بیتر؟|Devlet hangi harfle biter?|ت|ه|ی
ة اوزرنده تنوین اولورسه نه یازیلماز؟|Yuvarlak te üzerinde tenvin olursa ne yazılmaz?|الف|ة|ه
معنی‌ده‌كی ی ناصل اوقونور؟|Mânâdaki ye nasıl okunur?|الف كبی|ی كبی|و كبی
قمر نه دیمكدر؟|Kamer ne demektir?|آی|كونش|ییلدیز
آقشام علی هانكی كلمه‌یی بولدی؟|Akşam Ali hangi kelimeyi buldu?|الشمس|القمر|الوطن"""),
ozet=dict(tr="Hoca Efendi yuvarlak teyi, elif-i maksûreyi ve harf-i ta'rîfi öğretti; akşam Ali eski bir kitapta eş-şems kelimesini doğru okudu.",parca="علی اسكی بر كتابده الشمس كلمه‌سنی اوقودی.".split(),sahte=["القمر","یازدی"])))
yaz(U)
