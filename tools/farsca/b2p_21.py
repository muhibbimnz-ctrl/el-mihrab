# B2+ Ünite 21 — Edebî Sanatlar (Farsça belâgat terimleri: علم بیان / علم بدیع; تشبیه، سجع، جناس، تضاد (طباق)، مراعات نظیر (تناسب)، تلمیح، ایهام، واج~آرایی; sanatı bulma ve adlandırma kalıpları «در این بیت … به کار رفته است»، «میان … و … تضاد هست»)
# Kaynak kontrolü (örnek metinler doğrudan kaynaktan alındı, hepsi 1929 öncesi):
#   Sa'dî, Gülistan, Dîbâce: «منّت خدای را عزّ و جلّ که طاعتش موجب قربت است و به شکر اندرش مزید نعمت. هر نفسی که فرو می~رود ممدّ حیات است و چون برمی~آید مفرّح ذات»;
#     «هر عیب که سلطان بپسندد هنر است»; «عمر برف است و آفتاب تموز» (ganjoor p=41293; fa.wikisource کلیات سعدی/گلستان/دیباچه).
#   Hâfız, gazel 184 (Kazvînî–Ganî): «آسمان بار امانت نتوانست کشید / قرعهٔ کار به نام من دیوانه زدند» — Ahzâb 33/72 emanet âyetine telmih (fa.wikisource دیوان حافظ/دوش دیدم…; wikishia «آیه امانت»; ensani 35762).
#   Hâfız, gazel 407: «مزرع سبز فلک دیدم و داس مه نو / یادم از کشتهٔ خویش آمد و هنگام درو» — gökyüzü yeşil tarlaya, hilal oraka benzetilmiştir (ganjoor p=2536; fa.wikisource; setare 12314 Şerh-i Celâlî'ye dayanarak).
#   «ز سم ستوران…» beyti Firdevsî'ye nispeti bu oturumda doğrulanamadığı için kullanılmadı (kontrol edilecek).
#   Hikâye ve kişiler kurgudur.
# Çalıştır: python3 tools/farsca/b2p_21.py  →  data/farsca-ders/b2p-21.json   ("~" = yarım boşluk)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from denetle import yaz

