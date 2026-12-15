# Ünite 41 (Bölüm V, 3) — Mektup ve Arzuhal.
# Kaynaklar: Ankara Üniv. açık ders 154653 (belge okuma): «Devletlü, inâyetlü, merhametlü sultânım hazretleri sağ olsun. Arzuhâl-i kulları
#  budur ki, … bâbında emr ü fermân devletlü, inâyetlü, merhametlü sultânım hazretlerinindir. Bende-i …»; 154654: «… bâbında emr ü fermân
#  sultânımındır.» TDV İslâm Ansiklopedisi «İrâde-i Seniyye»: arz tezkirelerinde «ma'rûz-ı bende-i müsted'îleridir ki», sonunda
#  «ma'rûz-ı çâker-i kemîneleridir ki» kalıbında karar kılındı. Küre Ansiklopedi «Arzuhal» (M. İpşirli): arzuhaller «Ma'rûz-ı çâker-i
#  kemîneleridir ki» ile başlar, «Ol bâbda … emr ü fermân hazret-i men lehü'l-emrindir» ile biter. TDV «Arzuhal»: haksızlıktan şikâyet,
#  görev ya da ücret isteme, yanlışın düzeltilmesi için verilen yazı. Mektup kalıpları için 50. ünite (rik'a). Metinlerdeki arzuhal örnek
#  olarak bu derste yazıldı, gerçek bir belge değildir.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-41",
giris=dict(baslik="Dilekçenin Eski Adı",cumleler=C("""
عرضحال بر ایستك یا شكایتی اوست مقامه بیلدیرن یازیدر.|Arzuhâl bir istek ya şikâyeti üst makâma bildiren yazıdır.|Arzuhal bir istek ya da şikâyeti üst makama bildiren yazıdır.
عرضحالڭ باشی و صوڭی قالب سوزلرله یازیلیر.|Arzuhâlin başı ve sonu kalıp sözlerle yazılır.|Arzuhalin başı ve sonu kalıp sözlerle yazılır.
اسكی بر باشلانغیچ: «عرضحال قوللری بودر كه».|Eski bir başlangıç: «Arzuhâl-i kulları budur ki».
صوكره‌كی بر باشلانغیچ: «معروض چاكر كمینه‌لریدر كه».|Sonraki bir başlangıç: «Ma'rûz-ı çâker-i kemîneleridir ki».
صوڭی: «اول بابده امر و فرمان حضرت من‌له‌الامرڭدر».|Sonu: «Ol bâbda emr ü fermân hazret-i men-lehü'l-emrindir».
كمال بك حسنڭ باباسنه بر عرضحال یازدی.|Kemal Bey Hasanın babasına bir arzuhâl yazdı.|Kemal Bey Hasan'ın babasına bir arzuhal yazdı.""")),
gramer=dict(baslik="Arzuhal ve Resmî Yazı Kalıpları",
aciklama="<p><b>Arzuhal</b> (<span class='fa'>عرضحال</span>, «hâlin arzı»): Bir haksızlıktan şikâyet, bir görev ya da hakkın istenmesi, bir yanlışın düzeltilmesi için üst makama verilen yazıdır; bugünkü dilekçe. Okuma yazma bilmeyenler için <b>arzuhalci</b>ler yazardı.</p><p><b>Bölümleri:</b></p><p>1) <b>Hitap ve dua:</b> Eski arzuhallerde <span class='fa'>دولتلو عنایتلو مرحمتلو سلطانم حضرتلری صاغ اولسون</span> «Devletlü, inâyetlü, merhametlü sultânım hazretleri sağ olsun».</p><p>2) <b>Giriş kalıbı:</b> <span class='fa'>عرضحال قوللری بودر كه</span> «Arzuhâl-i kulları budur ki»; sonraki dönemde <span class='fa'>معروض چاكر كمینه‌لریدر كه</span> «Ma'rûz-ı çâker-i kemîneleridir ki» (bu en aşağı kulun arzıdır ki).</p><p>3) <b>Konu:</b> Kim olduğu, ne istediği; çoğu zaman <span class='fa'>… بابنده</span> «… bâbında» (… hususunda) diye bağlanır.</p><p>4) <b>Bitiş:</b> <span class='fa'>امر و فرمان … حضرتلرینڭدر</span> «emr ü fermân … hazretlerinindir» ya da <span class='fa'>اول بابده امر و فرمان حضرت من‌له‌الامرڭدر</span> «ol bâbda emr ü fermân hazret-i men lehü'l-emrindir» (o hususta emir, emir sahibinindir).</p><p>5) <b>İmza:</b> <span class='fa'>بنده</span> «bende-i …» (kulunuz …).</p>",
tablolar=[dict(baslik="Arzuhal kalıpları",satirlar=[["Bölüm","Kalıp","Anlam"],["dua","دولتلو عنایتلو مرحمتلو سلطانم","yüce sultanım"],["giriş","عرضحال قوللری بودر كه","kulunuzun arzı şudur ki"],["giriş","معروض چاكر كمینه‌لریدر كه","en aşağı kulunuzun arzıdır ki"],["konu","… بابنده","… hususunda"],["bitiş","امر و فرمان حضرت من‌له‌الامرڭدر","emir, emir sahibinindir"],["imza","بنده‌ی …","kulunuz …"]])],
kartBaslik="Yeni bilgiler (dokun, dinle)",
kartlar=[["عرضحال","dilekçe","arzuhâl"],["معروض","arz olunan","ma'rûz"],["چاكر","kul, hizmetkâr","çâker"],["كمینه","en aşağı","kemîne"],["بابنده","hususunda","bâbında"],["امر و فرمان","emir","emr ü fermân"]],
notlar=["<b>Alçakgönüllülük dili:</b> Arzuhal sahibi kendini <span class='fa'>قول</span>، <span class='fa'>بنده</span>، <span class='fa'>چاكر</span>، <span class='fa'>كمینه</span> diye anar; muhatabını yüceltir. Bu, dönemin nezaket kalıbıdır.","<b>Mektupla farkı:</b> Mektup eşite ya da sevgiliye yazılır, hitabı sıcaktır (50. ünite); arzuhal makama yazılır, kalıpları resmîdir."],
ornekler=C("""
عرضحال|arzuhâl|
معروض|ma'rûz|
چاكر|çâker|
كمینه|kemîne|
استدعا|istid'â|
عنایت|inâyet|
مرحمت|merhamet|
فرمان|fermân|
تقدیم|takdîm|
ملاحظه|mülâhaza|""")),
bosluk=bosluk("""
بر ایستكی اوست مقامه بیلدیرن یازی ___ در.|عرضحال|مكتوب|غزته|Bir isteği üst makâma bildiren yazı arzuhâldir.
«___ چاكر كمینه‌لریدر كه»|معروض|عرضحال|مأمول|«Ma'rûz-ı çâker-i kemîneleridir ki»
«عرضحال ___ بودر كه»|قوللری|سلطانم|فرمانی|«Arzuhâl-i kulları budur ki»
«اول بابده امر و ___ حضرت من‌له‌الامرڭدر»|فرمان|عرضحال|تقدیم|«Ol bâbda emr ü fermân hazret-i men-lehü'l-emrindir»
عرضحالی والی‌یه ___ ایتدی.|تقدیم|ملاحظه|اقتضا|Arzuhâli vâliye takdîm etti.
بو ایشڭ ___ ی آڭلاتیلدی.|كیفیت|سلطان|چاكر|Bu işin keyfiyeti anlatıldı.
مأمورلره ___ ایتدی.|مراجعت|مرحمت|عنایت|Me'mûrlara mürâcaat etti.
عرضحال صاحبی كندینه ___ دیر.|داعی|سلطان|مخدوم|Arzuhâl sâhibi kendine dâ'î der."""),
secim=secim("""
عنایت|عنایه‌ت|İnâyet: lütuf, yardım.|«İnâyet» hangisi?
مرحمت|مرحمه|Merhamet: acıma.|«Merhamet» hangisi?
استدعا|استعدا|İstid'â: dileme, dilekçe.|«İstid'â» hangisi?
مأمول|مأمور|Me'mûl: umulan.|«Me'mûl» (umulan) hangisi?
اقتضا|اقتصا|İktizâ: gerekme.|«İktizâ» hangisi?
رجا|رضا|Ricâ: dileme.|«Ricâ» hangisi?
مخدوم|خادم|Mahdûm: hizmet edilen efendi.|«Mahdûm» (efendi) hangisi?
صاحب|صحابه|Sâhib: sahip.|«Sâhib» hangisi?"""),
diyaloglar=[dict(baslik="Arzuhalci Kemal Bey",durum="Hasan'ın babası Osman Efendi dükkânı için izin istiyor; Kemal Bey arzuhalini yazıyor.",kisiler={"Osman Efendi":4,"Kemal Bey":3,"Ali":1},satirlar=D("""
Osman Efendi|كمال بك، دكانمه بر رف یاپمق ایسترم؛ اذن لازم.|Kemal Bey, dükkânıma bir raf yapmak isterim; izin lâzım.|Kemal Bey, dükkânıma bir raf yapmak istiyorum; izin gerekiyor.
Kemal Bey|اویله ایسه بر عرضحال یازارز. بن اسكی بر كاتبم.|Öyle ise bir arzuhâl yazarız. Ben eski bir kâtibim.|Öyleyse bir arzuhal yazarız. Ben eski bir kâtibim.
Ali|عرضحالڭ باشنه نه یازیلیر؟|Arzuhâlin başına ne yazılır?
Kemal Bey|اسكیدن «عرضحال قوللری بودر كه» یازیلیردی.|Eskiden «Arzuhâl-i kulları budur ki» yazılırdı.
Osman Efendi|بن قول دكلم، دكانجی‌یم!|Ben kul değilim, dükkâncıyım!
Kemal Bey|بو بر نزاكت قالبیدر. كندیڭزی كمینه كوستریرسڭز.|Bu bir nezâket kalıbıdır. Kendinizi kemîne gösterirsiniz.|Bu bir nezaket kalıbıdır. Kendinizi en aşağı gösterirsiniz.
Ali|صوكره «معروض چاكر كمینه‌لریدر كه» یازیلمش، دكل می؟|Sonra «Ma'rûz-ı çâker-i kemîneleridir ki» yazılmış, değil mi?
Kemal Bey|اوت. صوكره ایستكڭزی یازارز: «رف یاپیلمسی بابنده».|Evet. Sonra isteğinizi yazarız: «Raf yapılması bâbında».
Osman Efendi|صوڭنه نه یازه‌جغز؟|Sonuna ne yazacağız?
Kemal Bey|«اول بابده امر و فرمان حضرت من‌له‌الامرڭدر.»|«Ol bâbda emr ü fermân hazret-i men-lehü'l-emrindir.»
Ali|یعنی امر، امر صاحبنڭدر.|Yani emir, emir sâhibinindir.
Kemal Bey|طوغرو. ایمضایه ده «بنده‌ی عثمان» قویارز.|Doğru. İmzâya da «Bende-i Osman» koyarız."""))],
esle=esle("""
عرضحال|ایستك یازیسی
معروض|عرض اولونان
چاكر|قول، خدمتكار
كمینه|اڭ آشاغی
فرمان|امر
مأمول|اومولان"""),
okuma=dict(baslik="عرضحال",baslikTr="Arzuhal",paragraflar=P("""
عرضحال بر شكایت، بر ایستك یا بر یڭلیشڭ دوزلمه‌سی ایچون اوست مقامه ویریلن یازیدر. اوقویوب یازمه بیلمینلر ایچون عرضحالجیلر یازاردی.|Arzuhâl bir şikâyet, bir istek ya bir yanlışın düzelmesi için üst makâma verilen yazıdır. Okuyup yazma bilmeyenler için arzuhâlciler yazardı.|Arzuhal bir şikâyet, bir istek ya da bir yanlışın düzelmesi için üst makama verilen yazıdır. Okuyup yazma bilmeyenler için arzuhalciler yazardı.
اسكی عرضحاللر «دولتلو عنایتلو مرحمتلو سلطانم حضرتلری صاغ اولسون» دعاسیله باشلاردی. صوكره «عرضحال قوللری بودر كه» دینیلیردی.|Eski arzuhâller «Devletlü inâyetlü merhametlü sultânım hazretleri sağ olsun» duâsıyla başlardı. Sonra «Arzuhâl-i kulları budur ki» denilirdi.|Eski arzuhaller «Devletli, lütufkâr, merhametli sultanım hazretleri sağ olsun» duasıyla başlardı. Sonra «Arzuhâl-i kulları budur ki» denirdi.
صوكره‌كی زمانده «معروض چاكر كمینه‌لریدر كه» یازیلدی. عرضحال «اول بابده امر و فرمان حضرت من‌له‌الامرڭدر» ایله بیتر، آلتنه «بنده‌ی» ایله ایمضا قونوردی.|Sonraki zamanda «Ma'rûz-ı çâker-i kemîneleridir ki» yazıldı. Arzuhâl «Ol bâbda emr ü fermân hazret-i men-lehü'l-emrindir» ile biter, altına «Bende-i» ile imzâ konurdu.|Sonraki zamanda «Ma'rûz-ı çâker-i kemîneleridir ki» yazıldı. Arzuhal «Ol bâbda emr ü fermân hazret-i men-lehü'l-emrindir» ile biter, altına «Bende-i» ile imza konurdu."""),
sorular=Q("""
عرضحال كیمه ویریلیر؟|Arzuhâl kime verilir?|اوست مقامه|بر دوسته|بر چوجوغه
یازی بیلمینلر ایچون كیم یازاردی؟|Yazı bilmeyenler için kim yazardı?|عرضحالجیلر|شاعرلر|معلملر
اسكی عرضحاللر نه ایله باشلاردی؟|Eski arzuhâller ne ile başlardı?|بر دعا ایله|بر شعر ایله|بر تاریخ ایله
صوكره‌كی باشلانغیچ هانكیسیدر؟|Sonraki başlangıç hangisidir?|معروض چاكر كمینه‌لریدر كه|عرضحال قوللری بودر كه|بنده‌ی
ایمضا نه ایله قونوردی؟|İmzâ ne ile konurdu?|بنده‌ی|سلطان|فرمان""")),
kur=kur("""
Kemal Bey bir arzuhâl yazdı.|كمال بك بر عرضحال یازدی.|مكتوب اوقودی
Arzuhâli vâliye takdîm etti.|عرضحالی والی‌یه تقدیم ایتدی.|سلطانه ملاحظه
Emir, emir sâhibinindir.|امر، امر صاحبنڭدر.|فرمان مخدوم
Bu bir nezâket kalıbıdır.|بو بر نزاكت قالبیدر.|عرضحال سوزیدر"""),
kelimeler=kelime("""
عرضحال|arzuhâl|dilekçe|isim|Arapça|ایستك یازیسی|istek yazısı|بر عرضحال یازدی.|Bir arzuhâl yazdı.|Bir dilekçe yazdı.|عرضحال عرضحالی عرضحالڭ
عنایت|inâyet|lütuf, yardım|isim|Arapça|ایولك، یاردیم|iyilik, yardım|الله‌ڭ عنایتیله.|Allah'ın inâyetiyle.|Allah'ın yardımıyla.|عنایت عنایتلو
مرحمت|merhamet|acıma|isim|Arapça|آجیمه|acıma|مرحمت ایدڭ.|Merhamet edin.||مرحمت مرحمتلو
سلطان|sultân|hükümdar|isim|Arapça|پادشاه|pâdişâh|سلطانم حضرتلری.|Sultânım hazretleri.|Sultanım hazretleri.|سلطان سلطانم
فرمان|fermân|emir, buyruk|isim|Farsça|امر|emir|امر و فرمان.|Emr ü fermân.|Emir ve buyruk.|فرمان
امر|emr|emir|isim|Arapça|بویروق|buyruk|امر صاحبی.|Emr sâhibi.|Emir sahibi.|امر
رجا|ricâ|dilek|isim|Arapça|دیلك|dilek|رجا ایدرم.|Ricâ ederim.||رجا
استدعا|istid'â|dilekçe, dileme|isim|Arapça|ایسته‌مه، دیله‌مه|isteme, dileme|استدعاسنی ویردی.|İstid'âsını verdi.|Dilekçesini verdi.|استدعا استدعاسنی
تقدیم|takdîm|sunma|isim|Arapça|اوڭه قویمه|öne koyma|عرضحالی تقدیم ایتدی.|Arzuhâli takdîm etti.|Dilekçeyi sundu.|تقدیم
ملاحظه|mülâhaza|düşünme, gözetme|isim|Arapça|دوشونمه|düşünme|ملاحظه بیورڭ.|Mülâhaza buyurun.|Düşünün, göz önüne alın.|ملاحظه
مأمول|me'mûl|umulan|sıfat|Arapça|اومولان|umulan|مأمول اولان بودر.|Me'mûl olan budur.|Umulan budur.|مأمول مأمولدر
مراجعت|mürâcaat|başvurma|isim|Arapça|باشوورمه|başvurma|مأمورلره مراجعت.|Me'mûrlara mürâcaat.|Memurlara başvurma.|مراجعت
كمینه|kemîne|en aşağı (kul)|sıfat|Farsça|اڭ آشاغی|en aşağı|كمینه قوللری.|Kemîne kulları.|En aşağı kulları.|كمینه كمینه‌لریدر
چاكر|çâker|kul, hizmetkâr|isim|Farsça|خدمتكار|hizmetkâr|چاكرڭز.|Çâkeriniz.|Kulunuz.|چاكر
معروض|ma'rûz|arz olunan|sıfat|Arapça|عرض اولونان|arz olunan|معروض چاكر.|Ma'rûz-ı çâker.|Kulun arzı.|معروض
كیفیت|keyfiyet|durum, nitelik|isim|Arapça|ناصللق|nasıllık|ایشڭ كیفیتی.|İşin keyfiyeti.|İşin durumu.|كیفیت كیفیتی كیفیتنی
اقتضا|iktizâ|gerekme|isim|Arapça|لازم اولمه|lâzım olma|اقتضا ایدن.|İktizâ eden.|Gereken.|اقتضا اقتضاسی اقتضاسنڭ
داعی|dâ'î|duacı|isim|Arapça|دعا ایدن|duâ eden|داعیڭز.|Dâ'îniz.|Duacınız.|داعی داعیڭز
صاحب|sâhib|sahip|isim|Arapça|ایه|iye|امر صاحبی.|Emr sâhibi.|Emir sahibi.|صاحب صاحبی
مخدوم|mahdûm|efendi; oğul|isim|Arapça|خدمت ایدیلن|hizmet edilen|مخدومم.|Mahdûmum.|Efendim.|مخدوم مخدومم"""),
hikaye=dict(baslik="بر عرضحال",baslikTr="Bir Arzuhal",paragraflar=P("""
حسنڭ باباسی عثمان افندی دكاننه بر رف یاپمق ایستیوردی. امّا مأمورلره مراجعت ایتمك و بر استدعا ویرمك لازمدی. بو ایشڭ كیفیتنی بیلمیوردی.|Hasanın babası Osman Efendi dükkânına bir raf yapmak istiyordu. Ammâ me'mûrlara mürâcaat etmek ve bir istid'â vermek lâzımdı. Bu işin keyfiyetini bilmiyordu.|Hasan'ın babası Osman Efendi dükkânına bir raf yapmak istiyordu. Ama memurlara başvurmak ve bir dilekçe vermek gerekiyordu. Bu işin nasıl olduğunu bilmiyordu.
كمال بكه كلدی: «رجا ایدرم، بڭا بر عرضحال یازڭز» دیدی. كمال بك: «باش اوستنه. بن اسكی بر كاتبم، هپ بو ایشی یاپدم» دیدی.|Kemal Beye geldi: «Ricâ ederim, bana bir arzuhâl yazınız» dedi. Kemal Bey: «Baş üstüne. Ben eski bir kâtibim, hep bu işi yaptım» dedi.|Kemal Bey'e geldi: «Rica ederim, bana bir dilekçe yazın» dedi. Kemal Bey: «Baş üstüne. Ben eski bir kâtibim, hep bu işi yaptım» dedi.
علی ده یانلرنده ایدی. كمال بك آڭلاتدی: «اسكیدن عرضحال بر دعا ایله باشلاردی: دولتلو عنایتلو مرحمتلو سلطانم حضرتلری صاغ اولسون. صوكره: عرضحال قوللری بودر كه.»|Ali de yanlarında idi. Kemal Bey anlattı: «Eskiden arzuhâl bir duâ ile başlardı: Devletlü inâyetlü merhametlü sultânım hazretleri sağ olsun. Sonra: Arzuhâl-i kulları budur ki.»|Ali de yanlarındaydı. Kemal Bey anlattı: «Eskiden arzuhal bir dua ile başlardı: Devletli, lütufkâr, merhametli sultanım hazretleri sağ olsun. Sonra: Arzuhâl-i kulları budur ki.»
«صوكره‌كی زمانده معروض چاكر كمینه‌لریدر كه یازیلدی. عرضحال صاحبی كندینی چاكر، كمینه، داعی دیه آڭاردی؛ مقابلنی ایسه مخدوم بیلیردی.»|«Sonraki zamanda ma'rûz-ı çâker-i kemîneleridir ki yazıldı. Arzuhâl sâhibi kendini çâker, kemîne, dâ'î diye anardı; mukâbilini ise mahdûm bilirdi.»|«Sonraki zamanda ma'rûz-ı çâker-i kemîneleridir ki yazıldı. Arzuhal sahibi kendini kul, en aşağı, duacı diye anardı; karşısındakini ise efendi bilirdi.»
«صوڭنه ده شو یازیلیردی: اول بابده امر و فرمان حضرت من‌له‌الامرڭدر. یعنی امر، امر صاحبنڭدر.»|«Sonuna da şu yazılırdı: Ol bâbda emr ü fermân hazret-i men-lehü'l-emrindir. Yani emir, emir sâhibinindir.»
كمال بك بوكونكی دیله یاقین بر عرضحال یازدی: «رف یاپیلمسی بابنده ملاحظه بیوریلمسی مأمولدر. اقتضاسنڭ ایفاسی رجا اولونور.»|Kemal Bey bugünkü dile yakın bir arzuhâl yazdı: «Raf yapılması bâbında mülâhaza buyurulması me'mûldür. İktizâsının îfâsı ricâ olunur.»|Kemal Bey bugünkü dile yakın bir dilekçe yazdı: «Raf yapılması hususunda göz önüne alınması umulur. Gereğinin yapılması rica olunur.»
عثمان افندی عرضحالی مأموره تقدیم ایتدی. بر هفته صوكره اذن كلدی. عثمان افندی: «الله‌ڭ عنایتی و مأمورڭ مرحمتیله» دیدی و كولدی.|Osman Efendi arzuhâli me'mûra takdîm etti. Bir hafta sonra izin geldi. Osman Efendi: «Allah'ın inâyeti ve me'mûrun merhametiyle» dedi ve güldü.|Osman Efendi dilekçeyi memura sundu. Bir hafta sonra izin geldi. Osman Efendi: «Allah'ın yardımı ve memurun merhametiyle» dedi ve güldü."""),
sorular=Q("""
عثمان افندی نه یاپمق ایستیوردی؟|Osman Efendi ne yapmak istiyordu?|دكاننه بر رف|بر مكتب|بر جامع
عرضحالی كیم یازدی؟|Arzuhâli kim yazdı?|كمال بك|علی|عثمان افندی
اسكی عرضحال نه ایله باشلاردی؟|Eski arzuhâl ne ile başlardı?|بر دعا ایله|بر تاریخ ایله|بر صایی ایله
عرضحال صاحبی كندینی ناصل آڭاردی؟|Arzuhâl sâhibi kendini nasıl anardı?|چاكر، كمینه، داعی|سلطان|مخدوم
امر و فرمان كیمڭدر؟|Emr ü fermân kimindir?|امر صاحبنڭ|عرضحالجینڭ|حسنڭ
عرضحال كیمه تقدیم ایدیلدی؟|Arzuhâl kime takdîm edildi?|مأموره|سلطانه|معلمه
اذن نه زمان كلدی؟|İzin ne zaman geldi?|بر هفته صوكره|بر ییل صوكره|همن"""),
ozet=dict(tr="Kemal Bey, Hasan'ın babası için bir arzuhal yazdı ve Ali'ye arzuhalin eski kalıplarını, bölümlerini anlattı; bir hafta sonra izin geldi.",parca="كمال بك عثمان افندی ایچون بر عرضحال یازدی.".split(),sahte=["مكتوب","اوقودی"])))
yaz(U)
