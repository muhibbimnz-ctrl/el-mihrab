# Ünite 8 — Kef Çeşitleri. Kaide kaynağı: Keleş, «Osmanlı Türkçesinde Kâf Harfi: Tasnif ve Seslendirme Meselesi»,
# Cumhuriyet İlahiyat Dergisi (dergipark.org.tr/tr/pub/cuid/article/865033): kâf-ı Arabî (k: كاتب، كتاب، اكمك),
# kâf-ı Fârisî (g: كل، كرچك، كوندوز), kâf-ı nûnî/sağır kef (n: سنڭ، صوڭ، دڭز، آڭلامق، كوڭل، قلمڭ، بیلدڭ; kelime başında gelmez),
# kâf-ı yâyî (y: بك، دكل، ایكنه، اكر), kâf-ı vâvî (v: اوكمك، كوكرجین، كوكده، كوكنمك); kaynaklarda 3, 4 ya da 5 çeşit sayılır.
# دكیرمن: Ankara Üniv. açık ders 88544. Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-08",
giris=dict(baslik="Bayezid'de Bir Cuma",cumleler=C("""
كمال بك اسكی بر كاتبدر.|Kemal Bey eski bir kâtiptir.
جامعك آولوسنده كوكرجینلر وار.|Caminin avlusunda güvercinler var.
علی دڭزی و كمیلری سویور.|Ali denizi ve gemileri seviyor.
بو كلمه‌یی آڭلادڭ می؟|Bu kelimeyi anladın mı?
باغچه‌ده كللر آچدی.|Bahçede güller açtı.""")),
gramer=dict(baslik="Kef Harfinin Beş Okunuşu",
aciklama="<p><b>Kef</b> (<span class='fa'>ك</span>) Osmanlı yazısının en çok iş gören harfidir. Kaynaklar onu üç, dört ya da beş çeşide ayırır; biz okumayı kolaylaştırmak için beş çeşidi görüyoruz.</p><p><b>1. Kâf-ı Arabî — «k»:</b> İnce kelimelerde ve Arapça, Farsça kelimelerde «k» okunur: <span class='fa'>كتاب</span> «kitap», <span class='fa'>كاتب</span> «kâtip», <span class='fa'>اكمك</span> «ekmek».</p><p><b>2. Kâf-ı Fârisî (gef) — «g», «ğ»:</b> İnce kelimelerde «g» ya da «ğ» okunur: <span class='fa'>كوزل</span> «güzel», <span class='fa'>كل</span> «gül», <span class='fa'>كرچك</span> «gerçek». Bazı baskılarda üstüne ikinci bir çizgi konur (<span class='fa'>گ</span>); bu derslerde çizgisiz yazıyoruz.</p><p><b>3. Kâf-ı nûnî (sağır kef) — «n»:</b> Genizden söylenen eski «ñ» sesidir; yalnız Türkçe kelimelerde bulunur, <b>kelime başında hiç gelmez</b>: <span class='fa'>دڭز</span> «deniz», <span class='fa'>صوڭ</span> «son», <span class='fa'>آڭلامق</span> «anlamak». İkinci kişi eklerinde ve ilgi ekinde de yazılır: <span class='fa'>سنڭ</span> «senin», <span class='fa'>قلمڭ</span> «kalemin», <span class='fa'>بیلدڭ</span> «bildin». Baskılarda üç noktalı (<span class='fa'>ڭ</span>) ya da düz <span class='fa'>ك</span> görünür.</p><p><b>4. Kâf-ı yâyî — «y»:</b> Bazı Türkçe kelimelerde «y» (ya da «ğ») okunur: <span class='fa'>بك</span> «bey», <span class='fa'>ایكنه</span> «iğne», <span class='fa'>اكر</span> «eğer».</p><p><b>5. Kâf-ı vâvî — «v»:</b> Bazı Türkçe kelimelerde «v» okunur: <span class='fa'>كوكرجین</span> «güvercin», <span class='fa'>كوكده</span> «gövde», <span class='fa'>اوكمك</span> «övmek», <span class='fa'>كوكنمك</span> «güvenmek».</p><p><b>Neden bu kadar çok?</b> «ğ», «y» ve «v» okunuşları eski Türkçedeki «g» sesinin zamanla yumuşamasından doğmuştur; yazı eski sesi korumuştur. Bu yüzden kef'i doğru okumak için <b>kelimeyi tanımak</b> gerekir.</p>",
tablolar=[dict(baslik="Kef'in beş çeşidi",satirlar=[["Adı","Okunuşu","Örnek","Okunuşu"],["kâf-ı Arabî","k","كاتب","kâtip"],["kâf-ı Fârisî","g, ğ","كرچك","gerçek"],["kâf-ı nûnî (sağır kef)","n","دڭز","deniz"],["kâf-ı yâyî","y","بك","bey"],["kâf-ı vâvî","v","كوكرجین","güvercin"]]),
 dict(baslik="Sağır kef nerede yazılır?",satirlar=[["Yeri","Örnek","Okunuşu"],["kelime içinde","آڭلامق","anlamak"],["kelime sonunda","صوڭ","son"],["ilgi eki","قلمڭ","kalemin"],["2. kişi iyelik","كتابڭ","kitabın"],["2. kişi fiil eki","بیلدڭ","bildin"],["zamir","سنڭ","senin"]])],
kartBaslik="Kef'in okunuşları (dokun, dinle)",
kartlar=[["ك","kâf-ı Arabî: k","kitap"],["ك","kâf-ı Fârisî: g, ğ","güzel"],["ڭ","sağır kef: n","deniz"],["ك","kâf-ı yâyî: y","bey"],["ك","kâf-ı vâvî: v","güvercin"]],
notlar=["<b>Bir kelimede iki kef:</b> <span class='fa'>كوكرجین</span> kelimesinde ilk kef «g», ikincisi «v» okunur: «güvercin».","<b>Kalın kelimede kef olmaz:</b> Türkçe kalın kelimede k için <span class='fa'>ق</span>, ğ için <span class='fa'>غ</span> yazıldığını 7. ünitede öğrendin. Kef görüyorsan kelime ya incedir ya da Arapça, Farsça kökenlidir: <span class='fa'>كتاب</span>.","<b>Sözlük dostun:</b> Aynı yazılış iki türlü okunabilir: <span class='fa'>كول</span> «göl» ya da «kül». Cümlenin anlamı hangisi olduğunu söyler."],
ornekler=C("""
كتاب|kitap|
كوزل|güzel|
دڭز|deniz|
سنڭ|senin|
بك|bey|
ایكنه|iğne|
كوكرجین|güvercin|
اوكمك|övmek|
علی دڭزی و كمیلری سویور.|Ali denizi ve gemileri seviyor.
جامعك آولوسنده كوكرجینلر وار.|Caminin avlusunda güvercinler var.""")),
bosluk=bosluk("""
كمال ___ اسكی بر كاتبدر.|بك|بغ|باك|Kemal Bey eski bir kâtiptir.
جامعك آولوسنده ___ وار.|كوكرجینلر|قوكرجینلر|كوغرجینلر|Caminin avlusunda güvercinler var.
علی ___ و كمیلری سویور.|دڭزی|دیڭزی|دنیزی|Ali denizi ve gemileri seviyor.
بو كلمه‌یی ___ می؟|آڭلادڭ|آغلادڭ|اوكلادڭ|Bu kelimeyi anladın mı?
باغچه‌ده ___ آچدی.|كللر|قوللر|غوللر|Bahçede güller açtı.
كمال بك كوكرجینلری ___.|اوكدی|اووكدی|اوقدی|Kemal Bey güvercinleri övdü.
صانكه ___ ایله ایشلنمش!|ایكنه|ایغنه|اینه|Sanki iğne ile işlenmiş!
بونلر بو جامعك ___ دوستلریدر.|كوڭل|قوڭل|كونول|Bunlar bu caminin gönül dostlarıdır."""),
secim=secim("""
بك|باي|Kâf-ı yâyî: «bey» kelimesindeki y, kef ile yazılır.|«Bey» hangisi?
ایكنه|اینه|Kâf-ı yâyî: «iğne» kelimesindeki ğ, kef ile yazılır.|«İğne» hangisi?
كوكرجین|قوكرجین|İnce kelimede g için kef yazılır; ikinci kef «v» okunur.|«Güvercin» hangisi?
اوكمك|اوقمق|Kâf-ı vâvî: «övmek» اوكمك yazılır; اوقمق ince kelimeye uymaz.|«Övmek» hangisi?
دڭز|دنز|Kâf-ı nûnî: genizden n, sağır kef ile yazılır.|«Deniz» hangisi?
آڭلامق|آغلامق|«Anlamak» sağır kef ile yazılır; آغلامق «ağlamak» okunur.|«Anlamak» hangisi?
كل|قول|Kâf-ı Fârisî: «gül» kelimesindeki g, kef ile yazılır; قول «kul» okunur.|«Gül» hangisi?
كاتب|قاتب|Kâf-ı Arabî: Arapça «kâtip» kef ile yazılır, ünlüsüne bakılmaz.|«Kâtip» hangisi?"""),
diyaloglar=[dict(baslik="Avluda",durum="Ali ile babası Bayezid Camii'nin avlusunda güvercinlere yem veriyorlar. Eski kâtip Kemal Bey yanlarına geliyor.",kisiler={"Ali":1,"Ahmed Efendi":3,"Kemal Bey":5},satirlar=D("""
Ali|بابا، باق! نه قدر چوق كوكرجین وار!|Baba, bak! Ne kadar çok güvercin var!
Ahmed Efendi|اوت اوغلم، بونلر جامعك كوكرجینلری.|Evet oğlum, bunlar caminin güvercinleri.
Kemal Bey|سلام علیكم احمد افندی!|Selâmün aleyküm Ahmed Efendi!
Ahmed Efendi|علیكم سلام كمال بك! بو اوغلم علی.|Aleyküm selâm Kemal Bey! Bu oğlum Ali.
Kemal Bey|ماشاءالله! علی، بو كاغدی اوقویه‌بیلیر میسڭ؟|Maşallah! Ali, bu kâğıdı okuyabilir misin?
Ali|«دڭز، كمی، كل.» طوغرو می؟|«Deniz, gemi, gül.» Doğru mu?
Kemal Bey|آفرین! كاف حرفنی ایو آڭلامشسڭ.|Aferin! Kef harfini iyi anlamışsın.
Ali|كاف هپ «k» اوقونماز می؟|Kef hep «k» okunmaz mı?
Kemal Bey|خیر. «بك»ده «y»، «كوكرجین»ده «v» اوقونور.|Hayır. «Bey»de «y», «güvercin»de «v» okunur.
Ali|یا «دڭز»؟|Ya «deniz»?
Kemal Bey|اوراده «n» اوقونور، اوڭا صاغر كاف دینیر.|Orada «n» okunur, ona sağır kef denir.
Ahmed Efendi|كوردڭ می علی؟ هر كلمه‌یی بیلمك لازم.|Gördün mü Ali? Her kelimeyi bilmek lâzım."""))],
esle=esle("""
نه قدر چوق كوكرجین وار!|اوت، جامعك كوكرجینلری.
سلام علیكم!|علیكم سلام!
بو كاغدی اوقویه‌بیلیر میسڭ؟|«دڭز، كمی، كل.»
«بك»ده كاف نه اوقونور؟|«y» اوقونور.
«دڭز»ده‌كی كافه نه دینیر؟|صاغر كاف.
كوكرجینلر كیجه نره‌ده یاتارلر؟|قبه‌لرده."""),
okuma=dict(baslik="كاف حرفی",baslikTr="Kef Harfi",paragraflar=P("""
كاف حرفی عثمانلیجه‌ده بش تورلو اوقونور. عربجه و تركجه كلمه‌لرده «k» اوقونور: كتاب، اكمك. بوڭا كاف عربی دینیر.|Kef harfi Osmanlıcada beş türlü okunur. Arapça ve Türkçe kelimelerde «k» okunur: kitap, ekmek. Buna kâf-ı Arabî denir.
«g» اوقونانه كاف فارسی دینیر: كوزل، كل. «n» اوقونانه صاغر كاف دینیر: دڭز، سنڭ.|«G» okunana kâf-ı Fârisî denir: güzel, gül. «N» okunana sağır kef denir: deniz, senin.
بعضی تركجه كلمه‌لرده كاف «y» اوقونور: بك، ایكنه. بعضیلرنده ده «v» اوقونور: كوكرجین، اوكمك. اكر كلمه‌یی بیلیرسه‌ك، كرچك اوقونوشی بولورز.|Bazı Türkçe kelimelerde kef «y» okunur: bey, iğne. Bazılarında da «v» okunur: güvercin, övmek. Eğer kelimeyi bilirsek, gerçek okunuşu buluruz."""),
sorular=Q("""
كاف حرفی قاچ تورلو اوقونور؟|Kef harfi kaç türlü okunur?|بش|ایكی|اوچ
«كتاب»ده‌كی كافه نه دینیر؟|«Kitap»taki kefe ne denir?|كاف عربی|صاغر كاف|كاف فارسی
«دڭز»ده كاف نه اوقونور؟|«Deniz»de kef ne okunur?|«n»|«g»|«v»
«بك»ده كاف نه اوقونور؟|«Bey»de kef ne okunur?|«y»|«k»|«n»
«كوكرجین»ده ایكنجی كاف نه اوقونور؟|«Güvercin»de ikinci kef ne okunur?|«v»|«y»|«k»""")),
kur=kur("""
Kemal Bey eski bir kâtiptir.|كمال بك اسكی بر كاتبدر.|یڭی قیز
Caminin avlusunda güvercinler var.|جامعك آولوسنده كوكرجینلر وار.|طاوقلر یوق
Ali denizi ve gemileri seviyor.|علی دڭزی و كمیلری سویور.|كولی صاتیور
Bahçede güller açtı.|باغچه‌ده كللر آچدی.|آغاجلر"""),
kelimeler=kelime("""
بك|bey|bey; erkek adına eklenen saygı sözü|isim|Türkçe|ارككلره سویلنن حرمت سوزی|erkeklere söylenen hürmet sözü|كمال بك اسكی بر كاتبدر.|Kemal Bey eski bir kâtiptir.||بك
ایكنه|iğne|iğne|isim|Türkçe|دیكیش دیكیلن اینجه دمیر|dikiş dikilen ince demir|صانكه ایكنه ایله ایشلنمش!|Sanki iğne ile işlenmiş!||ایكنه
اكر|eğer|eğer|bağlaç|Farsça|شرط بیلدیرن سوز|şart bildiren söz|اكر بڭا كوكنیرسه‌ڭ، كاتب اولورم.|Eğer bana güvenirsen, kâtip olurum.||اكر
كوكرجین|güvercin|güvercin|isim|Türkçe|جامع آولولرنده یاشایان قوش|cami avlularında yaşayan kuş|جامعده یوزلرجه كوكرجین واردی.|Camide yüzlerce güvercin vardı.||كوكرجین كوكرجینلر كوكرجینلره كوكرجینی كوكرجینلری
كوكده|gövde|gövde|isim|Türkçe|بدنك باش و آیاقلر دیشنده‌كی قسمی|bedenin baş ve ayaklar dışındaki kısmı|بونك كوكده‌سی بیاض.|Bunun gövdesi beyaz.||كوكده كوكده‌سی
اوكمك|övmek|övmek|fiil|Türkçe|بر كیمسه‌نك ایولكنی سویله‌مك|bir kimsenin iyiliğini söylemek|كمال بك كوكرجینلری اوكدی.|Kemal Bey güvercinleri övdü.||اوكمك اوكدی
كوكنمك|güvenmek|güvenmek|fiil|Türkçe|بر كیمسه‌یه اینانمق|bir kimseye inanmak|بابا، بڭا كوكن!|Baba, bana güven!||كوكنمك كوكنیرسه‌ڭ
دڭز|deniz|deniz|isim|Türkçe|چوق بویوك و طوزلی صو|çok büyük ve tuzlu su|علی دڭزی سویور.|Ali denizi seviyor.||دڭز دڭزی دڭزه
صوڭ|son|son|isim|Türkçe|بر شیئك بیتدیكی یر|bir şeyin bittiği yer|كوندوزك صوڭ ساعتلرنده دڭز كنارینه ایندیلر.|Gündüzün son saatlerinde deniz kenarına indiler.||صوڭ
آڭلامق|anlamak|anlamak|fiil|Türkçe|بر سوزك معناسنی بیلمك|bir sözün mânâsını bilmek|بو كلمه‌یی آڭلادڭ می؟|Bu kelimeyi anladın mı?||آڭلامق آڭلامشسڭ آڭلادڭ
كوڭل|gönül|gönül|isim|Türkçe|انسانك ایچی، قلبی|insanın içi, kalbi|بونلر جامعك كوڭل دوستلریدر.|Bunlar caminin gönül dostlarıdır.||كوڭل
دكیرمن|değirmen|değirmen|isim|Türkçe|بوغدایی اون یاپان یر|buğdayı un yapan yer|یلكنلری دكیرمنه بڭزه‌یوردی.|Yelkenleri değirmene benziyordu.||دكیرمن دكیرمنه
كمی|gemi|gemi|isim|Türkçe|دڭزده یوزن بویوك قایق|denizde yüzen büyük kayık|بر كمی كچیوردی.|Bir gemi geçiyordu.||كمی كمیلری
كوندوز|gündüz|gündüz|isim|Türkçe|كونشك كوروندیكی وقت|güneşin göründüğü vakit|كوندوز بوراده‌لر.|Gündüz buradalar.||كوندوز كوندوزك
كرچك|gerçek|gerçek|sıfat|Türkçe|یالان اولمایان|yalan olmayan|كرچك اوقونوشی بولورز.|Gerçek okunuşu buluruz.||كرچك
كل|gül|gül|isim|Farsça|كوزل قوقولی بر چیچك|güzel kokulu bir çiçek|باغچه‌ده كللر آچدی.|Bahçede güller açtı.||كل كللر
كاتب|kâtip|kâtip, yazıcı|isim|Arapça|یازی یازان كیمسه|yazı yazan kimse|بو بك اسكی بر كاتب ایدی.|Bu bey eski bir kâtip idi.||كاتب كاتبدر
كلمه|kelime|kelime|isim|Arapça|معناسی اولان سوز|mânâsı olan söz|بو كلمه‌لری اوقو.|Bu kelimeleri oku.||كلمه كلمه‌یی كلمه‌لری
بڭزه‌مك|benzemek|benzemek|fiil|Türkçe|بر شیئه یاقین كورونمك|bir şeye yakın görünmek|یلكنلری دكیرمنه بڭزه‌یوردی.|Yelkenleri değirmene benziyordu.||بڭزه‌مك بڭزه‌یوردی
كوسترمك|göstermek|göstermek|fiil|Türkçe|بر شیئی كورولمسی ایچون اوكه قویمق|bir şeyi görülmesi için öne koymak|كمال بك بر كاغد كوستردی.|Kemal Bey bir kâğıt gösterdi.||كوسترمك كوستردی"""),
hikaye=dict(baslik="بایزیدده كوكرجینلر",baslikTr="Bayezid'de Güvercinler",paragraflar=P("""
جمعه كونی احمد افندی ایله علی بایزید جامعنه كیتدیلر. جامعك آولوسنده یوزلرجه كوكرجین واردی.|Cuma günü Ahmed Efendi ile Ali Bayezid Camiine gittiler. Caminin avlusunda yüzlerce güvercin vardı.
علی كوكرجینلره بوغدای آتدی. كوكرجینلر علینك اطرافنه طوپلاندی. بری علینك اوموزینه قوندی.|Ali güvercinlere buğday attı. Güvercinler Ali'nin etrafına toplandı. Biri Ali'nin omzuna kondu.
او آره‌ده یاشلی بر بك یانلرینه كلدی. «كمال بك، سلام!» دیدی احمد افندی. بو بك اسكی بر كاتب ایدی.|O arada yaşlı bir bey yanlarına geldi. «Kemal Bey, selâm!» dedi Ahmed Efendi. Bu bey eski bir kâtip idi.
كمال بك علی‌یه بر كاغد كوستردی: «اوقو باقالم!» كاغدده «دڭز، كمی، كل» یازیلی ایدی. علی هپسنی طوغرو اوقودی.|Kemal Bey Ali'ye bir kâğıt gösterdi: «Oku bakalım!» Kâğıtta «deniz, gemi, gül» yazılı idi. Ali hepsini doğru okudu.
«آفرین! سن بو حرفی ایو آڭلامشسڭ.» دیدی كمال بك. «ك بعضاً k، بعضاً g، بعضاً n، y یا v اوقونور. اكر كلمه‌یی بیلیرسه‌ڭ، كرچك اوقونوشنی بولورسڭ.»|«Aferin! Sen bu harfi iyi anlamışsın.» dedi Kemal Bey. «Kef bazen k, bazen g, bazen n, y ya v okunur. Eğer kelimeyi bilirsen, gerçek okunuşunu bulursun.»
كمال بك بر كوكرجینی كوستردی: «باق، بونك كوكده‌سی بیاض، باشی ایسه قره. صانكه ایكنه ایله ایشلنمش!» صوكره كوكرجینلری اوكدی: «بونلر بو جامعك كوڭل دوستلریدر.»|Kemal Bey bir güvercini gösterdi: «Bak, bunun gövdesi beyaz, başı ise kara. Sanki iğne ile işlenmiş!» Sonra güvercinleri övdü: «Bunlar bu caminin gönül dostlarıdır.»
كوندوزك صوڭ ساعتلرنده دڭز كنارینه ایندیلر. بر كمی كچیوردی، یلكنلری دكیرمنه بڭزه‌یوردی. علی: «بابا، اكر بڭا كوكنیرسه‌ڭ، بن ده كاتب اولورم!» دیدی.|Gündüzün son saatlerinde deniz kenarına indiler. Bir gemi geçiyordu, yelkenleri değirmene benziyordu. Ali: «Baba, eğer bana güvenirsen, ben de kâtip olurum!» dedi."""),
sorular=Q("""
احمد افندی ایله علی نره‌یه كیتدیلر؟|Ahmed Efendi ile Ali nereye gittiler?|بایزید جامعنه|مكتبه|كویه
علی كوكرجینلره نه آتدی؟|Ali güvercinlere ne attı?|بوغدای|اكمك|طاش
كمال بك كیمدر؟|Kemal Bey kimdir?|اسكی بر كاتب|بر چوبان|بر صاتیجی
كاغدده هانكی كلمه‌لر یازیلی ایدی؟|Kâğıtta hangi kelimeler yazılı idi?|دڭز، كمی، كل|طاغ، طاش، صو|آت، آی، قار
كمال بك كاف ایچون نه دیدی؟|Kemal Bey kef için ne dedi?|بش تورلو اوقونور|هپ «k» اوقونور|هیچ اوقونماز
كوكرجینك كوكده‌سی نه رنكده ایدی؟|Güvercinin gövdesi ne renkte idi?|بیاض|قره|صاری
علی صوڭنده نه دیدی؟|Ali sonunda ne dedi?|بن ده كاتب اولورم|بن ده كمیجی اولورم|اوه كیده‌لم"""),
ozet=dict(tr="Ali, Bayezid Camii'nde güvercinlere buğday attı; eski kâtip Kemal Bey ona kef harfinin okunuşlarını öğretti.",parca="علی بایزید جامعنده كوكرجینلره بوغدای آتدی.".split(),sahte=["دڭزده","صاتدی"])))
yaz(U)