U = {
"id": "b2p-21",
"giris": {"baslik": "Sözün Süsü", "cumleler": [
 ["«عمر برف است و آفتاب تموز» تشبیه است.", "«Omr barf ast va âftâb-e Tamuz» taşbih ast.", "«Ömür kardır, temmuz güneşi de» bir teşbihtir."],
 ["میان «فرو می~رود» و «برمی~آید» تضاد هست.", "Miyân-e «foru miravad» va «bar-miâyad» tazâd hast.", "«İner» ile «çıkar» arasında tezat var."],
 ["«حیات» و «ذات» در این جمله سجع دارند.", "«Hayât» va «zât» dar in comle sac' dârand.", "Bu cümlede «hayât» ile «zât» seci yapar."],
 ["حافظ در این بیت به آیهٔ امانت تلمیح دارد.", "Hâfez dar in beyt be âye-ye amânat talmih dârad.", "Hâfız bu beyitte emanet âyetine telmih yapıyor."],
 ["مزرع، داس، کشته و درو مراعات نظیرند.", "Mazra', dâs, keşte va derow morâ'ât-e nazir-and.", "Tarla, orak, ekin ve hasat tenasüp oluşturur."],
 ["آرایه~های بدیع، سخن را آهنگین می~کنند.", "Ârâyehâ-ye badi', soḫan râ âhangin mikonand.", "Bedî sanatları sözü ahenkli kılar."]]},
"gramer": {
 "baslik": "Belâgatın Farsça Adları",
 "aciklama": "Fars belâgatı Arap belâgatının üç dalını kullanır: <span class='fa'>معانی</span>, <span class='fa'>بیان</span> (teşbih, istiare, mecaz, kinaye) ve <span class='fa'>بدیع</span> (söz süsleri). Terimlerin çoğu Türkçede de aynıdır; ama Farsça ders kitapları bunlara genel olarak <span class='fa'>آرایه~های ادبی</span> (edebî süsler) der.<br><br><b>1. تشبیه:</b> Dört öğe: <span class='fa'>مشبّه، مشبّهٌ~به، وجه شبه، ادات تشبیه</span>. Edatsız ve vech-i şebehsiz olana <span class='fa'>تشبیه بلیغ</span> denir: <span class='fa'>عمر برف است</span> (Gülistan).<br><b>2. سجع:</b> Nesirde cümle sonlarının kafiyelenmesi: <span class='fa'>… ممدّ حیات است و … مفرّح ذات</span>. Böyle nesre <span class='fa'>نثر مسجّع</span> denir.<br><b>3. جناس:</b> Yazılışı ya da söylenişi benzer, anlamı farklı kelimeler: <span class='fa'>شیر</span> (aslan / süt), <span class='fa'>گور</span> (yaban eşeği / mezar).<br><b>4. تضاد (طباق):</b> Zıt anlamlıları bir araya getirme: <span class='fa'>عیب / هنر</span>, <span class='fa'>فرو رفتن / برآمدن</span>.<br><b>5. مراعات نظیر (تناسب):</b> Aynı alandan kelimeleri bir araya getirme: <span class='fa'>مزرع، داس، کشته، درو</span>.<br><b>6. تلمیح:</b> Bir âyete, hadise, kıssaya ya da meşhur olaya işaret: Hâfız'ın «bâr-ı emânet»i Ahzâb 72'ye işaret eder.<br><b>7. ایهام:</b> Bir kelimenin iki anlama aynı anda gelmesi (Türk belâgatında «tevriye/iham»).<br><b>8. واج~آرایی:</b> Bir sesin tekrarıyla ahenk (aliterasyon).<br><b>Kalıplar:</b> <span class='fa'>در این بیت … به کار رفته است</span>; <span class='fa'>میان «…» و «…» … هست</span>; <span class='fa'>… به … تشبیه شده است</span>; <span class='fa'>… به … تلمیح دارد</span>.",
 "tablolar": [
  {"baslik": "Örnekleriyle sanatlar", "satirlar": [
   ["Sanat", "Örnek", "Kaynak"],
   ["تشبیه بلیغ", "عمر برف است و آفتاب تموز", "گلستان، دیباچه"],
   ["سجع", "ممدّ حیات است … مفرّح ذات", "گلستان، دیباچه"],
   ["تضاد", "هر عیب که سلطان بپسندد هنر است", "گلستان، دیباچه"],
   ["تلمیح", "آسمان بار امانت نتوانست کشید", "حافظ، غزل ۱۸۴"],
   ["مراعات نظیر", "مزرع سبز فلک … داس مه نو … درو", "حافظ، غزل ۴۰۷"]],
   "renk": ["o", "", ""]},
  {"baslik": "Teşbihin dört öğesi: «عمر برف است»", "satirlar": [
   ["Öğe", "Farsça", "Bu örnekte"],
   ["benzeyen", "مشبّه", "عمر"],
   ["kendisine benzetilen", "مشبّه~به", "برف"],
   ["benzerlik yönü", "وجه شبه", "(gizli) زود آب شدن"],
   ["benzetme edatı", "ادات تشبیه", "(yok)"]],
   "renk": ["o", "", ""]}],
 "kartBaslik": "Sanatların Adları (dokun, dinle)",
 "kartlar": [
  ["تشبیه", "teşbih", "تشبیه"],
  ["سجع", "seci", "سجع"],
  ["جناس", "cinas", "جناس"],
  ["تضاد", "tezat", "تضاد"],
  ["مراعات نظیر", "tenasüp", "مراعات نظیر"],
  ["تلمیح", "telmih", "تلمیح"],
  ["ایهام", "iham, tevriye", "ایهام"]],
 "notlar": [
  "<b>Arap belâgatıyla bağ:</b> Bu terimlerin hepsi Arap belâgatından gelir. Farsça ders kitapları <span class='fa'>طباق</span> yerine çoğunlukla <span class='fa'>تضاد</span>, <span class='fa'>تناسب</span> yerine <span class='fa'>مراعات نظیر</span> der; <span class='fa'>تورية</span> karşılığı <span class='fa'>ایهام</span>'dır.",
  "<b>Gülistan'ın ilk satırları:</b> Sa'dî'nin dîbâcesi seci, tezat ve teşbihle örülmüştür: <span class='fa'>هر نفسی که فرو می~رود ممدّ حیات است و چون برمی~آید مفرّح ذات</span> — «içeri çekilen her nefes hayatı uzatır, dışarı çıkınca ruha ferahlık verir». Burada hem seci (<span class='fa'>حیات / ذات</span>) hem tezat (<span class='fa'>فرو می~رود / برمی~آید</span>) vardır.",
  "<b>Tevriye uyarısı:</b> Bir beyitte <span class='fa'>ایهام</span> olup olmadığı şârihler arasında tartışmalı olabilir; derste kesin örnek olarak yalnız kaynakta açıkça gösterilen sanatlar verilmiştir."],
 "ornekler": [
  ["در این بیت تشبیه به کار رفته است: آسمان به مزرعه تشبیه شده است.", "Dar in beyt taşbih be kâr rafte ast: âsemân be mazra'e taşbih şode ast.", "Bu beyitte teşbih kullanılmış: gökyüzü tarlaya benzetilmiş."],
  ["هلال ماه نو در شعر حافظ به داس تشبیه شده است.", "Helâl-e mâh-e now dar şe'r-e Hâfez be dâs taşbih şode ast.", "Hâfız'ın şiirinde yeni ayın hilali oraka benzetilmiş."],
  ["گلستان نمونهٔ کامل نثر مسجّع است.", "Golestân nemune-ye kâmel-e nasr-e mosajja' ast.", "Gülistan secili nesrin mükemmel örneğidir."],
  ["«شیر» در این جمله جناس دارد: هم حیوان است هم نوشیدنی.", "«Şir» dar in comle jenâs dârad: ham heyvân ast ham nuşidani.", "Bu cümlede «şîr» cinaslı: hem hayvan hem içecek."],
  ["میان «عیب» و «هنر» تضاد هست.", "Miyân-e «eyb» va «honar» tazâd hast.", "«Ayıp» ile «hüner» arasında tezat var."],
  ["شاعر با تلمیح به داستان یوسف، صبر را ستوده است.", "Şâ'er bâ talmih be dâstân-e Yusof, sabr râ sotude ast.", "Şair Yusuf kıssasına telmihle sabrı övmüş."],
  ["کشاورزان در تابستان گندم را درو می~کنند.", "Keşâvarzân dar tâbestân gandom râ derow mikonand.", "Çiftçiler yazın buğdayı biçer."],
  ["خوشه~های گندم زیر آفتاب تموز طلایی شدند.", "Ḫuşehâ-ye gandom zir-e âftâb-e Tamuz talâyi şodand.", "Buğday başakları temmuz güneşinde altın rengine döndü."],
  ["تکرار صدای «س» در این مصراع، واج~آرایی است.", "Tekrâr-e sedâ-ye «sin» dar in mesrâ', vâj-ârâyi ast.", "Bu mısrada «s» sesinin tekrarı aliterasyondur."],
  ["سخن آهنگین زودتر در یاد می~ماند.", "Soḫan-e âhangin zudtar dar yâd mimânad.", "Ahenkli söz daha çabuk akılda kalır."]]},
"bosluk": [
 {"s": "«عمر برف است» نوعی ___ است.", "c": ["تشبیه", "تلمیح", "جناس"], "d": 0, "tr": "«Ömür kardır» bir tür teşbihtir."},
 {"s": "میان «فرو رفتن» و «برآمدن» ___ هست.", "c": ["تضاد", "سجع", "تشبیه"], "d": 0, "tr": "«İnmek» ile «çıkmak» arasında tezat var."},
 {"s": "هماهنگی «حیات» و «ذات» در پایان جمله~ها ___ است.", "c": ["سجع", "ایهام", "تلمیح"], "d": 0, "tr": "Cümle sonlarında «hayât» ile «zât»ın uyumu secidir."},
 {"s": "اشاره به آیه یا داستانی مشهور را ___ می~گویند.", "c": ["تلمیح", "تضاد", "واج~آرایی"], "d": 0, "tr": "Bir âyete ya da meşhur bir kıssaya işarete telmih denir."},
 {"s": "مزرع، داس و درو با هم ___ دارند.", "c": ["مراعات نظیر", "تضاد", "جناس"], "d": 0, "tr": "Tarla, orak ve hasat tenasüp oluşturur."},
 {"s": "در شعر حافظ، هلال ماه نو به ___ تشبیه شده است.", "c": ["داس", "خوشه", "تموز"], "d": 0, "tr": "Hâfız'ın şiirinde yeni ay hilali oraka benzetilmiş."},
 {"s": "دو کلمهٔ هم~شکل با دو معنای متفاوت، ___ دارند.", "c": ["جناس", "سجع", "تشبیه"], "d": 0, "tr": "Aynı biçimli, iki farklı anlamlı iki kelime cinas yapar."},
 {"s": "گلستان سعدی نمونهٔ نثر ___ است.", "c": ["مسجّع", "آزاد", "سپید"], "d": 0, "tr": "Sa'dî'nin Gülistan'ı secili nesir örneğidir."}],
"secim": [
 {"c": ["عمر برف است: تشبیه بلیغ", "عمر برف است: تلمیح"], "d": 0, "neden": "Edatsız, vech-i şebehsiz teşbih"},
 {"c": ["عیب / هنر: تضاد", "عیب / هنر: جناس"], "d": 0, "neden": "Zıt anlam"},
 {"c": ["حیات / ذات: سجع", "حیات / ذات: تضاد"], "d": 0, "neden": "Nesirde son kafiyesi"},
 {"c": ["بار امانت: تلمیح به آیهٔ امانت", "بار امانت: واج~آرایی"], "d": 0, "neden": "Ahzâb 72'ye işaret"},
 {"c": ["مزرع، داس، درو: مراعات نظیر", "مزرع، داس، درو: تضاد"], "d": 0, "neden": "Aynı alandan kelimeler"},
 {"c": ["… به داس تشبیه شده است.", "… را داس تشبیه کرده شد."], "d": 0, "neden": "… به … تشبیه شدن"},
 {"c": ["در این بیت تلمیح به کار رفته است.", "در این بیت تلمیح را کار رفت."], "d": 0, "neden": "به کار رفتن"},
 {"c": ["شیر (aslan/süt): جناس", "شیر (aslan/süt): سجع"], "d": 0, "neden": "Aynı yazılış, farklı anlam"}],
"diyaloglar": [
 {"baslik": "Sunum Hazırlığı (Emre ve Kerimî Hoca)", "durum": "Emre, Kerimî Hoca'nın dersinde Gülistan'ın dîbâcesindeki edebî sanatlar üzerine sunum yapacak.",
  "kisiler": {"Emre": 3, "Kerimî Hoca": 1}, "satirlar": [
  ["Emre", "استاد، این آرایه~ها در ترکی هم هست: تشبیه، تضاد، تلمیح… حتی اسم~ها یکی است!", "Ostâd, in ârâyehâ dar torki ham hast: taşbih, tazâd, talmih… hattâ esmhâ yeki ast!", "Hocam, bu sanatlar Türkçede de var: teşbih, tezat, telmih… adlar bile aynı!"],
  ["Kerimî Hoca", "چون هر دو از بلاغت عربی گرفته~ایم. علم بیان و علم بدیع.", "Çon har do az belâqat-e arabi gerefte-im. Elm-e bayân va elm-e badi'.", "Çünkü ikimiz de Arap belâgatından aldık. Beyân ilmi ve bedî ilmi."],
  ["Emre", "سطر اول گلستان را انتخاب کرده~ام: «هر نفسی که فرو می~رود ممدّ حیات است…»", "Satr-e avval-e Golestân râ entehâb karde-am: «Har nafasi ke foru miravad momedd-e hayât ast…»", "Gülistan'ın ilk satırını seçtim: «İçeri çekilen her nefes hayatı uzatır…»"],
  ["Kerimî Hoca", "انتخاب خوبی است. چه آرایه~هایی در آن می~بینی؟", "Entehâb-e ḫubi ast. Çe ârâyehâyi dar ân mibini?", "İyi bir seçim. Onda hangi sanatları görüyorsun?"],
  ["Emre", "سجع میان «حیات» و «ذات»، و تضاد میان «فرو می~رود» و «برمی~آید».", "Sac' miyân-e «hayât» va «zât», va tazâd miyân-e «foru miravad» va «bar-miâyad».", "«Hayât» ile «zât» arasında seci, «iner» ile «çıkar» arasında tezat."],
  ["Kerimî Hoca", "آفرین. و جملهٔ اول؟ «طاعتش موجب قربت است و به شکر اندرش مزید نعمت»؟", "Âfarin. Va comle-ye avval? «Tâ'ataş mucab-e qorbat ast va be şokr andaraş mazid-e ne'mat»?", "Aferin. Ya ilk cümle? «İtaati yakınlık sebebi, şükrü de nimetin artışıdır»?"],
  ["Emre", "«قربت» و «نعمت» هم سجع دارند!", "«Qorbat» va «ne'mat» ham sac' dârand!", "«Kurbet» ile «nimet» de seci yapıyor!"],
  ["Kerimî Hoca", "درست. حالا یک بیت از حافظ هم بیاور تا تلمیح را نشان دهی.", "Dorost. Hâlâ yek beyt az Hâfez ham biyâvar tâ talmih râ neşân dahi.", "Doğru. Şimdi telmihi göstermek için Hâfız'dan da bir beyit getir."],
  ["Emre", "«آسمان بار امانت نتوانست کشید / قرعهٔ کار به نام من دیوانه زدند».", "«Âsemân bâr-e amânat natavânest keşid / qor'e-ye kâr be nâm-e man-e divâne zadand».", "«Gök emanet yükünü taşıyamadı / iş kurası benim gibi bir divanenin adına çekildi»."],
  ["Kerimî Hoca", "و تلمیح به کجاست؟", "Va talmih be kocâst?", "Peki telmih nereye?"],
  ["Emre", "به آیهٔ ۷۲ سورهٔ احزاب: امانت بر آسمان~ها و زمین و کوه~ها عرضه شد و انسان آن را پذیرفت.", "Be âye-ye haftâd-o do-ye sure-ye Ahzâb: amânat bar âsemânhâ va zamin va kuhhâ arze şod va ensân ân râ pazireft.", "Ahzâb sûresi 72. âyete: Emanet göklere, yere ve dağlara arz edildi ve insan onu yüklendi."],
  ["Kerimî Hoca", "عالی است. دانشجوی ترک، بلاغت فارسی را با قرآن توضیح می~دهد!", "Âli ast. Dâneşcu-ye tork, belâqat-e fârsi râ bâ Qor'ân towzih midahad!", "Harika. Türk öğrenci Fars belâgatını Kur'an'la açıklıyor!"],
  ["Emre", "در ترکیه هم در درس بلاغت، همین آیه را برای تلمیح مثال می~زنند.", "Dar Torkiye ham dar dars-e belâqat, hamin âye râ barâ-ye talmih mesâl mizanand.", "Türkiye'de de belâgat dersinde telmih için bu tür âyet örnekleri verilir."],
  ["Kerimî Hoca", "پس سه زبان، یک بلاغت. این خودش موضوع یک مقاله است!", "Pas se zabân, yek belâqat. In ḫodaş mowzu'-e yek maqâle ast!", "Demek üç dil, tek belâgat. Bu başlı başına bir makale konusu!"]]},
 {"baslik": "Kantinde (Emre ve Bâbek)", "durum": "Bâbek, Emre'nin sunumunu dinlemiş; kantinde gündelik dilde de sanatlar var mı diye şakalaşıyorlar.",
  "kisiler": {"Emre": 3, "Bâbek": 1}, "satirlar": [
  ["Bâbek", "امره، ارائه~ات عالی بود. ولی این آرایه~ها فقط مال کتاب~های قدیمی است، نه؟", "Emre, erâ'e-at âli bud. Vali in ârâyehâ faqat mâl-e ketâbhâ-ye qadimi ast, na?", "Emre, sunumun harikaydı. Ama bu sanatlar sadece eski kitaplara ait, değil mi?"],
  ["Emre", "نه! همین الان تو گفتی «عالی بود»؛ اغراق است!", "Na! Hamin alân to gofti «âli bud»; eqrâq ast!", "Hayır! Az önce sen «harikaydı» dedin; mübalağa!"],
  ["Bâbek", "(می~خندد) اغراق نبود، حقیقت بود! خب، یک مثال دیگر.", "(Mi-ḫandad) Eqrâq nabud, haqiqat bud! Ḫob, yek mesâl-e digar.", "(Güler) Mübalağa değildi, gerçekti! Peki, başka bir örnek."],
  ["Emre", "وقتی مادرت می~گوید «این بچه شیر است»، یعنی چه؟", "Vaqti mâdarat miguyad «in baççe şir ast», ya'ni çe?", "Annen «Bu çocuk şir» dediğinde ne demek istiyor?"],
  ["Bâbek", "یعنی شجاع است. شیرِ جنگل!", "Ya'ni şojâ' ast. Şir-e jangal!", "Yani cesur. Ormanın aslanı!"],
  ["Emre", "ولی اگر بچه کوچک باشد و گریه کند، شاید یعنی «شیر می~خواهد»! این جناس است.", "Vali agar baççe kuçek bâşad va gerye konad, şâyad ya'ni «şir miḫâhad»! In jenâs ast.", "Ama çocuk küçükse ve ağlıyorsa belki «süt istiyor» demektir! Bu cinas."],
  ["Bâbek", "پس من هر روز شاعرم و خبر نداشتم!", "Pas man har ruz şâ'eram va ḫabar nadâştam!", "Demek ben her gün şairmişim de haberim yokmuş!"],
  ["Emre", "تبلیغات هم پر از سجع است. شعار مغازهٔ سر کوچه را یادت هست؟", "Tabliqât ham por az sac' ast. Şo'âr-e maqâze-ye sar-e kuçe râ yâdat hast?", "Reklamlar da seciyle dolu. Sokak başındaki dükkânın sloganını hatırlıyor musun?"],
  ["Bâbek", "«نان تازه، به اندازه»! راست می~گویی، آهنگین است.", "«Nân-e tâze, be andâze»! Râst miguyi, âhangin ast.", "«Taze ekmek, kararınca»! Doğru söylüyorsun, ahenkli."],
  ["Emre", "سعدی هفتصد سال پیش همین کار را کرد، فقط زیباتر.", "Sa'di haftsad sâl piş hamin kâr râ kard, faqat zibâtar.", "Sa'dî yedi yüz yıl önce aynısını yaptı, sadece daha güzel."],
  ["Bâbek", "یعنی نانوای محله شاگرد سعدی است؟", "Ya'ni nânvâ-ye mahalle şâgerd-e Sa'di ast?", "Yani mahallenin fırıncısı Sa'dî'nin öğrencisi mi?"],
  ["Emre", "همهٔ ما شاگرد سعدی هستیم؛ بعضی~ها خودشان نمی~دانند!", "Hame-ye mâ şâgerd-e Sa'di hastim; ba'zihâ ḫodeşân nemidânand!", "Hepimiz Sa'dî'nin öğrencisiyiz; bazıları kendisi bilmiyor!"],
  ["Bâbek", "این جمله هم تضاد داشت؟", "In comle ham tazâd dâşt?", "Bu cümlede de tezat var mıydı?"],
  ["Emre", "نه، فقط حقیقت داشت!", "Na, faqat haqiqat dâşt!", "Hayır, sadece gerçek vardı!"]]}],
"esle": [
 ["teşbih", "تشبیه"],
 ["seci", "سجع"],
 ["tezat", "تضاد"],
 ["tenasüp", "مراعات نظیر"],
 ["telmih", "تلمیح"],
 ["cinas", "جناس"]],
"okuma": {"baslik": "سه زبان، یک بلاغت", "baslikTr": "Üç Dil, Tek Belâgat", "paragraflar": [
 ["بلاغت فارسی از بلاغت عربی جان گرفته است. ادیبان ایرانی همان سه شاخهٔ معانی، بیان و بدیع را پذیرفتند و با شعر و نثر فارسی پرورش دادند. در علم بیان از تشبیه و استعاره و کنایه سخن می~گویند و در علم بدیع از آرایه~هایی مانند سجع، جناس، تضاد، مراعات نظیر، تلمیح و ایهام. بسیاری از این اصطلاحات در ترکی عثمانی و امروز هم با همان نام~ها به کار می~روند؛ برای همین، دانشجوی ترک در کلاس بلاغت فارسی خود را غریبه حس نمی~کند.",
  "Fars belâgatı Arap belâgatından can almıştır. İranlı edipler meânî, beyân ve bedî'den oluşan aynı üç dalı benimsediler ve Fars şiir ve nesriyle geliştirdiler. Beyân ilminde teşbih, istiare ve kinayeden; bedî ilminde ise seci, cinas, tezat, tenasüp, telmih ve iham gibi sanatlardan söz edilir. Bu terimlerin çoğu Osmanlı Türkçesinde ve bugün de aynı adlarla kullanılır; bu yüzden Türk öğrenci Fars belâgatı dersinde kendini yabancı hissetmez."],
 ["بهترین نمونهٔ نثر مسجّع فارسی، دیباچهٔ گلستان سعدی است. نخستین جمله~هایش چنین است: «منّت خدای را عزّ و جلّ که طاعتش موجب قربت است و به شکر اندرش مزید نعمت. هر نفسی که فرو می~رود ممدّ حیات است و چون برمی~آید مفرّح ذات.» در این دو جمله، «قربت» و «نعمت» و نیز «حیات» و «ذات» سجع دارند، و میان «فرو می~رود» و «برمی~آید» تضاد هست. کمی بعد، سعدی عمر را به برف و زمان را به آفتاب تموز تشبیه می~کند: «عمر برف است و آفتاب تموز.»",
  "Fars secili nesrinin en güzel örneği Sa'dî'nin Gülistan'ının dîbâcesidir. İlk cümleleri şöyledir: «Azîz ve celîl olan Allah'a minnet ki itaati yakınlık sebebi, şükrü nimetin artışıdır. İçeri çekilen her nefes hayatı uzatır, dışarı çıkınca ruha ferahlık verir.» Bu iki cümlede «kurbet» ile «nimet», «hayât» ile «zât» seci yapar; «iner» ile «çıkar» arasında da tezat vardır. Biraz sonra Sa'dî ömrü kara, zamanı temmuz güneşine benzetir: «Ömür kardır, temmuz güneşi de.»"],
 ["حافظ نیز استاد این آرایه~هاست. در غزلی می~گوید: «مزرع سبز فلک دیدم و داس مه نو / یادم از کشتهٔ خویش آمد و هنگام درو». شارحان گفته~اند که آسمان به کشتزار سبز و هلال ماه نو به داس تشبیه شده است، و واژه~های مزرع و داس و کشته و درو با هم مراعات نظیر دارند. در غزلی دیگر می~گوید: «آسمان بار امانت نتوانست کشید»؛ و این تلمیحی است به آیهٔ ۷۲ سورهٔ احزاب که در آن امانت بر آسمان~ها و زمین و کوه~ها عرضه شد و انسان آن را بر دوش گرفت.",
  "Hâfız da bu sanatların ustasıdır. Bir gazelinde şöyle der: «Göğün yeşil tarlasını ve yeni ayın orağını gördüm / Kendi ektiklerim ve hasat zamanı aklıma geldi.» Şârihler gökyüzünün yeşil tarlaya, yeni ay hilalinin oraka benzetildiğini, tarla, orak, ekin ve hasat kelimelerinin birlikte tenasüp oluşturduğunu söylemiştir. Başka bir gazelinde «Gök emanet yükünü taşıyamadı» der; bu, emanetin göklere, yere ve dağlara arz edildiği ve insanın onu yüklendiği Ahzâb sûresi 72. âyete bir telmihtir."]],
 "sorular": [
  {"s": "بلاغت فارسی چه سه شاخه~ای دارد؟", "tr": "Fars belâgatının üç dalı nedir?", "c": ["معانی، بیان و بدیع", "نحو، صرف و لغت", "وزن، قافیه و ردیف"], "d": 0},
  {"s": "در دیباچهٔ گلستان، کدام دو کلمه سجع دارند؟", "tr": "Gülistan dîbâcesinde hangi iki kelime seci yapar?", "c": ["حیات و ذات", "خدا و طاعت", "نفس و شکر"], "d": 0},
  {"s": "سعدی عمر را به چه تشبیه می~کند؟", "tr": "Sa'dî ömrü neye benzetir?", "c": ["برف", "دریا", "کوه"], "d": 0},
  {"s": "در بیت حافظ، هلال ماه نو به چه تشبیه شده است؟", "tr": "Hâfız'ın beytinde yeni ay hilali neye benzetilmiştir?", "c": ["داس", "کمان", "خوشه"], "d": 0},
  {"s": "«آسمان بار امانت نتوانست کشید» به کدام آیه تلمیح دارد؟", "tr": "«Gök emanet yükünü taşıyamadı» hangi âyete telmihtir?", "c": ["احزاب ۷۲", "بقره ۲۵۵", "نساء ۵۸"], "d": 0}]},
"kur": [
 {"tr": "Gökyüzü tarlaya benzetilmiş.", "parca": ["آسمان", "به مزرعه", "تشبیه", "شده است."], "sahte": ["تلمیح", "را مزرعه"]},
 {"tr": "«Ayıp» ile «hüner» arasında tezat var.", "parca": ["میان «عیب»", "و «هنر»", "تضاد", "هست."], "sahte": ["سجع", "از «عیب»"]},
 {"tr": "Bu beyitte telmih kullanılmış.", "parca": ["در این بیت", "تلمیح", "به کار", "رفته است."], "sahte": ["را کار", "کرده است."]},
 {"tr": "Gülistan secili nesrin örneğidir.", "parca": ["گلستان", "نمونهٔ", "نثر مسجّع", "است."], "sahte": ["شعر سپید", "نیست."]}],
"kelimeler": [
 {"k": "تشبیه", "ok": "taşbih", "t": "isim", "tr": "teşbih, benzetme", "tanim": "مانند کردن چیزی به چیز دیگر در صفتی مشترک.", "tanimTr": "Bir şeyi ortak bir özellikte başka bir şeye benzetme.", "ornek": "شاعر چشم را به نرگس تشبیه کرده است.", "ornekOk": "Şâ'er çeşm râ be narges taşbih karde ast.", "ornekTr": "Şair gözü nergise benzetmiş."},
 {"k": "سجع", "ok": "sac'", "t": "isim", "tr": "seci", "tanim": "هماهنگی پایان جمله~های نثر در حروف یا وزن.", "tanimTr": "Nesir cümlelerinin sonlarının ses ya da vezince uyumu.", "ornek": "نثر گلستان پر از سجع است.", "ornekOk": "Nasr-e Golestân por az sac' ast.", "ornekTr": "Gülistan'ın nesri seciyle dolu."},
 {"k": "مسجّع", "ok": "mosajja'", "t": "sıfat", "tr": "secili", "tanim": "دارای سجع.", "tanimTr": "Secisi olan.", "ornek": "منشیان قدیم نامه~ها را مسجّع می~نوشتند.", "ornekOk": "Monşiyân-e qadim nâmehâ râ mosajja' minaveştand.", "ornekTr": "Eski münşiler mektupları secili yazarlardı."},
 {"k": "جناس", "ok": "jenâs", "t": "isim", "tr": "cinas", "tanim": "آوردن دو کلمهٔ هم~شکل یا هم~آوا با معنای متفاوت.", "tanimTr": "Aynı biçimli ya da sesli, farklı anlamlı iki kelimeyi kullanma.", "ornek": "در این بیت میان دو «گور» جناس هست.", "ornekOk": "Dar in beyt miyân-e do «gur» jenâs hast.", "ornekTr": "Bu beyitte iki «gûr» arasında cinas var."},
 {"k": "تضاد", "ok": "tazâd", "t": "isim", "tr": "tezat, karşıtlık", "tanim": "آوردن دو کلمه با معنای مخالف؛ همچنین ناسازگاری.", "tanimTr": "Zıt anlamlı iki kelimeyi kullanma; ayrıca uyumsuzluk.", "ornek": "میان حرف و عمل او تضاد بود.", "ornekOk": "Miyân-e harf va amal-e u tazâd bud.", "ornekTr": "Sözüyle işi arasında çelişki vardı."},
 {"k": "مراعات نظیر", "ok": "morâ'ât-e nazir", "t": "isim", "tr": "tenasüp", "tanim": "آوردن کلمه~هایی که با هم تناسب دارند، مانند گل و بلبل و باغ.", "tanimTr": "Gül, bülbül ve bahçe gibi birbiriyle uyumlu kelimeleri bir arada kullanma.", "ornek": "«ماه، ستاره، آسمان» در این بیت مراعات نظیر دارند.", "ornekOk": "«Mâh, setâre, âsemân» dar in beyt morâ'ât-e nazir dârand.", "ornekTr": "Bu beyitte «ay, yıldız, gök» tenasüp oluşturur."},
 {"k": "تلمیح", "ok": "talmih", "t": "isim", "tr": "telmih", "tanim": "اشاره به آیه، حدیث، داستان یا رویدادی مشهور در سخن.", "tanimTr": "Sözde bir âyete, hadise, kıssaya ya da meşhur bir olaya işaret etme.", "ornek": "شعرش پر از تلمیح به داستان~های شاهنامه است.", "ornekOk": "Şe'raş por az talmih be dâstânhâ-ye Şâhnâme ast.", "ornekTr": "Şiiri Şehnâme hikâyelerine telmihlerle dolu.", "bicim": ["تلمیح", "تلمیحی"]},
 {"k": "ایهام", "ok": "ihâm", "t": "isim", "tr": "iham, tevriye", "tanim": "آوردن کلمه~ای که دو معنا دارد و هر دو معنا در ذهن خواننده می~آید.", "tanimTr": "İki anlamı olan ve iki anlamı da okurun aklına gelen bir kelimeyi kullanma.", "ornek": "حافظ استاد ایهام است.", "ornekOk": "Hâfez ostâd-e ihâm ast.", "ornekTr": "Hâfız iham ustasıdır."},
 {"k": "آرایه", "ok": "ârâye", "t": "isim", "tr": "süs; edebî sanat", "tanim": "آنچه چیزی را زیبا می~کند؛ در ادبیات، صنعتی که سخن را زیبا می~کند.", "tanimTr": "Bir şeyi güzelleştiren şey; edebiyatta sözü güzelleştiren sanat.", "ornek": "این متن آرایه~های ادبی زیادی دارد.", "ornekOk": "In matn ârâyehâ-ye adabi-ye ziyâdi dârad.", "ornekTr": "Bu metinde çok edebî sanat var.", "bicim": ["آرایه", "آرایه~ها", "آرایه~های", "آرایه~هایی"]},
 {"k": "بدیع", "ok": "badi'", "t": "isim/sıfat", "tr": "bedî; yeni, eşsiz", "tanim": "علم زیبایی~های لفظی و معنوی سخن؛ همچنین تازه و بی~مانند.", "tanimTr": "Sözün lafzî ve manevi güzellikleri ilmi; ayrıca yeni ve eşsiz.", "ornek": "معمار طرحی بدیع برای مسجد کشید.", "ornekOk": "Me'mâr tarhi badi' barâ-ye masjed keşid.", "ornekTr": "Mimar cami için eşsiz bir tasarım çizdi."},
 {"k": "بیان", "ok": "bayân", "t": "isim", "tr": "anlatım; beyân ilmi", "tanim": "گفتن و شرح دادن؛ در بلاغت، علم تشبیه و استعاره و کنایه.", "tanimTr": "Söyleme ve açıklama; belâgatta teşbih, istiare ve kinaye ilmi.", "ornek": "بیان او ساده و روشن است.", "ornekOk": "Bayân-e u sâde va rowşan ast.", "ornekTr": "Anlatımı sade ve açık."},
 {"k": "صنعت", "ok": "san'at", "t": "isim", "tr": "sanat (edebî); sanayi", "tanim": "در ادبیات، آرایه~ای که سخن را زیبا می~کند؛ همچنین کارخانه~ها و تولید.", "tanimTr": "Edebiyatta sözü güzelleştiren sanat; ayrıca fabrikalar ve üretim.", "ornek": "صنعت خودروسازی در این شهر رشد کرده است.", "ornekOk": "San'at-e ḫodrosâzi dar in şahr roşd karde ast.", "ornekTr": "Bu şehirde otomotiv sanayii büyüdü.", "bicim": ["صنعت", "صنعتِ", "صنایع", "صنعتی"]},
 {"k": "تموز", "ok": "Tamuz", "t": "isim", "tr": "temmuz", "tanim": "نام ماه گرم تابستان در تقویم سریانی؛ کنایه از گرمای شدید.", "tanimTr": "Süryani takviminde sıcak yaz ayının adı; şiddetli sıcağı da anlatır.", "ornek": "آفتاب تموز بر بیابان می~تابید.", "ornekOk": "Âftâb-e Tamuz bar biyâbân mitâbid.", "ornekTr": "Temmuz güneşi çölün üzerinde parlıyordu."},
 {"k": "داس", "ok": "dâs", "t": "isim", "tr": "orak", "tanim": "ابزاری با تیغهٔ خمیده برای بریدن گندم و علف.", "tanimTr": "Buğday ve ot biçmek için eğri ağızlı alet.", "ornek": "پدربزرگ با داس علف~ها را برید.", "ornekOk": "Pedarbozorg bâ dâs alafhâ râ borid.", "ornekTr": "Dede otları orakla biçti.", "bicim": ["داس", "داسِ"]},
 {"k": "درو", "ok": "derow", "t": "isim", "tr": "hasat, biçme", "tanim": "بریدن و جمع کردن گندم و جو در پایان فصل.", "tanimTr": "Mevsim sonunda buğday ve arpayı biçip toplama.", "ornek": "هنگام درو همه اهل ده کمک می~کنند.", "ornekOk": "Hengâm-e derow hame ahl-e deh komak mikonand.", "ornekTr": "Hasat vaktinde bütün köylüler yardım eder."},
 {"k": "فلک", "ok": "falak", "t": "isim", "tr": "gök, felek", "tanim": "آسمان؛ در شعر، گاهی روزگار و سرنوشت.", "tanimTr": "Gökyüzü; şiirde bazen zaman ve kader.", "ornek": "فلک با او یار نبود.", "ornekOk": "Falak bâ u yâr nabud.", "ornekTr": "Felek ona yâr olmadı."},
 {"k": "خوشه", "ok": "ḫuşe", "t": "isim", "tr": "başak; salkım", "tanim": "دسته~ای از دانه~ها یا میوه~های کوچک که به یک ساقه بسته~اند.", "tanimTr": "Bir sapa bağlı tane ya da küçük meyve topluluğu.", "ornek": "یک خوشه انگور از درخت چید.", "ornekOk": "Yek ḫuşe angur az deraḫt çid.", "ornekTr": "Asmadan bir salkım üzüm kopardı.", "bicim": ["خوشه", "خوشه~ها", "خوشه~های"]},
 {"k": "هلال", "ok": "helâl", "t": "isim", "tr": "hilal", "tanim": "ماه باریک و خمیده در شب~های اول یا آخر ماه قمری.", "tanimTr": "Kamerî ayın ilk ya da son gecelerindeki ince, eğri ay.", "ornek": "مردم برای دیدن هلال ماه رمضان به بام رفتند.", "ornekOk": "Mardom barâ-ye didan-e helâl-e mâh-e Ramazân be bâm raftand.", "ornekTr": "İnsanlar ramazan hilalini görmek için dama çıktı."},
 {"k": "آهنگین", "ok": "âhangin", "t": "sıfat", "tr": "ahenkli", "tanim": "دارای آهنگ و موسیقی دلنشین.", "tanimTr": "Hoş bir ahengi ve musikisi olan.", "ornek": "صدای او آرام و آهنگین بود.", "ornekOk": "Sedâ-ye u ârâm va âhangin bud.", "ornekTr": "Sesi sakin ve ahenkliydi."},
 {"k": "واج", "ok": "vâj", "t": "isim", "tr": "ses birimi, fonem", "tanim": "کوچک~ترین واحد صوتی زبان که معنا را تغییر می~دهد.", "tanimTr": "Dilin anlamı değiştiren en küçük ses birimi.", "ornek": "در فارسی واج «ژ» کمتر به کار می~رود.", "ornekOk": "Dar fârsi vâj-e «je» kamtar be kâr miravad.", "ornekTr": "Farsçada «j» sesi daha az kullanılır.", "bicim": ["واج", "واج~آرایی"]}],
"hikaye": {"baslik": "ارائهٔ امره", "baslikTr": "Emre'nin Sunumu", "paragraflar": [
 ["استاد کریمی به هر دانشجو یک متن کلاسیک داد تا آرایه~های ادبی آن را در کلاس ارائه کند. سهم امره دیباچهٔ گلستان بود. امره اول ترسید؛ نثر سعدی پر از کلمه~های عربی بود. اما وقتی شروع به خواندن کرد، چیز عجیبی دید: اسم~های این آرایه~ها را از دبیرستان در ترکیه می~شناخت؛ تشبیه، تضاد، تلمیح، سجع. فقط تلفظشان کمی فرق داشت.",
  "Kerimî Hoca her öğrenciye sınıfta edebî sanatlarını sunması için klasik bir metin verdi. Emre'nin payına Gülistan'ın dîbâcesi düştü. Emre önce korktu; Sa'dî'nin nesri Arapça kelimelerle doluydu. Ama okumaya başlayınca tuhaf bir şey gördü: Bu sanatların adlarını Türkiye'deki liseden tanıyordu; teşbih, tezat, telmih, seci. Sadece söylenişleri biraz farklıydı."],
 ["شب، امره جملهٔ اول را بارها با صدای بلند خواند: «منّت خدای را عزّ و جلّ که طاعتش موجب قربت است و به شکر اندرش مزید نعمت.» گوشش آهنگی شنید: «قربت» و «نعمت». بعد جملهٔ دوم: «هر نفسی که فرو می~رود ممدّ حیات است و چون برمی~آید مفرّح ذات.» باز همان موسیقی: «حیات» و «ذات». فهمید که این همان سجع است و این نثر را «مسجّع» می~گویند؛ نثری که مثل شعر آهنگین است. حتی تکرار واج «ت» در «قربت» و «نعمت» گوشش را نوازش می~داد.",
  "Gece Emre ilk cümleyi defalarca yüksek sesle okudu: «Azîz ve celîl olan Allah'a minnet ki itaati yakınlık sebebi, şükrü nimetin artışıdır.» Kulağı bir ahenk duydu: «kurbet» ve «nimet». Sonra ikinci cümle: «İçeri çekilen her nefes hayatı uzatır, dışarı çıkınca ruha ferahlık verir.» Yine aynı musiki: «hayât» ve «zât». Bunun seci olduğunu ve böyle nesre «secili» dendiğini anladı; şiir gibi ahenkli bir nesir. «Kurbet» ve «nimet»teki «t» sesinin tekrarı bile kulağını okşuyordu."],
 ["در همان جمله، تضادی هم دید: نفس «فرو می~رود» و «برمی~آید». سعدی با دو حرکت ساده، کل زندگی را نشان داده بود. کمی جلوتر، جملهٔ کوتاهی پیدا کرد: «عمر برف است و آفتاب تموز.» امره در دفترش نوشت: «تشبیه بلیغ: نه ادات دارد، نه وجه شبه. خواننده خودش می~فهمد که عمر مثل برف زیر آفتاب تابستان آب می~شود.» این جمله تمام شب در ذهنش ماند.",
  "Aynı cümlede bir tezat da gördü: Nefes «iner» ve «çıkar». Sa'dî iki basit hareketle bütün hayatı göstermişti. Biraz ileride kısa bir cümle buldu: «Ömür kardır, temmuz güneşi de.» Emre defterine şunu yazdı: «Teşbih-i belîğ: ne edatı var ne vech-i şebehi. Okur ömrün yaz güneşi altında kar gibi eridiğini kendisi anlar.» Bu cümle bütün gece aklından çıkmadı."],
 ["استاد گفته بود یک نمونه از شعر هم بیاورند. امره سراغ دیوان حافظ رفت و به بیتی رسید که سپیده بارها برایش خوانده بود: «آسمان بار امانت نتوانست کشید / قرعهٔ کار به نام من دیوانه زدند.» یادش آمد که این بیت به آیهٔ ۷۲ سورهٔ احزاب اشاره دارد؛ امانتی که آسمان~ها و زمین و کوه~ها نپذیرفتند و انسان پذیرفت. پس این تلمیح بود؛ شاعر با یک مصراع، خواننده را به قرآن می~برد.",
  "Hoca şiirden de bir örnek getirmelerini söylemişti. Emre Hâfız divanına yöneldi ve Sepîde'nin ona defalarca okuduğu bir beyte ulaştı: «Gök emanet yükünü taşıyamadı / iş kurası benim gibi bir divanenin adına çekildi.» Bu beytin Ahzâb sûresi 72. âyete işaret ettiğini hatırladı; göklerin, yerin ve dağların kabul etmediği, insanın kabul ettiği emanet. Demek bu bir telmihti; şair tek bir mısrayla okuru Kur'an'a götürüyordu."],
 ["بیت دیگری هم انتخاب کرد: «مزرع سبز فلک دیدم و داس مه نو / یادم از کشتهٔ خویش آمد و هنگام درو.» در شرح دیوان خواند که آسمان به کشتزار سبز و هلال ماه نو به داس تشبیه شده است. اما چیز دیگری هم دید: مزرع، داس، کشته، درو؛ همه از دنیای کشاورزی بودند. این مراعات نظیر بود. امره به یاد خوشه~های گندم در روستای حاجی ابراهیم افتاد و لبخند زد.",
  "Bir beyit daha seçti: «Göğün yeşil tarlasını ve yeni ayın orağını gördüm / Kendi ektiklerim ve hasat zamanı aklıma geldi.» Divan şerhinde gökyüzünün yeşil tarlaya, yeni ay hilalinin oraka benzetildiğini okudu. Ama bir şey daha gördü: tarla, orak, ekin, hasat; hepsi tarım dünyasındandı. Bu tenasüptü. Emre Hacı İbrahim'in köyündeki buğday başaklarını hatırlayıp gülümsedi."],
 ["روز ارائه، امره روی تخته جدولی کشید: در یک ستون اسم آرایه به فارسی، در ستون دیگر به ترکی، و در ستون سوم مثال. وقتی به جناس رسید، مثالی از زندگی روزمره زد: «شیر» که هم حیوان جنگل است و هم نوشیدنی. کلاس خندید. بعد گفت: «ما در ترکیه این~ها را از بلاغت عربی گرفته~ایم و شما هم. پس سه زبان داریم و یک بلاغت.» او توضیح داد که در علم بیان از تشبیه سخن می~گویند و در علم بدیع از سجع و تضاد و تلمیح؛ هر کدام صنعتی است که سخن را زیباتر می~کند. استاد سر تکان داد و یادداشتی برداشت.",
  "Sunum günü Emre tahtaya bir tablo çizdi: bir sütunda sanatın Farsça adı, diğerinde Türkçesi, üçüncüde örnek. Cinasa gelince gündelik hayattan bir örnek verdi: hem orman hayvanı hem içecek olan «şîr». Sınıf güldü. Sonra şöyle dedi: «Biz Türkiye'de bunları Arap belâgatından aldık, siz de. Demek üç dilimiz ve tek bir belâgatımız var.» Beyân ilminde teşbihten, bedî ilminde ise seci, tezat ve telmihten söz edildiğini; her birinin sözü güzelleştiren bir sanat olduğunu açıkladı. Hoca başını salladı ve bir not aldı."],
 ["بعد از کلاس، استاد کریمی امره را صدا زد. گفت: «ارائه~ات خوب بود، ولی یک نکته: در ایهام دقیق باش. گاهی شارحان دربارهٔ ایهام یک بیت با هم اختلاف دارند. هر وقت مطمئن نیستی، بگو «به نظر بعضی از شارحان».» امره سر تکان داد. این همان درسی بود که سارا در روزنامه به او داده بود: هر ادعا، یک منبع.",
  "Dersten sonra Kerimî Hoca Emre'yi çağırdı. «Sunumun iyiydi, ama bir nokta: İhamda dikkatli ol. Şârihler bazen bir beyitteki iham konusunda anlaşamazlar. Emin olmadığın her zaman «bazı şârihlere göre» de» dedi. Emre başını salladı. Bu, Sara'nın gazetede ona verdiği dersin aynısıydı: Her iddiaya bir kaynak."],
 ["آن شب، امره در دفترش نوشت: «امروز فهمیدم آرایه~ها فقط زینت نیستند. سجع، سخن را آهنگین می~کند تا در یاد بماند؛ تشبیه، چیزی دور را نزدیک می~کند؛ تلمیح، یک بیت را به هزار سال فرهنگ وصل می~کند.» بعد اضافه کرد: «و تضاد؟ تضاد یعنی اینکه من، غریبه~ای از آن سوی مرز، در کلاس بلاغت فارسی احساس می~کنم در خانه~ام.»",
  "O gece Emre defterine şunu yazdı: «Bugün sanatların yalnızca süs olmadığını anladım. Seci, sözü akılda kalsın diye ahenkli kılar; teşbih, uzak bir şeyi yakınlaştırır; telmih, bir beyti bin yıllık kültüre bağlar.» Sonra ekledi: «Ya tezat? Tezat, sınırın öte yanından gelen bir yabancı olarak Fars belâgatı dersinde kendimi evimde hissetmem.»"]],
 "sorular": [
  {"s": "سهم امره در ارائه چه متنی بود؟", "tr": "Sunumda Emre'nin payına hangi metin düştü?", "c": ["دیباچهٔ گلستان", "شاهنامه", "مثنوی"], "d": 0},
  {"s": "امره در جملهٔ اول کدام سجع را شنید؟", "tr": "Emre ilk cümlede hangi seciyi duydu?", "c": ["قربت و نعمت", "عیب و هنر", "داس و درو"], "d": 0},
  {"s": "«عمر برف است و آفتاب تموز» چه نوع تشبیهی است؟", "tr": "«Ömür kardır, temmuz güneşi de» ne tür bir teşbihtir?", "c": ["تشبیه بلیغ", "تشبیه مفصل", "اصلاً تشبیه نیست"], "d": 0},
  {"s": "بیت «آسمان بار امانت…» به کدام آیه اشاره دارد؟", "tr": "«Gök emanet yükünü…» beyti hangi âyete işaret eder?", "c": ["آیهٔ ۷۲ سورهٔ احزاب", "آیهٔ ۲ سورهٔ مائده", "آیهٔ ۶ سورهٔ حجرات"], "d": 0},
  {"s": "در بیت «مزرع سبز فلک…» کدام کلمه~ها مراعات نظیر دارند؟", "tr": "«Göğün yeşil tarlası…» beytinde hangi kelimeler tenasüp oluşturur?", "c": ["مزرع، داس، کشته، درو", "آسمان، امانت، دیوانه", "عیب، هنر، سلطان"], "d": 0},
  {"s": "امره برای جناس چه مثالی زد؟", "tr": "Emre cinas için hangi örneği verdi?", "c": ["شیر", "برف", "ماه"], "d": 0},
  {"s": "استاد دربارهٔ ایهام چه توصیه~ای کرد؟", "tr": "Hoca iham hakkında ne tavsiye etti?", "c": ["اگر مطمئن نیستی، بگو «به نظر بعضی از شارحان»", "همیشه ایهام را حذف کن", "ایهام فقط در نثر هست"], "d": 0}],
 "ozet": {"tr": "Emre, Gülistan'ın dîbâcesinde seci, tezat ve teşbihi, Hâfız'da telmih ve tenasübü bulup sundu; Türk ve Fars belâgatının ortak kökünü gösterdi.", "parca": ["امره در دیباچهٔ گلستان", "سجع و تضاد و تشبیه را،", "و در شعر حافظ تلمیح و مراعات نظیر را یافت", "و نشان داد که بلاغت ترکی و فارسی", "ریشه~ای مشترک دارند."], "sahte": ["فقط واج~آرایی", "هیچ ربطی ندارند"]}}
}

if __name__ == "__main__":
    yaz(U)
