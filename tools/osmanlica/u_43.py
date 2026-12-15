# Ünite 43 (Bölüm V, 5) — Hikâye Nesri.
# Kaynaklar: Kültür ve Turizm Bakanlığı «Ahmet Midhat Efendi»: Kıssadan Hisse (1870), Letâif-i Rivâyât (1870–94, 25 kitap, 30 hikâye).
#  dergipark article-file/158343 (F. Altuğ) ve rumelide 1439622: Letâif-i Rivâyât 1870–1894/95 arası 25 cüz; Ahmed Midhat «hâce-i evvel» diye anılır.
#  dergipark article-file/2739768: Batı tarzı hikâyenin ilk telif örnekleri 1870'te Kıssadan Hisse ve Letâif-i Rivâyât; ilk tercüme
#  Yusuf Kâmil Paşa'nın Télémaque'ı (1862). Dil özellikleri (geçmiş zaman -mişti/-dı, ایدی ayrı yazılışı, tırnak içi konuşma,
#  Arapça-Farsça kelimeler) önceki ünitelerin kurallarıyla anlatıldı. Hikâye bu derste yazılmış bir örnektir; bir yazardan alınmadı.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-43",
giris=dict(baslik="Yeni Hikâye",cumleler=C("""
تنظیماتدن صوكره عثمانلیجه‌ده یڭی بر حكایه نثری باشلادی.|Tanzîmâttan sonra Osmanlıcada yeni bir hikâye nesri başladı.|Tanzimat'tan sonra Osmanlıcada yeni bir hikâye nesri başladı.
احمد مدحت افندی ١٨٧٠ ده قصه‌دن حصه‌یی نشر ایتدی.|Ahmed Midhat Efendi 1870 de Kıssadan Hisseyi neşr etti.|Ahmed Midhat Efendi 1870'te Kıssadan Hisse'yi yayımladı.
لطائف روایات اونڭ یكرمی بش جزؤلك حكایه‌لریدر.|Letâif-i Rivâyât onun yirmi beş cüzlük hikâyeleridir.
بو حكایه‌لرده ماضی زمان، تعریف و قونوشمه چوقدر.|Bu hikâyelerde mâzî zaman, ta'rîf ve konuşma çoktur.|Bu hikâyelerde geçmiş zaman, tasvir ve konuşma çoktur.
فعل چوغی زمان جمله‌نڭ صوڭنده‌در.|Fiil çoğu zaman cümlenin sonundadır.
علی كمال بكه كندی یازدیغی بر حكایه‌یی اوقودی.|Ali Kemal Beye kendi yazdığı bir hikâyeyi okudu.|Ali Kemal Bey'e kendi yazdığı bir hikâyeyi okudu.""")),
gramer=dict(baslik="Hikâye Nesrini Okumak",
aciklama="<p><b>Yeni hikâye:</b> Tanzimat'tan sonra Batı tarzı hikâye ve roman Osmanlıcaya girdi. İlk tercümelerden biri Yusuf Kâmil Paşa'nın <i>Télémaque</i>'ıdır (1862). İlk telif örnekleri 1870'te <b>Ahmed Midhat Efendi</b>'nin <span class='fa'>قصه‌دن حصه</span> Kıssadan Hisse ve <span class='fa'>لطائف روایات</span> Letâif-i Rivâyât (1870–1894, 25 cüz) adlı kitaplarıdır.</p><p><b>Hikâye nesrinde dikkat edilecekler:</b></p><p>1) <b>Zaman:</b> Anlatım geçmiş zamandadır: <span class='fa'>ـدی</span> (gördü), <span class='fa'>ـمشدی</span> (görmüştü), <span class='fa'>ـیوردی</span> (görüyordu). <span class='fa'>ایدی</span> çoğu zaman ayrı yazılır (21. ünite).</p><p>2) <b>Tasvir:</b> Yer ve kişi uzun uzun anlatılır; sıfatlar ve Farsça tamlamalar çoktur.</p><p>3) <b>Konuşma:</b> Kişilerin sözü tırnak içinde verilir; ardından <span class='fa'>دیدی</span> gelir.</p><p>4) <b>Duygu kelimeleri:</b> Arapça kelimelerle verilir: <span class='fa'>حیرت</span> hayret, <span class='fa'>تعجب</span> taaccüb, <span class='fa'>اضطراب</span> ızdırâb, <span class='fa'>تبسم</span> tebessüm, <span class='fa'>سرور</span> sürûr.</p><p><b>Okuma yolu:</b> Uzun cümlede önce sondaki fiili bul, sonra kim, nerede, ne zaman sorularını sor.</p>",
tablolar=[dict(baslik="Duygu kelimeleri",satirlar=[["Kelime","Okunuş","Anlam"],["حیرت","hayret","şaşkınlık"],["تعجب","taaccüb","şaşma"],["اضطراب","ızdırâb","sıkıntı"],["تأسف","teessüf","üzülme"],["تبسم","tebessüm","gülümseme"],["سرور","sürûr","sevinç"]]),
 dict(baslik="Hikâyede zaman",satirlar=[["Ek","Örnek","Okunuş"],["ـدی","كوردی","gördü"],["ـمشدی","كلمشدی","gelmişti"],["ـیوردی","بكلیوردی","bekliyordu"],["ایدی","محزون ایدی","mahzûn idi"]])],
kartBaslik="Yeni bilgiler (dokun, dinle)",
kartlar=[["حیرت","şaşkınlık","hayret"],["تبسم","gülümseme","tebessüm"],["اضطراب","sıkıntı","ızdırâb"],["تصادف","rastlantı","tesâdüf"],["عاقبت","sonunda","âkıbet"],["ماجرا","olay","mâcerâ"]],
notlar=["<b>Anlatıcının sesi:</b> Tanzimat hikâyelerinde anlatıcı bazen araya girip okura seslenir: «Okuyucularımız merak edecekler ki…». Bunu gördüğünde hikâyenin dışına çıkıldığını anla.","<b>Ahmed Midhat</b> çok eser yazdığı ve halkı okutmaya çalıştığı için «hâce-i evvel» (ilk hoca) diye anılır."],
ornekler=C("""
ماجرا|mâcerâ|
تصادف|tesâdüf|
حیرت|hayret|
تبسم|tebessüm|
اضطراب|ızdırâb|
تعجب|taaccüb|
تأسف|teessüf|
محزون|mahzûn|
عاقبت|âkıbet|
سرور|sürûr|""")),
bosluk=bosluk("""
ایلك حكایه كتابلرندن بری ___ در.|قصه‌دن حصه|تقویم وقایع|ترجمان احوال|İlk hikâye kitaplarından biri Kıssadan Hissedir.
لطائف روایاتڭ مؤلفی ___ در.|احمد مدحت|شناسی|آكاه افندی|Letâif-i Rivâyâtın müellifi Ahmed Midhattır.
یوزنده خفیف بر ___ واردی.|تبسم|اضطراب|تأسف|Yüzünde hafif bir tebessüm vardı.
بو ___ چوق شاشیردی.|تصادفه|سرورڭ|سكوته|Bu tesâdüfe çok şaşırdı.
___ ایكیسی ده كولدیلر.|عاقبت|دقیقه|خاطر|Âkıbet ikisi de güldüler.
اوطه‌ده درین بر ___ واردی.|سكوت|سرور|تمنا|Odada derin bir sükût vardı.
بو فنا خبره ___ ایتدی.|تأسف|تبسم|سرور|Bu fena habere teessüf etti.
بر ___ صوكره قاپی آچیلدی.|دقیقه|عاقبت|ماجرا|Bir dakîka sonra kapı açıldı."""),
secim=secim("""
حیرت|حیره|Hayret: şaşkınlık.|«Hayret» hangisi?
تعجب|تعجیب|Tefa''ul: taaccüb.|«Taaccüb» hangisi?
اضطراب|اظطراب|İfti'âl: ızdırâb, ض ile.|«Izdırâb» hangisi?
محزون|محزن|Mef'ûl: mahzûn (hüzünlü).|«Mahzûn» hangisi?
مكدر|مكدار|Mükedder: kederli.|«Mükedder» hangisi?
فرصت|فرسه|Fırsat: ص ile, te ile biter.|«Fırsat» hangisi?
عجله|عجلت|Acele: he ile biter.|«Acele» hangisi?
تمنا|تمنی|Temennâ: elifle de yazılır.|«Temennâ» hangisi?"""),
diyaloglar=[dict(baslik="Ali'nin Hikâyesi",durum="Ali ödev olarak eski usulde bir hikâye yazmış; Kemal Bey dinliyor.",kisiler={"Ali":1,"Kemal Bey":3},satirlar=D("""
Ali|كمال بك، اسكی اصولده بر حكایه یازدم.|Kemal Bey, eski usûlde bir hikâye yazdım.
Kemal Bey|اوقو باقه‌لم؛ دیڭله‌یورم.|Oku bakalım; dinliyorum.
Ali|«بر قیش صباحی رضا افندی واپوره بینمشدی.»|«Bir kış sabahı Rızâ Efendi vapura binmişti.»
Kemal Bey|كوزل؛ ماضی زمانله باشلادڭ.|Güzel; mâzî zamanla başladın.|Güzel; geçmiş zamanla başladın.
Ali|«كوشه‌ده محزون بر آدم اوطوریوردی.»|«Köşede mahzûn bir adam oturuyordu.»|«Köşede hüzünlü bir adam oturuyordu.»
Kemal Bey|محزون عربیدر؛ حكایه دیلنه یاقیشیر.|Mahzûn Arabîdir; hikâye diline yakışır.|Mahzûn Arapçadır; hikâye diline yakışır.
Ali|«رضا افندی حیرتله باقدی: بو آدم مكتب آرقداشی ایدی!»|«Rızâ Efendi hayretle baktı: Bu adam mektep arkadaşı idi!»|«Rıza Efendi hayretle baktı: Bu adam okul arkadaşıydı!»
Kemal Bey|اوه، بر تصادف! صوكره؟|Ooo, bir tesâdüf! Sonra?|Ooo, bir rastlantı! Sonra?
Ali|«عاقبت ایكیسی ده تبسم ایتدیلر.»|«Âkıbet ikisi de tebessüm ettiler.»|«Sonunda ikisi de gülümsediler.»
Kemal Bey|آفرین. احمد مدحت افندی ده بویله یازاردی.|Aferin. Ahmed Midhat Efendi de böyle yazardı.
Ali|اونڭ حكایه‌لرینی اوقومق ایسترم.|Onun hikâyelerini okumak isterim.
Kemal Bey|دكانده لطائف روایات وار؛ یارین آل.|Dükkânda Letâif-i Rivâyât var; yarın al."""))],
esle=esle("""
حیرت|شاشقینلق
تبسم|كولومسه‌مه
تأسف|اوزولمه
سرور|سوینچ
عاقبت|صوڭنده
تصادف|راستلانتی"""),
okuma=dict(baslik="یڭی حكایه",baslikTr="Yeni Hikâye",paragraflar=P("""
تنظیماتدن صوكره عثمانلیجه‌ده غرب طرزنده حكایه و رومان باشلادی. ایلك تألیف اثرلردن بیری احمد مدحت افندینڭ ١٨٧٠ ده نشر ایتدیكی قصه‌دن حصه‌در.|Tanzîmâttan sonra Osmanlıcada garb tarzında hikâye ve roman başladı. İlk te'lîf eserlerden biri Ahmed Midhat Efendinin 1870 de neşr ettiği Kıssadan Hissedir.|Tanzimat'tan sonra Osmanlıcada Batı tarzında hikâye ve roman başladı. İlk telif eserlerden biri Ahmed Midhat Efendi'nin 1870'te yayımladığı Kıssadan Hisse'dir.
احمد مدحت افندی لطائف روایات آدیله یكرمی بش جزؤ حكایه یازدی. چوق اثر یازدیغی و خلقی اوقوتمغه چالیشدیغی ایچون اوڭا خواجۀ اول دیدیلر.|Ahmed Midhat Efendi Letâif-i Rivâyât adıyla yirmi beş cüz hikâye yazdı. Çok eser yazdığı ve halkı okutmaya çalıştığı için ona hâce-i evvel dediler.|Ahmed Midhat Efendi Letâif-i Rivâyât adıyla yirmi beş cüz hikâye yazdı. Çok eser yazdığı ve halkı okutmaya çalıştığı için ona «ilk hoca» dediler.
بو حكایه‌لرده ماضی زمان، اوزون تعریفلر و قونوشمه‌لر واردر. حیرت، تعجب، تأسف، تبسم كبی عربی كلمه‌لر دویغولری آڭلاتیر.|Bu hikâyelerde mâzî zaman, uzun ta'rîfler ve konuşmalar vardır. Hayret, taaccüb, teessüf, tebessüm gibi Arabî kelimeler duyguları anlatır.|Bu hikâyelerde geçmiş zaman, uzun tasvirler ve konuşmalar vardır. Hayret, taaccüb, teessüf, tebessüm gibi Arapça kelimeler duyguları anlatır."""),
sorular=Q("""
یڭی حكایه نه زمان باشلادی؟|Yeni hikâye ne zaman başladı?|تنظیماتدن صوكره|لاله دورنده|ایلك عصرده
قصه‌دن حصه قاچده نشر اولوندی؟|Kıssadan Hisse kaçta neşr olundu?|١٨٧٠|١٨٣١|١٩٠٠
لطائف روایات قاچ جزؤدر؟|Letâif-i Rivâyât kaç cüzdür?|یكرمی بش|اون|اوچ
احمد مدحته نه دیدیلر؟|Ahmed Midhata ne dediler?|خواجۀ اول|شاعر|كاتب
حكایه‌لرده دویغولری نه آڭلاتیر؟|Hikâyelerde duyguları ne anlatır?|عربی كلمه‌لر|رقملر|تاریخلر""")),
kur=kur("""
Rızâ Efendi vapura binmişti.|رضا افندی واپوره بینمشدی.|ترنه اینمشدی
Köşede mahzûn bir adam oturuyordu.|كوشه‌ده محزون بر آدم اوطوریوردی.|مسرور قالقیوردی
Âkıbet ikisi de tebessüm ettiler.|عاقبت ایكیسی ده تبسم ایتدیلر.|تأسف آغلادیلر
Bu bir tesâdüf idi.|بو بر تصادف ایدی.|ماجرا دكلدی"""),
kelimeler=kelime("""
ماجرا|mâcerâ|olay, serüven|isim|Arapça|باشه كلن ایش|başa gelen iş|عجیب بر ماجرا.|Acîb bir mâcerâ.|Tuhaf bir serüven.|ماجرا ماجرایی
تصادف|tesâdüf|rastlantı|isim|Arapça|راستكلمه|rastgelme|بو بر تصادف ایدی.|Bu bir tesâdüf idi.|Bu bir rastlantıydı.|تصادف تصادفه
حیرت|hayret|şaşkınlık|isim|Arapça|شاشقینلق|şaşkınlık|حیرتله باقدی.|Hayretle baktı.||حیرت حیرتله
تبسم|tebessüm|gülümseme|isim|Arapça|كولومسه‌مه|gülümseme|یوزنده بر تبسم.|Yüzünde bir tebessüm.|Yüzünde bir gülümseme.|تبسم
اضطراب|ızdırâb|sıkıntı|isim|Arapça|صیقینتی|sıkıntı|ایچنده بر اضطراب.|İçinde bir ızdırâb.|İçinde bir sıkıntı.|اضطراب
امید|ümîd|umut|isim|Farsça|اومید|umut|امیدی واردی.|Ümîdi vardı.|Umudu vardı.|امید امیدی امیدله امیدم
تعجب|taaccüb|şaşma|isim|Arapça|شاشمه|şaşma|تعجب ایتدی.|Taaccüb etti.|Şaştı.|تعجب تعجبله
تأسف|teessüf|üzülme|isim|Arapça|اوزولمه|üzülme|تأسف ایتدی.|Teessüf etti.|Üzüldü.|تأسف
محزون|mahzûn|hüzünlü|sıfat|Arapça|حزینلی|hüzünlü|محزون بر آدم.|Mahzûn bir adam.|Hüzünlü bir adam.|محزون
مكدر|mükedder|kederli|sıfat|Arapça|كدرلی|kederli|مكدر اولدی.|Mükedder oldu.|Kederlendi.|مكدر
فرصت|fırsat|fırsat|isim|Arapça|اویغون زمان|uygun zaman|فرصت بولدی.|Fırsat buldu.||فرصت فرصتدر
عاقبت|âkıbet|sonunda; son|zarf|Arapça|صوڭنده|sonunda|عاقبت كولدیلر.|Âkıbet güldüler.|Sonunda güldüler.|عاقبت
عجله|acele|acele|isim|Arapça|تلاش|telâş|عجله ایله چیقدی.|Acele ile çıktı.|Aceleyle çıktı.|عجله
خاطر|hâtır|akıl, hatır|isim|Arapça|آكل، كوڭل|akıl, gönül|خاطرینه كلدی.|Hâtırına geldi.|Aklına geldi.|خاطر خاطرینه
كوشه|köşe|köşe|isim|Farsça|بر یرڭ بوجاغی|bir yerin bucağı|كوشه‌ده اوطوردی.|Köşede oturdu.||كوشه كوشه‌ده
سكوت|sükût|susma|isim|Arapça|صوصمه|susma|درین بر سكوت.|Derin bir sükût.|Derin bir sessizlik.|سكوت
دقیقه|dakîka|dakika|isim|Arapça|ساعتڭ آلتمشده بیری|saatin altmışta biri|بر دقیقه صوكره.|Bir dakîka sonra.|Bir dakika sonra.|دقیقه
سرور|sürûr|sevinç|isim|Arapça|سوینچ|sevinç|سرور ایچنده.|Sürûr içinde.|Sevinç içinde.|سرور سروره
نهایت|nihâyet|son; sonunda|zarf|Arapça|صوڭ|son|نهایت كلدی.|Nihâyet geldi.|Sonunda geldi.|نهایت
تمنا|temennâ|dilek|isim|Arapça|دیلك|dilek|بر تمنام وار.|Bir temennâm var.|Bir dileğim var.|تمنا تمنام"""),
hikaye=dict(baslik="واپورده بر تصادف",baslikTr="Vapurda Bir Rastlantı",paragraflar=P("""
بر قیش صباحی رضا افندی عجله ایله اسكله‌یه قوشدی. واپور قالقمق اوزره ایدی. بر دقیقه كچ قالسه ایشنه یتیشه‌مه‌یه‌جكدی.|Bir kış sabahı Rızâ Efendi acele ile iskeleye koştu. Vapur kalkmak üzere idi. Bir dakîka geç kalsa işine yetişemeyecekti.|Bir kış sabahı Rıza Efendi aceleyle iskeleye koştu. Vapur kalkmak üzereydi. Bir dakika geç kalsa işine yetişemeyecekti.
ایچری كیرنجه بوش بر یر آرادی. كوشه‌ده محزون بر آدم اوطوریوردی؛ یوزنده بر اضطراب واردی. رضا افندی یانینه اوطوردی.|İçeri girince boş bir yer aradı. Köşede mahzûn bir adam oturuyordu; yüzünde bir ızdırâb vardı. Rızâ Efendi yanına oturdu.|İçeri girince boş bir yer aradı. Köşede hüzünlü bir adam oturuyordu; yüzünde bir sıkıntı vardı. Rıza Efendi yanına oturdu.
بر مدت درین بر سكوت اولدی. صوكره آدم باشنی قالدیردی. رضا افندی حیرتله باقدی: بو آدم اسكی مكتب آرقداشی سلیم ایدی!|Bir müddet derin bir sükût oldu. Sonra adam başını kaldırdı. Rızâ Efendi hayretle baktı: Bu adam eski mektep arkadaşı Selîm idi!|Bir süre derin bir sessizlik oldu. Sonra adam başını kaldırdı. Rıza Efendi hayretle baktı: Bu adam eski okul arkadaşı Selim'di!
سلیم ده تعجبله باقدی. «یوق، بو نه تصادف!» دیدی. امّا هنوز مكدر ایدی. «ایشمی غائب ایتدم؛ هر امیدم كسیلدی» دیدی.|Selîm de taaccüble baktı. «Yok, bu ne tesâdüf!» dedi. Ammâ henüz mükedder idi. «İşimi gâib ettim; her ümîdim kesildi» dedi.|Selim de şaşkınlıkla baktı. «Yok, bu ne rastlantı!» dedi. Ama hâlâ kederliydi. «İşimi kaybettim; bütün umudum kesildi» dedi.
رضا افندی تأسف ایتدی. صوكره خاطرینه بر شی كلدی: «بزم دائره‌ده بر یر بوش. بو بر فرصتدر؛ كل، برابر كیده‌لم.»|Rızâ Efendi teessüf etti. Sonra hâtırına bir şey geldi: «Bizim dâirede bir yer boş. Bu bir fırsattır; gel, beraber gidelim.»|Rıza Efendi üzüldü. Sonra aklına bir şey geldi: «Bizim dairede bir yer boş. Bu bir fırsattır; gel, beraber gidelim.»
سلیمڭ یوزنده خفیف بر تبسم پیدا اولدی؛ صوكره بو تبسم بیوك بر سروره دوندی. «تك بر تمنام وار: بو ماجرایی هیچ اونوتمایالم» دیدی.|Selîmin yüzünde hafif bir tebessüm peydâ oldu; sonra bu tebessüm büyük bir sürûra döndü. «Tek bir temennâm var: bu mâcerâyı hiç unutmayalım» dedi.|Selim'in yüzünde hafif bir gülümseme belirdi; sonra bu gülümseme büyük bir sevince döndü. «Tek bir dileğim var: bu serüveni hiç unutmayalım» dedi.
واپور نهایت قارشی‌یه واردی. عاقبت ایكی آرقداش قول قوله چیقدیلر. علی حكایه‌سنی بوراده بیتیردی؛ كمال بك: «آفرین» دیدی.|Vapur nihâyet karşıya vardı. Âkıbet iki arkadaş kol kola çıktılar. Ali hikâyesini burada bitirdi; Kemal Bey: «Aferin» dedi.|Vapur nihayet karşıya vardı. Sonunda iki arkadaş kol kola çıktılar. Ali hikâyesini burada bitirdi; Kemal Bey: «Aferin» dedi."""),
sorular=Q("""
رضا افندی نیچون عجله ایدیوردی؟|Rızâ Efendi niçin acele ediyordu?|واپور قالقمق اوزره ایدی|یاغمور یاغیوردی|آچ ایدی
كوشه‌ده كیم واردی؟|Köşede kim vardı?|محزون بر آدم|بر چوجوق|بر سیاح
او آدم كیم ایدی؟|O adam kim idi?|اسكی مكتب آرقداشی|قارداشی|خواجه‌سی
سلیم نیچون مكدر ایدی؟|Selîm niçin mükedder idi?|ایشنی غائب ایتمشدی|خسته ایدی|واپوری قاچیرمشدی
رضا افندی نه تكلیف ایتدی؟|Rızâ Efendi ne teklîf etti?|دائره‌ده بوش بر یر|بر كتاب|بر یولجیلق
سلیمڭ تمناسی نه ایدی؟|Selîmin temennâsı ne idi?|بو ماجرایی اونوتمامق|ایوه دونمك|زنكین اولمق
حكایه‌یی كیم یازدی؟|Hikâyeyi kim yazdı?|علی|احمد مدحت|كمال بك"""),
ozet=dict(tr="Ali, Tanzimat hikâyeleri usulünde bir hikâye yazdı: vapurda karşılaşan iki eski arkadaştan biri işini kaybetmiştir, öbürü ona iş bulur ve ikisi sevinçle ayrılır.",parca="رضا افندی واپورده اسكی آرقداشنه راست كلدی.".split(),sahte=["ترنده","مكتبده"])))
yaz(U)
