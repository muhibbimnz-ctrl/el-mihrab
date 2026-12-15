# Ünite 27 (Bölüm III, 5) — İsm-i Fâil ve İsm-i Mef'ûl (sülâsî).
# Kaynaklar: İÜ AUZEF «Osmanlı Türkçesi» 5. ünite: sülâsî ism-i fâil فاعل vezninde — ظالم zâlim, جاهل câhil, قاتل kâtil, خائن hâin,
#  فاسق fâsık, حافظ hâfız, مالك mâlik, كاتب kâtib; ism-i mef'ûl مفعول vezninde — معمور ma'mûr, معصوم ma'sûm, محكوم mahkûm,
#  مظلوم mazlûm, متروك metrûk, مكتوب mektûb, مطلوب matlûb, مأیوس me'yûs. Ankara açık ders 40370 (AÖF, A. İslamoğlu): ism-i fâil işi yapan,
#  ism-i mef'ûl işten etkilenen. Mezid bâbların fâil/mef'ûlü 28. ünitede. Metinler özgün.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
U=dict(id="u-27",
giris=dict(baslik="Yapan ve Yapılan",cumleler=C("""
كاتب یازان، مكتوب یازیلان دیمكدر.|Kâtib yazan, mektûb yazılan demektir.
یاپانی كوسترن كلمه‌یه اسم فاعل دینیر.|Yapanı gösteren kelimeye ism-i fâil denir.
اسم فاعل فاعل وزننده‌در: عاقل، جاهل.|İsm-i fâil fâil veznindedir: âkıl, câhil.
یاپیلانی كوسترن كلمه‌یه اسم مفعول دینیر.|Yapılanı gösteren kelimeye ism-i mef'ûl denir.
اسم مفعول مفعول وزننده‌در: معلوم، مجهول.|İsm-i mef'ûl mef'ûl veznindedir: ma'lûm, mechûl.
علی بوكون باباسنڭ دكاننده بو كلمه‌لری بولدی.|Ali bugün babasının dükkânında bu kelimeleri buldu.""")),
gramer=dict(baslik="İsm-i Fâil ve İsm-i Mef'ûl",
aciklama="<p><b>İsm-i fâil</b> işi yapanı gösterir. Üç harfli kökten <span class='fa'>فاعل</span> vezniyle yapılır: birinci kök harften sonra bir <b>elif</b> gelir. <span class='fa'>ك ت ب</span> → <span class='fa'>كاتب</span> kâtib (yazan), <span class='fa'>ع ق ل</span> → <span class='fa'>عاقل</span> âkıl (akıllı), <span class='fa'>ح ف ظ</span> → <span class='fa'>حافظ</span> hâfız (koruyan, ezberleyen).</p><p><b>İsm-i mef'ûl</b> işten etkileneni, yapılanı gösterir. <span class='fa'>مفعول</span> vezniyle yapılır: başa <b>mim</b>, son harften önce <b>vav</b> gelir. <span class='fa'>كتب</span> → <span class='fa'>مكتوب</span> mektûb (yazılmış), <span class='fa'>علم</span> → <span class='fa'>معلوم</span> ma'lûm (bilinen), <span class='fa'>ظلم</span> → <span class='fa'>مظلوم</span> mazlûm (zulme uğrayan).</p><p>Aynı kökten ikisini birden çıkarabilirsin: <span class='fa'>ظالم</span> zulmeden, <span class='fa'>مظلوم</span> zulme uğrayan; <span class='fa'>طالب</span> isteyen, <span class='fa'>مطلوب</span> istenen.</p>",
tablolar=[dict(baslik="Bir kökten iki kelime",satirlar=[["Kök","İsm-i fâil (فاعل)","İsm-i mef'ûl (مفعول)"],["ك ت ب","كاتب kâtib","مكتوب mektûb"],["ظ ل م","ظالم zâlim","مظلوم mazlûm"],["ط ل ب","طالب tâlib","مطلوب matlûb"],["ع ل م","عالم âlim","معلوم ma'lûm"],["ح ك م","حاكم hâkim","محكوم mahkûm"]])],
kartBaslik="Yeni bilgiler (dokun, dinle)",
kartlar=[["فاعل","yapan","fâil"],["مفعول","yapılan","mef'ûl"],["ظالم","zulmeden","zâlim"],["مظلوم","zulme uğrayan","mazlûm"],["طالب","isteyen","tâlib"],["مطلوب","istenen","matlûb"]],
notlar=["<b>Tanıma yolu:</b> İkinci harfi elif olan üç harfli kalıp çoğu zaman ism-i fâildir; başında mim, sonundan önce vav olan kalıp çoğu zaman ism-i mef'ûldür.","<b>Anlam kayması:</b> Bazı ism-i fâiller Türkçede sıfat ya da isim olmuştur: <span class='fa'>حاضر</span> hazır, <span class='fa'>تاجر</span> tüccar."],
ornekler=C("""
ظالم|zâlim|
جاهل|câhil|
حافظ|hâfız|
مالك|mâlik|
عاقل|âkıl|
مطلوب|matlûb|
معلوم|ma'lûm|
مجهول|mechûl|
مظلوم|mazlûm|
مشهور|meşhur|""")),
bosluk=bosluk("""
یازان كیمسه‌یه ___ دینیر.|كاتب|مكتوب|كتاب|Yazan kimseye kâtib denir.
یازیلان شیئه ___ دینیر.|مكتوب|كاتب|كتب|Yazılan şeye mektûb denir.
ظلم ایدن ___ در.|ظالم|مظلوم|ظلم|Zulmeden zâlimdir.
ظلمه اوغرایان ___ در.|مظلوم|ظالم|ظلام|Zulme uğrayan mazlûmdur.
بو كتابڭ مؤلفی ___ در، كیم اولدیغی بیلینمز.|مجهول|معلوم|مشهور|Bu kitabın müellifi mechûldür, kim olduğu bilinmez.
بو كتاب هركسڭ بیلدیكی ___ بر كتابدر.|مشهور|مجهول|مظلوم|Bu kitap herkesin bildiği meşhur bir kitaptır.
درسده هركس ___ ایدی، كیمسه اكسیك دكلدی.|حاضر|غائب|حافظ|Derste herkes hâzır idi, kimse eksik değildi.
حسن بوكون ___ ، مكتبه كلمدی.|غائب|حاضر|شاهد|Hasan bugün gâib, mektebe gelmedi."""),
secim=secim("""
عاقل|معقول|Akıllı olan, işi yapan: فاعل vezni.|«Âkıl» (akıllı) hangisi?
معلوم|عالم|Bilinen, işten etkilenen: مفعول vezni.|«Ma'lûm» (bilinen) hangisi?
مالك|مملوك|Sahip olan: فاعل vezni.|«Mâlik» (sahip) hangisi?
محبوب|حابب|Sevilen: مفعول vezni.|«Mahbûb» (sevilen) hangisi?
شاهد|مشهود|Gören, şahitlik eden: فاعل vezni.|«Şâhid» hangisi?
مقبول|قابل|Kabul edilen: مفعول vezni.|«Makbûl» hangisi?
تاجر|متجور|Ticaret yapan: فاعل vezni.|«Tâcir» hangisi?
موجود|واجد|Bulunan, var olan: مفعول vezni.|«Mevcûd» hangisi?"""),
diyaloglar=[dict(baslik="Sahafta Bir Liste",durum="Ahmed Efendi'nin dükkânına bir tüccar gelmiş; Ali yanında.",kisiler={"Tâcir":3,"Ahmed Efendi":4,"Ali":1},satirlar=D("""
Tâcir|افندی، بن بر تاجرم. بو لیسته‌ده مطلوب كتابلر وار.|Efendi, ben bir tâcirim. Bu listede matlûb kitaplar var.|Efendi, ben bir tüccarım. Bu listede istenen kitaplar var.
Ahmed Efendi|باقه‌لم. بو كتاب موجود، شو یوق.|Bakalım. Bu kitap mevcûd, şu yok.|Bakalım. Bu kitap var, şu yok.
Tâcir|بو اوچنجی كتابڭ مؤلفی معلوم می؟|Bu üçüncü kitabın müellifi ma'lûm mu?|Bu üçüncü kitabın yazarı biliniyor mu?
Ahmed Efendi|خیر، مجهولدر. امّا كتاب مشهوردر.|Hayır, mechûldür. Ammâ kitap meşhurdur.|Hayır, bilinmiyor. Ama kitap ünlüdür.
Ali|بابا، مطلوب یعنی ایستنن می؟|Baba, matlûb yani istenen mi?
Ahmed Efendi|اوت اوغلم. طالب ایستیندر، مطلوب ایستنندر.|Evet oğlum. Tâlib isteyendir, matlûb istenendir.
Ali|اویله ایسه بو تاجر بر طالبدر!|Öyle ise bu tâcir bir tâlibdir!
Tâcir|اوت، بن كتاب طالبی‌یم.|Evet, ben kitap tâlibiyim.|Evet, ben kitap isteklisiyim.
Ahmed Efendi|بو كتاب عالملر آراسنده چوق مقبولدر.|Bu kitap âlimler arasında çok makbûldür.|Bu kitap âlimler arasında çok beğenilir.
Tâcir|پك ایو، آلیرم. محبوب بر كتاب اولمالی.|Pek iyi, alırım. Mahbûb bir kitap olmalı.|Pekâlâ, alırım. Sevilen bir kitap olmalı.
Ali|بابا، كتابی بن صاره‌یم می؟|Baba, kitabı ben sarayım mı?
Ahmed Efendi|اوت، صار و تاجر افندی‌یه ویر.|Evet, sar ve Tâcir Efendi'ye ver."""))],
esle=esle("""
كاتب|یازان
مكتوب|یازیلان
طالب|ایستین
مطلوب|ایستنن
حاضر|بوراده اولان
غائب|بوراده اولمایان"""),
okuma=dict(baslik="یاپان و یاپیلان",baslikTr="Yapan ve Yapılan",paragraflar=P("""
عربیده ایشی یاپانی كوسترن كلمه‌یه اسم فاعل دینیر. بو كلمه‌لر فاعل وزننده‌در: كاتب، عاقل، جاهل، حافظ، مالك.|Arabîde işi yapanı gösteren kelimeye ism-i fâil denir. Bu kelimeler fâil veznindedir: kâtib, âkıl, câhil, hâfız, mâlik.|Arapçada işi yapanı gösteren kelimeye ism-i fâil denir. Bu kelimeler fâil veznindedir: kâtib, âkıl, câhil, hâfız, mâlik.
ایشدن اثرلنن، یاپیلان شیئی كوسترن كلمه‌یه اسم مفعول دینیر. بونلر مفعول وزننده‌در: مكتوب، معلوم، مجهول، مظلوم.|İşten etkilenen, yapılan şeyi gösteren kelimeye ism-i mef'ûl denir. Bunlar mef'ûl veznindedir: mektûb, ma'lûm, mechûl, mazlûm.
بر كوكدن ایكیسی ده چیقار: ظالم ظلم ایدن، مظلوم ظلمه اوغرایاندر. طالب ایستین، مطلوب ایستنندر.|Bir kökten ikisi de çıkar: zâlim zulm eden, mazlûm zulme uğrayandır. Tâlib isteyen, matlûb istenendir."""),
sorular=Q("""
ایشی یاپانی كوسترن كلمه‌یه نه دینیر؟|İşi yapanı gösteren kelimeye ne denir?|اسم فاعل|اسم مفعول|مصدر
اسم مفعول هانكی وزنده‌در؟|İsm-i mef'ûl hangi veznindedir?|مفعول|فاعل|فعل
عاقل هانكیسیدر؟|Âkıl hangisidir?|اسم فاعل|اسم مفعول|مصدر
مظلوم نه دیمكدر؟|Mazlûm ne demektir?|ظلمه اوغرایان|ظلم ایدن|ظلم
مطلوب نه دیمكدر؟|Matlûb ne demektir?|ایستنن|ایستین|ایستك""")),
kur=kur("""
Kâtib yazan demektir.|كاتب یازان دیمكدر.|مكتوب یازیلان
Bu kitap meşhurdur.|بو كتاب مشهوردر.|مجهول شو
Hasan bugün gâibdir.|حسن بوكون غائبدر.|حاضر یارین
Zâlim zulmeden, mazlûm zulme uğrayandır.|ظالم ظلم ایدن، مظلوم ظلمه اوغرایاندر.|طالب مطلوب"""),
kelimeler=kelime("""
ظالم|zâlim|zulmeden|sıfat|Arapça|ظلم ایدن|zulmeden|ظالم بر حاكم.|Zâlim bir hâkim.|Zulmeden bir yönetici.|ظالم ظالمه
جاهل|câhil|bilgisiz|sıfat|Arapça|بیلمین|bilmeyen|جاهل قالمه، اوقو.|Câhil kalma, oku.|Bilgisiz kalma, oku.|جاهل
حافظ|hâfız|koruyan; Kur'an'ı ezberleyen|isim|Arapça|ازبرلین، قورویان|ezberleyen, koruyan|اوغلی حافظ اولدی.|Oğlu hâfız oldu.||حافظ
مالك|mâlik|sahip|isim|Arapça|صاحب اولان|sahip olan|دكانڭ مالكی كیم؟|Dükkânın mâliki kim?|Dükkânın sahibi kim?|مالك مالكی
عاقل|âkıl|akıllı|sıfat|Arapça|عقللی|akıllı|عاقل بر چوجوق.|Âkıl bir çocuk.|Akıllı bir çocuk.|عاقل
ناظر|nâzır|bakan|isim|Arapça|باقان|bakan|پنجره دڭزه ناظردر.|Pencere denize nâzırdır.|Pencere denize bakar.|ناظر ناظردر
حاضر|hâzır|hazır, burada olan|sıfat|Arapça|بوراده اولان|burada olan|هركس حاضر ایدی.|Herkes hâzır idi.|Herkes hazırdı.|حاضر
غائب|gâib|yok, kayıp|sıfat|Arapça|بوراده اولمایان|burada olmayan|حسن بوكون غائبدر.|Hasan bugün gâibdir.|Hasan bugün yok.|غائب غائبدر
شاهد|şâhid|tanık|isim|Arapça|كورن، شهادت ایدن|gören, şahadet eden|بو ایشه بن شاهدم.|Bu işe ben şâhidim.|Bu işe ben tanığım.|شاهد شاهدم
تاجر|tâcir|tüccar|isim|Arapça|آلیش ویریش ایدن|alış veriş eden|بر تاجر دكانه كلدی.|Bir tâcir dükkâna geldi.|Bir tüccar dükkâna geldi.|تاجر تاجرم
طالب|tâlib|isteyen, istekli|isim|Arapça|ایستین|isteyen|كتاب طالبی‌یم.|Kitap tâlibiyim.|Kitap isteklisiyim.|طالب طالبدر طالبی‌یم
مطلوب|matlûb|istenen|sıfat|Arapça|ایستنن|istenen|مطلوب كتابلر.|Matlûb kitaplar.|İstenen kitaplar.|مطلوب
معلوم|ma'lûm|bilinen|sıfat|Arapça|بیلینن|bilinen|بو ایش معلومدر.|Bu iş ma'lûmdur.|Bu iş bilinir.|معلوم
مجهول|mechûl|bilinmeyen|sıfat|Arapça|بیلینمین|bilinmeyen|مؤلفی مجهولدر.|Müellifi mechûldür.|Yazarı bilinmiyor.|مجهول مجهولدر
مظلوم|mazlûm|zulme uğrayan|sıfat|Arapça|ظلمه اوغرایان|zulme uğrayan|مظلومه یاردیم ایت.|Mazlûma yardım et.||مظلوم مظلومه
معصوم|ma'sûm|suçsuz|sıfat|Arapça|صوچسز|suçsuz|معصوم بر چوجوق.|Ma'sûm bir çocuk.|Suçsuz bir çocuk.|معصوم
مشهور|meşhur|ünlü|sıfat|Arapça|هركسڭ بیلدیكی|herkesin bildiği|مشهور بر كتاب.|Meşhur bir kitap.|Ünlü bir kitap.|مشهور مشهوردر
مقبول|makbûl|beğenilen|sıfat|Arapça|قبول ایدیلن|kabul edilen|عالملر آراسنده مقبولدر.|Âlimler arasında makbûldür.|Âlimler arasında beğenilir.|مقبول مقبولدر
محبوب|mahbûb|sevilen|sıfat|Arapça|سویلن|sevilen|محبوب بر خواجه.|Mahbûb bir hoca.|Sevilen bir hoca.|محبوب
موجود|mevcûd|var, bulunan|sıfat|Arapça|بولونان|bulunan|بو كتاب موجود.|Bu kitap mevcûd.|Bu kitap var.|موجود"""),
hikaye=dict(baslik="مطلوب كتابلر",baslikTr="İstenen Kitaplar",paragraflar=P("""
بوكون مكتبده خواجه افندی ایكی وزن یازدی: فاعل و مفعول. «فاعل یاپانی، مفعول یاپیلانی كوستریر» دیدی. حسن غائب ایدی؛ علی ایسه حاضر ایدی.|Bugün mektepte Hoca Efendi iki vezin yazdı: fâil ve mef'ûl. «Fâil yapanı, mef'ûl yapılanı gösterir» dedi. Hasan gâib idi; Ali ise hâzır idi.|Bugün okulda Hoca Efendi iki vezin yazdı: fâil ve mef'ûl. «Fâil yapanı, mef'ûl yapılanı gösterir» dedi. Hasan yoktu; Ali ise oradaydı.
«عاقل، جاهل، حافظ، مالك، ناظر، شاهد فاعل وزننده‌در. معلوم، مجهول، معصوم، محبوب مفعول وزننده‌در.»|«Âkıl, câhil, hâfız, mâlik, nâzır, şâhid fâil veznindedir. Ma'lûm, mechûl, ma'sûm, mahbûb mef'ûl veznindedir.»
«ظالم ظلم ایدر؛ مظلوم ظلمه اوغرار. بر كوكدن ایكی معنا!» علی بونی دفترینه یازدی.|«Zâlim zulm eder; mazlûm zulme uğrar. Bir kökten iki mânâ!» Ali bunu defterine yazdı.|«Zâlim zulmeder; mazlûm zulme uğrar. Bir kökten iki anlam!» Ali bunu defterine yazdı.
اوكله‌دن صوكره علی باباسنڭ دكاننه كیتدی. دكانه بر تاجر كلدی و النده‌كی لیسته‌یی كوستردی: «بونلر مطلوب كتابلردر.»|Öğleden sonra Ali babasının dükkânına gitti. Dükkâna bir tâcir geldi ve elindeki listeyi gösterdi: «Bunlar matlûb kitaplardır.»|Öğleden sonra Ali babasının dükkânına gitti. Dükkâna bir tüccar geldi ve elindeki listeyi gösterdi: «Bunlar istenen kitaplardır.»
احمد افندی رفلره باقدی: «ایكیسی موجود. اوچنجیسنڭ مؤلفی مجهول، امّا كتاب مشهوردر و عالملر آراسنده مقبولدر.»|Ahmed Efendi raflara baktı: «İkisi mevcûd. Üçüncüsünün müellifi mechûl, ammâ kitap meşhurdur ve âlimler arasında makbûldür.»|Ahmed Efendi raflara baktı: «İkisi var. Üçüncüsünün yazarı bilinmiyor ama kitap ünlüdür ve âlimler arasında beğenilir.»
علی كولومسه‌دی: «بابا، بو تاجر بر طالبدر؛ كتابلر ده مطلوبدر!» تاجر كولدی: «اوت، بن كتاب طالبی‌یم.»|Ali gülümsedi: «Baba, bu tâcir bir tâlibdir; kitaplar da matlûbdur!» Tâcir güldü: «Evet, ben kitap tâlibiyim.»|Ali gülümsedi: «Baba, bu tüccar bir istekli; kitaplar da isteniyor!» Tüccar güldü: «Evet, ben kitap isteklisiyim.»
آقشام علی حسنه مكتوب یازدی: «بوكون غائب ایدڭ. سڭا فاعل ایله مفعولی آڭلاته‌یم.» بو مكتوب ایكیسنڭ آراسنده محبوب بر خاطره اولدی.|Akşam Ali Hasan'a mektûb yazdı: «Bugün gâib idin. Sana fâil ile mef'ûlü anlatayım.» Bu mektûb ikisinin arasında mahbûb bir hâtıra oldu.|Akşam Ali Hasan'a mektup yazdı: «Bugün yoktun. Sana fâil ile mef'ûlü anlatayım.» Bu mektup ikisinin arasında sevilen bir hatıra oldu."""),
sorular=Q("""
بوكون مكتبده كیم غائب ایدی؟|Bugün mektepte kim gâib idi?|حسن|علی|خواجه افندی
فاعل نه‌یی كوستریر؟|Fâil neyi gösterir?|یاپانی|یاپیلانی|ایش آدینی
مظلوم نه‌یه اوغرار؟|Mazlûm neye uğrar?|ظلمه|علمه|صبره
دكانه كیم كلدی؟|Dükkâna kim geldi?|بر تاجر|بر حافظ|بر شاهد
اوچنجی كتابڭ مؤلفی ناصلدر؟|Üçüncü kitabın müellifi nasıldır?|مجهول|معلوم|مشهور
علی تاجره نه دیدی؟|Ali tâcire ne dedi?|طالب|مطلوب|ظالم
آقشام علی حسنه نه یازدی؟|Akşam Ali Hasan'a ne yazdı?|مكتوب|كتاب|لیسته"""),
ozet=dict(tr="Ali mektepte ism-i fâil ve ism-i mef'ûlü öğrendi; dükkânda bir tüccarın matlûb kitaplarını gördü, akşam gâib olan Hasan'a mektup yazdı.",parca="علی حسنه فاعل ایله مفعولی آڭلاتدی.".split(),sahte=["مطلوب","تاجر"])))
yaz(U)
