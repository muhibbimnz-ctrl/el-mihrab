# Ünite 16 (Bölüm II, 7) — Fiil: Mastar, Emir, Olumsuzluk. Kaide kaynağı: İÜ AUZEF «Osmanlı Türkçesi» ders kitabı
# (kevserhavuzu.com/documents/1-osmanli-turkcesi-185.pdf: mastar قاچمق، كچمك — kalın/ince kelimeye göre kaf/kef; olumsuzluk ـمه
# آلمه، ویرمه, arkasından ek gelince he düşer ویرممك; emir 2. çokluk آچڭ، سچڭ, ünlüden sonra ی: طاشییڭ; قالڭز; 3. kişi دورسون، ایسته سین).
# Metinler özgün. 3. kişi emrinde yalnız kaynaktaki tipteki fiiller kullanıldı (دورسون، اوطورسون، كلسین).
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-16",
giris=dict(baslik="Mektebe Dönüş",cumleler=C("""
خواجه افندی: «كتابلریڭزی آچڭ!» دیدی.|Hoca Efendi: «Kitaplarınızı açın!» dedi.
«قونوشمیڭ، صوصڭ!»|«Konuşmayın, susun!»
علی تخته‌یه قالقدی.|Ali tahtaya kalktı.
اوقومق و یازمق كوزلدر.|Okumak ve yazmak güzeldir.
تنبل اولمه، چالیش!|Tembel olma, çalış!""")),
gramer=dict(baslik="Fiil: Mastar, Emir, Olumsuzluk",
aciklama="<p><b>Kaide 1 — Mastar (-mak, -mek):</b> Kalın fiilde <b>kaf</b> ile <span class='fa'>ـمق</span>: <span class='fa'>یازمق</span> «yazmak», <span class='fa'>قاچمق</span> «kaçmak». İnce fiilde <b>kef</b> ile <span class='fa'>ـمك</span>: <span class='fa'>كچمك</span> «geçmek», <span class='fa'>ویرمك</span> «vermek». Mastar eki atılınca <b>kök</b> kalır: <span class='fa'>یاز</span>، <span class='fa'>كچ</span>.</p><p><b>Kaide 2 — Emir:</b> «Sen»e emir kökün kendisidir: <span class='fa'>یاز!</span> «yaz!», <span class='fa'>اوقو!</span> «oku!». «Siz»e <span class='fa'>ـڭ</span>, araya giren ünlü yazılmaz: <span class='fa'>آچڭ</span> «açın», <span class='fa'>سچڭ</span> «seçin». Ünlüyle biten fiilde araya <span class='fa'>ی</span> girer: <span class='fa'>اوقویڭ</span> «okuyun», <span class='fa'>طاشییڭ</span> «taşıyın». Daha kibarı <span class='fa'>ـڭز</span>: <span class='fa'>قالڭز</span> «kalınız». «O»na: <span class='fa'>دورسون</span> «dursun», <span class='fa'>ایسته‌سین</span> «istesin».</p><p><b>Kaide 3 — Olumsuzluk (-ma, -me):</b> <span class='fa'>ـمه</span>: <span class='fa'>آلمه</span> «alma», <span class='fa'>ویرمه</span> «verme». Arkasından ek gelince <b>he düşer</b>, yalnız mim kalır: <span class='fa'>ویرممك</span> «vermemek», <span class='fa'>قونوشمیڭ</span> «konuşmayın».</p>",
tablolar=[dict(baslik="Mastar ve kök",satirlar=[["Mastar","Okunuşu","Kök"],["یازمق","yazmak","یاز"],["اوقومق","okumak","اوقو"],["قاچمق","kaçmak","قاچ"],["كچمك","geçmek","كچ"],["ویرمك","vermek","ویر"],["ایشیتمك","işitmek","ایشیت"]]),
 dict(baslik="Emir",satirlar=[["Kişi","durmak","gelmek","okumak"],["sen","دور","كل","اوقو"],["siz","دورڭ","كلڭ","اوقویڭ"],["siz (kibar)","دورڭز","كلڭز","اوقویڭز"],["o","دورسون","كلسین","اوقوسون"]]),
 dict(baslik="Olumsuzluk",satirlar=[["Olumlu","Olumsuz","Okunuşu"],["آل","آلمه","alma"],["ویر","ویرمه","verme"],["یازمق","یازممق","yazmamak"],["ویرمك","ویرممك","vermemek"],["قونوشڭ","قونوشمیڭ","konuşmayın"]])],
kartBaslik="Fiil ekleri (dokun, dinle)",
kartlar=[["ـمق","mastar, kalın","yazmak"],["ـمك","mastar, ince","vermek"],["ـڭ","emir: -ın, -in","açın"],["ـڭز","emir: -ınız","kalınız"],["ـسون / ـسین","emir: -sun, -sin","dursun"],["ـمه","olumsuz: -ma, -me","alma"]],
notlar=["<b>He düşer:</b> <span class='fa'>اولمه</span> «olma» ama <span class='fa'>اولمیڭ</span> «olmayın», <span class='fa'>ایشیتمدی</span> «işitmedi».","<b>Kaf mı, kef mi?</b> Mastar ekinde de kelimenin kalın ya da ince oluşuna bak: <span class='fa'>یازمق</span>، <span class='fa'>كلمك</span>.","<b>Emir eki ile iyelik eki</b> aynı yazılır: <span class='fa'>آچڭ</span> «açın» – <span class='fa'>كتابڭ</span> «kitabın». Fiil kökünden sonra geldiği için karışmaz."],
ornekler=C("""
یازمق|yazmak|
كچمك|geçmek|
آچڭ|açın|
اوقویڭ|okuyun|
دورسون|dursun|
آلمه|alma|
ویرممك|vermemek|
قونوشمیڭ|konuşmayın|
علی تخته‌یه قالقدی.|Ali tahtaya kalktı.
تنبل اولمه، چالیش!|Tembel olma, çalış!""")),
bosluk=bosluk("""
خواجه افندی: «كتابلریڭزی ___!» دیدی.|آچڭ|آچیڭ|آچمه|Hoca Efendi: «Kitaplarınızı açın!» dedi.
«قونوشمیڭ، ___!»|صوصڭ|صوصیڭ|صوصمه|«Konuşmayın, susun!»
تنبل ___، چالیش!|اولمه|اولما|اولمیه|Tembel olma, çalış!
اوقومق و ___ كوزلدر.|یازمق|یازمك|یازمه|Okumak ve yazmak güzeldir.
كچ ___ ایچون اركن قالق!|قالممق|قالمه‌مق|قالمق|Geç kalmamak için erken kalk!
«علی یرینه ___!»|اوطورسون|اوطورسین|اوطورمه|«Ali yerine otursun!»
«علی، تخته‌یه ___!»|قالق|قالقمق|قالقڭز|«Ali, tahtaya kalk!»
«شاكردلر، صیره‌لریڭزه ___!»|كچڭ|كچیڭ|كچمه|«Şakirdler, sıralarınıza geçin!»"""),
secim=secim("""
یازمق|یازمك|Kalın fiilde mastar eki ـمق'dır.|«Yazmak» hangisi?
كچمك|كچمق|İnce fiilde mastar eki ـمك'dir.|«Geçmek» hangisi?
آچڭ|آچیڭ|Ünsüzden sonra emir eki ـڭ; araya ünlü yazılmaz.|«Açın» hangisi?
اوقویڭ|اوقوڭ|Ünlüyle biten fiilde araya ی girer.|«Okuyun» hangisi?
آلمه|آلما|Olumsuzluk eki ـمه yazılır.|«Alma» hangisi?
ویرممك|ویرمه‌مك|Olumsuzluk ekinden sonra ek gelince he düşer.|«Vermemek» hangisi?
دورسون|دورسن|3. kişi emri: دورسون.|«Dursun» hangisi?
قونوشمیڭ|قونوشمه‌یڭ|He düşer; ek ی ile gelir.|«Konuşmayın» hangisi?"""),
diyaloglar=[dict(baslik="Sınıfta",durum="Yaz tatilinden sonra mektebin ilk günü; Hoca Efendi derse başlıyor.",kisiler={"Hoca Efendi":5,"Ali":1,"Hasan":2},satirlar=D("""
Hoca Efendi|خوش كلدیڭز چوجوقلر! هپڭز یریڭزه اوطورڭ.|Hoş geldiniz çocuklar! Hepiniz yerinize oturun.
Ali|خواجه افندی، كتابلری آچه‌لم می؟|Hoca Efendi, kitapları açalım mı?
Hoca Efendi|اوت، آچڭ. اوننجی صحیفه‌یی بولڭ.|Evet, açın. Onuncu sahifeyi bulun.
Hasan|خواجه افندی، بن قلممی اونوتدم!|Hoca Efendi, ben kalemimi unuttum!
Hoca Efendi|ضرر یوق. علی، اوڭا بر قلم ویر.|Zarar yok. Ali, ona bir kalem ver.
Ali|بویور حسن، آل.|Buyur Hasan, al.
Hoca Efendi|شمدی قونوشمیڭ، دقتله باقڭ.|Şimdi konuşmayın, dikkatle bakın.
Hoca Efendi|علی، تخته‌یه قالق و بو كلمه‌یی یاز.|Ali, tahtaya kalk ve bu kelimeyi yaz.
Ali|تباشیر نره‌ده خواجه افندی؟|Tebeşir nerede Hoca Efendi?
Hoca Efendi|ماصه‌نڭ اوستنده. یاواش یاز، عجله ایتمه!|Masanın üstünde. Yavaş yaz, acele etme!
Hasan|علی چوق كوزل یازدی!|Ali çok güzel yazdı!
Hoca Efendi|آفرین! چالیشقان اولڭ، تنبل اولمیڭ.|Aferin! Çalışkan olun, tembel olmayın."""))],
esle=esle("""
كیم قلمنی اونوتدی؟|حسن.
علی حسنه نه ویردی؟|بر قلم.
تباشیر نره‌ده؟|ماصه‌نڭ اوستنده.
علی نره‌یه قالقدی؟|تخته‌یه.
هانكی صحیفه‌یی بولدیلر؟|اوننجی صحیفه‌یی.
ناصل یازمالی؟|یاواش."""),
okuma=dict(baslik="مصدر و امر",baslikTr="Mastar ve Emir",paragraflar=P("""
«یازمق»، «كچمك» كبی كلمه‌لره مصدر دینیر. قالین كلمه‌ده «ـمق»، اینجه كلمه‌ده «ـمك» یازیلیر.|«Yazmak», «geçmek» gibi kelimelere mastar denir. Kalın kelimede «-mak», ince kelimede «-mek» yazılır.
امرده آراده‌كی سس یازیلماز: آچڭ، سچڭ. سسلی ایله بیتن فعلده آرایه «ی» كیریر: اوقویڭ، طاشییڭ.|Emirde aradaki ses yazılmaz: açın, seçin. Sesli ile biten fiilde araya «y» girer: okuyun, taşıyın.
اولومسزلق اكی «ـمه»در: آلمه، ویرمه. آرقه‌سندن اك كلیرسه «ه» دوشر: ویرممك، قونوشمیڭ.|Olumsuzluk eki «-ma»dır: alma, verme. Arkasından ek gelirse «e» düşer: vermemek, konuşmayın."""),
sorular=Q("""
«یازمق» كلمه‌سنه نه دینیر؟|«Yazmak» kelimesine ne denir?|مصدر|امر|ضمیر
اینجه كلمه‌ده مصدر اكی نه‌در؟|İnce kelimede mastar eki nedir?|«ـمك»|«ـمق»|«ـمه»
«اوقویڭ» ده آرایه نه كیرمش؟|«Okuyun»da araya ne girmiş?|«ی»|«ن»|«و»
اولومسزلق اكی نه‌در؟|Olumsuzluk eki nedir?|«ـمه»|«ـلی»|«ـجی»
«ویرممك» ده هانكی حرف دوشمش؟|«Vermemek»te hangi harf düşmüş?|«ه»|«م»|«ر»""")),
kur=kur("""
Ali tahtaya kalktı.|علی تخته‌یه قالقدی.|صیره‌یه اوطوردی
Tembel olma, çalış!|تنبل اولمه، چالیش!|چالیشقان قونوش
Okumak ve yazmak güzeldir.|اوقومق و یازمق كوزلدر.|اوقومك یازمه
Hoca Efendi: «Kitaplarınızı açın!» dedi.|خواجه افندی: «كتابلریڭزی آچڭ!» دیدی.|آچمه قاپاتڭ"""),
kelimeler=kelime("""
صنف|sınıf|sınıf|isim|Arapça|درس اوقونان اوطه|ders okunan oda|صنف ساكت اولدی.|Sınıf sâkit oldu.||صنف صنفه
تخته|tahta|kara tahta|isim|Farsça|اوستنه تباشیرله یازیلان قره لوحه|üstüne tebeşirle yazılan kara levha|علی تخته‌یه قالقدی.|Ali tahtaya kalktı.||تخته تخته‌یه
تباشیر|tebeşir|tebeşir|isim|Farsça|تخته‌یه یازمغه یارایان آق پارچه|tahtaya yazmağa yarayan ak parça|علی تباشیری آلدی.|Ali tebeşiri aldı.||تباشیر تباشیری
صیره|sıra|sıra|isim|Arapça|شاكردلرڭ اوطوردیغی اوزون اسكمله|şakirdlerin oturduğu uzun iskemle|شاكردلر صیره‌لرینده ایدی.|Şakirdler sıralarında idi.||صیره صیره‌لرینده صیره‌لریڭزه
تنفس|teneffüs|teneffüs|isim|Arapça|ایكی درس آراسنده‌كی دیڭلنمه|iki ders arasındaki dinlenme|تنفسده باغچه‌ده اوینادیلر.|Teneffüste bahçede oynadılar.||تنفس تنفسده
شاكرد|şakird|öğrenci|isim|Farsça|مكتبده اوقویان چوجوق|mektepte okuyan çocuk|بوتون شاكردلر صیره‌لرینده ایدی.|Bütün şakirdler sıralarında idi.||شاكرد شاكردلر شاكردلره
سؤال|sual|soru|isim|Arapça|جوابی ایستنن سوز|cevabı istenen söz|خواجه افندی بر سؤال صوردی.|Hoca Efendi bir sual sordu.||سؤال سؤالی
جواب|cevap|cevap|isim|Arapça|سؤاله ویریلن قارشیلق|suale verilen karşılık|علی جوابی بیلیوردی.|Ali cevabı biliyordu.||جواب جوابی
قاعده|kaide|kural|isim|Arapça|اویولمسی لازم اولان یول|uyulması lâzım olan yol|خواجه افندی یڭی بر قاعده یازدی.|Hoca Efendi yeni bir kaide yazdı.||قاعده قاعده‌یی
ساكت|sâkit|sessiz|sıfat|Arapça|سسی چیقمایان|sesi çıkmayan|صنف ساكت اولدی.|Sınıf sâkit oldu.||ساكت
اركن|erken|erken|sıfat|Türkçe|وقتندن اول|vaktinden evvel|علی صباح اركن قالقدی.|Ali sabah erken kalktı.||اركن
كچ|geç|geç|sıfat|Türkçe|وقتندن صوكره|vaktinden sonra|مكتبه كچ قالمق ایستمیوردی.|Mektebe geç kalmak istemiyordu.||كچ
چالیشقان|çalışkan|çalışkan|sıfat|Türkçe|چوق چالیشان|çok çalışan|آفرین، چالیشقان اوغلم!|Aferin, çalışkan oğlum!||چالیشقان
تنبل|tembel|tembel|sıfat|Farsça|چالیشمغی سومه‌ین|çalışmağı sevmeyen|تنبل اولمه، چالیش!|Tembel olma, çalış!||تنبل
قالقمق|kalkmak|kalkmak|fiil|Türkçe|آیاق اوستنه دیكیلمك|ayak üstüne dikilmek|علی صباح اركن قالقدی.|Ali sabah erken kalktı.||قالقمق قالقدی قالق
قونوشمق|konuşmak|konuşmak|fiil|Türkçe|سوز سویله‌مك|söz söylemek|قونوشمیڭ، صوصڭ!|Konuşmayın, susun!||قونوشمق قونوشمیڭ قونوشیوردی
صوصمق|susmak|susmak|fiil|Türkçe|هیچ سوز سویله‌مه‌مك|hiç söz söylememek|هپڭز اوطورڭ و صوصڭ!|Hepiniz oturun ve susun!||صوصمق صوصڭ
ایشیتمك|işitmek|duymak|fiil|Türkçe|قولاقله سسی آلمق|kulakla sesi almak|حسن سؤالی ایشیتمدی.|Hasan suali işitmedi.||ایشیتمك ایشیتمدی
صایمق|saymak|saymak|fiil|Türkçe|«بر، ایكی، اوچ» دیه كیتمك|«bir, iki, üç» diye gitmek|علی ایله حسن آغاجلری صایدیلر.|Ali ile Hasan ağaçları saydılar.||صایمق صایدیلر
آڭلاتمق|anlatmak|anlatmak|fiil|Türkçe|بر شیئی باشقه‌سنه بیلدیرمك|bir şeyi başkasına bildirmek|خواجه افندی قاعده‌یی آڭلاتدی.|Hoca Efendi kaideyi anlattı.||آڭلاتمق آڭلاتدی"""),
hikaye=dict(baslik="مكتبه دونوش",baslikTr="Mektebe Dönüş",paragraflar=P("""
یاز تعطیلی بیتدی. علی صباح اركن قالقدی؛ مكتبه كچ قالمق ایستمیوردی.|Yaz tatili bitti. Ali sabah erken kalktı; mektebe geç kalmak istemiyordu.
صنفه كیردیكنده بوتون شاكردلر صیره‌لرینده ایدی. خواجه افندی: «هپڭز یریڭزه اوطورڭ و صوصڭ!» دیدی. صنف ساكت اولدی.|Sınıfa girdiğinde bütün şakirdler sıralarında idi. Hoca Efendi: «Hepiniz yerinize oturun ve susun!» dedi. Sınıf sâkit oldu.
خواجه افندی تخته‌یه یڭی بر قاعده یازدی: «مصدر اكی ـمق و ـمك‌در.» صوكره شاكردلره بو قاعده‌یی آڭلاتدی.|Hoca Efendi tahtaya yeni bir kaide yazdı: «Mastar eki -mak ve -mek'tir.» Sonra şakirdlere bu kaideyi anlattı.
«علی، تخته‌یه قالق! بر مصدر یاز.» علی تباشیری آلدی و «اوقومق» یازدی. خواجه افندی: «آفرین، چالیشقان اوغلم!» دیدی.|«Ali, tahtaya kalk! Bir mastar yaz.» Ali tebeşiri aldı ve «okumak» yazdı. Hoca Efendi: «Aferin, çalışkan oğlum!» dedi.
صوكره بر سؤال صوردی: «ـمه اكی نه بیلدیریر؟» حسن ایشیتمدی، چونكه قونوشیوردی. خواجه افندی: «قونوشمیڭ، تنبل اولمیڭ!» دیدی.|Sonra bir sual sordu: «-me eki ne bildirir?» Hasan işitmedi, çünkü konuşuyordu. Hoca Efendi: «Konuşmayın, tembel olmayın!» dedi.
علی جوابی بیلیوردی: «اولومسزلق بیلدیریر: آلمه، ویرمه!» خواجه افندی ممنون اولدی.|Ali cevabı biliyordu: «Olumsuzluk bildirir: alma, verme!» Hoca Efendi memnun oldu.
تنفسده شاكردلر باغچه‌ده اوینادیلر. علی ایله حسن آغاجلری صایدیلر: «بر، ایكی، اوچ…» صوكره زیل چالدی و هپسی صنفه قوشدی.|Teneffüste şakirdler bahçede oynadılar. Ali ile Hasan ağaçları saydılar: «Bir, iki, üç…» Sonra zil çaldı ve hepsi sınıfa koştu."""),
sorular=Q("""
علی نیچون اركن قالقدی؟|Ali niçin erken kalktı?|كچ قالمق ایستمیوردی|آچ ایدی|اویویه‌مادی
خواجه افندی تخته‌یه نه یازدی؟|Hoca Efendi tahtaya ne yazdı?|یڭی بر قاعده|بر مكتوب|بر شعر
علی تخته‌یه هانكی مصدری یازدی؟|Ali tahtaya hangi mastarı yazdı?|«اوقومق»|«یازمق»|«كچمك»
حسن نیچون سؤالی ایشیتمدی؟|Hasan niçin suali işitmedi?|قونوشیوردی|اویویوردی|صنفده دكلدی
«ـمه» اكی نه بیلدیریر؟|«-me» eki ne bildirir?|اولومسزلق|مسلك|چوقلق
تنفسده علی ایله حسن نه یاپدیلر؟|Teneffüste Ali ile Hasan ne yaptılar?|آغاجلری صایدیلر|كتاب اوقودیلر|ایوه كیتدیلر
زیل چالنجه نه اولدی؟|Zil çalınca ne oldu?|هپسی صنفه قوشدی|هپسی ایوه كیتدی|هیچ كیمسه كلمدی"""),
ozet=dict(tr="Yaz tatilinden sonra Ali mektebe döndü; Hoca Efendi mastar ve olumsuzluk kaidesini anlattı, Ali tahtaya «okumak» yazdı.",parca="علی تخته‌یه قالقدی و «اوقومق» یازدی.".split(),sahte=["صیره‌یه","اوقودی"])))
yaz(U)
