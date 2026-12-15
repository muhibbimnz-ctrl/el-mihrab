# Ünite 42 (Bölüm V, 4) — Gazete Dili.
# Kaynaklar: TDV İslâm Ansiklopedisi «Tasvîr-i Efkâr»: Takvîm-i Vekâyi' (1 Kasım 1831), Cerîde-i Havâdis (31 Temmuz 1840),
#  Tercümân-ı Ahvâl (22 Ekim 1860) ve Tasvîr-i Efkâr (1862, Şinâsi) sırasıyla ilk dört Türkçe gazete; TDV ilişkili maddeler:
#  Takvîm-i Vekâyi' ilk resmî gazete, Cerîde-i Havâdis ilk özel gazete. SALT Araştırma ve istanbultarihi.ist: Tercümân-ı Ahvâl,
#  Âgâh Efendi ile Şinâsi'nin 1860'ta çıkardığı, Türklerin özel girişimiyle ilk gazete; Cerîde-i Havâdis'i İngiliz William Churchill çıkardı.
#  Gazete dilinin özellikleri (Arapça-Farsça terkip, edilgen fiil -nmıştır, «havâdis-i dâhiliye / hâriciye» başlıkları) önceki ünitelerin
#  kurallarıyla anlatıldı. Haber metinleri bu derste yazılmış örneklerdir; gerçek bir gazeteden alınmadı.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-42",
giris=dict(baslik="Eski Gazeteler",cumleler=C("""
ایلك تركجه رسمی غزته تقویم وقایعدر؛ ١٨٣١ ده چیقدی.|İlk Türkçe resmî gazete Takvîm-i Vekâyi'dir; 1831 de çıktı.|İlk Türkçe resmî gazete Takvîm-i Vekâyi'dir; 1831'de çıktı.
جریدۀ حوادث ١٨٤٠ ده، ترجمان احوال ١٨٦٠ ده نشر اولوندی.|Cerîde-i Havâdis 1840 da, Tercümân-ı Ahvâl 1860 da neşr olundu.|Cerîde-i Havâdis 1840'ta, Tercümân-ı Ahvâl 1860'ta yayımlandı.
غزته دیلنده عربی و فارسی تركیبلر چوقدر.|Gazete dilinde Arabî ve Fârisî terkîbler çoktur.|Gazete dilinde Arapça ve Farsça tamlamalar çoktur.
خبرلر چوغی زمان «اولونمشدر» ایله بیتر.|Haberler çoğu zaman «olunmuştur» ile biter.
خبرلر حوادث داخلیه و حوادث خارجیه دیه آیریلیر.|Haberler havâdis-i dâhiliye ve havâdis-i hâriciye diye ayrılır.|Haberler iç haberler ve dış haberler diye ayrılır.
علی باباسنڭ دكاننده اسكی بر غزته بولدی.|Ali babasının dükkânında eski bir gazete buldu.""")),
gramer=dict(baslik="Gazete Dili",
aciklama="<p><b>İlk gazeteler:</b> <span class='fa'>تقویم وقایع</span> Takvîm-i Vekâyi' (1831) ilk resmî Türkçe gazetedir. <span class='fa'>جریدۀ حوادث</span> Cerîde-i Havâdis (1840) ilk özel gazetedir. <span class='fa'>ترجمان احوال</span> Tercümân-ı Ahvâl (1860) Türklerin kendi girişimiyle çıkardığı ilk gazetedir; Âgâh Efendi ile Şinâsi çıkardı. Şinâsi 1862'de <span class='fa'>تصویر افكار</span> Tasvîr-i Efkâr'ı çıkardı.</p><p><b>Gazete dilinin özellikleri:</b></p><p>1) <b>Terkipler:</b> Başlıklar ve haberler Farsça ve Arapça tamlamalarla doludur: <span class='fa'>حوادث داخلیه</span> havâdis-i dâhiliye (iç haberler), <span class='fa'>حوادث خارجیه</span> havâdis-i hâriciye (dış haberler), <span class='fa'>اعلانات</span> i'lânât (ilanlar).</p><p>2) <b>Edilgen fiil:</b> Haberi kimin verdiği söylenmez: <span class='fa'>افتتاح اولونمشدر</span> iftitâh olunmuştur (açılmıştır), <span class='fa'>نشر ایدیلمشدر</span> neşr edilmiştir.</p><p>3) <b>Uzun cümle:</b> Bir cümle bazen bütün bir haberi taşır; <span class='fa'>ـوب</span> / <span class='fa'>ـه‌رق</span> zarf-fiilleriyle (20. ünite) bağlanır.</p><p>4) <b>Yeni kelimeler:</b> Avrupa dillerinden gelen kelimeler: <span class='fa'>غزته</span> gazete, <span class='fa'>تلغراف</span> telgraf, <span class='fa'>شمندوفر</span> şimendifer (tren).</p>",
tablolar=[dict(baslik="İlk Türkçe gazeteler",satirlar=[["Gazete","Yıl","Not"],["تقویم وقایع","1831","ilk resmî gazete"],["جریدۀ حوادث","1840","ilk özel gazete"],["ترجمان احوال","1860","Âgâh Efendi ve Şinâsi"],["تصویر افكار","1862","Şinâsi"]]),
 dict(baslik="Gazete başlıkları",satirlar=[["Başlık","Okunuş","Anlam"],["حوادث داخلیه","havâdis-i dâhiliye","iç haberler"],["حوادث خارجیه","havâdis-i hâriciye","dış haberler"],["اعلانات","i'lânât","ilanlar"],["مقاله","makâle","yazı, makale"]])],
kartBaslik="Yeni bilgiler (dokun, dinle)",
kartlar=[["غزته","gazete","gazete"],["جریده","gazete","cerîde"],["حوادث","olaylar","havâdis"],["اعلان","ilan","i'lân"],["افتتاح","açılış","iftitâh"],["اولونمشدر","edilgen","olunmuştur"]],
notlar=["<b>Okuma yolu:</b> Gazete cümlesi uzunsa önce sondaki fiili bul (<span class='fa'>اولونمشدر</span>), sonra baştaki özneyi; aradaki terkipleri sonra çöz.","<b>Avrupa kelimeleri</b> Osmanlıcada sesine göre yazılır: <span class='fa'>غزته</span> (İtalyanca gazzetta), <span class='fa'>تلغراف</span>, <span class='fa'>شمندوفر</span> (Fransızca chemin de fer)."],
ornekler=C("""
غزته|gazete|
جریده|cerîde|
مقاله|makâle|
اعلان|i'lân|
حوادث|havâdis|
داخلیه|dâhiliye|
خارجیه|hâriciye|
تلغراف|telgraf|
شمندوفر|şimendifer|
افتتاح|iftitâh|""")),
bosluk=bosluk("""
ایلك رسمی غزته ___ در.|تقویم وقایع|ترجمان احوال|تصویر افكار|İlk resmî gazete Takvîm-i Vekâyi'dir.
ترجمان احوالی آكاه افندی ایله ___ چیقاردی.|شناسی|چرچیل|كمال بك|Tercümân-ı Ahvâli Âgâh Efendi ile Şinâsi çıkardı.
ایچ خبرلره حوادث ___ دینیر.|داخلیه|خارجیه|رسمیه|İç haberlere havâdis-i dâhiliye denir.
دیش خبرلره حوادث ___ دینیر.|خارجیه|داخلیه|علمیه|Dış haberlere havâdis-i hâriciye denir.
یڭی مكتب ___ اولونمشدر.|افتتاح|اعلان|نشر|Yeni mektep iftitâh olunmuştur.
بو كتاب كچن هفته ___ ایدیلمشدر.|نشر|افتتاح|ترقی|Bu kitap geçen hafta neşr edilmiştir.
خبر ___ ایله كلدی.|تلغراف|شمندوفر|مقاله|Haber telgraf ile geldi.
غزته‌یی هر هفته آلان ___ در.|مشترك|محرر|اهالی|Gazeteyi her hafta alan müşterektir."""),
secim=secim("""
غزته|قزته|Gazete: غ ile.|«Gazete» hangisi?
جریده|جریدی|Cerîde: he ile biter.|«Cerîde» hangisi?
حكومت|حكومه|Hükûmet: te ile.|«Hükûmet» hangisi?
اهالی|اهلی|Ahâlî: halk.|«Ahâlî» hangisi?
معارف|معاریف|Maârif: eğitim işleri.|«Maârif» hangisi?
ترقی|ترقیه|Terakkî: ilerleme.|«Terakkî» hangisi?
مدنیت|مدینت|Medeniyet: uygarlık.|«Medeniyet» hangisi?
اخبار|خبرات|Ahbâr: haberler (kırık çokluk).|«Ahbâr» hangisi?"""),
diyaloglar=[dict(baslik="Eski Bir Gazete",durum="Ali sahafta eski bir gazete buluyor; Ahmed Efendi okumasına yardım ediyor.",kisiler={"Ali":1,"Ahmed Efendi":4},satirlar=D("""
Ali|بابا، صاندیقده اسكی بر غزته بولدم!|Baba, sandıkta eski bir gazete buldum!
Ahmed Efendi|باق، ایلك صحیفه‌ده حوادث داخلیه وار.|Bak, ilk sahîfede havâdis-i dâhiliye var.|Bak, ilk sayfada iç haberler var.
Ali|داخلیه ایچ دیمك می؟|Dâhiliye iç demek mi?
Ahmed Efendi|اوت. حوادث خارجیه ده دیش خبرلردر.|Evet. Havâdis-i hâriciye de dış haberlerdir.
Ali|ایلك خبر: «یڭی بر مكتب افتتاح اولونمشدر.»|İlk haber: «Yeni bir mektep iftitâh olunmuştur.»
Ahmed Efendi|كیم آچدی، سویلنمیور؛ غزته دیلی بویله‌در.|Kim açtı, söylenmiyor; gazete dili böyledir.
Ali|بو خبر: «شمندوفر یولی ترقی ایتمكده‌در.»|Bu haber: «Şimendifer yolu terakkî etmektedir.»|Bu haber: «Demiryolu ilerlemektedir.»
Ahmed Efendi|شمندوفر فرانسزجه‌دن كلمه‌در؛ ترن دیمكدر.|Şimendifer Fransızcadan gelmedir; tren demektir.
Ali|صوڭ صحیفه‌ده اعلانات وار: «بر كتاب نشر ایدیلمشدر.»|Son sahîfede i'lânât var: «Bir kitap neşr edilmiştir.»|Son sayfada ilanlar var: «Bir kitap yayımlanmıştır.»
Ahmed Efendi|بلكه بزم دكانده‌در!|Belki bizim dükkândadır!
Ali|بو غزته‌نڭ مشتركی كیم ایدی؟|Bu gazetenin müştereki kim idi?|Bu gazetenin abonesi kimdi?
Ahmed Efendi|مرحوم دده‌ڭ. هر هفته آلیردی.|Merhûm deden. Her hafta alırdı.|Rahmetli deden. Her hafta alırdı."""))],
esle=esle("""
حوادث داخلیه|ایچ خبرلر
حوادث خارجیه|دیش خبرلر
اعلان|ایلان
افتتاح|آچیلیش
شمندوفر|ترن
مشترك|غزته‌یی هر وقت آلان"""),
okuma=dict(baslik="غزته دیلی",baslikTr="Gazete Dili",paragraflar=P("""
ایلك تركجه رسمی غزته ١٨٣١ ده چیقان تقویم وقایعدر. ١٨٤٠ ده جریدۀ حوادث، ١٨٦٠ ده ترجمان احوال نشر اولوندی. ترجمان احوالی آكاه افندی ایله شناسی چیقاردی.|İlk Türkçe resmî gazete 1831 de çıkan Takvîm-i Vekâyi'dir. 1840 da Cerîde-i Havâdis, 1860 da Tercümân-ı Ahvâl neşr olundu. Tercümân-ı Ahvâli Âgâh Efendi ile Şinâsi çıkardı.|İlk Türkçe resmî gazete 1831'de çıkan Takvîm-i Vekâyi'dir. 1840'ta Cerîde-i Havâdis, 1860'ta Tercümân-ı Ahvâl yayımlandı. Tercümân-ı Ahvâl'i Âgâh Efendi ile Şinâsi çıkardı.
غزته دیلنده عربی و فارسی تركیبلر چوقدر: حوادث داخلیه، حوادث خارجیه، اعلانات. خبری كیمڭ ویردیكی سویلنمز؛ فعل «اولونمشدر» ایله بیتر.|Gazete dilinde Arabî ve Fârisî terkîbler çoktur: havâdis-i dâhiliye, havâdis-i hâriciye, i'lânât. Haberi kimin verdiği söylenmez; fiil «olunmuştur» ile biter.|Gazete dilinde Arapça ve Farsça tamlamalar çoktur: havâdis-i dâhiliye, havâdis-i hâriciye, i'lânât. Haberi kimin verdiği söylenmez; fiil «olunmuştur» ile biter.
غزته‌لرده آوروپا دیللرندن كلن كلمه‌لر ده واردر: غزته، تلغراف، شمندوفر. بونلر سسلرینه كوره یازیلیر.|Gazetelerde Avrupa dillerinden gelen kelimeler de vardır: gazete, telgraf, şimendifer. Bunlar seslerine göre yazılır."""),
sorular=Q("""
ایلك رسمی غزته هانكیسیدر؟|İlk resmî gazete hangisidir?|تقویم وقایع|جریدۀ حوادث|ترجمان احوال
ترجمان احوال قاچده چیقدی؟|Tercümân-ı Ahvâl kaçta çıktı?|١٨٦٠|١٨٣١|١٨٤٠
حوادث خارجیه نه‌در؟|Havâdis-i hâriciye nedir?|دیش خبرلر|ایچ خبرلر|ایلانلر
غزته خبرلری چوغی زمان نه ایله بیتر؟|Gazete haberleri çoğu zaman ne ile biter?|اولونمشدر|ایدرم|ایسته‌یورم
شمندوفر هانكی دیلدن كلمه‌در؟|Şimendifer hangi dilden gelmedir?|فرانسزجه|عربی|فارسی""")),
kur=kur("""
Yeni bir mektep iftitâh olunmuştur.|یڭی بر مكتب افتتاح اولونمشدر.|نشر ایدیلمشدر
Haber telgraf ile geldi.|خبر تلغراف ایله كلدی.|شمندوفر غزته
Bu bir havâdis-i dâhiliyedir.|بو بر حوادث داخلیه‌در.|خارجیه اعلان
Gazete her hafta neşr olunur.|غزته هر هفته نشر اولونور.|كون جریده"""),
kelimeler=kelime("""
غزته|gazete|gazete|isim|İtalyanca|خبر ویرن ورقه|haber veren varaka|اسكی بر غزته.|Eski bir gazete.||غزته غزته‌لرده غزته‌نڭ
جریده|cerîde|gazete|isim|Arapça|غزته|gazete|جریدۀ حوادث.|Cerîde-i Havâdis.||جریده جریدۀ جریده‌در
مقاله|makâle|makale|isim|Arapça|غزته‌ده بر یازی|gazetede bir yazı|اوزون بر مقاله.|Uzun bir makâle.|Uzun bir makale.|مقاله
اعلان|i'lân|ilan|isim|Arapça|بیلدیری|bildiri|صوڭ صحیفه‌ده اعلانات.|Son sahîfede i'lânât.|Son sayfada ilanlar.|اعلان اعلانات
نشر|neşr|yayma, yayım|isim|Arapça|یایمه|yayma|كتاب نشر ایدیلدی.|Kitap neşr edildi.|Kitap yayımlandı.|نشر
حوادث|havâdis|olaylar, haberler|isim|Arapça|اولان ایشلر|olan işler|حوادث داخلیه.|Havâdis-i dâhiliye.|İç haberler.|حوادث
داخلیه|dâhiliye|iç işleri|sıfat|Arapça|ایچه عائد|içe âid|حوادث داخلیه.|Havâdis-i dâhiliye.|İç haberler.|داخلیه
خارجیه|hâriciye|dış işleri|sıfat|Arapça|دیشه عائد|dışa âid|حوادث خارجیه.|Havâdis-i hâriciye.|Dış haberler.|خارجیه
تلغراف|telgraf|telgraf|isim|Fransızca|اوزاغه خبر كوندرن آلت|uzağa haber gönderen alet|تلغرافله كلدی.|Telgrafla geldi.||تلغراف تلغرافله
شمندوفر|şimendifer|tren, demiryolu|isim|Fransızca|ترن|tren|شمندوفر یولی.|Şimendifer yolu.|Demiryolu.|شمندوفر
حكومت|hükûmet|hükümet|isim|Arapça|دولتی ایداره ایدنلر|devleti idare edenler|حكومت قراری.|Hükûmet kararı.|Hükümet kararı.|حكومت حكومتڭ
تجارت|ticâret|ticaret|isim|Arapça|آلیش ویریش|alış veriş|تجارت خبرلری.|Ticâret haberleri.|Ticaret haberleri.|تجارت
اهالی|ahâlî|halk|isim|Arapça|خلق|halk|شهرڭ اهالیسی.|Şehrin ahâlîsi.|Şehrin halkı.|اهالی اهالیسی
معارف|maârif|eğitim|isim|Arapça|تعلیم ایشلری|ta'lîm işleri|معارف نظارتی.|Maârif nezâreti.|Eğitim bakanlığı.|معارف معارفڭ
افتتاح|iftitâh|açılış|isim|Arapça|آچیلیش|açılış|مكتب افتتاح اولوندی.|Mektep iftitâh olundu.|Okul açıldı.|افتتاح
رسمی|resmî|resmî|sıfat|Arapça|دولته عائد|devlete âid|رسمی بر غزته.|Resmî bir gazete.||رسمی
ترقی|terakkî|ilerleme|isim|Arapça|ایلرولمه|ilerleme|ترقی ایتمكده.|Terakkî etmekte.|İlerlemekte.|ترقی
مدنیت|medeniyet|uygarlık|isim|Arapça|شهرلی حیاتی|şehirli hayatı|مدنیت و ترقی.|Medeniyet ve terakkî.|Uygarlık ve ilerleme.|مدنیت
اخبار|ahbâr|haberler|isim|Arapça|خبرلر|haberler|اخبار صحیفه‌سی.|Ahbâr sahîfesi.|Haberler sayfası.|اخبار
مشترك|müşterek|abone|isim|Arapça|غزته‌یی هر وقت آلان|gazeteyi her vakit alan|غزته‌نڭ مشتركی.|Gazetenin müştereki.|Gazetenin abonesi.|مشترك مشتركی"""),
hikaye=dict(baslik="صاندیقده‌كی غزته",baslikTr="Sandıktaki Gazete",paragraflar=P("""
بر كون علی دكانڭ دیبنده اسكی بر صاندیق آچدی. ایچنده صارارمش بر غزته واردی. باشنده رسمی بر عنوان یازیلیدی.|Bir gün Ali dükkânın dibinde eski bir sandık açtı. İçinde sararmış bir gazete vardı. Başında resmî bir unvan yazılıydı.
احمد افندی كلدی: «بو اسكی بر جریده‌در. ایلك صحیفه‌ده حوادث داخلیه، ایكنجیده حوادث خارجیه، صوڭنده اعلانات اولور» دیدی.|Ahmed Efendi geldi: «Bu eski bir cerîdedir. İlk sahîfede havâdis-i dâhiliye, ikincide havâdis-i hâriciye, sonunda i'lânât olur» dedi.|Ahmed Efendi geldi: «Bu eski bir gazetedir. İlk sayfada iç haberler, ikincide dış haberler, sonunda ilanlar olur» dedi.
علی اوقودی: «معارفڭ ترقیسی ایچون یڭی بر مكتب افتتاح اولونمشدر. اهالی چوق ممنون اولمشدر.» احمد افندی: «كیم آچدی، یازمیور؛ غزته دیلی بویله‌در» دیدی.|Ali okudu: «Maârifin terakkîsi için yeni bir mektep iftitâh olunmuştur. Ahâlî çok memnûn olmuştur.» Ahmed Efendi: «Kim açtı, yazmıyor; gazete dili böyledir» dedi.|Ali okudu: «Eğitimin ilerlemesi için yeni bir okul açılmıştır. Halk çok memnun olmuştur.» Ahmed Efendi: «Kim açtı, yazmıyor; gazete dili böyledir» dedi.
ایكنجی خبر: «حكومتڭ قراریله شمندوفر یولی اوزاتیلمقده‌در. تجارت ایچون بیوك بر فائده‌در.» صوكره تلغرافله كلن اخبار واردی.|İkinci haber: «Hükûmetin kararıyla şimendifer yolu uzatılmaktadır. Ticâret için büyük bir fâidedir.» Sonra telgrafla gelen ahbâr vardı.|İkinci haber: «Hükümetin kararıyla demiryolu uzatılmaktadır. Ticaret için büyük bir faydadır.» Sonra telgrafla gelen haberler vardı.
اوچنجی صحیفه‌ده اوزون بر مقاله واردی: «مدنیت و ترقی». علی بر جمله‌یی اوچ كره اوقودی؛ صوڭنده فعلی بولنجه معناسی آچیلدی.|Üçüncü sahîfede uzun bir makâle vardı: «Medeniyet ve terakkî». Ali bir cümleyi üç kere okudu; sonunda fiili bulunca mânâsı açıldı.|Üçüncü sayfada uzun bir makale vardı: «Uygarlık ve ilerleme». Ali bir cümleyi üç kere okudu; sonunda fiili bulunca anlamı açıldı.
احمد افندی آڭلاتدی: «ایلك رسمی غزته ١٨٣١ ده چیقان تقویم وقایعدر. ١٨٦٠ ده آكاه افندی ایله شناسی ترجمان احوالی نشر ایتدیلر.»|Ahmed Efendi anlattı: «İlk resmî gazete 1831 de çıkan Takvîm-i Vekâyi'dir. 1860 da Âgâh Efendi ile Şinâsi Tercümân-ı Ahvâli neşr ettiler.»|Ahmed Efendi anlattı: «İlk resmî gazete 1831'de çıkan Takvîm-i Vekâyi'dir. 1860'ta Âgâh Efendi ile Şinâsi Tercümân-ı Ahvâl'i yayımladılar.»
غزته‌نڭ كنارنده بر آد یازیلیدی. احمد افندی: «بو مرحوم دده‌مڭ آدی؛ بو غزته‌نڭ مشتركی ایدی» دیدی. علی غزته‌یی دقتله قاتلادی.|Gazetenin kenarında bir ad yazılıydı. Ahmed Efendi: «Bu merhûm dedemin adı; bu gazetenin müştereki idi» dedi. Ali gazeteyi dikkatle katladı.|Gazetenin kenarında bir ad yazılıydı. Ahmed Efendi: «Bu rahmetli dedemin adı; bu gazetenin abonesiydi» dedi. Ali gazeteyi dikkatle katladı."""),
sorular=Q("""
علی غزته‌یی نره‌ده بولدی؟|Ali gazeteyi nerede buldu?|بر صاندیقده|مكتبده|مسجدده
ایلك صحیفه‌ده نه اولور؟|İlk sahîfede ne olur?|حوادث داخلیه|اعلانات|مقاله
ایلك خبرده نه افتتاح اولونمش؟|İlk haberde ne iftitâh olunmuş?|یڭی بر مكتب|بر جامع|بر مطبعه
شمندوفر یولی نه ایچون فائده‌لی؟|Şimendifer yolu ne için faydalı?|تجارت ایچون|اویون ایچون|عسكر ایچون
مقاله‌نڭ آدی نه ایدی؟|Makâlenin adı ne idi?|مدنیت و ترقی|حوادث خارجیه|اخبار
ایلك رسمی غزته قاچده چیقدی؟|İlk resmî gazete kaçta çıktı?|١٨٣١|١٨٦٠|١٩٠٠
غزته‌نڭ مشتركی كیم ایدی؟|Gazetenin müştereki kim idi?|احمد افندینڭ دده‌سی|كمال بك|حسن"""),
ozet=dict(tr="Ali sahaftaki bir sandıkta eski bir gazete buldu; babası iç ve dış haberleri, ilanları, edilgen gazete dilini ve ilk Türkçe gazeteleri anlattı.",parca="علی صاندیقده اسكی بر غزته بولدی.".split(),sahte=["مكتوب","یازدی"])))
yaz(U)
